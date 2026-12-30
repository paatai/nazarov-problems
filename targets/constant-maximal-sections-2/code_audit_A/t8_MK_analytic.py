# Curated by Paata Ivanisvili
# Point 4: analyticity of M_K for a body that is not a ball (d=3, eps=0.02, odd and even parts).
# (1) M_K(u) for real u by brute-force geometry: r(w)=min_theta (h(theta)-<theta,su>)/<theta,w> (radial function of the section from the
#     point su), area=1/2 int r^2, maximum over s by Brent. No use of the Legendre transform of the file.
# (2) compare with A(g,s_*(g)); (3) continue the real values M_K(u(th)) by their Fourier series to complex th and compare with A(g(th),s_*).
import numpy as np
from scipy.optimize import minimize_scalar
import importlib.util,sys
sp=importlib.util.spec_from_file_location("t2","t2_lemma7_complex_g.py"); t2=importlib.util.module_from_spec(sp); sp.loader.exec_module(t2)
rng=np.random.default_rng(5); d=3; X,W=t2.quad_sphere(1,28)
b=rng.normal(size=(5,d)); b/=np.linalg.norm(b,axis=1)[:,None]; c=rng.normal(size=5); k=[3,2,5,4,3]; eps=0.02
def h1(Y): return t2.hjet(Y.astype(complex),eps,b,c,k)
def section_area(u,E,s,m=64):                       # E: orthonormal basis of u^perp (columns)
    al=2*np.pi*np.arange(m)/m; w=np.c_[np.cos(al),np.sin(al)] @ E.T; v=np.c_[w @ E, np.full(m,s)]      # start theta ~ w + s u
    th=w+s*u                                            # minimise over theta normalised by <theta,w>=1: theta=w+p*e+q*u, e in the plane, e.w=0
    e=np.c_[-np.sin(al),np.cos(al)] @ E.T; p=np.zeros(m); q=np.full(m,s)
    for _ in range(50):
        Y=w+p[:,None]*e+q[:,None]*u; v,G,H=h1(Y); G=G.real; H=H.real
        g1=np.sum(G*e,1); g2=G @ u-s; a11=np.einsum('mi,mij,mj->m',e,H,e); a12=np.einsum('mi,mij,j->m',e,H,u); a22=np.einsum('i,mij,j->m',u,H,u)
        D=a11*a22-a12**2; dp=(a22*g1-a12*g2)/D; dq=(-a12*g1+a11*g2)/D; p-=dp; q-=dq
        if max(abs(dp).max(),abs(dq).max())<1e-14: break
    r=(h1(w+p[:,None]*e+q[:,None]*u)[0].real-q*s); return 0.5*np.sum(r*r)*2*np.pi/m
def MK_geom(R):
    u=R[:,2]; E=R[:,:2]; o=minimize_scalar(lambda s:-section_area(u,E,s),bracket=(-.05,.05),method='brent',options=dict(xtol=1e-9)); return -o.fun
def rot(): 
    q,_=np.linalg.qr(rng.normal(size=(d,d))); q[:,0]*=np.sign(np.linalg.det(q)); return q
R1,R2=rot(),rot()
def gth(th): return R1 @ np.array([[1,0,0],[0,np.cos(th),-np.sin(th)],[0,np.sin(th),np.cos(th)]],complex) @ R2
n=160; ths=2*np.pi*np.arange(n)/n                           # period 2 pi (the axis of rotation is not orthogonal to u)
geo=np.array([MK_geom(gth(t).real) for t in ths]); alg=np.array([t2.run(d,0,eps,b,c,k,gth(t),X,W)[1] for t in ths]); P=np.array([t2.run(d,0,eps,b,c,k,gth(t),X,W)[0] for t in ths])
print("M_K from geometry in [%.6f,%.6f], P_K in [%.6f,%.6f], pi=%.6f"%(geo.min(),geo.max(),P.real.min(),P.real.max(),np.pi))
print("max |M_geom - A(g,s_*)| over %d real directions: %.1e   (P-M is between %.1e and %.1e)"%(n,abs(geo-alg).max(),(P.real-geo).min(),(P.real-geo).max()))
f=np.fft.fft(geo)/n; fr=np.fft.fftfreq(n,1/n)
print("Fourier coefficients |m_k|, k=0,4,8,...,48, of the real values:",np.array2string(abs(f[:50:4]),precision=1))
keep=abs(fr)<=46
for tau in (0.1,0.2,0.3,0.4,0.5):
    for th in (0.4,1.7):
        z=th+1j*tau; cont=np.sum((f*np.exp(1j*fr*z))[keep]); A=t2.run(d,0,eps,b,c,k,gth(z),X,W)[1]
        print("  angle %.1f+%.1fi: continuation of the geometric M_K: %.8f%+.8fi ; A(g,s_*): %.8f%+.8fi ; diff %.0e"%(th,tau,cont.real,cont.imag,A.real,A.imag,abs(cont-A)))
