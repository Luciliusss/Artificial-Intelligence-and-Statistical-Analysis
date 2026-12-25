# basit dogrusal regresyon analizi
from scipy import stats

b_notu = [84, 62, 53, 56, 94, 74, 70, 68]
c_sure = [7, 4, 4, 5, 10, 8, 6, 6]

k = 2

Tx = sum(c_sure)  # calisma surelerinin toplami
Ty = sum(b_notu)  # basari notlarinin toplami

n = len(b_notu)

Txy = 0
Tx2 = 0

for i in range(n):
    Txy += b_notu[i] * c_sure[i]
    Tx2 += c_sure[i] ** 2

xort = Tx / n
xort = Tx / n
yort = Ty / n

b1 = (n * Txy - Tx * Ty) / (n * Tx2 - Tx ** 2)
b0 = yort - b1 * xort

print("Model: basari notu = ", round(b0, 3),
      "+", round(b1, 3), "*calisma suresi")

ytahmin = []
hata = []

for i in range(n):
    ytahmin.append(round(b0 + b1 * c_sure[i], 3))
    hata.append(round(b_notu[i] - (b0 + b1 * c_sure[i]), 30))

print("ytahmin: ", ytahmin)
print("hata: ", hata)

hataToplam = sum(hata)

print("hataToplam = ", hataToplam)

RKT = 0
HKT = 0
for i in range(n):
    RKT += (ytahmin[i] - yort) ** 2
    HKT += hata[i] ** 2

MSR = RKT / (k-1)
MSE = HKT / (n-k)
Fhesap = MSR / MSE
Ftablo = stats.f.ppf(0.95, k - 1, n-k)

print("Fhesap = ", Fhesap)

if Fhesap > Ftablo:
    print("H0 red, Model anlamli")
else:
    print("H0 reddedilemez, Model anlamsiz")

R2 = RKT / (HKT + RKT) * 100

print("Model y'deki degisimin %", round(R2, 2), "ini aciklamakatadir")
