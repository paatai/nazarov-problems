# Curated by Paata Ivanisvili
# is the refined ghost thG <= |Sigma| min_i max_{S_i} u_S ? (|S|=|Sigma|=1)
import numpy as np, trop22 as T, sys
rng=np.random.default_rng(int(sys.argv[1])); W=[]
for k in range(int(sys.argv[2])):
    a=10**rng.uniform(-2.5,-.30103); b=10**rng.uniform(-2.5,-.30103); h=10**rng.uniform(-2.5,.5); g=10**rng.uniform(-2.5,.5); S=(a,h,1-a); G=(b,g,1-b)
    r=T.bounds(S,G,50); ed,x,s,gap=T.setup(*S,50); K,q=T.gen(ed); I,u=T.uP(K,q,s,np.ones(s.sum())); xs=x[I]; m=min(u[xs<a].max(),u[xs>a].max())
    W.append((r['thG']/m,S,G,r['thG'],m,r['B1']))
W.sort(key=lambda z:-z[0])
for w in W[:6]: print(round(w[0],3),[round(v,4) for v in w[1]],[round(v,4) for v in w[2]],'ghost',round(w[3],4),'q',round(w[4],4),'B1',round(w[5],4))
print('share with ratio>1:',np.mean([w[0]>1 for w in W]))
