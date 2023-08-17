# ------ Python interview questions ------
# Feel free to use anything from the Python Standard Library
# ----------------------------------------
from builtins import enumerate

# Consider the following list
x = ["#aA", "a#a", "bB#", "#bb", "c#cc"]


# 1. Print the last element of x.
def get_last_element(input_list):
    if isinstance(x, list):
        if input_list:
            return input_list[-1]
        else:
            return None


result = get_last_element(x)
print(result)
# 2. Print the last two elements of x.
if len(x) >= 2:
    print(x[-2:])
# 3. Remove the # character from each element in x with a list comprehension (inplace).
modified = [element.replace('#', '') for element in x]
print(modified)

# 4. Lowercase all elements in x with a list comprehension (inplace).
# 3. Remove the # character from each element in z with a list comprehension (inplace).
x = [e.replace("#", "") for e in x]

# 4. Lowercase all elements in x with a list comprehension (inplace).
x = [e.lower() for e in x]
print(x)

# 5. Remove all duplicate letters in each element of x with a list comprehension (inplace).
# 3. Remove the # character from each element in z with a list comprehension (inplace).
x = [e.replace("#", "") for e in x]

# 4. Lowercase all elements in x with a list comprehension (inplace).
x = [e.lower() for e in x]
print(x)

# 5. Remove all duplicate letters in each element of x with a list comprehension (inplace).
x = ["".join(set(list(e))) for e in x]
print(x)
# 6. Count the number of occurrences of each letter in x. The result should be a dictionary, where the keys are letters and the values are the number of occurrences.

# 7. Create a dictionary that describes which letter occurs in which index positions, i.e.
# the keys are letters and the values are lists, which contain the index positions.

# list2 = {letter: index for [index, value in enumerate(x) if value == letter] for letter in x}

from collections import defaultdict


def test(input_list):
    print(input_list)
    index_dict = defaultdict(list)
    for index, letter in enumerate(input_list):
        index_dict[letter].append(index)
    return index_dict


result2 = test(x)
print(result2)
# {
#     'a': [0, 1],
#     'b': [2, 3],
#     'c': [4]
# }
# 8. Remove the duplicate elements from x (inplace).

# 9. Sort the list in ascending order (inplace).

# Consider the following list y = [1, 2, 3]

# 10. Create a list of tuples l with the following property. The n-th element of l is a tuple, whose first entry is the n-th element of x and the second entry is the n-th element of y.
