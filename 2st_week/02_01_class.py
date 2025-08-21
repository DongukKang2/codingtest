class Person:
    pass

person_1 = Person()
print(person_1)     # <__main__.Person object at 0x000001FD74307CB0> 해당 객체는 person이라는 클래스에 객체이다. 주소는 0이하이다.

person_2 = Person()
print(person_2)     # <__main__.Person object at 0x000001FD74517110> 주소가 다르면 다른 사람이다.

class Person:
    def __init__(self, name_param):
        self.name = name_param
        print("hihi i am created", self, self.name)# 함수를 통해서 해당 클래스가 어떤 값을 가지고 있는지 설정할 수 있음

    def talk(self):  # 클래스 내부에다가 def talk(self)라는 이름으로 함수를 만들어 볼게요.
        print("안녕하세요 저는 ", self.name, "입니다")

person_1 = Person("유재석")
print(person_1.name)
person_2 = Person("박명수")
print(person_2.name)

# 클래스를 이용하면 각각의 객체들의 정보를 분리해서 저장하고 필요할 때마다 꺼내볼 수 있는 식으로 만들 수가 있습니다


person_1 = Person("유재석")
person_1.talk()
person_2 = Person("박명수")
person_2.talk()