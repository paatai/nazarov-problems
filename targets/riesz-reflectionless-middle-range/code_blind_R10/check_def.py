# Curated by Paata Ivanisvili
# Compares the monomial expansion (terms.txt) with the quadratic form computed directly from its definition
# (numerical differentiation with 60 digits in R^4, coordinates (y1,y2,y3,t)).
import mpmath as mp, random, sys
mp.mp.dps=60
import sys
F=sys.argv[1]   # path of n047_R10_cert_s1400.txt
L=open(F).read().splitlines(); par=[int(v) for v in L[1].split()]
s,s1,e,m,i0,j0,eta,eta1,eta2=[mp.mpf(v)/1000 for v in par[:9]]
T=[(w[0],int(w[1]),mp.mpf(int(w[2]))/1000,mp.mpf(int(w[3]))/1000,mp.mpf(int(w[4]))/1000,int(w[5]),mp.mpf(int(w[6]))/10**9) for w in (l.split() for l in L[2:])]
kap=s1-s; n0=1-kap/2; N=s1+1; x=[mp.mpf(1),0,0,0]
nm=lambda v: mp.sqrt(sum(a*a for a in v))
dist=lambda p: nm([p[0]-1,p[1],p[2],p[3]])
def fun(l,j,g,k,r,P): return r**l*P**j*((1+P*P)/2)**(g/2)*(P*P-1)**k
def Hrp(r,P): return sum(co*fun(l,j,g,k,r,P) for (t,q,l,j,g,k,co) in T if t=='H')
H=lambda p: Hrp(dist(p),nm(p))
def h0(p):
    r,P=dist(p),nm(p); return P**(e-s-1)*(n0*(r/P)**(-s-1)+Hrp(r/P,1/P))
G=lambda p: h0(p)-n0*dist(p)**(-s-1)
chi=lambda p: (1+dist(p)**2)**(-mp.mpf(1)/2)
def field(t,p):
    r,P=dist(p),nm(p); a=b=mp.mpf(0)
    for (tt,q,l,j,g,k,co) in T:
        if tt==t:
            v=co*fun(l,j,g,k,r,P)
            if q==1: a+=v
            else: b+=v
    return [a*(p[i]-x[i])+b*p[i] for i in range(4)]
hh=mp.mpf(10)**-15
def pd(f,p,i):
    st=hh*min(dist(p),nm(p)); q=lambda c:[p[k]+(c*st if k==i else 0) for k in range(4)]
    return (8*(f(q(1))-f(q(-1)))-(f(q(2))-f(q(-2))))/(12*st)
grad=lambda f,p:[pd(f,p,i) for i in range(4)]
def dva(t,p): return sum(pd(lambda q,i=i: field(t,q)[i],p,i) for i in range(4))+(s1-3)*field(t,p)[3]/p[3]
dot=lambda a,b: sum(u*v for u,v in zip(a,b))
def form(p,g,W,c):
    r=dist(p); V=[p[i]-x[i] for i in range(4)]; ch=chi(p); chr_=-r*(1+r*r)**(-mp.mpf(3)/2)
    gc=grad(chi,p); u=[g[i]+c*gc[i] for i in range(4)]
    A=(s+1)*r**(-s-1)*(dot(g,V)/r-n0*W/r+c*(chr_+n0*(1-ch)/r))**2+H(p)*dot(u,u)+(W+c*ch)*dot(grad(H,p),u)-c*dot(grad(G,p),u)
    return A+2*W*dot(field('A',p),g)+dva('A',p)*W*W+2*c*dot(field('B',p),g)+2*dva('B',p)*W*c+dva('C',p)*c*c
# monomials
MM={}
f=open('terms.txt').read().split('\n'); i=0
while i<len(f) and f[i]:
    w=f[i].split(); ch=w[1]; key=(int(w[2]),int(w[3])); n,k=int(w[4]),int(w[5]); i+=1; sp=[];tm=[]
    for _ in range(k): v=f[i].split(); sp.append((int(v[1]),mp.mpf(float.fromhex(v[2])))); i+=1
    for _ in range(n): v=f[i].split(); tm.append((tuple(int(a) for a in v[:7]),mp.mpf(float.fromhex(v[7])))); i+=1
    MM[ch,key]=(sp,tm)
SC={'I':(1200,800,2000,1400),'0':(270,270,1270,1480),'inf':(770,770,1770,1895)}
def Mprime(ch,p):
    r,P=dist(p),nm(p); C=(1+P*P)/2; X=(1+r*r)**(-mp.mpf(1)/2); Y=1/(1+mp.sqrt(1+r*r)); b=nm([p[1],p[2],p[3]])
    if ch=='I': Sm=r; co,si=(p[0]-1)/r,b/r
    else: co,si=p[0]/P,b/P; Sm=P if ch=='0' else 1/P
    M=mp.zeros(4); w=SC[ch]
    for (c,(i_,k_)),(sp,tm) in MM.items():
        if c!=ch: continue
        v=mp.mpf(0)
        for (E,cf) in sp: v+=cf*Sm**(mp.mpf(E)/1000)*(P**e-1)/r
        for (k,cf) in tm:
            if ch=='I': z=r**(mp.mpf(k[0])/1000)*P**(mp.mpf(k[1])/1000)*C**(mp.mpf(k[2])/2000)*X**k[5]*Y**k[6]
            elif ch=='0': z=P**(mp.mpf(k[0])/1000)*r**(mp.mpf(k[1])/1000)*C**(mp.mpf(k[2])/2000)*X**k[5]*Y**k[6]
            else: z=P**(-mp.mpf(k[0])/1000)*(r/P)**(mp.mpf(k[1])/1000)*(C/P**2)**(mp.mpf(k[2])/2000)*(X*P)**k[5]*(Y*P)**k[6]
            v+=cf*z*co**k[3]*si**k[4]
        v/=Sm**(mp.mpf(w[i_]+w[k_])/1000) if ch!='inf' else P**(mp.mpf(w[i_]+w[k_])/1000)
        M[i_,k_]=v; M[k_,i_]=v
    return M
random.seed(5); worst=0
for n in range(24):
    ch=['I','0','inf'][n%3]; sz={'I':10**random.uniform(-4,-.4),'0':10**random.uniform(-4,-.1),'inf':10**random.uniform(.1,4)}[ch]
    d=[random.gauss(0,1) for _ in range(4)]; d[3]=abs(d[3]); q=mp.sqrt(sum(a*a for a in d)); p=[mp.mpf(a)/q*sz for a in d]
    if ch=='I': p[0]+=1
    g=[mp.mpf(random.gauss(0,1)) for _ in range(4)]; W=mp.mpf(random.gauss(0,1))*min(1,dist(p)); c=mp.mpf(random.gauss(0,1))
    A=form(p,g,W,c); r=dist(p); V=[(p[i]-x[i])/r for i in range(4)]
    tau=[p[i]-dot(p,V)*V[i] for i in range(4)]; tau=[a/nm(tau) for a in tau]   # orth. to V in the plane of e1,p ; p.tau>0 ; the program uses p.tau=-sin
    tau=[-a for a in tau]
    Wr,Wt=dot(g,V),dot(g,tau); perp=dot(g,g)-Wr**2-Wt**2; z=mp.matrix([Wr-n0*W/r,Wt,W,c]); M=Mprime(ch,p)
    Bv=(z.T*M*z)[0]+H(p)*perp; scale=sum(abs(z[i]*M[i,k]*z[k]) for i in range(4) for k in range(4))
    worst=max(worst,abs(A-Bv)/scale); print(ch,'size %.3g'%sz,mp.nstr(A,12),mp.nstr(Bv,12),mp.nstr(abs(A-Bv)/scale,3))
print('worst relative difference',mp.nstr(worst,3))
