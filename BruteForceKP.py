from itertools import product

V = [5, 8, 5, 4, 2, 2, 6, 6 ]       
P = [6, 9, 3, 5, 2, 1, 7, 8 ]      

n = len(V)
C = 23
Penalite = 5

def cost(s):
    Vtotal = 0
    Ptotal = 0

    for i in range(n):
        if s[i] == '1':
            Vtotal = Vtotal + V[i]
            Ptotal = Ptotal + P[i]

    if Ptotal > C:
        sp = (Ptotal - C) * Penalite
    else:
        sp = 0

    return Vtotal - sp


def initial():
    s = []
    for i in range(n):
        s.append('0')
    return s




prod = product(['0', '1'], repeat=n)

s = initial()
c = cost(s)

for sp in prod:
    cp = cost(sp)

    if cp > c:
        c = cp
        s = sp

print("Brute Force")
print("Solution :", s)
print("Profit :", c)