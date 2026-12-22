def pitagoras(x: int, y: int):
    if (t := ((x**2 + y**2) ** (1/2))) % 1 == 0:
        print(t)
        return t
    elif x > y:
        if (t := ((x**2 - y**2) ** (1/2))) % 1 == 0:
            return t
    elif (t := ((y**2 - x**2) ** (1/2))) % 1 == 0:
        return t
    else:
        return 0

print(pitagoras(60, 75))

