# Curated by Paata Ivanisvili
# Theorem 1 / Theorem 4 in the plane: K = unit square, g constant on M x M cells, g = 0 on C.
# sup{|g| : mean of g on [x,y] <= delta, x a node of C, y a node of K} by constraint generation; compared with 1-Phi(|C|).
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack, csr_matrix
def row(x,y,M):
    d=y-x; ts=[0.0,1.0]
    for k in range(2):
        if abs(d[k])>1e-12:
            t=(np.arange(M+1)/M-x[k])/d[k]; ts+=list(t[(t>0)&(t<1)])
    ts=np.unique(np.array(ts)); mid=(ts[1:]+ts[:-1])/2; L=np.diff(ts)
    P=x+mid[:,None]*d; ij=np.clip((P*M+1e-9*np.sign(0.5-P)).astype(int),0,M-1)
    return ij[:,0]*M+ij[:,1],L
def solve(M,delta,inC,rounds=25):
    nodes=np.array([[i/M,j/M] for i in range(M+1) for j in range(M+1)])
    cen=np.array([[(i+.5)/M,(j+.5)/M] for i in range(M) for j in range(M)])[inC.ravel()]
    # start points: corners (moved inside by 1e-6) of the cells of C that touch the complement of C; end points: centres of cells and nodes on the boundary of K
    pad=np.pad(inC,1,constant_values=True); st=[]
    for i in range(M):
        for j in range(M):
            if inC[i,j] and not pad[i:i+3,j:j+3].all():
                for a in (0,1):
                    for b in (0,1): st.append([(i+a)/M+(1e-6 if a==0 else -1e-6),(j+b)/M+(1e-6 if b==0 else -1e-6)])
    cen=np.unique(np.round(np.array(st),9),axis=0)
    allc=np.array([[(i+.5)/M,(j+.5)/M] for i in range(M) for j in range(M)])
    bd=np.array([[a,b] for a,b in nodes if a in(0,1) or b in(0,1)]); bd=np.clip(bd,1e-6,1-1e-6)+0
    ends=np.vstack([allc,bd])
    R=[];C_=[];V=[];r=0
    for x in cen:
        for y in ends:
            if np.abs(x-y).max()<1e-9: continue
            c,l=row(x,y,M); R+= [r]*len(c); C_+=list(c); V+=list(l); r+=1
    A=csr_matrix((V,(R,C_)),shape=(r,M*M))
    rng=np.random.default_rng(0); act=rng.choice(r,min(r,1500),replace=False)
    ub=np.where(inC.ravel(),0,1.0)
    for it in range(rounds):
        res=linprog(-np.full(M*M,1/M**2),A_ub=A[act],b_ub=np.full(len(act),delta),bounds=list(zip(np.zeros(M*M),ub)),method='highs')
        viol=A@res.x-delta; bad=np.where(viol>1e-7)[0]
        if len(bad)==0: break
        bad=bad[np.argsort(-viol[bad])][:3000]; act=np.unique(np.concatenate([act,bad]))
    return -res.fun,r,it,viol.max()
M=int(sys.argv[1]) if len(sys.argv)>1 else 12
X,Y=np.meshgrid((np.arange(M)+.5)/M,(np.arange(M)+.5)/M,indexing='ij')
shapes={'corner square':(X<.4)&(Y<.4),'centred disc':(X-.5)**2+(Y-.5)**2<.09,'strip':X<.25,'two pieces':((X<.25)&(Y<.25))|((X>.7)&(Y>.6)),'side piece':(X<.2)&(abs(Y-.5)<.3)}
for name,inC in shapes.items():
    for delta in (.3,.6):
        t=time.time(); v,r,it,vm=solve(M,delta,inC); Z=inC.mean(); b=1-(delta*Z**.5+1-delta)**2
        print(f"M={M} {name:14s} delta={delta} |C|={Z:.3f}  LP={v:.4f}  1-Phi={b:.4f}  delta(1-|C|)={delta*(1-Z):.4f} constraints={r} rounds={it+1} max.viol={vm:.1e} {time.time()-t:.0f}s",flush=True)
