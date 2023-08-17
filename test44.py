a = [1, 2, 4, 5]


def find_miss(numbers):
    n = len(numbers) + 1
    expercted_sum = n * (n + 1) // 2
    actual_sum = sum(numbers)
    missing_number = expercted_sum - actual_sum
    return missing_number


missing_num = find_miss(a)

# print(missing_num)


nums = [8, 7, 2, 5, 3, 1]
target = 10


def find_pair(arr, target_sum):
    num_dict = {}
    for num in arr:
        c = target_sum - num
        print(c)
        if c in num_dict:
            return (c, num)
        num_dict[num] = True
    return None


result = find_pair(nums, target)
print(result)
if result:
    print(result[0], result[1])
else:
    print("No pair")




def free_text_handler(text):
    """
    -- Mantis issue 2315, 2362
    """
    return "" if text is None or "Bevestigd door HMS" in text else text


r=free_text_handler(text="We handlerd report Bevestigd door HMS")
print(r, "<<<<")