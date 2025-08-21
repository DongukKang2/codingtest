def find_max_plus_or_multiply(array):
    # plus or multiply 한 결과값을 담을 변수를 만든다.
    plus_or_multiply_sum = 0
    # 배열의 길이 만큼 반복한다.
    for num in array:
        # 만일 숫자 또는 plus_or_multiply_sum 값이 1보다 같거나 작다면 그 값을 더하고
        if num <= 1 or plus_or_multiply_sum <= 1:
            plus_or_multiply_sum += num
        # 1보다 크다면 그 값은 곱해준다.
        else:
            plus_or_multiply_sum *= num

    return plus_or_multiply_sum


result = find_max_plus_or_multiply
print("정답 = 728 현재 풀이 값 =", result([0,3,5,6,1,2,4]))
print("정답 = 8820 현재 풀이 값 =", result([3,2,1,5,9,7,4]))
print("정답 = 270 현재 풀이 값 =", result([1,1,1,3,3,2,5]))