from builtins import enumerate

my_list = [10, 1, 9, 22, 33, 7, 20, "abc"]


def test(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        x = target - num

        if x in seen:
            return [seen[x], i]
        seen[num] = i
    return None


def test2(nums, target):
    seen = {}
    for i in range(len(nums)):
        x = target - nums[i]
        if x in seen:
            return [x, i]
        seen[nums[i]] = i
    return None


target = 18
my_list.
result = test(my_list, target)


if result:
    print(True)
else:
    print(False)
