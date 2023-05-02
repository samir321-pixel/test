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
