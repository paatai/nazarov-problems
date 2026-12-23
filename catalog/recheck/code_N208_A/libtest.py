from flint import arb, ctx, fmpq
from fractions import Fraction as F
from statistics import NormalDist
ctx.prec=200
r2=arb(2).sqrt(); ln2=arb(2).log(); PI=arb.pi(); w=arb(29)/32
def ex(h): f=F(float.fromhex(h)); return arb(f.numerator)/arb(f.denominator)
def Phi(s): return (1+(s/r2).erf())/2
def phi(s): return (-(s*s)/2).exp()/(2*PI).sqrt()
def qtl(t):
    s=arb(NormalDist().inv_cdf(float(t.mid())))
    for _ in range(6): s=(s-(Phi(s)-t)/phi(s)).mid()
    d=arb(2)**-150
    while not (Phi(s-d)<t and Phi(s+d)>t): d=d*4
    return s+arb(0,1)*d
K=1/(2*phi(qtl(1/(2*w)))); a0=4*r2-5; a1=3-2*r2
bad=0; wid=[0]*10; n=0
for line in open('libtest.txt'):
    p=line.split(); xf=float.fromhex(p[0]); x=ex(p[0]); z=ex(p[1]); n+=1
    A=ex((xf*37+1e-3*xf).hex()); 
    s=qtl((1-z)/w); half=arb(1)/2; h=ex((xf*.5).hex()); l=-h.log()
    vals=[A.log(),(-ex((xf*9).hex())).exp(),Phi(ex((8*xf-4).hex())),K*phi(s),K/w*s,x*(-(x.log())/ln2).sqrt(),(l-half)/(l*ln2).sqrt(),-(l+half)/(2*h*l*l.sqrt()*ln2.sqrt()),arb(2)/3*x*(1-x)*(4*r2-3+4*a1*x),arb(2)/3*(4*r2-3)-4*a0*x-8*a1*x*x]
    for i,v in enumerate(vals):
        lo=ex(p[2+2*i]); hi=ex(p[3+2*i])
        if not (lo<=v and v<=hi): bad+=1; print('BAD',i,p[0],v,p[2+2*i],p[3+2*i])
        wid[i]=max(wid[i],float((hi-lo).upper()))
print('points',n,'violations of enclosure',bad); print('largest widths (log,exp,Phi,J,Jp,L,Lp,Lpp,Q,Qp):',['%.1e'%t for t in wid])
