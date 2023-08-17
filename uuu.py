def my_decorator(arg1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            print(arg1, func())
            # result = arg1 + func()
            # return result
            return arg1

        return wrapper

    return decorator


@my_decorator(arg1="Good MOrning")
def my_function():
    print("Samir")


my_function()