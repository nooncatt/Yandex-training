# Task 1 (A):
# todo: 1 func not to repeat everything twice


# def main():
#     n = int(input())
#     office1_events = []
#     office2_events = []
#     for _ in range(n):
#         a = input()
#         t_out = (int(a[:2]), int(a[3:5]))
#         t_int = (int(a[6:8]), int(a[9:11]))
#         office1_events.append((t_out, -1))
#         office2_events.append((t_int, 1))
#
#     m = int(input())
#     for _ in range(m):
#         a = input()
#         t_out = (int(a[:2]), int(a[3:5]))
#         t_int = (int(a[6:8]), int(a[9:11]))
#         office1_events.append((t_int, 1))
#         office2_events.append((t_out, -1))
#
#     # same HH:MM => first 1 then -1
#     office1_events.sort(key=lambda x: (x[0], -x[1]))
#     office2_events.sort(key=lambda x: (x[0], -x[1]))
#
#     need = 0
#     have = 0
#     office1_length = len(office1_events)
#     office2_length = len(office2_events)
#
#     for i in range(office1_length):
#         if office1_events[i][1] == 1:  # прибытие
#             have += 1
#         else:  # отправление
#             if have > 0:
#                 have -= 1
#             else:
#                 need += 1
#     ans = need
#     need = 0
#     have = 0
#
#     for i in range(office2_length):
#         if office2_events[i][1] == 1:  # прибытие
#             have += 1
#         else:  # отправление
#             if have > 0:
#                 have -= 1
#             else:
#                 need += 1
#
#     ans += need
#     return ans
#
#
# if __name__ == "__main__":
#     print(main())


# Task 2 (B): https://contest.yandex.ru/contest/80942/problems/B/
# from bisect import bisect_left
#
#
# def main():
#     n = int(input())
#     rates = dict()
#     for _ in range(n):
#         b, t = map(int, input().split())
#         rates[b] = t
#     keys = sorted(rates.keys())
#     max_b = keys[-1]
#
#     m = int(input())
#     powers = [int(input()) for _ in range(m)]
#
#     def check_rates(power_capacity):
#         if power_capacity > max_b:
#             return power_capacity * rates[max_b]
#
#         next_capacity = bisect_left(keys, power_capacity)  # у нужная нам - предыдущая
#         return power_capacity * rates[keys[next_capacity - 1]]
#
#     ans = [0] * m
#     for i in range(m):
#         ans[i] = check_rates(powers[i])
#     return "\n".join(map(str, ans))
#
#
# if __name__ == "__main__":
#     print(main())

# НЕ ТО:
# def main():
#     n = int(input())
#     rates = dict()
#     for _ in range(n):
#         b, t = map(int, input().split())
#         rates[b] = t
#
#     keys = sorted(rates.keys())
#     max_b = keys[-1]
#
#     m = int(input())
#     powers = [int(input()) for _ in range(m)]
#
#     def check_rates(power_capacity):
#         if power_capacity > max_b :
#             return power_capacity * rates[max_b]
#
#         my_iter = iter(rates.keys())
#         prev_capacity = next(my_iter)
#         next_capacity = next(my_iter)
#         while prev_capacity != max_b:
#             if prev_capacity < power_capacity <= next_capacity:
#                 return power_capacity * rates[prev_capacity]
#             prev_capacity = next_capacity
#             next_capacity = next(my_iter)
#         return None
#
#     ans = [0] * m
#     for i in range(m):
#         ans[i] = check_rates(powers[i])
#     return "\n".join(map(str, ans))
#
#
# if __name__ == "__main__":
#     print(main())


# Task (3) C:

# from collections import deque
# import sys


# def main():
#     n, x = map(int, sys.stdin.readline().split())
#     profs = deque(map(int, sys.stdin.readline().split()))
#     m = int(sys.stdin.readline())
#
#     # count first k
#     def count_suitable(k):
#         cnt = 0
#         for i, val in enumerate(profs):
#             if i == k:
#                 break
#             if val >= x:
#                 cnt += 1
#         return cnt
#
#     for _ in range(m):
#         data = sys.stdin.readline().split()
#         t = data[0]
#
#         if t == "1":
#             a = int(data[1])
#             profs.append(a)  # добавляем в конец очереди
#         elif t == "2":
#             profs.popleft()  # убираем из начала
#         elif t == "3":
#             k = int(data[1])
#             print(count_suitable(k))
#
#
# if __name__ == "__main__":
#     main()


# from collections import deque
# import sys
#
#
# # Fenwick/BIT
# class Fenwick:
#     def __init__(self, n):
#         self.n = n
#         self.f = [0] * (n + 1)
#
#     def add(self, i, delta):
#         i += 1
#         while i <= self.n:
#             self.f[i] += delta
#             i += i & -i
#
#     def sum(self, i):
#         if i < 0:
#             return 0
#         s = 0
#         i += 1
#         while i > 0:
#             s += self.f[i]
#             i -= i & -i
#         return s
#
#     def range_sum(self, l, r):
#         if r < l:
#             return 0
#         return self.sum(r) - self.sum(l - 1)
#
#
# def main():
#     it = iter(sys.stdin.read().strip().split())
#
#     n, x = int(next(it)), int(next(it))
#     profs = deque(int(next(it)) for _ in range(n))
#     m = int(next(it))
#
#     # индексы  очереди
#     head = 0  # индекс первого в очереди
#     tail = n - 1  # индекс последнего в очереди
#
#     # pref_numbs — Fenwick: 1 if a_i >= x else 0
#     pref_numbs = Fenwick(n + m + 5)
#
#     for i, v in enumerate(profs):
#         if v >= x:
#             pref_numbs.add(i, 1)
#
#     # update BIT: -1 = pop(), +1 = appendleft()
#     def update_pref_numbs(queue, event, value=None):
#         nonlocal head, tail
#         if event == -1:
#             head += 1
#         elif event == 1:
#             tail += 1
#             if value is not None and value >= x:
#                 pref_numbs.add(tail, 1)
#
#     # range sum query по абсолютным индексам ленты
#     def rsq(queue, l, r):
#         return pref_numbs.range_sum(l, r)
#
#     out = []
#
#     for _ in range(m):
#         t = next(it)
#         if t == "1":
#             a = int(next(it))
#             profs.append(a)  # конец очереди
#             update_pref_numbs(profs, 1, a)
#         elif t == "2":
#             # из начала очереди
#             if profs:
#                 profs.popleft()
#                 update_pref_numbs(profs, -1)
#         else:  # '3'
#             k = int(next(it))
#             r = head + k - 1
#             out.append(str(rsq(profs, head, r)))
#
#     sys.stdout.write("\n".join(out))
#
#
# if __name__ == "__main__":
#     main()


# Task 4 (D): https://contest.yandex.ru/contest/80942/problems/D/
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1 : 1 + n]

    pref = [0] * (n + 1)
    for i in range(1, n + 1):
        pref[i] = pref[i - 1] + a[i - 1]

    total = pref[n]
    best_diff = 10**30
    best_l, best_r = 1, n

    l, r = 1, n
    while l < r:
        sv = pref[l]  # сумма 1..l
        sm = total - pref[r - 1]  # сумма r..n
        diff = abs(sv - sm)

        if diff < best_diff:
            best_diff = diff
            best_l, best_r = l, r

        if sv < sm:
            l += 1
        else:
            r -= 1

    sys.stdout.write(f"{best_diff} {best_l} {best_r}\n")


if __name__ == "__main__":
    main()
