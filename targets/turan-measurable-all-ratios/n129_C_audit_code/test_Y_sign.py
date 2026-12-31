# Curated by Paata Ivanisvili
# Hostile audit of N129-C: independent test of Lemma 6.3 / Proposition M. For random lists with gaps <= h, L=1 and random
# real \hat t in [0,1] the number Y(x;x*,s) is computed from determinants (100 digits); printed: smallest value of
# cos(arg(Y*sign)) (Lemma 6.3 claims >0 for h<=2.19), and the largest |log(Y/Y_0)| divided by the bound -2 log cos(h/2).
import mpmath as mp, random, sys, time
mp.mp.dps=100
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def func(lam,T):            # coefficients of the function in the span vanishing on T (n-1 points, simple)
    n=len(lam); A=mp.matrix(n-1,n)
    for i,t in enumerate(T):
        for j,l in enumerate(lam): A[i,j]=mp.expj(l*t)
    # solve with the coefficient of largest pivot: append a normalisation row
    best=None
    for j0 in range(n):
        B=mp.matrix(n-1,n-1); b=mp.matrix(n-1,1)
        cols=[j for j in range(n) if j!=j0]
        for i in range(n-1):
            for k,j in enumerate(cols): B[i,k]=A[i,j]
            b[i]=-A[i,j0]
        try: c=mp.lu_solve(B,b)
        except ZeroDivisionError: continue
        out=[mp.mpc(0)]*n; out[j0]=mp.mpc(1)
        for k,j in enumerate(cols): out[j]=c[k]
        return out
def ev(lam,c,z,d=0): return mp.fsum(cj*(1j*l)**d*mp.expj(l*z) for cj,l in zip(c,lam))
CPLX=False
def test(h,n,mode):
    if mode==0: gaps=[h*random.random() for _ in range(n-1)]
    elif mode==1: gaps=[h if random.random()<.5 else h*mp.mpf(10)**(-random.randint(1,4)) for _ in range(n-1)]
    else: gaps=[h]*(n-1)
    lam=[mp.mpf(0)]
    for g in gaps: lam.append(lam[-1]+g)
    m=mp.fsum(lam)/n; lam=[l-m for l in lam]
    r=random.random
    if r()<.5: that=[mp.mpf(r()) for _ in range(n-2)]
    else:
        c0=r(); that=[mp.mpf(min(1,max(0,c0+random.gauss(0,.05)))) for _ in range(n-2)]
    if len(set(that))<n-2: return None
    a=mp.mpf(r()*.999); q1=func(lam,that+[a]); b=mp.mpf(r()); q2=func(lam,that+[b])
    pts=sorted(mp.mpf(r()) if r()<.6 else mp.mpf(random.choice([0,1]))+random.choice([0,0,1e-3])*0 for _ in range(3))
    if min(pts[1]-pts[0],pts[2]-pts[1])<1e-6: return None
    if CPLX: that=[mp.mpc(mp.mpf(1)/2+(r()-.5)*.999*mp.pi/h, random.gauss(0,.5)) for _ in range(n-2)]; q1=func(lam,that+[a]); q2=func(lam,that+[b])
    if min(abs(p_-q_) for p_ in pts for q_ in that)<1e-12: return None   # coincidence: 0/0 in this program
    out=[]
    for case in (0,1):
        xs,s,x=(pts[0],pts[1],pts[2]) if case==0 else (pts[0],pts[2],pts[1])
        Q=lambda z:(ev(lam,q1,z),ev(lam,q2,z))
        u,v=Q(s); up,vp=ev(lam,q1,s,1),ev(lam,q2,s,1)
        W=up*v-u*vp                        # w'(s)=W/v^2
        def term(z):
            U,V=Q(z); return W*V/(v*(U*v-u*V))   # w'(s)/(w(z)-w(s))
        try: Y=term(x)-term(xs)
        except ZeroDivisionError: return None
        psi=lambda z:mp.tan(h*(z-mp.mpf(1)/2)/2)
        psp=(h/2)*(1+psi(s)**2); Y0=psp*(1/(psi(x)-psi(s))-1/(psi(xs)-psi(s)))
        R=Y/Y0; out.append((mp.re(R)/abs(R),abs(mp.log(R))/(-2*mp.log(mp.cos(h/2))) if h<3.14 else mp.mpf(0)))
    return out
if __name__=="__main__":
    T=float(sys.argv[2]) if len(sys.argv)>2 else 60
    for CPLX in (False,True):
        for h in (mp.mpf('2.19'),mp.mpf('3.13'),mp.mpf('4'),mp.mpf('5')):
            t0=time.time(); worst=mp.mpf(2); wl=mp.mpf(0); cnt=0
            while time.time()-t0<T:
                n=random.randint(3,8); o=test(h,n,random.randint(0,2))
                if o is None: continue
                for c,l in o:
                    cnt+=1; worst=min(worst,c); wl=max(wl,l)
            print("complex t^" if CPLX else "real t^   ","h=",mp.nstr(h,4)," cases",cnt," min cos(arg(Y/Y0)) =",mp.nstr(worst,6)," max |log(Y/Y0)|/bound =",mp.nstr(wl,4),flush=True)
