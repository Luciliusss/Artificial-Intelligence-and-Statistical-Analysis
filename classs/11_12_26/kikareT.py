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
F_kategorı = sorted(set(fakulte))
