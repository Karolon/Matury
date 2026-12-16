def jest_pierwsza(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def haslo_ascii_pierwsze(haslo):
    for znak in haslo:
        kod = ord(znak)
        if not jest_pierwsza(kod):
            return False
    return True


poprawne_hasla = []

with open("hasla.txt", "r") as plik:
    for haslo in plik:
        haslo = haslo.strip()
        if len(haslo) >= 8 and haslo_ascii_pierwsze(haslo):
            poprawne_hasla.append(haslo)

with open("wyniki3.txt", "a") as plik:
    plik.write("\n3.2\n")
    for h in poprawne_hasla:
        plik.write(h + "\n")
