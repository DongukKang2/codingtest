#class Node:
#    def __init__(self, data):
#        self.data = data
#        self.next = None

# 5을 가진 Node 를 만드려면 아래와 같이 하면 됩니다!
#first_node = Node(5) # 현재는 next 가 없이 하나의 노드만 있습니다. [3]
#second_node = Node(12) # 그리고 [12]를 들고 있는 노드를 만듭니다.
#first_node.next = second_node # 그리고 [5]의 next를 [12]로 지정합니다. [5] -> [12]

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self, value):
        self.head = Node(value) # head 에 시작하는 Node를 연결합니다.

    def append(self, value):    # LinkedList 가장 끝에 있는 노드에 새로운 노드를 연결합니다.
        cur = self.head
        while cur.next is not None: # cur의 다음이 끝에 갈 때까지 이동합니다.
            cur = cur.next
        cur.next = Node(value)

linked_list = LinkedList(5)
linked_list.append(12)
# 이렇게 되면 5 -> 12 형태로 노드를 연결한 겁니다!
linked_list.append(8)
# 이렇게 되면 5 -> 12 -> 8 형태로 노드를 연결한 겁니다!
print(linked_list.head.data)


