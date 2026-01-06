a = {1, 2, 3, 3, 4}
print(a)

b = {'apple', 'banana', 'apple'}
print(b)

x = {10, 20, 30} 
x.add(40)
print(x)

s = {}
print(type(s))

my_set = {1,2,3,4,5}
print("Set:", my_set)
set1 = my_set

set2 = {2,4}
print("Set2:", set2)

print("\nSet1", set1)
print("Set2", set2)
print("Difference")
print(set1.difference(set2))
print("Symmetric Difference")
print(set1.symmetric_difference(set2))
