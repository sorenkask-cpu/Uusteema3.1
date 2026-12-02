import random

# 1
kogus = 0
for i in range(15):
    arv = float(input("Sisesta arv: "))
    if arv == int(arv):
        kogus += 1
print("Täisarve:", kogus)

# 2
A = int(input("Sisesta A: "))
summa = 0
for i in range(1, A + 1):
    summa += i
print("Summa:", summa)

# 3
korrutis = 1
for i in range(8):
    arv = float(input("Sisesta arv: "))
    if arv > 0:
        korrutis *= arv
print("Korrutis:", korrutis)

# 4
for i in range(10, 21):
    print(i, i ** 2)

# 5
N = int(input("Mitu arvu sisestad? "))
summa = 0
for i in range(N):
    arv = float(input("Sisesta arv: "))
    if arv < 0:
        summa += arv
print("Summa:", summa)

# 6
N = int(input("Mitu arvu sisestad? "))
neg = 0
pos = 0
null = 0

for i in range(N):
    arv = float(input("Sisesta arv: "))
    if arv < 0:
        neg += 1
    elif arv > 0:
        pos += 1
    else:
        null += 1

print("Negatiivseid:", neg)
print("Positiivseid:", pos)
print("Nulle:", null)
 
# 7
A = int(input("Sisesta A: "))
B = int(input("Sisesta B: "))
K = int(input("Sisesta K: "))

if K != 0:
    for i in range(A, B + 1):
        if i % K == 0:
            print(i)


# 8
for i in range(1, 21):
    print(i, "tolli =", i * 2.5, "cm")


# 9
S = float(input("Sisesta summa: "))
N = int(input("Sisesta aastad: "))

for i in range(N):
    S = S * 1.03

print("Lõppsumma:", round(S, 2))


# 10
for i in range(10):
    A = float(input("Esimene arv: "))
    B = float(input("Teine arv: "))

    if A > B:
        print(A)
    elif B > A:
        print(B)
    else:
        print("Võrdsed")


# 11
K = random.randint(1, 9)
korrutis = 1

print("Juhuslik arv:", K)

for i in range(11, 100, 2):
    if i % K == 0:
        korrutis *= i
        print(i)

print("Korrutis:", korrutis)


# 12
N = int(input("Niidukite arv: "))
m = float(input("Esimese niiduki tunnid: "))
summa = 0

for i in range(N):
    summa += m + i / 6

print("Kokku töötunde:", summa)


# 13
summa = 0
kogus = 0

for i in range(100, 1001):
    if i % 7 == 0:
        print(i)
        summa += i
        kogus += 1

print("Kogus:", kogus)
print("Summa:", summa)


# 14
N = random.randint(1, 10)
korrutis = 1

for i in range(1, N + 1):
    korrutis *= i

print("N =", N)
print("Korrutis:", korrutis)


# 15
for i in range(10):
    for j in range(10):
        print(j, end=" ")
    print()


# 16
for i in range(9):
    for j in range(9):
        if i == j:
            print(i + 1, end=" ")
        else:
            print(0, end=" ")
    print()


# 17
N = int(input("Sisesta arv: "))

for i in range(1, 10):
    print(N, "*", i, "=", N * i)


# 18
for i in range(20, 51):
    if i % 3 == 0 and i % 5 != 0:
        print(i)


# 19
for i in range(35, 88):
    if i % 7 == 1 or i % 7 == 2 or i % 7 == 5:
        print(i)


# 20
summa = 0

for i in range(1, 51):
    if i % 5 == 0 or i % 7 == 0:
        summa += i

print("Summa:", summa)


# 21
for i in range(10):
    arv = float(input("Sisesta arv: "))
    print(abs(arv))


# 22
summa = 0

for i in range(100, 201):
    if i % 17 == 0:
        print(i)
        summa += i

print("Summa:", summa)


# 23
N = int(input("Punktide arv: "))
a = float(input("Keskpunkti a: "))
b = float(input("Keskpunkti b: "))
R = float(input("Raadius: "))
kogus = 0

for i in range(N):
    x = float(input("Sisesta x: "))
    y = float(input("Sisesta y: "))

    if (x - a) ** 2 + (y - b) ** 2 <= R ** 2:
        kogus += 1

print("Punkte ringis:", kogus)


# 24
N = int(input("Õpilaste arv: "))
summa = 0

for i in range(N):
    pikkus = float(input("Sisesta pikkus: "))
    summa += pikkus

print("Keskmine pikkus:", summa / N)


# 25
N = int(input("Sisesta N: "))
kogus = 0

for i in range(1, N + 1):
    if i % 2 != 0 and i % 3 != 0 and i % 5 != 0:
        kogus += 1

print("Arvude kogus:", kogus)


# 26
for A in range(10, 100):
    for B in range(10, 100):
        arv = A * 100 + B

        if arv % (A * B) == 0:
            print(A, B, arv)


# 27
for A in range(10, 100):
    for B in range(10, 100):
        arv1 = A * 100 + B
        arv2 = B * 100 + A

        if arv1 % 99 == 0 and arv2 % 49 == 0:
            print("A =", A)
            print("B =", B)


# 28
arv = random.randint(1, 100)
katsed = 0

while True:
    pakkumine = int(input("Arva arv 1 kuni 100: "))
    katsed += 1

    if pakkumine < arv:
        print("Liiga väike!")
    elif pakkumine > arv:
        print("Liiga suur!")
    else:
        print("Õige!")
        break

print("Katseid:", katsed)


# 29
for i in range(9):
    for j in range(9):
        if j == 0 or i == j:
            print("x", end=" ")
        else:
            print(0, end=" ")
    print()


# 30
M = random.randint(1, 20)
N = random.randint(1, 20)

print("M =", M)
print("N =", N)

if N <= M:
    for i in range(N, M + 1):
        print(i, end=" ")
else:
    for i in range(N, M - 1, -1):
        print(i, end=" ")

print()

if M <= N:
    for i in range(M, N + 1):
        print(i, end=" ")
else:
    for i in range(M, N - 1, -1):
        print(i, end=" ")


# 31
K = int(input("Kotletti arv: "))
M = int(input("Mitu kotletti mahub pannile: "))

tais = K // M
jaak = K % M

print("Täis pannitäisi:", tais)
print("Viimasele pannile jääb:", jaak)

if jaak > 0:
    print("Pannitäisi kokku:", tais + 1)
else:
    print("Pannitäisi kokku:", tais)



    #iseseisev viis lisa ülesannet

    #ülesanne2
print("Ülesanne2")
A=int(input("Sisesta arv A"))
summa = 0

for i in range(1, A + 1):
    summa+=1
print("Summa" ,summa)

#Ülesanne4
print("Ülesanne 4")
for i in range(10, 21):
    print(i ** 2)


#Ülesanne 13
print("Ülesanne 13")
arv = 0
summa = 0

for i in range(100, 1001):
    if i % 7 == 0:
        print(i)
        arv += 1
        summa += i
print("Arvude kogus:", arv)
print("Arvude summa:", summa)

#Ülesanne18
print("Ülesanne18")
for i in range(20,51):
    if i % 3 == 0 and i % 5 != 0:
        summa += i
        print(i)

#Ülesanne20
print("Ülesanne20")
summa = 0

for i in range(1,51):
    if i % 5 ==0 or i% 7 ==0:
        summa += 1

print("Summa:", summa)

     



