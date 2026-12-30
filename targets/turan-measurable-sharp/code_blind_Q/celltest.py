# Curated by Paata Ivanisvili
# numerical tests of the lemmas used for Theorem Q
import numpy as np
rng=np.random.default_rng(1)
GX,GW=np.polynomial.legendre.leggauss(80); s=(GX+1)/2; W=GW/2
def J(fa,fb,fc):
    """mean over phi uniform on [fa,fb] of log( 2D sin phi/|cos phi-cos phi_c| )  (2D=fb-fa)"""
    tot=0
    for e in (fa,fb):
        l=abs(e-fc)
        if l<1e-12: continue
        # graded at both ends : v=l*q, q=s^4 near 0
        q=s**4; w=W*4*s**3; v=l*q; ph=fc+np.sign(e-fc)*v
        # split to treat a possible zero of sin phi at the end e
        val=np.log((fb-fa)*np.sin(ph)/(2*np.sin(v/2)*np.sin((ph+fc)/2)))
        # second grading for sin(ph)->0 at e=0 or pi
        tot+=np.sum(w*val)*l
    return tot/(fb-fa)
best=-9
for k in range(200000):
    m=rng.integers(4)
    if m==0: a,b=np.sort(rng.random(2))*np.pi
    elif m==1: a=0.0;b=np.pi*rng.random()**2
    elif m==2: b=np.pi*10**(-3*rng.random()); a=b*rng.random()
    else: a,b=np.sort(rng.random(2))*0.3
    if b-a<1e-9: continue
    c=a+(b-a)*rng.random()
    j=J(a,b,c)
    if j>best: best=j;arg=(a,b,c)
print("max J",best,"1+log2",1+np.log(2),arg)
# second moment of a half cell
mx=0
for k in range(100000):
    a,b=np.sort(rng.random(2))*np.pi
    ph=a+(b-a)*s; r=(np.cos(a)-np.cos(ph))/(np.cos(a)-np.cos(b)); mx=max(mx,np.sum(W*r*r),np.sum(W*(1-r)**2))
print("max second moment",mx,8/15)
f=lambda d:d**(8/15)*np.sin(d)**(7/15)
d=np.linspace(1e-6,np.pi/2,200001); g=0.25*np.pi*np.log(2)*(np.pi+d)-f(np.pi/2)-f(d); print("min of (pi log2/4)(pi+d)-f(pi/2)-f(d):",g.min(),"at",d[g.argmin()])
