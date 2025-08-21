finding_target = 14
finding_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]

# N
#
# 1+N
# 처음 : 1 ... N
# 1번탐색 : 1 ... N/2
# 2번탐색 : 1 ... N/4
# k번탐색 : 1 ... N/2^k
#
# k번 탐색하면 -> N/2^k 개가 남는다.
#
# N/2^k -> 1이 되려면
# N = 2^k
# log_2(N) = k
#
# k번탐색을 하면 우리가 원하는 딱 1개의 원소를 찾을 수 있다.
#
# O(log(N))

def is_existing_target_number_binary(target, array):
    find_count = 0
    current_min = 0
    current_max = len(array) - 1
    current_guess = (current_min + current_max) // 2

    while current_min <= current_max:
        find_count += 1
        if array[current_guess] == target:
            print(find_count)
            return True
        elif array[current_guess] < target:
            current_min = current_guess + 1
        else: # array[current_guess] > target
            current_max = current_guess - 1
        current_guess = (current_min + current_max) // 2

    return False


# 최소                  탐색                           최대
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
#       최소                        최대
# UP -> [9, 10, 11, 12, 13, 14, 15, 16]
#         최소               최대
# DOWN -> [1, 2, 3, 4, 5, 6, 7]
#
#
# 최소                  탐색                           최대
# 0                     7                             15
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
#
#                         최소        탐색             최대
#                          8          11              15
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
#
#                                         최소탐색       최대
#                                         12  13        15
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]

result = is_existing_target_number_binary(finding_target, finding_numbers)
print(result)  # True