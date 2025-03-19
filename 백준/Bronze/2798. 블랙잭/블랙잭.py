N, M = map(int, input().split())
cards = list(map(int, input().split()))
result = 0

for i in range(N):
    for j in range(i+1, N):
        for k in range(j+1, N):
            s = cards[i] + cards[j] + cards[k]
            if s <= M and s > result:
                result = s
                if result == M:
                    break
        else:
            continue
        break
    else:
        continue
    break

print(result)