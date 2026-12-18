from scipy import stats

boy = [174, 168, 182, 170, 164, 184, 176, 190]
agirlik = [82, 58, 94, 86, 60, 76, 84, 102]

n = len(boy)

boyOrt = sum(boy) / n
agirlikOrt = sum(agirlik) / n

carpimToplam = 0
karekokToplam = 0

for i in range(n):
    carpimToplam += ((boy[i] - boyOrt) * (agirlik[i] - agirlikOrt))
    karekokToplam += pow((((boy[i] - boyOrt) ** 2)) *
                         (((agirlik[i] - agirlikOrt)) ** 2), 0.5)

r = carpimToplam / karekokToplam

Th = (r ** pow(1 - r ** 2, 0.5)) / pow(n-2, 0.5)

tTablo = stats.t.ppf(1 - 0.05/2, n-2)

print("tHesap = ", Th)
print("tTablo = ", tTablo)

if abs(Th) > tTablo:
    print("H0 reddedilir, boy ve agirlik arasinda anlamli bir iliski vardir")
else:
    print("H0 reddedilemez, boy ve agirlik arasinda anlamli bir iliski yoktur")
