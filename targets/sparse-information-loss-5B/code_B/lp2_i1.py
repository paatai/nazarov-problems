# Curated by Paata Ivanisvili
# LP: p_n(v)=sum_{ij} c_ij r_i^n e^{-lam_j v} + sum_j 2Re(K_j r0^n) e^{-lam_j v}; p_0=1, p_n(0)=b_n(alpha); R_n>=0, S>=0  (m=2,n=1,i=1)
import numpy as np, sys
from scipy.optimize import linprog
from scan_i1 import r0,A1,C1,s2
rs_=[float(z) for z in sys.argv[1].split(',')]; lam=[float(z) for z in sys.argv[2].split(',')]
sl=float(sys.argv[3]) if len(sys.argv)>3 else 0.0   # slack in R_n: >= sl*n*rmax^n*(1+v)^-2...
I=len(rs_); J=len(lam); nv=I*J+2*J+2; ia=nv-2; ie=nv-1
ci=lambda i,j:i*J+j; kr=lambda j:I*J+j; ki=lambda j:I*J+J+j
Aeq=[];beq=[]
for i in range(I):
    r=np.zeros(nv); r[[ci(i,j) for j in range(J)]]=1; Aeq.append(r); beq.append(0)
r=np.zeros(nv); r[[kr(j) for j in range(J)]]=1; Aeq.append(r); beq.append(.5)
r=np.zeros(nv); r[[ki(j) for j in range(J)]]=1; r[ia]=2*(A1-(1+s2)*C1); Aeq.append(r); beq.append(1.5-2*2*s2*C1)
for j in range(J):
    if lam[j]>0:
        r=np.zeros(nv); r[[ci(i,j) for i in range(I)]]=1; r[kr(j)]=2; Aeq.append(r); beq.append(0)
Aub=[];bub=[]
ns=list(range(1,41))+[45,50,60,80,100,150,200]; vg=np.concatenate([[0],np.geomspace(.01,300,70)]); rm=max(rs_)
for n in ns:
    for v in vg:
        r=np.zeros(nv)
        for j in range(J):
            e=np.exp(-lam[j]*v); q=-n-2*lam[j]+v*lam[j]*(1+4*lam[j])
            for i in range(I): r[ci(i,j)]=e*((rs_[i]**(n-1) if n>1 or rs_[i]>0 else 1.)*n+(rs_[i]**n)*q)
            z=r0**(n-1)*n+r0**n*q; r[kr(j)]=e*2*z.real; r[ki(j)]=-e*2*z.imag
        nr=rm**n*(1+n*min(v,1.)); Aub.append(-r/nr); bub.append(-sl/(1+v) if n>1 else 0)
def Sr(rho,L,a,b): return L*L*(1-rho**2)*(a*a-2*rho*a*b+b*b+(1-rho**2)*L*L)**(-1.5)
for ph in np.linspace(-np.pi/4,np.pi/4,33):
    for R in np.geomspace(.05,200,45):
        a,b=R*np.cos(ph),R*np.sin(ph); w=(1+R*R)**1.5; r=np.zeros(nv)
        for j in range(J):
            L=np.sqrt(1+4*lam[j])
            for i in range(I): r[ci(i,j)]=w*Sr(rs_[i],L,a,b)
            z=w*Sr(r0,L,a,b); r[kr(j)]=2*z.real; r[ki(j)]=-2*z.imag
        r=-r; r[ie]=1; Aub.append(r); bub.append(0)
c=np.zeros(nv); c[ie]=-1
res=linprog(c,A_ub=np.array(Aub),b_ub=np.array(bub),A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=[(-60,60)]*(nv-2)+[(.3,2.),(-5,5)],method='highs-ds')
print(res.status,res.message)
if res.x is not None:
    print('alpha',res.x[ia],'eps',res.x[ie]); print('c (rows r_i, cols lam_j)'); print(np.round(res.x[:I*J].reshape(I,J),3)); print('ReK_j',np.round(res.x[I*J:I*J+J],4),'ImK_j',np.round(res.x[I*J+J:I*J+2*J],4)); np.save('/tmp/lp2.npy',res.x)
