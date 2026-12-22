import numpy as np
from lpgen import *
taus=np.concatenate([[1e-3,1e-2,3e-2,0.1],np.linspace(0.2,30,150),np.geomspace(31,1e4,40)])
Ls=list(range(0,30))+[35,40,50,70,100,150,200,400,1000,3000]
for s in (2.5,2.8,3.5):
    fams=[Family(1.0)]
    A=build(fams,s,np.inf,Ls,taus)
    a=A[:,0].reshape(len(Ls),len(taus))
    mn=a.min(axis=1); i=np.argmin(mn)
    print(s,'B0 min over grid',mn.min(),'at l',Ls[i],'tau',taus[np.argmin(a[i])],' l=1 row min',a[1].min())
    print('  l=0 values',a[0,:6], a[0,-5:])
