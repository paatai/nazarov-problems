# Curated by Paata Ivanisvili
"""Checks of constants and inequalities in "Uniform quasipolynomial-time trace reconstruction" (confirmations only; the report does not rest on them).
1 Cauchy matching, Lemma 3.2 (brute force against the formula).  2 frequency lemma 3.3 and the loss 7.98 of one multiscale step.
3 quadratic form (3.23) of the bent contour.  4 Lemma 4.1.  5 scale schedule (4.3)-(4.5) with the constants of the text.
6 final comparison of (4.22) without a logarithm."""
import numpy as np, math, mpmath as mp
at,pi=math.atan,math.pi; rng=np.random.default_rng(3); rho=1/2.002
M=lambda r:1-4/pi*at(math.exp(-pi/r)); w=lambda v:1/(pi*(1+v*v)); gr=np.linspace(.05,2,60)
print('1. 2mu_r at r=2:',M(2.),'nonincreasing in r:',all(M(a)>=M(b) for a,b in zip(gr[:-1],gr[1:])))
for r in (.3,1.,2.):
    V=(np.arange(4000)+.5)/4000*r-r/2; J=np.arange(-4000,4001); W=w(V[:,None]+J*r); c=4000
    def edges(P):
        s=np.zeros_like(P); acc=np.zeros(P.shape[0])
        for j in range(P.shape[1]-1,-1,-1): acc=P[:,j]-acc; s[:,j]=acc
        return s
    ep,en=edges(W[:,c+1:]),edges(W[:,:c][:,::-1]); R=W[:,c]-ep[:,0]-en[:,0]
    print(f'   r={r}: smallest edge weight {min(ep.min(),en.min()):.1e}, smallest residual {R.min():.1e}, covered mass {1-R.mean()*r:.6f} (formula {M(r):.6f})')
m=lambda L,om:(at(L-om)+at(L+om))/pi
print('2. mass of [-2,2] at |omega|=2.003:',m(2,2.003),'; 1.001/0.418 =',1.001/.418,'; 2*1.001/0.733 =',2*1.001/.733,'; tail outside [-400,400]:',1-(at(400-2.003)+at(400+2.003))/pi)
print('   2*2.75+2.44 =',2*2.75+2.44,'< 7.98-0.005-0.01 ; log2(7.98)+0.001 =',math.log2(7.98)+.001)
d0=1-4*rho**2; c1=d0/2; C4=3+(4+rho)**2*(1+8*rho**2/d0); viol=0; mx=-9
for _ in range(200000):
    mm=rng.integers(1,5); b=10**rng.uniform(-3,0); u=rng.normal(size=mm)*10**rng.uniform(-3,2)
    if rng.random()<.5: u=np.full(mm,u[0])
    Om=u.sum()+rng.uniform(-b,b); lhs=(mm-1)*b*b+(mm*b+rho*abs(Om))**2; r=(1-c1)*(u@u)+C4*b*b; viol+=lhs>r*(1+1e-12); mx=max(mx,lhs/r)
print(f'3. (3.23): delta0={d0:.6f}, violations {viol}, largest ratio {mx:.6f}')
best=9
for _ in range(300000):
    N=int(10**rng.uniform(0,4)); g=10**rng.uniform(-6,0); k=min(N,rng.integers(1,30)); mult=rng.integers(1,max(2,N//k+1),k) if N>k else np.ones(k)
    th=rng.choice([-1,1],k)*10**rng.uniform(-6,.8,k); th=np.abs(th) if rng.random()<.5 else th
    a=g*np.minimum(abs(th),N*th**2); T=(mult*a).sum(); psi=(mult*th).sum()
    if mult.sum()>N or T<=0 or T>700: continue
    den=(1-math.exp(-T))**2+4*math.exp(-T)*math.sin(psi/2)**2
    if den>0: best=min(best,-math.expm1(-2*T)/den/g)
print('4. Lemma 4.1 in the extremal case a=gamma*min(|theta|,N theta^2): smallest Re((1+z)/(1-z))/gamma =',best)
al=mp.mpf('.001'); Js=3000; H=Js+3; eta=min(.25,1/math.e,math.exp(-(H+2)*math.log(4)/Js))*.5; cst=0
for logn in (math.log(2),1.,5.,50.,1e3,1e6,1e12):
    for lq in (0.,.1,.7,3.,30.,1e9):
        lqs=min(lq,logn); Q=1+lqs; Y=1+logn/Q; h=math.ceil(math.log2(Y)-1e-15)+H; lD=mp.mpf(h*math.log(4)); lth=mp.mpf(math.log(eta)-lqs)-al*mp.log(Y); lS=mp.log(4); A0=Q+math.log(Y); two=mp.mpf(1)
        for j in range(1,h+1):
            new=lth+lS+min(mp.mpf(0),lD+lS); assert new<=min(0,mp.log(eta)+lS)+mp.mpf(10)**-9; lS=new; two*=2; cst=max(cst,float(max(0,-lS)/A0/two))
            if j==Js: assert lD+lS<=1e-9
        assert lS<=-logn+1e-6
print('5. schedule with alpha=0.001, J*=3000: S_j<=min(1,eta S_{j-1}), t_{J*}<=1, S_h<=1/n in 42 cases; largest C in log(1/S_j)<=C 2^j A_0:',cst)
t=math.log2(7.98); ra=rb=rc=0
for i in range(1201):
    ln=math.exp(math.log(math.log(2))+i*(math.log(1e15)-math.log(math.log(2)))/1200)
    for k in range(121):
        lq=0. if k==0 else 1e-6*1e21**(k/120); lqs=min(lq,ln); Q=1+lqs; Y=1+ln/Q; p=max(1-math.exp(-lq),1e-12); lY=math.log(Y); D=ln*Y*Y
        ra=max(ra,Y**(t+.001)*(Q+lY)/D); rb=max(rb,Y**2.001*(Q+lY)/D); rc=max(rc,(ln+math.log(1/p))*p/ln)
kap=3-t-.001; print(f'6. terms of (4.22) divided by (log n)Y^2/p, n up to exp(1e15), all q: (1+R)E_h {ra:.2f} (<= (2+1/log 2)(1+1/(e*kappa)) = {(2+1/math.log(2))*(1+1/(math.e*kap)):.1f}), (1+R)4^hA_0 {rb:.3f}, k log(n/p) {rc:.3f}')
