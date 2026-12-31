# Curated by Paata Ivanisvili
import numpy as np, sys
N=int(sys.argv[1]); step=int(sys.argv[2]); F=np.fromfile('phi%d.bin'%N).reshape(N+1,N+1); h=1.0/N
u=np.arange(N+1)*h; tol=1e-13
V=np.zeros((N+1,N+1),bool);H=V.copy();Av=V.copy();Ah=V.copy()
for j in range(1,N//2+1): V[:,j]=np.abs(F[:,j]-(.5*F[:,2*j]+u*j*h*(1-u)))<tol
H=V.T.copy()
Av[:,1:-1]=np.abs(F[:,2:]-2*F[:,1:-1]+F[:,:-2])<tol
Ah[1:-1,:]=np.abs(F[2:,:]-2*F[1:-1,:]+F[:-2,:])<tol
# print map rows v from 1 to 0, columns u
print('rows v (top 1), columns u; |: vertical jump, -: horizontal jump, v: affine in v only, h: affine in u only, b: both affine, X: both jumps')
for j in range(N-step,0,-step):
    r=''
    for i in range(step,N,step):
        if V[i,j] and H[i,j]: r+='X'
        elif V[i,j]: r+='|'
        elif H[i,j]: r+='-'
        elif Av[i,j] and Ah[i,j]: r+='b'
        elif Av[i,j]: r+='v'
        elif Ah[i,j]: r+='h'
        else: r+='?'
    print('%.3f '%(j*h)+r)
