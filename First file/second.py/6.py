"""
=== simple calculator ===
Enter first number: 10
Enter second number: 5

10.0 + 5.0 = 15.0
10.0 - 5.0 = 5.0
10.0 * 5.0 = 50.0
10.0 / 5.0 = 2.0
"""
a = float(input("Enter first number:"))
b = float(input("Enter second number:"))

print(a, "+",b, "=", a+b)
print(a, "-",b, "=", a-b)
print(a, "*",b, "=", a*b)
print(a, "/",b, "=", a/b)



mport datetime

current_year = datetime.datetime.now().year

name = input("Enter Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
hobby = input("Enter Hobby: ")

birth_year = current_year - age
print("Your profile")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Birth Year: {birth_year}")
print(f"City: {city}")
print(f"Hobby: {hobby}")

mport datetime

current_year = datetime.datetime.now().year

name = input("Enter Name: ")
age = int(input("Enter Age: "))
city = input("Enter City: ")
hobby = input("Enter Hobby: ")

birth_year = current_year - age
print("Your profile")
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Birth Year: {birth_year}")
print(f"City: {city}")
print(f"Hobby: {hobby}")