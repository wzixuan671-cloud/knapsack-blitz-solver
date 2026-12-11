# knapsack-blitz-solver

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/wzixuan671-cloud/knapsack-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/wzixuan671-cloud/knapsack-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

A fast, exact 0/1 knapsack solver in pure Python 3 (standard library only).

## Input

The program reads a batch of knapsack cases from `/input/<id>.in` (the only file in `/input`). The first line holds `T`, the number of cases; then for each case a line with `N` (items) and `W` (capacity), then `N` lines, each the weight and the value of one item.

## Output

It writes one line per case to `/output/<id>.out`: the maximum total value of a set of items, each taken at most once, whose total weight is at most `W`.

## Method

Every case meets at least one of four bounds, each with a fast exact method (n counts the usable items, those of weight at most `W`): `n * W` at most 2,000,000 (DP over capacities), `n *` the usable items' total value at most 2,000,000 (DP over values), `n` at most 30 (meet in the middle), or the usable items' total weight at most `W` (they all fit). The program picks, case by case, the cheapest method whose bound the case meets. The two DPs update a whole slice with one list comprehension per item, which runs at C speed through `zip` and the built-in `max`/`min`.

## Run it

```sh
mkdir -p /input /output
printf '1\n3 10\n5 10\n4 40\n6 30\n' > /input/example.in
python3.13 main.py
cat /output/example.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d5a50dzy&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
