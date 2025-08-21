# Q. 정수를 입력 했을 때, 그 정수 이하의 소수를 모두 반환하시오.
# 소수는 자신보다 작은 두 개의 자연수를 곱하여 만들 수 없는 1보다 큰 자연수이다.

# if 3 > 2:
#    print(1)
# else:
#     print(2)
# 이런 식으로 특정 반복문이 있을 때 모두 돌았는지 안 돌았는지를 체크하고 싶을 때
# for-else 문을 쓴다.

# for x in ["맨유", "맨유", "아스날", "맨유"]:
#    if x != "맨유":
#        break
# else:
#     print("모두 맨유 팬이시군요. 제가 맥주를 쏘겠습니다.")

input = 20

# 소수는 자기 자신과 1외 에는 아무것도 나눌 수 없다.
def find_prime_list_under_number(number):
    prime_list = []

    # 2~20 까지 찾아서 이것들이 소수인가? 소수라면 prime_list에 넣어라!
    for n in range(2, number+1): # 2~n 까지의 숫자들이 n에 들어가는 것을 반복한다.
    # 이것들이 소수인가? 소수라면 prime_list에 넣어라!
        for i in range(2, n): # 2부터 n-1까지를 i에 들어가는 것을 반복한다.
            if i * i <= n and n % i == 0:    # n = 2, 3, 4, ... 20
                break         # n = 2 i = x -> 얘는 아무 일도 안 일어나고 for 문에 들어감
        else:       # 나누었을 때 아무 일도 일어나지 않았다면 소수를 의미합니다. # n = 3 i = 2 -> 얘는 아무일도 안일어나고 for 문 들어감.
            prime_list.append(n)     # n = 4 i = 3, 2 -> break 문이 수행되어 prime_list에 들어가지 않음.

    return prime_list

# 이 코드는 효율적이지 않습니다. 왜냐하면
# 2와 3으로 나눠지지 않으면 6, 8, 9 등으로도 나눠지지 않습니다.
# 따라서 n보다 작음 모두 소수랑만 나눠보면 됩니다.
# 아직도 더 효율적인 방법이 존재합니다.
# N의 제곱근보다 크지 않은 어떤 소수로도 나누어 떨어지지 않는다.
# i * i <= n 까지만 나눠보면 됨.
# 여기서 배워야할 건 어떤 알고리즘이든 한 번 더 개선할 수 있는 요인은 있을 수도 있다
result = find_prime_list_under_number(input)
print(result)