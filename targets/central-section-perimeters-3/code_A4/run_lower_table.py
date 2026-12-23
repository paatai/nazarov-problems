# Curated by Paata Ivanisvili
# table of the lower planar bound lo(rho0); output lower_table.txt
from a4_lib import *
ys=np.linspace(np.log(MU*1.0005),np.log(M*.9999),27); out=[]
for y in ys: out.append(lo2(float(np.exp(y)))[0])
np.savetxt('lower_table.txt',np.c_[ys,out],header='Curated by Paata Ivanisvili\nlog rho0, lower bound (resolution error about 0.01-0.02)')
