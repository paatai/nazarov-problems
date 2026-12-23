# Curated by Paata Ivanisvili
# Distance of the points plotted in Figure 1 from the computed curves (p = 1).  Evidence only.
import re, sys
import numpy as np
sys.dont_write_bytecode=True
from solve_eq import Solver
t=open('../main.tex').read()
co=re.findall(r'coordinates \{([^}]*)\}',t)
curves=[np.array([[float(a) for a in q.split(',')] for q in re.findall(r'\(([^)]*)\)',c)]) for c in co]
print([len(c) for c in curves])
p=1.0
def dist(P,u,V):
    # distance from points to polyline
    d=[]
    for a,b in P:
        A=np.c_[u[:-1],V[:-1]]; B=np.c_[u[1:],V[1:]]
        w=B-A; L2=(w**2).sum(1)
        tt=np.clip(((np.array([a,b])-A)*w).sum(1)/np.maximum(L2,1e-300),0,1)
        C=A+tt[:,None]*w
        d.append(np.sqrt(((C-np.array([a,b]))**2).sum(1)).min())
    return np.array(d)
h=0.032
q=0.5
S=Solver(p,h,10**(-14.0),22.0); x=S.x
v0=lambda t: 2*np.arctan(t**q*np.exp(np.minimum(t,600.))/(2*(1+t)**(p+q)))
g=(v0(np.exp(S.s+1e-4))-v0(np.exp(S.s-1e-4)))/2e-4; g*=np.pi/(S.h*g.sum())
g,l,nr=S.solve(g,np.log(0.4),-1); u,V,T=S.fields(g)
print('L0',np.exp(l),'max dist fig curve 1:',dist(curves[0],np.r_[0,u],np.r_[0,V]).max())
S=Solver(p,h,10**(-14.0),17.0); x=S.x
L=6; a=np.sqrt(2/L)*np.sin(np.pi/4)
v0=lambda t: 1/(1/(a*t**q)+L*np.sinh(t)/t**p)
g=(v0(np.exp(S.s+1e-4))-v0(np.exp(S.s-1e-4)))/2e-4
for L in (6,3,1.5,1.0,0.8,0.7,0.6,0.55,0.52,0.5):
    g,l,nr=S.solve(g,np.log(L),+1); u,V,T=S.fields(g)
    if L==1.0: print('L=1 res',nr,'max dist',dist(curves[2],np.r_[0,u],np.r_[0,V]).max())
    if L==0.5: print('L=.5 res',nr,'max dist',dist(curves[1],np.r_[0,u],np.r_[0,V]).max())
