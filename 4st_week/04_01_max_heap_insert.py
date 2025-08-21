# Q. 맥스 힙은 원소를 추가한 다음에도 맥스 힙의 규칙을 유지해야 한다.
# 맥스 힙에 원소를 추가하시오.

class MaxHeap:
    def __init__(self):
        self.items = [None]

    def insert(self, value):
        # 구현해보세요!
        # 1. 원소를 맨 끝에 추가합니다.
        self.items.append(value)
        #          cur
        #    0   1  2
        # [None, 4, 9]

        #       cur
        #    0   1  2
        # [None, 9, 4]
        cur_index = len(self.items) - 1

        while cur_index != 1:   # 1인 경우에는 root node 라 더 비교할 게 없음. 올라갈 일이 없음.
            # 2. 부모 노드랑 비교해서 내가 더 크다면 위치를 바꾼다.
            parent_index = cur_index // 2
            #        p cur
            #    0   1  2
            # [None, 9, 4]

            #        p cur
            #    0   1  2
            # [None, 4, 1]

            if self.items[cur_index] > self.items[parent_index]:
                self.items[cur_index], self.items[parent_index] = self.items[parent_index], self.items[cur_index]
            else:
                break
        return

#       8      Level 0
#     6   3    Level 1
#    4 2 5     Level 2    # -> 이진 트리 O 완전 이진 트리 O
#
#   0    1  2  3  4  5  6
# [None, 8, 3, 2, 4, 2, 5]




max_heap = MaxHeap()
max_heap.insert(3)
#       3      Level 0
# -> [None, 3]
max_heap.insert(4)
# 1. 맨 뒤에다가 원소를 넣는다.
# 2. 부모와 비교해서 자기가 높으면 바꾼다
# 3. 2의 과정을 부모가 더 크거나 루트 노드에 달했을때까지 반복한다.
# 1. 맨 뒤에 넣는다.
#       3      Level 0
#     4        Level 1
#       0   1  2
# -> [None, 3, 4]
# 2. 부모와 비교합니다.
#       3      Level 0
#     4        Level 1

#       4      Level 0
#     3        Level 1
# -> [None, 4, 3]
# 3. 반복을 끝냅니다.
#       4      Level 0
#     3        Level 1
# [None, 4, 3]

max_heap.insert(2)
#       4      Level 0
#     3  2     Level 1
# [None, 4, 3, 2]

max_heap.insert(9)
#    0   1  2  3  4
# [None, 4, 3, 2, 9]
#       4      Level 0
#     3  2     Level 1
#    0         Level 2


#       4      Level 0
#     9  2     Level 1
#    3         Level 2
#    0   1  2  3  4
# [None, 4, 9, 2, 3]

#       4      Level 0
#     9  2     Level 1
#    3         Level 2
# [None, 4, 9, 2, 3]
print(max_heap.items)  # [None, 9, 4, 2, 3] 가 출력되어야 합니다!