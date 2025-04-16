lines = []
n = int(input())

for i in range(1, n + 1):
    line = input()
    lines.append(f"{i}. {line}")

print("\n".join(lines))