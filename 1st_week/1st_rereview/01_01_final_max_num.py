def find_max_num(array):
    # 가장 큰 수를 담을 배열을 만든다.
    max_num = array[0]
    # array 배열까지 수를 불러온다.
    for num in array:
    # 불러온 숫자가 max_num 보다 크면 그 숫자가 max_num이다.
        if num > max_num:
            max_num = num
    return max_num




print("정답 = 6 / 현재 풀이 값 = ", find_max_num([3, 5, 6, 1, 2, 4]))
print("정답 = 6 / 현재 풀이 값 = ", find_max_num([6, 6, 6]))
print("정답 = 1888 / 현재 풀이 값 = ", find_max_num([6, 9, 2, 7, 1888]))