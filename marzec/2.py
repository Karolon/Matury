word = "jcsobmsmxmetcjiv"
key = "94053043754"

password = ""

def szyfr(A, P):
    B = ""
    for i in range(len(A)):
        l = A[i]
        k = int(P[i%11])
        if k%2 == 0:
            t = ord(A[i])+int(key[i%len(P)])
        else:
            t = ord(A[i])-int(key[i%len(P)])
        B += chr((t-ord('a'))%26+ord('a'))
    return B


print(szyfr(word,key))