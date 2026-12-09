# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Auuuaa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Auuuaa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest paths on a large sparse directed graph with
non-negative integer weights, answered fast in pure Python 3.13
(standard library only).

## Input / output

stdin starts with `N M Q`, followed by `M` directed edges `u v w`,
then `Q` queries `s t`. For each query the program prints the exact
minimum distance from `s` to `t` on its own line, or `-1` when `t`
is unreachable from `s`.

## Algorithm

- The whole input is read at once (`sys.stdin.buffer.read()`) and
  parsed with a bulk `map(int, ...)` conversion.
- Edges are stored in an adjacency list of `(neighbour, weight)`
  tuples, sized `N + 1` so both 0-based and 1-based node ids work.
- Queries are grouped by source, so Dijkstra's algorithm (binary
  heap via `heapq`) runs **once per distinct source**, not once per
  query — the key win when thousands of queries share a few sources.
- Each Dijkstra pass stops early once every target asked from that
  source has been settled, skipping the rest of the graph.
- Distances live in a plain list with a large `INF` sentinel for
  unreached nodes, reported as `-1`. Input columns are pulled out
  with strided slices at C speed. Output is deterministic.

Complexity per distinct source is `O((V + E) log V)` worst case,
typically far less thanks to the early stop.

## Run

```sh
python3 main.py < input.txt
```

Example:

```text
5 6 3
0 1 2
0 2 5
1 2 1
1 3 4
2 3 1
3 4 3
0 3
0 4
4 0
```

prints

```text
4
7
-1
```

Referral: j8zsssgk
