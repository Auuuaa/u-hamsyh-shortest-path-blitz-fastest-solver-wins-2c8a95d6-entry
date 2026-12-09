#!/usr/bin/env python3
"""Exact shortest-path answers for a batch of directed-graph queries.

The input stream starts with ``N M Q``.  The next ``M`` triples are
directed edges ``u v w`` with non-negative weights, and the final ``Q``
pairs are questions ``s t``.  Each answer is printed on its own line:
the least total weight from ``s`` to ``t``, or ``-1`` when no directed
route exists.

Rather than searching once per question, questions sharing a start node
are answered from a single Dijkstra exploration.  That exploration can
stop as soon as the last requested destination has left the priority
queue, because a destination's distance is final at that moment.
"""

import sys
from heapq import heappop as pop_heap
from heapq import heappush as push_heap


FAR_AWAY = (1 << 63) - 1


def parse_stream():
    """Return every integer from stdin as one flat list."""
    chunks = sys.stdin.buffer.read().split()
    return list(map(int, chunks))


def dijkstra(graph, origin, goals, capacity):
    """Distances from ``origin``, stopping once all ``goals`` settle."""
    best = [FAR_AWAY] * capacity
    best[origin] = 0

    wanted = bytearray(capacity)
    for goal in goals:
        wanted[goal] = 1
    goals_left = len(goals)

    frontier = [(0, origin)]
    while frontier:
        travelled, node = pop_heap(frontier)
        if travelled > best[node]:
            continue
        if wanted[node]:
            wanted[node] = 0
            goals_left -= 1
            if goals_left == 0:
                break
        for neighbour, cost in graph[node]:
            candidate = travelled + cost
            if candidate < best[neighbour]:
                best[neighbour] = candidate
                push_heap(frontier, (candidate, neighbour))
    return best


def main():
    values = parse_stream()
    if len(values) < 3:
        return

    node_total, edge_total, query_total = values[0], values[1], values[2]
    edge_stop = 3 + edge_total * 3
    query_stop = edge_stop + query_total * 2

    # Column views of the flat input: edge tails/heads/weights, then
    # query starts/finishes.  Slicing with a stride keeps this cheap.
    tails = values[3:edge_stop:3]
    heads = values[4:edge_stop:3]
    weights = values[5:edge_stop:3]
    starts = values[edge_stop:query_stop:2]
    finishes = values[edge_stop + 1:query_stop:2]

    # Allow either 0-based or 1-based node numbering, and tolerate an
    # endpoint id that sits past the declared node count.
    capacity = node_total + 1
    for column in (tails, heads, starts, finishes):
        if column:
            capacity = max(capacity, max(column) + 1)

    graph = [[] for _ in range(capacity)]
    for tail, head, weight in zip(tails, heads, weights):
        graph[tail].append((head, weight))

    # Bucket question positions by their start node, remembering where
    # each answer belongs so the output keeps the original order.
    pending = {}
    position = 0
    for start, finish in zip(starts, finishes):
        if start in pending:
            pending[start].append((finish, position))
        else:
            pending[start] = [(finish, position)]
        position += 1

    answers = [-1] * query_total
    for start, bucket in pending.items():
        goals = set()
        for finish, _ in bucket:
            goals.add(finish)
        distances = dijkstra(graph, start, goals, capacity)
        for finish, slot in bucket:
            if distances[finish] < FAR_AWAY:
                answers[slot] = distances[finish]

    rendered = [str(answer) for answer in answers]
    if rendered:
        sys.stdout.write("\n".join(rendered))
        sys.stdout.write("\n")


if __name__ == "__main__":
    main()
