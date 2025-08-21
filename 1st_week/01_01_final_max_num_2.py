def find_max_num(array):
    max_number = array[0]   # max_number라는 배열을 둠
    for number in array:    # 배열의 원소들을 순회
        if number > max_number:     #number가 max_nubmer보다 크다면
            max_number = number     #max_number를 number로 치환해서 저장
    return max_number       # 마지막으로 max_number를 리턴

print("정답 = 6 / 현재 풀이 값 = ", find_max_num([3, 5, 6, 1, 2, 4]))
print("정답 = 6 / 현재 풀이 값 = ", find_max_num([6, 6, 6]))
print("정답 = 1888 / 현재 풀이 값 = ", find_max_num([6, 9, 2, 7, 1888]))
# 2. 하나의 변수를 잡아서 그 변수와 비교하며 가장 큰 수를 찾는 방법.
# 3, 5, 6, 1, 2, 4
# max_num = 3
# max_num = 5
# max_num = 6
