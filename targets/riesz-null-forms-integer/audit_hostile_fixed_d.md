Curated by Paata Ivanisvili

# N045/N050, three-point forms in a fixed dimension (constructor P1, 17 forms; all integers n for d <= 64, all real s for d <= 62): hostile audit

Target: `n045_P2_audit_version/constructor_P1_fixed_d.md` (md5 da94ff1fd7c764ed248aecbb43e45858), certificates and verifier in `code_P1/fixed_d`. Started 30 December 2026, 20:12 PST.
Role: hostile auditor (computer-assisted text). No blind report was read. Verdict words: VALID / VALID WITH FIXES / INVALID.

## Verdicts

**Overall: VALID** (computer-assisted; given [A], [A4] and the order 15 result [P]). Theorem 1, Theorem 2 and Corollary 3 hold as stated. No gap in the passage from 17 pairs to all pairs, none in the parameter region of the verifier. Five cosmetic additions.

| claim | verdict |
|---|---|
| Lemma 3 (bounds, half-integer H, each k) | VALID |
| Lemma 4 (dual kernels, even and odd orders) | VALID |
| Lemma 5 (multipliers in dimension d), (3.5) | VALID; confirmed by direct integration of two of the kernels |
| Lemma 6 | VALID |
| verify_fd.py | sound (read line by line): it checks exactly the hypotheses of Lemma 6 for all l >= 0, eta >= 0 |
| Proposition 7 (17 forms) | VALID: verifier run by me for ALL 17 forms; own rigorous program for (32,64), (27,65) and partly (16,300) |
| Theorem 1 | VALID |
| Theorem 2 (i), (ii), (iii): passage from Table 1 to all pairs | VALID, every step is used in the right direction |
| Corollary 3 | VALID, given [A], Theorem 2 |

## Log of the audit (step - what I checked - result)

### Step 1. From Table 1 to all pairs (attack point 1): Theorems 1, 2

Used results of [A]: Theorem 3(i) (Lemma 3.1): (A3)_{d'} implies (A3)_d for s < d < d' with the SAME kernel; Theorem 3(ii): (s',d') positive, 1 <= j <= d'-d, j real, s'-j > 1 imply (s'-j,d) positive; [A4], Theorem 8(a): duality from the larger to the smaller order.
* *Direction.* The certificates are in the LARGEST dimension d_1(m), and all passages go down in d: correct direction (charges on R^d are charges on R^{d_1}). No step goes up in d.
* *Theorem 2(i).* d <= d_1(m): B satisfies (A3)_d. For n = m finished; for n = d-m > m Lemma 4 is applied in dimension d (not d_1) with j = d-2m >= 1, which is an integer: correct. For d <= 64 and m >= 16: m <= 32 and d_1(m) >= 64 for all 17 columns (smallest value 64): correct. m <= 15: [P].
* *Theorem 2(iii).* First case: j = m-s >= 1, and d-s <= d_1-m is j <= d_1-d. Second case: start (d_1-m,d_1), j = d_1-m-s >= 1, and d-s <= m is j <= d_1-d. s'-j = s > 1. Correct.
* *Theorem 2(ii).* 15 < s < d-15 <= 47, s not an integer: m' = [s]+2 in {17,...,48}, j = m'-s in (1,2), j <= 2 <= 64-d for d <= 62; (m',64) is positive by (i). So no gap between the integers: every non-integer s in (n,n+1) is reached from n+2, never from n+1 (there j < 1, for which Theorem 3(ii) says nothing). This is why d <= 62 and not 63, 64. Correct. The cases s <= 15 or d-s <= 15 use [P] for real s.
* *Theorem 1.* 2m <= d_1(m) in all columns; for m = 32 both pairs coincide. Correct.
**The passage is VALID** (given [A], [A4], [P], Lemma 4 and Proposition 7).

### Step 2. Lemmas 3 to 6 and (3.5)

* *Lemma 3.* Proof of [P], Lemma 3 repeated for H in (1/2)Z, H > 1, and every k. R small: (D/(PQ))^ke(u,v) is in (P-Q)T_(1-u-v+k), contained in (P-Q)T_(1-H) exactly because u+v <= H+k; V maps (P-Q)T_b into T_b. P small: modulo T'_(1-H) only u = 1/2, v = 0, or v = 1/2, or v = 0 contribute; (E1) removes P^(-H)Q^(1-H) for each k separately; C(PQ)^(-H), (PQ)^(1/2-H) and D/(PQ) are killed by V. box lowers the weight by at most 1 in both classes. Only u, v in (1/2)Z and H > 1 are used. (E2) is not needed here. Correct, also for each k.
* *Lemma 4.* box p_s = ((s+1)/2)^2p_(s+2) gives (A1); (A2) is Lemma 3; I_2B_(i+1) = pi^2B_i ([A4], Lemma 6(iii)) uses only these bounds and s_i > 1; I_(2n)|box^nB| < oo since s > 1; then [A4], Theorem 8(a), for the kernel B^(j) of order d-s, from the larger to the smaller order: (d-s)-s = j >= 1. The parity of s plays no role. The quotient of Gamma functions has no zeros and is >= c(1+|tau|)^(d-2s). Correct.
* *Lemma 5.* D/(PQ) = -4(1-c^2) on the curve; |S^(d-2)|/|S^(d+2k-2)| = pi^(-k)((d-1)/2)_k; (3.2) recomputed from DLMF 18.18.16: (lambda)_(l-i)/((lambda+k)_(l-i+1)) = (lambda)_k/(lambda+l-i)_(k+1), (2 lambda+2k)_(l-2i)/(2 lambda)_l = (2 lambda+l)_(2k-2i)/(2 lambda)_(2k): correct. (3.3) is [A], (2.9), in dimension N = d+2k; condition u+v < N/2+1: H+k < Delta+k since s < d. Dominated convergence for theta -> 1: (P-Q)^2 <= (P^(1/2)+Q^(1/2))^2R holds also for R_theta = 2cosh t-2 theta c >= (P^(1/2)-Q^(1/2))^2, so |d_tl_k| <= C(1+R^(1-u-v)), integrable since 2(u+v-1) < N. Correct.
* *(3.5).* Shifts recomputed: numerator w+(K-i+u), denominator y-(K-k+i+u), both increments >= 0; half-integer u gives the factor gamma = g(w)g(y-1/2). Terms with u integer, v half-integer enter S_B with the opposite sign. Powers of pi for odd d: u+v integer: pi^(1/2) x rational, u+v half-integer: pi^(-1/2) x rational; so kappa = 1/pi. Correct.
* *Lemma 6.* Correct (tau eta = 2 eta^2; for l = 1 the pole of Gamma at w = -K gives b_1 >= c at tau = 0).

### Step 3. verify_fd.py read line by line (attack point 2)

* *Part 1.* V on monomials, multiplication by D/(PQ), the two exchanged arguments, 2(s-1)p_s: exact; symmetric in P, Q; (E1), (E2) for each k. This is what Lemma 3, (A1), (A2) need.
* *Part 2.* For l = 0,...,2R_1+2: Phi_l Den = BA Den+kappa(X_1 Re E+X_0 Im E/eta)+|E|^2N_2BC with exact polynomials in eta^2 (recomputed; g(w) = g(w+K+1)N conj(D_b)/Den). Taylor polynomial of degree 11 of E at the centre, Lagrange remainder for Re E and Im E separately with the 12-th coefficient on the whole interval: correct. The test "constant term > sum of the other absolute values" is done with balls and accepts only certain inequalities. First interval [0,be]: Re E even, Im E odd (exact symmetry); for l = 0,2,...,2K Den has a double zero at eta = 0, the constant term vanishes by an exact rational identity, and the coefficient of eta^2 is tested; so the limit at eta = 0 is positive for every l. The intervals cover [0,top], top^2 >= R_1^2-x_l^2 (asserted). For x_l >= R_1 nothing is left for Part 2.
* *Part 3.* z = r e^(i phi), Re z >= -1/2, r >= R_1, l = 2Re z+1 real. Denominators (lambda+l-i)_(k+1) divide prod_(|j|<=K)(lambda+l+j) > 0. Stirling: for real w' > 0 the remainder R_S has the sign of the first omitted term T_S and R_S = T_S+R_(S+1) with R_(S+1) of opposite sign, so |R_S| <= |T_S| also for a = 1/2; |w'+x| >= (|w'|+x)cos(arg w'/2); cos^2 >= h_0. The constants in (4.1) and in the program (2+2^(1-2S) instead of 2-2^(1-2S)) are correct. Discs: r cos(phi)-0.45r >= 0.466r for sin(phi) < 0.4: correct, 1/0.45 < 5/2. |gamma|^2 = r^2|A_1(1/z)A_2(1/z)+...|^2 because |g(y-1/2)| = |g(z+Delta+K-1/2)|: correct. All error terms have eps-exponents >= J-1 >= W, so error/eps^W <= err R_1^W, and in chart 2 error/c^W <= err R_1^W mu^W: correct.
  *No gap between the cases:* c >= -eps/2 (from Re z >= -1/2); c <= 30 eps is chart 1, c >= 30 eps is chart 2 (mu <= 1/30, c <= 1); eps = 0 is included in both, c = 1 (eta = 0) too; rectangles are skipped only if mu c > 1/R_1 on all of them. Part 2 is closed at |z| = R_1.
  Positivity of F/eps^W, F/c^W on compact rectangles gives Phi_l(eta) >= c_l eta^(-N): the hypothesis of Lemma 6 at infinity.
* The assertions are active only if python is not started with -O (cosmetic).
**No error found in the program.**

### Step 4. Own programs

* *Exact part, all 17 forms* (`vertex.py`): file names agree with s and d in the files; structure u > v >= 0, u+v <= H+k; (E0) and the symmetry of B in exact rational arithmetic at 4 random points P = p^2, Q = q^2, R = r^2 with 6-digit rational p, q, r (identity of Laurent polynomials in p, q, r of bounded degree, so an accidental zero is practically impossible); (E1), (E2) exact: all correct.
* *Stirling constants* (`stirling.py`): own coefficients from Bernoulli polynomials, log(g(z+c)/z^(1/2)) = sum (-1)^(n+1)[B_(n+1)(c+1/2)-B_(n+1)(c)]/(n(n+1))z^(-n); for (32,64), (16,300), (28,65) at 150 points with |z| >= R_1, Re z >= -1/2: the true error of the expansion of gamma is at most 0.0085 of the bound Eg0 printed by the verifier, and at most 10^(-13) of Eg1. The bounds are correct.
* *Signs in the outer region, all 17 forms* (`far.py`): b^_l(tau) evaluated directly from (3.1) with Gamma functions (own code, 900 bits, relative cancellation down to 10^(-39)) at 250 random points with R_1 <= |z| <= 10^5R_1 in all directions (also phi near 0 and near pi/2) and at 90 to 114 special points (l = 0,...,2K+2, 50, 2R_1-1,...,2R_1+2, 5R_1; eta from 10^(-6) to 10^8): all positive, none undecided.

### Step 5. The given verifier

Run by me with one process: (32,64) (K = 5, J = 50, even order), (16,300) (K = 3, largest d), (28,65) (K = 4, odd d): "ALL CHECKS PASSED" for each; numbers of rectangles and intervals identical with `ver_*.txt` (107455, 213638, 100272 intervals); 6.9, 6.3, 4.9 minutes on one core. The other 14 forms: run by me as well (R_1 and J as in `run_all.sh`): all passed. So all 17 forms are verified on my machine; the output lines of all 17 runs are identical with `ver_*.txt` (times removed), 1661172 intervals in total, and the numbers of intervals agree with the table in Section 4.
* *Own rigorous check in the inner region* (`own.py`): b^_l(tau)/(2 pi^(d/2)tau) times |z+3/2|^(2(Delta-H)) as a power series in eta directly from (3.1), Gamma functions and their recurrence in ball arithmetic (no polynomials p_u, q_u, no factor gamma, no Den); Taylor polynomial of degree 9 with the Lagrange remainder of the whole function; adaptive intervals. Form (32,64), all l = 0,...,121, eta >= 1/8, |z| <= 60: **positive, proved** (6421 intervals, 702 s). Form (27,65) (odd order, odd dimension), the same range: **positive, proved** (6345 intervals, 323 s).
* *Direct integration of the kernel* (`quad3.py`): b^_l(tau) = int int B(e^t,e^(-t),2cosh t-2c)P_l(c)e^(-i.tau.t)d sigma dt computed from B = VL itself in dimension d (own code, no Gamma functions; Gauss-Legendre in t on [0,45], trapezoidal rule in the angle, 420 bits) for the actual form (32,64): (l,tau) = (0,3), (1,1/2), (4,7), (9,2): 8.82326699661e-21, 5.48601630760e-19, 3.38631693794e-25, 5.90006226920e-28; relative difference to (3.1) at most 3.2*10^(-17). So (3.1), (3.2), the connection coefficients and the passage to dimension d+2k are confirmed end to end. (With a shorter t-interval the small l fail, because B decays only like e^(-|t|); this is no defect of the text.)
  The same for (27,65): (0,3), (1,1/2), (4,7), (9,2): 6.07878929963e-20, 2.98688115901e-20, 1.62448837905e-25, 4.72124648804e-28; relative difference at most 6.2*10^(-18). So the powers of pi for odd d are right, too.

### Step 6. Further own tests

* *Long lines.* `own.py` (rigorous) for (32,64) and (27,65), l = 0,1,2,3,4,6,8,10,15,31,63,127,200,255,400,511,700,799, 1/8 <= eta, |z| <= 400 = R_1: positive, proved (1737 and 1801 intervals).
* *Ends eta -> 0* (`zero.py`, all 17 forms, l = 0,...,2K+3, 40, 81): b^_l/(tau eta) (for odd l <= 2K+1: b^_l itself, because of the pole of Gamma(w)) at eta = 10^(-4) and 10^(-8): positive, and equal up to 7*10^(-5). So the limits exist and are positive also for l = 0,2,...,2K, where poles cancel by (E2).
* *Direction of the passage in d, with a control* (`dims.py`: the SAME coefficients beta in (3.1) for other d, 220 random points (l,eta) each): (32,64): d = 33, 40, 52, 63, 64: all positive; d = 66, 72, 90: 16, 24, 34 negative values. (27,65): d = 28, 40, 54, 64, 65 positive; d = 68, 80, 120: 11, 27, 45 negative. (16,300): d = 17, 31, 32, 64, 150, 299, 300 positive; d = 600, 3000: 15, 32 negative. So positivity is inherited downwards in d, as Theorem 2(i) uses it, it is false upwards, and the test is able to see negative multipliers.
* *Third form.* `own.py` (rigorous) for (16,300), l = 0,3,6,...,120, eta >= 1/8, |z| <= 60: positive, proved (17887 intervals).

## Table of steps

| step | what I checked | result |
|---|---|---|
| 1 | Theorems 1, 2: every passage, ranges, end points | correct |
| 2 | Lemmas 3 to 6, (3.2), (3.5) | correct |
| 3 | verify_fd.py line by line: exact part, inner region (modulus of z at most R_1), outer region, ends, charts, errors | sound |
| 4 | own exact check of (E0), (E1), (E2) for 17 forms; Stirling constants; signs in the outer region; own rigorous check of the inner region; direct integration | agree |
| 5 | given verifier, all 17 forms | passed, identical output |
| 6 | long lines to R_1, eta -> 0, other dimensions with a control | agree |

## The points that decide the validity

**D1. From 17 pairs to all pairs.** (A3)_{d_1} for a kernel B is a statement on charges in R^(d_1); charges in R^d, d < d_1, are limits of charges in R^(d_1) concentrated near R^d, so b^_l^((d)) >= c_l b^_l^((d_1)): downwards in d with the same B. Duality in dimension d needs a kernel of the LARGER order d-m whose integral over j = d-2m additional variables is B: box^(j/2)B or pi^(-1)I_1box^((j+1)/2)B; its bounds are the bounds of all derivatives box^iB, that is Lemma 3 with u+v <= H+k and (E1). For real s one goes down in the order by j >= 1 and pays j dimensions; from d_1 = 64 and j < 2 one reaches d <= 62. No case is missing.
**D2. No gap in the parameter region.** Phi_l(eta) is needed for all integers l >= 0, eta >= 0. |z| <= R_1: each l separately, [0,top] with top^2 >= R_1^2-x_l^2. |z| >= R_1: l real; c = cos(phi) in [-eps/2,1]; the two charts c = kappa eps (-1/2 <= kappa <= 30) and eps = mu c (0 <= mu <= 1/30) cover it and contain eps = 0 (infinity) and c = 1 (eta = 0). The exact weight W = 2K+1 at the corner c = eps = 0 is the statement that the first 2K+1 orders cancel for fixed l, eta -> oo; after division by eps^W or c^W the functions are polynomials on closed rectangles, and strict positivity there gives the lower bound eta^(-N) which Lemma 6 needs.
**D3. The multiplier formula.** Confirmed by direct integration of the kernels of (32,64) and (27,65) with 17 digits.

## Issues

**Fatal:** none. **To be fixed:** none that touches a statement or a proof.

**Cosmetic (complete texts).**
1. `verify_fd.py` uses `assert` for exact identities. Add after the imports: `if not __debug__: raise SystemExit('do not run with -O: the exact checks are assertions')`.
2. Section 5, (ii): add "(j = [s]+1-s < 1 is not allowed in [A], Theorem 3(ii); therefore one starts from [s]+2, and d <= 62 is needed.)"
3. Section 3, proof of (3.3): after "for |t|<=1 it is at most const(1+rho^{2(1-max(u+v))})" add "(class T_w of Lemma 3; (P-Q)^2 <= (P^{1/2}+Q^{1/2})^2R holds also for R = 2cosh t-2 theta c, since this R is >= (P^{1/2}-Q^{1/2})^2)".
4. Section 4, proof of (4.1): the program uses the slightly larger constant (2+2^{1-2S})|B_{2S}|/(2S(2S-1)) h_0^{-S} in place of 2|B_{2S}|/(...). For the reader add: "for w' > 0 the remainder has the sign of the first omitted term and the next remainder has the opposite sign, so it is at most the first omitted term, for a = 0 and for a = 1/2."
5. Lemma 6, proof: "for odd l <= 2K+1 the function Gamma(w) has a pole at eta = 0 and b^_l has a positive limit; this is more than needed."

## 1. Do the theorems answer the questions of the sheets, what is open?

N050 (1 < n < d-1, no lower density): answered by Theorem 2(i) and [A], Theorem 2, for every d <= 64, for min(n,d-n) <= 15 in every dimension, and for the strips d <= d_1(min(n,d-n)); open: min(n,d-n) >= 16 and d > d_1(min(n,d-n)); first open pairs (n,65), 29 <= n <= 36. N045 (all non-integer s in (1,d-1)): answered for d <= 62; for d >= 63 open where s > 15, d-s > 15, outside the rectangles of Theorem 2(iii). The method cannot settle all pairs ([A4], Theorem 11: no positive pair with s >= 61, d-s >= 32), so the problems stay open in general.

## 2. Novelty and credit

One query (December 2026): the survey of the ICM 2026 still has the rectifiability theorem for finite Hausdorff measure only for n = 1 and n = d-1; the preprint DOI 10.83295/x64v-efgw treats regular measures only. I found nothing on N050 or N045 in these ranges outside this project. The framework (null forms, change of dimension, duality) is that of [A], [A4], [A6]; new here are exponents in (1/2)Z together with u+v <= H+k in a fixed dimension, formula (3.1) for K > 0, and the 17 forms. Credit is given correctly in the text.

## Not checked

[A], [A4], [P] themselves (I read the proofs of [A], Lemmas 2.1, 3.1 to 3.4, and of [A4], Theorem 8, in the form in which they are used, and found them correct; Theorem 2 of [A] and the order 15 form were taken as black boxes); the search programs; Section 6, item 3 (limits of the class).

## Appendix: own rigorous program (`own.py`, usage: own.py f{m}_{d_1}.json R "list of l"; python-flint)

The other small programs named above (exact vertex sum, signs far out, limits, other dimensions, quadrature) use the same class or the kernel formula B = sum (D/(PQ))^k beta_k(u,v)[(u-v)(E+1/E)R^(1-u-v)+(1-u-v)(E-1/E)R^(-u-v)(P-Q)], E = e^((u-v)t), P = 1/Q = e^t; they are not stored, because only this file was to be written.

```python
# Curated by Paata Ivanisvili
# Hostile audit: OWN rigorous check of b^_l(tau)>0 for one form, directly from (3.1) with Gamma functions as power series in eta (ball arithmetic); no polynomials p_u, q_u, no factor gamma, no Den.
# f(eta)=sum c sum_i a Im(conj(G_v)G_u) = b^_l/(2 pi^{d/2} tau).  On [c-h,c+h]: f=sum_{j<M} f_j(c) t^j + f_M(ball) t^M (Taylor with Lagrange remainder of the whole real function f); test f_0-sum|f_j|h^j>0.
import json,sys,time
from fractions import Fraction as F
from math import factorial
from flint import arb,acb,acb_series,arb_series,fmpq,ctx
ctx.prec=320
A=lambda x: arb(fmpq(F(x).numerator,F(x).denominator))
def rf(x,n):
    r=F(1)
    for j in range(n): r*=x+j
    return r
class Form:
    def __init__(o,fn):
        J=json.load(open(fn)); o.s=int(F(J['s'])); o.d=J['d']; o.K=J['K']; o.lam=F(o.d,2)-1; o.De=F(o.d,2)+1; o.C={}
        for k,u,v,b in J['beta']:
            u,v,b=F(u),F(v),F(b)
            if (u+v).denominator==1 and u+v<=1: continue
            o.C.setdefault(k,{}).setdefault(v,{})[u]=A(b)*A(F(-4)**k*rf(F(o.d-1,2),k))*A(o.De+k-u-v).gamma()/A(u+v-1).gamma()
    def a(o,l,k,i):
        r=rf(F(-k),i)/factorial(i)*rf(o.lam,k)/rf(2*o.lam,2*k)*(l+o.lam+k-2*i)*rf(2*o.lam+l,2*k-2*i)/rf(o.lam+l-i,k+1)
        for q in range(2*i): r*=l-q
        return r
    def series(o,l,cen,n):                          # power series in t of |S|^2 f at eta=cen+t, S=(x_l+2+i eta)^(Delta-H): |S|^2 f is of order 1 for large |z|
        H=F(o.s+1,2); X=F(l-1,2); S=acb_series([acb(A(X+2),cen),acb(0,1)],prec=n).log()*acb(A(o.De-H)); tot=acb_series([0],prec=n); I=acb(0,1)
        for k,V in o.C.items():
            N=o.De+k
            for i in range(k+1):
                if 2*i>l: continue
                x=X-i; aa=acb(A(o.a(l,k,i))); G={}; us=set(V)|{u for m in V.values() for u in m}; part=acb_series([0],prec=n)
                for h0 in (F(0),F(1,2)):
                    U=[u for u in us if (u-h0).denominator==1]
                    if not U: continue
                    top=max(U); z1=acb_series([acb(A(x+h0+1),cen),I],prec=n); z2=acb_series([acb(A(x+N-h0),-cen),-I],prec=n)
                    g=(z1.lgamma()-z2.lgamma()+S).exp()/acb_series([acb(A(x+h0),cen),I],prec=n); u=h0
                    while True:
                        G[u]=g
                        if u>=top: break
                        p=A(x+u); r=A(x+N-u-1); g=g*acb_series([acb(p*r+cen*cen,cen*(r-p)),acb(2*cen,r-p),1],prec=n); u+=1      # (p+i eta)(r-i eta)
                for v,m in V.items():
                    s_=acb_series([0],prec=n)
                    for u,c in m.items(): s_=s_+G[u]*acb(c)
                    gv=G[v]; part=part+acb_series([gv[j].conjugate() for j in range(n)],prec=n)*s_
                tot=tot+part*aa
        return [tot[j].imag for j in range(n)]
def test(fo,l,a,b,M=10):
    c=A((a+b)/2); h=A((b-a)/2); f=fo.series(l,c,M); r=fo.series(l,c+h*arb(0,1),M+1)[M]
    return f[0]-sum((abs(f[j])*h**j for j in range(1,M)),arb(0))-abs(r)*h**M, f[0]
def line(fo,l,R,e0=F(1,8)):
    x=F(l-1,2); t2=F(R*R)-x*x
    if t2<=0: return 0
    top=F(int(float(t2)**.5*1000)+2,1000); st=[]; y=e0
    while y<top: z=min(y+max(F(1,2),y/8),top); st.append((y,z)); y=z
    n=0
    while st:
        a,b=st.pop(); L,f0=test(fo,l,a,b); n+=1
        if L>0: continue
        if b-a<F(1,2**14): raise SystemExit('FAIL l=%d [%s,%s] %s'%(l,float(a),float(b),f0))
        m=(a+b)/2; st+=[(a,m),(m,b)]
    return n
if __name__=="__main__":
    fo=Form(sys.argv[1]); R=int(sys.argv[2]); Ls=eval(sys.argv[3]); t0=time.time(); tot=0
    for q,l in enumerate(Ls):
        tot+=line(fo,l,R)
        if q%20==19: print('(%d,%d): l up to %d done, %d intervals, %.0f s'%(fo.s,fo.d,l,tot,time.time()-t0),flush=True)
    print('OWN CHECK (s,d)=(%d,%d): b^_l(tau)>0 for l in %s, 1/8<=eta, |z|<=%d: PROVED, %d intervals, %.0f s'%(fo.s,fo.d,sys.argv[3],R,tot,time.time()-t0),flush=True)
```

Finished 30 December 2026, 21:14 PST.
