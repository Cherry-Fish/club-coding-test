N = int(input())
n = 2
m = 1
i = 0
if N == 1:
    print(1)
    exit()
else:
    while True:
        m += (i+1)*6
        if N >= n and N <= m:
            print(i+2)
            break
        n += i*6
        i += 1