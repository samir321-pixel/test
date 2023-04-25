def uppercase_decorator(function):
    print(function)

    def test():
        make_uppercase = function().upper()
        return make_uppercase

    return test


@uppercase_decorator
def say_hello():
    return 'hello world'


print(say_hello())  # Output: HELLO WORLD

'''
In Python, a decorator is a function that takes another function and extends its behavior without 
modifying its source code. Decorators provide a way to modify or enhance the behavior of a function or 
class without permanently modifying the original code.

A decorator function takes a function as an argument, performs some operations on it, and returns the original function
 with the modified behavior. The decorator function is then used to decorate the original function using the "@" symbol.
'''
