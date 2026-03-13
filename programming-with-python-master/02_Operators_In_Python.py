'''      
# Arithmetic Operators:
    +: Addition
    -: Subtraction
    *: Multiplication
    /: Division
    %: Modulo (remainder of division)
    **: Exponentiation (power)
    //: Floor Division (division, rounding down to the nearest integer)

# Comparison Operators:
    ==: Equal to
    !=: Not equal to
    <: Less than
    >: Greater than
    <=: Less than or equal to
    >=: Greater than or equal to

# Assignment Operators:
    =: Assigns a value to a variable
    +=: Adds the right operand to the left operand and assigns the result to the left operand
    -=: Subtracts the right operand from the left operand and assigns the result to the left operand
    *=: Multiplies the right operand with the left operand and assigns the result to the left operand
    /=: Divides the left operand by the right operand and assigns the result to the left operand
    %=: Performs modulo on the left operand and assigns the result to the left operand
    **=: Raises the left operand to the power of the right operand and assigns the result to the left operand
    //=: Performs floor division on the left operand and assigns the result to the left operand

# Logical Operators:
    and: Returns True if both operands are True
    or: Returns True if at least one operand is True
    not: Returns the opposite Boolean value of the operand

# Identity Operators:
    is: Returns True if both operands are the same object
    is not: Returns True if both operands are not the same object

# Membership Operators:
    in: Returns True if a value is present in a sequence (e.g., list, tuple, string, etc.)
    not in: Returns True if a value is not present in a sequence

# Bitwise Operators:
    &: Bitwise AND
    |: Bitwise OR
    ^: Bitwise XOR
    ~: Bitwise NOT
    <<: Bitwise left shift
    >>: Bitwise right shift 
        
'''

# Arithmetic Operators:
x = 10
y = 3

addition = x + y
subtraction = x - y
multiplication = x * y
division = x / y
modulo = x % y
exponentiation = x ** y
floor_division = x // y

print("Addition:", addition)            
print("Subtraction:", subtraction)      
print("Multiplication:", multiplication)
print("Division:", division)            
print("Modulo:", modulo)                
print("Exponentiation:", exponentiation) 
print("Floor Division:", floor_division) 


# Comparison Operators:
x = 5
y = 7

equal_to = x == y
not_equal_to = x != y
less_than = x < y
greater_than = x > y
less_than_or_equal_to = x <= y
greater_than_or_equal_to = x >= y

print("Equal to:", equal_to)                    # Output: False
print("Not equal to:", not_equal_to)            # Output: True
print("Less than:", less_than)                  # Output: True
print("Greater than:", greater_than)            # Output: False
print("Less than or equal to:", less_than_or_equal_to)      # Output: True
print("Greater than or equal to:", greater_than_or_equal_to) # Output: False

# Logical Operators:
x = True
y = False

logical_and = x and y
logical_or = x or y
logical_not = not x

print("Logical AND:", logical_and)  # Output: False
print("Logical OR:", logical_or)    # Output: True
print("Logical NOT:", logical_not)  # Output: False


# Membership Operators:

fruits = ['apple', 'banana', 'orange']

is_banana_in_fruits = 'banana' in fruits
is_grape_not_in_fruits = 'grape' not in fruits

print("Is 'banana' in fruits?", is_banana_in_fruits)           # Output: True
print("Is 'grape' not in fruits?", is_grape_not_in_fruits)      # Output: True

# Identity Operators:
x = [1, 2, 3]
y = [1, 2, 3]
z = x

is_x_same_as_y = x is y
is_x_not_same_as_y = x is not y
is_x_same_as_z = x is z

print("Is x same as y?", is_x_same_as_y)           # Output: False
print("Is x not same as y?", is_x_not_same_as_y)   # Output: True
print("Is x same as z?", is_x_same_as_z)           # Output: True

# Bitwise Operators:
x = 5    # Binary: 0101
y = 3    # Binary: 0011

bitwise_and = x & y    # Binary: 0001 (Decimal: 1)
bitwise_or = x | y     # Binary: 0111 (Decimal: 7)
bitwise_xor = x ^ y    # Binary: 0110 (Decimal: 6)
bitwise_complement = ~x    # Binary: 1111...1010 (Platform-dependent)
bitwise_left_shift = x << 1    # Binary: 1010 (Decimal: 10)
bitwise_right_shift = x >> 1   # Binary: 0010 (Decimal: 2)

print("Bitwise AND:", bitwise_and)
print("Bitwise OR:", bitwise_or)
print("Bitwise XOR:", bitwise_xor)
print("Bitwise Complement:", bitwise_complement)
print("Bitwise Left Shift:", bitwise_left_shift)
print("Bitwise Right Shift:", bitwise_right_shift)