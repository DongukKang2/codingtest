def find_max_occurred_alphabet(string):
    # alphabet 별로 횟수를 담을 배열을 만들기
    alphabet_occurrence_array = [0] * 26
    # 배열을 돌면서 각 문자를 string에 추가함
    for char in string:
        # 만일 문자가 숫자가 아니라면 다음 번으로 넘어간다.
        if not char.isalpha():
            continue
        # 문자 - 97을 해서 알파벳을 순서에 맞게 넣는다.
        arr_index = ord(char) - ord('a')
        alphabet_occurrence_array[arr_index] += 1

    # 다음으로 가장 빈도수가 큰 알파벳을 찾아준다.
    max_occurrence = 0
    max_alphabet_index = 0
    # alphabet 나오는 횟수 배열까지 돌려준다.
    for index in range(len(alphabet_occurrence_array)):
        # 배열 인덱스별로 나온 수를 alphabet 발생횟수로 저장한다.
        alphabet_occurrence = alphabet_occurrence_array[index]
        # 알파벳 출연 횟수가 max_occurrence 보다 크면 그 횟수가 max_occurrence가 된다.
        if alphabet_occurrence > max_occurrence:
            max_occurrence = alphabet_occurrence
            max_alphabet_index = index
    # 그리고 문자(가장 큰 배열과 ord('a')를 더하면 아스키코드 숫자가 된다.
    return chr(max_alphabet_index + ord('a'))
# 그럼 아스키 코드까지 return한 find_max_occurred_alphabet 을 결과값으로 가져온다.
result = find_max_occurred_alphabet
print("정답 = i 현재 풀이 값 =", result("hello my name is dingcodingco"))
print("정답 = e 현재 풀이 값 =", result("we love algorithm"))
print("정답 = b 현재 풀이 값 =", result("best of best youtube"))