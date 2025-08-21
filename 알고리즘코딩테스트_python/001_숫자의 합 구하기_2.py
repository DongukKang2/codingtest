def numbers_sum():
    n = int(input())
    numbers = list(input())
    sum = 0

    for i in numbers:
        sum = sum + int(i)

    return sum

print("정답은", numbers_sum())