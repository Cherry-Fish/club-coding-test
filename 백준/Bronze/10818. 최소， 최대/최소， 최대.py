T = int(input())
A_list = list(map(int, input().split()))[0:T]
min = A_list[0]
max = A_list[0]
for i in range(1, T):
    if A_list[i] < min:
        min = A_list[i]
    if A_list[i] > max:
        max = A_list[i]
print(min, max)