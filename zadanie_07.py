def dodatnie(liczby):
    wynik = []
    for element in liczby:
        if element > 0:
            wynik.append(element)
    return wynik
n = int(input())
liczby = []
for i in range(n):
    liczby.append(int(input()))
wynik_dodatnie = dodatnie(liczby)
print(f"Oryginalna: {liczby}")
print(f"Dodatnie: {wynik_dodatnie}")