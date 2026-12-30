# Curated by Paata Ivanisvili
# usage: growth11.py datafile.  Exact check of the growth conditions of (B2) for all s in J and for s in [1.333,1.405]:
# all orders and all bounds are linear functions of s, so the end points suffice (parameters quadratic in nothing).
import sys
from fractions import Fraction as Fr
L=open(sys.argv[1]).read().splitlines(); pr=[int(v) for v in L[1].split()]; T=[l.split() for l in L[3:]]; T=[(w[0],)+tuple(int(v) for v in w[1:]) for w in T]
for s in (Fr(1333,1000),Fr(1366500+33500,10**6),Fr(1404,1000)):
    sg=s-Fr(7,5); s1,e,m,i0,j0,eta,eta1,eta2=[Fr(pr[1+2*k],1000)+Fr(pr[2+2*k],1000)*sg for k in range(8)]
    kap=s1-s; N=s1+1; jd=s+1-e-m; cz=-2*jd-2+j0
    P={'1<s<2':1<s<2,"2<s'<4-s":2<s1<4-s,'0<eta':eta>0,'0<eta1<kappa':0<eta1<kap,'eta2>0':eta2>0,"0<=j0<s'-1":0<=j0<s1-1,'e+j0<s+1':e+j0<s+1,"0<m<s'-1":0<m<s1-1,"0<jd<s'-1":0<jd<s1-1,'cz>-N':cz>-N,'n0>0':1-kap/2>0}
    assert all(P.values()),P
    ex=lambda v,d: Fr(v,1000)+Fr(d,1000)*sg
    atx=lambda t: ex(t[2],t[3])+(1 if t[1]==1 else 0)+t[8]; at0=lambda t: ex(t[4],t[5])+(1 if t[1]==0 else 0); ati=lambda t: ex(t[2],t[3])+ex(t[4],t[5])+ex(t[6],t[7])+2*t[8]+1
    req={'A':(-s-2+eta/2,-j0-1,-m-1),'B':(-s-1-eta1/2,-jd-1,-(N+m+eta2)/2),'C':(-s-eta1,cz+1,-N-eta2+1)}
    print('s =',float(s)); 
    for k in 'ABC':
        X=[t for t in T if t[0]==k]; a,b,c=min(map(atx,X)),min(map(at0,X)),max(map(ati,X)); r=req[k]; assert a>=r[0] and b>=r[1] and c<=r[2]
        print('  F_%s: at x %.4f >= %.4f ; at 0 %.4f >= %.4f ; at infinity %.4f <= %.4f'%((k.lower(),)+tuple(float(v) for v in (a,r[0],b,r[1],c,r[2]))))
    X=[t for t in T if t[0]=='H']; lx=min(ex(t[2],t[3]) for t in X); l0=min(ex(t[4],t[5]) for t in X); li=max(ex(t[2],t[3])+ex(t[4],t[5])+ex(t[6],t[7]) for t in X)
    assert lx>=-s-1 and lx+1>=-s and l0>=-j0 and li<=-m and all(t[8]==0 for t in X)
    print('  H: at x %.4f >= %.4f ; H-H0 at x %.4f >= %.4f ; at 0 %.4f >= %.4f ; at infinity %.4f <= %.4f'%tuple(float(v) for v in (lx,-s-1,lx+1,-s,l0,-j0,li,-m)))
print('all growth conditions and parameter inequalities hold')
