# Curated by Paata Ivanisvili
# Truncation check for the disc |w-1|<0.9, and longer chains (support value -> radius from below)
import numpy as np
from slitdisc import disc
from test_disc1_lib import cval
from scipy.optimize import minimize
for N in (45,90,140): 
    c,R,e=disc([1.0],[.9],N=N,M=1200); print('N',N,'centre %.8f radius %.8f residual %.1e'%(c.real,R.real,e))
c9,R9=c,R.real
c5,R5,e=disc([1.0],[.5],N=60); R5=R5.real
rng=np.random.default_rng(5)
par=np.array([0,0.,50.,0.]); 
for (z0,r,cc,RR) in ((1.0,.9,c9,R9),(1.0,.5,c5,R5)):
    for th in (np.pi,np.pi/3,0.):
        out=[]
        for n in (2,4,8,14):
            val=-9
            for tr in range(6):
                x0=np.empty(2*n+2); a=rng.uniform(0,6.28); x0[0:2*n:2]=a+np.linspace(0,rng.uniform(-4,4),n); x0[1:2*n:2]=rng.exponential(.3,n); x0[2*n]=1.; x0[2*n+1]=rng.uniform(0,6.28)
                res=minimize(lambda x:-(np.exp(-1j*th)*(cval(x,z0,r,n)-cc)).real/RR,x0,method='BFGS',options={'maxiter':150}); val=max(val,-res.fun)
            out.append('%.6f'%val)
        print('disc radius',r,'direction %.3f'%th,'chains of 2,4,8,14 slits:',out)
