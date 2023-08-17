class Test:
    def __init__(self):
        self.a = 10
        self.b = 20
        self.c = 30
        self.d = 40


t1 = Test()
t2 = Test()
del t1.a
print(t1.__dict__)
print(t2.__dict__)


class Test:
    def __init__(self):
        self.a = 10
        self.b = 20

    def display(self):
        print(self.a)
        print(self.b)


t = Test()
t.display()
print(t.a, t.b)

n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(n[4:100])
