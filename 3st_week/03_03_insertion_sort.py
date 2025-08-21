# Q. 다음과 같이 숫자로 이루어진 배열이 있을 때, 오름차순으로 삽입 정렬을 이용해서 정렬하시오.

input = [4, 6, 2, 9, 1]
# 1번째 인덱스부터 비교함
# 1.
#     1
# [4, 6, 2, 9, 1]
# 2.
#     1  2
# [2, 4, 6, 9, 1]
# 3.
#           3
# [2, 4, 6, 9, 1]
# 4.
#     1  2  3  4
# [1, 2, 4, 6, 9]
#
# 1 -> 2,1 -> 3,2,1
#
# 1, 2, 1
#
# for i in range(1, 5):
#     for j in range(i):
#         i - 1

def insertion_sort(array):
    n = len(array)
    
    # O(N^2)
    # O(N) 삽입 정렬의 경우 최대 N 시간이 나올 수도 있음
    
    for i in range(1, n):
        for j in range(i):
            if array[i - j] < array[i - j - 1]:
                array[i - j], array[i - j - 1] = array[i - j - 1], array[i - j]
            else:
                break

    return array


insertion_sort(input)
print(input) # [1, 2, 4, 6, 9] 가 되어야 합니다!

print("정답 = [4, 5, 7, 7, 8] / 현재 풀이 값 = ",insertion_sort([5,8,4,7,7]))
print("정답 = [-1, 3, 9, 17] / 현재 풀이 값 = ",insertion_sort([3,-1,17,9]))
print("정답 = [-3, 32, 44, 56, 100] / 현재 풀이 값 = ",insertion_sort([100,56,-3,32,44]))