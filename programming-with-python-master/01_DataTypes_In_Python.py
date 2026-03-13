'''
# Numeric Types:
 - int: Integers, e.g., 42, -10, 0.
 - float: Floating-point numbers, e.g., 3.14, -2.5, 0.0.
 - complex: Complex numbers, e.g., 3+2j, -1+4j.

# Text Type:
 - str: Strings of characters, e.g., "Hello, Python!", '123', "Data Science".

# Sequence Types:
  - list: Ordered, mutable collections of elements, e.g., [1, 2, 3], ['apple', 'banana', 'orange'].
  - tuple: Ordered, immutable collections of elements, e.g., (1, 2, 3), ('red', 'green', 'blue').

# Set Types:
  - set: Unordered, mutable collections of unique elements, e.g., {1, 2, 3}, {'apple', 'banana'}.
  - frozenset: Unordered, immutable collections of unique elements, e.g., frozenset({1, 2, 3}).

# Mapping Type:
  - dict: Collection of key-value pairs, e.g., {'name': 'John', 'age': 30}.

# Boolean Type:
   - bool: Represents the truth values True or False 

'''

x = 101
print(type(x))  

y = "Hello, Python!"
print(type(y))  

z = [1, 2, 3]
print(type(z)) 

b = True
print(type(b))

d = {'name': 'John', 'age': 100}
print(type(d))

print(d['name'])