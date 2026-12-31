# Curated by Paata Ivanisvili
# Section 4.4, own test of the explicit function: growth, spectrum in j >= j0, limit O_inf, norms of f' and f, I_p(f)/lambda_1; and the eigenfunctions of the finite chains
import numpy as np, math
from numpy.polynomial.legendre import leggauss
def run(p,l):
    h=(p-2)/(4*p); j0=round(2*h/math.pi*math.log(2*l/math.pi)*l/math.pi); V=math.pi*j0/l
    n=1<<int(math.ceil(math.log2(max(4096,64*l)))); s=np.arange(-n//2,n//2)*(2*l/n)          # one period [-l,l)
    w=np.exp(1j*math.pi*(s+1j)/l); m=np.arange(1,int(14*l)+3,2)
    c=np.zeros(n,complex); q=(-(4/math.pi)*np.exp(-math.pi*m/l)/m**2)                          # coefficients of H(w(s)) in e^{i pi m s/l}
    np.add.at(c,m%n,q); G=np.fft.ifft(c)*n; G=np.roll(G,n//2); G=h*l/math.pi*(math.pi/2+G)
    Psi=np.exp(1j*V*s+G-G[n//2]); grow=np.max(np.abs(Psi)*np.exp(-h*np.abs(s)))
    O=Psi.imag; C=np.fft.fft(np.roll(Psi,-n//2))/n; k=np.fft.fftfreq(n,1/n)
    low=np.max(np.abs(C[(k<j0-0.5)]))/np.max(np.abs(C))
    pos=s>=0; x=s[pos]; Ox=O[pos]; dx=x[1]-x[0]
    g=Ox*np.exp((1/p-.5)*x)                                        # f' e^{x/p}, bounded by e^{-h x}
    r1=math.exp(-dx/p); a=np.zeros(len(x))                         # a = e^{x/p} int_x^l f', backwards (stable)
    for i in range(len(x)-2,-1,-1): a[i]=r1*a[i+1]+dx*(g[i]+r1*g[i+1])/2
    fl=np.trapezoid(a*np.exp(x*(1-1/p)-l*(1-1/p)),x)/(1-math.exp(-l))   # f(l) e^{l/p}, from the mean value 0 for e^s ds
    a=fl*np.exp((x-l)/p)-a
    Nf1=np.trapezoid(np.abs(g)**p,x)**(1/p); Nf=np.trapezoid(np.abs(a)**p,x)**(1/p)
    E=(p-1)*np.trapezoid(np.abs(a)**(p-2)*g**2,x)/Nf**p
    i1=np.searchsorted(x,1.0); xs=np.linspace(0,x[i1],2001)
    A=2*h/math.pi*np.trapezoid(np.arctan(xs),xs); B=h/math.pi*np.trapezoid(np.log(1+xs**2),xs)
    print(f'p={p} l={l} j0={j0} V={V:.3f} max|Psi|e^(-h|s|)={grow:.6f} low freq={low:.1e} O(1)={Ox[i1]:.5f} O_inf(1)={math.exp(A)*math.sin(B):.5f} |f_prime|_p={Nf1:.4f} |f|_p={Nf:.4f} I_p={E:.4f} lam1={V*V+.25:.4f} quotient={E/(V*V+.25):.4f}')
for p,ls in ((4,(50,200,1000,5000)),(10,(50,200,1000,3000))):
    for l in ls: run(p,l)
# finite chains
l,M=6.0,400; r=l/(M+1); k=np.arange(M+1); up=np.exp(r)/r**2; dn=1/r**2
N=np.zeros((M+1,M+1))
for i in range(M+1):
    if i<M: N[i,i]+=up; N[i,i+1]-=up
    if i>0: N[i,i]+=dn; N[i,i-1]-=dn
err=0
for j in range(1,8):
    xj=math.pi*j/l; u=np.exp(-r*k/2)*(np.exp(r/2)*np.sin((k+1)*r*xj)-np.sin(k*r*xj))/(r*xj); lam=(1+np.exp(r)-2*np.exp(r/2)*math.cos(r*xj))/r**2
    e=np.exp(-k*r/2)*(np.cos(xj*k*r)+np.sin(xj*k*r)/(2*xj))
    err=max(err,np.max(np.abs(N @ u-lam*u))/lam); print('j',j,'lam',round(lam,4),'limit',round(xj**2+.25,4),'sup|u-e_j|',round(np.max(np.abs(u-e)),4),end='; ')
print('\nrelative error of N u = lam u:',err)
