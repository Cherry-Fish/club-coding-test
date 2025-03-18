n = int(input())
# n = m + (m의 각 자리의 합)
# n - 자릿수 * 9 
bound = max(0, n - len(str(n) * 9))# 가장 작은 값
min = 0
for m in range(bound, n):
    b_sum = sum(int(d) for d in str(m))
    if m + b_sum == n:
        min = m
        break
print(min)
