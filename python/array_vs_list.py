"""
In Python, a list is a built-in data structure that can hold an ordered collection of items,
while an array is a module in the Python standard library that provides a way to store and manipulate
homogeneous collections of data more efficiently than lists.
Here are some key differences between lists and arrays in Python:

1. Data types: Lists can hold a mix of different data types (e.g., integers, strings, floats),
while arrays can only hold items of the same data type. This means that arrays are more suitable for dealing with large amounts of homogeneous numerical data.

2. Memory usage: Arrays use less memory than lists to store the same amount of data,
because they are implemented as contiguous blocks of memory. Lists, on the other hand, use more memory because
they are implemented as a collection of pointers to individual objects in memory.

3. Operations: Lists provide a rich set of built-in methods and operations that make them more versatile
and easier to work with in many cases. Arrays provide a more limited set of methods and operations,
 but they are optimized for numerical computations and can be much faster than lists for certain operations,
 especially when using libraries like NumPy.

4. Mutable vs Immutable: Lists in Python are mutable, which means that you can modify their contents by adding,
removing, or changing items. Arrays, on the other hand, are fixed-size and immutable once they are created.
If you need to change the contents of an array, you need to create a new array with the modified values.

In general, you should use lists when you need a general-purpose container for a collection of objects of
different types, and arrays when you need to store and manipulate large amounts of numerical data in an efficient
and memory-friendly way.
"""
import array

# create a list and an array of integers
my_list = [1, 2, 3, 4, 5]
my_array = array.array('i', [1, 2, 3, 4, 5])

# print the contents of the list and array
print(my_list)  # [1, 2, 3, 4, 5]
print(my_array)  # array('i', [1, 2, 3, 4, 5])

# append an item to the list and array
my_list.append(6)
my_array.append(6)

# print the modified contents of the list and array
print(my_list)  # [1, 2, 3, 4, 5, 6]
print(my_array)  # array('i', [1, 2, 3, 4, 5, 6])

# try to add a string to the list and array
my_list.append('seven')  # works fine
print(my_list)
my_array.append('seven')  # TypeError: an integer is required (got type str)
