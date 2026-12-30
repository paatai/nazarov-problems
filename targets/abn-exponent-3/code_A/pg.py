# Curated by Paata Ivanisvili
# (PG'): q_i = max_{S_i} u_S/P(outer); Z = max_x(u_S+min(q_1,q_2)P(gap)), |S| = 1, compare with the discrete value for one interval
import numpy as np, trop22 as T, sys
def one(S,n0):
    ed,x,s,gap=T.setup(*S,n0); K,q=T.gen(ed); I,u=T.uP(K,q,s,np.ones(s.sum())); _,P=T.uP(K,q,s,K[np.ix_(np.where(s)[0],np.where(gap)[0])].sum(1)); xs=x[I]
    O=np.where(~(s|gap))[0]; _,Po=T.uP(K,q,s,K[np.ix_(np.where(s)[0],O)].sum(1)+0*u); Po=np.maximum(Po,1-P)
    q1=(u/Po)[xs<S[0]].max(); q2=(u/Po)[xs>S[0]].max(); return (u+min(q1,q2)*P).max(),q1,q2,u.max()
rng=np.random.default_rng(0); W=[]
for k in range(500):
    a=10**rng.uniform(-2.5,-.30103); h=10**rng.uniform(-3,1); S=(a,h,1-a); z=2*np.array(one(S,80))-np.array(one(S,40)); W.append((z[0],S,z[1],z[2],z[3]))
W.sort(key=lambda z:-z[0])
for w in W[:10]: print(round(w[0],4),[round(v,4) for v in w[1]],'q1,q2,max u',[round(v,4) for v in w[2:]])
for lo in (.003,.01,.03,.1,.3): print('a>',lo,max(w[0] for w in W if w[1][0]>lo))
