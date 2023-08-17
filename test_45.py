input = [2, 31, 44, 66, 51, 77, 1, 7, 9, 91, 2, 5, 4]

Output = [2, 44, 66, 2, 4, 31, 51, 77, 1, 7, 9, 91, 5]


def custom_sort(input_list):
    even_nums = [num for num in input_list if num % 2 == 0]
    odd_nums = [num for num in input_list if num % 2 != 0]
    sorted_list = even_nums + odd_nums
    return sorted_list


result = custom_sort(input)\
print(result)
