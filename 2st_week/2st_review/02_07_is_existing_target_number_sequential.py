finding_target = 14
finding_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]


def is_existing_target_number_binary(target, array):
    # 처음과 끝에 있는 숫자를 더하고 나누기 2를 한다.
    for number in array:
        if target == number:
            return True
    # 나누기 한 숫자를 target과 비교하게 맞을때까지 반복한다.

    return False


result = is_existing_target_number_binary(finding_target, finding_numbers)
print(result)