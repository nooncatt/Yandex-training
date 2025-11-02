# Task 1: https://contest.yandex.ru/contest/27393/problems/A/
# troom, tcond = list(map(int, input().split()))
# mode = input()
#
# if troom == tcond:
#     print(troom)
# elif troom < tcond:
#     if mode == "auto" or mode == "heat":
#         print(tcond)
#     else:
#         print(troom)
# else:
#     if mode == "auto" or mode == "freeze":
#         print(tcond)
#     else:
#         print(troom)


# Task 2: https://contest.yandex.ru/contest/27393/problems/B/
# a = int(input())
# b = int(input())
# c = int(input())
#
# if a + b > c and a + c > b and b + c > a:
#     print("YES")
# else:
#     print("NO")


# Task C: https://contest.yandex.ru/contest/27393/problems/C/
# n = input()
# n1 = input()
# n2 = input()
# n3 = input()
#
# num = []
# num1 = []
# num2 = []
# num3 = []
#
# numbers = "0123456789"
#
#
# def num_to_list(number):
#     new_number = []
#     for i in number:
#         if i in numbers:
#             new_number.append(int(i))
#     return new_number
#
#
# num = num_to_list(n)
# num1 = num_to_list(n1)
# num2 = num_to_list(n2)
# num3 = num_to_list(n3)
#
#
# def compare(new_list, old_list):
#     if len(new_list) == len(old_list) == 11 and new_list[1:] == old_list[1:]:
#         print("YES")
#     elif len(new_list) == len(old_list) == 7 and new_list == old_list:
#         print("YES")
#     else:  # len(num) != len(num1)
#         if len(new_list) < len(old_list) and [4, 9, 5] + new_list == old_list[1:]:
#             print("YES")
#         elif len(new_list) > len(old_list) and new_list[1:] == [4, 9, 5] + old_list:
#             print("YES")
#         else:
#             print("NO")
#
#
# compare(num, num1)
# compare(num, num2)
# compare(num, num3)


# Task D: https://contest.yandex.ru/contest/27393/problems/D/

# a = int(input())
# b = int(input())
# c = int(input())
#
# if c < 0:
#     print("NO SOLUTION")
# elif a == 0:
#     if b < 0:
#         print("NO SOLUTION")
#     elif c**2 == b:
#         print("MANY SOLUTIONS")
#     else:
#         print("NO SOLUTION")
# else:
#     if (c**2 - b) % a != 0:
#         print("NO SOLUTION")
#     else:
#         x = (c**2 - b) // a
#         print(x)


# Task E: https://contest.yandex.ru/contest/27393/problems/E/
# K1 = int(input())
# M = int(input())
# K2 = int(input())
# P2 = int(input())
# N2 = int(input())
#
# if P2 == 1 and N2 == 1:
#     if M == 1:
#         print("0 1")
#     else:
#         print("0 0")
#
# else:
#     # number of aparts before the K2 or K1
#     stairwell = (P2 - 1) * M + (N2 - 1)
#     if stairwell == 0:
#         print("-1 -1")
#     else:
#         x_max = (K2 - 1) // stairwell  # -1 because we need the apart on the floor below
#         x_min = (K2 + stairwell) // (stairwell + 1)  # the same as [k2/(stairwell+1)]
#         if x_min > x_max:
#             print("-1 -1")
#         else:


# Task F: https://contest.yandex.ru/contest/27393/problems/F/
# size = list(map(int, input().split()))
#
# w1 = size[0]
# h1 = size[1]
# w2 = size[2]
# h2 = size[3]
#
# S_min = 10**9
# min_H = 0
# min_W = 0
#
# for i_w, i_h in (w1, h1), (h1, w1):
#     for j_w, j_h in (w2, h2), (h2, w2):
#
#         # в ряд
#         W, H = i_w + j_w, max(i_h, j_h)
#
#         S = W * H
#         if S < S_min:
#             S_min = S
#             min_W, min_H = W, H
#
#         # плитка в столбик
#         W, H = max(i_w, j_w), i_h + j_h
#
#         S = W * H
#         if S < S_min:
#             S_min = S
#             min_W, min_H = W, H
#
# print(min_W, min_H)


# Task G: https://contest.yandex.ru/contest/27393/problems/G/
# N, K, M = map(int, input().split())
#
#
# def splav(N, K, M, answer=0):
#     if N < K or M > K:
#         return 0
#
#     # кол-во заготовок из N
#     z = N // K
#     ost1 = N - z * K
#     if z * K // M > 0:
#         # кол-во деталей из 1 заготовки
#         details_per_blank = K // M
#         total_details = z * details_per_blank
#
#         ost2 = z * K - total_details * M
#
#         new_ost_mass = ost1 + ost2
#     else:
#         return 0
#
#     return total_details + splav(new_ost_mass, K, M, answer)
#
#
# print(splav(N, K, M))


# Task H: https://contest.yandex.ru/contest/27393/problems/H/
# import sys

# a, b, n, m = map(int, sys.stdin.read().split())

a = int(input())
b = int(input())
n = int(input())
m = int(input())


c1 = 0
c2 = 0
t1 = -1
t2 = -1


extra = max(a, b) + 1  # длина (поезд + «пустой хвост») длиннейшего пути
t_limit = max((n - 1) * (a + 1), (m - 1) * (b + 1)) + extra

for t in range(0, t_limit + 1):
    # счетчик пути 1
    if t % (1 + a) == 0:
        c1 += 1
        if c1 > n:
            print(-1)
            break
        if c1 == n and t1 == -1:
            t1 = t
    # счетчик пути 2
    if t % (1 + b) == 0:
        c2 += 1
        if c2 > m:
            print(-1)
            break
        if c2 == m and t2 == -1:
            t2 = t
    if c1 == n and c2 == m:
        first1 = t1 - (n - 1) * (a + 1)  # первая минута из n поездов 1-го пути
        first2 = t2 - (m - 1) * (b + 1)  # первая минута из m поездов 2-го пути

        min_t = max(t1, t2) - min(first1, first2) + 1

        last = max(t1, t2) + max(a, b)
        print(min_t, last)
        break


# Task I: https://contest.yandex.ru/contest/27393/problems/I/

# import sys
#
# find = "NO"
#
# A, B, C, D, E = map(int, sys.stdin.read().split())
#
# for x, y in [(A, B), (A, C), (B, C)]:
#     if (x <= D and y <= E) or (x <= E and y <= D):
#         print("YES")
#         find = "YES"
#         break
# if find == "NO":
#     print("NO")


# Task J: https://contest.yandex.ru/contest/27393/problems/J/

# import sys
#
# a, b, c, d, e, f = map(float, sys.stdin.read().split())
#
# eps = 1e-9
#
# delta = a * d - b * c
#
# if abs(delta) > eps:
#     if abs(a) > eps:
#         y = (a * f - c * e) / delta
#         x = (e - b * y) / a
#     else:
#         y = (c * e - a * f) / (-delta)
#         x = (f - d * y) / c
#     print(2, f"{x:.5f}", f"{y:.5f}")
#
# else:
#     same = (
#         abs(a * d - b * c) < eps
#         and abs(a * f - c * e) < eps
#         and abs(b * f - d * e) < eps
#     )
#
#     if not same:  # противоречие
#         print(0)
#     else:
#         # все коэффициенты нули
#         if abs(a) < eps and abs(b) < eps and abs(c) < eps and abs(d) < eps:
#             if abs(e) < eps and abs(f) < eps:
#                 print(5)
#             else:  # 0 = k (k≠0)
#                 print(0)
#
#         # горизонтальная прямая
#         elif abs(a) < eps and abs(c) < eps:
#             if abs(b) > eps:  # используем 1-е уравнение
#                 y0 = e / b
#             else:  # берём 2-е
#                 y0 = f / d
#             print(4, f"{y0:.5f}")
#
#         # вертикальная прямая
#         elif abs(b) < eps and abs(d) < eps:
#             if abs(a) > eps:  # 1-е уравнение
#                 x0 = e / a
#             else:  # берём 2-е
#                 x0 = f / c
#             print(3, f"{x0:.5f}")
#
#         # наклонная прямая
#         else:
#             if abs(b) > eps:
#                 k = -a / b
#                 b0 = e / b
#             else:
#                 k = -c / d
#                 b0 = f / d
#             print(1, f"{k:.5f}", f"{b0:.5f}")
