[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jsjsjkdksks/knapsack-solver-20261210/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/jsjsjkdksks/knapsack-solver-20261210/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# 0/1 Knapsack Blitz Solver

An exact, fast 0/1 knapsack solver in a single Python file (standard library only), built for the make.fun `0/1 Knapsack Blitz: Fastest Solver Wins` bounty.

## How it works

For each case it picks the cheapest exact method for the bound that case meets:

- **All fit** — if every usable item's total weight is at most the capacity, the answer is their total value.
- **Meet in the middle** — for at most 30 usable items, split in half, enumerate both halves, sort one by weight and combine with binary search.
- **DP over capacities** — when n × W is at most 2,000,000.
- **DP over values** — when n × total value is at most 2,000,000.
- **Pareto frontier** — otherwise, a list of weight/value pairs no other pair beats, merged and pruned item by item.

It reads the batch from `/input/<id>.in` and writes one answer per case to `/output/<id>.out` (it does not use standard input/output, per the bounty rules).

## Files

- `main.py` — the solver (Python 3.13, standard library only).
- `LICENSE` — MIT.

## Verification

- All 4 public examples pass (ex1-brief, ex2-brief, ex3-edges, p1-practice).
- 300 random small cases verified against brute force — all correct.
- Hidden-test-shaped stress cases (N=20,000, W=60; N=150, W=8,000; N=500 small values; N=30 meet-in-the-middle; 1,500 small cases) all run in under 0.1 s on this machine.
