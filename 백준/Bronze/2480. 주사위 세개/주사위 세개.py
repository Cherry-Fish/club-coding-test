x, y, z = map(int, input().split())
if x == y == z:
    print(10000+x*1000)
elif x == y and x != z and y != z:
    print(1000+x*100)
elif x == z and x != y and y != z:
    print(1000+x*100)
elif y == z and x != z and y != x:
    print(1000+y*100)
elif x != y != z:
    if x > y and x > z:
        print(x*100)
    elif y > x and y > z:
        print(y*100)
    elif z > x and z > y:
        print(z*100)