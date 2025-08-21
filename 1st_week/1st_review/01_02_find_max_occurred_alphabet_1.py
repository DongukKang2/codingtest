# Q.  다음과 같은 문자열을 입력받았을 때, 어떤 알파벳이 가장 많이 포함되어 있는지 반환하시오.
# (단 최빈값을 가진 알파벳이 여러개일 경우 알파벳 순서가 가장 앞에 위치한 알파벳을 출력하시오)

# 1. a,b,c 처럼 문자가 해당 문자열에 얼마나 있는지 파악하고, 그 개수가 가장 크다면 반환해줘야 하는 값을 그 알파벳으로 변환한다.
# a -> hello my name is dingcodingco -> 1 max_occurrence = 1, max_alphabet = a
# b -> hello my name is dingcodingco -> 0 max_occurrence = 1, max_alphabet = a
# c -> hello my name is dingcodingco -> 2 max_occurrence = 2, max_alphabet = c

def find_max_occurred_alphabet(string):
    alphabet_array = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o"
    ,"p", "q", "r", "s", "t", "u", "v", "x", "y", "z"]

    max_occurrence = 0      # 여기서 max_occurrence를 초기화 해줌
    max_alphabet = alphabet_array[0]    # alphabet_array의 첫번째 원소를 넣어줌

    for alphabet in alphabet_array: # 알파벳을 순회
        occurrence = 0              # 각각 몇 번 나왔는지를 저장할 수 있는 변수인 occurrence라는 변수를 둠
        for char in string:         # 입력받은 문자열에서 각각 문자를 뽑은 다음
            if char == alphabet:    # 해당 문자가 알파벳과 동일하다면 occurrence를 증가시킴
                occurrence += 1
        # print("alphabet: ", alphabet, "occurrence : ", occurrence) 헷갈릴 때는 print로 지금까지 작업한 걸 확인해줌

        if occurrence > max_occurrence:     # 이럴 때 occurrence라는 변수 값이 max_occurrence보다 크다면
            max_alphabet = alphabet         # max_alphabet은 해당 alphabet으로 업데이트할 수 있습니다.
            max_occurrence = occurrence     # max_occurrence 또한 현재 occurrence로 업데이트를 해줘야합니다

    return max_alphabet           # 그리고 최종적으로 모든 알파벳들을 다 돌았을 때 나온 max_alphabet이 저희가 원하는 값이 되겠죠

print("정답 = i 현재 풀이 값 =", find_max_occurred_alphabet("hello my name is dingcodingco"))
print("정답 = e 현재 풀이 값 =", find_max_occurred_alphabet("we love algorithm"))
print("정답 = b 현재 풀이 값 =", find_max_occurred_alphabet("best of best youtube"))