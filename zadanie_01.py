imie_1 = input()
punkty_1 = int(input())
if punkty_1 < 55:
    ocena_1 = 2
else:
    if punkty_1 < 70:
        ocena_1 = 3
    else:
        if punkty_1 < 90:
            ocena_1 = 4
        else:
            ocena_1 = 5

imie_2 = input()
punkty_2 = int(input())
if punkty_2 < 55:
    ocena_2 = 2
else:
    if punkty_2 < 70:
        ocena_2 = 3
    else:
        if punkty_2 < 90:
            ocena_2 = 4
        else:
            ocena_2 = 5

imie_3 = input()
punkty_3 = int(input())
if punkty_3 < 55:
    ocena_3 = 2
else:
    if punkty_3 < 70:
        ocena_3 = 3
    else:
        if punkty_3 < 90:
            ocena_3 = 4
        else:
            ocena_3 = 5
print(f"{imie_1}: {ocena_1}")
print(f"{imie_2}: {ocena_2}")
print(f"{imie_3}: {ocena_3}")