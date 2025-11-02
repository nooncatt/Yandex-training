# Task 1 (A): https://contest.yandex.ru/contest/80939/problems/A/
from black.brackets import get_leaves_inside_matching_brackets


# def main():
#     n = int(input())
#     nums = [int(x) for x in input().split()]
#
#     vasya_arr = [nums[x] for x in range(len(nums)) if x % 2 == 0]
#     masha_arr = [nums[x] for x in range(len(nums)) if x % 2 == 1]
#
#     vasya_min = min(vasya_arr)  # шаг 2 и просто nums? nums[:::2]
#     masha_max = max(masha_arr)
#
#     if vasya_min < masha_max:
#         for i in range(len(nums)):
#             if nums[i] == vasya_min and i % 2 == 0:
#                 pos1 = i
#                 break
#         for j in range(len(nums)):
#             if nums[j] == masha_max and j % 2 == 1:
#                 pos2 = j
#                 break
#         nums[pos1], nums[pos2] = nums[pos2], nums[pos1]
#
#     real_nums = [nums[i] if i % 2 == 0 else -1 * nums[i] for i in range(len(nums))]
#     print(sum(real_nums))
#
#
# if __name__ == "__main__":
#     main()

# import random
#
# for _ in range(10):
#     nums = [random.randint(1, 5) for _ in range(5)]
#     n = len(nums)
#     real_nums = [nums[i] if i % 2 == 0 else -1 * nums[i] for i in range(len(nums))]
#     if sum(real_nums) == main(n, nums):
#         print(f"было {nums}, не меняем при {real_nums}, sum = {main(n, nums)}")
#     else:
#         print(f"было {nums}, меняем при {real_nums}, sum = {main(n, nums)}")


# Task 2 (B): https://contest.yandex.ru/contest/80939/problems/B/


# def main():
#     a, b, c, v1, v2, v3 = [int(s) for s in input().split()]
#
#     # one line
#     t1 = a / v1 + c / v2 + b / v3
#     t2 = b / v1 + c / v2 + a / v3
#     # 2 tails
#     t3 = a / v1 + a / v2 + b / v1 + b / v2
#     # to PVZ through store (with buying in the store)
#     t4 = a / v1 + c / v2 + c / v3 + a / v3
#     t5 = b / v1 + c / v2 + c / v3 + b / v3
#     # to PVZ through store (without buying in the store)
#     t6 = a / v1 + c / v1 + c / v2 + a / v3
#     t7 = b / v1 + c / v1 + c / v2 + b / v3
#     # long trip without v3 (it's too slow)
#     t8 = b / v1 + c / v1 + c / v2 + b / v2 + b / v1 + b / v2
#     t9 = a / v1 + c / v1 + c / v2 + a / v2 + a / v1 + a / v2
#
#     print(min(t1, t2, t3, t4, t5, t6, t7, t8, t9))
#
#
# if __name__ == "__main__":
#     main()


# Task 3 (С): https://contest.yandex.ru/contest/80939/problems/C/

# def main():
#     password = input()
#     list_of_str = [w for w in password]
#     print(password)
#     print(list_of_str)
#     used_passwords = 1
#
#     for i in range(len(list_of_str)):
#         for j in range(len(list_of_str)):
#             if i < j and list_of_str[i] != list_of_str[j]:
#                 used_passwords += 1
#     print(used_passwords)
#
#
# if __name__ == "__main__":
#     main()


# the best
# def main():
#     password = input()
#     used_passwords = 1  # default password include
#     list_of_words = [w for w in password]
#
#     # contains count of the same words
#     words_dict = {}
#     for w in list_of_words:
#         if w not in words_dict:
#             words_dict[f"{w}"] = 0
#         words_dict[f"{w}"] += 1
#
#     for i in range(len(list_of_words)):
#         w = list_of_words[i]
#         words_dict[f"{w}"] -= 1
#         for key, counts in words_dict.items():
#             if key != w:
#                 used_passwords += counts
#     print(used_passwords)
#
#
# if __name__ == "__main__":
#     main()


# Task 4 (D): https://contest.yandex.ru/contest/80939/problems/D/


# def main():
#     n, k = [int(x) for x in input().split()]
#     question_topics = [int(x) for x in input().split()]
#     topics_dict = {}
#     for t in range(len(question_topics)):
#         if question_topics[t] not in topics_dict:
#             topics_dict[question_topics[t]] = 0
#         topics_dict[question_topics[t]] += 1
#
#     included_topics = []
#     n_of_included = 0
#     keys = sorted(topics_dict.keys())
#     i = 0
#
#     while n_of_included < k:
#         if i >= len(keys):
#             # started the cycle anew
#             i = 0
#         t = keys[i]
#         if topics_dict[t] != 0:
#             topics_dict[t] -= 1
#             included_topics.append(t)
#             n_of_included += 1
#         i += 1
#     print(*included_topics)  # " ".join(str(included_topics))
#
#
# if __name__ == "__main__":
#     main()


# Task 5 (E): https://contest.yandex.ru/contest/80939/problems/E/


# def main():
#     n, k = [int(x) for x in input().split()]
#     remainders_dict = {2: 0, 4: 0, 8: 0, 6: 0}
#
#     if k == 0 or n % 10 == 0:
#         print(n)
#         return
#
#     if n % 2 == 1:
#         n += n % 10
#         k -= 1
#         if k == 0 or n % 10 == 0:
#             print(n)
#             return
#
#     ans = n
#
#     # здесь гарантированно n%10 ∈ {2,4,6,8}
#     remainder = n % 10
#     # number of full cycles
#     cycle = k // 4
#     cycle_remainder = k % 4
#
#     for key in remainders_dict:
#         remainders_dict[key] += cycle
#
#     next_elem_dict = {2: 4, 4: 8, 8: 6, 6: 2}
#
#     for _ in range(cycle_remainder):
#         remainders_dict[remainder] += 1
#         remainder = next_elem_dict[remainder]
#
#     for key, value in remainders_dict.items():
#         ans += key * value
#     print(ans)
#
#
# if __name__ == "__main__":
#     main()


# Task 6 (F): https://contest.yandex.ru/contest/80939/problems/F/


# effective algo:
# def main():
#     n, m = map(int, input().split())
#     strings = [list(input()) for _ in range(n)]
#     answer = -(10**18)
#
#     # print(strings)
#
#     def to_num(el):
#         return -1 if el == "-" else 1
#
#     # базовая таблица (все '?' = -1)
#     rows = []
#     for i in range(n):
#         row = [to_num(s) if s in "+-" else -1 for s in strings[i]]
#         rows.append(row)
#
#     # базовые суммы по столбцам (все '?' = -1)
#     dict_min_sum = {x: 0 for x in range(m)}
#     for r in range(n):
#         for c in range(m):
#             dict_min_sum[c] += rows[r][c]
#
#     # сумма строки, сумма соответствующих столбцов
#     for i in range(n):
#         max_row = [to_num(s) for s in strings[i]]
#         max_sum = sum(max_row)
#         for j in range(m):
#             if strings[i][j] == "?":
#                 dict_min_sum[j] += 2
#
#         min_sum = min(dict_min_sum.values())
#         result = max_sum - min_sum
#         # print(f"{max_sum} - {min_sum} = {result}")
#         answer = max(result, answer)
#
#         # откатываем изменения
#         for j in range(m):
#             if strings[i][j] == "?":
#                 dict_min_sum[j] -= 2
#
#     print(answer)
#
#
# if __name__ == "__main__":
#     main()


# Task 7 (G) :https://contest.yandex.ru/contest/80939/problems/G/


# def main():
#     n, m = map(int, input().split())
#     strings = [list(input()) for _ in range(n)]
#     # print(strings)
#     if n < 5 and m < 5:
#         return "No"
#
#     # check every string
#     for r in range(n):
#         counter = 0  # count equal pairs
#         for c in range(1, m):
#             elem = strings[r][c]
#             prev_elem = strings[r][c - 1]
#             if elem != ".":
#                 if elem == prev_elem:
#                     counter += 1
#                     if counter >= 4:  # 5 in a row => 4 equal pairs
#                         return "Yes"
#                 else:
#                     counter = 0
#             else:
#                 counter = 0
#     # check every column
#     for c in range(m):
#         counter = 1
#         for r in range(n - 1):
#             elem = strings[r][c]
#             next_elem = strings[r + 1][c]
#             if elem != ".":
#                 if elem == next_elem:
#                     counter += 1
#                     if counter == 5:
#                         return "Yes"
#                 else:
#                     counter = 1
#
#     # diagonals
#     # check main diagonal and under it
#     for r in range(n - 1):
#         counter = 1
#         c = 0
#         while r < n - 1 and c < m - 1:
#             elem = strings[r][c]
#             next_elem = strings[r + 1][c + 1]
#             if elem != ".":
#                 if elem == next_elem:
#                     counter += 1
#                     if counter == 5:
#                         return "Yes"
#                 else:
#                     counter = 1
#             r += 1
#             c += 1
#
#     # check not main diagonal and upper
#     for c in range(m):
#         counter = 1
#         r = 0
#         while r < n - 1 and c < m - 1:
#             elem = strings[r][m - 1 - c]
#             next_elem = strings[r + 1][m - 2 - c]
#             if elem != ".":
#                 if elem == next_elem:
#                     counter += 1
#                     if counter == 5:
#                         return "Yes"
#                 else:
#                     counter = 1
#             r += 1
#             c += 1
#
#     # check main diagonal and upper
#     for c in range(m - 1):
#         counter = 1
#         r = 0
#         while r < n - 1 and c < m - 1:
#             elem = strings[r][c]
#             next_elem = strings[r + 1][c + 1]
#             if elem != ".":
#                 if elem == next_elem:
#                     counter += 1
#                     if counter == 5:
#                         return "Yes"
#                 else:
#                     counter = 1
#             r += 1
#             c += 1
#
#     # check not main diagonal and under it
#     for r in range(n - 1):
#         counter = 1
#         c = 0
#         while r < n - 1 and c < m - 1:
#             elem = strings[r][m - 1 - c]
#             next_elem = strings[r + 1][m - 2 - c]
#             if elem != ".":
#                 if elem == next_elem:
#                     counter += 1
#                     if counter == 5:
#                         return "Yes"
#                 else:
#                     counter = 1
#             r += 1
#             c += 1
#
#     return "No"
#
#
# if __name__ == "__main__":
#     print(main())


# Task 8 (H): https://contest.yandex.ru/contest/80939/problems/H/


# def main():
#     n, m = map(int, input().split())
#     s = input()
#     disordered = [input() for part in range(m)]
#     if m == 1:
#         print(1)
#         return None
#
#     # print(disordered)
#
#     parts = []
#     length_of_part = n // m
#     for i in range(0, n, length_of_part):
#         parts.append(s[i : i + length_of_part])
#
#     # print(parts)
#     used = [False] * m  # чтобы не брать один и тот же кусок несколько раз
#     ans = []
#     parts_with_order = {parts[i]: i + 1 for i in range(m)}  # part: real order number
#     # print(parts_with_order)
#
#     for part in parts_with_order:
#         for j in range(m):
#             if not used[j] and disordered[j] == part:
#                 ans.append(j + 1)
#                 used[j] = True
#
#     print(*ans)
#     return None
#
#
# if __name__ == "__main__":
#     main()


def main():
    n, m = map(int, input().split())
    s = input().strip()
    disordered = [input().strip() for _ in range(m)]

    if m == 1:
        print(1)
        return

    # режем s на равные куски
    len_part = n // m
    parts = [s[i : i + len_part] for i in range(0, n, len_part)]

    # строим мульти-карту: кусок -> список индексов, где он встречается
    from collections import defaultdict, deque

    pos = defaultdict(deque)
    for j, t in enumerate(disordered, start=1):
        pos[t].append(j)

    # для каждого куска в s берём следующий доступный индекс
    ans = []
    for part in parts:
        ans.append(pos[part].popleft())

    print(*ans)


if __name__ == "__main__":
    main()
