Puan = [74, 76, 82, 68, 76, 80, 84, 86, 80, 82, 88, 72, 68, 76, 70, 64, 68]
Lise = ["And", "And", "And", "And", "And", "And", "Fen", "Fen", "Fen",
        "Fen", "Fen", "Meslek", "Meslek", "Meslek", "Meslek", "Meslek", "Meslek",]

n = len(Puan)

LiseTuru = sorted(list(set(Lise)))
print(LiseTuru)
k = len(LiseTuru)

Y = sum(Puan)
A = 0

for i in range(n):
    A += Puan[i]**2
print(A)
