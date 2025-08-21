# ascii code
# 컴퓨터를 통해서 문자를 저장하고 싶은데
# 컴퓨터는 오로지 숫자밖에 저장할 수 없으니
#
# 문자를 나타내기로 약속한 숫자들을 정해놓은 것이고
# 그 숫자(코드)들을 바로 ASCII 코드라고 한다.

#'a~z'
# [0] -> 'a'
# [1] -> 'b'
# [25] -> 'z'

# print(ord('a') - 97)
# print(ord('b') - 97)
# print('a')

# 1번째 인덱스에 무슨 알파벳을 넣은건지를 알고 싶어
# -> chr  아스키코드를 넣어주면 숫자로 역연산을 해줌
# print(chr(97))

# dingcodingco
# d -> 3
# print(ord('d') - ord('a'))
# index = ord('d') - ord('a')