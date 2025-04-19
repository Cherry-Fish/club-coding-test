max = 0
for i in range(2):
    kor, ma, si, eng = map(int, input().split())
    max_soc = kor+ma+si+eng
    if max_soc > max:
        max = max_soc
print(max)