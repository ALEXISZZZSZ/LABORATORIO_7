def calc(t, v1, v2=0):
    if t == 1:
        r = v1 * v1
        print("El area es: " + str(r))
        return r
    elif t == 2:
        r = 3.1416 * v1 * v1
        print("El area es: " + str(r))
        return r
    elif t == 3:
        r = (v1 * v2) / 2
        print("El area es: " + str(r))
        return r
    else:
        print("Error")
        return 0

calc(1, 5)
calc(2, 3)
calc(3, 4, 6)