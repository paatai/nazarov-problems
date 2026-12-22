# Energy identity behind Step 1 of Section 6 for n=4 (m=3, M=2), zonal p on S^3: int s_K b = int e^{2y} tr q + 1/2 int e^{2y}(X tr q - q(v,v)) - NL, b=C^{-1}p; and the mean value formula of Step 2.
import numpy as np
x,w=np.polynomial.legendre.leggauss(200); f=np.pi/2*(x+1); wf=w*np.pi/2; a=f; wa=wf
rng=np.random.default_rng(1); co={0:1.,2:.03,4:-.012,6:.004}                       # p = sum c_k U_k(cos phi)/(k+1)
U=lambda k,ph:np.where(np.abs(np.sin(ph))>1e-9,np.sin((k+1)*ph)/np.where(np.abs(np.sin(ph))>1e-9,np.sin(ph),1),(k+1)*np.sign(np.cos(ph))**k)/(k+1)
def d(F,ph,h=1e-4): return (F(ph-2*h)-8*F(ph-h)+8*F(ph+h)-F(ph+2*h))/(12*h)
p=lambda ph:sum(c*U(k,ph) for k,c in co.items())
mult={0:4*np.pi*(1/3.)}                                                              # C 1 = (1/2) int_{S^3}|t| = (1/2)*4 pi*int_{-1}^1 |t| sqrt(1-t^2) dt = 4 pi/3
for k in (2,4,6): mult[k]=mult[k-2]*(3-k)/(3+k)
b=lambda ph:sum(c/mult[k]*U(k,ph) for k,c in co.items())
P=p(f); p1=d(p,f); p2=d(lambda t:d(p,t),f); y1=-p1/P; X=y1**2; trq=p2+2*np.cos(f)/np.sin(f)*p1+3*P; e2=P**-2.
G,A=np.meshgrid(f,a,indexing='ij'); ph=np.arccos(np.clip(np.sin(G)*np.cos(A),-1,1)); Pg=p(ph); y1g=-d(p,ph)/Pg; sf=np.maximum(np.sin(ph),1e-12); vu=y1g**2*np.maximum(1-(np.cos(G)/sf)**2,0)
sK=2*np.pi*(Pg**-2.*np.sqrt(1+vu)*np.sin(A)*wa).sum(1)
lhs=4*np.pi*(wf*np.sin(f)**2*sK*b(f)).sum()
s=X[:,None]*np.sin(a)**2; th=1+s/2-np.sqrt(1+s); B=b(np.arccos(np.clip(np.sin(f)[:,None]*np.cos(a),-1,1))); NL=4*np.pi*(wf*np.sin(f)**2*e2*2*np.pi*(th*B*np.sin(a)*wa).sum(1)).sum()
r1=4*np.pi*(wf*np.sin(f)**2*e2*trq).sum(); r2=.5*4*np.pi*(wf*np.sin(f)**2*e2*X*(trq-(p2+P))).sum()
print("int s_K b = %.10f ; right side = %.10f (parts %.6f, %.6f, NL %.2e)"%(lhs,r1+r2-NL,r1,r2,NL))
mean=4*np.pi*(wf*np.sin(f)**2*sK).sum()/(2*np.pi**2); rhs=4*np.pi*(wf*np.sin(f)**2*e2*2*np.pi*(np.sqrt(1+s)*np.sin(a)*wa).sum(1)).sum()/(2*np.pi**2)
print("mean of s_K = %.10f ; mean of e^{2y} int_{S_theta} sqrt(1+|v_u|^2) = %.10f"%(mean,rhs))
print("int R b = omega int b: %.10f = %.10f"%(3*4*np.pi*(wf*np.sin(f)**2*P).sum(),4*np.pi*4*np.pi*(wf*np.sin(f)**2*b(f)).sum()))
