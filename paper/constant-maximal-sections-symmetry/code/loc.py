# Curated by Paata Ivanisvili
# local inequality (L): D_a[h](y) > sin^2 a * b^2/(cos a f0 - sin a f0'), h = f0 - 2F, b = -3F/(2 cos 3y)
from mpmath import mp, mpf, ellipk, ellipe, sqrt, sin, cos, pi, radians
mp.dps=30
C0=sqrt(2)/(2*pi**2)
def funcs(y):
    c1=cos(y); m=sin(pi/6+y)/c1; m1=sin(pi/6-y)/c1        # k^2, k'^2
    x1=c1/sqrt(2)-sin(y)/sqrt(6); x2=2*sin(y)/sqrt(6); x3=-c1/sqrt(2)-sin(y)/sqrt(6)
    w=sqrt(x1-x3)
    # I_- = int_{x3}^{x2}, lam = x3+(x2-x3) sn^2 ; I_+ = int_{x2}^{x1}, lam = x1-(x1-x2) sn^2
    Im=2*ellipk(m)/w; Ip=2*ellipk(m1)/w
    # int sn^2 = (K-E)/m
    Jm=x3*Im+(x2-x3)*2*(ellipk(m)-ellipe(m))/m/w
    Jp=x1*Ip-(x1-x2)*2*(ellipk(m1)-ellipe(m1))/m1/w
    Jm*=sqrt(6); Jp*=sqrt(6)
    P=Ip*Im; R=Jp*Im+Ip*Jm; T=Jp*Jm; S=sin(3*y); c=cos(3*y)
    f0=C0*P; f0p=C0*(2*S*P-R)/(2*c); F=C0/3*(P-T); Tp=(R-2*S*T)/(2*c); Fp=C0/3*((2*S*P-R)/(2*c)-Tp)
    return f0,f0p,F,Fp,c
if __name__=="__main__":
    for y in [0,10,20,28]:
        f0,f0p,F,Fp,c=funcs(radians(mpf(y))); print(y,*[mp.nstr(v,8) for v in (f0,f0p,F,Fp)], "Phi0=(F''+F)/2 num:",mp.nstr((mp.diff(lambda t:funcs(t)[2],radians(mpf(y)),2)+F)/2,8))
    import sys
    worst=[]
    for y in [0,2,5,8,10,12,15,18,20,22,24,25,26,27,28,28.5,29,29.3,29.6,29.8,29.9,29.97,29.99,29.999]:
        Y=radians(mpf(y)); f0,f0p,F,Fp,c=funcs(Y); row=[]
        for yp in [-29.99,-29.9,-29,-27,-24,-20,-15,-10,-5,0,5,10,15,20,24,27,29,29.9,29.99]:
            a=radians(mpf(yp)-mpf(y))
            if abs(a)<1e-4: continue
            g0,g0p,G,Gp,_=funcs(radians(mpf(yp)))
            L=(g0-2*G)-cos(a)*(f0-2*F)-sin(a)*(f0p-2*Fp); den=cos(a)*f0-sin(a)*f0p
            Rr=sin(a)**2*(9*F**2/(4*c**2))/den; row.append((float(Rr/L),yp,float(L-Rr),float(den)))
        m=max(row); print("y=%.3f"%y,"max ratio %.4f at y'=%.2f; min L-R %.4f; min den %.3f"%(m[0],m[1],min(r[2] for r in row),min(r[3] for r in row)))
