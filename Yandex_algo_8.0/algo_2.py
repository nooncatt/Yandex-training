# Task 1 (A): https://contest.yandex.ru/contest/80940/problems/


# def main():
#     n = int(input())
#     dp = [0] * (n + 1)
#     dp[n] = dp[n - 1] = 1
#     dp[n - 2] = 2
#     for i in range(n - 2):
#         dp[n - 3 - i] = dp[n - 2 - i] + dp[n - 1 - i] + dp[n - i]
#     return dp[0]
#
#
# if __name__ == "__main__":
#     print(main())


# Task 2 (B): https://contest.yandex.ru/contest/80940/problems/B/


# def main():
#     road_path = list("F" + input())
#
#     n = len(road_path)
#     dpL = [0] * n
#     dpR = [0] * n
#
#     dpR[0] = 1
#
#     for i in range(1, n):
#         if road_path[i] == "L":
#             dpL[i] = min(dpL[i - 1] + 1, dpR[i - 1] + 1)
#             dpR[i] = min(dpL[i - 1] + 1, dpR[i - 1])
#         elif road_path[i] == "R":
#             dpL[i] = min(dpL[i - 1], dpR[i - 1] + 1)
#             dpR[i] = min(dpL[i - 1] + 1, dpR[i - 1] + 1)
#         else:  # road_path[i] == "B":
#             dpL[i] = dpL[i - 1] + 1
#             dpR[i] = dpR[i - 1] + 1
#
#     return dpR[n - 1]
#
#
# if __name__ == "__main__":
#     print(main())

# Task 3 (C*): https://contest.yandex.ru/contest/80940/problems/C/
# import bisect
#
#
# def main():
#     n = int(input())
#     # [[b_i, e_i, w_i],...]
#     sets = [tuple(map(float, input().split())) for _ in range(n)]
#     sets.sort(key=lambda x: x[1])  # sort by e_i
#
#     dp = [0] * (n + 1)
#     end_times = [interval[1] for interval in sets]  # [] of e_i
#
#     for i in range(1, n + 1):
#         curr_start = sets[i - 1][0]
#         pos = bisect.bisect(end_times, curr_start) - 1
#         # для e_i ищ полож посл не пересекающ b_i
#
#         dp[i] = max(dp[i - 1], (dp[pos + 1] + sets[i - 1][2]))  # sets[i][2] = w_i
#         # print(f"i={i}, current_start={curr_start}, pos={pos}, dp[{i}]={dp[i]}")
#     return dp[n]
#
#
# if __name__ == "__main__":
#     print(main())

# Task 4 (D): https://contest.yandex.ru/contest/80940/problems/D/
# def main():
#     text = input().strip()
#     n = int(input())
#     dict_set = {input().strip() for _ in range(n)}
#
#     # dp[i] = позиция начала последнего слова в разбиении text[:i], -1 если не разбивается
#     dp = [-1] * (len(text) + 1)
#
#     # база (can split zero row)
#     dp[0] = 0
#
#     for i in range(1, len(text) + 1):
#         for j in range(i - 1, -1, -1):  # faster to go from last (i-1) elem
#             # if dp[j] == -1 => don't find word before i
#             if dp[j] != -1 and text[j:i] in dict_set:
#                 dp[i] = j
#                 break
#
#     # восстановим
#     pos = len(text)
#     while pos > 0 and dp[pos] == -1:
#         pos -= 1
#
#     result = []
#     while pos > 0:
#         idx_w = dp[pos]  # idx of first letter in word
#         result.append(text[idx_w:pos])
#         pos = idx_w  # idx of first letter in the prev word
#
#     return " ".join(map(str, result[::-1]))
#
#
# if __name__ == "__main__":
#     print(main())


# Task 5 (E): https://contest.yandex.ru/contest/80940/problems/E/


# def main():
#     n, k = map(int, input().split())
#     hists = [int(h) for h in input().split()]
#     dp = [0 for i in range(n)]  #  + 1
#
#     # заполним dp[i] - защищенность окна длины k, заканчивающегося в j
#     for j in range(k - 1, len(hists)):
#         dp[j] = sum(hists[j - (k - 1) : j + 1]) * min(hists[j - (k - 1) : j + 1])
#
#     # считаем max неприступность
#     # best[j] — max неприступность длины k(?) до j
#     take = [False] * n
#     best = [0] * n
#
#     for j in range(k - 1, n):
#         not_end_tower = best[j - 1] if j - 1 >= 0 else 0
#         end_not_cross = (best[j - k] if j - k >= 0 else 0) + dp[j]
#         if not_end_tower > end_not_cross:
#             best[j] = not_end_tower
#         else:
#             best[j] = end_not_cross
#             take[j] = True
#
#     answer_idx = []
#     j = n - 1
#     while j >= 0:
#         if take[j]:
#             answer_idx.append((j + 1) - (k - 1))
#             j -= k
#         else:
#             j -= 1
#
#     return print(f"{len(answer_idx)}\n{' '.join(map(str, answer_idx[::-1]))}")
#
#
# if __name__ == "__main__":
#     main()

# Task F: https://contest.yandex.ru/contest/80940/problems/F/

# import math
#
#
# def main():
#     n = int(input())
#     cost = [list(input()) for _ in range(n)]
#     dp = [[0, 0, 0] for i in range(n)]
#
#     def cost_to_num(string):
#         if string == "W":
#             return -math.inf
#         elif string == ".":
#             return 0
#         else:
#             return 1
#
#     # base
#     for c in range(3):
#         dp[0][c] = cost_to_num(cost[0][c])
#
#     if all(val == -math.inf for val in dp[0]):
#         return 0
#     # print(dp)
#
#     last_valid_row = 0
#
#     for r in range(1, n):
#         for c in range(3):
#             if cost[r][c] == "W":
#                 dp[r][c] = -math.inf
#                 continue
#
#             left = dp[r - 1][c - 1] if c > 0 else -math.inf
#             mid = dp[r - 1][c]
#             right = dp[r - 1][c + 1] if c < 2 else -math.inf
#
#             dp[r][c] = max(left, mid, right) + cost_to_num(cost[r][c])
#
#         if all(val == -math.inf for val in dp[r]):
#             last_valid_row = r - 1
#             break
#         else:
#             last_valid_row = r
#     # print(dp)
#     return max(dp[last_valid_row][0], dp[last_valid_row][1], dp[last_valid_row][2])
#
#
# if __name__ == "__main__":
#     print(main())


# Task 7 (G):

# def main():
#     n = int(input())
#     dp = [0] * (n + 1)
#     dp[0] = 1
#     for i in range(1, n + 1):
#         for s in range(n, i - 1, -1):
#             # print(f"dp[{s}]={dp[s]} + {dp[s - i]} = ")
#             dp[s] += dp[s - i]
#     return dp[n]
#
#
# if __name__ == "__main__":
#     print(main())


# Task 8 (H): https://contest.yandex.ru/contest/80940/problems/H/

# def main():
#     n = int(input())
#     return 2 if n % 4 == 0 else 1
#
#
# if __name__ == "__main__":
#     print(main())


# Task 9 (I*):


# Task 10 (J):
import math


def main():
    n, L = map(int, input().split())
    inf = [list(map(int, input().split())) for _ in range(n)]  # [[P,R,Q,F],...]

    # do we have enough meters
    total = 0
    for i in range(n):
        total += inf[i][3]
    if total < L:
        print(-1)
        return

    # цена b метров из i-го магазина
    def cost_of_fabric(i, b):
        P, R, Q, F = inf[i]
        if b > F:
            return math.inf
        if b >= R:
            # or b * P > R * Q - когда выгоднее купить оптовую партию вместо нескольких дорогих метров
            price = b * Q
        else:
            price = b * P
        return price

    # 4) запас по столбцам (если появится супер дешевая оптовая партия по сравнению с об кол-вом
    max_opt = 0
    for i in range(n):
        if inf[i][1] > max_opt:
            max_opt = inf[i][1]
    M = L + max(0, max_opt - 1)  # столбцы dp: 0..M

    dp = [[math.inf] * (M + 1) for _ in range(n + 1)]
    take = [[0] * (M + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    for i in range(1, n + 1):
        P, R, Q, F = inf[i - 1]
        for f in range(M + 1):
            if dp[i - 1][f] == math.inf:
                continue
            lim = min(F, M - f)
            for b in range(lim + 1):
                nf = f + b
                c = dp[i - 1][f] + (Q * b if b >= R else P * b)
                if c < dp[i][nf]:
                    dp[i][nf] = c
                    take[i][nf] = b

    # 6) берем минимум среди всех f >= L
    best_f = None
    best_cost = math.inf
    for f in range(L, M + 1):
        if dp[n][f] < best_cost:
            best_cost = dp[n][f]
            best_f = f

    if best_cost == math.inf:  # FIX: == вместо is
        print(-1)
        return

    # 7) восстановим план покупок
    ans = [0] * n
    f = best_f
    for i in range(n, 0, -1):
        b = take[i][f]
        ans[i - 1] = b
        f -= b

    print(best_cost)
    print(*ans[::-1])


if __name__ == "__main__":
    main()
