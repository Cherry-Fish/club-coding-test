n = int(input())
sum_list = []
for i in range(n):
    a, b = map(int, input().split())
    sum_list.append(a + b)
for i in sum_list:
    print(i)