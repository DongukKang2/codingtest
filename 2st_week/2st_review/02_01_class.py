class Person:
    pass # 여기서 pass 는 안에 아무런 내용이 없다는 의미입니다!

person_1 = Person()
print(person_1) # <__main__.Person object at 0x000001E3103E7CB0>

person_2 = Person()
print(person_2) # <__main__.Person object at 0x000001D973CB7110>

# self를 사용해서 객체에 데이터를 쌓을 수 있습니다.
# self.name에 param_name을 저장해두겠다는 건
# 그 객체의 name 이라는 변수에 저장된다는 의미입니다.
class Person:
    def __init__(self, param_name): # 생성자, 생성자 이름의 함수는 __init__ 입니다.
        print("hihihi", self)
        self.name = param_name
# talk 라는 메소드를 만들어 보면, 각 객체의 변수를 사용해서 메소드를 구현할 수 있습니다.
    def talk(self):
        print("안녕하세요 저는", self.name, "입니다")

person_1 = Person("유재석") # hihihi <__main__.Person object at 0x0000022621A34D70>
print(person_1.name)
person_1.talk()
person_2 = Person("박명수") # hihihi <__main__.Person object at 0x00000226219D7250>
print(person_2.name)
person_2.talk()