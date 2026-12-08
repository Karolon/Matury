def turn(player, number):
    #true to ada false to bajtek
    if number == 1 or number == 3 or number == 4:
        return True
    if number <= 0:
        return False
    elif turn(not player, number-1) or turn(not player, number-3) or turn(not player, number-4):
        return True and player
    return False

for i in range(1,16):
    print(turn(True, i))
