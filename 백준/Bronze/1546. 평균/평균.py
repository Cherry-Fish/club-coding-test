n = int(input())
soc = list(map(int, input().split()))[:n]
max_soc = max(soc)
for i in range(len(soc)):
    soc[i] = soc[i] / max_soc * 100

print(sum(soc)/n)