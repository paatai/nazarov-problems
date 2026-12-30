# Curated by Paata Ivanisvili
# S-geometry: q = min_i max_{S_i} u_S ; Z = max_x (u_S + q P_x(gap)) against 1/2 = |S|/2
import numpy as np, trop22 as T
rng=np.random.default_rng(0); W=[]
for k in range(1500):
    a=10**rng.uniform(-3,-.30103); h=10**rng.uniform(-3,1); S=(a,h,1-a)
    ed,x,s,gap=T.setup(*S,60); K,q=T.gen(ed); I,u=T.uP(K,q,s,np.ones(s.sum())); _,P=T.uP(K,q,s,K[np.ix_(np.where(s)[0],np.where(gap)[0])].sum(1))
    xs=x[I]; m1=u[xs<a].max(); m2=u[xs>a].max(); qq=min(m1,m2); Q=((.5057-u)/P).min(); W.append(((u+qq*P).max(),S,m1,m2,Q))
W.sort(key=lambda z:-z[0])
for w in W[:10]: print(round(w[0],4),[round(v,4) for v in w[1]],'max u on S_1,S_2',round(w[2],4),round(w[3],4),'Q',round(w[4],4))
