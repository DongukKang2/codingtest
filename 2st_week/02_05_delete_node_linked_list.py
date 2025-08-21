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

    def add_node(self, index, value):
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        prev_node = self.get_node(index - 1)    # -1이 나온다면 항상 0이 입력된다면 어떻게 될 지 생각해봐야합니다.
        next_node = prev_node.next
        prev_node.next = new_node      # [5] -> [7]
        new_node.next = next_node       # [7] -> [12]

    def delete_node(self, index):
        if index == 0:
            self.head = self.head.next
            return
        # index - 1 번째 칸을 우선 구할거에요.
        prev_node = self.get_node(index - 1)
        index_node = self.get_node(index)
        # prev  index  next
        # [7] -> [5] -> [6] -> [12] -> [8]
        prev_node.next = index_node.next


linked_list = LinkedList(5)
linked_list.append(12)
linked_list.append(8)
linked_list.print_all()

# ["자갈"] -> ["흑연"] -> ["밀가루"] -> ["우편"]
#            index -1     index     index + 1
# ["자갈"] -> ["흑연"] -> ["우편"]


# [5] -> [12] -> [8]
# head
# cur -> new_node -> next_node
# [5] -> [6] -> [12] -> [8]

#       head
# head
# head -> prev_head
# [7]  ->  [5] -> [6] -> [12] -> [8]



linked_list.add_node(1, 6)
linked_list.print_all()

linked_list.add_node(0,7)
# [7] -> [5] -> [6] -> [12] -> [8]
linked_list.print_all()

linked_list.delete_node(1)
linked_list.print_all()


# head
#       head 맨 앞을 제거할 경우 다음 숫자를 head로 만들면 됨.
# [7] -> [6] -> [12] -> [8]
linked_list.delete_node(0)
# [6] -> [12] -> [8]
linked_list.print_all()


# ["자갈"] -> ["밀가루"] -> ["우편"]

# ["흑연"]

# 1. ["자갈"] -> ["흑연"]     ["밀가루"] -> ["우편"]
# 2. ["자갈"] -> ["흑연"] -> ["밀가루"] -> ["우편"]


# 링크드 리스트 원소 추가하기
# 0       1       2      3
# [5] -> [12] -> [7] -> [8]

# 1번째 인덱스에 7을 추가해줘
# 0       1       2      3      4
# [5] -> [7] -> [12] -> [7] -> [8]
#    head
         #  next_node
# 0. [5] -> [12] -> [7] -> [8]
# 1. [5] -> [7]  [12] -> [7] -> [8]
# 2. [5] -> [7] -> [12] -> [7] -> [8]