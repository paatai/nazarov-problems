# Curated by Paata Ivanisvili
# Second reading of Yu (N100): independent test of (5), (6), (7) in Section 2.2 of proof.md. Evidence only.
# Closed form used here (own derivation, from (7)): m_l(z) = 2 G((b+1-z)/2) G((b+1+z)/2) / ( G((b-z)/2) G((b+z)/2) ), b = l+a, a=(d-2)/2.
from mpmath import mp, mpf, mpc, loggamma, exp, hyp2f1, diff, cos, sin, re, im
mp.dps = 30
def m(l, a, z):
    b = l + a
    return 2*exp(loggamma((b+1-z)/2)-loggamma((b-z)/2)+loggamma((b+1+z)/2)-loggamma((b+z)/2))
def profile(l, a, z):
    # solution that is regular at the pole: phi(s) = (cos s)^l * F(l+a+z, l+a-z; l+a+1/2; (1-sin s)/2) (Gegenbauer functions)
    return lambda s: cos(s)**l*hyp2f1(l+a+z, l+a-z, l+a+mpf(1)/2, (1-sin(s))/2)
bad=0; w=0
for d in (3,4,5,8):
    a=mpf(d-2)/2
    for l in (0,1,3):
        for z in (a+mpf(5)/2, mpc(a+mpf(7)/2, -mpf('0.7')), mpc(a+mpf(9)/2, -3)):
            f=profile(l,a,z); f0=f(mpf(0))
            md=-diff(f,0)/f0
            e=abs(md-m(l,a,z))/(1+abs(md)); w=max(w,e)
print("closed form of m_l(z) against the regular solution (2F1): largest relative difference", mp.nstr(w,3))
w=0
for d in (3,4,5,8):
    a=mpf(d-2)/2
    for l in range(0,6):
        for z in (a+mpf(5)/2, mpc(a+mpf(7)/2,-1)):
            b=l+a; w=max(w,abs(m(l,a,z)*m(l+1,a,z)-(b*b-z*z)))
print("identity (7): largest error", mp.nstr(w,3))
mp.dps=20
taus=[mpf(0)]+[mpf(10)**e for e in (-6,-3,-2)]+[mpf(x) for x in ('0.05','0.125','0.3','0.6','1','2','5','10','30','100','300')]
for d in (3,4,5,6,9,15):
    a=mpf(d-2)/2; c6=c5=cn=mpf(0)
    for k in list(range(1,12))+[20,21,40,41,80,81,160]:
        lam=a+k+mpf(1)/2
        if lam<2: continue
        for l in list(range(0,2*int(lam)+6))+[4*int(lam),10*int(lam)]:
            for t in taus:
                z=mpc(lam,-t); v=m(l,a,z)
                c6=max(c6,abs(v)/(l+lam+t+1)); c5=max(c5,-re(v)/lam)
                if t>0: n2=im(v)/(2*lam*t)
                else:
                    h=mpf(10)**(-8); n2=im(m(l,a,mpc(lam,-h)))/(2*lam*h)
                if n2<0: bad+=1
                cn=max(cn,n2)
    print("d=%2d: sup |m|/(l+lam+|tau|+1) = %s ; sup (-Re m)/lam = %s ; sup ||u||^2 = %s"%(d,mp.nstr(c6,5),mp.nstr(c5,5),mp.nstr(cn,5)))
print("negative values of ||u||^2 (must be 0):",bad)
