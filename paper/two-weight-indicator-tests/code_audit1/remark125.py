# Curated by Paata Ivanisvili
# Remark 12.5(a): simple example; and Remark 12.5(c) read literally: tests on 1_R and x_1 1_R (resp. y_1 1_R) SEPARATELY.
# The example of (a) is translated by tau*e_1; the operator, its norm and A_P do not change, but the two separate tests become harmless.
import numpy as np
def ex(n,J,tau):
    y=np.array([[tau,2.0**j] for j in range(1,J+1)]); s=np.array([4.0**((n+1)*j) for j in range(1,J+1)])
    x=[];w=[]
    for i in range(1,J+1):
        for sg in (1,-1): x.append([tau+sg*2.0**-i,0.0]); w.append(4.0**i/J)
    x=np.array(x);w=np.array(w); 
    d=[sg*2.0**-i for i in range(1,J+1) for sg in (1,-1)]; d=np.array(d)
    k=d[:,None]/(d[:,None]**2+y[None,:,1]**2)**((n+1)/2)
    return x,w,y,s,k,d
def tests(n,J,tau):
    x,w,y,s,k,d=ex(n,J,tau)
    nrm=np.linalg.norm(np.sqrt(w)[:,None]*k*np.sqrt(s)[None,:],2)**2
    AP=(d*d @ w)*sum(s/(2+y[:,1])**(2*n+2))   # cube of side 2 containing supp w
    o=np.argsort(x[:,0]); 
    best={'T*1':0,'T*x1':0,'T1':0,'Ty1':0,'T*lin':0}
    for a in range(len(o)):
        for b in range(a,len(o)):
            M=o[a:b+1]
            for name,h in (('T*1',np.ones(len(M))),('T*x1',x[M,0])):
                g=(w[M]*h) @ k[M,:]; q=(g*g @ s)/(h*h @ w[M]) if (h*h @ w[M])>0 else 0
                best[name]=max(best[name],q)
            # all linear combinations c0+c1*x1 on this set: generalized eigenvalue (use centred basis)
            H=np.stack([np.ones(len(M)),d[M]],1); G=(H*w[M][:,None]).T @ k[M,:]; Q=(G*s) @ G.T; R=(H*w[M][:,None]).T @ H
            ev,U=np.linalg.eigh(R); keep=ev>1e-12*ev.max(); Z=U[:,keep]/np.sqrt(ev[keep]); best['T*lin']=max(best['T*lin'],np.linalg.eigvalsh(Z.T @ Q @ Z).max())
    for a in range(J):
        for b in range(a,J):
            g=k[:,a:b+1] @ s[a:b+1]; q=(g*g @ w)/s[a:b+1].sum(); best['T1']=max(best['T1'],q); best['Ty1']=max(best['Ty1'],q)  # y_1 = tau constant on supp sigma
    return nrm,AP,best
for n in (2,):
    for J in (2,4,8,12):
        for tau in (0.0,1e6):
            nrm,AP,b=tests(n,J,tau)
            print('n=%d J=%2d tau=%g norm^2=%.3f A_P^2>=%.3f | sup tests: T1=%.3f  T*1=%.3f  T*(x1 1)=%.3f | T* on all c0+c1x1: %.3f'%(n,J,tau,nrm,AP,b['T1'],b['T*1'],b['T*x1'],b['T*lin']))
