# Curated by Paata Ivanisvili
# n017 B3, attack (6): Lemma 7.1 is false for a sign changing K. n=2, K(x,y)=(x2-y2)/|x-y|^4 (order 3, all CZ bounds), k=(x1-y1)K = kernel of a second order Riesz transform.
# sigma = delta_y + m delta_y', y=(0,-1), y'=(0,M), m chosen with T1(x)=0 at x=(tau,0); w = w_x delta_x + W delta_z, z=(0,0.3).
# For the positive kernel |x-y|^-3 the same points give T1(x) = Z_P(x)+Z_R(x), i.e. alternative (U).
import numpy as np, itertools
def Ks(x,y): d=x-y; return d[1]/(d @ d)**2
def Kp(x,y): d=x-y; return (d @ d)**-1.5
def run(tau,M,W,KK,name):
    x=np.array([tau,0.]); y=np.array([0,-1.]); y2=np.array([0,float(M)]); z=np.array([0,.3])
    m=abs(Ks(x,y)/Ks(x,y2)); sg=np.array([1.,m]); Y=[y,y2]; X=[x,z]; w=np.array([1/tau**2,W])
    T=np.array([[(a[0]-b[0])*KK(a,b) for b in Y] for a in X]); Mx=np.sqrt(w)[:,None]*T*np.sqrt(sg)
    N2=np.linalg.norm(Mx,2)**2
    ZP=abs(T[0,0])*sg[0]; TS=T[0] @ sg
    # best constants in the tests: sigma on x1=0, so affine functions of y1 are constants; w: 1 and x1 separate the two points
    tT=max(((np.sqrt(w)*(T[:,list(A)] @ sg[list(A)]))**2).sum()/sg[list(A)].sum() for A in ((0,),(1,),(0,1)))
    # A^2 for squares containing the points: int_R int (x1-y1)^2 (l+|y-c|)^-6
    A2=max(sum(w[i]*sum(sg[j]*(X[i][0]-Y[j][0])**2/(l+np.abs(Y[j]-c).max())**6 for j in range(2)) for i in range(2) if np.abs(X[i]-c).max()<=l/2) for l in 2.**np.arange(-3,12) for c in (x,y,y2,z,(x+y)/2,(x+y2)/2))
    nP=(1+0)/(W+w[0]); nS=(1+m+w[0]*TS**2)/(W+w[0])
    print('%s tau=%g M=%g W=%.0e: |T|^2=%.3f, test(T)=%.3f, A^2=%.3f;  Z_P(x)=%.4f, T_S(x)=%.1e;  n_P^2=%.1e, n_S^2=%.1e, Z_P^2/max(n_P^2,n_S^2)=%.1e'%(name,tau,M,W,N2,tT,A2,ZP,TS,nP,nS,ZP**2/max(nP,nS)))
for W in (1e2,1e6,1e10): run(.1,8,W,Ks,'K=(x2-y2)/|x-y|^4')
run(.1,8,1e10,Kp,'K=|x-y|^-3        ')
