"""Curated by Paata Ivanisvili.
Hostile test of the claim v_t >= c' in Lemma 1.4(a) for isotropic monochromatic waves, m = 2 and 3 (support of the spectral measure = sphere, the most
degenerate case allowed by (A)):  v_t = Var[F(0) | F^t(u)-F(0), grad F(0), grad F^t(u)],  0 <= t <= 1, 0 < |u| <= 1.  60 digits."""
from mpmath import mp, mpf, besselj, sin, cos, matrix, lu_solve
mp.dps=80
def K(m,r):
    if m==2: J0,J1=besselj(0,r),besselj(1,r); return J0,-J1,-J0+J1/r,-J1/r            # K, K_1, K_11, K_22 at (r,0)
    s,c=sin(r),cos(r); k=s/r; k1=c/r-s/r**2; return k,k1,-s/r-2*c/r**2+2*s/r**3,k1/r
def v(m,t,r):
    k,k1,k11,k22=K(m,r); g=mpf(1)/m      # Var d_iF = 1/m
    # vector: X = (F^t(u)-F(0), d_iF(0), d_iF^t(u));  only i=1 is correlated with F(0) and F(u); i>=2 pairs decouple from F-values
    C=matrix(3,3); C[0,0]=2-2*t*k; C[1,1]=g; C[2,2]=g
    C[0,1]=C[1,0]=-t*k1             # E d_1F(0) F^t(u) = -t K_1(u),  E d_1F(0) F(0)=0
    C[0,2]=C[2,0]=-t*k1             # E F^t(u) d_1F^t(u)=0,  -E F(0) d_1F^t(u) = -t K_1(u)
    C[1,2]=C[2,1]=-t*k11
    b=matrix([t*k-1,0,t*k1]); x=lu_solve(C,b); return 1-sum(b[i]*x[i] for i in range(3))
for m in (2,3):
    best=(10,)
    for a in range(0,31):
        r=mpf(10)**(-mpf(a)/6)
        for e in list(range(0,121)):
            t=1-mpf(10)**(-mpf(e)/4) if e<120 else mpf(1)
            best=min(best,(v(m,t,r),t,r))
    print("m=%d: min of v_t over 10^-5<=|u|<=1, 10^-30<=1-t<=1 (and t=1): %s at 1-t=%s, |u|=%s"%(m,mp.nstr(best[0],8),mp.nstr(1-best[1],3),mp.nstr(best[2],3)),flush=True)
