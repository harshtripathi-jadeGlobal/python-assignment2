from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius  
    
        #   method overriding
    def calculate_area(self):
         print("area of circle is:",3.14 * self.radius ** 2)

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth
    #   method overriding
    def calculate_area(self):
         print("area of rectangle is:",self.length * self.breadth)