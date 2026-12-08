def Kop(A, n, m, i, j):
    if i > n or j > m:
        return 0
    k1 = Kop(A, n, m, i + 1, j)
    k2 = Kop(A, n, m, i, j + 1)
    if k1 > k2:
        return A[i][j] + k1
    else:
        return A[i][j] + k2

i = 1
j = 1

# 4,2,1,10,5
# 0,4,22,2,8
# 40,1,1,1,1

def Kop_iteracyjnie(A, n, m, i, j):
    i -= 1
    j -= 1
    m -= 1
    n -= 1
    for x in range(i,n):
        A[x][m] = A[x][m] + A[x+1][m]
    for y in range(j,m):
        A[n][y] = A[n][y] + A[n][y+1]

    for x in range(i):
        for y in range(j):
            if A[n-x+1][n] > A[i-x+1][j-y]:
                A[n-x][m] = A[n-x][m] + A[n-x+1][n]
            else:
                A[n][m-y] = A[n][m-y] + A[n][m-y+1]
    print(*A)
    return A[i][j]

print(Kop([[4,2,1,10,5],[0,4,22,2,8],[40,1,1,1,1]], 3-1, 5-1, i-1, j-1))
print(Kop_iteracyjnie([[4,2,1,10,5],[0,4,22,2,8],[40,1,1,1,1]], 3, 5, i, j))

