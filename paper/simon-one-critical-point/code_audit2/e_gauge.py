# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III), Lemma 10.1 (k=2, A=(y(4-y^2))^4): H_A(x^t;f,g)-H_A(x^t;f,0) over t^5 should tend to
# (4^{2k}/pi) int eps^{2k} log|a(eps;q_*)|^2 d eps = 2*4^{2k} int (|q''|^2+6|q|^2|q'|^2+((|q|^2)')^2+2|q|^6), q=q_*=(i/2) g e^{-iF}.
import numpy as np, importlib.util
src=open('d_limit_line.py').read().split("g=lambda s,a,b,w")[0]
exec(src)
A=[int(c) for c in np.round(np.polynomial.polynomial.polypow([0,4,0,-1],4)).astype(int)]
s=np.linspace(-9,9,180001); h=s[1]-s[0]
f=lambda s: 1.3*np.exp(-s**2)*np.cos(3*s); g=lambda s: 0.9*np.exp(-(s-0.3)**2/0.8)
def d(u): return np.gradient(u,h,edge_order=2)
F=np.cumsum(f(s))*h
q=0.5j*g(s)*np.exp(-1j*F)
q1=d(q); q2=d(q1); r=abs(q)**2
dens=abs(q2)**2+6*r*abs(q1)**2+d(r)**2+2*r**3
pred=2*4**4*np.sum(dens)*h
q0=0.5j*g(s); q01=d(q0); q02=d(q01)
pred0=2*4**4*np.sum(abs(q02)**2+6*r*abs(q01)**2+d(r)**2+2*r**3)*h
print(f'predicted with gauge potential {pred:.4f}; the same without the phase exp(-iF): {pred0:.4f}')
for t in (0.1,0.05,0.025,0.0125):
    N=int(7/t); n=np.arange(-N,N+1)
    def seq(ff,gg):
        x=np.zeros(2*len(n),LD)
        u=LD(t)*n.astype(LD)
        x[1::2]=LD(t)*(ff(u)+np.where(n%2==0,1,-1)*gg(u)); return x
    H1=H(seq(f,g),-2*N,A); H0=H(seq(f,lambda u:0*u),-2*N,A)
    print(f'  t={t}: H_A(f,g)/t^5={float(H1/LD(t)**5):.4f}  H_A(f,0)/t^5={float(H0/LD(t)**5):.4f}  difference={float((H1-H0)/LD(t)**5):.4f}')
