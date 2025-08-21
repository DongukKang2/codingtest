# Q.  다음과 같은 문자열을 입력받았을 때, 어떤 알파벳이 가장 많이 포함되어 있는지 반환하시오.
# (단 최빈값을 가진 알파벳이 여러개일 경우 알파벳 순서가 가장 앞에 위치한 알파벳을 출력하시오)


# 2. [0 * 26] 각 알파벳의 빈도수를 저장한 배열을 만든다.
# 그리고 문자열을 돌면서 해당 문자가 알파벳이라면, 알파벳을 인덱스화 시켜서 알파벳의 빈도수를 업데이트 한다.
# a -> 0번째 인덱스 값을 올리고, z가 나왔다면 가장 마직막인 25번째 인덱스의 값을 추가해라.

def find_max_occurred_alphabet(string):
    alphabet_occurrence_array = [0] * 26

    for char in string:     # 문자들을 순회하면서 문자가 알파벳이 아닌지 여부를 파악
        if not char.isalpha():      # 알파벳이 아닌 지 먼저 검사
            continue                # 알파벳이 아니라면 continue로 날려줍니다
        arr_index = ord(char) - ord('a')    # 0,1로 치환하기 위해 ascii code를 사용해줌.
        alphabet_occurrence_array[arr_index] += 1   # 빈도수 배열에 인덱스로 찾아가서 해당 값을 추가해줍니다.
    # print("alphabet_occurrence_array is", alphabet_occurrence_array) 여기서는 빈도수를 담은 배열까지 알 수 있음. 다음으로 빈도수에서 어떤 알파벳이 큰지 궁금함

    max_occurrence = 0
    max_alphabet_index = 0
    for index in range(len(alphabet_occurrence_array)):     # 빈도수를 담은 배열을 순회하면서 어떤 값이 최고의 값인지 인덱스는 몇인지 알고 싶음. 그래서 alphabet_occurrence_array만큼 순회함
        alphabet_occurrence = alphabet_occurrence_array[index]  # 그러면 alphabet_occurrence_array의 index번째 값을 구하면 원소의 occurrence의 값을 알 수 있음
        if alphabet_occurrence > max_occurrence:        # alphabet_occurrence 값이 max_occurrence 갑보다 큰 지 확인해줌. 크다면
            max_occurrence = alphabet_occurrence        # max_occurrence 값이 max_occurrence 값이 됨
            max_alphabet_index = index          # 마찬가지로 max_alphabet_index도 현재 index 값으로 업데이트 됨
    # print("max_alphabet_index is", max_alphabet_index) # 그럼 8임을 알 수 있고 i라는 문자로 변환시켜야 함
    return chr(max_alphabet_index + ord('a'))   # chr(97)을 사용하면 숫자를 문자로 변환시킬 수 있음

result = find_max_occurred_alphabet
print("정답 = i 현재 풀이 값 =", result("hello my name is dingcodingco"))
print("정답 = e 현재 풀이 값 =", result("we love algorithm"))
print("정답 = b 현재 풀이 값 =", result("best of best youtube"))