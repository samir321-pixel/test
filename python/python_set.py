# Creating a set using curly braces
my_set = {'apple', 'banana', 'cherry'}

# Creating a set using set() constructor
my_set = set(['apple', 'banana', 'cherry', 'cherry'])

print(my_set)

my_set = {1, 2, 3}
my_set.add(4)  # Only one argument can tak
my_set.update([5, 6, 7, "samir"])
print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7}
my_set.discard(2)
print(my_set)  # Output: {1}

set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# Union
union = set_a.union(set_b)
print(union, "<<<<<<<<<<")  # Output: {1, 2, 3, 4, 5, 6}

# Intersection
intersection = set_a.intersection(set_b)
print(intersection)  # Output: {3, 4}

# Difference
difference = set_a.difference(set_b)  # Present in set a but not in set b
print(difference)  # Output: {1, 2}


'''
In Python, a set is an unordered collection of unique elements. 
This means that sets can contain any immutable data type (e.g. integers, strings, tuples, etc.), 
but each element can only appear once within the set.
'''