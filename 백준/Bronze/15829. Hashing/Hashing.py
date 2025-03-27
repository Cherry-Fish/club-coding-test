number = int(input())
str = input()
mod = 1234567891
hash_val = 0
for i in range(number):
    cur = ord(str[i])-96
    hash = cur * 31 ** i
    hash_val += hash

print(hash_val%mod)