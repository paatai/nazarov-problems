# Curated by Paata Ivanisvili
# two clusters: compare log|P|/m on E with its value at the base point; L = mean of log 1/(t-x*)
import numpy as np
from multiprocessing import Pool
from flint import acb, arb
from peaks import setup, ev, val, realzeros
from ysign2 import Kxx
def study(q):
    s,ka,kb,E=q; m=ka+kb-1; S=round(s*m*16)/16; cl=[(-S/2,kb),(S/2,ka)]
    g=np.linspace(0,E[0][0],9); v=[Kxx(cl,E,float(x)) for x in g]; i=int(np.argmax(v)); x0=float(g[i])
    idx,c=setup(cl,E,1300,x0); 
    def PQ(x):
        X=arb(float(x))-arb(.5); a=acb(0);b=acb(0)
        for (i,j),u in zip(idx,c):
            if i==1: a+=u*X**j
            else: b+=u*X**j
        return float(abs(a).log().mid()),float(abs(b).log().mid()),float(abs(val(cl,idx,c,float(x))).log().mid())
    p0,q0,u0=PQ(x0); gr=np.concatenate([np.linspace(a,b,60) for a,b in E]); W=np.array([PQ(x) for x in gr])
    return q,x0,(max(v)/(2*m)),((W[:,0].max()-p0)/m,(W[:,1].max()-q0)/m,(W[:,2].max()-u0)/m,(p0-u0)/m,(q0-u0)/m), float(np.mean(W[:,0]-p0)/m), float(np.mean(W[:,1]-q0)/m)
if __name__=="__main__":
    Es=[[(.1,.3),(.7,1.)],[(.05,.45),(.8,1.)],[(.3,.4),(.6,1.)],[(.5,1.)],[(.05,.5),(.95,1.)]]
    jobs=[(s,ka,24-ka,E) for E in Es for (ka) in (12,6) for s in (1.,2.,3.,4.,6.)]
    with Pool(8) as P:
        for q,x0,V,r,mp,mq in P.imap(study,jobs):
            print("E=%s (%d,%d) s=%.1f x*=%.2f V=%.3f | max_E log|P/P(x*)|/m = %.3f, Q: %.3f | averages %.3f %.3f | log|P(x*)/q(x*)|/m=%.3f, Q %.3f"%(q[3],q[1],q[2],q[0],x0,V,r[0],r[1],mp,mq,r[3],r[4]),flush=True)
