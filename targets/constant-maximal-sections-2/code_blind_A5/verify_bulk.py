# Curated by Paata Ivanisvili
# Rigorous check (ball arithmetic, Arb through python-flint) of inequality (BULK) of the blind reconstruction, N110 Theorem 19:
#   for kappa in [0.02, pi/6], 0 < a <= pi/3 - kappa:   2 * I * N * sin(3 kappa) > sin(a)^2 * F^2,
# where I is one of three explicit lower bounds of int_kappa^{kappa+a} sin(kappa+a-x) F(x) / sin(3x)^2 dx:
#  I1 = Fw*(J/9 + 5/18*(1-cos a)),  J = s/k - C*L - (s-a*C)/(k+a) - s/2*T2,  L = log(1+a/k), T2 = a-2kL+ka/(k+a)
#  I2 = Fw*(sqrt3/2)*(1-cos a)
#  I3 = Fw*cos(k+a)/sin(3(k+a))^2*(1-cos a)   (only for k+a <= pi/6)
# Usage: python3 verify_bulk.py [start kappa] [ratio of neighbouring kappa]; the proof uses the default 0.02.
# Everything is divided by s^2 = sin(a)^2; (1-cos a)/s^2 = 1/(2 cos(a/2)^2).
import sys, time
from flint import arb, acb, ctx
ctx.prec=80
pi=arb.pi(); s3=arb(3).sqrt(); s6=arb(6).sqrt(); s2=arb(2).sqrt()
Fw=2/(s3*pi); C0=s2/(2*pi*pi)
def ball(lo,hi): return arb((lo+hi)/2,(hi-lo)/2+1e-15)            # 1e-15 covers the rounding of the floats lo, hi, (lo+hi)/2
def ell(m): z=acb(m); return z.elliptic_k().real, z.elliptic_e().real
def fun(k):
    y=pi/6-k; c=y.cos(); m=(pi/3-k).sin()/c; m1=k.sin()/c
    K,E=ell(m); K1,E1=ell(m1)
    x1=c/s2-y.sin()/s6; x3=-c/s2-y.sin()/s6; w=(s2*c).sqrt()
    Im,Ip=2*K/w,2*K1/w; Jm=x3*Im+2*w*(K-E); Jp=x1*Ip-2*w*(K1-E1)
    P=Ip*Im; R=s6*(Jp*Im+Ip*Jm); A=C0*P; B=C0*R/2
    F=(A*A-B*B+3/(pi*pi))/(3*A)
    return A,B,F
def test(k,a,A,B,F,klo,khi,alo,ahi):
    s,C=a.sin(),a.cos(); h=1/(2*(a/2).cos()**2); N=A*(3*k+a).sin()-B*s; rhs=F*F; G=2*N*(3*k).sin()*Fw
    if (G*(s3/2)*h-rhs)>0: return 2
    if khi+ahi<0.5235 and (G*(k+a).cos()/(3*(k+a)).sin()**2*h-rhs)>0: return 3
    if alo>0.05*klo:
        L=(1+a/k).log(); T2=a-2*k*L+k*a/(k+a); J=s/k-C*L-(s-a*C)/(k+a)-s/2*T2
        if (G*(J/(9*s*s)+arb(5)/18*h)-rhs)>0: return 1
    return 0
cnt={1:0,2:0,3:0}; mind=1.0
def rec(klo,khi,alo,ahi,A,B,F,k,depth):
    global mind
    r=test(k,ball(alo,ahi),A,B,F,klo,khi,alo,ahi)
    if r: cnt[r]+=1; mind=min(mind,ahi-alo); return
    if depth>40: print("FAILED at",klo,khi,alo,ahi); sys.exit(1)
    mid=(alo+ahi)/2; rec(klo,khi,alo,mid,A,B,F,k,depth+1); rec(klo,khi,mid,ahi,A,B,F,k,depth+1)
t0=time.time(); klo=float(sys.argv[1]) if len(sys.argv)>1 else 0.02; step=float(sys.argv[2]) if len(sys.argv)>2 else 1.0008; print('start kappa =',klo); top=0.5235987755983100; nk=0      # top > pi/6
print("top - pi/6 > 0:", bool(arb(top)-pi/6>0))
while klo<top:
    khi=min(klo*step,top); k=ball(klo,khi); A,B,F=fun(k)
    amax=1.0471975511966100-klo                                # >= pi/3 - kappa for all kappa in the interval
    rec(klo,khi,0.0,amax,A,B,F,k,0); nk+=1; klo=khi
print("pi/3 bound ok:", bool(arb(1.0471975511966100)-pi/3>0)); print("VERIFIED: kappa-intervals %d, boxes by bound I1/I2/I3: %s, smallest a-width %.2e, time %.0f s"%(nk,cnt,mind,time.time()-t0))
