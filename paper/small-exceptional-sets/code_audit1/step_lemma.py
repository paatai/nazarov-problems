# Curated by Paata Ivanisvili
# Direct test of all inequalities in the proof of Lemma 4.1 for random admissible parameters (log scale, exact constants of Section 2.5).
from mpmath import mp, mpf, log, sqrt, exp
import random
mp.dps=50; random.seed(2)
bad={}; cnt=0; types={'l=-1':0,'0<=l<j':0,'l=j':0}
def chk(name,c):
    if not c: bad[name]=bad.get(name,0)+1
one=1+mpf(10)**-40
for it in range(60000):
    A=random.choice([mpf(2),mpf(316),mpf(10)**5]); be=mpf(random.choice(['0.9999','0.5','0.1','0.01','1e-4','1e-9']))
    C0=log(2*A);C1=log(32*A);C2=C1+2;C3=C1+C2+1;Cs=2*sqrt(2*log(2*A)+4)
    r=be**2/(8*Cs**2);kap=be/(256*C2);H=mpf(2)**18/kap**2;Q=128/kap;G=max(4*C0,2*log(2/kap));D=288*C1*(1+G)/be
    K=8*C3**2*H*D/r*(C1+2+log(32/kap))**2; Cb=mpf(2)**15*(C3+16)*H*D*Q**2; th=1/(16*Cb)
    n=mpf(random.choice([1,2,5,30,10**3,10**6,10**12,10**40])); j=random.choice([0,1,2,3,7,20,60,140])
    lo=max(mpf(1),n/(mpf(2)**j*D)); hi=C2*n
    if lo>hi: continue
    u=random.choice([0,1,random.random()]); M=lo*(hi/lo)**u
    w=K*n*Q**j
    Xlo=mpf(3)/4*kap*M; Xhi=C1*n+kap*M
    v=random.choice([0,1,random.random(),random.random()]); X=Xlo*(Xhi/Xlo)**v
    # l
    l=-1
    for i in range(j+1):
        if mpf(2)**i*8*D*M<=X: l=i
    types['l=-1' if l<0 else ('l=j' if l==j else '0<=l<j')]+=1; cnt+=1
    W=Q**(1-l)*w; dist=H*X**2/(M*w)            # upper bound (4.3) for |t-s|
    chk('X<=C3 n',X<=C3*n*one); chk('(4.5)a',X<=mpf(2)**j*C3*D*M*one); chk('(4.5)b',dist<=mpf(2)**(-j)*r/8*one)
    chk('(4.6)',X<=mpf(2)**l*(C3+16)*D*M*one)
    a=X/2; h=sqrt(M*w/H); T=C3*n; a0=log(mpf(4)) if l>=0 else mpf(0)
    if l>=0:
        # (4.8): (l+1) e^{ell + 2^l D M} <= e^{ell + X - kM - 3X/4}
        chk('(4.8)',log(mpf(l+1))+mpf(2)**l*D*M<=X-kap*M-mpf(3)/4*X+mpf(10)**-30)
        chk('1/2',exp(-mpf(3)/4*X)<=mpf(1)/2); chk('4e^{-3X/4}<=e^{-X/2}',log(mpf(4))<=X/4)
    chk('third: log|F(s)|>=-(C2+1)n',-kap*M+X-(log(mpf(2)) if l>=0 else 0)>=-(C2+1)*n)
    R=mpf(2)**-15*min(X/W,dist)
    chk('WR',W*R<=a/8*one); chk('a0',a0<=a/16*one); chk('hR',h*sqrt(R)<=a/80*one); chk('TR',T*R<=r*a/160*one); chk('R',R<=r/40*one)
    chk('in Y-prime',dist+8*R<=mpf(2)**(-j-2)*r*one); chk('C_beta',dist+8*R<=Cb*R*one)
print('cases',cnt,types,'failures',bad)
