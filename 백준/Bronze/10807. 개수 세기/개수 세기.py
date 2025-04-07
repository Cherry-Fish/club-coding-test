n = int(input())
n_list = list(map(int, input().split()))[:n]
m = int(input())
cnt = 0
for i in range(n):
    if n_list[i] == m:
        cnt += 1
print(cnt)