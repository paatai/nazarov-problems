# Curated by Paata Ivanisvili
"""Program C (large tilt; check of the proof by hand of step C).  b=pi/2-delta in [0,b1], 0<=v<=b (top level cos v):
   (2cos v - cos b) < 6*C*(1+sqrt(1+sin(b-v))),  C=0.0838715.   Substitution v=b*r, r in [0,1].   usage: prog_C.py b1"""
import sys,time
from flint import arb,ctx
ctx.prec=64
C=arb("0.0838715")
def ball(a,b): a,b=arb(a),arb(b); return arb((a+b)/2,(b-a)/2)
t0=time.time(); b1=float(sys.argv[1]); st=[((0.0,b1),(0.0,1.0))]; n=0
while st:
    x=st.pop(); n+=1; b,r=ball(*x[0]),ball(*x[1]); v=b*r
    if bool(2*v.cos()-b.cos()<6*C*(1+(1+(b*(1-r)).sin()).sqrt())): continue
    w=[(x[0][1]-x[0][0]),(x[1][1]-x[1][0])*0.4]; j=w.index(max(w))
    if w[j]<1e-5: print("FAILED at",x); break
    lo,hi=x[j]; m=(lo+hi)/2; st+= [x[:j]+((lo,m),)+x[j+1:],x[:j]+((m,hi),)+x[j+1:]]
else: print("large tilt inequality on [0,%g]: PROVED"%b1)
print("boxes",n,"time %.1f s"%(time.time()-t0))
