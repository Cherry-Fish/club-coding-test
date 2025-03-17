a = int(input())
b = int(input())
c = int(input())
product = a * b * c
intstring = str(product)
for i in range(10):
    print(intstring.count(str(i)))