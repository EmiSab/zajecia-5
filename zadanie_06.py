def suma_liczb(liczby):
    suma = 0
    for element in liczby:
        suma+= element
    return suma
n = int(input())
liczby = []
for i in range (n):
    liczby.append(int(input()))
print(suma_liczb(liczby))