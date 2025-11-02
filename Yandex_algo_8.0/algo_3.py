# Task 1 (A): https://contest.yandex.ru/contest/80941/problems/


# def main():
#     a, b, S = map(int, input().split())
#
#     def f(L):
#         return (L - a) * (L - b)
#
#     l, r = max(a, b) + 1, max(a, b) + S
#     while l < r:
#         m = (l + r) // 2
#         if f(m) < S:
#             l = m + 1
#         else:
#             r = m
#     return l if f(l) == S else -1
#
#
# if __name__ == "__main__":
#     print(main())


# Task 2 (B): https://contest.yandex.ru/contest/80941/problems/

# TL error
import sys
from collections import deque


def main():
    data = sys.stdin.read().strip().split()
    it = iter(data)
    n = int(next(it))
    adj = [[] for _ in range(n + 1)]
    for _ in range(n - 1):
        a = int(next(it))
        b = int(next(it))
        adj[a].append(b)
        adj[b].append(a)

    leaves = [v for v in range(1, n + 1) if len(adj[v]) == 1]
    if len(leaves) < 2:
        return 0

    def bfs_to_nearest_leaf(start):
        dist = [-1] * (n + 1)
        q = deque([start])
        dist[start] = 0
        while q:
            v = q.popleft()
            if v != start and len(adj[v]) == 1:
                return dist[v]
            for u in adj[v]:
                if dist[u] == -1:
                    dist[u] = dist[v] + 1
                    q.append(u)
        return 0

    res = min(bfs_to_nearest_leaf(s) for s in leaves)
    return res


if __name__ == "__main__":
    print(main())
