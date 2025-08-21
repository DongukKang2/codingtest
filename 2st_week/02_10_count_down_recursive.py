# Q. 60에서 0까지 숫자를 출력하시오.

def count_down(number):
    if number < 0:      # 이런 식으로 재귀함수를 사용하기 위해서는 항상 탈출 코드를 작성해줘야 한다.
        return

    print(number)          # number를 출력하고
    count_down(number - 1) # count_down 함수를 number - 1 인자를 주고 다시 호출한다!


count_down(60)