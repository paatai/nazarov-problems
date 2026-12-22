# Curated by Paata Ivanisvili
# Hostile audit A4, Theorem 1: the kernel D of order s = d-kap is computed from its multipliers ALONE and its vertex sum is compared
# with c_D p_s, c_D = c_B a^2, a = pi^(d/2) 2^s Gamma((s+1)/2)/Gamma((kap+1)/2), c_B = 2(kap-1)  (absolute constant, no fit).
# Own method: for odd kap = 2H-1 all Gamma functions in b^D_l cancel up to integer shifts, so b^D_l(tau) is a RATIONAL function of tau;
# its cosine transform is a finite sum of residues, and the sum over l converges geometrically.  Multiprecision (gmpy2, 500 bits).
# Numerical evidence only; no proof depends on it.
import json, sys, time, gmpy2
from gmpy2 import mpfr, mpc
from fractions import Fraction as Fr
from mpmath import mp
gmpy2.get_context().precision = 500; mp.dps = 60
A = '/agent/repos/nazarov-problems/targets/riesz-null-forms-integer/code_A/'
def load():
    F = {}
    a = json.load(open(A+'forms_alldim.json'))
    for k in a: F[int(k)] = {tuple(map(int,x.split(','))):Fr(v) for x,v in a[k]['beta'].items()}
    g = {}
    for r in json.load(open(A+'certificates_fd.json')):
        g[(int(r['s']),int(r['d']))] = {tuple(map(int,x.split(','))):Fr(v) for x,v in r['beta'].items()}
    return F,g
q = lambda f: mpfr(f.numerator)/mpfr(f.denominator)
PI = gmpy2.const_pi(); LG = lambda x: gmpy2.lgamma(mpfr(x))[0]
def cos_transform(beta, H, d, l, ts):
    """ int_R b^D_l(tau) cos(tau t) dtau / (2 pi^(d/2) pi^d 2^(2s) / (2 pi)),  t > 0, by residues in eta = tau/2 """
    x = Fr(l-1,2); De = Fr(d,2)+1; out = [mpfr(0)]*len(ts)
    for (u,v),b in beta.items():
        if u+v < 2: continue
        num, den = [], []                            # factors (al, sg) stand for al + i sg eta
        def ratio(lo, hi, base, sg):                 # Gamma(base+lo + i sg eta)/Gamma(base+hi + i sg eta)
            if hi >= lo: den.extend((base+j,sg) for j in range(lo,hi))
            else: num.extend((base+j,sg) for j in range(hi,lo))
        ratio(v,H,x,-1); ratio(u,H,x,1)
        ratio(0,H-v,x+De-H,1); ratio(0,H-u,x+De-H,-1)
        c = q(b)*gmpy2.exp(LG(q(De-u-v))-LG(u+v-1))
        for i,(al,sg) in enumerate(den):
            pole = al*sg                             # eta0 = i*pole
            if pole == 0: continue                   # cancelled by the factor tau
            # value of eta0*prod(num)/prod(other den) at eta0; factor al+i sg eta has derivative i sg
            r = mpfr(1)
            for (a2,s2) in num: r *= q(a2 - s2*pole)
            for k,(a2,s2) in enumerate(den):
                if k == i: continue
                w = a2 - s2*pole
                if w == 0: raise ZeroDivisionError('double pole')
                r /= q(w)
            # residue of eta F e^{+-2 i eta t} = i*pole*r/(i sg) e^{-2|pole|t} = pole*sg*r e^{..}
            r *= q(pole*sg)*(4*PI if pole > 0 else -4*PI)*c
            for n,t in enumerate(ts): out[n] += r*gmpy2.exp(-2*q(abs(pole))*t)
    return out
def D_values(beta, H, d, tri, tol=mpfr(10)**-40, lmax=4000):
    kap = 2*H-1; s = d-kap; lam = mpfr(d)/2-1
    P,Q,R = zip(*tri); ts = [abs(gmpy2.log(p/r))/2 for p,r in zip(P,Q)]
    cs = [(p+r-z)/(2*gmpy2.sqrt(p*r)) for p,r,z in tri]
    S = 2*gmpy2.exp(mpfr(d)/2*gmpy2.log(PI)-LG(mpfr(d)/2))          # |S^(d-1)|
    pm,pc = [mpfr(0)]*len(tri),[mpfr(1)]*len(tri); tot = [mpfr(0)]*len(tri); small = 0
    for l in range(lmax):
        N = mpfr(1) if l == 0 else mpfr(2*l+d-2)/(d-2)*gmpy2.exp(LG(l+d-2)-LG(l+1)-LG(d-2))
        bt = cos_transform(beta,H,d,l,ts); inc = [N/S*b for b in bt]
        tot = [a+i*c for a,i,c in zip(tot,inc,pc)]
        if l > 3*d and all(abs(i) < tol*max(abs(a) for a in tot) for i in inc): small += 1
        if small > 5: break
        pm,pc = pc,[((2*l+d-2)*c*y-l*z)/(l+d-2) for c,y,z in zip(cs,pc,pm)]
    norm = 2*gmpy2.exp(mpfr(d)*mpfr(3)/2*gmpy2.log(PI)+2*s*gmpy2.log(mpfr(2)))/(2*PI)
    return [norm*a*gmpy2.exp(-mpfr(s)/2*gmpy2.log(p*r)) for a,p,r in zip(tot,P,Q)], l
def p_s(s,P,Q,R):
    h = lambda x: gmpy2.exp(-mpfr(s+1)/2*gmpy2.log(x))
    return ((P+Q-R)*h(P*Q)+(P+R-Q)*h(P*R)+(Q+R-P)*h(Q*R))/2
def run(name, beta, H, d, sides):
    kap = 2*H-1; s = d-kap; t0 = time.time()
    a = gmpy2.exp(mpfr(d)/2*gmpy2.log(PI)+s*gmpy2.log(mpfr(2))+LG(mpfr(s+1)/2)-LG(mpfr(kap+1)/2)); cD = 2*(kap-1)*a*a
    tri = []
    for A_,B_,C_ in sides:
        P,Q,R = (mpfr(str(z))**2 for z in (A_,B_,C_)); tri += [(P,Q,R),(P,R,Q),(Q,R,P)]
    V,l = D_values(beta,H,d,tri)
    print(f'{name}: kappa={kap}, d={d}  ->  order s={s}, codimension {d-s}   (l up to {l}, {time.time()-t0:.0f} s)')
    for n,sd in enumerate(sides):
        v = V[3*n:3*n+3]; P,Q,R = tri[3*n]; e = sum(v)/(cD*p_s(s,P,Q,R))-1
        print('    sides',sd,' values/(c_D p_s):',' '.join('%+.6f'%float(z/(cD*p_s(s,P,Q,R))) for z in v),'  sum/(c_D p_s) - 1 = %.1e'%float(e),flush=True)
if __name__ == '__main__':
    F,G = load(); sides = [(1,1.4,1.9),(1,.7,.45),(1,1.55,2.5),(1.3,.8,.55)]
    L0 = lambda H: {(H,0):Fr(1),(1,0):Fr(-1)}
    run('kernel V L_0 of [I]',L0(3),3,7,sides); run('kernel V L_0 of [I]',L0(4),4,11,sides)
    run('form of order 5',F[5],3,7,sides)
    for d in (15,19,27,41): run('form of order 13',F[13],7,d,sides)
    for (k,d) in ((15,56),(21,53),(27,53)): run('Table 2, dual pair',G[(k,d)],(k+1)//2,d,sides[:3])
    run('form of order 13',F[13],7,57,sides[:3])
