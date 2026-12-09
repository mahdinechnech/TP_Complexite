from itertools import product 

A = [9, 8, 7, 6, 4 ]
n=len(A)       
N= 2**n
s=[]

def cost( s ):
    SB=0
    SC=0
    
    for i in range(n):        
        if s[i]=='0':
            SB = SB + A[i]
        else:
            SC = SC + A[i]
    return abs( SB-SC )

def initial():
    s = []
    for i in range(n):
        s.append( '0')
    return s

#====  CODE Generique ====
comb = product( ['0', '1'], repeat=n) 
s = initial()
c = cost(s)

for sp in list( comb):   
    if cost(sp) < c:
        c = cost(sp)
        s = sp

print( s , c )