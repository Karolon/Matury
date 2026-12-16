wielomiany = []
with open("wielomiany.txt", "r") as f:
    for linia in f:
        dane = list(map(int, linia.strip().split()))
        stopien = dane[0]
        wspolczynniki = dane[1:]
        wielomiany.append((stopien, wspolczynniki))

with open("wyniki2.txt", "w") as wynik:

    # 2.4
    roznice = []
    for stopien, wsp in wielomiany:
        trad = stopien * (stopien + 1) // 2
        horner = stopien
        diff = trad - horner
        roznice.append((diff, (stopien, wsp)))
    
    max_diff = max(r[0] for r in roznice)
    najlepsze = [r[1] for r in roznice if r[0] == max_diff]
    
    wynik.write("2.4\n")
    for naj in najlepsze:
        wynik.write(f"{naj[0]} ")
        for wsp in naj[1]:
            wynik.write(f"{wsp} ")
        wynik.write("\n")
    
    
    # 2.5
    def wartosc_wielomianu(wsp, x):
        wynik = wsp[0]
        for a in wsp[1:]:
            wynik = wynik * x + a
        return wynik
    
    
    def generuj_fibonacci(limit):
        fib = [0, 1]
        while fib[-1] <= limit:
            fib.append(fib[-1] + fib[-2])
        return set(fib)
    
    
    wartosci = [(stopien, wsp, wartosc_wielomianu(wsp, 2)) for stopien, wsp in wielomiany]
    
    max_wartosc = max(abs(w) for _, _, w in wartosci)
    fib_set = generuj_fibonacci(max_wartosc)
    
    wyniki = [(s, wsp, wartosc) for s, wsp, wartosc in wartosci if wartosc in fib_set]
    
    wynik.write("\n2.5\n")
    for stopien, wsp, val in wyniki:
        linia = str(stopien) + " " + " ".join(map(str, wsp)) + "\n"
        wynik.write(linia)
