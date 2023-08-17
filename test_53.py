

my_list = [100, 200, 20, 30, 60, 80]
import random

used_indices = []


def get_number(number_list, previous_num):
    if previous_num in number_list:
        number_list.remove(previous_num)

    if not number_list:
        return None
    list_lenght = len(number_list)
    t = random.randint(0, list_lenght - 1)
    random_num = number_list[t]
    number_list.remove(random_num)
    return random_num


previous_num = None

for i in range(0, 10):
    test = get_number(my_list, previous_num)
    print(test)
