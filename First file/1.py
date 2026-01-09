class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

# Creating object of the class
calc = Calculator()

# Taking user input
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Addition:", calc.add(x, y))
print("Subtraction:", calc.subtract(x, y))











