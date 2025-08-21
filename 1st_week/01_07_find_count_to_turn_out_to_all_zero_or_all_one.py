input = "011110"

# 0에서 1을 마주쳤을 때 뒤집는다 -> 전체를 0으로 만들기 위한 작업
# 1에서 0을 마주쳤을 때 뒤집는다 -> 전체를 1로 만들기 위한 작업
#
# "111111"
#
# "000000"

def find_count_to_turn_out_to_all_zero_or_all_one(string):
    count_to_all_zero = 0
    count_to_all_one = 0

# 맨 처음의 숫자가 0인지 1인지에 대해서도 계산해줘야 한다.
    if string[0] == '0':
        count_to_all_one += 1
    elif string[0] == '1':
        count_to_all_zero += 1

    for i in range(len(string) - 1):    # i는 0부터 문자열의 길이 -2 까지가 됩니다.
        if string[i] != string[i + 1]:  # 문자열에서 현재 인덱스가 다음에 있는 인덱스와 다르다면
            if string[i + 1] == "1":    # 다음 만난 문자열이 만약에 1이다라고 한다면 1을 뒤집어 버리겠다는 의미잖아요.
                count_to_all_zero += 1  # 그래서 count_to_all_zero를 하나 추가해줍니다.
            if string[i + 1] == "0":    # 반대로 만약에 0을 만났다고 하면 count_to_all_one을 +1 해주면 되겠죠.
                count_to_all_one += 1
    print(count_to_all_zero, count_to_all_one)
    return min(count_to_all_zero, count_to_all_one) # min 함수는 두 값 중 작은 변수를 반환해줍니다. 여기서는 1이 나옵니다.


result = find_count_to_turn_out_to_all_zero_or_all_one(input)
print(result)