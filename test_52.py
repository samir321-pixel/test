def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def print_prime_m


    d = is_prime(100)


print(d)

query = Empoloyee.objests.filter(department=1)
for i in query:
    print(i.department.department_name)

print(query.count())
