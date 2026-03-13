# In Python, a Set is an unordered collection of unique elements, and a frozenset is an immutable version of a set. 
# Both sets and frozensets are used to store distinct and unordered items, but frozensets cannot be modified after creation, while sets can be updated.
# Sets and frozensets are defined using curly braces `{}` with elements separated by commas. 
# To define an empty set, you should use the `set()` constructor, and for a frozenset, use the `frozenset()` constructor.



# 1. Creating sets and frozensets:


# Creating a set
fruits_set = {'apple', 'banana', 'orange', 'apple'}
print(fruits_set)  # Output: {'apple', 'banana', 'orange'}

# Creating an empty set
empty_set = set()
print(empty_set)   # Output: set()

# Creating a frozenset
fruits_frozenset = frozenset(['apple', 'banana', 'orange'])
print(fruits_frozenset)  # Output: frozenset({'apple', 'banana', 'orange'})


# Note that duplicate elements are automatically removed from the set, as shown in the example above.

# 2. Basic operations on sets and frozensets:

# Adding elements to a set
fruits_set.add('grape')
print(fruits_set)  # Output: {'apple', 'banana', 'orange', 'grape'}

# Trying to add an element to a frozenset (this will raise an error)
# fruits_frozenset.add('grape')  # TypeError: 'frozenset' object has no attribute 'add'

# Removing elements from a set
fruits_set.remove('banana')
print(fruits_set)  # Output: {'apple', 'orange', 'grape'}

# Trying to remove an element from a frozenset (this will raise an error)
# fruits_frozenset.remove('banana')  # AttributeError: 'frozenset' object has no attribute 'remove'


# 3. Set operations:
# Sets support various set operations like union, intersection, difference, and more.
set_a = {1, 2, 3}
set_b = {3, 4, 5}

# Union of sets
union_set = set_a.union(set_b)
print(union_set)  # Output: {1, 2, 3, 4, 5}

# Intersection of sets
intersection_set = set_a.intersection(set_b)
print(intersection_set)  # Output: {3}

# Difference of sets
difference_set = set_a.difference(set_b)
print(difference_set)  # Output: {1, 2}

# In summary, sets are mutable collections of unique elements, and frozensets are immutable counterparts. 
# Sets are useful when you need to store and manipulate unique elements while allowing modifications
# Frozensets are suitable when you need to create a fixed collection of unique elements that cannot be changed after creation.