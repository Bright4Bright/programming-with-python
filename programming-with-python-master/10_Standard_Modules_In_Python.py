# In Python, a module is a file containing Python definitions and statements. 
# Modules allow you to organize and reuse code by grouping related functionality together. 
# You can access the functions, classes, and variables defined in a module from other Python scripts by importing the module. 
# Python comes with a standard library that includes many useful modules, and you can also create your own custom modules.


# 1. **Using Built-in Modules:**
# Python has several built-in modules that provide a wide range of functionality. 
# One of the most commonly used modules is `math`, which provides mathematical functions.


import math

# Using functions from the math module
print(math.sqrt(25))       # Output: 5.0
print(math.sin(math.pi/2)) # Output: 1.0
print(math.radians(90))    # Output: 1.5707963267948966 (convert degrees to radians)


# 2. **Creating and Using Custom Modules:**
# You can create your own modules by defining functions and variables in a separate Python file.
# Let's create a simple custom module named `my_module.py`.
# Lets create a simple application 'pycalling_my_module.py'

# main.py




# 2. **Using 'from' to Import Specific Items:**
# You can import specific functions or variables from a module using the `from` keyword.

from math import sqrt, pi

# Using specific functions directly without the module name
print(sqrt(16))   # Output: 4.0
print(pi)         # Output: 3.141592653589793


# 4. **Using 'as' to Create Alias:**
# You can use the `as` keyword to create an alias for a module or a specific function, which can make the code more readable.

import math as m

# Using the alias to call functions
print(m.sqrt(9))  # Output: 3.0


# 5. **Using 'dir()' to List Module Contents:**
# The `dir()` function can be used to list the names (functions, classes, and variables) defined in a module.

import math
print(dir(math))


# These are some examples of how to use modules in Python. 
# Modules are a powerful feature that allows you to organize your code into manageable and reusable units. 
# By importing modules, you can extend Python's capabilities and make use of existing code written by others
# leading to more efficient and maintainable programs.
