pesel = "15000194245"
waga = "1379137913"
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
