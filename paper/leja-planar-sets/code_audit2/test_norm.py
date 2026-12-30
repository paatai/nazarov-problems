# Curated by Paata Ivanisvili
# Theorem 1 (i),(ii),(iv): ||w_n||/cap^n, ||w_n||/min|w_n'(x_k)|, and the deficit near nodes, as powers of n
import numpy as np
from leja_num import poly,cantor,leja
from bem import Curve
m=20001
for nm,v,cl in (('square',np.array([0,1,1+1j,1j])/np.sqrt(2),True),('triangle',np.array([0,1,.5+np.sqrt(3)/2*1j]),True),('bent 60',np.array([np.exp(1j*np.pi/3),0,1]),False),('bent 120',np.array([np.exp(2j*np.pi/3),0,1])/np.sqrt(3),False)):
    Z=poly(v,m,cl);C=Curve(v,cl,nper=60,mid=80);x=leja(Z,401,Z[333]);L=np.zeros(len(Z));o=[]
    for n in range(1,401):
        L=L+np.log(np.abs(Z-x[n-1])+1e-300)
        if n in (10,50,100,200,300,400):
            D=np.abs(x[:n,None]-x[None,:n]);np.fill_diagonal(D,1);lw=np.log(D).sum(1); a=L.max()-n*C.logcap; b=(L.max()-lw).max(); o.append('n=%d: %.2f (%.2f), %.2f (%.2f)'%(n,a,a/np.log(n),b,b/np.log(n)))
    print(nm,'cap %.6f  log(||w||/cap^n) (/log n), log(||w||/min|w\'|) (/log n):'%np.exp(C.logcap));print('   ','; '.join(o),flush=True)
