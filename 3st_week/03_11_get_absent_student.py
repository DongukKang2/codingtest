# 16) 출석체크
# Q. 오늘 수업에 많은 학생들이 참여했습니다. 단 한 명의 학생을 제외하고는 모든 학생이 출석했습니다.
# 모든 학생의 이름이 담긴 배열과 출석한 학생들의 배열이 주어질 때, 출석하지 않은 학생의 이름을 반환하시오.

all_students = ["나연", "정연", "모모", "사나", "지효", "미나", "다현", "채영", "쯔위"]
present_students = ["정연", "모모", "채영", "쯔위", "사나", "나연", "미나", "다현"]

# 1. 2중 반복문입니다. O(N^2)
# for student in all_students: O(N)
    # is_present = False
    # for present_student in present_students:    # present_students를 다 뒤져가면서 존재하는지 아닌지를 파악하는 것입니다. O(N)
    #     if student == present_student:  # 그래서 student가 present_students 중에 하나라도 존재한다면
    #         is_present = True           # is_present는 True겠죠
    # if not is_present:      # 반복문을 끝낸 다음. is_present가 True라면 해당 학생은 출석한 것이고 False라면 결석한 것이므로
    #     return student      # 해당 학생이 출석을 안 한 학생이겠죠.

# 2. 정렬 -> O(NlogN)
# O(NlogN)
# 정렬 이후에
# O(N)
# 하나하나 원소들을 보면서 존재하지 않는 학생을 찾으면 결석한 친구를 찾을 수 있음.

# 3. Dictionary, Hash table O(N)
# O(N) * 학생 등록 최선 1
# all_students 들을 돌면서, hash table 의 키값에 해당 학생들을 동록한다.
# O(N) * 1
# present_students 를 돌면서 hash table 의 키값의 값을 제거한다.
# 그리고 나서 남아있는 hash table 의 키 값에 해당하는 학생이 결석한 학생이다.

def get_absent_student(all_array, present_array):
    dict = {}
    for student in all_array:
        dict[student] = True # 아무값을 넣어도 상관없음

    for present_student in present_array:
        del dict[present_student]

    for key in dict.keys():
        return key

print(get_absent_student(all_students, present_students))

print("정답 = 예지 / 현재 풀이 값 = ",get_absent_student(["류진","예지","채령","리아","유나"],["리아","류진","채령","유나"]))
print("정답 = RM / 현재 풀이 값 = ",get_absent_student(["정국","진","뷔","슈가","지민","RM"],["뷔","정국","지민","진","슈가"]))