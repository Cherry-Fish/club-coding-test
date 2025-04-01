n = int(input())
study_plan = list(map(int, input().split()))[:n]
study_log = list(map(int, input().split()))[:n]
cnt = 0
for i in range(n):
    if study_plan[i] <= study_log[i]:
        cnt += 1
print(cnt)
