# Curated by Paata Ivanisvili
# Hostile audit A of N064: simulation of the gradient curve from 0 to its sink (evidence only).
# checks P{tau_0>t}=exp(-2t) (F4), E l_0 = pi/4 (sheet), and shows the empirical tail of l_0
import numpy as np, math
rng=np.random.default_rng(11)
def sim(n,K=110,h0=0.02):
    lg=np.array([0.5*math.lgamma(k+1) for k in range(K+1)])
    c=(rng.normal(size=(K+1,n))+1j*rng.normal(size=(K+1,n)))/np.sqrt(2)*np.exp(-lg)[:,None]
    def fd(z,cc):
        f=cc[K].copy(); d=np.zeros_like(f)
        for k in range(K-1,-1,-1):
            d=d*z+f; f=f*z+cc[k]
        return f,d
    z=np.zeros(n,complex); L=np.zeros(n); T=np.zeros(n); act=np.arange(n); fin=np.zeros(n,bool); far=0.0
    for it in range(6000):
        if len(act)==0: break
        cc=c[:,act]; za=z[act]
        def vel(q):
            f,d=fd(q,cc); g=np.conj(d/f)-q; a=np.abs(g); return -g/a,1/a,np.abs(f/d)
        k1,t1,rho=vel(za); h=h0*np.minimum(1,rho*2)
        k2,t2,_=vel(za+0.5*h*k1); k3,t3,_=vel(za+0.5*h*k2); k4,t4,_=vel(za+h*k3)
        z[act]=za+h*(k1+2*k2+2*k3+k4)/6; L[act]+=h; T[act]+=h*(t1+2*t2+2*t3+t4)/6
        done=rho<2e-3
        i=act[done]; L[i]+=rho[done]-h[done]; T[i]+=0.5*rho[done]**2; fin[i]=True
        act=act[~done]; far=max(far,np.abs(z).max())
    return L[fin],T[fin],len(act),far
Ls=[];Ts=[];un=0;fr=0
for b in range(5):
    L,T,u,f=sim(2000); Ls.append(L);Ts.append(T);un+=u;fr=max(fr,f)
L=np.concatenate(Ls);T=np.concatenate(Ts);n=len(L)
print("samples",n,"unfinished",un,"largest |z| reached %.2f"%fr)
for t in (0.25,0.5,1,1.5,2,2.5): print(f"  P(tau>{t}) = {np.mean(T>t):.4f} +- {np.sqrt(np.mean(T>t)*(1-np.mean(T>t))/n):.4f}   exp(-2t) = {math.exp(-2*t):.4f}")
print(f"  E l = {L.mean():.4f} +- {L.std()/np.sqrt(n):.4f}   pi/4 = {math.pi/4:.4f}")
for R in (1,1.5,2,2.5,3): print(f"  P(l>{R}) = {np.mean(L>R):.5f}   -log P = {-math.log(max(np.mean(L>R),1e-9)):.2f}")
