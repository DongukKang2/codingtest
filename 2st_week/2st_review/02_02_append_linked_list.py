class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self, value):
        self.head = Node(value) # head 에 시작하는 Node를 연결합니다.

    def append(self, value): # LinkedList 가장 끝에 있는 노드에 새로운 노드를 연결합니다.
        cur = self.head
        while cur.next is not None: # cur 의 다음이 끝에 갈 때까지 이동
            cur = cur.next
        cur.next = Node(value)

linked_list = LinkedList(5)
linked_list.append(12)
linked_list.append(8)


# 현재 LinkedList는 (5)만 존재합니다!
