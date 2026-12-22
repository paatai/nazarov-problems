# Curated by Paata Ivanisvili.  Numerical check (evidence only) of Lemma 5 and of the mechanism of (5.3), (5.5), (5.9): two stages on one grid.
# Stage 1: density rho1=1+0.5cos x (mild), pattern at frequency n1=3, theta=1.  Stage 2: P_r(n' psi), n'=64, opening delta (L2=cot(delta/2)), pattern at n2>>n'.
# Printed: remainder of Lemma 5 (must -> 0 as n2 -> infinity, all else fixed), main terms (must decrease with L2), cross norms.
import numpy as np, time
M=2**20; x=2*np.pi*(np.arange(M)+0.5)/M; fr=np.fft.fftfreq(M,1/M); sg=np.sign(fr); sg[M//2]=0
H=lambda u: np.fft.ifft(np.fft.fft(u)*sg)
K=2**15; w0=2*np.pi*(np.arange(K)+0.5)/K; z=np.exp(1j*w0); f0=np.fft.fftfreq(K,1/K); s0=np.sign(f0); s0[K//2]=0
H1=lambda u: np.fft.ifft(np.fft.fft(u)*s0)
chi=np.sign(np.sin(w0)); p=z*(1-z**2)**2*(z**2-1/7); q0=z**2*(1-z**2)**2
a=H1((1+chi)*p); b=H1((1-chi)*np.conj(q0)); c=-H1(b*(1+chi)*p)
ev=lambda u,w:np.interp(np.mod(w,2*np.pi),w0,u.real,period=2*np.pi)+1j*np.interp(np.mod(w,2*np.pi),w0,u.imag,period=2*np.pi)
psi=x+0.5*np.sin(x); rho1=1+0.5*np.cos(x); n1p=64
for d,r,n2s in ((0.4,0.998,(3840,15360)),(0.13,0.999,(15360,))):   # n2 <= M/64, otherwise the grid does not resolve the pattern
    w=np.angle(np.exp(1j*n1p*psi)); zz=r*np.exp(1j*w); P=((1+zz)/(np.sqrt(1-zz*np.exp(1j*d))*np.sqrt(1-zz*np.exp(-1j*d)))).real
    d1=0.8*d; kap=np.where(abs(w)<d1,np.exp(1-1/np.clip(1-(w/d1)**2,1e-12,None)),0.0); th=np.minimum(1,1.6*kap)
    rho=rho1*P; rho/=rho.mean(); q=th/np.sqrt(rho); nn=lambda f:np.sqrt((abs(f)**2*rho).mean())
    for n2 in n2s:
        t0=time.time(); st=[(q_*ev(a,n*x),q_*ev(b,n*x),q_**2*ev(c,n*x)) for q_,n in ((1/np.sqrt(rho1),3),(q,n2))]
        def Y(j,f): aj,bj,cj=st[j]; g=rho*f; return H(cj*g)+bj*H(aj*g)-(cj+aj*bj)*H(g)
        def Ys(j,f): aj,bj,cj=st[j]; g=rho*np.conj(f); return np.conj(H(cj*g)+H(aj*bj*g)-aj*H(bj*g)-cj*H(g))
        rem=[];mt=[]
        for l in (0,1,-5,20):
            e=np.exp(1j*l*x); m1=-q**2*ev(c+a*b,n2*x)*H(rho*e); m2=np.conj(-q**2*ev(c,n2*x)*H(rho*np.conj(e)))
            rem.append(max(nn(Y(1,e)-m1),nn(Ys(1,e)-m2))); mt.append(max(nn(m1),nn(m2)))
        def norm(A,As,it=5):
            v=As(np.random.default_rng(3).normal(size=M)+np.exp(1j*x)); v=v/nn(v)
            for _ in range(it): u=As(A(v)); s=nn(u); v=u/s
            return np.sqrt(s)
        print(f"L2={1/np.tan(d/2):.1f} n2={n2}: max|H rho|/rho={(abs(H(rho))[th>0]/rho[th>0]).max():.4f}; e_l, l=0,1,-5,20: remainder {np.round(rem,4)} main terms {np.round(mt,4)}; ||Y2Y1*||~{norm(lambda f:Y(1,Ys(0,f)),lambda f:Y(0,Ys(1,f))):.4f} ||Y2*Y1||~{norm(lambda f:Ys(1,Y(0,f)),lambda f:Ys(0,Y(1,f))):.4f} ({time.time()-t0:.0f}s)",flush=True)
