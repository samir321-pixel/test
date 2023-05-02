first_name = "samir"
last_name = "Saitwal"
middle_name = "Arvind"


# 1 to 50

# 1. if 3 >> print(fir)
# 1. if 5 >> print(last)
# 3,5 full name
#
# if not 3 and 5 then output should be smumber


def seq():
    for i in range(1, 50):
        if i % 3 == 0 and i % 5 == 0:
            print(first_name + middle_name + last_name)
        elif i % 3 == 0:
            print(first_name)
        elif i % 5 == 0:
            print(last_name)
        else:
            print("Number", i)


# print(seq())
d = [16, 17, 4, 3, 5, 2]


# output=17 5 2
def lead(numbers):
    leaders = []
    n = len(numbers)
    last_element = numbers[n - 1]
    print(last_element)
    leaders.append(last_element)
    for i in range(n - 2, -1, -1):
        if numbers[i] > last_element:
            last_element = numbers[i]
            leaders.append(numbers[i])
    # leaders.reverse()
    return leaders


url = "https://api.postalpincode.in/pincode/400097"
# postoffice, district

import requests

req = requests.get(url)

output = req.json()

post_office = []
for i in output:
    # print(i["PostOffice"])
    for j in i["PostOffice"]:
        print(j["District"])
        print(j["Pincode"])

# for obj in
#     for j in post_office:
#         print(j)
#         # if isinstance(j, dict):
#         #     print(j.get('District'))
