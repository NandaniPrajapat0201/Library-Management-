def fna(n):
    return abs(n)+1

print(fna(-10))
print((lambda n: abs(n)+1+n)(-10))
res = (lambda n:abs(n: abs(n)+1+n)(20))
print(res)

test1 =int(input("Enter score for test 1:"))
test2 =int(input("Enter score for test 2:"))
test3 =int(input("Enter score for test :3"))

#calculate average
average= (test1 + test2+ test3)/3

if average >= 90:
    grade ="A"
elif average >60 and average<70:
    grade ="D"
else:
    grade = "F"
passed = grade != "F"

print("Average:", average)
print("Grade:", grade)
print("Passed:", passed)



