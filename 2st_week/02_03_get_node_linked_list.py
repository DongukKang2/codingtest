from wsgiref.validate import header_re


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self, value):
        self.head = Node(value)

    def append(self, value):
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = Node(value)

    def print_all(self):
        cur = self.head
        while cur is not None:
            print(cur.data)
            cur = cur.next

# 링크드 리스트 원소 찾기
# [5] -> [12] -> [7]
    def get_node(self, index):
        cur = self.head
        cur_index = 0

        while cur_index != index:   # cur_index가 index와 같은 값이 아닐 때까지 이동을 해야하니까
            cur = cur.next          # while 조건문에 이 값이 아닐 때까지 반복하도록 만듭니다. 그리고 current 변수를 하나하나 이동시켜줍니다.
            cur_index += 1          # 그리고 cur_index에도 plus 1을 해줘야겠죠.

        return cur

linked_list = LinkedList(5)
linked_list.append(12)

print(linked_list.get_node(0).data) # -> 5를 들고 있는 노드를 반환해야 합니다!
print(linked_list.get_node(1).data)

# 링크드 리스트 원소 추가하기
# 0       1       2      3
# [5] -> [12] -> [7] -> [8]

# 1번째 인덱스에 7을 추가해줘
# 0       1       2      3      4
# [5] -> [7] -> [12] -> [7] -> [8]
