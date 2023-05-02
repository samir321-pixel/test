class Person:
    def __init__(self, name):
        self.name = name

    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name


person = Person("Samir")
print(person.get_name())
person.set_name("Vivek")
print(person.get_name())


'''
Encapsulation is a fundamental concept in object-oriented programming that involves the bundling of data and 
methods that operate on that data into a single unit, called a class. 
Encapsulation allows us to hide the implementation details of a class from the user and protect the data from 
accidental modification.

In Python, encapsulation is achieved through the use of access modifiers, such as public, private, and protected. 
These modifiers control the visibility and accessibility of class attributes and methods.
'''