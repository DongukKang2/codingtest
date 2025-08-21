# 002 평균구하기
# 세준이는 자기 점수 중 최댓값을 고르고 M이라고 한다.
# 그리고 나머지 점수를 / M*100으로 고쳤다.
# 이런 방식으로 새로운 점수 평균을 구하는 프로그램을 작성하시오.
def solve_average():
    n = int(input())
    mylist = list(map(int, input().split()))
    mymax = max(mylist)
    total = sum(mylist)

    return total*100 / mymax / n

print(solve_average())