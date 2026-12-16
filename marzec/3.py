from sys import flags

n = 123123

def pot(a, b):
    n = 1
    for i in range(b):
        n *= a
    return n

def to_oct(n):
    x = 0
    i = 0
    while n > 0:
        x += (n%8)*pot(10,i)
        n //= 8
        i += 1
    return x

def to_dec(n):
    x = 0
    i = 0
    while n > 0:
        x += (n%10)*pot(8,i)
        n //= 10
        i += 1
    return x


def if_palindrom(n):
    l = len(str(n))
    for i in range(l//2+2):
        a = (n//pot(10,l-i-1))%10
        b = (n//pot(10, i))%10
        if a != b:
            return False
    return True

def find_palindrom_add(n):
    i = 0
    while not if_palindrom(to_oct(to_dec(n)+i)):
        i += 1
    return to_oct(i)

print(find_palindrom_add(567))

#3.3
def find_palindrom_add_normal(n):
    i = 0
    Flag = True
    n = str(n)
    p = n
    l = len(p)
    i = 0
    while Flag:
        p = oct(int(n, 8)+i)[2:]
        if p == p[::-1]:
            Flag = False
        else:
            i += 1
    return i

print(find_palindrom_add_normal(567))

file = open('osemkowy.txt')
data = []
for f in file:
    data.append(int(f.strip()))

AddedValues = []
for d in data:
    AddedValues.append(find_palindrom_add_normal(d))

print(min(AddedValues), max(AddedValues))