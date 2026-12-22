import math
from itertools import count

file = open('genetyka.txt')
data = []
for f in file:
    f = f.strip()
    data.append(len(f))

counter = 0
for d in data:
    a = math.log(d,2)
    if float(int(a)) != float(a):
        counter += 1

print(counter)
