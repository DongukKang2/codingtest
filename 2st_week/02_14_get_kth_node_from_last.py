# Q1. ✍️ 링크드 리스트 끝에서 K 번째 값 출력하기
# Q. 링크드 리스트의 끝에서 K번째 값을 반환하시오.
# [6] -> [7] -> [8] # 이런 링크드 리스트가 입력되었을 때,
#                   # 끝에서 2번째 값은 7을 반환해야 합니다!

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

    # def get_kth_node_from_last(self, k):    # 한 바퀴를 돌면서 길이를 알아낸 다음 그 길이에서 k만큼의 값을 뺀 순서의 노드를 반환하도록 해보겠습니다.
    #     length = 1  # lenght를 1이라고 먼저 초기화해보겠습니다. 시작노드의 길이를 세기 위해서
    #     cur = self.head     # cur node를 정의합니다.
    #
    #     while cur.next is not None: # 언제까지 반복할 거냐면 cur 노드의 다음 노드가 none이 아닐 때까지
    #         cur = cur.next  # 그때까지 cur node는 한 칸씩 이동을 시켜줍니다.
    #         length += 1     # 그때마다 길이는 하나씩 길어져 간다.
    #
    #     print("length is", length)  # 이 상태에서 길이를 알 수 있습니다.
    #     end_length = length - k     # 가고 싶은 node가 end_length라는 변수에 length에서 k만큼 뺀 길이만큼 이동하고 싶습니다.
    #     cur = self.head     # 이 cur 노드를 끝까지 이동하는 것이 아니라 end_length까지만큼만 이동하도록 만들고 싶어요. 그러면 cur 노드는 다시 처음으로 옵니다.
    #
    #     for i in range(end_length): # 이 상태에서 cur노드를 end_length까지만 이동을 시켜줄 겁니다.
    #         cur = cur.next
    #     return cur

    def get_kth_node_from_last(self, k):    # 한 바퀴를 돌면서 길이를 알아낸 다음 그 길이에서 k만큼의 값을 뺀 순서의 노드를 반환하도록 해보겠습니다.
        slow = self.head
        fast = self.head

        for i in range(k):
            fast = fast.next

        while fast is not None:
            slow = slow.next
            fast = fast.next

        return slow
# 첫 번째 방법
# 1. 우선 모든 linkedlist의 길이를 구한다.
# 2. linkedList의 길이에서 k 만큼 빼고, 그만큼 이동시킨다.
# 3. 그 노드를 반환한다.

# 우리는 지금까지 처음부터 cur이 시작했는데, 지금 문제는 끝에서 앞에 있는 cur을 찾아야 한다.
# head
#        cur
# [6] -> [7] -> [8]
# [6] -> [7] -> [8]

# 두 번째 방법
# 1. slow와 fast를 간격을 2로 만든다.
# 2. fast의 노드가 끝이 나올 때까지 이동시킨다.
# 3. 이때, slow에 있는 노드를 반환한다.
# 두 번째 방법도 시간복잡도는 N으로 같습니다.

# head
# slow          fast
#       slow          fast
#               slow          fast
# [6] -> [7] -> [8] -> [9] -> [10]



linked_list = LinkedList(6)
linked_list.append(7)
linked_list.append(8)

print(linked_list.get_kth_node_from_last(2).data)  # 7이 나와야 합니다!