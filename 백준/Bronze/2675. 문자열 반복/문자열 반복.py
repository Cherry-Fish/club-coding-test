T = int(input())
for _ in range(T):
    r, s = input().split()
    r = int(r)
    p = ''.join(ch * r for ch in s)
    print(p)
