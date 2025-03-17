T = int(input())
for i in range(T):
    N = input().strip()
    scc = 0
    cnt = 0
    for ch in N:
        if ch == 'O':
            cnt += 1
            scc += cnt
        else:
            cnt = 0
    print(scc)