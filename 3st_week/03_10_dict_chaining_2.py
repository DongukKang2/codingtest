
dict = {"fast":"빠른"}

# put(key, value) > dictionary에 key 해당하는 곳에 value를 저장해두겠다.
# get(key) -> dictionary에 key 해당하는 value를 반환해라.

class LinkedTuple:
    def __init__(self):
        self.items = []

    def add(self, key, value):
        self.items.append((key, value)) # ["333", 7] -> ["77", 6]

    def get(self, key):
        for k, v in self.items:
            if k == key:
                return v
linked_tuple = LinkedTuple()

linked_tuple.add("333", 7)
linked_tuple.add("77", 6)

print(linked_tuple.items)
print(linked_tuple.get("333"))


class Dict:
    def __init__(self):
        self.items = []
        for i in range(8):
            self.items.append(LinkedTuple())

        # a b c d e ... z 26개인데,
        # [0, 1, .. 8] X! 8개니까.. 충돌이 발생한다. 이를 해결하는 방법들이 있다.
        # 1. Chaining 기법 : 충돌이 발생햇을 때, 그 값들을 링크드 리스트로 관리한다.

    def put(self, key, value):
        index = hash(key) % len(self.items)
        self.items[index].add(key, value)   #  index 번째의 LinkedTuple [(key, value)]
                                            # 한 번 더 호출되면?
                                            # index 번째의 LinkedTuple [(key, value), (key2, value2)]

    def get(self, key):
        index = hash(key) % len(self.items)
        return self.items[index].get(key)    # LinkedTuple   [(key, value), (key2, value2)]

my_dict = Dict()
my_dict.put("test", 3)
my_dict.put("333", 7)
my_dict.put("77", 6)

# self.items[1] = ["333", 7] -> ["77", 6]
#
# print(my_dict.get("333"))
# 1. hash("333") % len(self.items) -> index -> 1
# 2. self.items[1] -> ["333", 7] -> ["77", 6]
# 3. ["333", 7] 에 있네! 그러면 value는 7이야!