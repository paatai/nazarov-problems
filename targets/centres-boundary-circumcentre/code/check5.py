# Curated by Paata Ivanisvili
# Check of the formulas of Section 5 (d=3) against the convex hull of many points.
import numpy as np
from scipy.spatial import ConvexHull
from two import MS
def hull(al,pc,n=60,m=400):
    th=np.linspace(-al,al,2*n+1); pf=np.polynomial.polynomial.Polynomial(pc); P=[[1,0,0],[-1,0,0]]
    for t in th:
        ps=pf((t/al)**2); a=np.linspace(ps,np.pi-ps,m)
        P+=list(np.c_[np.cos(a),np.sin(a)*np.cos(t),np.sin(a)*np.sin(t)])
    H=ConvexHull(np.array(P)); X=np.array(P); T=X[H.simplices]; a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2
    return (a*T[:,:,1].mean(1)).sum(),a.sum()
for al,pc in ((0.528,[0.652,0.45,-0.06]),(0.8,[0.9]),(0.4,[0.7,0.2])):
    M,S=MS(3,al,np.array(pc)); Mh,Sh=hull(al,pc); print(al,pc,'formula',2*2*M,2*2*S,' hull',Mh,Sh)
