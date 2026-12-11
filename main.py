"""Exact 0/1 knapsack solver (pure Python 3, standard library only).

Reads a batch of knapsack cases from /input/<id>.in and writes one answer
per case to /output/<id>.out. When the harness sets MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR, those directories are used instead (they are the
process driver's stand-ins for the /input and /output mounts).

Input: a first line with T, the number of cases; then for each case a line
with N (items) and W (capacity), then N lines, each the weight and the
value of one item. Output: T lines, one per case, the maximum total value
of a set of items, each taken at most once, whose total weight is at most W.

Every case meets at least one of four bounds, each with a fast exact
method (n counts the usable items, those of weight at most W): n * W at
most 2,000,000 (DP over capacities), n * the usable items' total value at
most 2,000,000 (DP over values), n at most 30 (meet in the middle), or the
usable items' total weight at most W (they all fit). This program picks,
case by case, the cheapest method whose bound the case meets, so it
answers every test in time.

The two DPs update a whole slice with one list comprehension per item,
which runs at C speed through zip and the built-in max/min, instead of a
Python loop over every cell.
"""

import os
from bisect import bisect_right

CAP = 2_000_000


def dp_capacity(items, W):
    """Max value with capacity W, DP over capacities (n * W <= 2,000,000)."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c - w] + v) for c >= w; the right-hand
        # side is built from the old dp before the slice is assigned.
        dp[w:] = [max(a, b + v) for a, b in zip(dp[w:], dp[:W + 1 - w])]
    return dp[W]


def dp_value(items, W, total_v):
    """Min weight for each exact value, then the greatest value within W."""
    INF = 10 ** 18
    dp = [0] + [INF] * total_v
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp[:total_v + 1 - v])]
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def meet_in_the_middle(items, W):
    """Exact answer for n <= 30: split the items, enumerate both halves."""
    half = len(items) // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        sums = [(0, 0)]
        for w, v in part:
            sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
        return sums

    a = subsets(left)
    b = subsets(right)
    b.sort()
    bw = []
    bv = []
    best = -1
    for w, v in b:
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    for w, v in a:
        i = bisect_right(bw, W - w) - 1
        if i >= 0 and v + bv[i] > ans:
            ans = v + bv[i]
    return ans


def pareto(items, W):
    """Fallback: keep the list of (weight, value) pairs no other beats."""
    frontier = [(0, 0)]
    for w, v in items:
        merged = frontier + [(fw + w, fv + v) for fw, fv in frontier
                             if fw + w <= W]
        merged.sort()
        pruned = []
        best = -1
        for fw, fv in merged:
            if fv > best:
                best = fv
                pruned.append((fw, fv))
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    """Maximum total value of a subset of items weighing at most W."""
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    best = None  # (estimated cost, method)
    if n <= 30:
        cost = (1 << (n // 2)) * (n // 2 + 1)
        best = (cost, "mitm")
    if n * W <= CAP:
        cost = n * W
        if best is None or cost < best[0]:
            best = (cost, "cap")
    if n * total_v <= CAP:
        cost = n * total_v
        if best is None or cost < best[0]:
            best = (cost, "val")
    if best is None:
        return pareto(usable, W)
    method = best[1]
    if method == "mitm":
        return meet_in_the_middle(usable, W)
    if method == "cap":
        return dp_capacity(usable, W)
    return dp_value(usable, W, total_v)


def solve(data: bytes) -> str:
    """Solve the whole batch in data, returning one answer line per case."""
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out.append(str(solve_case(items, W)))
    return "\n".join(out)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(ans + "\n")


if __name__ == "__main__":
    main()
