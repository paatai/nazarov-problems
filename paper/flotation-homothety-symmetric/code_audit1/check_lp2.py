"""LP test of Lemma 6.3 with the hypothesis 'f_Q not constant on an interval' (lower bound lo>0 for |df_i|)."""
import numpy as np, collections
from scipy.optimize import linprog
rng=np.random.default_rng(7); n=400
def curve():
    th=np.sort(rng.uniform(0,2*np.pi,n)); a=rng.uniform(.5,2); p=rng.uniform(1.3,4)
    r=(np.abs(np.cos(th)/a)**p+np.abs(np.sin(th))**p)**(-1/p); return np.stack([r*np.cos(th),r*np.sin(th)],1)
def run(k,lo):
    P=curve(); m=(P+np.roll(P,-1,0))/2
    ph=rng.uniform(0,2*np.pi); e=np.array([np.cos(ph),np.sin(ph)]); e1=np.array([-e[1],e[0]])
    s=P@e; t=rng.uniform(np.quantile(s,.15),np.quantile(s,.85)); w=m@e-t
    A=w>0; idx=np.where(A!=np.roll(A,1))[0]; c=(m[idx[0]]+m[idx[1]])/2; c=c-(c@e-t)*e; v=(m-c)@e1
    nodes=np.sort(rng.choice(n,k,replace=False)); sg=np.array([(-1)**int(np.sum(nodes<=i)) for i in range(n)],float)
    Aeq=np.array([(w*A)*sg,(v*A)*sg,(w*~A)*sg,(v*~A)*sg,sg])
    res=linprog(np.zeros(n),A_eq=Aeq,b_eq=np.zeros(5),bounds=[(lo,1)]*n,method='highs')
    return res.status==0,(int(A[nodes].sum()),k-int(A[nodes].sum()))
for k,N in ((2,300),(4,1500),(6,300)):
    r=[run(k,1e-3) for _ in range(N)]
    print(k,'nodes: feasible',sum(f for f,_ in r),'of',N,'| splits tested',dict(collections.Counter(s for _,s in r)),'| feasible splits',dict(collections.Counter(s for f,s in r if f)))
