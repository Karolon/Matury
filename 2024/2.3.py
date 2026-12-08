def czy_k_rosnoca(A, n, k):
    for i in range(n-k):
        if A[i] >= A[i+k]:
            return False
    return True

print(czy_k_rosnoca([8,3,3,2,9,8,6,8,8,10], 10, 5))


#4
file = open("Dane/krosno.txt")
data = []
for f in file:
    f = f.strip()
    data.append(int(f))

for i in range(1,100):
    if czy_k_rosnoca(data, 100, i):
        print(i, end=', ')



# if (x := input('input:')) != "2":
#     print(x + "123")
# else:
#     print('No')
