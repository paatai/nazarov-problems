# Curated by Paata Ivanisvili
# Exponents (base T) in 13.3 and 15.2 of constructor_G2.md, s = 2, losses sigma_0 -> 0.
# al = log a <= -1, x = log t, m = log M = al+3x, la = log lambda <= 0, y = log t_2 = x-la/3.
# First level: 3(al+x)+2x >= 0, x < 5/6.
# D: la+1 < eps+y and 0 <= eps+al-1+(8/3-beta) z, z = log t_3 = (3x+1)/4.
# F: la+1 >= eps+y and 0 <= 3(la+al+y)+2(2y-la-1).
# Exact minimum of m by enumerating the vertices of the polygon (three unknowns al, x, la).
from fractions import Fraction as Fr
from itertools import combinations
def solve3(A,b):
    M=[r[:]+[c] for r,c in zip(A,b)]
    for i in range(3):
        p=next((r for r in range(i,3) if M[r][i]!=0),None)
        if p is None: return None
        M[i],M[p]=M[p],M[i]; M[i]=[v/M[i][i] for v in M[i]]
        for r in range(3):
            if r!=i: M[r]=[u-M[r][i]*v for u,v in zip(M[r],M[i])]
    return [M[i][3] for i in range(3)]
def minimise(cons):
    best=None
    for tr in combinations(cons,3):
        p=solve3([list(c[0]) for c in tr],[c[1] for c in tr])
        if p is None: continue
        if all(sum(u*v for u,v in zip(c[0],p))<=c[1] for c in cons):
            m=p[0]+3*p[1]
            if best is None or m<best[0]: best=(m,p)
    return best
F0=Fr(0); one=Fr(1)
for beta in [Fr(1,3),Fr(1,10),Fr(1,50)]:
    eps=beta/4
    base=[((one,F0,F0),Fr(-1)),((Fr(-3),Fr(-5),F0),F0),((F0,one,F0),Fr(5,6)),((F0,F0,one),F0),((F0,F0,Fr(-1)),Fr(3))]
    c=Fr(8,3)-beta
    # D: la+1-eps-(x-la/3) <= 0 ; -(al+eps-1+c(3x+1)/4) <= 0
    D=base+[((F0,Fr(-1),Fr(4,3)),eps-1),((Fr(-1),-c*3/4,F0),eps-1+c/4)]
    # F: eps+x-la/3-la-1 <= 0 ; -(3(la+al+x-la/3)+2(2x-2la/3-la-1)) <= 0
    F=base+[((F0,one,Fr(-4,3)),1-eps),((Fr(-3),Fr(-7),-(Fr(2)-Fr(10,3))),Fr(-2))]
    mD,mF=minimise(D),minimise(F)
    print('beta =',beta,' D: min m =',mD[0],'=',float(mD[0]),' claimed >=',float(1+5*beta/8),'| F: min m =',mF[0],'=',float(mF[0]),' claimed',float(1+beta/8),'| g =',float(1+beta/12))
