# 1 build set without inbuild method
# 2 and search complexivit o(1)

class CustomHash:
    def __init__(self):
        self.hash_table = {}

    def add(self, element):
        self.hash_table[element] = True

    def remove(self, element):
        if element in self.hash_table:
            del self.hash_table[element]

    def contains(self, element):
        return element in self.hash_table #o(1)



my_set=CustomHash()

my_set.add(1)
my_set.add(2)
my_set.add(3)

print(my_set.contains(2))