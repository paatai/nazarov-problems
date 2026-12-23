# Curated by Paata Ivanisvili
# usage: unresolved_area.py n p step   (run in this folder)
# share of the sphere (by area) where |psi| <= 1e-10 max|psi|, for the functions used in the paper; coarse grid is enough
import numpy as np, sys
sys.path.insert(0,'../code')
import count_nodal_domains as P
n,p,step=map(int,sys.argv[1:4]); ev=P.blocks(n,p)[::step]; Nt,Np=2401,1440
th=(np.arange(Nt)+.5)*np.pi/Nt; T=P.legendre(n,np.cos(th)); ph=(np.arange(Np)+.37)*2*np.pi/Np; m=np.arange(n+1)[:,None]; C,S=np.cos(m*ph),np.sin(m*ph); C[0]/=np.sqrt(2)
w=np.sin(th); w/=w.sum(); A=[];G=[]
for e,kind,ms,v in ev:
    cf=np.zeros(n+1); cf[ms]=v; f=abs((T.T*cf)@(C if kind=='c' else S)); s=(f<=1e-10*f.max()); A.append((s.mean(1)*w).sum()); G.append(s.mean())
A=np.array(A); print(f'n={n} p={p}: {len(A)} functions, share with |psi|<=1e-10 max: grid mean {np.mean(G):.4f}; area mean {A.mean():.4f}, area max {A.max():.4f}, functions with area share > 1%: {(A>.01).sum()}',flush=True)
