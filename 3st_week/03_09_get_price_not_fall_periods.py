# Q.
# 초 단위로 기록된 주식가격이 담긴 배열 prices가 매개변수로 주어질 때,
# 가격이 떨어지지 않은 기간은 몇 초인지를 return 하도록 함수를 완성하세요.

prices = [1, 2, 3, 2, 3]
answer = [4, 3, 1, 1, 0]

# 예를 들어서 0번째 인덱스인 1의 경우 오른쪽 방향으로 주식가격을 보면서
# 가격이 떨어졌는지 여부를 파악하게 됩니다.
#    -> -> -> ->
# [1, 2, 3, 2, 3] (전부 안떨어졌으니까 4초!)
#
# 1번째 인덱스인 2의 경우 오른쪽 방향으로 주식가격을 보면서
# 가격이 떨어졌는지 여부를 파악하게 됩니다.
#       -> -> ->
# [1, 2, 3, 2, 3] (전부 안떨어졌으니까 3초!)
#
# 2번째 인덱스인 3의 경우 오른쪽 방향으로 주식가격을 보면서
# 가격이 떨어졌는지 여부를 파악하게 됩니다.
#          ->
# [1, 2, 3, 2, 3] (1초 뒤에 떨어졌으니까 1초)
#
# 3번째 인덱스인 2의 경우 오른쪽 방향으로 주식가격을 보면서
# 가격이 떨어졌는지 여부를 파악하게 됩니다.
#             ->
# [1, 2, 3, 2, 3] (전부 안떨어졌으니까 1초)
#
# 4번째 인덱스인 3의 경우에는 마지막이라서 0초간 안 떨어집니다.
# [1, 2, 3, 2, 3]


#   v v v v
# 0 1 2 3 4
#
#     v v v
# 0 1 2 3 4
#
#       v v
# 0 1 2 3 4
#
#         v
# 0 1 2 3 4
#
# 1234
# 234
# 34
# 4
#  0  1  2  3
# [1, 2, 3, 2, 3]

#  i  j
#  0  1  2  3  4
# [1, 2, 3, 2, 3]


def get_price_not_fall_periods(prices):
    result = [0] * len(prices)  # 얼마만큼 기간동안 떨어지지 않은 것을 보여줘야되기 때문에 prices의 길이만큼 0을 초기화해서 result라는 배열을 만들어 줍니다.

    for i in range(0, len(prices) - 1, 1):
        price_not_fall_period = 0
        for j in range(i + 1, len(prices), 1):
            if prices[i] <= prices[j]:
                price_not_fall_period += 1
            else:
                price_not_fall_period += 1
                break
        result[i] = price_not_fall_period

    return result


print(get_price_not_fall_periods(prices))

print("정답 = [4, 3, 1, 1, 0] / 현재 풀이 값 = ", get_price_not_fall_periods(prices))
print("정답 = [6, 2, 1, 3, 2, 1, 0] / 현재 풀이 값 = ", get_price_not_fall_periods([3, 9, 9, 3, 5, 7, 2]))
print("정답 = [6, 1, 4, 3, 1, 1, 0] / 현재 풀이 값 = ", get_price_not_fall_periods([1, 5, 3, 6, 7, 6, 5]))