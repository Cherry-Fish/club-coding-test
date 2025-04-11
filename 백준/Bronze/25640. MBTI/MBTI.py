My_Mbti = input().strip()
n = int(input())
cnt = 0
for i in range(n):
    F_Mbti = input().strip()
    if F_Mbti == My_Mbti:
        cnt += 1
print(cnt)