# Remark 3 of Section 7 (not a claim): rate for conjugation-invariant bodies of symmetric matrices, body {|X_+|^2+(|X_-|+sqrt2)^2<=4}.
# Log-gas: maximize sum_{i<j} log|x_i-x_j| on the body and on the ball; ratio per pair.
import numpy as np
from scipy.optimize import brentq
def solve(m,k,x=None):
    if x is None: x=np.linspace(-1,1,m)*np.sqrt(2*m)/max(1,k)**.25
    for it in range(300):
        D=x[:,None]-x[None]; np.fill_diagonal(D,np.inf); w=np.where(x>0,1.,k); g=(1/D).sum(1)-w*x; H=-1/D**2; H=-H*0+(-1/D**2); np.fill_diagonal(H,0); H=-(-1/D**2); np.fill_diagonal(H,0)
        A=np.diag(w+(1/D**2).sum(1))-1/D**2; st=np.linalg.solve(A,g); t=1.; E=lambda y:np.log(abs((y[:,None]-y[None])[np.triu_indices(m,1)])).sum()-.5*(np.where(y>0,1.,k)*y*y).sum()
        E0=E(x); dec=g@st
        while (np.diff(x+t*st)<=0).any() or E(x+t*st)<E0+.2*t*dec-1e-12*abs(E0):
            t/=2
            if t<1e-13: break
        x=x+t*st
        if dec<1e-14*m: break
    return x
pairs=lambda x:np.log(abs((x[:,None]-x[None])[np.triu_indices(len(x),1)])).sum()
for m in (20,60,150):
    b=solve(m,1.); b/=np.linalg.norm(b)
    def sc(k):
        x=solve(m,k); A=np.linalg.norm(x[x>0]); B=np.linalg.norm(x[x<0]); c=(-2*2**.5*B+np.sqrt(8*B*B+8*(A*A+B*B)))/(2*(A*A+B*B)); return x*c,1+2**.5/(c*B)
    k=np.exp(brentq(lambda l:np.log(sc(np.exp(l))[1])-l,np.log(1.5),np.log(80.),xtol=1e-9)); x=sc(k)[0]
    print('m=%d: rate %.5f'%(m,np.exp((pairs(x)-pairs(b))/(m*(m-1)/2))),flush=True)
