def sequence(start, end):
    for i in range(start, end):
        yield i


for num in sequence(1, 10):
    print(num)

import random


def random_numbers():
    while True:
        yield random.randint(1, 100)


for num in random_numbers():
    print(num)

'''
Generators in Python are functions that allow you to declare a function that behaves like an iterator, i.e., 
it can be used in a for loop or a comprehension. Generators are useful when you want to iterate over a 
large dataset or infinite series of data without having to store the entire dataset in memory.
In Python, you can create a generator function using the yield keyword. When the function is called, 
it returns a generator object, which you can use to iterate over the items in the sequence.
'''
