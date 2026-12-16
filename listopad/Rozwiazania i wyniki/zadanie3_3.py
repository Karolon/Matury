def policz_specjalne(haslo):
    znaki_specjalne = "!$%"
    ile = 0
    for h in haslo:
        if h in znaki_specjalne:
            ile += 1
    return ile


licznik = {}
max_znakow = 0
hasla_max = []

with open("hasla.txt", "r") as plik:
    for haslo in plik:
        haslo = haslo.strip()
        ile = policz_specjalne(haslo)

        if ile not in licznik:
            licznik[ile] = 0
        licznik[ile] += 1

        if ile > max_znakow:
            max_znakow = ile
            hasla_max = [haslo]
        elif ile == max_znakow:
            hasla_max.append(haslo)


with open("wyniki3.txt", "a") as plik:
    plik.write("\n3.3\n")
    for ile, liczba in sorted(licznik.items()):
        plik.write(f"{ile}: {liczba}\n")

    for h in hasla_max:
        plik.write(h + "\n")
