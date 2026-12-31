# Curated by Paata Ivanisvili
# usage: check_def12.py datafile termsfile.exact [n]
# lam (R12) / lam^ (R13), G and H computed directly from the definitions in the statements (numerical differentiation, 60 digits, points of R^4),
# compared with the values from the exact expansion used by cert12.cpp and with the floating point program num12.py.
import mpmath as mp, random, sys
from fractions import Fraction as Fr
mp.mp.dps=70
class Dat:
    def __init__(S,fn):
        L=open(fn).read().splitlines(); hd=[int(v) for v in L[1].split()]; b=[int(v) for v in L[2].split()]; q=10**5 if hd[0]>10**5 else 10**4
        S.sm=mp.mpf(b[0])/10**6; S.hm=mp.mpf(b[1])/10**6; S.s1=mp.mpf(hd[1])/q; S.e=mp.mpf(hd[2])/q; S.q=q
        S.raw=[(w[0],int(w[1]),mp.mpf(int(w[2]))/q,mp.mpf(int(w[3]))/q,mp.mpf(int(w[4]))/q,int(w[5]),mp.mpf(int(w[6]))/10**9,mp.mpf(int(w[7]))/10**9) for w in (l.split() for l in L[3:])]; assert len(S.raw)==b[2]
        S.mode=any(t[0]=='G' for t in S.raw)
nm=lambda v: mp.sqrt(sum(a*a for a in v)); X0=[mp.mpf(1),0,0,0]; dist=lambda p: nm([p[0]-1,p[1],p[2],p[3]]); dot=lambda a,b: sum(u*v for u,v in zip(a,b))
class Def:
    def __init__(S,D,z):
        S.D=D; S.z=z; S.sg=D.hm*z; S.s=D.sm+S.sg; S.s1=D.s1; S.e=D.e; S.nu=S.s+1; S.n0=1-(S.s1-S.s)/2; S.N=S.s1+1
    def tot(S,t,c,r,P):
        G0=(1+P*P)/2; f=mp.mpf(0)
        for (tt,cc,l,j,g,k,c0,c1) in S.D.raw:
            if tt==t and (c is None or cc==c): f+=(c0+c1*S.z)*r**l*P**j*G0**(g/2)*(P*P-1)**k
        return f*(r*P/G0)**(-S.sg)
    def H(S,p): return S.tot('H',None,dist(p),nm(p))
    def ghat(S,p): return S.tot('G',None,dist(p),nm(p))
    def h0(S,p):
        r,P=dist(p),nm(p); return P**(S.e-S.nu)*(S.n0*(r/P)**(-S.nu)+S.tot('H',None,r/P,1/P))
    def q(S,p): return S.h0(p)-S.n0*dist(p)**(-S.nu)
    def field(S,t,p):
        r,P=dist(p),nm(p); a,b=S.tot(t,1,r,P),S.tot(t,0,r,P); return [a*(p[i]-X0[i])+b*p[i] for i in range(4)]
    def Gm(S,p): return (p[1]**2+p[2]**2+p[3]**2)*S.ghat(p)
hh=mp.mpf(10)**-14
def st(p): return hh*min(dist(p),nm(p),nm(p[1:]))
def pd(f,p,i,h=None):
    h=h or st(p); q=lambda c:[p[k]+(c*h if k==i else 0) for k in range(4)]; return (8*(f(q(1))-f(q(-1)))-(f(q(2))-f(q(-2))))/(12*h)
grad=lambda f,p:[pd(f,p,i) for i in range(4)]
chi=lambda p: (1+dist(p)**2)**(-mp.mpf(1)/2)
def direct(S,p):
    r=dist(p); Ph=[(p[i]-X0[i])/r for i in range(4)]; nu,n0,s1=S.nu,S.n0,S.s1; H=S.H(p); gH=grad(S.H,p); gq=grad(S.q,p); gc=grad(chi,p); ch=chi(p); k=-r*(1+r*r)**(-mp.mpf(3)/2)+n0*(1-ch)/r
    dva=lambda f: sum(pd(lambda q,i=i:f(q)[i],p,i) for i in range(4))+(s1-3)*f(p)[3]/p[3]
    Fa,Fb=S.field('A',p),S.field('B',p); lc=lambda *t: [sum(c*v[i] for c,v in t) for i in range(4)]; h=mp.mpf(1)/2
    a=lc((-nu*n0*r**(-nu-1),Ph),(h,gH),(1,Fa)); al=nu*n0**2*r**(-nu-2)+dva(lambda q:S.field('A',q)); b=lc((nu*r**-nu*k,Ph),(H,gc),(h*ch,gH),(-h,gq),(1,Fb)); be=-nu*n0*r**(-nu-1)*k+h*dot(gH,gc)+dva(lambda q:S.field('B',q)); g=nu*r**-nu*k*k+H*dot(gc,gc)+ch*dot(gH,gc)-dot(gq,gc)
    Ai=lambda u,v: (dot(u,v)-dot(u,Ph)*dot(v,Ph))/H+dot(u,Ph)*dot(v,Ph)/(H+nu*r**-nu)
    G=al-Ai(a,a)
    if not S.D.mode: t0=be-Ai(a,b); return g-Ai(b,b)-t0**2/G,G,H
    j1=(s1-2)/2; n1=(s1-2)/(s1+2); b2=nm(p[1:])**2; gG=grad(S.Gm,p); F=S.field('F',p)
    h2=mp.mpf(10)**-11*min(dist(p),nm(p),nm(p[1:])); lap=0
    for i in range(4):
        q=lambda c:[p[k_]+(c*h2 if k_==i else 0) for k_ in range(4)]; lap+=(-S.Gm(q(2))+16*S.Gm(q(1))-30*S.Gm(p)+16*S.Gm(q(-1))-S.Gm(q(-2)))/(12*h2*h2)
    lap+=(s1-3)*gG[3]/p[3]
    bh=lc((1,b),(h*j1,gG)); gh=g+j1*dot(gG,gc); t0=be-Ai(a,bh); b1=dva(lambda q:S.field('F',q))-h*(lap-2*s1*S.ghat(p)); G1=G+2*s1*H/b2; t1=b1-Ai(a,F)
    return gh-Ai(bh,bh)-t0**2/G-n1*(Ai(F,F)+t1**2/G1),G,H
q_=lambda a: mp.mpf(Fr(a).numerator)/Fr(a).denominator
class Lists:
    def __init__(S,fn):
        f=open(fn).read().split('\n'); w=f[0].split(); S.hm=q_(w[2]); S.s1=q_(w[3])/10**5; S.e=q_(w[4])/10**5; S.mode=int(w[5]); S.W={}; S.IT=[]; i=1
        while i<len(f) and f[i]:
            w=f[i].split(); i+=1
            if w[0]=='W': S.W[w[1]]=[(mp.mpf(int(w[2+2*k]))/10**5,int(w[3+2*k])) for k in range(5)]; continue
            n=int(w[8]); tm=[]
            for _ in range(n): v=f[i].split(); i+=1; tm.append((tuple(int(a) for a in v[:8]),q_(v[8])))
            S.IT.append((w[1],int(w[2]),int(w[3]),(int(w[4]),int(w[5]),int(w[6])),int(w[7]),tm))
    def entries(S,ch,z,Sm,co,si,shift=None):
        sg=S.hm*z; I=ch=='I'; rr=1+(2 if I else -2)*Sm*co+Sm*Sm; B=mp.sqrt(rr); c2=rr if I else Sm*Sm; C=(1+c2)/2; R={}
        if I: u2=1+Sm*Sm; X=u2**(-mp.mpf(1)/2); Y=1/(1+mp.sqrt(u2)); Dd=(B**S.e-1)/Sm
        elif ch=='0': u2=1+rr; X=u2**(-mp.mpf(1)/2); Y=1/(1+mp.sqrt(u2)); Dd=0
        else: u2=Sm*Sm+rr; X=u2**(-mp.mpf(1)/2); Y=1/(Sm+mp.sqrt(u2)); Dd=0
        for (c,i,k,t,kz,tm) in S.IT:
            if c!=ch: continue
            v=mp.mpf(0)
            for (m,cf) in tm: v+=cf*Sm**(mp.mpf(m[0])/10**5)*B**(mp.mpf(m[1])/10**5)*C**(mp.mpf(m[2])/200000)*co**m[3]*si**m[4]*X**m[5]*Y**m[6]*(Dd if m[7] else 1)
            R[i,k]=R.get((i,k),0)+v*z**kz*Sm**(t[0]*sg)*B**(t[1]*sg)*C**(t[2]*sg)
        return R
    def lam(S,ch,z,Sm,co,si):  # returns scaled lam (= S^(2w_3) lam), scaled G, scaled H
        M=S.entries(ch,z,Sm,co,si); W=S.W[ch]; g=lambda i,k: M.get((i,k),mp.mpf(0)); G=g(2,2)-g(0,2)**2/g(0,0)-g(1,2)**2/g(1,1); t0=g(2,3)-g(0,2)*g(0,3)/g(0,0)-g(1,2)*g(1,3)/g(1,1)
        l=g(3,3)-g(0,3)**2/g(0,0)-g(1,3)**2/g(1,1)-t0**2/G
        if S.mode:
            n1=(S.s1-2)/(S.s1+2); EX=W[2][0]-W[1][0]-2; t1=g(2,4)-g(0,2)*g(0,4)/g(0,0)-g(1,2)*g(1,4)/g(1,1); l-=n1*(g(0,4)**2/g(0,0)+g(1,4)**2/g(1,1)+t1**2*si**2/(si**2*G+2*S.s1*g(1,1)*Sm**EX))
        return l,G,g(1,1)
if __name__=='__main__':
    import numpy as np; sys.path.insert(0,'.'); import num12b as nu
    D=Dat(sys.argv[1]); LI=Lists(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 18; random.seed(4); worst=0; wf=0
    ND=nu.load(sys.argv[1])
    for m in range(n):
        ch=['I','0','inf'][m%3]; z=[mp.mpf(-1),mp.mpf(1),mp.mpf(random.uniform(-1,1.05))][(m//3)%3]; S=Def(D,z); sz=mp.mpf(10)**(random.uniform(-6,-.35) if ch!='inf' else random.uniform(.3,14)); th=mp.mpf(random.uniform(.05,3.09)); co,si=mp.cos(th),mp.sin(th); f1,f2=random.gauss(0,1),random.gauss(0,1); t=abs(random.gauss(0,1))+.1; nn=mp.sqrt(mp.mpf(f1)**2+mp.mpf(f2)**2+mp.mpf(t)**2)
        a1=sz*co+(1 if ch=='I' else 0); b1=sz*si; p=[a1,b1*f1/nn,b1*f2/nn,b1*t/nn]; l,G,H=direct(S,p); Sm=sz if ch!='inf' else 1/sz
        L=LI.lam(ch,z,Sm,co,si); W=LI.W[ch]; ex=lambda i: 2*(W[i][0]+W[i][1]*S.sg)/2; fac=lambda i: Sm**ex(i) if ch!='inf' else (1/Sm)**ex(i)
        l2,G2,H2=l*fac(3),G*fac(2),H*fac(1); rel=max(abs(l2-L[0])/(abs(L[0])+mp.mpf(10)**-12),abs(G2/L[1]-1),abs(H2/L[2]-1)); worst=max(worst,rel)
        r,P=dist(p),nm(p); A=lambda v: np.array([float(v)]); ev=nu.Ev(ND,float(S.s)); fl=ev(A(r),A(P),A(b1),A(a1),A((a1-1)*a1+b1*b1),A(P*P-1)); w=abs(mp.mpf(float(fl[0][0]))/l-1); wf=max(wf,w)
        print('%-3s z=%7.4f size %.3g angle %.3f'%(ch,float(z),float(sz),float(th)),'scaled lam',mp.nstr(L[0],10),'G',mp.nstr(L[1],6),'H',mp.nstr(L[2],6),'| rel. diff. definition/list',mp.nstr(rel,3),'| float program',mp.nstr(w,3))
    print('worst: definition/list',mp.nstr(worst,3),' float program',mp.nstr(wf,3))
