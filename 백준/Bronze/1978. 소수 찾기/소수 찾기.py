import math

def prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i ==0:
            return False
    return True


n = int(input())
A_list = list(map(int, input().split()))[0:n]
primes = [num for num in A_list if prime(num)]

print(len(primes))