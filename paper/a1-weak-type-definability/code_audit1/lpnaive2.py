# Curated by Paata Ivanisvili
# Second own solver of the limit problem (2.14), written directly from (2.12), (2.13): J by the series, supremum over a fine grid of eta that starts exactly at t^2/4, Heun steps in t. Datum: the majorant Phi, read from cells.txt (written by lpd.cpp). usage: python3 lpnaive2.py 0 Nrho Neta Nt (the first argument is not used)
import numpy as np, sys
kind=int(sys.argv[1]); PH=1.75; CE=np.loadtxt('cells.txt'); CE=CE[np.argsort(CE[:,0])]; TS=CE[0,0]; Nr=int(sys.argv[2]); Ne=int(sys.argv[3]); Nt=int(sys.argv[4])
rho=np.concatenate([[0],np.geomspace(1e-9,1e7,Nr)]); K=np.zeros(len(rho)); lr=np.log(rho[1:])
def Kat(K,r):
    out=np.empty_like(r); m=r<=rho[1]; out[m]=K[0]+(K[1]-K[0])*r[m]/rho[1]; g=~m; i=np.clip(((np.log(r[g])-lr[0])/(lr[1]-lr[0])).astype(int),0,len(lr)-2)+1
    i=np.clip(i,1,len(rho)-2); out[g]=np.where(r[g]>=rho[-1],K[-1],K[i]+(K[i+1]-K[i])*(r[g]-rho[i])/(rho[i+1]-rho[i])); return out
def rhs(t,K):
    A=t*(1-t); e=t*t/4*np.concatenate([[1],np.geomspace(1.0005,4e8/t/t,Ne)])
    if t<TS: pi=-t*np.log2(t)-2.76*max(0,t-2.0**-15)+10*max(0,t-2.0**-7)**2
    else:    # Phi(t,v)/v at v=2^-16(1+r/64), affine in v between the nodes; log2(1/v)=16-log2(1+r/64)=theta-log2(eta) mod 1
        i=min(np.searchsorted(CE[:,0],t,side='right')-1,len(CE)-1); lo,hi=CE[i,0],CE[i,1]; w=(t-lo)/(hi-lo); q=CE[i,2:].reshape(64,3); f=(1-w)*q[:,0]+w*q[:,1]+(hi-t)*(t-lo)*q[:,2]
        v=1+np.arange(65)/64; g=np.concatenate([f,[f[0]-A]])*v; x=e/PH; x=x/2.0**np.floor(np.log2(x)); pi=np.interp(x,v,g)/x-A*(16-np.log2(x))
    J=e*(-A*np.log2(e)+pi)-A*t*t/2
    for j in range(48): J=J+t*2.0**(-j-1)*Kat(K,t*(2.0**(j+1)*e-t*t/2))
    c=rho*(1-t)+t*K; # k=max_e (J-c)/e: slopes via concave majorant and the tangent from (0,c)
    h=[]
    for q in range(len(e)):
        while len(h)>=2 and (J[h[-1]]-J[h[-2]])*(e[q]-e[h[-2]])<=(J[q]-J[h[-2]])*(e[h[-1]]-e[h[-2]]): h.pop()
        h.append(q)
    h=np.array(h); s=(J[h[1:]]-J[h[:-1]])/(e[h[1:]]-e[h[:-1]]); ic=J[h[:-1]]-s*e[h[:-1]]   # intercepts increase
    p=np.searchsorted(ic,c); return (J[h[p]]-c)/e[h[p]]
T=np.concatenate([1-np.linspace(0,.5,Nt//3+1),np.geomspace(.5,1e-3,2*Nt//3)[1:]]); 
for a,b in zip(T[:-1],T[1:]):
    d=a-b; k1=rhs(a,K); k2=rhs(b,K+d*k1); K=K+d/2*(k1+k2)
print('kind',kind,'Nrho',Nr,'Neta',Ne,'Nt',Nt,': 6 K_0(1e-3) = %.7f'%(6*K[0]))
