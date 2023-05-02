class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def speak(self):
        print("Animal sound")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        print("dog is barking")


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        print("meow")


d = Dog("Tommy", 22, "Labrotor")
c = Cat("Billi", 21, "red")

print(c.name)
print(d.age)

d.speak()
c.speak()

'''
Inheritance is a fundamental concept in object-oriented programming that allows us to create new classes based 
on existing ones. It is a mechanism for creating a hierarchy of classes that share common attributes and methods.

In Python, inheritance is implemented using the class keyword and the concept of base and derived classes. 
A derived class is created by specifying the base class in parentheses after the class name. The derived class 
inherits all the attributes and methods of the base class and can also add new attributes and methods or override 
existing ones.
'''
