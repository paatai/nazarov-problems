# Curated by Paata Ivanisvili
# SU(4) on R^15, tests for constructor_A16.md: (1) exact: the function I_tau of Lemma 60 against the polynomials of su4_global_cert.py;
# (2) numerical: the identity (2.3) for the unit ball; (3) numerical: Lemma 60 for a random non-spherical set in the chamber.
import sympy as sp, random, numpy as np
from math import gamma, pi as PI
from su4_global_cert import polys, var, const, ETA
a,b,c,al,be,ga,t=sp.symbols('a b c alpha beta gamma tau'); x=(a,b,c); N=(al,be,ga)
Dp=lambda a,b,c:(a+b)*(b+c)*(a+b+c); Pp=lambda a,b,c:(15*a**2+25*a*b+20*a*c+20*b**2+25*b*c+15*c**2)*(a+b)*(b+c)-2*b**4
D=Dp(*x); F=Pp(*x)/D; dN=lambda f:sum(sp.diff(f,u)*v for u,v in zip(x,N))
Lt=lambda f:2*(sp.diff(f,a,2)+sp.diff(f,b,2)+sp.diff(f,c,2))-2*sp.diff(f,a,b)-2*sp.diff(f,b,c)
pi=a*b*c*D; LE=lambda f:Lt(sp.expand(sp.cancel(pi*f)))/pi
ip=(3*a*al+4*b*be+3*c*ga+2*(a*be+b*al)+(a*ga+c*al)+2*(b*ga+c*be))/4
Psi=(24*t*(a-c)*(2*a*b+a*c+2*b**2+2*b*c)+12*t**2*(a**2+c**2+3*a*c+6*b*(a+b+c))+12*t**3*(a-c)+3*t**4)/D
Psi1=24*(a/(a+b)-c/(b+c)+(a-c)/(a+b+c)); m0=2*b**2+3*(a*b+b*c+c*a); m2=24*m0+2*(a**2+c**2); Phi2=(10*a**2+10*c**2-36*a*c+24*b**2)/D; Psi3=12*(a-c)/D; Psi4=3/D
print("decomposition of Psi:",sp.simplify(Psi-(t*Psi1+t**2*Phi2+t**2*m2/D+t**3*Psi3+t**4*Psi4))==0, " Lap_t(pi)=0:",sp.expand(Lt(sp.expand(pi)))==0," Lap_E(m0/D)=-24/D:",sp.simplify(LE(m0/D)+24/D)==0)
H=(44+(a+c)/b+(a**3+c**3)/(3*a*b*c))/D; print("H = -Lap_E(m2/D)/12:",sp.simplify(H+LE(m2/D)/12)==0)
I=sp.Rational(95,16)*(Pp(*N)/Dp(*N)-dN(F))-dN(t*Psi1+t**2*Phi2+t**3*Psi3+t**4*Psi4)+t**2*H*ip
def ev(P,vals):
    s=0
    for k,v in P.items():
        q=v
        for e,w in zip(k,vals): q*=w**e
        s+=q
    return s
random.seed(2); ok=True; T,Y4,E0,K=polys(var(3),var(4),var(5))    # l,m,n play the role of alpha,beta,gamma
for _ in range(8):
    v=[sp.Rational(random.randint(1,30),random.randint(1,7)) for _ in range(6)]; tt=sp.Rational(random.randint(-20,20),random.randint(1,5)); sb=dict(zip(x+N,v)); sb[t]=tt
    lhs=I.subs(sb)-tt**2*ETA*(ip/D).subs(sb); Dv=D.subs(sb); DN=dN(D).subs(sb); DD=Dp(*N).subs(sb); abc=v[0]*v[1]*v[2]
    c0=sp.Rational(95,16)*ev(E0,v)/(DD*Dv**2); c1=-24*ev(K,v)/Dv**2; S=ev(Y4,v)/(96*abc*DN*Dv**2); c4=3*DN/Dv**2; c3=-12*((v[3]-v[5])*Dv-(v[0]-v[2])*DN)/Dv**2
    ok&=(sp.simplify(lhs-(c0+c1*tt+S*tt**2+c4*tt**2*(tt+c3/(2*c4))**2))==0); ok&=(4*c0*S-c1**2==sp.Rational(ev(T,v))/(384*abc*DD*DN*Dv**4))
print("I_tau - eta tau^2 <x,N>/D = c0+c1 tau+S tau^2+c4 tau^2 (tau+c3/2c4)^2 and 4 c0 S-c1^2 = T/(384 abc D(N) D_N D^4), exact at 8 points:",ok)
rng=np.random.default_rng(0); A=rng.normal(size=(200000,4,4))+1j*rng.normal(size=(200000,4,4)); e=np.linalg.eigvalsh(A+np.conj(np.transpose(A,(0,2,1)))); e=e-e.mean(1,keepdims=True); e/=np.linalg.norm(e,axis=1)[:,None]; g=-np.diff(e[:,::-1],axis=1); A_,B_,C_=g.T
Dn=(A_+B_)*(B_+C_)*(A_+B_+C_); k14=PI**7/gamma(8); S14=2*PI**7.5/gamma(7.5)
print("unit ball, (2.3): mean of Psi_2 %.4f, expected %.4f ; mean of 3 Psi_4 %.4f, expected %.4f"%((12*(A_**2+C_**2+3*A_*C_+6*B_*(A_+B_+C_))/Dn).mean(),np.sqrt(2)*357*k14/S14,(9/Dn).mean(),np.sqrt(2)*63*k14/S14))
# (3) divergence identity on the region { x in chamber : gauge(x) <= 1 } with a random smooth gauge
fI=sp.lambdify((a,b,c,al,be,ga,t),I-sp.Rational(95,16)*(Pp(*N)/Dp(*N)-dN(F)),'numpy'); fL=sp.lambdify((a,b,c,t),LE(Psi),'numpy')
G=np.array([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1.]]); E=np.array([[1,0,0,-1],[0,1,-1,0],[1,-1,-1,1]],float); E/=np.linalg.norm(E,axis=1)[:,None]; GE=G @ E.T; Gi=np.linalg.inv(GE)
n=220; u=(np.arange(n)+.5)/n; U,V=np.meshgrid(u,u); U=U.ravel();V=V.ravel(); p=np.stack([U,(1-U)*V,(1-U)*(1-V)],1); jac=(1-U)/n**2     # simplex a+b+c=1
Xg=p @ Gi.T; nr=np.linalg.norm(Xg,axis=1); th=Xg/nr[:,None]; det=abs(np.linalg.det(Gi)); dom=det*jac/nr**3                              # solid angle element
w=np.array([.3,-.2,.25]); lr=lambda y:(y @ w)+.2*(y @ np.array([.1,.5,-.3]))**2                                                      # log radius as a function of the unit vector
hh=1e-5; gr=np.stack([(lr((th+hh*q)/np.linalg.norm(th+hh*q,axis=1)[:,None])-lr((th-hh*q)/np.linalg.norm(th-hh*q,axis=1)[:,None]))/(2*hh) for q in np.eye(3)],1)
r=np.exp(lr(th)); xs=th*r[:,None]; Nn=th-gr; ga_=xs @ GE.T; Ng=Nn @ GE.T; pv=lambda z:z[:,0]*z[:,1]*z[:,2]*(z[:,0]+z[:,1])*(z[:,1]+z[:,2])*(z.sum(1)); tt=.7
surf=(fI(*ga_.T,*Ng.T,tt)*pv(ga_)**2*r**2*dom).sum(); xg,wg=np.polynomial.legendre.leggauss(20); vol=0
for z,wz in zip((xg+1)/2,wg/2): y=ga_*z; vol+=wz*(fL(*y.T,tt)*pv(y)**2*r**3*z**2*dom).sum()
print("Lemma 60, random set: surface integral %.8e , minus volume integral %.8e"%(surf,-vol))
