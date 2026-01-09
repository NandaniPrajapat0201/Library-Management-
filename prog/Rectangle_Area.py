#Rectangle Area
def rectangle_area(length,width):
    """"Calculate the area of a rectangular given its length"""
    if length < 0 or width < 0:
        print("length and width must be non-negative.")
    return length * width    

# Example usage

length = float(input("Enter the length of the rectangle:"))
width = float(input("Enter the width of the rectangle:"))
area = rectangle_area(length, width)
print(f"the area of the rectangle is: (area):")

    