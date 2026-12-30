# Curated by Paata Ivanisvili
# Audit of N093: the field of Theorem 1 (m=2) with sigma^2 = 1 > 2/3, rotated by 45 degrees, against Theorem 2.2 of
# Alexander (Ann. Probab. 24 (1996)): stationary, C^1, FKG (k>0, Pitt), ergodic in each coordinate (k -> 0 along both axes),
# (2.1). Checked here: (1) k > 0; (2) decay along the rotated axes; (3) no reflection invariance; (4) a realisation: signs of
# F on vertical lines x_1 = s with sigma|A_0(s)| > S(s): both signs occur, so infinite strips of both signs exist.
import numpy as np
rng=np.random.default_rng(5); sig=1.0; J=12
eps=2.0**-np.arange(0,J); v=np.concatenate([[0.5,-0.3],rng.normal(size=J-2)*1.5]); w=2.0**-np.arange(1,J+1)
def k(x1,x2): 
    b=sig**2+sum(w[j]**2*(np.cos(2*np.pi*eps[j]*x2)+np.cos(2*np.pi*v[j]*x2)) for j in range(J)); return np.exp(-x1**2)*b
x2=np.linspace(-3000,3000,2000001); print('min over x_2 of k/K(x_1) = %.4f, lower bound sigma^2-2/3 = %.4f'%((k(0,x2)).min(),sig**2-2/3))
t=np.array([1,2,4,6.]); r=1/np.sqrt(2)
print('k along the rotated axes at t=1,2,4,6:',k(t*r,t*r),k(-t*r,t*r))
R=lambda a,b:((a-b)*r,(a+b)*r); print('reflection x->-x in rotated coordinates: k(R(1,1.7))=%.4f, k(R(-1,1.7))=%.6f (different, so no reflection invariance)'%(k(*R(1,1.7)),k(*R(-1,1.7))))
# realisation: 1+4J processes on a line grid
def proc(n,s):
    u=rng.normal(0,1/np.sqrt(2*np.pi**2),(n,400)); a=rng.normal(size=(n,400)); b=rng.normal(size=(n,400)); return np.einsum('ij,ijk->ik',a,np.cos(2*np.pi*u[:,:,None]*s))/20+np.einsum('ij,ijk->ik',b,np.sin(2*np.pi*u[:,:,None]*s))/20
s=np.linspace(0,200,4001); A0=proc(1,s)[0]; S=np.zeros_like(s)
for j in range(J): P=np.abs(proc(4,s)); S+=w[j]*P.sum(0)
good=sig*np.abs(A0)>S; print('sigma=1: fraction of lines x_1=s with sigma|A_0|>S: %.4f; positive strips: %d, negative strips: %d grid points'%(good.mean(),(good&(A0>0)).sum(),(good&(A0<0)).sum()))
for sg in (3.0,10.0): g=sg*np.abs(A0)>S; print('sigma=%.0f: fraction %.3f, positive %d, negative %d'%(sg,g.mean(),(g&(A0>0)).sum(),(g&(A0<0)).sum()))
