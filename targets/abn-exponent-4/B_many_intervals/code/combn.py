# Curated by Paata Ivanisvili
import numpy as np
def comb_n(S,n):
    e=np.array([x for s in S for x in s],dtype=np.longdouble); t=(2*np.arange(1,n+1,dtype=np.longdouble)-1)*np.pi/(2*n); k=len(S)
    A=np.zeros((k,k));rr=np.zeros(k)
    for j,(a,b) in enumerate(S):
        x=(a+b)/2+(b-a)/2*np.cos(t); f=np.ones(n,dtype=np.longdouble)
        for y in e:
            if y!=a and y!=b: f=f/np.sqrt(np.abs(x-y))
        for m in range(k): A[j,m]=np.sum(f*x**m)
        rr[j]=-np.sum(f*x**k)
    c=np.linalg.solve(A,rr); H=[]
    for j,(a,b) in enumerate(S):
        x=np.linspace(0,1,400001)[1:-1]; xx=a+(b-a)*np.sin(np.pi*x/2)**2; f=xx**k+sum(c[m]*xx**m for m in range(k))
        for y in e:
            if y!=a and y!=b: f=f/np.sqrt(np.abs(xx-y))
        H.append(np.abs(np.cumsum(f)*np.pi/400000).max())
    return max(H)
