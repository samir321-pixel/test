"""
In Python, a lambda function is a small anonymous function that can have any number of arguments but can only have
one expression. Lambda functions are typically used when you need to define a simple, one-time use function,
and you don't want to define a named function for it.

Here's the basic syntax for a lambda function:
lambda arguments: expression
"""

sum = lambda x, y: x + y

print(sum(2, 3))
