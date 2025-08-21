finding_target = 14
finding_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]


def is_existing_target_number_binary(target, array):
    # 가장 작은 숫자와 큰 숫자를 구한다.
    # 구한 수의 합을 2로 나눈다.
    # 나눈 숫자가 target과 같은지 비교한다. 비교했을 때 같다면 return한다.
    # 같지 않다면 작은지 큰지 비교한다.
    current_min = 0
    current_max = len(array) - 1
    current_guess = (current_min + current_max) // 2

    while current_min <= current_max:
        if array[current_guess] == target:
            return True
        elif array[current_guess] < target:
            current_min = current_guess + 1
        else:
            current_max = current_guess - 1
        current_guess = (current_min + current_max) // 2

    return False



result = is_existing_target_number_binary(finding_target, finding_numbers)
print(result)