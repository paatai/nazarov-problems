# Curated by Paata Ivanisvili
# star graph with 2k leaves, uniform measure, graph Laplacian: s -> log E (P_s h)^{1+c} is NOT convex for c=1/2 (so "an outer average never costs convexity" is false for general symmetric semigroups)
import numpy as np
from scipy.linalg import expm
k=200; N=2*k+1; L=np.zeros((N,N))
for i in range(1,N): L[0,i]=L[i,0]=1; L[i,i]=-1
L[0,0]=-2*k
h=np.concatenate([[4.8],np.ones(k),9*np.ones(k)]); c=0.5
K=h; A=L @ K/K; Ac=L @ K**c/K**c; w=K**(1+c); w/=w.sum(); Y=c*A+Ac; M=A-Ac
print("symmetric:",np.allclose(L,L.T)," E MY =",w @ (M*Y)," (log F)''(0) = Var Y + E MY =",w @ (Y*Y)-(w @ Y)**2+w @ (M*Y), " direct:",(1+c)*(w @ (Y*A))-((1+c)*(w @ A))**2)
F=lambda s:np.log(np.mean((expm(s*L) @ h)**(1+c)))
e=2e-4; v=[F(i*e) for i in range(3)]; print("log F at 0,e,2e: midpoint defect (<0 means not convex):",(v[0]+v[2]-2*v[1])/e**2)
