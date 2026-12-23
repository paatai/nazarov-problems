# Curated by Paata Ivanisvili
"""Third set: Lemma 4.5 (T_res), Lemmas 6.1/6.4, Lemma 8.1, (9.3), Theorem 6."""
import numpy as np, sys
import os; os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('check_2.py').read().split("# (A) quadratic part")[0]; exec(src)
def Tk_sum(x,Ac,k):                                             # T_k(x)=sum over sites, x finitely supported inside a long period
    e=energy_series(S(x),Ac); return e[k]*(len(x)//2)
def bumpf(u): 
    r=np.zeros_like(u); m=np.abs(u)<1; r[m]=np.exp(1-1/(1-u[m]**2)); return r
# ---- Lemma 4.5
print("Lemma 4.5: T_3(x)-sum K#.a(S)x against T_res (ratio should tend to 1)")
th=1.1
for name,use in (("interior zero with V_1, V_-1",'mix'),("only V_1",'one'),("only V_-1",'mone')):
    out=[]
    for M in (60,120,240):
        per=4*M+40; per+=per%2; j=np.arange(per); u=(j-per/2)/M
        Ac=poly([(2*np.cos(th),2),(2.,2),(-2.,2)],(.7,.2,.5)); A2=lambda x:.5*Pl.polyval(x,Pl.polyder(Ac,2))
        V1=bumpf(u)*(1+.4*u) if use!='mone' else 0*u; Vm=bumpf(u)*(.8-.5*u) if use!='one' else 0*u; Vz=bumpf(u)*np.exp(1j*(1.3*u+.5*u*u))*(.9+.3*u) if use=='mix' else 0*u*1j
        z=np.exp(1j*th); x=V1+Vm*(-1.)**j+2*(Vz*z**j).real; T3=Tk_sum(x,Ac,3)
        # K_sharp with the pairs zeta^2, only (1/8)(kappa(z)^2+(-1)^j kappa(-z)^2) V^2 z^{2j}+cc (zeta*conj(zeta)=1 and -1 are in Z)
        Ks=2*((kap(z)**2+(-1.)**j*kap(-z)**2)*Vz**2*z**(2*j)).real/8; ax=aS(x,Ac,per)
        D=4*A2(2*np.cos(th))*np.sin(th)**2; g=V1/np.tan(th/2)-Vm*np.tan(th/2); n1=lambda f:np.roll(f,-1)-f; n2=lambda f:np.roll(f,-2)-2*np.roll(f,-1)+f
        Tres=1.25*(A2(2.)*(V1**2*n2(V1)).sum()+A2(-2.)*(Vm**2*n2(Vm)).sum())-D*(g*(np.conj(Vz)*n1(Vz)).imag).sum(); out.append("%d: %.4f"%(M,(T3-(Ks*ax).sum())/Tres))
    print("   %-30s "%name+"  ".join(out))
# ---- Lemmas 6.1, 6.4: H_A = Q/2 for A=x^4 (full nonlinear identity)
def HA_full(p,q,Ac):                                            # two-sided, p-1,q finitely supported in the middle
    Ph,c=phi(Ac); n=len(p); J=np.diag(q)+np.diag(p[1:],-1)+np.diag(p[1:],1); J0=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    def ap(M):
        X=np.zeros_like(M)
        for a in Ph[::-1]: X=X@M+a*np.eye(n)
        return np.diag(X)
    return (ap(J)-ap(J0))[8:-8].sum()-c*np.log(p).sum()
n=60; p=np.ones(n); q=np.zeros(n); p[20:36]+=.3*rng.uniform(-1,1,16); q[20:36]=.4*rng.uniform(-1,1,16)
sh=lambda f,k: np.roll(f,-k)
l=sh(p,1)*sh(p,2)-1; k=2-p**2-sh(p,1)**2-q**2; nn=np.arange(n); m=(-1.)**nn*sh(p,1)*(q+sh(q,1)); X=k-l-sh(l,-2); Y=l-sh(l,-2); Z=sh(m,1)-m; g=lambda t:2*(t-t**2/2+t**3/3-np.log(1+t))
Q=(X**2+Y**2+Z**2).sum()-(k**3/3+k*(l**2+sh(l,-2)**2+m**2+sh(m,-1)**2)+4/3*l**3+2*l*m*sh(m,1)).sum()+2*g(l).sum()
print("Lemma 6.4: H_A=%.10f  Q/2=%.10f"%(HA_full(p,q,np.array([0,0,0,0,1.])),Q/2))
d=((p-sh(p,1))**2+q**2)/4; print("(6.3) mean of l: max error %.1e"%np.abs(.5*(sh(l,-1)+l)+d-.25*(Y-X))[3:-3].max())
# ---- Lemma 8.1
def Mv(v,th):
    z=np.exp(1j*th); M=np.eye(2,dtype=complex)
    for x in v: M=np.array([[z,-x],[-x*z,1]])/np.sqrt(1-x*x)@M
    return M*z**(-(len(v)//2))
def qs(v,h):
    P=len(v); N=P//2; a=np.pi*h/N; s=0.
    for _ in range(60):
        f=Mv(v,a+s)[0,0].imag; e=1e-6; df=(Mv(v,a+s+e)[0,0].imag-Mv(v,a+s-e)[0,0].imag)/(2*e); s-=f/df
    return abs(Mv(v,a+s)[0,1]),s
def hat(v): P=len(v); n=np.arange(P); return np.array([(v*np.exp(1j*np.pi*h*n/(P//2))).mean() for h in range(P)])
def cc(a,b,c): return a*b/((1-a*b)*(1-b*c))
def Nh(vh,h,K,P):
    w=lambda j:np.exp(-1j*np.pi*j/(P//2)); return sum(cc(w(a),w(b),w((h-a-b)%P))*vh[a]*vh[b]*vh[(h-a-b)%P] for a in K for b in K if (h-a-b)%P in K)
def synth(co,P): n=np.arange(P); return sum(c*np.exp(-1j*np.pi*h*n/(P//2)) for h,c in co.items()).real
print("Lemma 8.1: |q_h/Pi - P|v_h-N_h||/t^5 for critical part ~t, noncritical part ~t^3 (bounded as t->0)")
for N,K in ((4,(0,4,1,7)),(5,(0,5,2,8)),(6,(0,6,2,10,1,11)),(7,(0,7,3,11,2,12))):
    P=2*N; r=[]; base={}; nc={}
    for h in K:
        if h<=N: c=rng.normal()+(1j*rng.normal() if h not in (0,N) else 0); base[h]=c; base[(-h)%P]=np.conj(c)
    for h in range(P):
        if h not in K and h<=N: c=rng.normal()+(1j*rng.normal() if h not in (0,N) else 0); nc[h]=c; nc[(-h)%P]=np.conj(c)
    for t in (.04,.02,.01):
        co={h:t*c*.5 for h,c in base.items()}; co.update({h:t**3*c for h,c in nc.items()}); v=synth(co,P); vh=hat(v); Pi=np.prod((1-v*v)**-.5); r.append(max(abs(qs(v,h)[0]/Pi-P*abs(vh[h]-Nh(vh,h,K,P)))/t**5 for h in nc))
    print("   N=%d K=%s: "%(N,K),"  ".join("%.3f"%x for x in r))
w=np.exp(-1j*.77); print("(9.3): %.1e %.1e"%(abs(cc(w,w,w)+1/(4*np.sin(.77)**2)),abs(cc(1,w,w)+cc(w,1,w)+cc(w,w,1)+1/(2*np.sin(.385)**2))))
# ---- Theorem 6: size of q_h at the noncritical frequency for the frozen sequences
def ex(kind,l,N,t,tt=None,corr=False):
    P=2*N; n=np.arange(P); th=np.pi*l/N
    if kind=='a': v=2*t*np.cos(th*n)-(t**3/(2*np.sin(th)**2)*np.cos(3*th*n) if corr else 0); h=3*l%P
    else: v=t+2*tt*np.cos(th*n)-(t*tt**2/np.sin(th/2)**2*np.cos(2*th*n) if corr else 0); h=2*l%P
    return qs(v,h)[0]
for l,N in ((1,4),(2,5),(3,7),(1,5)): print("Thm 6(a) theta0=%d pi/%d: q/t^3 = %s ; corrected q/t^5 = %s"%(l,N," ".join("%.4f"%(ex('a',l,N,t)/t**3) for t in (.04,.02,.01))," ".join("%.3f"%(ex('a',l,N,t,None,True)/t**5) for t in (.04,.02))))
for l,N in ((1,3),(1,4),(2,5),(3,5)): print("Thm 6(b) theta0=%d pi/%d (tt=t^1.4): q/(t tt^2) = %s ; corrected q/tt^3 = %s"%(l,N," ".join("%.4f"%(ex('b',l,N,t,t**1.4)/(t*t**2.8)) for t in (.1,.05,.02))," ".join("%.3f"%(ex('b',l,N,t,t**1.4,True)/t**4.2) for t in (.1,.05,.02))))
