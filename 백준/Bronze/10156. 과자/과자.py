k, n, m = map(int, input().split())
pr = k * n
if pr <= m:
    print(0)
else:
    print(pr - m)