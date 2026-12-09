import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(raw):
    nums = list(map(int, raw.split()))
    if len(nums) < 3:
        return b""
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    p = 3
    end_edges = p + 3 * m
    while p < end_edges:
        adj[nums[p]].append((nums[p + 1], nums[p + 2]))
        p += 3

    answers = [-1] * q
    by_source = {}
    for i in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        if s == t:
            answers[i] = 0
        elif s in by_source:
            by_source[s].append((t, i))
        else:
            by_source[s] = [(t, i)]

    dist = [INF] * n
    wanted = bytearray(n)
    pop = heappop
    push = heappush

    for src, bucket in by_source.items():
        targets = set()
        for t, _ in bucket:
            targets.add(t)
            wanted[t] = 1
        remaining = len(targets)

        touched = [src]
        dist[src] = 0
        heap = [(0, src)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if wanted[u]:
                wanted[u] = 0
                remaining -= 1
                if remaining == 0:
                    break
            nd_base = d
            for v, w in adj[u]:
                nd = nd_base + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))

        for t, i in bucket:
            d = dist[t]
            if d != INF:
                answers[i] = d
        for t in targets:
            wanted[t] = 0
        for x in touched:
            dist[x] = INF

    return ("\n".join(map(str, answers)) + "\n").encode()


def run():
    case_name = None
    try:
        for name in os.listdir("/input"):
            if name.endswith(".in"):
                case_name = name
                break
    except OSError:
        case_name = None

    if case_name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return

    with open("/input/" + case_name, "rb") as fh:
        raw = fh.read()
    out = solve(raw)
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_name[:-3] + ".out", "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    run()
