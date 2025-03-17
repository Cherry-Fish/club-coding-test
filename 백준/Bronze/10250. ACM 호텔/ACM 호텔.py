T = int(input())

for _ in range(T):
    H, W, N = map(int, input().split())
    cnt = 0
    found = False
    for j in range(1, W + 1):
        for i in range(1, H + 1):
            cnt += 1
            if cnt == N:
                print(f"{i}{j:02d}")
                found = True
                break
        if found:
            break
