
def czySilna(n):
    if n % 2 == 1:
        n -= 1

    i = 2
    s = 1
    while n > s:
        n //= i
        i += 1
