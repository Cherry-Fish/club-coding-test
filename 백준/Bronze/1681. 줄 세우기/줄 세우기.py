N, L = map(int, input().split())
cnt = 0
max_n = 0
i = 1
while True:
    N_list = [int(d) for d in str(i)]
    
    if L not in N_list:
        cnt += 1
        max_n = i

    if cnt == N:
        break
    i += 1
print(max_n)