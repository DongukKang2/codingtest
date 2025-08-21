# 001 숫자의 합 구하기
# N개의 숫자가 공백 없이 써 있다. 이 숫자를 모두 합해 출력하는 프로그램을 작성하시오.

# 입력
# 1번째 줄에 숫자의 개수 N(1<=N<=100), 2번째 줄에 숫자 N개가 공백 없이 주어진다.
# 출력
# 입력으로 주어진 숫자 N개의 합을 출력한다.
n = input()
numbers = list(input())
sum = 0

for i in numbers:
    sum = sum + int(i) # numbers에 있는 각 자리 수를 가져와 더하기

print(sum)