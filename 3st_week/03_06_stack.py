class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# [3] -> [4] -> [5]
#
# 1. 한 곳에서만 자료를 넣고 뺄 수 있다.
# 2. LIFO -> Last in first out. 가장 마지막에 넣은 게 제일 빨리 나온다.
#
# [4] -> [3]

# 링크드 리스트의 개념으로 보면
# head
# [4]
#
# 3을 추가해줘!
# head
# [3] -> [4]
#
# 맨 위에 있는 값만 알면 됨.
# 1. push 함수에서 맨 위에 값을 넣을 거고
# 2. pop 함수에서 맨 위의 값을 뺄거고
# 3. peek 함수에서 맨 위의 값을 볼거에요.
#
# 5를 추가해줘!
# head
# [5] -> [3] -> [4]
#
# pop() 함수 호출! 맨 위의 값을 빼줘
# head
# [3] -> [4]


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def peek(self): # head에 있는 값을 반환하는 함수
        if self.is_empty():
            return "stack is Empty"
        return self.head.data
    # isEmpty 기능 구현
    def is_empty(self):
        return self.head is None

stack = Stack()     # 스택이라는 자료 구조를 초기화해서 변수에 넣은 다음 4 넣기
stack.push(4)
#print(stack.head.data)
print(stack.peek())

stack.push(3)
#print(stack.head.data)
print(stack.peek())

stack.push(5)
#print(stack.head.data)
print(stack.peek())

stack.pop()
print(stack.peek())

stack.pop()
print(stack.peek())

stack.pop()
print(stack.peek())   # 하나 더 빼주는 상황에서는 error가 발생함. 따라서, 예외처리를 해줘야함