# Q. 다음과 같이 문자열이 입력되었을 때, 회문이라면 True 아니라면 False 를 반환하시오.
# "abcba" # True
# 코드스니펫
input = "abcba"

# v   v
#  v v
#   v
# abcba

def is_palindrome(string):
    n = len(string)     # 먼저 문자열의 길이를 구함
    for i in range(n):  # 그리고 문자열의 길이만큼 반복을 하는데, i = 0 ~ n-1 값이 들어감
        if string[i] != string[n - 1 - i]:  # string[i]와 string[n-1-i]의 값과 동일한지 아닌지 비교하고 싶음
            return False
    return True


print(is_palindrome(input))