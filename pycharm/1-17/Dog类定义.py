class Dog:
    def __init__(self, name, breed, age):
        self.name = name
        self.breed = breed
        self.age = age
    def eat(self):
        print(f"{self.name}正在吃狗粮")

    def run(self):
        print(f"{self.name}正奔跑玩耍")
d1 = Dog("小巴","哈巴狗",4)
d1 .run()
d1 .eat()
