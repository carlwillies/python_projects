class Mathematics:
    count=0
    def __init__(self):
        Mathematics.count+=1
    @classmethod
    def get_instance_count(cls):
        cls.count=4
        print(cls.count)
        return cls.count   
    
    @staticmethod
    def calculate_area(shape,dimensions):
        import math
        if shape=="circle":
            radius=dimensions.get("radius",0)
            return math.pi*radius**2
        elif shape=="rectangle":
            length=dimensions.get("length",0)
            width=dimensions.get("width",0)
            return length*width
    @staticmethod    
    def calculate_perimeter(shape,dimensions):
        if shape=="square":
            length=dimensions.get("length",0)
            width=dimensions.get("width",0)
            return 2*(length+width)
if __name__=="__main__":
    print("MATHEMATICS CLASS WITH CLASS AND STATIC METHODS")        
        
maths=Mathematics()
x=Mathematics.get_instance_count()
print(f"the number of instances created is:{x}")
circle_area=Mathematics.calculate_area("circle",{"radius":7})
rectangle_area=Mathematics.calculate_area("rectangle",{"length":5,"width":4}) 
perimeter=Mathematics.calculate_perimeter("square",{"length":10,"width":10})
print(f"the area of a circle is:{circle_area}")
print(f"the area of a rectangle is:{rectangle_area}")
print(f"the perimeter of a square is:{perimeter}")

