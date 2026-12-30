# Curated by Paata Ivanisvili
# usage: check_def11.py datafile terms11.txt.exact
# Compares the exact monomial list with the quadratic form computed directly from its definition
# (numerical differentiation with 60 digits in R^4), at random points and random s in J (end points included).
import mpmath as mp, random, sys
from fractions import Fraction as Fr
mp.mp.dps=200 if 'test_box11' in sys.argv[0] else 60
L=open(sys.argv[1]).read().splitlines(); pr=[int(v) for v in L[1].split()]; sm6,hm6,nt=[int(v) for v in L[2].split()]
DAT=[l.split() for l in L[3:]]; DAT=[(w[0],)+tuple(int(v) for v in w[1:]) for w in DAT]; assert len(DAT)==nt
nm=lambda v: mp.sqrt(sum(a*a for a in v)); x=[mp.mpf(1),0,0,0]; dist=lambda p: nm([p[0]-1,p[1],p[2],p[3]]); dot=lambda a,b: sum(u*v for u,v in zip(a,b))
class Def:
    def __init__(S,s):
        S.s=s; sg=s-mp.mpf(7)/5; v=[mp.mpf(pr[1+2*k])/1000+mp.mpf(pr[2+2*k])/1000*sg for k in range(8)]
        S.s1,S.e,S.m=v[0],v[1],v[2]; S.n0=1-(S.s1-s)/2; z=(s*10**6-sm6)/hm6; S.z=z
        S.T=[(t,q,(l+dl*sg)/1000,(j+dj*sg)/1000,(g+dg*sg)/1000,k,(c0+c1*z)/mp.mpf(10)**9) for (t,q,l,dl,j,dj,g,dg,k,c0,c1) in DAT]
    def f(S,l,j,g,k,r,P): return r**l*P**j*((1+P*P)/2)**(g/2)*(P*P-1)**k
    def Hrp(S,r,P): return sum(co*S.f(l,j,g,k,r,P) for (t,q,l,j,g,k,co) in S.T if t=='H')
    def H(S,p): return S.Hrp(dist(p),nm(p))
    def G(S,p):
        r,P=dist(p),nm(p); return P**(S.e-S.s-1)*(S.n0*(r/P)**(-S.s-1)+S.Hrp(r/P,1/P))-S.n0*r**(-S.s-1)
    def field(S,t,p):
        r,P=dist(p),nm(p); a=b=mp.mpf(0)
        for (tt,q,l,j,g,k,co) in S.T:
            if tt==t:
                v=co*S.f(l,j,g,k,r,P)
                if q==1: a+=v
                else: b+=v
        return [a*(p[i]-x[i])+b*p[i] for i in range(4)]
chi=lambda p: (1+dist(p)**2)**(-mp.mpf(1)/2); hh=mp.mpf(10)**-15
def pd(f,p,i):
    st=hh*min(dist(p),nm(p)); q=lambda c:[p[k]+(c*st if k==i else 0) for k in range(4)]
    return (8*(f(q(1))-f(q(-1)))-(f(q(2))-f(q(-2))))/(12*st)
grad=lambda f,p:[pd(f,p,i) for i in range(4)]
def form(S,p,g,W,c):
    r=dist(p); V=[p[i]-x[i] for i in range(4)]; ch=chi(p); chr_=-r*(1+r*r)**(-mp.mpf(3)/2); s,n0=S.s,S.n0
    dva=lambda t: sum(pd(lambda q,i=i: S.field(t,q)[i],p,i) for i in range(4))+(S.s1-3)*S.field(t,p)[3]/p[3]
    gc=grad(chi,p); u=[g[i]+c*gc[i] for i in range(4)]
    A=(s+1)*r**(-s-1)*(dot(g,V)/r-n0*W/r+c*(chr_+n0*(1-ch)/r))**2+S.H(p)*dot(u,u)+(W+c*ch)*dot(grad(S.H,p),u)-c*dot(grad(S.G,p),u)
    return A+2*W*dot(S.field('A',p),g)+dva('A')*W*W+2*c*dot(S.field('B',p),g)+2*dva('B')*W*c+dva('C')*c*c
q_=lambda a: mp.mpf(Fr(a).numerator)/Fr(a).denominator
f=open(sys.argv[2]).read().split('\n'); w=f[0].split(); g0,g1=q_(w[1]),q_(w[2]); IT=[]; i=1
while i<len(f) and f[i]:
    w=f[i].split(); hd=(w[1],int(w[2]),int(w[3]),(int(w[4]),int(w[5]),int(w[6])),int(w[7])); n,k=int(w[8]),int(w[9]); i+=1; sp=[];tm=[]
    for _ in range(k): v=f[i].split(); sp.append((int(v[1]),q_(v[2]))); i+=1
    for _ in range(n): v=f[i].split(); tm.append((tuple(int(a) for a in v[:7]),q_(v[7]))); i+=1
    IT.append((hd,sp,tm))
def scaled(ch,z,Sm,co,si,r,P):           # scaled entries from the exact list
    e=mp.mpf(pr[3])/1000; sg=g0+g1*z; C=(1+P*P)/2; X=(1+r*r)**(-mp.mpf(1)/2); Y=1/(1+mp.sqrt(1+r*r)); R={}
    if ch=='inf': r_,C_,X_,Y_=r/P,C/P**2,X*P,Y*P
    else: r_,C_,X_,Y_=r,C,X,Y
    base=P if ch=='I' else r_
    for (c,i_,k_,tau,kz),sp,tm in IT:
        if c!=ch: continue
        v=mp.mpf(0)
        for (E,cf) in sp: v+=cf*Sm**(mp.mpf(E)/1000)*(P**e-1)/r
        for (k,cf) in tm: v+=cf*Sm**(mp.mpf(k[0])/1000)*base**(mp.mpf(k[1])/1000)*C_**(mp.mpf(k[2])/2000)*X_**k[5]*Y_**k[6]*co**k[3]*si**k[4]
        R[i_,k_]=R.get((i_,k_),0)+v*z**kz*Sm**(tau[0]*sg)*base**(tau[1]*sg)*C_**(tau[2]*sg)
    return R
if __name__=='__main__':
    random.seed(3); worst=0
    for n in range(30):
        ch=['I','0','inf'][n%3]; s=mp.mpf([Fr(1333,1000),Fr(1400,1000)][n%2].numerator)/[1000,5][0] if n<0 else None
        s=[mp.mpf(1333)/1000,mp.mpf(7)/5,mp.mpf(random.uniform(1.333,1.4))][(n//3)%3]; S=Def(s); z=S.z
        sz={'I':10**random.uniform(-4,-.4),'0':10**random.uniform(-4,-.1),'inf':10**random.uniform(.1,4)}[ch]
        d=[random.gauss(0,1) for _ in range(4)]; d[3]=abs(d[3]); qn=mp.sqrt(sum(a*a for a in d)); p=[mp.mpf(a)/qn*sz for a in d]
        if ch=='I': p[0]+=1
        r,P=dist(p),nm(p); g=[mp.mpf(random.gauss(0,1)) for _ in range(4)]; W=mp.mpf(random.gauss(0,1))*min(1,r); c=mp.mpf(random.gauss(0,1)); A=form(S,p,g,W,c)
        V=[(p[i]-x[i])/r for i in range(4)]; tau=[p[i]-dot(p,V)*V[i] for i in range(4)]; tau=[-a/nm(tau) for a in tau]
        Wr,Wt=dot(g,V),dot(g,tau); perp=dot(g,g)-Wr**2-Wt**2; zz=[Wr-S.n0*W/r,Wt,W,c]; b=nm(p[1:])
        i0,j0=s+mp.mpf(1)/5,s-mp.mpf(86)/100; N=S.s1+1; et=mp.mpf(4)/10; jd=s+1-S.e-S.m; cz=-2*jd-2+j0
        if ch=='I': co,si,Sm=(p[0]-1)/r,b/r,r; wt=[s+1,i0,s+3-et,s+1+et]
        elif ch=='0': co,si,Sm=p[0]/P,b/P,P; wt=[j0,j0,j0+2,-cz]
        else: co,si,Sm=p[0]/P,b/P,1/P; wt=[-S.m,-S.m,-S.m-2,-(N+mp.mpf(1)/5)]
        M=scaled(ch,z,Sm,co,si,r,P); B=S.H(p)*perp; scale=mp.mpf(0)
        for (i_,k_),v in M.items():
            v=v/Sm**((wt[i_]+wt[k_])/2)*zz[i_]*zz[k_]*(1 if i_==k_ else 2); B+=v; scale+=abs(v)
        worst=max(worst,abs(A-B)/scale); print(ch,'s=%.6f size %.3g'%(float(s),sz),mp.nstr(A,12),mp.nstr(B,12),mp.nstr(abs(A-B)/scale,3))
    print('worst relative difference',mp.nstr(worst,3))
