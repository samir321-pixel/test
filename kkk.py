output = [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]

import random


def shuffle(input_list):
    random.shuffle(input_list)
    sorted_list = sorted(input_list, key=lambda x: x[1])
    return sorted_list


input = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
s = shuffle(input)
print(s)
