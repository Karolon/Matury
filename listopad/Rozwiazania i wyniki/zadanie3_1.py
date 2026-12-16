def warunek(haslo):
    if len(haslo) < 12:
        return False
    znaki_specjalne = "!$%"

    for h in haslo:
        if h in znaki_specjalne:
            return True

    return False


with open("hasla.txt", "r") as plik:
    hasla = plik.readlines()

ile = 0
for haslo in hasla:
    haslo = haslo.strip()
    if warunek(haslo):
        ile += 1

with open("wyniki3.txt", "w") as plik:
    plik.write("3.1\n")
    plik.write(f"{ile}\n")
