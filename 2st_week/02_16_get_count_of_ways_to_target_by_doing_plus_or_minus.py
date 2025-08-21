# Q3. 더하거나 빼거나
# Q. 음이 아닌 정수들로 이루어진 배열이 있다.
# 이 수를 적절히 더하거나 빼서 특정한 숫자를 만들려고 한다.
# 예를 들어 [1, 1, 1, 1, 1]로 숫자 3을 만들기 위해서는 다음 다섯 방법을 쓸 수 있다.
#
# -1+1+1+1+1 = 3
# +1-1+1+1+1 = 3
# +1+1-1+1+1 = 3
# +1+1+1-1+1 = 3
# +1+1+1+1-1 = 3
#
# 사용할 수 있는 숫자가 담긴 배열 numbers,
# 타겟 넘버 target_number이 매개변수로 주어질 때 숫자를 적절히 더하고 빼서 타겟 넘버를 만드는 방법의 수를 반환하시오.
numbers = [1, 1, 1, 1, 1]
target_number = 3

# 이런 문제가 나올 경우 머리가 멍해져서 못 풀 가능성이 높습니다.
# 따라서, 좀 더 쉬운 문제로 예시를 들어 풀어봅시다.
# 예를 들면

# 이럴 땐 수학적 정답이 없습니다. 그래서 모든 경우의 수를 다 써보는 겁니다.
# 1. 2 + 3 + 1 = 6
# 2. 2 + 3 - 1 = 4
# # 1, 2 중에선 +2랑 +3이 동일합니다. 여기에서 뒤에 있는 1이라는 원소만 더하는지 빼는지에 따라서 결과값이 변한다는 소리에요.
# # 즉, 이를 함수로 작성해보면
# N의 길이의 배열에서 더하거나 뺀 모든 경우의 수는
# N -1 의 길이의 배열에서 마지막 원소를 더하거나 뺀 경우의 수를 추가하면 된다는 소리입니다.
# [2, 3]을 배치하는 경우의 수에서
# 맨 마지막 원소인 1을 더하냐 빼느냐에 따라서 [2, 3, 1]의 경우의 수를 구할 수 있다.
#
# 이런 식으로 반복되는 구조를 나타내 주기 위한 방법으로 우리는 재귀함수를 썼었죠.
#
#
# 3. 2 - 3 + 1 = 0 # 타겟!
# 4. -2 + 3 + 1 = 2
# 5. 2 - 3 - 1 = -2
# 6. -2 + 3 - 1 = 0
# 7. -2 - 3 + 1 = -4
# 8. -2 - 3 - 1 = -6

#result = []  -> 아래 함수의 all_ways로 변환    # 최종적인 합계를 저장해주기 위해서 result라는 배열을 만들어줍니다.

def get_count_of_ways_to_target_by_doing_plus_or_minus(array, target):
    all_ways = []

    def get_all_ways_by_doing_plus_or_minus(array, current_index, current_sum):
        if current_index == len(array):     # current_index가 우리가 입력해준 배열의 길이만큼 왔다면 탈출을 해줘야 합니다.
            all_ways.append(current_sum)      # result라는 배열에다가 append로 우리가 지금까지 구해온 값이 몇이야?
            return
        print("current_index is", current_index, current_sum)
        get_all_ways_by_doing_plus_or_minus(array, current_index + 1, current_sum + array[current_index])   # 배열에 다음 인덱스를 받고 그리고 나서 추가된 인덱스번째 원소를 더하거나
        get_all_ways_by_doing_plus_or_minus(array, current_index + 1, current_sum - array[current_index])   # 혹은 빼거나 하는 형태로 두 가지 경우로 수로 나눠지게 됩니다.

    get_all_ways_by_doing_plus_or_minus(array, 0, 0)    # 여기에서 마찬가지로 맨 처음 재귀 함수를 호출해줘야겠죠.
    print("all_ways is", all_ways)

    target_count = 0

    for way in all_ways:
        if target == way:
            target_count += 1

    return target_count

print(get_count_of_ways_to_target_by_doing_plus_or_minus(numbers, target_number))  # 5를 반환해야 합니다!