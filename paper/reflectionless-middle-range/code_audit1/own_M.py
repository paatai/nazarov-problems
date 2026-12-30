# Curated by Paata Ivanisvili
# Own evaluation of M(p;s) directly from (5.6), (5.11), (6.1)-(6.4) of the paper and from the data file (format of code/README.md).
# Nothing is taken from the programs of the paper. Gradients by first order automatic differentiation in p=(p1,p2), 60 digits.
import mpmath as mp
mp.mp.dps=60
class A:                                    # value and gradient
    __slots__=('v','g')
    def __init__(s,v,g=(0,0)): s.v=mp.mpf(v); s.g=(mp.mpf(g[0]),mp.mpf(g[1]))
    def __add__(a,b): b=b if isinstance(b,A) else A(b); return A(a.v+b.v,(a.g[0]+b.g[0],a.g[1]+b.g[1]))
    __radd__=__add__
    def __neg__(a): return A(-a.v,(-a.g[0],-a.g[1]))
    def __sub__(a,b): return a+(-b if isinstance(b,A) else A(-mp.mpf(b)))
    def __rsub__(a,b): return A(b)-a
    def __mul__(a,b): b=b if isinstance(b,A) else A(b); return A(a.v*b.v,(a.g[0]*b.v+a.v*b.g[0],a.g[1]*b.v+a.v*b.g[1]))
    __rmul__=__mul__
    def __pow__(a,e):
        if isinstance(e,int) and e>=0:
            r=A(1)
            for _ in range(e): r=r*a
            return r
        x=mp.power(a.v,e); d=e*x/a.v; return A(x,(d*a.g[0],d*a.g[1]))
def load(fn):
    L=[l.split() for l in open(fn).read().split('\n')[1:] if l.strip()]
    P=list(map(int,L[0])); sm,h,n=map(int,L[1]); T=[(l[0],)+tuple(map(int,l[1:])) for l in L[2:]]; assert len(T)==n
    return P,mp.mpf(sm)/10**6,mp.mpf(h)/10**6,T
class Cert:
    def __init__(c,fn): c.P,c.sm,c.h,c.T=load(fn)
    def par(c,s):
        d=s-mp.mpf(c.P[0])/1000; q=[(mp.mpf(c.P[1+2*i])+c.P[2+2*i]*d)/1000 for i in range(8)]; return q    # s', l, m, i0, j0, eta, eta1, eta2
    def parts(c,p,s):
        """W-independent data at p: H, h0-n0 rho^{-s-1}, chi, F_a, F_b, F_c with divergences"""
        sp,l,m,*_=c.par(s); n0=1-(sp-s)/2; N=sp+1; X=A(p[0],(1,0)); Y=A(p[1],(0,1)); r2=X*X+Y*Y; R2=(X-1)*(X-1)+Y*Y
        rho=R2**mp.mpf('.5'); r=r2**mp.mpf('.5'); d=s-mp.mpf(c.P[0])/1000; half=mp.mpf(1)/2
        def Hf(rho,r,g):
            t=A(0)
            for (ty,q,a,a1,b,b1,e,e1,k,c0,c1) in c.T:
                if ty=='H': t=t+(c0+c1*(s-c.sm)/c.h)/mp.mpf(10)**9*(rho**((a+a1*d)/1000))*(r**((b+b1*d)/1000))*(g**((e+e1*d)/2000))
            return t
        g=(r2+1)*half; H=Hf(rho,r,g)
        ri=r**mp.mpf(-1); H0=(r**(l-s-1))*Hf(rho*ri,ri,(ri*ri+1)*half)                      # (4.3)
        hh=n0*((r**l)-1)*(rho**(-s-1))+H0; chi=(R2+1)**(-half); F={}
        for t in 'ABC':
            S={0:A(0),1:A(0)}
            for (ty,q,a,a1,b,b1,e,e1,k,c0,c1) in c.T:
                if ty==t: S[q]=S[q]+(c0+c1*(s-c.sm)/c.h)/mp.mpf(10)**9*(rho**((a+a1*d)/1000))*(r**((b+b1*d)/1000))*(g**((e+e1*d)/2000))*((r2-1)**k)
            f1,f0=S[1],S[0]; P=(p[0]-1,p[1])
            F[t]=((f1.v*P[0]+f0.v*p[0],f1.v*P[1]+f0.v*p[1]), N*(f1.v+f0.v)+P[0]*f1.g[0]+P[1]*f1.g[1]+p[0]*f0.g[0]+p[1]*f0.g[1])   # (5.2)
        return n0,rho,H,hh,chi,F
    def q(c,p,s,w1,w2,W,cc,D=None):
        """the integrand (5.6) for grad W=(w1,w2), W, c"""
        n0,rho,H,hh,chi,F=c.D; U=W+cc*chi.v; gU=(w1+cc*chi.g[0],w2+cc*chi.g[1]); P=(p[0]-1,p[1]); dr=(P[0]*gU[0]+P[1]*gU[1])/rho.v; dot=lambda a,b:a[0]*b[0]+a[1]*b[1]
        z=(s+1)*rho.v**(-s-1)*(dr-n0*(U-cc)/rho.v)**2+H.v*dot(gU,gU)+U*dot(H.g,gU)-cc*dot(hh.g,gU)
        z+=2*W*dot(F['A'][0],(w1,w2))+F['A'][1]*W*W+2*cc*dot(F['B'][0],(w1,w2))+2*cc*F['B'][1]*W+cc*cc*F['C'][1]
        return z
    def M(c,p,s,basis=None):
        """matrix of the form in the variables given by basis: function v -> (w1,w2,W,c)"""
        s=mp.mpf(s); p=(mp.mpf(p[0]),mp.mpf(p[1])); c.D=c.parts(p,s); b=basis or (lambda v:v); E=[[mp.mpf(i==j) for j in range(4)] for i in range(4)]
        Q=lambda v:c.q(p,s,*b(v)); d=[Q(e) for e in E]; return mp.matrix(4,4) if False else [[d[i] if i==j else (Q([E[i][k]+E[j][k] for k in range(4)])-d[i]-d[j])/2 for j in range(4)] for i in range(4)]
    def hat(c,reg,z,om,s,factor=True):
        """scaled matrix of Section 6.3 in region 0 (pole), 1 (origin), 2 (infinity); times w^{s-7/5}; also H scaled as the tangential entry"""
        s=mp.mpf(s); z=mp.mpf(z); om=mp.mpf(om); C,S=mp.cos(om),mp.sin(om); sp,l,m,i0,j0,eta,eta1,eta2=c.par(s); n0=1-(sp-s)/2; jd=s+1-l-m
        if reg==0: p=(1+z*C,z*S); be=[-s-1,-s-mp.mpf('.2'),-s-mp.mpf('2.6'),-s-mp.mpf('1.4')]; b=lambda v:((v[0]+n0*v[2]/z)*C-v[1]*S,(v[0]+n0*v[2]/z)*S+v[1]*C,v[2],v[3])
        else:
            r=z if reg==1 else 1/z; p=(r*C,r*S); b=lambda v:(v[0]*C-v[1]*S,v[0]*S+v[1]*C,v[2],v[3])
            be=[-j0,-j0,-j0-2,-2*jd-2+j0] if reg==1 else [m,m,m+2,sp+mp.mpf('1.2')]
        k=[z**(-x/2) for x in be]; b0=b; b=lambda v:b0([v[i]*k[i] for i in range(4)])      # scaled variables, so that polarization loses no digits
        M=c.M(p,s,b); rr=mp.sqrt(p[0]**2+p[1]**2); ro=mp.sqrt((p[0]-1)**2+p[1]**2); w=ro*rr/((1+rr**2)/2); w=w/z if reg<2 else w; f=w**(s-mp.mpf('1.4')) if factor else mp.mpf(1)      # near the pole and near 0 the program uses the factor (w/z)^{s-7/5}
        return [[f*M[i][j] for j in range(4)] for i in range(4)], f*c.D[2].v*z**(-be[1])
    def mid(c,p,s):
        s=mp.mpf(s); M=c.M(p,s); rr=mp.sqrt(mp.mpf(p[0])**2+mp.mpf(p[1])**2); ro=mp.sqrt((mp.mpf(p[0])-1)**2+mp.mpf(p[1])**2); f=(ro*rr/((1+rr**2)/2))**(s-mp.mpf('1.4'))
        return [[f*x for x in r] for r in M], f*c.D[2].v
if __name__=='__main__':
    import random
    c=Cert('/tmp/mr/run/cert_S_1333_1400.txt'); print('parameters at s=1.35:',[mp.nstr(x,8) for x in c.par(mp.mpf('1.35'))]); s=mp.mpf('1.35')
    for reg,z,om in ((0,'.1','1'),(1,'.1','1'),(2,'.1','1'),(0,'1e-8','2'),(1,'1e-8','2'),(2,'1e-8','2')):
        M,H=c.hat(reg,z,om,s); E=mp.eigsy(mp.matrix(M),eigvals_only=True); print(reg,z,om,'eig',[mp.nstr(x,5) for x in E],'H',mp.nstr(H,5))
    # exact condition of Section 6.1
    n0=lambda s:(s-mp.mpf('.59'))/2
    for s in (mp.mpf('1.333'),mp.mpf('1.4')): print('sum of the leading coefficients of F_b - n0 l/2 at s =',mp.nstr(s,5),':',mp.nstr(sum((t[9]+t[10]*(s-c.sm)/c.h)/mp.mpf(10)**9 for t in c.T if t[0]=='B' and t[1]==0 and t[2]==-2400 and t[8]==0)-n0(s)*mp.mpf('.11')/2,5))
    print({k:sum(1 for t in c.T if t[0]==k) for k in 'HABC'})
