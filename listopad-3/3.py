#3.1
# n - liczba całkowita więkrza od 2 i mniejsza od długości tekstu
# a - tekst
def podtekst(n: int, a: str):
    ans = []
    for i in range(len(a)-n+1):
        ans.append(a[i:i+n])
    return sorted(list(set(ans)))

print(podtekst(4, "DEDOFKDEDOF"))
print()

#3.2
def subreddit(n: int, a: str):
    ans = set()
    for i in range(len(a)-n+1):
        x = a[i:i+n]
        if len(set(x)) > 1:
            ans.add(x)
    return len(ans)

file = open("szyfrogram.txt")

data = []
for f in file:
    f = f.strip()
    a, b = f.split()
    data.append([int(a), b])

for d in data:
    print(subreddit(d[0],d[1]))

#3.3
def subreddit2(n: int, a: str):
    ans = []
    for i in range(len(a)-n+1):
        x = a[i:i+n]
        if len(set(x)) == len(x):
            ans.append(x)
    return ans

data2 = []
for d in data:
    data2 += subreddit2(8,d[1])

maximum = 0
maximumValue = ''
for s in list(set(data2)):
    x = data2.count(s)
    if x > maximum:
        maximum = x
        maximumValue = s



print()
print(maximum, maximumValue)