def potenga(a, n):
    x = 1
    for i in range(n):
        x *= a
    return x

def iloczyn_cyfr(N):
    n = N
    a = 0
    d = 9
    i = 0
    while d > 1:
        while n % d == 0:
            a = a + d*potenga(10, i)
            i += 1
            n = n // d
        d -= 1
    return a

print(iloczyn_cyfr(18))