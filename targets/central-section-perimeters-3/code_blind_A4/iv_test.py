# test of iv.hpp against ball arithmetic (python-flint)
import sys
from flint import arb,ctx
ctx.prec=120; L=[l.split() for l in open(sys.argv[1])]; F=lambda s: arb(float.fromhex(s)); bad=0; w=0
for l in L[:-1]:
    x,y,z=map(F,l[:3]); v=[x.exp(),y.log(),x.atan(),x.sin(),x.cos(),z.asin(),y.sqrt()]
    for i,t in enumerate(v):
        lo,hi=F(l[3+2*i]),F(l[4+2*i]); bad+=not(lo<=t and t<=hi); w=max(w,float(hi-lo)/max(1e-3,abs(float(t))))
print('points',len(L)-1,'violations',bad,'largest relative width',w,'pi enclosed:',F(L[-1][0])<=arb.pi() and arb.pi()<=F(L[-1][1]))
