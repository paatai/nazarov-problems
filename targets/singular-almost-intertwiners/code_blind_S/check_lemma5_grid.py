# Curated by Paata Ivanisvili.  Numerical check (evidence only): the remainder of Lemma 5 for phi=1 on finer grids (the grid must resolve the pattern).
import numpy as np
K=2**15; w0=2*np.pi*(np.arange(K)+0.5)/K; z=np.exp(1j*w0); f0=np.fft.fftfreq(K,1/K); s0=np.sign(f0); s0[K//2]=0
H1=lambda u: np.fft.ifft(np.fft.fft(u)*s0)
chi=np.sign(np.sin(w0)); p=z*(1-z**2)**2*(z**2-1/7); q0=z**2*(1-z**2)**2
a=H1((1+chi)*p); b=H1((1-chi)*np.conj(q0)); c=-H1(b*(1+chi)*p)
ev=lambda u,w:np.interp(np.mod(w,2*np.pi),w0,u.real,period=2*np.pi)+1j*np.interp(np.mod(w,2*np.pi),w0,u.imag,period=2*np.pi)
for (M,d,r,n2) in ((2**20,.4,.998,3840),(2**20,.4,.998,15360),(2**20,.4,.998,40960),(2**22,.4,.998,40960),(2**22,.13,.999,40960)):
    x=2*np.pi*(np.arange(M)+0.5)/M; fr=np.fft.fftfreq(M,1/M); sg=np.sign(fr); sg[M//2]=0
    H=lambda u: np.fft.ifft(np.fft.fft(u)*sg)
    w=np.angle(np.exp(1j*64*(x+0.5*np.sin(x)))); zz=r*np.exp(1j*w); P=((1+zz)/(np.sqrt(1-zz*np.exp(1j*d))*np.sqrt(1-zz*np.exp(-1j*d)))).real
    d1=0.8*d; kap=np.where(abs(w)<d1,np.exp(1-1/np.clip(1-(w/d1)**2,1e-12,None)),0.0); th=np.minimum(1,1.6*kap)
    rho=(1+0.5*np.cos(x))*P; rho/=rho.mean(); q=th/np.sqrt(rho); nn=lambda f:np.sqrt((abs(f)**2*rho).mean())
    A,B,C=q*ev(a,n2*x),q*ev(b,n2*x),q**2*ev(c,n2*x); h=H(rho)
    r1=nn(H(C*rho)+B*H(A*rho)-(C+A*B)*h+q**2*ev(c+a*b,n2*x)*h); r2=nn(H(C*rho)+H(A*B*rho)-A*H(B*rho)-C*h+q**2*ev(c,n2*x)*h)
    print(f"L2={1/np.tan(d/2):.1f} n2={n2} samples per period={M/n2:.0f}: remainder (row, column)={r1:.5f}, {r2:.5f}; main terms={nn(q**2*ev(c+a*b,n2*x)*h):.5f}, {nn(q**2*ev(c,n2*x)*h):.5f}",flush=True)
