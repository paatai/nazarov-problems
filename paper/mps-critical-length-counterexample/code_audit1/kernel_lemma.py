# Curated by Paata Ivanisvili
# paper audit 1: Lemma 2.1 (kernel) by exact coefficients / fine quadrature
import numpy as np
from math import pi
def D(n,y):
    s=np.sin(pi*y); z=np.abs(s)<1e-13
    r=np.where(z,n,np.sin(pi*n*y)/np.where(z,1,s))
    return r**4/n**3
x,w=np.polynomial.legendre.leggauss(40)
def integ(f,a,b,m):
    e=np.linspace(a,b,m+1); h=(b-a)/m
    X=(e[:-1,None]+h/2*(x[None,:]+1)).ravel(); W=np.tile(w*h/2,m)
    return float(np.sum(f(X)*W))
worst=[0,0,0,0]
for n in [1,2,3,4,5,7,10,16,33,64,100]:
    c=np.convolve(np.convolve(np.ones(n),np.ones(n)),np.convolve(np.ones(n),np.ones(n)))/n**3
    assert len(c)==4*n-3 and c.min()>0 and abs(c.sum()-n)<1e-9*n
    m=4*n+8
    A=integ(lambda y:D(n,y),0,1,m); A2=integ(lambda y:D(n,y)**2,0,1,m); B=integ(lambda y:D(n,y)*np.abs(np.sin(pi*y)),0,1,m)
    # second check by coefficients: int |D|^2 = sum c^2
    assert abs(A2-np.sum(c**2))<1e-8*n
    r=[A/(4/3),A2/(4*n/3),B/(pi/(2*n))]
    rc=max(integ(lambda y:D(n,y),eta,1-eta,m)*24*(n*eta)**3 for eta in list(np.linspace(0.003,0.497,80))+[0.1/n,0.3/n,0.45/n,0.49/n if n>1 else .49])
    print(n,["%.4f"%q for q in r],"%.4f"%rc)
    worst=[max(p,q) for p,q in zip(worst,r+[rc])]
print("largest quotients (a),(a2),(b),(c):",worst)
