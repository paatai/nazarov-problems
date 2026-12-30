# Curated by Paata Ivanisvili
# flat limit: minimize nu s.t. tr(M A^2) - 1/4|A_0|^2 + nu |A|^2 >= 0 on traceless symmetric 4x4 matrices
import numpy as np
from scipy.optimize import linprog
def basis():
    B=[]
    # psi as function of z: return psi', psi''
    for k in [1.0,2.0,4.0,8.0,16.]:
        for p in [0.25,-0.25,-0.5,-1.0]:
            def f(z,k=k,p=p):
                w=1+z*z/k**2
                d1=2*p*z/k**2*w**(p-1)
                d2=2*p/k**2*w**(p-1)+4*p*(p-1)*z*z/k**4*w**(p-2)
                return d1,d2
            B.append((f,(k,p)))
        def g(z,k=k):
            w=1+z*z/k**2
            return 2*z/k**2/w, 2/k**2/w-4*z*z/k**4/w**2
        B.append((g,(k,'log')))
    return B
B=basis(); nb=len(B)
# basis of traceless symmetric matrices
S=[]
E=np.eye(4)
for i in range(4):
    for j in range(i+1,4):
        X=np.zeros((4,4)); X[i,j]=X[j,i]=1/np.sqrt(2); S.append(X)
S.append(np.diag([1,-1,0,0])/np.sqrt(2)); S.append(np.diag([1,1,-2,0])/np.sqrt(6)); S.append(np.diag([1,1,1,-3])/np.sqrt(12))
S=np.array(S)
def Mhat(d1,d2,z):
    Om=d1+2*z*d2
    M=np.zeros((4,4)); M[0,0]=z*Om/2; M[0,1]=M[1,0]=-Om/2; M[1,1]=d2; M[2,2]=M[3,3]=(d1/z if z>1e-9 else d2)
    return M
def Q(M):
    # 9x9 form of tr(M A B)
    return np.einsum('ab,iac,jbc->ij',M,S,S)
zs=np.concatenate([np.linspace(1e-6,6,121),np.geomspace(6.1,400,80)])
QB=np.array([[Q(Mhat(*f(z),z)) for f,_ in B] for z in zs]) # nz, nb, 9,9
Q0=Q(np.diag([0.25,0,0,0])); QI=Q(np.eye(4))
print('check |A|^2 form = identity', np.allclose(QI,np.eye(9)))
cuts=[]
for iz in range(len(zs)):
    for v in np.eye(9): cuts.append((iz,v))
x=None
Cmax=60.
for it in range(60):
    Aub=[];bub=[]
    for iz,v in cuts:
        row=-np.einsum('kij,i,j->k',QB[iz],v,v)
        Aub.append(np.append(row,-1.0)); bub.append(-(v @ Q0 @ v))
    c=np.zeros(nb+1); c[-1]=1
    r=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),bounds=[(-Cmax,Cmax)]*nb+[(0,None)],method='highs')
    x=r.x; nu=x[-1]
    worst=0;add=0
    for iz in range(len(zs)):
        G=np.einsum('k,kij->ij',x[:-1],QB[iz])-Q0+nu*np.eye(9)
        w,V=np.linalg.eigh(G)
        if w[0]<-1e-7:
            cuts.append((iz,V[:,0])); add+=1; worst=min(worst,w[0])
            if w[1]<-1e-7: cuts.append((iz,V[:,1]))
    if it%5==0 or add==0: print(it,'nu',nu,'worst',worst,'added',add,flush=True)
    if worst>-1e-6: break
print('nu*',nu,' 8nu=',8*nu)
for (f,name),co in zip(B,x[:-1]):
    if abs(co)>1e-6: print(name,co)
