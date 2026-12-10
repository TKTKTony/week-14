class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4
        self.tail = 1

class Cat(Animal):
    def __init__(self, pet_name):
        super().__init__(pet_name)

    def meow(self):
        print(f"{self.name}:Meow!")

    def hiss(self):
        print(f"{self.name}:Hsssssss!")

    def cat_sees(self, other):
        if isinstance(other, Dog):
            self.hiss()

class Dog(Animal):
    def __init__(self, pet_name):
        super().__init__(pet_name)

    def bark(self):
        print(f"{self.name}:Woof-Woof!")

    def dog_sees(self, other):
        if isinstance(other, Cat):
            self.bark()


my_cat = Cat("Jinx")
my_dog = Dog("Viki")

my_cat.meow()
my_dog.bark()
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)
