class test:
    def __init__(self, name, age):
        self.name = name
        self.age = age




t=test("Samir", 53)

print(t.name)

'''
In Python, __init__ is a special method used to initialize an instance of a class. 
t is called automatically when an object of the class is created.

The __init__ method is used to assign initial values to instance variables and perform any other required setup 
for the object. It takes the self parameter, which refers to the instance being created, and any other parameters 
that need to be passed to initialize the object.

The __init__ method is useful because it allows us to ensure that all required attributes are set when 
the object is created. It also makes it easy to set default values for attributes, so that they are guaranteed 
to be present and initialized when the object is created.
'''
