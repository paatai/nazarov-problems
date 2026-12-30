# Curated by Paata Ivanisvili
# Issue 1: for an arc with a corner both unit normals satisfy Lemma 3.1(b) as printed, but (e) fails for the normal that points into the angle.
# Gamma=[0,1] u [0,i]; exact exterior map f(w)=C(w-1)^(1+s)(w+1)^(1-s)/w with s=1/2 (corner outside at w=1, inside at w=-1), rotated so that the sides are the axes.
from mpmath import mp,mpf,mpc,log,fabs,expj,pi,exp,sqrt
mp.dps=40; s=mpf(1)/2; C=1/((2*sqrt((1+s)/2))**(1+s)*(2*sqrt((1-s)/2))**(1-s))
tip=[C*exp((1+s)*log(w-1)+(1-s)*log(w+1))/w for w in (expj(mp.acos(-s))*(1+mpf(10)**-30),expj(-mp.acos(-s))*(1+mpf(10)**-30))]
print('images of the tips:',[mp.nstr(t,8) for t in tip])
rot=1/tip[1] if mp.im(tip[0]/tip[1])>0 else 1/tip[0]  # the first side on the positive real axis, the second on the positive imaginary axis
F=lambda w:rot*C*exp((1+s)*log(w-1)+(1-s)*log(w+1))/w
def g(q,starts,p):
    best=None
    for w in starts:
        try: r=p+mp.findroot(lambda z:(F(p+(w-p)*z)-q)/q,(mpf(1),mpf('1.01')),tol=1e-40,maxsteps=100)*(w-p)
        except Exception: continue
        if fabs(F(r)-q)<fabs(q)*mpf(10)**-15 and fabs(r)>=1-mpf(10)**-25: best=log(fabs(r)); break
    return best
c0=mpf(1)/16; ev=(1+1j)/sqrt(mpf(2)); print(' rho      g(y+c0 rho nu), nu=i (into the angle)   g(y+c0 rho nu), nu=-i    g(v-rho e_v)   ratio for nu=i   ratio for nu=-i')
prev=None
for k in range(1,8):
    r=mpf(10)**-k
    a_in=[-1-(r*t)**(1/(1-s))*expj(f)*u for t in(1,mpf(1)/2,2) for u in (mpf('.1'),mpf('.3'),1,3) for f in [mpf(j)/4 for j in range(-6,7)]]
    a_out=[1+(r*t)**(1/(1+s))*expj(f) for t in (1,mpf(1)/2,2,4) for f in [mpf(j)/4 for j in range(-6,7)]]
    A=g(r+1j*c0*r,a_in,-1);B=g(r-1j*c0*r,a_out,1);D=g(-r*ev,a_out,1)
    print(' 1e-%d'%k,*[mp.nstr(v,6) if v is not None else 'none' for v in (A,B,D)],mp.nstr(A/D,6) if A and D else '-',mp.nstr(B/D,6) if B and D else '-', 'decay exponent of the first ratio: %s'%(mp.nstr(-mp.log10(A/D/prev),5) if prev and A and D else '-')); prev=A/D if A and D else None
