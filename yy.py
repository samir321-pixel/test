"""
If divisible by 3: print “TOM”
If divisible by 5: print “CAT”
If divisible by 3 & 5: print “TOMCAT
"""


class test():
    @staticmethod
    def demo(start, end):
        data = {3: "Tom", 5: "CAT", 15: "TOMCAT"}
        for i in range(start, end + 1):
            output = "".join(data[num] for num in data if i % num == 0)
            print(output if output else i)
        # for i in range(start, end + 1):
        #     if i % 3 == 0 and i % 5 == 0:
        #         print("TOMCAT")
        #     elif i % 3 == 0:
        #         print("Tom")
        #     elif i % 5 == 0:
        #         print("CAT")
        #     else:
        #         print(i)


x = test()
x.demo(1, 20)
