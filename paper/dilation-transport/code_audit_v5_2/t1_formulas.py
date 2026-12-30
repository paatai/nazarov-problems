# Curated by Paata Ivanisvili
# N105, second paper audit: numerical tests of formulas in Section 13 (Lemma 13.8, 13.13, Prop. 13.17, 13.18, Rem. 13.16, 13.19)
import numpy as np
rng=np.random.default_rng(1)
def phi(k,d,u): return u**d if k==0 else (d*u**k+1-d)**(1/k)
def Q(k,u,l): return u**(1-l) if k==0 else ((1-l)*u**k+l)**(1/k)

# ---- Lemma 13.8: sup over segments, a, tau of |mes{0<{q}<a} - a mes J| / sqrt(eps) (must be <= 5)
def lem138(trials=4000):
    worst=0
    for _ in range(trials):
        eps=10**rng.uniform(-4,1); tau=rng.uniform(0,1); a=rng.uniform(0,1)
        n=2; far=10**rng.uniform(-1,3)
        p=rng.normal(size=n); p*=far*rng.uniform()/np.linalg.norm(p)
        e=rng.normal(size=n); e/=np.linalg.norm(e)
        L=10**rng.uniform(-3,1.5)
        # |p+r e|^2 = (r-r0)^2+c0, r in [0,L]; exact measure of {0<{q}<a}
        r0=-(p@e); c0=p@p-r0**2
        if rng.uniform()<.6: r0=rng.uniform(0,L)
        lo,hi=-r0,L-r0      # s=r-r0
        def meas(s1,s2):    # 0<=s1<=s2 : measure of {s: frac((s^2+c0)/eps+tau)<a}
            q1,q2=(s1**2+c0)/eps+tau,(s2**2+c0)/eps+tau
            i=np.arange(np.floor(q1),np.floor(q2)+1)
            if len(i)>3e6: return None
            A=np.clip(i,q1,q2); B=np.clip(i+a,q1,q2)
            f=lambda q: np.sqrt(np.maximum((q-tau)*eps-c0,0))
            return np.sum(f(B)-f(A))
        if lo>=0: m=meas(lo,hi)
        elif hi<=0: m=meas(-hi,-lo)
        else:
            m1,m2=meas(0,hi),meas(0,-lo); m=None if m1 is None or m2 is None else m1+m2
        if m is None: continue
        worst=max(worst,abs(m-a*L)/np.sqrt(eps))
    return worst
print('Lemma 13.8: worst ratio |..|/sqrt(eps) =',round(lem138(),4),'(claimed bound 5)')

# ---- Lemma 13.13(e): mu({h<=lam})=Q(lam), n=2, by quadrature
def check_Eplus(kap,s):      # disc of radius 1 centred (0,1), p=0, density w_2^(1/kap-2)
    N=2000; th=(np.arange(N)+.5)*np.pi/N           # polar about p=0: ray length 2 sin th
    ex=1/kap-2; R=2*np.sin(th)
    tot=np.sum(np.sin(th)**ex*R**(ex+2)/(ex+2))
    out=[]
    for lam in (0,.3,.7,1):
        rho=s+lam*(1-s)
        # independent: h(w)<=lam iff j(w)<=rho, j(w)=|w|/(2 sin th) ; integrate by grid in r
        M=4000; r=(np.arange(M)+.5)/M*2
        val=0
        for t in th[::40]:
            Rt=2*np.sin(t); w=(r<=rho*Rt); val+=np.sum((r*np.sin(t))**ex*r*w)*(2/M)
        tt=0
        for t in th[::40]:
            Rt=2*np.sin(t); w=(r<=Rt); tt+=np.sum((r*np.sin(t))**ex*r*w)*(2/M)
        out.append((val/tt, Q(kap,s**(1/kap),lam)))
    return out
print('E+ (kappa=1/3,p on bdry):',[tuple(round(x,4) for x in o) for o in check_Eplus(1/3,.6)])
def check_Eminus(kap,S):
    y=(np.arange(400)+.5)/200-1; al=2-y**2; out=[]
    ex=1/kap-2
    for lam in (0,.3,.7,1):
        def m(c):  # mass of {t>=c/al}
            tot=0
            for a in al:
                t=np.exp(np.linspace(np.log(c/a),np.log(c/a)+40*max(1,-kap),20001)); f=t**ex*t
                tot+=np.sum((f[1:]+f[:-1])/2*np.diff(t))
            return tot
        out.append((m(S-lam*(S-1))/m(1.0),Q(kap,S**(1/kap),lam)))
    return out
print('E- (kappa=-1/2):',[tuple(round(x,4) for x in o) for o in check_Eminus(-.5,1.7)])

# ---- Prop 13.17: existence of l, constants
for d in (.02,.1,.5,.9,.98):
    c=(1-d)/2; k1=(1-c)**2+2*d*c; k2=1-c+d*c; R=3/d; L=2*R+4
    f=lambda l:(k1-d)*l**2/(4*L*L)-d*(1-d)*(1-np.sqrt(1-(l*l+1)/(4*L*L)))**2
    a,b=0,.5
    assert f(1e-12)<0<f(.5)
    for _ in range(200):
        m=(a+b)/2
        if f(m)<0:a=m
        else:b=m
    l=a; v1=l*l/(4*L*L); v2=1/(4*L*L); u=1-v1-v2
    print('13.17 delta',d,'l=%.5g'%l,'k1-d=%.4g'%(k1-d),'k2-k1-c^2=%.1e'%(k2-k1-c*c),'1-b-(k1v1+dv2)=%.1e'%(1-phi(.5,d,u)-k1*v1-d*v2))

# ---- Rem 13.16(b): sup over x in C, z in [x,T(x)] of mes(B n [x,z])/|x-z|
def rem1316(trials=20000):
    w=0
    for _ in range(trials):
        s,d=rng.uniform(.01,.99),rng.uniform(.01,.99); t0=max(s,1-d*(1+s))
        ax=rng.uniform(0,s) if rng.uniform()<.8 else s; r=rng.uniform(s,max(s,ax/s))
        if r>ax/s: continue
        w=max(w,max(r-t0,0)/(ax+r)/d); assert t0<1-d*(1-s)
    return w
print('13.16(b): max ratio mes/(delta|x-z|) =',round(rem1316(),4),'(must be <=1)')
# ---- Prop 13.18
for s,d,eta in ((.5,.3,.4),(.2,.7,1.2),(.9,.5,.3)):
    assert eta<np.arccos(s)
    vp=lambda t:abs((1-t)*s+t*np.exp(1j*eta))**2
    print('13.18',vp(1-d)-(phi(.5,d,s*s)-2*d*(1-d)*s*(1-np.cos(eta))), 'monotone',np.all(np.diff(vp(np.linspace(0,1,1000)))>0))
