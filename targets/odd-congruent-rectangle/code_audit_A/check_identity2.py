# Curated by Paata Ivanisvili
# Formula of Section 1 (b), (c) for arbitrary unions: P*l + R*conj(l) = sum of chi(direction)*length over the boundary of the union.
# Random clusters of non-overlapping direct and reversed copies of random pieces on the 30-60-90 grid (T-vertices occur).
import random, sys
import claim2_polydrafters as D
from check_identity import ell, placements, rho
random.seed(7)
tested=non0=0; worst=0; absdiff=0
for k,S in D.grow(6):
    S=[p for p in S if D.simple(p)]
    for P in S:
        orb=list(placements(P).items()); l=ell(P)
        for rep in range(6 if k>3 else 40):
            U=set(); fr=[]
            n=random.randint(2,14); tries=0
            while len(fr)<n and tries<400:
                tries+=1
                O,g=random.choice(orb); t=(6*random.randint(-3,3),6*random.randint(-3,3))
                C=[D.shift(c,t) for c in O]
                if any(c in U for c in C): continue
                if U and not any(d in U for c in C for d in D.nb(c)): continue
                U.update(C); fr.append(g)
            p=sum(rho(f,r) for f,r in fr if f==0); q=sum(rho(f,r) for f,r in fr if f==1)
            e=abs(p*l+q*l.conjugate()-ell(tuple(U))); worst=max(worst,e); tested+=1
            if abs(l)>1e-9 and abs(p)>1e-9 and abs(q)>1e-9: non0+=1
            if len(fr)%2: assert abs(abs(p)**2-abs(q)**2)>1e-9        # |P| != |R| for an odd number of pieces
print('clusters',tested,'with l, P, R all non-zero',non0,'largest error',worst)
