from scipy import stats

Puan = [74, 76, 82, 68, 76, 80, 84, 86, 80, 82, 88, 72, 68, 76, 70, 64, 68]
Lise = ["And", "And", "And", "And", "And", "And", "Fen", "Fen", "Fen",
        "Fen", "Fen", "Meslek", "Meslek", "Meslek", "Meslek", "Meslek", "Meslek",]

n = len(Puan)
alfa = 0.05

LiseTuru = sorted(list(set(Lise)))
print(LiseTuru)
k = len(LiseTuru)

Y = sum(Puan)
print("Basari puanlarinin toplami= ", Y)
print("Genel gozlem sayisi= ", n)
print("Grup sayisi= ", k)
A = 0

for i in range(n):
    A += Puan[i]**2
Yi = [0] * k
ni = [0] * k

for i in range(k):
    for j in range(n):
        if LiseTuru[i] == Lise[j]:
            Yi[i] += Puan[j]
            ni[i] += 1

print(" Lise turune gore toplamlar: ", Yi)
print("Lise turune gore gozlem sayilari: ", ni)

T = 0

for i in range(k):
    T += Yi[i]**2/ni[i]

C = Y**2 / n
print("A =", round(A, 2))
print("C= ", round(C, 2))
print("T =", round(T, 2))

SSB = T-C
SSE = A-T
SS = A-C

sd1 = k - 1
sd2 = n - k

MSB = SSB / sd1
MSE = SSE / sd2

Fhesap = MSB / MSE
print("Fhesap = ", round(Fhesap, 2))

Ftablo = float(stats.f.ppf(1-alfa, sd1, sd2))
print("Ftablo = ", round(Ftablo, 2))

if Fhesap > Ftablo:
    karar = "H0 reddedilir"
else:
    karar = "H0 reddedilemez"

print(karar)

for i in range(k - 1):
    for j in range(i + 1, k):
        fark = abs(Yi[i] / ni[i] - Yi[j]/ni[j])
        print(LiseTuru[i], "ile", LiseTuru[j], "Arasindaki mutlak fark", fark)
        LSD = (stats.f.ppf(1 - alfa, 1, sd2)*MSE * (1/ni[i] + 1/ni[j]))**0.05
        print(LiseTuru[i], "ile", LiseTuru[j], "icin kritik LSD", LSD)
        if fark > LSD:
            print(LiseTuru[i], "ile", LiseTuru[j], "Arasinda fark var")
        else:
            print(LiseTuru[i], "ile", LiseTuru[j], "Arasinda fark yok")
