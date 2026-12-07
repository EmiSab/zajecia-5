def czy_parzysta(liczba):
    return liczba % 2 == 0
liczba = int(input())
if czy_parzysta(liczba):
                print("Parzysta")
else:
        print("Nieparzysta")