# 0/1 Knapsack Blitz solver.
#
# Reads the single batch file /input/<id>.in (first line T, then per case
# "N W" followed by N lines "weight value") and writes one maximum-value
# line per case to /output/<id>.out.  Standard input is closed and standard
# output is not read, so everything goes through those two files.
#
# Per case the solver picks the cheapest exact method the case's bound
# allows: DP over capacities, DP over values, meet-in-the-middle, or the
# plain sum when every usable item fits.  Only the standard library is
# used; there is no network access.

import os
from bisect import bisect_right
from itertools import repeat
from operator import add

_INF = 1 << 62


def _cap_dp(items, W):
    """Max value with capacity W; items are (weight, value), 0 < w <= W.

    Two engines: for a small capacity the plain reversed loop wins (the
    slice/comprehension setup costs more per item than the short inner
    loop saves); for a large capacity the comprehension version wins
    (measured crossover near W=700 on this machine).
    """
    dp = [0] * (W + 1)
    if W <= 640:
        for w, v in items:
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
    else:
        for w, v in items:
            dp[w:] = [a if a > b else b
                      for a, b in zip(dp[w:], map(add, dp, repeat(v)))]
    return dp[W]


def _val_dp(items, W, total_value):
    """Max value with capacity W via min-weight-per-value DP."""
    dp = [_INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a < b else b
                  for a, b in zip(dp[v:], map(add, dp, repeat(w)))]
    for x in range(total_value, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _subsets(half, W):
    """All (weight, value) subset sums of half, pruned to weight <= W."""
    subs = [(0, 0)]
    for w, v in half:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    return subs


def _mitm(items, W):
    """Meet in the middle; items are (weight, value), 0 < w <= W."""
    half = len(items) // 2
    right = _subsets(items[half:], W)
    right.sort()
    fw = []
    fv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            fw.append(w)
            fv.append(v)
    ans = 0
    for w, v in _subsets(items[:half], W):
        i = bisect_right(fw, W - w) - 1
        if i >= 0:
            t = v + fv[i]
            if t > ans:
                ans = t
    return ans


def _solve_case(items, W, total_weight, total_value):
    """items: usable (weight, value) pairs with value > 0."""
    if total_weight <= W:
        return total_value
    n = len(items)
    # Estimated cost of each exact method, in DP-cell equivalents:
    # measured here at ~60ns per DP cell, ~25 cells of setup per item,
    # and ~12 cell-equivalents per meet-in-the-middle subset.
    cap_cost = n * (W + 1) + n * 25 if W + 1 <= 4000000 else None
    val_cost = n * (total_value + 1) + n * 25 if total_value + 1 <= 4000000 else None
    mitm_cost = (1 << (n // 2 + 1)) * 12 if n <= 34 else None
    best = None
    best_cost = None
    for cost, fn in ((cap_cost, 0), (val_cost, 1), (mitm_cost, 2)):
        if cost is not None and (best_cost is None or cost < best_cost):
            best_cost = cost
            best = fn
    if best == 0:
        return _cap_dp(items, W)
    if best == 1:
        return _val_dp(items, W, total_value)
    if best == 2:
        return _mitm(items, W)
    # Unreachable when the stated bounds hold (some method above is then
    # always available).  Guarded fallbacks only, so a malformed case can
    # never blow up memory: a crash loses that case alone.
    if n <= 40:
        return _mitm(items, W)
    if W + 1 <= 20000000:
        return _cap_dp(items, W)
    if total_value + 1 <= 20000000:
        return _val_dp(items, W, total_value)
    raise ValueError("case meets none of the four bounds")


def main():
    names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if not names:
        names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        nums = list(map(int, f.read().split()))
    p = 0
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n_in, W = nums[p], nums[p + 1]
        p += 2
        items = []
        total_weight = 0
        total_value = 0
        for _ in range(n_in):
            w, v = nums[p], nums[p + 1]
            p += 2
            if w <= W and v:
                items.append((w, v))
                total_weight += w
                total_value += v
        out.append(str(_solve_case(items, W, total_weight, total_value)))
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
