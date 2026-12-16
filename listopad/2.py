file = open("przyklad_wielomiany.txt")

data = []

for f in file:
    f = f.strip()
    f = f.split()
    f = list(map(int, f))
    data.append(f)

#2.4
max_diff = 0
max_diff_wielomiany = []
for d in data:
    if len(d) > max_diff:
        max_diff = len(d)
        max_diff_wielomiany = [d]
    elif len(d) == max_diff:
        max_diff_wielomiany.append(d)


print(max_diff_wielomiany)

#2.5
def isFib(n):
    a = 1
    b = 1
    while b <= n:
        t = b
        b = a + b
        a = t
    return a == n


def wielomiany_licznik(d, x):
    W = d[-1]
    for a in d[::-1][1:]:
        W = W * x + a
    return W

#print(wielomiany_licznik([2,-4,5,3],2))

x = 2
wielomiany = []
for d in data:
    W = wielomiany_licznik(d,x)
    if isFib(W):
        wielomiany.append(d)

print(wielomiany)
print(isFib(233))