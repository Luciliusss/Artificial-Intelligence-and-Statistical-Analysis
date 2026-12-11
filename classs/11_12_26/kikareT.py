cinsiyet = ['E'] * 400 + ['K'] * 400
fakulte = ['fen'] * 130 + ['egitim'] * 120 + ['muhendislik'] * \
    150 + ['fen'] * 150 + ['egitim'] * 200 + ['muhendislik'] * 50

n1 = len(cinsiyet)
n2 = len(fakulte)

if n1 == n2:
    n = n1
else:
    raise ValueError("Cinsiyet ve Fakulte ayni sayida gozlem icermelidir")

C_kategori = sorted(set(cinsiyet))
F_kategori = sorted(set(fakulte))

r = len(F_kategori)  # satir sayisi
c = len(C_kategori)  # sutun sayisi

# gozlenen frekanslar olusturuluyor
nij = [[0 for _ in range(c)]for _ in range(r)]
print(nij)

for x in range(n):
    for i in range(r):
        for j in range(c):
            if fakulte[x] == F_kategori[i] and cinsiyet[x] == C_kategori[j]:
                nij[i][j] += 1

print(nij)

# satir toplamlari olusturuluyor
ni = [0]*r
for i in range(r):
    for j in range(c):
        ni[i] += nij[i][j]

print(ni)

# sutun toplamlari olusturuluyor
nj = [0]*c
for j in range(c):
    for i in range(r):
        ni[i] += nij[i][j]
print(ni)
print(nj)

# beklenen frekanslari
mij = [[0 for _ in range(c)]for _ in range(r)]

for i in range(r):
    for j in range(c):
        mij[i][j] = ni[i] * nj[j] / n


# ODEV ki kare toplam kismini ekle
