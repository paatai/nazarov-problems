# Curated by Paata Ivanisvili
# N028M paper audit 1. (T1) constant and sign of D: direct principal value against the symbol. (T2) Theorem E: (pi/2)||D||_1 >= int g|f+iHf|.
# Positions are kept in |c| <= 6, far from half a period; without this the periodic model is wrong (kernel at the distance P/2).
# (T3) Theorem 1: search for large ||sup_y f_y g_y||_1/||D[f,g]||_1. (T4) real functions with signs. Periodic grid of length P as a model of the line.
import numpy as np, sys
P=float(sys.argv[1]); N=int(sys.argv[2]); x=(np.arange(N)-N//2)*P/N; dx=P/N; k=np.fft.fftfreq(N,1/N).astype(int); w=2*np.pi*k/P
hat=lambda f:np.fft.fft(np.fft.ifftshift(f))/N; inv=lambda F:np.fft.fftshift(np.fft.ifft(F)*N)
KX=np.arange(-N//4,N//4); M=len(KX); xi=2*np.pi*KX/P                      # frequencies |k| < N/4: the sum of two of them is still on the grid
XI=xi[:,None]; ET=xi[None,:]; ZE=XI+ET; R=np.hypot(XI,ZE); SY=np.where(R>0,-1j*(ZE+XI)/np.where(R>0,R,1),0); IDX=((KX[:,None]+KX[None,:])%N).ravel()
def D(f,g):
    a=hat(f)[KX%N]; b=hat(g)[KX%N]; Z=(SY*a[:,None]*b[None,:]).ravel(); F=np.bincount(IDX,Z.real,N)+1j*np.bincount(IDX,Z.imag,N); return inv(F).real
H=lambda f:inv(-1j*np.sign(w)*hat(f)).real
po=lambda f,y:inv(np.exp(-np.abs(w)*y)*hat(f)).real; ys=np.geomspace(2*dx,P/4,60)
def MM(f,g): m=f*g; 
def maxf(f,g):
    m=f*g
    for y in ys: m=np.maximum(m,po(f,y)*po(g,y))
    return m
L1=lambda h:np.abs(h).sum()*dx; pk=lambda c,s:sum(s/np.pi/(s*s+(x-c-j*P)**2) for j in range(-3,4))
def direct(f,g,z,h=.02,B=40.):                                            # polar coordinates in s=(x-u,x-z)
    r=np.exp(np.arange(np.log(1e-4),np.log(B),h)); t=(np.arange(720)+.5)*2*np.pi/720; C,S=np.cos(t),np.sin(t); tot=0
    for rr in r: X=z+rr*S; U=X-rr*C; tot+=((C-S)*f(U)*g(X)).sum()*(2*np.pi/720)*h
    return tot/(2*np.pi)
f1=lambda t:np.exp(-(t-.3)**2); g1=lambda t:np.exp(-2*(t+.5)**2)*(1+.3*t); d=D(f1(x),g1(x)); print("T1 z, direct, by symbol:",[(z,round(direct(f1,g1,z),6),round(float(np.interp(z,x,d)),6)) for z in (-1.,0.,.7,2.)])
rng=np.random.default_rng(5); lo=9; hi=0; best=None
def mix(p): return sum(c*pk(a,s) for a,s,c in p)
def rnd(): return [(rng.uniform(-6,6),10**rng.uniform(np.log10(8*dx),.7),10**rng.uniform(-2,0)) for _ in range(rng.integers(1,6))]
def ratios(p,q): f,g=mix(p),mix(q); dd=L1(D(f,g)); return (np.pi/2)*dd/((g*np.hypot(f,H(f))).sum()*dx), L1(maxf(f,g))/dd
for _ in range(int(sys.argv[3])):
    p,q=rnd(),rnd(); a,b=ratios(p,q); lo=min(lo,a)
    if b>hi: hi=b;best=(p,q)
print("T2 smallest (pi/2)||D||_1/int g|F| over random pairs: %.4f ; T3 largest ||M||_1/||D||_1 so far %.4f"%(lo,hi))
for _ in range(int(sys.argv[4])):
    p,q=[[(float(np.clip(a+rng.normal()*.3*s,-6,6)),min(5,max(8*dx,s*np.exp(.25*rng.normal()))),c*np.exp(.4*rng.normal())) for a,s,c in l]+([rnd()[0]] if rng.random()<.12 and len(l)<9 else []) for l in best]; a,b=ratios(p,q); lo=min(lo,a)
    if b>hi: hi=b;best=(p,q)
print("after hill climbing: T2 %.4f ; T3 %.4f"%(lo,hi)); print("best f:",[(round(a,2),round(s,3),round(c,3)) for a,s,c in best[0]]); print("best g:",[(round(a,2),round(s,3),round(c,3)) for a,s,c in best[1]])
b=np.where(np.abs(x)<1,np.exp(-1/np.maximum(1e-9,1-x*x)),0); b2=np.interp(x-5,x,b); print("T4 f=cos(nx)b(x), g=b(x-5):",[(n,"%.2e"%(L1(D(np.cos(n*x)*b,b2))/L1(maxf(np.abs(np.cos(n*x)*b),b2)))) for n in (2,6,12)])
