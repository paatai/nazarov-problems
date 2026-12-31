# Curated by Paata Ivanisvili
# Slits of P and Q for the hole |z-(0.95+0.35i)|<0.48 drawn in Figure 1 (x_1=0, x_0=oo): t = z^{-1/2}, P = t + sum a_k [(t-t0)^-k + (-1)^{k+1}(t+t0)^-k]
import numpy as np
c=0.95+0.35j; R=0.48; a=2*np.pi*np.arange(800)/800
z=c+R*np.exp(1j*a); t=z**(-0.5); t0=t.mean()
K=30; r0=np.abs(t-t0).mean()
B=[(r0/(t-t0))**k+(-1)**(k+1)*(r0/(t+t0))**k for k in range(1,K+1)]
def solve(kind):
    # unknown complex a_k, and a real constant: Im P = const  (kind 'P'), Re Q = const (kind 'Q')
    cols=[]
    for b in B:
        if kind=='P': cols+= [b.imag, b.real]        # Im((x+iy)b) = x Im b + y Re b
        else: cols+= [b.real, -b.imag]
    A=np.array(cols+[-np.ones(len(a))]).T; rhs=-(t.imag if kind=='P' else t.real)
    s,res,rk,sv=np.linalg.lstsq(A,rhs,rcond=None)
    co=s[:-1:2]+1j*s[1:-1:2]; F=t+sum(q*b for q,b in zip(co,B))
    e=np.abs(A @ s-rhs).max()
    # coefficient of tau = 1/t at infinity of t: P = t + p/t+...: (r0^1 terms) 
    p=sum(q*(r0**k)*0 for k,q in enumerate(co)); p=2*co[0]*r0 + 0
    p=2*(co[0]*r0)      # k=1: r0/(t-t0)+r0/(t+t0) ~ 2 r0/t ; k=2: r0^2[(t-t0)^-2-(t+t0)^-2] ~ O(t^-3)
    return F,e,p
P,e1,p=solve('P'); Q,e2,pp=solve('Q')
print('P: residual %.1e  Im = %.4f  Re from %.4f to %.4f'%(e1,P.imag.mean(),P.real.min(),P.real.max()))
print('Q: residual %.1e  Re = %.4f  Im from %.4f to %.4f'%(e2,Q.real.mean(),Q.imag.min(),Q.imag.max()))
print('p=',p,' p\'=',pp,' p-p\' =',p-pp,' centre -(p+p\')=',-(p+pp),' |p+p\'|<=p-p\' ?',abs(p+pp)<=(p-pp).real)
