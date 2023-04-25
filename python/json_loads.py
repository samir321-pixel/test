import json

json_str = '{"name": "John", "age": 30, "city": "New York"}'
data = json.loads(json_str)

print(data)
print(type(data))

'''
json.loads() is a method in Python's json module that converts a JSON-formatted string into a Python object, 
such as a dictionary or a list. The name "loads" stands for "load string".
'''