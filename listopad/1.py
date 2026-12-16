A = [[1, 2, 1], [3, 1, 1], [2, 1, 4]]

def tablica(A, i, n):
    if i == n*n:
        return 0
    w = i // n
    k = i % n
    return A[w][k] + tablica(A, i+1, n)

print(tablica(A, 0, 3))


def tablica2(A, i, n):
    suma = 0
    for i in range(n):
        for j in range(n):
            suma += A[i][j]
    return suma

print(tablica2(A, 0, 3))