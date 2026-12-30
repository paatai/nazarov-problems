Curated by Paata Ivanisvili

# N129, line P and Theorem Z: blind reconstruction

Started 2026-12-30 05:42 PST. Input: `blind_inputs/n129_Z_blind_statements.md` (md5 2adb3e07919ed08798ecefb37604fc3f, checked) and the sheet `problems/N129-*/problem.tex` (allowed). Not opened: EX/n129_*, any folder turan-*.

## Verdict table

| statement | verdict | level |
|---|---|---|
| Key lemma | PROVED (section 1; Im zeta_j <= 0 not needed) | 1 |
| Removal step | PROVED (section 2) | 1 |
| Theorem Z | PROVED (sections 3, 4) | 1 |
| Corollary Z1 | PROVED (sections 3, 4) | 1 |
| Corollary Z2 | PROVED (sections 3, 4) | 1 |
| Proposition 2.1 | PROVED (section 5) | 1 |
| Proposition 3.2 | PROVED (section 5) | 1 |
| Lemmas 4.1, 4.2 | PROVED (5.3-5.5) | 1 |
| Theorem L | PROVED (section 6) | 1 |
| Theorem L+ | PROVED (section 7) | 1 |
| Theorem D | PROVED (section 8) | 1 |

## 1. The key lemma

**1.1 The map G.** Let E = union of m disjoint intervals [a_i,b_i], delta = |E|. log T(z) = int_E dx/(z-x) has imaginary part in (-pi,0) for Im z > 0, so T maps the upper half-plane into the lower one and G = (T+1)/(T-1) maps it into itself. G is rational of degree m, real on R, and G(z) = 2z/delta+c_0-sum_k m_k/(z-p_k) with m_k > 0 (m-1 real poles). So G increases from -oo to +oo on each of the m intervals of R\{p_k}: every real s has m real simple preimages x_i(s). T < 0 exactly in the interior of E, so G^{-1}([-1,1]) = E, and each [a_i,b_i] is mapped onto [-1,1]. The partial fraction expansion of 1/(G(z)-s) is
 1/(G(z)-s) = sum_i 1/(G'(x_i(s))(z-x_i(s))),  and z -> oo gives sum_i 1/G'(x_i(s)) = delta/2.  (1.1)
Hence the image of Lebesgue measure on R under G is (delta/2)ds.  (1.2)
In particular, with the arcsine law dw_0 = ds/(pi sqrt(1-s^2)) on [-1,1]: the image of w_E is w_0, so w_E is a probability measure, and by (1.1)
 int dw_E(x)/(z-x) = (2/delta) int dw_0(s)/(G(z)-s) = (2/delta)(G(z)^2-1)^{-1/2} for z not in E,  (1.3)
with the branch of (s^2-1)^{1/2} on C\[-1,1] that is ~ s at oo.
Let J(z) = int log|x-z|dw_E(x). The density of w_E is O(|x-end point|^{-1/2}), so J is continuous on C. By (1.3) J is absolutely continuous on bounded intervals of R and
 J'(x) = 0 on E,  J' = (2/delta)(G^2-1)^{-1/2} where G > 1,  J' = -(2/delta)(G^2-1)^{-1/2} where G < -1.  (1.4)

**1.2 Poles in E.** Let q(x) = sum_{j=1}^N 1/(x-t_j), t_j in E (repetitions allowed), c > 0. Let t_1 < ... < t_M be the different poles. q decreases between the poles, so q-c has exactly one zero z_j between t_j and t_{j+1} (j < M) and one zero z_M > t_M, q > c exactly on U = union (t_j,z_j), and q-c = -c prod(x-z_j)/prod(x-t_j). By Boole's identity |U| = N/c. By (1.4)
 int log|q-c|dw_E = log c+sum_j(J(z_j)-J(t_j)) = log c+int_U J' <= log c+(2/delta)int_{U n {G>1}}(G^2-1)^{-1/2}dx.
By (1.2) and as (s^2-1)^{-1/2} decreases, the last term is at most int_1^{1+2N/(c delta)}(s^2-1)^{-1/2}ds = arccosh(1+2N/(c delta)) <= log(2+4N/(c delta)). So
 int log|q-c|dw_E <= log(4N/delta+2|c|).  (1.5)
For c < 0 apply this to the reflected set and -q(-x); for c = 0 let c -> 0+ (z_M -> oo, log c+J(z_M) -> log N, the other zeros converge, J is continuous).

**1.3 Arbitrary poles.** For z_1,...,z_N in C put Ps = int log|sum_j 1/(x-z_j)-c|dw_E(x). Fix all z_j but one, z; let r(x) be the rest of the sum minus c. For z not in E, log|1/(x-z)+r(x)| is subharmonic in z on the sphere minus E for every x in E with r(x) finite, and is locally bounded above by log(C+|r(x)|), which is w_E-integrable. So Ps is subharmonic in z on the sphere minus E. Moreover Ps(z) = int log|1+r(x)(x-z)|dw_E(x)-J(z) is upper semicontinuous on C (Fatou; J continuous). By the maximum principle Ps(z) <= max_{t in E}Ps(t). We move the poles into E one after the other and get (1.5) for all z_j in C. **The key lemma is proved** (the hypothesis Im zeta_j <= 0 is not needed).

## 2. The removal step

**2.1 Lemma (additive constant).** There is an absolute C such that for A > 0, integers J >= 1, z_1..z_N in C, Q(x) = sum 1/(x-z_j):  int log(|Q|+A)dw_E <= log(4N/delta+2J4^J A)+C/J.
*Proof.* Let Y = JA, B_i = 4^iY, and let nu be the mean of the arcsine laws of [-B_i,B_i], i = 1..J. For complex u the potential of the arcsine law of [-B,B] is P_B(u) = int log|u-c| = log|(u+(u^2-B^2)^{1/2})/2| >= log(B/2), and P_B(u) >= log|u|-C_1B^2/|u|^2 for |u| >= B. We claim log(|u|+A) <= int log|u-c|dnu(c)+C/J for all u in C. If |u| <= Y, the left side is <= log(2Y) <= P_{B_i}(u) for all i. If |u| > Y, log(|u|+A) <= log|u|+1/J, and sum_i(log|u|-P_{B_i}(u)) <= sum_{B_i<=|u|}C_1B_i^2/|u|^2+sum_{|u|<B_i<2|u|}log 2 <= C. So int log(|Q|+A)dw_E <= int int log|Q-c|dw_E dnu(c)+C/J, and the key lemma with |c| <= 4^JJA finishes the proof.

**2.2 Lemma (zeros).** A sum p of order m and spread S has at most m+Sw/(2 pi) zeros (with multiplicity) in every strip al <= Re z <= al+w.
*Proof.* We may assume that no zero lies on the two lines. On a line z = al+iy, p is a sum sum_j P_j(al+iy)e^{i mu_j al}e^{-mu_j y} in y. For y -> -oo the term with the largest frequency dominates, and arg p -> th_0. Im(e^{-i th_0}p(al+iy)) is a real exponential polynomial in y whose leading coefficient at -oo has been cancelled; so it is 0 or has at most m-1 real zeros. So arg p, which starts at th_0, changes by at most m pi in absolute value along the line. The argument principle for the rectangles al <= Re z <= al+w, |Im z| <= H, H -> oo, gives 2 pi·(number of zeros) <= 2m pi+Sw: on the lower side p behaves like the term with the largest frequency, on the upper one like the term with the smallest one.

**2.3 Lemma (logarithmic derivative).** Let p have order m >= 1 and spread S, mb = the mean of the two extreme frequencies. There is x_0 in [0,1] such that |p'(x)/p(x)-i mb-sum_{|z-x_0|<=4}1/(x-z)| <= C(S+m) for x in [0,1] (sum over the zeros z of p; there are at most C(S+m) of them, by 2.2).
*Proof.* Let |p(x_0)| = max_{[0,1]}|p|. By the exact interval theorem |p(t)| <= (8(1+|t|))^m|p(x_0)| for real t. f(z) = e^{-i mb(z-x_0)}p(z)/p(x_0) is of exponential type S/2, so for y = Im z the Poisson formula in the half-plane gives log|f(z)| <= S|y|/2+(1/pi)int |y|((x-t)^2+y^2)^{-1}m log(8(1+|t|))dt <= C(S+m) for |z-x_0| <= 6, and |f(x_0)| = 1. This is the situation of a well-known lemma (Landau; Titchmarsh, The Theory of the Riemann Zeta-Function, §3.9, Lemma alpha): |f'/f-sum_{|z'-x_0|<=4}1/(z-z')| <= C(S+m) for |z-x_0| <= 2.

**2.4 Proof of the removal step.** Let p have order m >= 1 and spread S >= 3m, p(b) != 0, and let v = Im(p'(b)/p(b)). One of the two extreme frequencies lambda satisfies |v-lambda| >= S/2. For it q = p'-i lambda p satisfies
 |q(b)/p(b)| = |p'(b)/p(b)-i lambda| >= S/2 > 0.  (2.1)
Let Q(x) be the sum of 1/(x-z) over the zeros z of p with |z-x_0| <= 4 and -1/2000 <= Re z <= 1+1/2000 (x_0 from 2.3). By 2.2 their number is N <= m+1.001 S/(2 pi) <= (1/3+0.15932)S < 0.49266 S. The other zeros with |z-x_0| <= 4 are at most 2S in number and have a distance >= 1/2000 from [0,1]. So by 2.3
 q/p = p'/p-i lambda = Q+g on [0,1], |g| <= A := C_2S, C_2 absolute.
Let E be a finite union of disjoint intervals in [0,1], delta = |E| <= delta_1. By 2.1 (trivial if N = 0)
 int log|q/p|dw_E <= int log(|Q|+A)dw_E <= log(4·0.49266 S/delta+2J4^JC_2S)+C/J = log(S/2)+log(4/delta)+log(0.98532+J4^JC_2 delta)+C/J.
log 0.98532 < -0.0147. We choose J with C/J <= 0.002 and then delta_1 with J4^JC_2 delta_1 <= 0.002. Then the right side is <= log(S/2)+log(4/delta)-1/100, and with (2.1): int log|q/p|dw_E <= log|q(b)/p(b)|+log(4/delta)-1/100. All integrals are finite, since p, q are not identically 0. **The removal step is proved.**

*Remark (used below).* q has order m-1: the degree of the polynomial factor at the frequency lambda is lowered by one, or this term disappears, and all other degrees are unchanged. So in the list of frequencies of p one extreme element is removed.

## 3. Sums of small spread

**3.1 Two facts on w_E.** (a) w_E(B) <= (|B|/delta)^{1/2} for measurable B in E: among the sets of measure k delta the largest mass has {|G| > 1-k} (by (1.2)), and its mass is (2/pi)arccos(1-k) = (4/pi)arcsin((k/2)^{1/2}) <= k^{1/2}. (b) *If E_1 = E n A_1, delta_1 = |E_1|, and x in E_1 has a distance >= D from E\E_1, then the density of w_E at x is between (delta_1/delta)e^{-ep/2} and (delta_1/delta)e^{ep/2} times the density of w_{E_1}, ep = delta/D.* For T_E(x) = T_{E_1}(x)exp(int_{E\E_1}dy/(x-y)), the exponent is at most ep in absolute value, and 1-G^2 = 4|T|/(1+|T|)^2 changes at most by the factor e^{+-ep} if |T| does.

**3.2 Proposition S (small spread).** There are absolute C, delta_0 > 0: if E in [0,1] is a finite union of disjoint intervals, delta = |E| <= delta_0, L = log(1/delta), p a sum of order m with spread S < 3m, then for all b in [0,1]
 log|p(b)|-int log|p|dw_E <= m log(4/delta)+C m L^{-1/2}.  (3.1)
Let w0 = e^{-sqrt L} and th = 1-max w_E(J), J the intervals of length 4w0. C_A is a large absolute constant.

**3.3 Case A: th >= C_A/L.** By 2.3 e^{-i mb x}p(x) = prod_{|z-x_0|<=4}(x-z)h(x), |h'/h| <= Cm on [0,1], with at most Cm zeros z. So for x in E: log|p(b)/p(x)| <= Cm+sum_z log^+(1/|x-z|). Let D_1 <= D_2 <= ... be the distances of x to the zeros. By 2.2 at most m+2DS/(2 pi) <= m+Dm zeros have a distance <= D; so D_k >= (k-m)/m for k > m, and the zeros with k > m contribute <= sum_j log^+(m/j) <= Cm. Let N_x be the number of the zeros with |x-z| < w0. Then
 int log|p(b)/p|dw_E <= Cm + int [min(N_x,m)L + (m-N_x)^+ sqrt L]dw_E + sum_z int log^+(delta/|x-z|)dw_E <= mL-(L-sqrt L)int (m-N_x)^+dw_E+C'm;
the last sum is <= Cm by 3.1(a). If N_x, N_x' > 0.8m and |x-x'| >= 2w0, then a strip of width <= 1+2w0 contains more than 1.6m zeros, but by 2.2 at most m+3m(1+2w0)/(2 pi) < 1.5m: a contradiction. So {N_x > 0.8m} lies in an interval of length 2w0 and has mass <= 1-th. Hence int (m-N_x)^+dw_E >= 0.2 th m, and for th L >= C_A the right side is <= mL. This gives (3.1).

**3.4 Case B: th < C_A/L.** Let J_0 be an interval of length 4w0 with w_E(J_0) >= 1-th; its centre c0 can be taken in [0,1], since E lies in [0,1]. In this case we show for sums of any order k >= 1 and *any* spread, and all b in [0,1]:
 log|p(b)|-int log|p|dw_E <= k(log(4/delta)+C L^{-1/2}).  (3.2)
Let rho1 = e^{-sqrt L/4}.
*(i) Crude bound: if |b-c0| <= rho1, the left side of (3.2) is <= k(log(rho1/delta)+C_3).* Let I' = {x in [0,1]: |x-c0| <= rho1}, M' = max_{I'}|p|, and M'/|p| = e^{kV}. The theorem with the constant 21 on the sheet, applied to the subset {V > log 21+s} of I', gives |{V > log 21+s}| <= e^{-s}|I'|; so with 3.1(a) int_{I'}V dw_E <= log 21+log(2rho1/delta)+2. In the same way, with [0,1] in place of I', the integral over E\I' (mass <= th) of log(max_{[0,1]}|p|/|p|) is <= k(th(L+C)+C th log(e/th)) <= Ck.
*(ii) Choice of r.* Among the numbers r = 4w0 8^i, i >= 0, r <= e^{-sqrt L/2}, there are >= c sqrt L; the annuli AN = {r <= |x-c0| < 8r} are disjoint and have a total mass <= th; so we can fix r with w_E(AN) <= C L^{-3/2}. Let I_1 = {|x-c0| < r} (contains J_0), O = {|x-c0| >= 8r}, E_1 = E n {|x-c0| < 4r}, tau = 1-|E_1|/delta, eta = w_E(E\I_1) <= th. By 3.1(b), ep = delta/(3r) (tiny): w_E <= (1-tau)e^{ep}w_{E_1} on I_1, and w_E(O) <= tau e^{ep}. So
 tau-2ep <= eta <= tau+C L^{-3/2}.  (3.3)
*(iii) One step.* Let p have order k >= 1 and spread S', u = |b-c0| in [rho1,1], p(b) != 0, 0 <= kap <= 1/2 and sgn(b-c0)Re(p'(b)/p(b)) >= (1-kap)k/u. Then for one extreme frequency lambda and q = p'-i lambda p:
 log|p(b)|-int log|p|dw_E <= log|q(b)|-int log|q|dw_E+log u+log(4/delta)+C(L^{-1/2}+kap).  (3.4)
Proof. As in 2.4 one of the two satisfies |q(b)/p(b)| >= K := ((1-kap)^2k^2/u^2+S'^2/4)^{1/2}. Let M = uK. Then k <= (1+2kap)M, S' <= 2M/rho1, M <= k+S'. Let Q_1 be the sum of 1/(x-z) over the zeros with |z-x_0| <= 4, |Re z-c0| <= 2r, N_1 their number. By 2.2 N_1 <= k+4rS' <= M(1+2kap+8r/rho1), and by 2.3 q/p = Q_1+g_1 on I_1, |g_1| <= A_1 := C(k+S')/r. log A_1 = log M+a, 0 <= a <= C sqrt L. As log((|Q_1|+A_1)/A_1) >= 0, (ii) and 2.1 for E_1 with J = the integer part of 1+sqrt L give
 int_{I_1}log|q/p|dw_E <= (1-eta)log A_1+(1-tau)e^{ep}[log(4N_1/((1-tau)delta)+2J4^JA_1)+C/J-log A_1]
 <= (1-eta)(log M+a)+(1-tau)(log(4/delta)-a)+tau+C(L^{-1/2}+kap),
because 2J4^JA_1 <= e^{C sqrt L}M is less than (M/delta)/L. On E\I_1 q/p = Q_2+g_2, where Q_2 is the sum over all zeros with |z-x_0| <= 4 and |g_2|, N_2 <= C(k+S'). By |{|Q_2| > y}| <= CN_2/y (weak type estimate for Cauchy transforms of finite measures; split the z into those above and below R) and 3.1(a), w_E{|Q_2| > e^s(k+S')/delta} <= Ce^{-s/2}; so
 int_{E\I_1}log|q/p|dw_E <= eta log(C(k+S')/delta)+C eta log(e/eta) <= eta(log M+L+sqrt L+C)+C eta log(e/eta).
The sum of the two bounds is, by (3.3) and eta, tau <= C/L, at most log M+log(4/delta)+(eta-tau)L+a(tau-eta)+C(L^{-1/2}+kap) <= log M+log(4/delta)+C(L^{-1/2}+kap). As log|q(b)/p(b)| >= log M-log u, this is (3.4).
*(iv) Induction.* Let kap = 4C_3 L^{-1/2} (<= 1/2 for small delta), X = {x in [0,1]: |x-c0| >= rho1} and
 Ph_k(p) = max_{x in X}(log|p(x)|-k(1-kap)log|x-c0|)-int log|p|dw_E.
Claim: Ph_k(p) <= k(log(4/delta)+C_5L^{-1/2}) for every sum p != 0 of order k. For k = 0 |p| is constant and Ph_0 <= 0. Let k >= 1 and let the maximum be attained at b. If |b-c0| = rho1, (i) gives Ph_k(p) <= k(log(rho1/delta)+C_3-(1-kap)log rho1) = k(log(1/delta)+C_3-kap sqrt L/4) = k log(1/delta). Otherwise b is an inner point of X, or b is 0 or 1 and the function does not increase at b towards the interior of [0,1]; in both cases sgn(b-c0)Re(p'(b)/p(b)) >= (1-kap)k/u, u = |b-c0| (at b in {0,1}, b-c0 points out of [0,1], as c0 is in [0,1]). By (3.4) and log|q(b)|-int log|q|dw_E <= Ph_{k-1}(q)+(k-1)(1-kap)log u:
 Ph_k(p) <= Ph_{k-1}(q)+kap log u+log(4/delta)+C(L^{-1/2}+kap) <= Ph_{k-1}(q)+log(4/delta)+C_5L^{-1/2}.
This proves the claim. For b in X, log|b-c0| <= 0, so (3.2) follows from the claim; for |b-c0| < rho1 it follows from (i), since log rho1+C_3 <= 0. So Proposition S is proved in Case B, too. **Proposition S is proved.**

## 4. Theorem Z, Corollaries Z1 and Z2

By an affine map I = [0,1]; the frequencies are multiplied by |I|, so m_* is computed with |I| = 1. Let p in H_Lambda, p != 0, let m_0 <= n-1 be its order, M' = sup_E|p|. If |p| is constant, there is nothing to prove. Otherwise {x in [0,1]: |p(x)| <= M'} contains E and is a finite union of intervals and points (|p|^2 is real analytic); so it contains a finite union E' of disjoint closed intervals with |E'| = |E| = delta. Let b be a maximum point of |p| on [0,1], w = w_{E'}, L = log(1/delta), delta <= delta_0.

As long as the current sum p_i (p_0 = p) has order m_i >= 1 and spread >= 3m_i, apply the removal step at b; p_{i+1} has order m_i-1 and p_{i+1}(b) != 0. After j steps we stop at p_j of order m = m_0-j, with m = 0 or spread < 3m. The frequencies of p_j (with multiplicities 1+deg) form a sublist of Lambda; the smallest set B of consecutive elements of Lambda that contains this sublist has the same spread and at least m+1 elements, so for m >= 1 its spread is < 3m <= 3(|B|-1). Hence m <= |B|-1 <= m_*. By the removal steps and Proposition S (for m = 0, |p_j| is constant)
 log|p(b)|-int log|p|dw <= j(log(4/delta)-1/100)+m log(4/delta)+C m L^{-1/2}.
int log|p|dw <= log M'. Since j+m = m_0 <= n-1 and log(4/delta) >= 1/100, the right side is at most (n-1)log(4/delta)-(j+n-1-m_0)/100+C m_*L^{-1/2}, and j+n-1-m_0 = n-1-m >= n-1-m_*. So
 sup_I|p| <= (4|I|/|E|)^{n-1}exp(C m_*L^{-1/2}-(n-1-m_*)/100) sup_E|p|.
**Theorem Z is proved** (with 1/100 in place of 1/200).

**Corollary Z1.** For |E| <= delta_0|I|, m_* <= n-1 gives the base 4exp(CL^{-1/2}) = 4+O(L^{-1/2}); for |E| > delta_0|I| take eps = 17 (constant 21 of the sheet). 4 is best possible: the polynomials T_{n-1} are limits of such sums, and T_{n-1}(2/delta-1)^{1/(n-1)}delta -> delta(2/delta-1+2(delta^{-2}-delta^{-1})^{1/2}) as n -> oo, which tends to 4 as delta -> 0. **Corollary Z2.** If all gaps are >= 3/|I|, a set B of consecutive elements has a spread >= 3(|B|-1)/|I|; so m_* = 0. Both are **proved**.

## 5. Propositions 2.1 and 3.2, Lemmas 4.1 and 4.2

**5.1 Proposition 2.1.** *Quoted* (Mukhin-Tarasov-Varchenko, Theorem 7.1; Karp-Mukhin-Tarasov, Theorems 2.5, 4.1 and 8.2 with h = 0): let Wr(V) = kappa prod_{s=1}^d(z-tau_s). There is a common eigenspace of the commuting operators on (C^k)^{tensor d}
 be^lam = sum_{K in [d], |K| = |lam|} prod_{s not in K}(-tau_s) sum_{sigma in S_K} chi^lam(sigma)sigma
(sigma permutes the tensor factors) such that the eigenvalues be^lam_V are, up to a common factor, the minors Pl_lam = det(f_j^{(l_i)}(0))_{i,j}, l_i = lam_i+k-i, for all partitions lam with at most k parts. (The same holds about every point t instead of 0; comparing lam = 0 with Wr(f)(t) one sees that the factor is kappa.) By the Cauchy-Binet formula and Taylor's formula f_j(x) = sum_l f_j^{(l)}(0)x^l/l!:
 det(f_i(x_j)) = kappa Delta(x) sum_lam be^lam_V s_lam(x)/prod_i l_i!  (Schur polynomials; up to a sign that depends on the order of the rows).  (5.1)
Let X = diag(x_1..x_k) and B(x) = int_{U(k)} tensor_{s=1}^d(UXU*-tau_s) dU (Haar measure). *Claim:* B(x) = prod_{j<k}j! sum_lam be^lam s_lam(x)/prod_i l_i!. Expanding the tensor product, it suffices to see int(UXU*)^{tensor m}dU = sum_{|lam|=m}(s_lam(x)/s_lam(1^k))P_lam, P_lam = (f^lam/m!)sum_sigma chi^lam(sigma)sigma the projection onto the lam-isotypic part: the integral commutes with U(k) and with S_m, so it is a scalar on each isotypic part, and the scalar is found from the traces f^lam s_lam(x) and f^lam s_lam(1^k). Finally s_lam(1^k) = (f^lam/m!)prod_i l_i!/prod_{j<k}j! (both sides from the product formulas).
By (5.1) |det(f_i(x_j))| = |kappa||Delta(x)|/(0!1!...(k-1)!) |eigenvalue of B(x)|, and ||B(x)|| <= prod_s||X-tau_s|| = prod_s max_l|x_l-tau_s|. **Proposition 2.1 is proved.**
*Addition.* If |x_l-al| <= ep for all l and r_s = ep/|al-tau_s|, then tensor_s(UXU*-tau_s) = prod_s(al-tau_s) tensor_s(1+R_s), ||R_s|| <= r_s, so the eigenvalue of B(x) has at least the modulus prod_s|al-tau_s|(2-exp(sum r_s)).  (5.2)

**5.2 Proposition 3.2.** Different F_j have disjoint exponents, so they are linearly independent; the exponents of Wr(F_1..F_k) lie between (sum of the smallest exponents of the F_j) - k(k-1)/2 and (sum of the largest ones) - k(k-1)/2, so d <= sum(|A_j|-1) = N-k. Let W_l = (w_1,..,beta,..,w_k) (beta at place l). As P is in V = span F_j, P(beta) = sum_l P(w_l)det(F_i(W_l))/det(F_i(w)). We use 2.1 for the numerator and (5.2) for the denominator, with the N_0 zeros at 0 included (there |al-0| = 1, r = ep). By assumption sum r_s <= 1/8. Each factor of the numerator is max(|beta-tau_s|,max_j|w_j-tau_s|) <= |al-tau_s|(1+r_s)max(1,|beta-tau_s|/|al-tau_s|) (equal to 1 for tau = 0). So the quotient is at most
 (prod_{j != l}|beta-w_j|/|w_l-w_j|) e^{1/8}/(2-e^{1/8}) prod_s max(1,|beta-tau_s|/|al-tau_s|),
and e^{1/8}/(2-e^{1/8}) < 1.31. **Proposition 3.2 is proved** (with 1.31 in place of 2.3).

**5.3 Reduction to |tau| = 1.** For tau = rh e^{i phi}, rh > 0: |e^{iu}-tau|^2 = (1-rh)^2+4rh sin^2((u-phi)/2), and (c+x)/(c+y) <= x/y for x >= y > 0, c >= 0. So max(1,|beta-tau|/|e^{iu}-tau|) does not decrease if tau is replaced by e^{i phi}. In both lemmas we assume |tau_s| = 1.

**5.4 Lemma 4.2.** As |beta-tau_s| <= 2, max(1,|beta-tau_s|/|e^{iu}-tau_s|) <= 2/|e^{iu}-tau_s|. So the set in question is contained in {|Q(e^{iu})| <= (2/B)^d}, Q = prod(w-tau_s) monic. If this closed set has the measure mu, its capacity is >= sin(mu/4) (known: T. Ransford, Potential Theory in the Complex Plane, Section 5.3; Ch. Pommerenke, Boundary Behaviour of Conformal Maps, Section 11), and a monic polynomial of degree d has on it a maximum >= capacity^d. So sin(mu/4) <= 2/B. **Proved.**

**5.5 Lemma 4.1.** Let I = [0,l], th = h/2, T0 = th l <= 5/4, tau_s = e^{ih y_s}, g(x) = |sin th(x-y_s)|, f_s(x) = max(1,g(b)/g(x)). *Type I:* there is a point y in I with f_s(x) <= max(1,l/|x-y|) on I. *Type II:* f_s < 4 on I. Every s is of one of the types:
- If a zero of g lies in I, call it y; |x-y|, |b-y| <= l, and sin is increasing and concave on [0,5/4], so f_s(x) <= max(1,|b-y|/|x-y|).
- Otherwise I lies between two consecutive zeros -a and l+a' of g, th a+T0+th a' = pi; let a <= a' (the other case is symmetric). If th a' >= pi/2, g increases on I and is concave with g(0) >= 0, so g(x) >= (x/b)g(b) for x <= b: type I with y = 0. If th a' < pi/2, then th a > pi/2-5/4 > 0.32, and g >= min(sin th a,sin th a') > sin 0.32 > 1/4 on I: type II.
Let the set in the lemma contain x. The factors of type II are < 4 <= B, so there are d_1 >= 1 factors of type I (otherwise the set is empty), and prod_{type I}l/|x-y_s| > B^{d_1}: the monic polynomial prod(x-y_s) of degree d_1 is less than (l/B)^{d_1} in absolute value. By Polya's inequality |{x real: |Q(x)| <= c^{d_1}}| <= 2^{2-1/d_1}c the set has a measure < 4l/B. **Proved.**

## 6. Theorem L

Let l = |I|, e = |E|, R = l/e >= 1, M = N+S l. We may assume c = 0, min A = 0 (|p| does not change). Put w = e^{ihx}, p(x) = P(w) = sum F_j(w), F_j the part with exponents in A_j. If some F_j = 0, we omit it (N-k, k, M do not increase, and all factors on the right side are >= 1). So F_j != 0; tau_s, N_0, d <= N-k as in 3.2; N_0 <= k max A = kS/h.
For |e^{iu}-tau_s| we use: 1/|e^{iu}-tau_s| <= pi/|u-u_s|, where |u-u_s| <= pi is the distance to the argument of tau_s mod 2 pi.  (6.1)

**6.1 k = 1.** sup_I|p| <= (4R)^{N-1}sup_E|p| is known (sheet, frequencies in a progression, even with the factor 1/2). For h l > 5/2 and sup_R see 6.3.

**6.2 k >= 2, h l <= 5/2.** Let b in I, beta = e^{ihb}, B = 4R(1-1/N)^{-1}. By Lemma 4.1 the set E_1 of the x in E with prod_s max(1,|beta-tau_s|/|e^{ihx}-tau_s|) <= B^d has |E_1| >= e-4l/B = e/N (E_1 = E if d = 0). Remove from E_1 for every s the points with h-distance |hx-hy_s| < h|E_1|/(8d) from the argument of tau_s: at most |E_1|/4 in measure (I is shorter than half a period). On the rest the integral of sum_s pi/|hx-hy_s| is at most (2 pi d/h)log(8dl/|E_1|). So there is E_2 in E_1, |E_2| >= |E_1|/2 >= e/(2N), on which
 sum_s 1/|e^{ihx}-tau_s| <= Y := (8 pi dN/(he))log(8dNR)  (Y = 0 if d = 0).
Let ep = min(1/8, 1/(8(N_0+Y))), q = min(ep/h,l). One of the at most 2l/q intervals of length q covering I contains a part Z of E_2 with mu := |Z| >= |E_2|q/(2l) >= q/(4NR). Take al = e^{ihx_0}, x_0 in Z, and x_1 < ... < x_k in Z with |x_i-x_j| >= mu|i-j|/k (split Z into k parts of equal measure and take a suitable point from each; the closure of Z may be used by continuity). w_l = e^{ihx_l}: |w_l-al| <= ep, and |w_i-w_j| >= 0.99h|x_i-x_j|. Proposition 3.2 applies. With |beta-w_j| <= hl:
 sum_i prod_{j != i}|beta-w_j|/|w_i-w_j| <= (kl/(0.99mu))^{k-1} sum_i 1/((i-1)!(k-i)!) = (2kl/(0.99mu))^{k-1}/(k-1)! <= (5.5 l/mu)^{k-1},
since k^{k-1}/(k-1)! = k^k/k! <= e^k(2 pi k)^{-1/2} < e^{k-1}.
So |P(beta)| <= 1.31(1-1/N)^{-d}(4R)^d(5.5l/mu)^{k-1}max|P(w_l)|, and (1-1/N)^{-d} <= e, as d <= N-2. 1.31e < 8. Finally l/mu <= 4NRl/q and l/q <= max(1, 8h l, 8kSl+8hlY), so
 5.5 l/mu <= 22NR max(20, 8kSl+64 pi dNR log(8dNR)) <= 440M R+176M^3R+4424M^3R^2 log(8M^2R) <= 50625 M^4R^4 = (15MR)^4,
because M >= N >= 2, R >= 1 (check at M = 2, R = 1: 880+1408+4424·8·3.47 = 1.3·10^5 < 8.1·10^5; the quotients decrease in M and in R). As (4R)^d <= (4R)^{N-k}, this is Theorem L in this case.

**6.3 h l > 5/2 (all k >= 1, sup over R).** Let beta in T be arbitrary, B = 4R. The image E^ of E under x -> hx mod 2 pi has the measure mu^ >= he/K, K = the smallest integer >= hl/(2 pi). If K = 1, mu^ >= he > 5/(2R); if K >= 2, mu^ >= hl/(KR) > 2 pi(K-1)/(KR) >= pi/R. By Lemma 4.2 the set of the u with prod_s max(1,|beta-tau_s|/|e^{iu}-tau_s|) > B^d has a measure <= 4 arcsin(1/(2R)) <= (4 pi/3)/(2R) < 2.1/R. So the rest E_1 of E^ has a measure >= 0.4/R.
*k = 1:* P(w) = kappa w^{N_0}prod(w-tau_s), d <= N-1. For any e^{iu} with u in E_1: |P(beta)| <= |P(e^{iu})|(4R)^d <= (4R)^{N-1}sup_E|p|.
*k >= 2:* As in 6.2 with h = 1 and the circle in place of I: remove the arcs of radius |E_1|/(8d) around the arguments of the tau_s and use int_{sg<=|v|<=pi} pi|v|^{-1}dv = 2 pi log(pi/sg): there is E_2 in E_1, |E_2| >= 0.2/R, with sum_s 1/|e^{iu}-tau_s| <= Y := (20 pi dR)log(20 pi dR) (0 if d = 0). Let ep = min(1/8,1/(8(N_0+Y))). One of the at most 4 pi/ep arcs of length ep covering T contains a part Z of E_2 of measure mu >= 0.2 ep/(4 pi R). With w_1..w_k from Z as in 6.2 and |beta-w_j| <= 2:
 |P(beta)| <= 1.31(4R)^d(2·5.5/mu)^{k-1}sup_E|p|, 11/mu <= 11·20 pi R/ep <= 5530R max(1,N_0+Y).
Here N_0 <= kS/h <= kSl/2.5, d <= N-2 (d = 0 is allowed). For d >= 1: M >= d+2, and 5530R(kSl/2.5+Y) <= 2212M^2R+5530·62.84 dR^2 log(62.84dR) <= 50625M^4R^4: the second term divided by the right side is at most 6.87d log(62.84dR)/((d+2)^4R^2) <= 0.36 (largest for d = R = 1), the first one is at most 0.02. For d = 0 it is clear. So the bracket is <= (15MR)^4. As every value of p on R is a value P(beta), sup_R|p| is bounded as claimed. **Theorem L is proved.**

## 7. Theorem L+

Let l = |I|, e = |E|, R = l/e. After multiplication with an exponential all frequencies lie in [0,S]. Let mu_1..mu_{m_0} be the exceptional elements of the list, p_0 = p, p_{j+1} = p_j'-i mu_{j+1}p_j. Each step removes one element mu_{j+1} from the list; so the frequencies of p_{m_0} are different elements of c+hA.
**7.1 One step.** Let E_j in I, |E_j| >= e/2, M_j = sup_{E_j}|p_j|. Re p_j' is a real exponential sum of order <= 2n-1 with frequencies in [-S,S]; so it is 0 or has by 2.2 at most nu = 2n+S l zeros in I, and I is divided into at most nu+1 intervals on which Re p_j is monotone. On each of them |{x in E_j: |Re p_j'(x)| > Y}| <= 2M_j/Y, since the values of Re p_j on E_j lie in [-M_j,M_j]. The same is true for Im p_j. With Y = 16(nu+1)Nm_0M_j/e we get E_{j+1} in E_j with |E_{j+1}| >= |E_j|-e/(4Nm_0) and |p_j'| <= 2Y on E_{j+1}; so
 M_{j+1} <= (2Y+SM_j) <= (D/l)M_j, D = 32(nu+1)Nm_0R+S l.
After m_0 steps |E_{m_0}| >= e(1-1/(4N)).
**7.2 Going back.** (p_je^{-i mu x})' = p_{j+1}e^{-i mu x} (mu = mu_{j+1}), so sup_I|p_j| <= M_j+l sup_I|p_{j+1}|. Hence
 sup_I|p| <= sum_{j<m_0}l^jM_j+l^{m_0}sup_I|p_{m_0}| <= (sum_{j<m_0}D^j+D^{m_0}Q)M_0, where by Theorem L for p_{m_0} on E_{m_0} (S' <= S)
 Q = 8(4R)^{N-k}(1-1/(4N))^{-N}(20(N+S l)R)^{4(k-1)} <= 11(4R)^{N-k}(20(N+S l)R)^{4(k-1)}.
(For k = 1 without the factor 8.) As D <= 33(2n+S l+1)(N+n)^2R+S l <= C(N+n+S l)^3R, and the constants are absorbed by the exponent 4k >= 4(k-1)+4, sup_I|p| <= (4R)^{N-k}(C(N+n+S l)R)^{4k+4m_0}sup_E|p|. **Theorem L+ is proved.** (For m_0 = 0 it is Theorem L.)

## 8. Theorem D

Let C(rr) = (49/60)^{1/2}(4rr)^{n-1}. After multiplication with e^{-icx/2} we may assume c = 0. Then H = H_Lambda is closed under complex conjugation, and V = the real functions in H is a real space of dimension n, H = V+iV.
**8.1 Reductions.** Let |p| have its maximum on I at x, p(x) = |p(x)|e^{i ga}. q = Re(e^{-i ga}p) is in V, q(x) = |p(x)|, |q| <= |p|. So it suffices to consider q in V. x divides I into two intervals; for one of them, I_1, |E n I_1|/|I_1| >= |E|/|I|. So (reflection, translation, smaller compact subset of E, inner regularity) it suffices to show: *if E in [0,l] is compact, |E| = e > 0, 0 not in E, l <= |I|, then |q(0)| <= C(l/e)max_E|q| for q in V.* (If 0 is in E, it is trivial, as C >= 1.) The hypothesis holds for all open intervals of length <= |I|+eps; let I' = (-eps/2,l+eps/2).
Consequences of the hypothesis: for any n-1 points of I' (with multiplicity) there is exactly one function in V, up to a factor, with these zeros, and it has no other zeros in I'.
**8.2 The extremal function.** Let K = max{q(0): q in V, |q| <= 1 on E} (the maximum over E is a norm on V), attained by Q. *Q has n-1 simple zeros z_1 < ... < z_{n-1}, all in (0,l).* Otherwise the set {x in E: |Q(x)| = 1} splits into r < n consecutive groups with alternating signs of Q. Let W in V have simple zeros at one point between each two neighbouring groups (not in the groups), at 0, and at n-1-r further different points of I'\[0,l]. The sign of W can be chosen such that WQ > 0 on all groups. For small s > 0, |Q-sW| < 1 on E and (Q-sW)(0) = K, a contradiction. So there are n groups, and Q has at least, hence exactly, n-1 zeros in (0,l).
**8.3 Moving one zero.** Let t in (0,l], and let n-2 points of (0,l]\{t} be fixed. For s in (0,l], s != t, let g_s in V have these zeros and s. *Then |g_s(0)/g_s(t)| increases when s moves towards t, from either side.* Proof: the functions in V with the n-2 fixed zeros form a space V_0 of dimension 2. Let u, v in V_0, u(0) = 0, u(t) = 1, v(t) = 0, v(0) = 1. ph = u/v is a continuous map of I' into R u {oo} (at a common zero take the limit), and it is injective: ph(s) = ph(s') = m with s != s' gives a function u-mv with n zeros. ph(0) = 0, ph(t) = oo. So |ph| increases from 0 to oo on (0,t), and for s > t it decreases from oo and does not reach 0. As g_s is a multiple of u-ph(s)v, |g_s(0)/g_s(t)| = |ph(s)|.
**8.4 Closing the gaps.** Let f(t) = l-|E n [t,l]| for t in [0,l]: f does not decrease, |f(t)-f(t')| <= |t-t'|, f(t) >= t, f(E) = J := [l-e,l] (every value of |E n [t,l]| is attained at a point of E). Let Q* in V, not 0, have the zeros f(z_1),...,f(z_{n-1}) (with multiplicity), M* = max_{[0,l]}|Q*|. *Claim:* for t in E, D := f(t)-t >= 0: |Q*(f(t))| <= |Q(t)||Q*(D)|/K.
If f(z_i) = f(t) for some i, the left side is 0. Otherwise let Q^(x) = Q*(x+D); its zeros z_i^ = f(z_i)-f(t)+t lie between z_i and t. Q^(0) = Q*(D), Q^(t) = Q*(f(t)). We move the zeros of Q one after the other from z_i to z_i^; all of them stay in (0,l], on the same side of t, and move towards t. By 8.3 |Q^(0)/Q^(t)| >= |Q(0)/Q(t)| = K/|Q(t)|. This is the claim.
As D is in [0,l] and |Q(t)| <= 1, |Q*| <= M*/K on J. The exact interval theorem for Q* and the intervals J in [0,l] gives M* <= C(l/e)max_J|Q*| <= C(l/e)M*/K. So K <= C(l/e). As C(l/e) <= C(|I|/|E|) for I_1 = [0,l], **the inequality of Theorem D is proved.**
**8.5 The hypothesis for progressions.** Let c = 0 and let Lambda be the union of symmetric progressions with N_i elements and steps h_i < 2 pi/|I|, sum N_i = n. Let |I|+eps <= 2 pi/h_i for all i. A function != 0 with the frequencies of one progression is e^{-i(N_i-1)h_ix/2} times a polynomial of degree <= N_i-1 in e^{ih_ix}, so it has at most N_i-1 zeros in an open interval of length 2 pi/h_i. So the real differential operator L_i of order N_i with constant coefficients that annihilates these functions is disconjugate on every compact interval I'' of length < |I|+eps, and by Polya's theorem (W. A. Coppel, Disconjugacy, Ch. 3) L_i = r_{N_i}Dr_{N_i-1}D...Dr_0 with positive functions r_k on I''. The product L of all L_i has a factorization of the same form of order n, and its real kernel is V (the multiplicities add up). By Rolle's theorem a real solution != 0 of Lq = 0 has at most n-1 zeros in I''; n zeros in an open interval of length |I|+eps would lie in such an I''. **Theorem D is proved.**

## 9. Quoted facts, constants, checks
- *Quoted:* exact interval theorem, constant 21 for measurable sets, progressions (all from the sheet); universal Pluecker coordinates (Mukhin-Tarasov-Varchenko; Karp-Mukhin-Tarasov, arXiv:2405.20229v2, read in the original); capacity of subsets of the circle; Polya's inequality; weak type estimate for Cauchy transforms; Landau's lemma on f'/f; Polya's factorization of disconjugate operators.
- *Constants that came out better than stated:* 1/100 instead of 1/200 in Theorem Z; 1.31 instead of 2.3 in Proposition 3.2. No constant came out worse.
- *Hypotheses not needed:* Im zeta_j <= 0 in the key lemma.
- *Numerical tests* (`n129_Z_blind_reconstruction_code/check.py`, not used in the proofs): key lemma, 300 random examples, smallest value of (right side - left side) = 0.025; Proposition 2.1, 400 random examples with k = 2, 3, 4, largest quotient left/right = 1.000 (equality occurs for Wronskians without zeros).
- Sections 2-4 were read again in the file after writing; the other sections were checked step by step while they were written. No open point is known to me. The most delicate places: 3.4 (iii) (sum of the inner and outer part of E), 2.4 (the margin 0.98532), 8.3/8.4.
