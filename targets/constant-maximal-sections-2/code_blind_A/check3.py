# Curated by Paata Ivanisvili
# (1) limit action g_p of small rotations in the chart (tau,Lambda); (2) Laplacian in the chart; (3) domain function Psi
import mpmath as mp, numpy as np
mp.mp.dps=40
d=5; m=d-2
rho=mp.mpf('0.7')
def vec(*x): return mp.matrix([mp.mpc(t) for t in x])
def dot(x,y): return sum(x[i]*y[i] for i in range(len(x)))
# a=e1,b=e2,E=span(e3,e4,e5)
def Z(tau,L):
    em=mp.exp(-1j*tau)/2; ep=mp.exp(1j*tau)/2; q=1-sum(l*l for l in L)
    return vec(em+q*ep, 1j*em-1j*q*ep, *L)
def chart(z): # returns tau, Lambda
    w=z[0]-1j*z[1]
    return 1j*mp.log(w), [z[2+j] for j in range(m)]
p=[mp.mpf('0.6'),mp.mpf('-0.3'),mp.mpf('0.8')]
s=mp.mpc('0.4','0.9'); y=[mp.mpc('0.3','-0.2'),mp.mpc('-0.5','0.7'),mp.mpc('0.1','0.25')]
for dl in ('1e-2','1e-4','1e-6','1e-8'):
    dl=mp.mpf(dl); tn=rho-dl
    pn=mp.sqrt(sum(q*q for q in p)); ep=[q/pn for q in p]; ph=mp.sqrt(dl)*pn
    z=Z(1j*tn-1j*dl*s,[mp.sqrt(dl)*q for q in y])
    # rotation k in plane (a,e_p): a->cos a+sin e_p, e_p->cos e_p - sin a
    za=z[0]; zp=sum(ep[j]*z[2+j] for j in range(m))
    na=mp.cos(ph)*za-mp.sin(ph)*zp; npp=mp.sin(ph)*za+mp.cos(ph)*zp
    k=vec(na,z[1],*[z[2+j]+(npp-zp)*ep[j] for j in range(m)])
    tk,Lk=chart(k)
    sk=(1j*tn-tk)/(1j*dl); yk=[l/mp.sqrt(dl) for l in Lk]
    yp=sum(y[j]*p[j] for j in range(m)); p2=pn**2
    gs=s+mp.exp(-rho)*(yp+p2/2*mp.cosh(rho)); gy=[y[j]+p[j]*mp.cosh(rho) for j in range(m)]
    # Psi
    y2=sum(abs(t)**2 for t in y); yy=sum(t*t for t in y)
    Psi=1+s.real-(y2-mp.exp(-2*rho)*mp.re(yy))/(2*mp.sinh(2*rho))
    gy2=sum(abs(t)**2 for t in gy); gyy=sum(t*t for t in gy)
    Psig=1+mp.re(gs)-(gy2-mp.exp(-2*rho)*mp.re(gyy))/(2*mp.sinh(2*rho))
    tz=mp.asinh(mp.sqrt(sum(mp.im(z[i])**2 for i in range(d))))
    print(mp.nstr(dl,3),'|sk-gs|=',mp.nstr(abs(sk-gs),5),'|yk-gy|=',mp.nstr(max(abs(yk[j]-gy[j]) for j in range(m)),5),
          'Psi=',mp.nstr(Psi,8),'Psi(g)=',mp.nstr(Psig,8),'(rho-t)/dl=',mp.nstr((rho-tz)/dl,8))
# Laplacian: F entire on C^d, sphere Laplacian = Delta F - (z.grad)^2 F - (d-2) z.grad F
import sympy as sp
X=sp.symbols('x1:6'); 
F=(X[0]+2*X[1]-X[2])**3*(X[3]+X[0])+X[4]**2*X[1]+sp.exp(X[0]*X[2])
Eu=lambda G: sum(X[i]*sp.diff(G,X[i]) for i in range(5))
LapS=sum(sp.diff(F,X[i],2) for i in range(5))-Eu(Eu(F))-(d-2)*Eu(F)
T=sp.symbols('T'); L=sp.symbols('L1:4')
q=1-sum(l*l for l in L)
zz=[sp.exp(-sp.I*T)/2+q*sp.exp(sp.I*T)/2, sp.I*sp.exp(-sp.I*T)/2-sp.I*q*sp.exp(sp.I*T)/2]+list(L)
G=F.subs(dict(zip(X,zz)),simultaneous=True)
D=lambda G,v: sp.diff(G,v)
LG=D(D(G,T),T)-sp.I*(d-2)*D(G,T)-2*sp.I*sum(L[j]*D(D(G,L[j]),T) for j in range(3))
LG+=sum(D(sum(((1 if j==k else 0)-L[j]*L[k])*D(G,L[k]) for k in range(3)),L[j]) for j in range(3))
pt={T:sp.Rational(3,10)+sp.I*sp.Rational(7,10),L[0]:sp.Rational(1,5)+sp.I/3,L[1]:-sp.Rational(2,5),L[2]:sp.I/4}
lhs=sp.N(LapS.subs(dict(zip(X,[z.subs(pt) for z in zz])),simultaneous=True),20); rhs=sp.N(LG.subs(pt),20)
print('Laplacian check:',lhs,rhs)
