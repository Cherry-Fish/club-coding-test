number = int(input())
for i in range(number):
    x, y, z = map(int, input().split())
    print(x * (z - 1) + y)