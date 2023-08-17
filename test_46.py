def is_primt(number):
    if number <= 1:
        return False

    for i in range(2, int(number * 0.5) + 1):
        if number % i == 0:
            return False
    return True


def print_primes(target):
    primes = [num for num in range(1, target + 1) if is_primt(num)]
    print(primes)


target = 20

print_primes(target)
