# Curated by Paata Ivanisvili
# Test of (1.11) for d = 3 (paper audit 2, N110): P_K - M_K against V_f/2 for h_K = 1 + f, f = eps*(random odd polynomial of degree 3 + eps*even part).
import numpy as np
rng=np.random.default_rng(5)
C3=rng.normal(size=(3,3,3)); B=rng.normal(size=(3,3)); B=(B+B.T)/2
def h(X,eps):                      # homogeneous of degree 1
    r=np.linalg.norm(X,axis=-1); Y=X/r[...,None]
    c=np.einsum('ijk,...i,...j,...k->...',C3,Y,Y,Y); b=np.einsum('ij,...i,...j->...',B,Y,Y)
    return r*(1+eps*.05*c+eps**2*.05*b)
M=96; t=2*np.pi*np.arange(M)/M; k=np.fft.fftfreq(M,1/M)
def area(p):                       # half of the integral of p^2 - p'^2
    d=np.real(np.fft.ifft(1j*k*np.fft.fft(p))); return .5*np.mean(p*p-d*d)*2*np.pi
def data(u,eps):
    a=np.cross(u,[1.,0,0]); a/=np.linalg.norm(a); b=np.cross(u,a); X=np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
    P=area(h(X,eps)); e=1e-4; dq=(h(X+e*u,eps)-h(X-e*u,eps))/(2*e); V=np.var(dq)*2*np.pi
    def sec(s):
        q=np.zeros(M)
        for _ in range(12):
            g=(h(X+(q+e)[:,None]*u,eps)-h(X+(q-e)[:,None]*u,eps))/(2*e)-s
            g2=(h(X+(q+e)[:,None]*u,eps)-2*h(X+q[:,None]*u,eps)+h(X+(q-e)[:,None]*u,eps))/e**2
            q=q-g/g2
        return area(h(X+q[:,None]*u,eps)-s*q)
    lo,hi=-.4,.4; r=(5**.5-1)/2
    for _ in range(28):
        x,y=hi-r*(hi-lo),lo+r*(hi-lo)
        if sec(x)>sec(y): hi=y
        else: lo=x
    return P-sec((lo+hi)/2),V/2
U=rng.normal(size=(3,3)); U/=np.linalg.norm(U,axis=1)[:,None]
for eps in (.8,.4,.2,.1):
    print('eps=%.2f:'%eps,'  '.join('gap/eps^2 %.6f, V/2/eps^2 %.6f, rel. error/eps %.3f'%(g/eps**2,v/eps**2,(g/v-1)/eps) for g,v in (data(u,eps) for u in U)))
