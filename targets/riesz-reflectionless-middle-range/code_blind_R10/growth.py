# Curated by Paata Ivanisvili
# Exact check (integers, unit 1/1000) of the growth conditions and of the parameter inequalities.
import sys
F=sys.argv[1]   # path of n047_R10_cert_s1400.txt
L=open(F).read().splitlines(); s,s1,e,m,i0,j0,eta,eta1,eta2=[int(v) for v in L[1].split()[:9]]
T=[l.split() for l in L[2:]]; T=[(w[0],)+tuple(map(int,w[1:])) for w in T]
kap=s1-s; N=s1+1000; jd=s+1000-e-m; cz=-2*jd-2000+j0
P={'1<s<2':1000<s<2000,"2<s'<4-s":2000<s1<4000-s,'0<eta':eta>0,'0<eta1<kappa':0<eta1<kap,'eta2>0':eta2>0,"0<=j0<s'-1":0<=j0<s1-1000,"0<m<s'-1":0<m<s1-1000,"0<jd<s'-1":0<jd<s1-1000,'cz>-N':cz>-N,'e+j0<s+1':e+j0<s+1000}
print(P); assert all(P.values())
at_x=lambda t: t[2]+(1000 if t[1]==1 else 0)+1000*t[5]      # order of |F| in r (P^2-1=O(r))
at_0=lambda t: t[3]+(1000 if t[1]==0 else 0)                 # order in |p|
at_i=lambda t: t[2]+t[3]+t[4]+2000*t[5]+1000                 # order at infinity
req={'A':(-s-2000+eta//2,-j0-1000,-m-1000),'B':(-s-1000-eta1//2,-jd-1000,-(N+m+eta2)//2),'C':(-s-eta1,cz+1000,-N-eta2+1000)}
for k in 'ABC':
    X=[t for t in T if t[0]==k]; a,b,c=min(map(at_x,X)),min(map(at_0,X)),max(map(at_i,X)); r=req[k]
    print(k,'terms',len(X),': order at x %d (needed >= %d), at 0 %d (>= %d), at infinity %d (<= %d)'%(a,r[0],b,r[1],c,r[2])); assert a>=r[0] and b>=r[1] and c<=r[2]
X=[t for t in T if t[0]=='H']; assert all(t[4]==0 and t[5]==0 for t in X)
print('H: order at x',min(t[2] for t in X),'(>=',-s-1000,'); H-H0:',min(t[2]+1000 for t in X),'(>=',-s,'); at 0:',min(t[3] for t in X),'(>=',-j0,'); at infinity:',max(t[2]+t[3] for t in X),'(<=',-m,')')
assert min(t[2] for t in X)>=-s-1000 and min(t[2]+1000 for t in X)>=-s and min(t[3] for t in X)>=-j0 and max(t[2]+t[3] for t in X)<=-m
print('all growth conditions hold')
