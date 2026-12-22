# Curated by Paata Ivanisvili
# Hostile audit A4: (I) exact test of Theorem 1 (constant and multipliers) with real exponents: the family V L_0(kappa) of [I] is mapped to itself,
#  b_l of V L_0(kappa) = pi^(d/2-1) tau Gamma(De-H)/Gamma(H-1) Im( conj(G_0) G_H ), H=(kappa+1)/2, De=d/2+1, vertex constant 2(kappa-1).
#  Theorem 1 demands  pi^d 2^(2s) |Gamma((l+s+i tau)/2)/Gamma((l+kappa+i tau)/2)|^2 b_l^(kappa) = C b_l^(s) with C*2(s-1) = 2(kappa-1) a^2.
# (II) size of D near degenerate triangles: sup |D|/(M^(-s-1) m^(1-s)) for m/M -> 0, shortest side opposite to the vertex / at the vertex.
# Numerical evidence only.
import sys, random
import aud2_vertex_sum as A
from mpmath import mp, mpf, mpc, gamma, pi, sin, cos, sqrt, log
import gmpy2; from gmpy2 import mpfr
mp.dps = 40
def b0fam(k,d,l,t):
    H = (mpf(k)+1)/2; De = mpf(d)/2+1; x = mpf(l-1)/2; e = mpf(t)/2; i = mpc(0,1)
    G = lambda u: gamma(x+u+i*e)/gamma(x+De-u-i*e)
    return pi**(mpf(d)/2-1)*t*gamma(De-H)/gamma(H-1)*(G(0).conjugate()*G(H)).imag
print('(I) largest relative error of  g_l^2 b_l^(kappa) = C b_l^(s)  over 400 random (kappa,d,l,tau), 1 < kappa < d-1 real:')
random.seed(5); worst = mpf(0)
for _ in range(400):
    d = random.randint(3,40); k = mpf(random.uniform(1.02,d-1.02)); s = d-k; l = random.randint(0,30); t = mpf(random.uniform(.01,25))
    a = pi**(mpf(d)/2)*2**s*gamma((s+1)/2)/gamma((k+1)/2); C = (k-1)*a*a/(s-1)
    L = pi**d*4**s*abs(gamma((l+s+mpc(0,1)*t)/2)/gamma((l+k+mpc(0,1)*t)/2))**2*b0fam(k,d,l,t); R = C*b0fam(s,d,l,t)
    worst = max(worst, abs(L-R)/abs(R))
print('    ', mp.nstr(worst,3)); sys.stdout.flush()
F,Gt = A.load(); gmpy2.get_context().precision = 260
print('(II) sup over 12 directions of |D| M^(s+1) m^(s-1) (normalized by c_D)')
def Dval(beta,H,d,P,Q,R): 
    v,l = A.D_values(beta,H,d,[(P,Q,R)],tol=mpfr(10)**-14,lmax=30000); return v[0]
for (name,beta,H,d) in (('order 5',F[5],3,7),('order 5',F[5],3,10),('order 13',F[13],7,15)):
    k = 2*H-1; s = d-k; a = pi**(mpf(d)/2)*2**s*gamma((mpf(s)+1)/2)/gamma((mpf(k)+1)/2); cD = mpfr(str(2*(k-1)*a*a))
    for side in (('at the vertex','opposite') if H == 3 else ('at the vertex',)):
        row = []
        for mu in ((.3,.1,.03,.01,.001) if side[0]=='a' else (.3,.1,.03)):
            best = 0
            for n in range(12 if H == 3 else 5):
                th = pi*(n+.37)/(12 if H == 3 else 5); m2 = mpf(mu)**2; c2 = 1+m2-2*mu*cos(th)
                P,Q,R = (m2,1,c2) if side[0]=='a' else (c2,1,m2)
                M = sqrt(max(P,Q,R)); m = sqrt(min(P,Q,R))
                if side[0]=='o' and abs(log(c2))/2 < .15*mu: continue
                v = abs(Dval(beta,H,d,*(mpfr(mp.nstr(z,38)) for z in (P,Q,R)))/cD)*mpfr(mp.nstr(M,38))**(s+1)*mpfr(mp.nstr(m,38))**(s-1)
                best = max(best,float(v))
            row.append(f'm/M~{mu}: {best:.3g}')
        print(f'    {name}, kappa={k}, d={d}, s={s}; shortest side {side}: '+';  '.join(row),flush=True)
