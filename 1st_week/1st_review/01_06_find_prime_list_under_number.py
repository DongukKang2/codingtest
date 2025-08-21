# Q. 정수를 입력 했을 때, 그 정수 이하의 소수를 모두 반환하시오.
# 소수는 자신보다 작은 두 개의 자연수를 곱하여 만들 수 없는 1보다 큰 자연수이다.

# 20이 입력된다면, 아래와 같이 반환해야 합니다!
input = 20


def find_prime_list_under_number(number):
# 1. 입력하는 숫자까지 0부터 배열을 만듬.
    numbers = list(range(number + 1))
    prime_list = []
    for i in range(2, number + 1):
        is_prime = True
# 2. 만들고 그 숫자를 앞에 숫자로 나눠봄.
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break
# 3. 1을 제외하고 나눠지지 않는 숫자를 따로 모음.
        if is_prime:
            prime_list.append(i)
# 4. 따로 모은 숫자를 return함.
    return prime_list

result = find_prime_list_under_number(input)
print(result)