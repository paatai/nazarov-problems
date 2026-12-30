# Curated by Paata Ivanisvili
import numpy as np
from math import *
from lam import Lam
from multiprocessing import Pool
c=0.6896416352122605
def f(t):
    x,y,a=t; return Lam(1-x,1-y,asin(a))[0]-c
if __name__=='__main__':
    X=[0,.005,.02,.05,.08,.12,.16,.2,.25]; A=np.round(np.concatenate([np.arange(-.3,-.05,.025),np.arange(-.05,.051,.01),np.arange(.075,.301,.025)]),4)
    T=[(x,y,float(a)) for x in X for y in X for a in A if abs(x-y)<=.17]
    with Pool(8) as p: R=p.map(f,T,chunksize=20)
    for C1,C2,C4 in ((.03,.13,.08),(.03,.12,.085),(.029,.12,.085),(.031,.13,.07)):
        g=[(r-(C1*(x+y)+C2*abs(a)*abs(x-y)-C4*a*a),x,y,a) for (x,y,a),r in zip(T,R)]
        print(C1,C2,C4,'max',max(g), 'max of ratio at x+y>0', max(q[0]/(q[1]+q[2]) for q in g if q[1]+q[2]>0))
