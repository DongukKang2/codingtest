# 수학 공식으로 문제를 풀 때는 수학적으로 먼저 풀어본다
# 3! = 3 * 2 * 1

# factorial(n) = n * factorial(n-1)
# factorial(n-1) = n-1 * factorial(n-2)


def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n-1)


print(factorial(5))