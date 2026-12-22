# Theorem 5 (b), Lemma 7 for the S_n-invariant bodies K_c: h(x)=|x|+c*sum x_i|x_i|/(2|x|), 0<=c<=2/3 (constant width 2).  Evidence only.
# K_c = {x : (|x_+|,|x_-|) in A_c}; boundary of A_c: a=sqrt(p)(1+c(3/2-p)), b=sqrt(1-p)(1-c(1/2+p)), p=|w_+|^2 for the unit normal w.
# Exact limit of the volume radius: max_p (a^{2/3}+b^{2/3})^{3/2}/2.  Compared with (e^n n! Phi(K_c)/kappa_n)^{1/n} (Lemma 7).
import numpy as np, importlib.util, io, contextlib
from scipy.optimize import brentq, minimize_scalar
from scipy.special import gammaln
src=open('check_sym_b.py').read(); src=src[:src.index("print('(2) n,")]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
def phi(n,c):
    def F(p):
        q=p-.5; P=1+c-c*q; M=1-c-c*q; x=solve(n,1.,P/M); wp=np.linalg.norm(x[x>0])/P; wm=np.linalg.norm(x[x<0])/M; return wp**2/(wp**2+wm**2)-p,x,P,M
    p=brentq(lambda p:F(p)[0],.02,.98,xtol=1e-12); _,x,P,M=F(p); w=np.where(x>0,x/P,x/M); s=np.linalg.norm(w); x=x/s; return np.log(np.diff(x)).sum(),p
for c in (0,.2,.4,.6,.6666):
    r=minimize_scalar(lambda p:-.5*((np.sqrt(p)*(1+c*(1.5-p)))**(2/3)+(np.sqrt(1-p)*(1-c*(.5+p)))**(2/3))**1.5,bounds=(.01,.99),method='bounded')
    print('c=%.3f exact limit %.4f (p=%.3f) |'%(c,-r.fun,r.x),'  '.join('n=%d: %.4f (p=%.3f)'%(n,np.exp((n+gammaln(n+1)-lk(n)+phi(n,c)[0])/n),phi(n,c)[1]) for n in (100,1000,10000)),flush=True)
