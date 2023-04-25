'''
Method overloading is not supported in Python because Python is a dynamically-typed language,
which means that the data types of variables are determined at runtime rather than at compile-time.
In contrast, statically-typed languages like Java and C++ determine the data types of variables at compile-time.

In a statically-typed language, method overloading allows you to define multiple methods with the same name but
different parameter lists. The compiler can differentiate between the methods at compile-time based on the types
and number of the arguments passed to them. However, in a dynamically-typed language like Python, the data types of the
arguments are determined at runtime, making it difficult for the interpreter to determine which method to call based on
the argument types.

Instead of method overloading, Python uses "overloading by convention", which means that you can define multiple functions
with the same name, but they must have different parameter lists. You can use default argument values or variable-length
argument lists to achieve the same effect as method overloading.
'''


def greet(name):
    print("Hello,", name)


def greet(name, language):
    if language == "en":
        print("Hello,", name)
    elif language == "es":
        print("Hola,", name)
    else:
        print("Sorry, I don't speak that language.")


greet("Alice")  # This will print "Hello, Alice"
greet("Bob", "en")  # This will print "Hello, Bob"
greet("Carlos", "es")  # This will print "Hola, Carlos"
greet("Dave", "fr")  # This will print "Sorry, I don't speak that language."
