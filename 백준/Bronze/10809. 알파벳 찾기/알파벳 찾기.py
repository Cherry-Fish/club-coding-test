s = input().strip()
result = []
for ch in "abcdefghijklmnopqrstuvwxyz":
    result.append(str(s.find(ch)))
print(" ".join(result))
