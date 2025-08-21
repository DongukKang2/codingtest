# palindrome(회문)인지 아닌지 확인하는 방법을 재귀함수로 푸는 방법
from math import factorial

input = "abcba"

# 재귀함수는 문제의 범위를 조금씩 좁혀나가는 거에요.

# count_down 60 -> 59 .. 58 ..
#
# factorial(n) -> factorial(n-1) ->factorial(1)

# v   v
#  v v
#   v
# abcba
# bcb
# v         v
# 소주만병만주소

# v      v
# 주만병만주

# v   v
# 만병만

# v
# 병

def is_palindrome(string):  #소주만병만주소
    if string[0] != string[-1]:     # 탈출조건(맨앞과 맨뒤가 일치해야한다)
        return False
    if len(string) <= 1:    # 문자열의 길이가 1보다 작다라고 한다면 True이다. 라는 조건을 추가해줘야합니다.
        return True
    return is_palindrome(string[1:-1])     #주만병만주

print(is_palindrome(input))