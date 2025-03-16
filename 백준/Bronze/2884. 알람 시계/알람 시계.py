n, x = map(int, input().split())
if x > 45:
    x = x - 45
elif x == 45:
    x = 0
elif x < 45:
    if n == 0:
        n = 23
    else:
        n = n - 1
    x = x + 15
print(n, x)