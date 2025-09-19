# 1번부터 N번까지 N 명의 사람이 원을 이루며 앉아있고 양의 정수이다.
# 이제 순서대로 K번째 사람들을 제거한다.
# 한사람이 제거되면 남은 사람들로 이루어진 원을 따라 이 과정을 계속해 나간다.
# 이 과정은 N명의 사람이 모두 제거될 때까지 계속된다.
# 원에서 사람들이 제거되는 순서를 (N, K) - 요세푸스 순열이라고 한다.
# 예를 틀어 (7, 3) - 요세푸스 순열을 구하는 프로그램을 작성하시오.
# BOJ 1158

#cur
#[0] > [1] > [2] > [3] > [4] > [5] > [6]
#      cur
#[0] > [1] > [2] > [3] > [4] > [5] > [6]

def josephus_problem(n, k):
    # 1. 결과를 담을 배열을 만든다.
    result_arr = []
    # 2. 다음 index는 k-1번째이다. 사람들 배열은 1부터 n까지 만든다.
    next_index = k - 1
    people_arr = list(range(1, n + 1))
    while people_arr:
        result = people_arr.pop(next_index)
        result_arr.append(result)
        # 3. 만일 배열이 0이 아니라면 k-1번째 인덱스를 더하고 전체 범위의 반을 나눠준다.
        if len(people_arr) != 0:
            next_index = (next_index + (k - 1)) % len(people_arr)
    print("<", ", ".join(map(str, result_arr)), ">", sep='')

n, k = map(int, input().split())
josephus_problem(n, k)