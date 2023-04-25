import json

data = {'name': 'John', 'age': 30, 'city': 'New York'}
print(type(data))
json_str = json.dumps(data)

print(json_str)
print(type(json_str))
'''
json.dumps() is a method in Python's json module that converts a Python object, such as a dictionary or a list, 
into a JSON-formatted string. The name "dumps" stands for "dump string".
'''
