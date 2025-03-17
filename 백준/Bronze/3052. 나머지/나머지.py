A_list = []
for i in range(10):
    n = int(input())
    vj = n % 42
    A_list.append(vj)
cnt = len(set(A_list))
print(cnt)