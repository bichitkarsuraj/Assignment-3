import sys
print("Enter a number:")
value = int(input())

print(type(value))
print(id(value))
print(sys.getsizeof(value))