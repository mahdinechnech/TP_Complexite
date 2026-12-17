import numpy as np
import matplotlib.pyplot as plt

V = [ 5, 8, 5, 4, 2, 2, 6, 6 ]
P = [ 6, 9, 3, 5, 2, 1, 7, 8 ]

n = len(V)       
s = []
W = 23
Maxp = 3
penalite = 5
Niter = 2000
crv = []

def cost( s ):  
    SV=0
    SP=0
    
    for i in range(n):        
        SV = SV + V[i] * s[i]
        SP = SP + P[i] * s[i]
        
    if SP >W:    
        return  SV - (SP-W)*penalite  
    else:
        return SV
          
def initial():
    s = []
    for i in range(n):
        x = np.random.randint(0,Maxp)
        s.append( x )
    return s

def voisinage( s ):
    z = s.copy()
    x =  np.random.randint(0,n-1)
    va = np.random.randint(0,Maxp)
    z[x] = va
    return z

#====  CODE Generique ====


s = initial()
c = cost(s)

for i in range( Niter):   
    sp = voisinage(s)
    cp = cost( sp )
    if cp > c :
        c = cp
        s = sp
    crv.append(c)

print( s , c )
plt.plot(crv)
plt.show()
