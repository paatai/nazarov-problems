# Curated by Paata Ivanisvili
# n=1, K(z)=sin(log z)/z for z>0, 0 for z<0: smooth off 0, |K^(j)|<=C_j|z|^(-1-j), satisfies (WN), but vanishes for z<0.
# sigma=e^{2x}dx, w=e^{-2x}dx (not doubling): the norm from L^2(sigma) to L^2(w) is the L^2(dx) norm of convolution with K(z)e^{-z},
# i.e. the sup over xi of the multiplier m(xi)=int_0^inf chi(z/a)chi(b/z) sin(log z) e^{-z-iz xi} dz/z. Printed: sup |m| for several a, b (must stay bounded),
# and the A_2 quotient w(I)sigma(I)/|I|^2 for |I|=L (must tend to infinity).
import numpy as np
def chi(t):
    t=np.clip(t-1,0,1); return t*t*t*(10-15*t+6*t*t)
def m(xi,a,b):
    u=np.linspace(np.log(a),np.log(min(b,60.)),400001); z=np.exp(u); f=chi(z/a)*chi(b/z)*np.sin(u)*np.exp(-z-1j*z*xi)
    return abs(np.sum((f[1:]+f[:-1])/2)*(u[1]-u[0]))
for a,b in ((1e-2,1e2),(1e-4,1e4),(1e-6,1e6),(1e-8,1e8)):
    print('a=%g b=%g: max over xi of |m| = %.3f'%(a,b,max(m(x,a,b) for x in [0,.3,1,3,10,30,100,300,1000,3000])))
for L in (1.,5.,20.): print('|I|=%g: w(I)sigma(I)/|I|^2 = %.3g'%(L,(np.sinh(L)/L)**2))
