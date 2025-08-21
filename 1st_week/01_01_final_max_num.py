def find_max_num(array):
    for number in array:  # 숫자를 확인하려면 iterate 방식을 활용해야 한다. 이 방식울 for문으로 구현하여 어떤 수가 있는지 확인한다.
        is_max_num = True   # 특정 사실을 저장하기 위해 flag 변수를 사용하는데, is_max_num 이라는 변수를 사용해준다. is_max_num은 True라고 저장을 해줌.
        for compare_number in array:    # 숫자를 한 번 더 순회하면서 크기를 비교해야 한다. for 문을 통해 크기를 비교한다.
            if number < compare_number:     # 이때 number가 compare_number보다 작다면
                is_max_num = False      # is_max_num이 아니다라고 값을 할당해줍니다.
        if is_max_num:      # for문을 모두 돌렸을 때, is_max_num이 True라면 가장 큰 수라면
            return number   # 그 수를 반환해준다.

print("정답 = 6 / 현재 풀이 값 = ", find_max_num([3, 5, 6, 1, 2, 4]))
print("정답 = 6 / 현재 풀이 값 = ", find_max_num([6, 6, 6]))
print("정답 = 1888 / 현재 풀이 값 = ", find_max_num([6, 9, 2, 7, 1888]))
# 1. 하나의 원소를 다른 원소들과 비교해서 최대값인지 분석하는 방법.
# 3, 5, 6, 1, 2, 4

# 3-> 5, 6, 1, 2, 4
# 5-> 6, 1, 2, 4
# 6-> 1, 2, 4
# 1-> 2, 4
# 2-> 4