# Curated by Paata Ivanisvili
# numerical check of Theorem 1.5(c) and Proposition 10.1(c) with zonal harmonics, mpmath-free double precision with Gauss-Gegenbauer
import numpy as np
from scipy.special import gegenbauer, roots_gegenbauer
def setup(d,L=60,n=160):
    al=(d-2)/2
    z,w=roots_gegenbauer(n,al) if al>0 else np.polynomial.legendre.leggauss(n)
    # weight (1-z^2)^(al-1/2) = (1-z^2)^((d-3)/2): correct for S^{d-1}
    w=w/w.sum()
    P=[];
    for l in range(0,L+1):
        p=gegenbauer(l,al); p=np.poly1d(p.coeffs/p(1.0)); P.append(p)
    return z,w,P
def r(l,d):
    v=1.0
    for i in range(l//2): v*=(2*i+1)/(d-1+2*i)
    return (-1)**(l//2)*v
def S_rel(h,f,w,d):
    a=np.sum(w*h*f); return np.sum(w*h*f*np.log(f*h**(d+1)))/a-2*np.log(a)
for d in (3,4,5,7):
    z,w,_=setup(d,10)
    al=(d-2)/2
    for l in (2,4,6):
        p=gegenbauer(l,al); p=np.poly1d(p.coeffs/p(1.0))
        n2=np.sum(w*p(z)**2); p=p/np.sqrt(n2)
        lam=l*(l+d-2); mu=(d-1)*r(l,d)
        for t in (2e-3,):
            res=[]
            for sg in (1,-1):
                tt=t*sg
                h=1+tt*p(z); hz=tt*p.deriv()(z); hzz=tt*p.deriv(2)(z)
                f=(h-z*hz+(1-z**2)*hzz)*(h-z*hz)**(d-2)
                S1=S_rel(h,f,w,d)
                # Pi K
                hp=np.zeros_like(z); hpz=np.zeros_like(z); hpzz=np.zeros_like(z)
                for k in range(0,l*(d-1)+1,2):
                    if k>40: break
                    q=gegenbauer(k,al); q=np.poly1d(q.coeffs/q(1.0)); nq=np.sum(w*q(z)**2)
                    c=np.sum(w*f*q(z))/nq
                    lk=k*(k+d-2); kap=(d-1)*r(k,d)/(d-1-lk)
                    hp+=c*kap*q(z); hpz+=c*kap*q.deriv()(z)*np.ones_like(z); hpzz+=c*kap*q.deriv(2)(z)*np.ones_like(z)
                fp=(hp-z*hpz+(1-z**2)*hpzz)*(hp-z*hpz)**(d-2)
                S2=S_rel(hp,fp,w,d); res.append((S1,S2))
            s1=(res[0][0]+res[1][0])/2; s2=(res[0][1]+res[1][1])/2
            q1=t*t/2*(lam-d)*(lam-2*d)
            print(d,l,'S(K)-S(B): num %.6e formula %.6e | S(PiK)-S(B): num %.6e formula %.6e'%(s1,q1,s2,q1*mu*mu))
# Proposition 10.1(c)
print('Prop 10.1(c), d=3')
d=3; z,w,_=setup(3,10,200); al=0.5
for l in (2,4,6,8):
    p=gegenbauer(l,al); p=np.poly1d(p.coeffs/p(1.0)); p=p/np.sqrt(np.sum(w*p(z)**2))
    rl=r(l,3); kl=-2*rl/((l-1)*(l+2)); t=2e-3; vals=[]
    for sg in (1,-1):
        f=1+sg*t*p(z)
        def cos_tr(F):  # (1/2)int|u.x|F dx = pi * sum kap_k F_k ; returns values and derivatives
            H=np.zeros((3,len(z)))
            for k in range(0,21,2):
                q=gegenbauer(k,al); q=np.poly1d(q.coeffs/q(1.0)); nq=np.sum(w*q(z)**2)
                c=np.sum(w*F*q(z))/nq*np.pi*(2*r(k,3)/(2-k*(k+1)))
                H[0]+=c*q(z); H[1]+=c*q.deriv()(z)*np.ones_like(z); H[2]+=c*q.deriv(2)(z)*np.ones_like(z)
            return H
        H=cos_tr(f); k_=H[0]; g=(H[0]-z*H[1]+(1-z**2)*H[2])*(H[0]-z*H[1])
        H2=cos_tr(g); hh=H2[0]; g2=(H2[0]-z*H2[1]+(1-z**2)*H2[2])*(H2[0]-z*H2[1])
        volL=4*np.pi*np.sum(w*k_*g)/3; volPL=4*np.pi*np.sum(w*hh*g2)/3
        m=f*hh; m=m/np.sum(w*m); mp=g*k_/np.sum(w*g*k_)
        R=np.sum(w*m*np.log(f*hh**4))-np.sum(w*mp*np.log(g*k_**4))-np.log(volPL/volL)
        vals.append(R)
    R=(vals[0]+vals[1])/2
    print(l,'R num %.6e  formula %.6e'%(R,t*t/2*(1-4*rl**2)*(1+6*rl*kl-4*kl**2)))
