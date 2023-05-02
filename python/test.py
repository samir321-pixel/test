def seq(start, end):
    for i in range(start, end):
        yield i

for i in seq(5,19):
    print(i)