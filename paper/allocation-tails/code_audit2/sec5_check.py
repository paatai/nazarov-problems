# Section 5: exact identity of Lemma 5.4, and the estimates (1)-(4) in the proof of Lemma 5.7(a). Evidence only.
import mpmath as mp, random, math
mp.mp.dps=60
rng=random.Random(4)
Phi=lambda z: mp.erfc(-z/mp.sqrt(2))/2
r=mp.mpf(2)**(-mp.mpf(1)/10)
def T(L,tau,g): # (T_{L,tau} g)(z)=g(conj(tau)(z-L)) e^{z L-L^2/2}, L real
    return lambda z: g(mp.conj(tau)*(z-L))*mp.exp(z*L-L*L/2)
# --- Lemma 5.4
w=0
for _ in range(200):
    g=mp.mpf(rng.uniform(3,9)); gm=r*g; ell=mp.mpf(rng.uniform(40,90)); L=ell+g; p=L-2*g; lam=mp.mpf(rng.uniform(-.01,.01))
    s=mp.mpc(rng.uniform(-2,2),rng.uniform(-2,2)); z=p+s
    A0=mp.exp(z*z/2+g*z); h=lambda v: mp.exp(v*v/2+gm*v)
    for sg in (1,-1):
        c=mp.exp(g*ell+3*g*g-sg*2j*g*gm); child=mp.exp(sg*lam)*c*T(L,mp.mpc(0,sg),h)(z)
        w=max(w,abs(child/A0/(mp.exp(sg*lam)*mp.exp((3*g-sg*1j*gm)*s-s*s))-1))
print("Lemma 5.4: max relative error of the identity:",mp.nstr(w,3))
# --- proof of Lemma 5.7(a): an edge e of sign +, scale j, with parent (scale j+1), sibling, children
def tst(G,ell_ratio,N=4000):
    g=mp.mpf(G); gp=g/r; gm=g*r; gmm=gm*r
    ell=ell_ratio*g; L=ell+g; p=ell-g; ellp=mp.mpf(1.3)*ell; Lp=ellp+gp; ellm=mp.mpf(.7)*ell
    br=lambda z,l,gg: Phi(l-z)-Phi(-3*gg-z)
    m=[0]*4
    for _ in range(N):
        if rng.random()<.5: x=rng.uniform(1.0/float(gp),float(ell/2)); y=rng.uniform(-1.05,float(2*gp)+0.05)
        else: x=rng.uniform(float(ell/2),float(p)-1.0/float(g)); y=rng.uniform(-2,2)/float(g)
        z=mp.mpc(x,y); lA=(z*z/2+g*z)
        # parent coordinate zp=Lp+i z ; A_e = c * T_{Lp,i} E_j(zp)
        zp=Lp+1j*z; c=gp*ellp+3*gp*gp-2j*gp*g
        # |A_p/A_e^0| in the common variable zp
        lAe=c+ (z*z/2+g*z) + zp*Lp-Lp*Lp/2
        par=abs(mp.exp(zp*zp/2+gp*zp-lAe)*br(zp,ellp,mp.mpf(gp/r)))
        cs=gp*ellp+3*gp*gp+2j*gp*g; zs=-z; lAs=cs+zs*zs/2+g*zs+zp*Lp-Lp*Lp/2
        sib=abs(mp.exp(lAs-lAe)*br(zs,ell,gp))
        own=abs(Phi(-3*gp-z)+Phi(z-ell))
        ch=0
        for sg in (1,-1):
            cc=g*ell+3*g*g-sg*2j*g*gm; zc=-sg*1j*(z-L); ch+=abs(mp.exp(cc+zc*zc/2+gm*zc+z*L-L*L/2-lA)*br(zc,ellm,g))
        b=mp.exp(-g*x)+mp.exp(-g*(p-x)/2)
        for i,v in enumerate((par,sib,own,ch)): m[i]=max(m[i],v/b)
    return [mp.nstr(v,4) for v in m]
for G in (5,8,12): print("G=",G," sup |term|/(e^{-g x}+e^{-g(p-x)/2}) for parent, sibling, own bracket, children:",tst(G,40 if G<10 else 60,2500))
