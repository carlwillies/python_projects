class Geometryutils:
    @staticmethod
    def calculate_area(shape, dimensions):
        if shape == "circle":
            radius = dimensions.get("radius", 0)
            return 3.14159 * radius * radius
        elif shape == "rectangle":
            length = dimensions.get("length", 0)
            width = dimensions.get("width", 0)
            return length * width
        elif shape == "triangle":
            base = dimensions.get("base", 0)
            height = dimensions.get("height", 0)
            return 0.5 * base * height
        else:
            raise ValueError("Unsupported shape")

    @staticmethod
    def calculate_perimeter(shape, dimensions):
        if shape == "circle":
            radius = dimensions.get("radius", 0)
            return 2 * 3.14159 * radius
        elif shape == "rectangle":
            length = dimensions.get("length", 0)
            width = dimensions.get("width", 0)
            return 2 * (length + width)
        elif shape == "triangle":
            side1 = dimensions.get("side1", 0)
            side2 = dimensions.get("side2", 0)
            side3 = dimensions.get("side3", 0)
            return side1 + side2 + side3
        else:
            raise ValueError("Unsupported shape")
if __name__ == "__main__":
    print("GEOMETRY UTILITIES")

    circle_area = Geometryutils.calculate_area("circle", {"radius": 5})
    rectangle_perimeter = Geometryutils.calculate_perimeter("rectangle", {"length": 4, "width": 6})
    triangle_area = Geometryutils.calculate_area("triangle", {"base": 3, "height": 4})

    print(f"Area of Circle with radius 5: {circle_area}")
    print(f"Perimeter of Rectangle with length 4 and width 6: {rectangle_perimeter}")
    print(f"Area of Triangle with base 3 and height 4: {triangle_area}")