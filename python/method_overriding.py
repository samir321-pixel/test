'''
Method overriding is a feature of object-oriented programming that allows a subclass to provide a different
implementation of a method that is already defined in its superclass.
In Python, method overriding is achieved by simply defining a method with
the same name in the subclass. When an object of the subclass is created and the method is called,
the implementation in the subclass will be used instead of the implementation in the superclass.
'''


class Animal():
    def make_sound(self):
        print("Generic sound")


class Dog(Animal):
    def make_sound(self):
        print("Bho bho")


class Cat(Animal):
    def make_sound(self):
        print("meow")


a = Animal()
d = Dog()
c = Cat()

a.make_sound()  # This will print "Generic animal sound"
d.make_sound()  # This will print "Bho bho"
c.make_sound()  # This will print "Meow"
