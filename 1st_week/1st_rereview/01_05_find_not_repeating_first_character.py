input = "abadabac"

def find_not_repeating_first_character(string):
    # 일단 아스키 코드가 나오니까 26개 배열을 만들기
    alphabet_occurrence_array = [0] * 26

    # 그리고 횟수를 채우기
    for char in string:
        if not char.isalpha():
            continue
        arr_index = ord(char) - ord('a')
        alphabet_occurrence_array[arr_index] += 1

    not_repeating_character_array = []
    for index in range(len(alphabet_occurrence_array)):
        alphabet_occurrence = alphabet_occurrence_array[index]

    # 그리고 빈도수가 1인 알파벳들 중에서 string 에서 뭐가 먼저 나왔는지를 찾아본다.
        if alphabet_occurrence == 1:
            not_repeating_character_array.append(chr(index + ord("a")))

    for char in string:
        if char in not_repeating_character_array:
            return char
    return "_"

    # 그리고 다시 한 번 문자열을 돌면서 해당 문자가 발견된다면 그 값을 반환하기
    # 이 때, 1의 빈도수를 가진 인덱스를 알파벳으로 변환해서 not_repeating_character_array에 저장하기
    # 그리고 입력된 문자열 내에서 반복되지 않는 첫번째 문자를 찾아서 반환해줘야 하기 때문에 string을 다시 반복해서 돌면서 첫 번째 반복되지 않는 문자를 반환하기


result = find_not_repeating_first_character
print("정답 = d 현재 풀이 값 =", result("abadabac"))
print("정답 = c 현재 풀이 값 =", result("aabbcddd"))
print("정답 =_ 현재 풀이 값 =", result("aaaaaaaa"))