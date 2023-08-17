my_list = [1, 2, 3, [1, [[2, 4, 5], 6, 7], 7, 8, [1, 2, 34]]]


# output->[1,2,3,1,2,4,5,6,7,8,1,2,34]


def test(nested_list):
    flat_list = []  
    for item in nested_list:
        if isinstance(item, list):
            # print(test(item))
            flat_list.extend(test(item))
        else:
            flat_list.append(item)
    return flat_list


result = test(my_list)

print(result)