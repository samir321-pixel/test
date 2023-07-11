from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


# shape = Shape()  # This will raise an error, as you cannot create an instance of an abstract class
circle = Circle(5)
square = Square(4)
print(circle.area())  # Output: 78.5
print(square.area())  # Output: 16


"""
In Python, an abstract class is a class that cannot be instantiated. It serves as a blueprint for other classes and 
defines common methods and attributes that its subclasses should implement. 
An abstract class may contain both regular methods with implementations and abstract methods without implementations.

An abstract method is a method declared in an abstract class but does not have an implementation.
 It serves as a placeholder for the method that must be implemented by the subclasses.

To define an abstract class in Python, you need to import the ABC (Abstract Base Class) module from the abc module and 
use the ABC class as a metaclass for your abstract class. To define an abstract method, you can use the @abstractmethod decorator.
"""