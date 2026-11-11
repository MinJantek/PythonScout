pesel = input()
waga = "1379137913"
if len(pesel) != 11 or not pesel.isdigit() or int(pesel[4:6]) == 0:
    print("PESEL jest niepoprawny!")
    exit()
miesiac = int(pesel[2:4])
if miesiac > 80:
    rok = 1800 + int(pesel[:2])
    mies = miesiac - 80
elif miesiac > 60:
    rok = 2200 + int(pesel[:2])
    mies = miesiac - 60
elif miesiac > 40:
    rok = 2100 + int(pesel[:2])
    mies = miesiac - 40
elif miesiac > 20:
    rok = 2000 + int(pesel[:2])
    mies = miesiac - 20
else:
    rok = 1900 + int(pesel[:2])
    mies = miesiac

if mies > 12 or mies == 0:
    print("PESEL jest niepoprawny!")
    exit()
if rok % 400 == 0 or (rok % 4 == 0 and rok % 100 != 0):
    if mies == 2:
        if int(pesel[4:6]) > 29:
            print("PESEL jest niepoprawny!")
            exit()
else:
    if mies == 2:
        if int(pesel[4:6]) > 28:
            print("PESEL jest niepoprawny!")
            exit()
if mies in [4, 6, 9, 11]:
    if int(pesel[4:6]) > 30:
        print("PESEL jest niepoprawny!")
        exit()
elif mies in [1, 3, 5, 7, 8, 10, 12]:
    if int(pesel[4:6]) > 31:
        print("PESEL jest niepoprawny!")
        exit()


suma = 0
for i in range(10):
    suma += int(waga[i]) * int(pesel[i])
c = suma % 10
if c == 0:
    if int(pesel[-1:]) == c:
        print("PESEL jest poprawny!")
    else: 
        print("PESEL jest niepoprawny!")
        exit()
else:
    if int(pesel[-1:]) == 10 - c:
        print("PESEL jest poprawny!")
    else:
        print("PESEL jest niepoprawny!")
        exit()


if rok > 2026:
    print("PESEL jest z przyszlosci!")
    exit()
elif rok == 2026:
    if mies > 10:
        print("PESEL jest z przyszlosci!")
        exit()
    elif mies == 10:
        if int(pesel[4:6]) > 21:
            print("PESEL jest z przyszlosci!")
            exit()
print("PESEL jest z przeszlosci!")


