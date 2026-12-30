# Curated by Paata Ivanisvili
# optional item 2: six masses 1 and three masses -1 at the zeros of two successive Adler-Moser polynomials
import numpy as np
for t2,t3 in ((1,2),(1+1j,0.5-2j)):
    A=np.roots([1,0,0,5*t2,0,t3,-5*t2**2]); B=np.roots([1,0,0,t2]); z=np.concatenate([A,B]); m=np.array([1]*6+[-1]*3)
    f=[sum(m[k]/(z[j]-z[k]) for k in range(9) if k!=j) for j in range(9)]
    print('sigma(J)',sum(m[i]*m[j] for i in range(9) for j in range(i)),'largest field',max(map(abs,f)),'smallest distance',min(abs(z[i]-z[j]) for i in range(9) for j in range(i)))
print('sigma({1,1,1,-1})',3-3)
