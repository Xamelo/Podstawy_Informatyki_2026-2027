#2, 14, 26 - ręcznie zadanie 5
def zad3():
    #przykładowa lista
    list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    #warunek sprawdzający czy liczba jest w liście
    if 1 in list:
        print('jest w liśćie')
    else:
        print('nie ma w liśćie')

    #warunek sprawdzający czy liczby nie ma w liście
    if 11 not in list:
        print('nie ma w liście')
    else:
        print(('jest w liście'))

def zad4():
    koszyk1 = ["chleb", "mleko", "jajka"]
    koszyk2 = koszyk1
    koszyk3 = ["chleb", "mleko", "jajka"]

    print(koszyk1[0] == koszyk2[0])
    print(koszyk1[0] == koszyk2[1])
    print(koszyk1[0] is koszyk2[0])
    print(koszyk1[0] is koszyk2[1])
    print(koszyk1[0] is not koszyk2[0])
    print(koszyk1[0] is not koszyk2[1])

    print(koszyk1 == koszyk2)
    print(koszyk1 is koszyk2)
    print(koszyk1 is not koszyk2)

    #itd

#zad3()
zad4()
