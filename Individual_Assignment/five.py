
class Shape:
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * (self.radius ** 2)


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

def process_shape(shape):
    print(f"The area of this shape is: {shape.area()}")

# Example Usage:
circ = Circle(5)
rect = Rectangle(10, 5)

process_shape(circ) # Uses Circle's math
process_shape(rect) # Uses Rectangle's math