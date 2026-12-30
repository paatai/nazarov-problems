# Curated by Paata Ivanisvili
# all zeros at one point: phi_Lambda(y) = m! y^{-m} [Lambda] e^{i lambda y}/i^m .  Is |phi_Lambda| nonincreasing for 0 <= S y <= m (all real lists)?  first increase of |phi| in units S y/m
import mpmath as mp, random
mp.mp.dps=80; random.seed(4)
def phi(lam,y):   # series of complete homogeneous sums via power sums is unstable; use divided differences with separated nodes
    n=len(lam); s=mp.mpc(0)
    for j in range(n):
        d=mp.mpf(1)
        for k in range(n):
            if k!=j: d*=(lam[j]-lam[k])
        s+=mp.expj(lam[j]*y)/d
    return s*mp.factorial(n-1)/(1j*y)**(n-1)
w=9
for t in range(260):
    n=random.randint(2,14); m=n-1; typ=random.randint(0,3)
    if typ==0: lam=[random.random() for _ in range(n)]
    elif typ==1: lam=[random.choice([0,1])+random.gauss(0,1e-3) for _ in range(n)]
    elif typ==2: lam=[random.gauss(0,1e-3) for _ in range(n-1)]+[1.]
    else: lam=[random.choice([0,.3,1])+random.gauss(0,1e-3) for _ in range(n)]
    lam=sorted(mp.mpf(x) for x in lam); S=lam[-1]-lam[0]
    if S<.1 or min(lam[i+1]-lam[i] for i in range(n-1))<1e-7: continue
    prev=mp.mpf(1); first=None
    for i in range(1,61):
        y=mp.mpf(i)/40*m/S; v=abs(phi(lam,y))
        if v>prev*(1+mp.mpf(10)**-25): first=float(y*S/m); break
        prev=v
    if first is not None and first<w: w=first; ex=([round(float(x),3) for x in lam],first)
print("smallest S y/m with an increase of |phi| (tested up to 1.5):",w,ex if w<9 else "")
