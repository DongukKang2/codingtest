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

# Q. LinkedList의 모든 원소를 출력하시오.
    def print_all(self):
        # 노드를 따라가면서 값을 출력해야합니다.
        # head에 저장되어 있는 노드를 cur이라는 변수에 담고, cur의 data를 출력합니다.
        cur = self.head
        # 그리고 cur의 next 값을 cur에 대입하고 그 값을 출력합니다.
        # 이 과정을 cur이 None이 아닐때까지 반복하면 됩니다!
        while cur is not None:
            print(cur.data)
            cur = cur.next

# Q.  링크드 리스트에서 index번째 원소를 반환하시오.
    def get_node(self, index):
        cur = self.head
        cur_index = 0

        while cur_index != index:
            cur = cur.next
            cur_index += 1

        return cur

# Q.  링크드 리스트에서 index번째 원소를 추가하시오.
    def add_node(self, index, value):
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        prev_node = self.get_node(index-1)
        next_node = prev_node.next
        prev_node.next = new_node
        new_node.next = next_node

# Q.  링크드 리스트에서 index번째 원소를 제거하시오.
    def delete_node(self, index):
        # 0의 경우에 어떻게 될까?라는 걱정을 해주셔야 합니다. get_node(-1)이 호출되면 동작하지 않게 합니다!
        if index == 0:
            self.head = self.head.next
            return
        
        # index 번째 원소에 cur을 넣기
        # cur에 해당하는 원소를 삭제
        node = self.get_node(index - 1)
        node.next = node.next.next


linked_list = LinkedList(5)
linked_list.append(12)
linked_list.print_all()