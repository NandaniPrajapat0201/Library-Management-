list1 = [1,2,3]
list2 = [1,3,3]
print(list1 is list2)

list3 = list1
print(list1 is list3)

list3.append(4)
print(list3, list1)


x= 10
y = 4
print(x&y)
print(x|y)
print(x^y)


x= 5 
print(3 < x< 10)
print(10> x > 8)

def tricky_function(t:list[int] = [10, 11], items=[]):
    items.append(t)
    items.sort()
    return items

print(tricky_function(1))
print(tricky_function(2))
print(tricky_function(3, ['a', 'b']))

a1 = [-10, 2, -3, 1, 0]
b1 = ['a', 'y', 'c']
a1.sort(key=abs)
b1.sort()
print(a1, b1)

def fna(n):
    return abs(n)+1

print(fna(-10))
print((lambda n: abs(n)+1+n)(-10))