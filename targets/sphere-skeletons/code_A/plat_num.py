import numpy as np, itertools
from skel import skeleton
from analyze import dual_info
ph=(1+5**.5)/2
def norm(V): V=np.array(V,float); return V/np.linalg.norm(V,axis=1)[:,None]
conf={
 'tetra':norm([(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]),
 'octa':norm([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]),
 'cube':norm(list(itertools.product((1,-1),repeat=3))),
 'icosa':norm(sum([[(0,a,b*ph),(a,b*ph,0),(b*ph,0,a)] for a,b in itertools.product((1,-1),repeat=2)],[])),
}
# dodecahedron
dv=list(itertools.product((1,-1),repeat=3))
for a,b in itertools.product((1,-1),repeat=2):
    dv+=[(0,a/ph,b*ph),(a/ph,b*ph,0),(b*ph,0,a/ph)]
conf['dodeca']=norm(dv)
rng=np.random.default_rng(0)
Q,_=np.linalg.qr(rng.standard_normal((3,3)))   # generic rotation (avoid chart coincidences)
for k,A in conf.items():
    r=skeleton(A@Q.T,rng)
    if r is None: print(k,'fail'); continue
    di=dual_info(r['code'])
    print(k,'N',len(A),'M',r['M'],'S',r['nS'],'deg',sorted(r['deg']),'faces',r['face_deg'],'ok',r['labels_ok'],
          'Gsimple',di['G_simple'],'|R\'| range max',round(min(r['rps'][r['kinds']==1]),4),round(max(r['rps'][r['kinds']==1]),4),
          'sad',round(min(r['rps'][r['kinds']==-1]),4),'minsep',round(r['mind_saddle'],4))
