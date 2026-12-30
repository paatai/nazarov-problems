# Curated by Paata Ivanisvili
# keyS with Richardson extrapolation in the grid size
import numpy as np, trop22 as T
def Zs(S,n0):
    ed,x,s,gap=T.setup(*S,n0); K,q=T.gen(ed); I,u=T.uP(K,q,s,np.ones(s.sum())); _,P=T.uP(K,q,s,K[np.ix_(np.where(s)[0],np.where(gap)[0])].sum(1))
    xs=x[I]; m1=u[xs<S[0]].max(); m2=u[xs>S[0]].max(); return np.array([(u+min(m1,m2)*P).max(),m1,m2])
rng=np.random.default_rng(1); W=[]
for k in range(400):
    a=10**rng.uniform(-3,-.30103); h=10**rng.uniform(-4,1); S=(a,h,1-a); z=2*Zs(S,160)-Zs(S,80); W.append((z[0],S,z[1],z[2]))
W.sort(key=lambda z:-z[0]); print('largest',[ (round(w[0],4),[round(v,4) for v in w[1]],round(w[2],4),round(w[3],4)) for w in W[:6]])
for lo in (1e-3,1e-2,.05,.2): print('a>',lo, max(w[0] for w in W if w[1][0]>lo))
