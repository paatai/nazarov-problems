# Curated by Paata Ivanisvili
# (PB) Lambda(1-x,1-y;a) <= c+.032(x+y)+.13|a||x-y|-.07a^2 : relative slack on a grid (numerical maximisation over the two arc angles)
import numpy as np
from math import *
from lam import Lam
from multiprocessing import Pool
c=0.6896416352122605
def f(t): x,y,a=t; return Lam(1-x,1-y,asin(a))[0]-c
if __name__=='__main__':
    X=[0,.001,.003,.01,.025,.05,.08,.11,.14,.17,.2,.225,.25]; A=[0,.003,.01,.02,.03,.045,.06,.08,.1,.125,.15,.175,.2,.225,.25,.275,.3]
    T=[(x,y,s*a) for x in X for y in X for a in A for s in (1,-1) if abs(x-y)<=.1701 and not (a==0 and s<0) and x+y+a>0]
    with Pool(8) as p: R=p.map(f,T,chunksize=20)
    sl=[((.032*(x+y)+.13*abs(a)*abs(x-y)-.07*a*a-r)/(x+y+a*a),x,y,a) for (x,y,a),r in zip(T,R)]
    print('points',len(T),'smallest slack/(x+y+a^2):',sorted(sl)[:4])
    oms=np.linspace(.3,pi/2,60); print('tilt only, |a|>=sin(.3): max Lambda-c',max(f((0,0,sin(o))) for o in oms))
