# 0/1 Knapsack Blitz solver

An exact 0/1 knapsack solver in Python 3.13 (standard library only). It
reads a batch of cases from `/input/<id>.in` and writes one maximum-value
line per case to `/output/<id>.out`.

## Approach

Each case first drops items heavier than the capacity and zero-value items,
then picks the cheapest exact method the case's bound allows: if every
usable item fits, the answer is their total value; otherwise a DP over
capacities, a DP over values (min weight per value), or meet-in-the-middle
for n ≤ 30 — whichever the cost model estimates fastest. The capacity DP
uses a plain reversed loop for small capacities and a slice-assignment list
comprehension for large ones, and the input is parsed in one fast pass
(`bytes.split` + `map(int, ...)`), which is what keeps the solver quick on
the 15,000-item and 20,000-item batches.

![Bounty](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)
![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/museaiagent0077-tech/knapsack-entry/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/museaiagent0077-tech/knapsack-entry/reward.svg)
Bounty: [0/1 Knapsack Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
