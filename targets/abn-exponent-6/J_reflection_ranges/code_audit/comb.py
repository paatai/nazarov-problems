# Curated by Paata Ivanisvili : periodic comb, exact: u(x)=(a/pi) arccosh(sin(pi x/a)/sin(pi w d/a)), x=distance from the centre of a gap of length 2 w d; compared with long finite combs
import numpy as np
from tt1 import Mart
f=lambda a,w:2*w/np.pi*np.arccosh(np.sin(np.pi/a)/np.sin(np.pi*w/a))     # v|N|/(delta(|N|+|T|)), delta=1
W=np.linspace(.02,.98,481); print('max over w of v|N|/(delta(|N|+|T|)) for the periodic comb, period a:',[(a,round(max(f(a,w) for w in W),4)) for a in (2.5,4.,8.,20.,60.,1000.)])
for K in (31,81):
    a=60.; w=.552; c=[(j*a,j*a+a-2*w) for j in range(K)]; M=Mart(c); j=K//2; p=c[j][1]-(1-w); x=1.; print('K=%d: u at the middle %.4f, periodic formula %.4f'%(K,M.u(p),a/np.pi*np.arccosh(np.sin(np.pi*x/a)/np.sin(np.pi*w/a))),flush=True)
