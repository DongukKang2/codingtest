#Q. 다음과 같이 숫자로 이루어진 배열이 있을 때, 오름차순으로 선택 정렬을 이용해서 정렬하시오.

input = [4, 6, 2, 9, 1]
# i = 0
# j = 5
# 1.
# 0   1  2  3  4
# [4, 6, 2, 9, 1]
# i = 1
# j = 4
# 2.
#     1  2  3  4
# [4, 6, 2, 9, 1]
# i = 2
# j = 3
# 3.
#        2  3  4
# [4, 6, 2, 9, 1]
# i = 3
# j = 2
# 4.
#           3  4
# [4, 6, 2, 9, 1]

# for i in range(5 - 1):
#     for j in range(5 - i):
#         print(i + j)

def selection_sort(array):
    n = len(array)
    for i in range(n - 1):  # n-1만큼의 범위에서 i를 뽑은 다음에
        min_index = i       # 최소값을 가지고 있다는 인덱스를 i로 초기화 시켜둡니다.
        for j in range(n - i):  # 그 다음에 n-i 범위만큼 j를 뽑은 다음에
            if array[i + j] < array[min_index]: # 그 다음에 i+j 값들을 하나하나 보면서 min_index의 값과 비교함으로써 최소값인지 확인합니다
                min_index = i + j   # 그리고 만약 최소값이라면 min_index를 i+j로 업데이트 한 다음에
        array[i], array[min_index] = array[min_index], array[i]     # 최종적으로 뽑아진 최소 값과 i번째의 원소 자리를 변경해줍니다.
    return array    # 이 과정을 통해서 정열된 배열을 받아볼 수 있습니다.


selection_sort(input)
print(input) # [1, 2, 4, 6, 9] 가 되어야 합니다!

print("정답 = [1, 2, 4, 6, 9] / 현재 풀이 값 = ",selection_sort([4, 6, 2, 9, 1]))
print("정답 = [-1, 3, 9, 17] / 현재 풀이 값 = ",selection_sort([3,-1,17,9]))
print("정답 = [-3, 32, 44, 56, 100] / 현재 풀이 값 = ",selection_sort([100,56,-3,32,44]))