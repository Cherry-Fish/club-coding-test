n = int(input())
num = list(map(int, input().split()))
T, P = map(int, input().split())
Ts = sum((i + T -1) // T for i in num)

x = n // P
y = n % P
print(Ts)
print(x, y)