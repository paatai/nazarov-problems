# Curated by Paata Ivanisvili
"""Step 4b, N=3, l=1: x(lambda) with the gap (1+d-lam,1+d+lam), d=-lam^2/4, all other gaps closed, E_pm=pm2."""
import mpmath as mp
from t2 import energy, polymul_mp
mp.mp.dps=60
def P(factors):
    r=[mp.mpf(1)]
    for root,m in factors:
        for _ in range(m): r=polymul_mp(r,[-mp.mpf(root),mp.mpf(1)])
    return r
A=P([(1,6),(-1,2),(2,2),(-2,2)])
def coeffs(v):
    p1,p2,p3,q1,q2,q3=v
    # det(y-J) without the corner product: y^3 - s1 y^2 + s2 y - s3 ; p_{n} couples n-1,n (p1 couples 0=3 and 1)
    s1=q1+q2+q3
    s2=q1*q2+q2*q3+q3*q1-p1**2-p2**2-p3**2
    s3=q1*q2*q3-q1*p3**2-q2*p1**2-q3*p2**2
    return s1,s2,s3,p1*p2*p3
def solve(lam,tau):
    d=-lam**2/4; e=-1+d; Pi=(1+d)**2
    # Delta*Pi = (y-2)(y-e)^2+2Pi
    t1=2+2*e; t2_=e*e+4*e; t3=2*e*e-2*Pi
    x=[lam*mp.cos(mp.pi*j/3+tau) for j in range(6)]
    v0=[1+x[2]/2,1+x[4]/2,1+x[0]/2,x[3],x[5],x[1]]
    def F(p1,p2,p3,q1,q2,q3):
        s1,s2,s3,pp=coeffs((p1,p2,p3,q1,q2,q3))
        # two gauge conditions: fix phase and minimality via projection on the tangent of the torus
        y=[2*(p3-1),q3,2*(p1-1),q1,2*(p2-1),q2]
        c=sum(y[j]*mp.e**(-1j*mp.pi*j/3) for j in range(6))/3
        ph=mp.im(c*mp.e**(-1j*tau))
        return [s1-t1,s2-t2_,s3-t3,pp-Pi,ph]
    # Gauss-Newton for 5 equations, 6 unknowns (least norm)
    v=mp.matrix(v0)
    for it in range(60):
        f=mp.matrix(F(*v)); J=mp.zeros(5,6); h=mp.mpf(10)**(-25)
        for k in range(6):
            w=v.copy(); w[k]+=h
            f2=mp.matrix(F(*w)); 
            for i in range(5): J[i,k]=(f2[i]-f[i])/h
        dv=J.T*mp.lu_solve(J*J.T,f)
        v=v-dv
        if mp.norm(dv)<mp.mpf(10)**(-45): break
    p1,p2,p3,q1,q2,q3=v
    return [2*(p3-1),q3,2*(p1-1),q1,2*(p2-1),q2],mp.norm(mp.matrix(F(*v)))
for tau in ['0.2','0.9']:
    for lam in ['0.1','0.05','0.025']:
        L=mp.mpf(lam)
        try:
            x,res=solve(L,mp.mpf(tau))
        except ZeroDivisionError:
            print('singular'); continue
        en=energy(x,A)
        print(tau,lam,'res',mp.nstr(res,3),'|x|/lam',mp.nstr(max(abs(z) for z in x)/L,6),' e/lam^8=',mp.nstr(en/L**8,8),' e/lam^4',mp.nstr(en/L**4,4))
