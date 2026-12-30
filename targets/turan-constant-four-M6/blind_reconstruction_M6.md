Curated by Paata Ivanisvili

# Blind reconstruction of N129-M6: Theorem M6 (a), (b), (c) and Theorem M7

Input: `blind_inputs/n129_M6_blind_statements.md` (md5 2d7a74f3f36ffe80e728738295346320) only. Level 1.
Started 30 December 2026, 06:59 PT. Skeleton saved 07:03 PT. Proofs complete 07:13 PT, last check of the text 07:18 PT. The level 2 file and the other files excluded by the task were not opened.

**Result.** All four statements are proved as stated, from the statement file alone; none is refuted. Constants: C_1 = 64 in M7, n_0 = 650 in M6 (b).
Main ideas: (1) for every polynomial f of degree d and every measurable E on the circle, mean_E log|f'/(d f)| is at most the mean of log 1/|1-e^{it}| over an arc
of measure |E| (reflection of the zeros into the disc and subordination, Section 2); (2) induction on the number of terms by differentiating from both ends of the spectrum (Section 3); (3) for
M7, the operator prod(d/dx - i mu_j) over Lambda_2, applied at points of E near which q does not grow much, and an exact reconstruction formula (Section 6).

## State of the statements

| Statement | State | Time (PT) |
|---|---|---|
| M6 (c), D\|I\| = 2 pi, constant 2 | PROVED (level 1), Sections 2-4 | 07:11 |
| M6 (a), D\|I\| >= 2.8, constant 4; D\|I\| >= pi, constant 4e^{-0.11} | PROVED (level 1), Sections 2-4 | 07:11 |
| M7, adding m frequencies | PROVED (level 1), with C_1 = 64, Sections 5-6 | 07:12 |
| M6 (b), perturbed progression, gain e^{-n/20} | PROVED (level 1), n_0 = 650, Section 7 (from (a) and M7) | 07:13 |

## 0. Plan

1. Rescale to the unit circle. Key inequality: for a polynomial f of degree d >= 1, the mean over E of log|f'/(d f)| is at most the
   mean of log 1/|1-e^{it}| over an arc of the same measure (subordination).
2. Induction on the number of terms (differentiate, from both ends of the spectrum): |a_j| <= binom(n-1,j-1) K^{n-1} exp(mean_E log|p|).
3. Elementary bounds of K give (c) and (a) for D|I| <= 2 pi; partition of I and concavity of log for D|I| > 2 pi.
4. M7: differential operator that removes Lambda_2, control of q on discs around most points of E (zero counting), reconstruction of q.
5. (b) from (a) and M7.

## 1. Tests on small examples (n = 2, 3)

Numerical tests (07:04–07:18 PT, one core, programs not kept in the shared folder). They only serve to look for counterexamples; no
proof below depends on them. For a given p and a given measure the worst set E in I is a sublevel set of |p|, so I maximised

V = (|E|/|I|) * exp( (log sup|p| - mean_E log|p|)/(n-1) )   (claim: V <= 4, 4e^{-0.11} = 3.58334, 2)

over coefficients, exponents 0..8, position of I and |E| by random search and hill climbing (values re-computed on a grid with 2*10^6 points):

| L = D\|I\| | claimed constant | largest V found (fine grid), n = 2 | n = 3 |
|---|---|---|---|
| 2.8 | 4 | 3.9912 | 3.922 |
| pi | 3.58334 | 3.5825 | 3.537 |
| 4.5 | 3.58334 | 2.59 | 2.17 |
| 2 pi | 2 | 1.99997 | 1.69 |
| 6.6 | 3.58334 | 2.96 | 2.17 |
| 8 | 3.58334 | 2.74 | 2.52 |
| 15 | 3.58334 | 2.29 | 1.96 |

No counterexample. The extremal case is visible: p = 1 - e^{iDx}, or (1 - e^{iDx})^{n-1}, with E = I centred at 0; see Section 8 for what
this says about 2.8, 0.11 and 2. Also tested: the key inequality of Section 2 (400 random zero sets inside, on and outside the circle; the
positive excess 0.008 seen on a coarse grid is quadrature error, it decreases roughly like 1/N) and Lemma 5.3 for n = 2, 3 (the quotient
integral/((n+S) rho log(e/rho)) stays below 1.2; the proof gives 64).

**By hand, n = 2.** |p(x)| = |a_1 + a_2 e^{iD(m_2-m_1)x}|. If |a_1| = |a_2| = 1 and D(m_2-m_1) = 1 this is 2|sin((x-x_0)/2)|, the mean of its logarithm
over the interval |x-x_0| < a is -Cl_2(a)/a, where Cl_2(a) = -int_0^a log(2 sin(t/2))dt, and (a) with E = I, |I| = 2a, says 2e^{Cl_2(a)/a} <= 4.
For a = 1.4 the left side is 3.9915, for a = 1.39 it is 4.0186. So this case of (a) is true at D|I| = 2.8, and (a) would be false at D|I| = 2.78.

**By hand, M7 for a multiple frequency (n = 2, 3 and every n = m+1).** Lambda = (lambda,...,lambda), S = 0, Lambda_1 = (lambda), G = 1: H_Lambda is e^{i lambda x} times the
polynomials of degree <= m, and Remez' inequality gives sup_I|q| <= T_m(2/delta - 1) sup_E|q| <= (4/delta)^m sup_E|q|. M7 claims (m+1)(e/rho)^m exp(C_1(m+1)rho log(e/rho)/(eta delta)).
If rho <= e delta/4 the factor (e/rho)^m is enough. If rho > e delta/4, then m log(4rho/(e delta)) <= 4 m rho/(e^2 delta) (log y <= y/e) is smaller than the exponent as soon
as C_1 >= 4/e^2. So M7 is consistent with this case, for every rho and delta.

Single formulas of the proofs were also compared with numerical values: (3.1) and the coefficient bounds for n = 2,...,6 (equality for (1-z)^{n-1} up to 10^{-10}, never
violated), (6.2) with m = 1, 2, 3 and repeated frequencies (relative error 10^{-4}, that is the step of the quadrature), (6.3) (largest quotient 0.18).

## 2. The key inequality on the circle

Notation: T = {|z| = 1} with arc length dt (total mass 2 pi), l(t) = log(1/|1-e^{it}|) = -log(2|sin(t/2)|), which is even and decreasing on (0,pi].
For 0 < a <= pi: k(a) = (1/a) int_0^a l(t)dt = mean of l over (-a,a), K(a) = e^{k(a)}.

**Lemma 2.1.** Let f be a polynomial of degree d >= 1 and E in T measurable, |E| = 2a > 0. Then

(1/|E|) int_E log|f'| dt <= log(d K(a)) + (1/|E|) int_E log|f| dt.

*Proof.* All integrals are finite, since f and f' are non-zero polynomials.

Step 1 (reflecting zeros). Let z_1,...,z_d be the zeros of f. Put w_j = z_j if |z_j| <= 1 and w_j = 1/conj(z_j) if |z_j| > 1; so |w_j| <= 1. For |z| = 1,
f(z) != 0 put A_j = z/(z-w_j) = 1/(1-w_j conj(z)). Because Re 1/(1-s) >= 1/2 for |s| <= 1, s != 1, we have Re A_j >= 1/2. If |z_j| <= 1 then
z/(z-z_j) = A_j. If |z_j| > 1 then conj(A_j) = 1/(1-z/z_j) = z_j/(z_j-z), so z/(z-z_j) = 1 - conj(A_j). In both cases

Im z/(z-z_j) = Im A_j,  |Re z/(z-z_j)| <= Re A_j  (as |1-r| <= r for r >= 1/2).

Since z f'(z)/f(z) = sum_j z/(z-z_j), this gives |f'(z)/f(z)| <= |sum_j A_j| = d |W(z)|, where W(z) = (1/d) sum_j 1/(1-conj(w_j) z)
(note sum_j A_j = d conj(W(z)) on T).

W is holomorphic in the open disc U, continuous on the closed disc up to finitely many points of T, W(0) = 1 and Re W >= 1/2.

Step 2 (subordination). phi = 1 - 1/W is holomorphic in U, phi(0) = 0, and |phi| <= 1 because |W-1|^2 = |W|^2 - 2 Re W + 1 <= |W|^2. By Schwarz
|phi(z)| <= |z| < 1. Also W = 1/(1-phi). Fix a real number s and put u(z) = max(log(1/|1-z|) - s, 0) on the closed disc without the
point 1. u is continuous, >= 0 and subharmonic in U. Let v be the Poisson integral of u|_T (integrable). Then u <= v in U: for r < 1 the function
u(rz) is at most the Poisson integral of t -> u(re^{it}); from |1-e^{it}| <= |1-re^{it}| + (1-r) <= 2|1-re^{it}| we get
0 <= u(re^{it}) <= max(l(t) + log 2 - s, 0), so dominated convergence (r -> 1) gives u <= v. As v∘phi is harmonic in U, for 0 < r < 1

(1/2pi) int_T max(log|W(re^{it})| - s, 0) dt = (1/2pi) int_T u(phi(re^{it})) dt <= (1/2pi) int_T v(phi(re^{it})) dt = v(phi(0)) = v(0).

With r -> 1 (Fatou):  int_T max(log|W(e^{it})| - s, 0) dt <= int_{-pi}^{pi} max(l(t) - s, 0) dt for every real s.   (2.1)

Step 3 (rearrangement). Take s = l(a). Since l is even and decreasing on (0,pi], the function max(l-s,0) is l-s for |t| < a and 0 for a <= |t| <= pi.
Hence, by (2.1) and |E| = 2a,

int_E log|W| dt <= s|E| + int_T max(log|W|-s,0) dt <= 2as + int_{-a}^{a} (l(t)-s) dt = int_{-a}^{a} l(t) dt = 2a k(a).

With Step 1, int_E log|f'/f| dt <= |E|(log d + k(a)), which is the assertion. QED

(For E = T this is Mahler's inequality M(f') <= d M(f), because k(pi) = 0.)

**Lemma 2.2.** Let psi(t) = log((t/2)/sin(t/2)) for 0 < t < 2pi and h(a) = (1/a) int_0^a psi(t)dt. Then for 0 < a <= pi:
(i) a K(a) = e^{1+h(a)}; (ii) h and a K(a) are increasing, and pi K(pi) = pi; in particular 1 <= K(a) <= pi/a;
(iii) L -> log L - 1 - h(L/2) is increasing on (0,2pi]; at L = 2.8 it is > 0, at L = pi it is > 0.11.

*Proof.* (i) l(t) = -log t + psi(t) on (0,pi] and (1/a) int_0^a (-log t)dt = 1 - log a, so k(a) = 1 - log a + h(a).
(ii) x/sin x is increasing on (0,pi), so psi is increasing, hence so is its mean h, and so is aK(a) by (i). By the classical value
int_0^{pi} log(2 sin(t/2))dt = 0 we have k(pi) = 0, K(pi) = 1. K >= 1 because k(a), the mean of a decreasing function over (0,a), is decreasing in a,
so k(a) >= k(pi) = 0.
(iii) h'(a) = (psi(a)-h(a))/a <= psi(a)/a, as h >= 0. So the derivative of the function is 1/L - h'(L/2)/2 >= (1-psi(L/2))/L >= (1-log(pi/2))/L > 0.

L = 2.8: from sin(x)/x = prod_k (1-x^2/(k^2 pi^2)) we have log(x/sin x) = sum_{m>=1} zeta(2m)x^{2m}/(m pi^{2m}) = x^2/6 + x^4/180 + x^6/2835 + r(x), and for
0 < x <= 0.7 the rest r(x) is at most (zeta(8)/4)(x/pi)^8/(1-(x/pi)^2) < 2*10^{-6}. With x = t/2 and averaging over 0 < t < 1.4:
h(1.4) <= 1.4^2/72 + 1.4^4/14400 + 1.4^6/1270080 + 2*10^{-6} < 0.02723 + 0.00027 + 0.00001 + 0.00001 = 0.02752, and log 2.8 - 1 > 0.0296.

L = pi: -log(2 sin(t/2)) = sum_{j>=1} cos(jt)/j, integrated: int_0^{pi/2} l(t)dt = sum_{j>=1} sin(j pi/2)/j^2 = 1 - 1/9 + 1/25 - ... = G = 0.91596559...
(Catalan's constant). So k(pi/2) = 2G/pi and by (i) h(pi/2) = 2G/pi - 1 + log(pi/2). Therefore
log pi - 1 - h(pi/2) = log 2 - 2G/pi = 0.693147... - 0.583121... = 0.110025... > 0.11. QED

## 3. Coefficient bound (induction)

**Proposition 3.1.** Let m_1 < ... < m_n be integers, P(z) = sum_{j=1}^n a_j z^{m_j} with all a_j != 0, E in T measurable, |E| = 2a > 0, and
M = exp((1/|E|) int_E log|P|dt). Then |a_j| <= binom(n-1,j-1) K(a)^{n-1} M for 1 <= j <= n. Consequently

sup_T|P| <= sum_j |a_j| <= (2K(a))^{n-1} exp((1/|E|) int_E log|P| dt).   (3.1)

*Proof.* Write K = K(a). Induction on n. For n = 1, |P| = |a_1| on T. Let n >= 2 and let the claim be true for n-1 terms (and the same E).
Put d = m_n - m_1 >= 1.

(A) f(z) = z^{-m_1}P(z) is a polynomial of degree d with |f| = |P| on T, and f'(z) = sum_{j=2}^n (m_j-m_1)a_j z^{m_j-m_1-1} has exactly n-1 terms; the
term with a_j is its (j-1)-st one. The induction hypothesis for f' and Lemma 2.1 for f give

(m_j-m_1)|a_j| <= binom(n-2,j-2) K^{n-2} exp((1/|E|) int_E log|f'|) <= binom(n-2,j-2) K^{n-1} d M.   (3.2)

This holds for j >= 2, and trivially for j = 1 (0 <= 0, with binom(n-2,-1) = 0).

(B) g(z) = sum_j conj(a_j) z^{m_n-m_j} is a polynomial of degree d, and on T |g(z)| = |sum_j a_j z^{m_j-m_n}| = |P(z)|. The term with a_j is the (n-j)-th one
of g' (j <= n-1). As in (A), using binom(n-2,n-j-1) = binom(n-2,j-1),

(m_n-m_j)|a_j| <= binom(n-2,j-1) K^{n-1} d M,   (3.3)

for j <= n-1, and trivially for j = n.

Add (3.2) and (3.3): the left sides add up to d|a_j|, the binomial coefficients to binom(n-1,j-1). Divide by d. Summation over j gives (3.1). QED

(For E = T, K = 1 this is the known inequality |a_j| <= binom(n-1,j-1) M(P) for the Mahler measure of a sum of n monomials, Akhtari and Vaaler 2019;
see Section 8. What is added here is the arbitrary set E, i.e. Lemma 2.1.)

## 4. Proof of M6 (c) and M6 (a)

**Reductions.** If some a_j vanish, let n' < n be the number of non-zero ones. If n' = 0 both sides are 0 (exp(-infinity) = 0). If n' >= 1 the claim for n'
implies the claim for n, because C|I|/|E| >= 1 for C = 2, 4, 4e^{-0.11}. So let all a_j != 0. Put P(z) = sum_j a_j z^{m_j}, L = D|I|, I* = {Dx : x in I},
E* = {Dx : x in E}. Then |p(x)| = |P(e^{iDx})|, sup_R|p| = sup_T|P|, |E*|/|I*| = |E|/|I|, |I*| = L, and the mean of log|p| over E is the mean of
log|P(e^{it})| over E*. We write mean_E log|p| for it.

**Case L <= 2pi.** t -> e^{it} is injective on I* (up to one end point), so E* may be regarded as a subset of T of measure 2a = |E*| <= L. By (3.1)

sup_R|p| <= (2K(a))^{n-1} exp(mean_E log|p|), and by Lemma 2.2 (i), (ii), as a <= L/2,

2K(a) = 2e^{1+h(a)}/a <= 2e^{1+h(L/2)}/a = (4|I|/|E|) * e^{1+h(L/2)}/L.   (4.1)

(the last step is 2/a = 4/|E*| = 4|I|/(L|E|)).

*(c)*: L = 2pi. By Lemma 2.2, e^{1+h(pi)} = pi K(pi) = pi, so 2K(a) <= (4|I|/|E|) * pi/(2pi) = 2|I|/|E|. This proves M6 (c).

*(a) for 2.8 <= L <= 2pi*: by Lemma 2.2 (iii), log L - 1 - h(L/2) > 0, i.e. e^{1+h(L/2)} <= L, so 2K(a) <= 4|I|/|E|. For pi <= L <= 2pi the same function is
> 0.11, i.e. e^{1+h(L/2)} <= e^{-0.11}L, so 2K(a) <= 4e^{-0.11}|I|/|E|.

**Case L > 2pi.** Let C = 4e^{-0.11} and N = ceil(L/(2pi)) >= 2. Cut I into N intervals I_1,...,I_N of length |I|/N. Then D|I_k| = L/N <= 2pi, and
N < L/(2pi) + 1 < L/pi gives L/N > pi. Let E_k = E∩I_k and let J be the set of k with |E_k| > 0. By the case already treated (interval I_k, set E_k,
constant C), for every k in J

log sup_R|p| <= (n-1) log( C|I|/(N|E_k|) ) + (1/|E_k|) int_{E_k} log|p|dx.

Multiply by |E_k|/|E| and add over k in J (these weights have sum 1). Since log is concave,

sum_{k in J} (|E_k|/|E|) log( C|I|/(N|E_k|) ) <= log( sum_{k in J} C|I|/(N|E|) ) <= log( C|I|/|E| ).

So log sup_R|p| <= (n-1) log(C|I|/|E|) + (1/|E|) int_E log|p|dx. As C < 4, this proves M6 (a) in all cases. QED

In all cases we have even proved the bound for sum_j|a_j| instead of sup_R|p| (the case L > 2pi works word by word with sum_j|a_j|).

## 5. Growth and zeros of q in H_Lambda

**Normalisation.** |I| = 1. The maps q(x) -> q(x+b) and q(x) -> e^{-icx}q(x) (b, c real) change neither |q| (up to the translation) nor S, n, m, and carry
H_Lambda onto H_Lambda and H_{Lambda-c}. So we assume: the end points of I are -1/2 and 1/2, and Lambda lies in [-S/2, S/2]. All q in H_Lambda are entire.
For 0 != q in H_Lambda put M_I = sup_I|q|, and for rho > 0 put q_rho(x) = max{|q(z)| : z complex, |z-x| <= rho}, a continuous function of x.

**Lemma 5.1 (growth).** |q(z)| <= (5(1+|z|))^{n-1} e^{S|Im z|/2} M_I for all complex z.

*Proof.* Real x, |x| > 1/2: the smallest interval containing I and x has length |x|+1/2. Black box 1 gives |q(x)| <= (4|x|+2)^{n-1}M_I <= (sqrt(20)|x+i|)^{n-1}M_I
(Cauchy-Schwarz: 4|x|+2 <= sqrt(16+4) sqrt(x^2+1)). For |x| <= 1/2 this is trivial. In the half plane Im z >= 0 consider
g(z) = q(z)e^{iSz/2}(z+i)^{-(n-1)}. q is a linear combination of z^r e^{i lambda z} with r <= n-1, |lambda| <= S/2; there |e^{i(lambda+S/2)z}| = e^{-(lambda+S/2)Im z} <= 1 and
|z|^r <= |z+i|^r <= |z+i|^{n-1}. So g is bounded in the closed half plane, continuous there and holomorphic inside; by the Phragmen-Lindelöf principle
|g| <= sup_R|g| <= 20^{(n-1)/2}M_I. As |z+i| <= 1+|z| and sqrt(20) < 5, the claim follows for Im z >= 0. For Im z <= 0 use q(z)e^{-iSz/2}(z-i)^{-(n-1)}. QED

**Lemma 5.2 (factorisation).** Let B = 4(n+S) and let x_0 in [-1/2,1/2] satisfy |q(x_0)| = M_I. Let zeta_1,...,zeta_N be the zeros of w -> q(x_0+w) in |w| <= 2, with
multiplicity, b_j(w) = 4(w-zeta_j)/(16-conj(zeta_j)w) and H(w) = q(x_0+w)/prod_j b_j(w). Then N <= B/log 2, and
| log|H(w)| - log|H(w')| | <= 12B|w-w'| for |w|, |w'| <= 5/4.

*Proof.* For |w| <= 4 we have |x_0+w| <= 9/2, |Im w| <= 4, so by Lemma 5.1 |q(x_0+w)| <= (27.5)^{n-1}e^{2S}M_I <= e^B M_I (log 27.5 < 3.4). As |b_j| = 1 on |w| = 4, H is
holomorphic on |w| <= 4 with |H| <= e^B M_I, and H has no zeros in |w| <= 2. zeta_j != 0 and |b_j(0)| = |zeta_j|/4 <= 1/2, so |H(0)| >= 2^N M_I. Hence 2^N <= e^B.
U(w) = B + log M_I - log|H(w)| is >= 0 and harmonic in a neighbourhood of |w| <= 2, and U(0) <= B. By Harnack U(w) <= ((2+|w|)/(2-|w|))U(0) <= (13/3)B for
|w| <= 5/4, and |grad U(w)| <= (2/r)U(w) with r = 3/4 (a non-negative harmonic function in the disc of radius r about w), so |grad U| <= (8/3)(13/3)B < 12B. QED

**Lemma 5.3 (discs around most points).** Let C_1 = 64, 0 < rho <= 1/4, 0 != q in H_Lambda. Then

int_I log( q_rho(x)/|q(x)| ) dx <= C_1 (n+S) rho log(e/rho).

*Proof.* The integrand is >= 0. Let x in I, q(x) != 0, |z-x| <= rho, w = x-x_0, w' = z-x_0. Then |w| <= 1, |w'| <= 5/4 and |w-w'| <= rho. By Lemma 5.2
log|H(w')/H(w)| <= 12 B rho. For every j

|b_j(w')/b_j(w)| = (|w'-zeta_j|/|w-zeta_j|) * (|16-conj(zeta_j)w|/|16-conj(zeta_j)w'|) <= (1+rho/|w-zeta_j|)(1+2rho/(16-5/2)) <= (1+rho/|w-zeta_j|) e^{rho/6}.

Hence log(q_rho(x)/|q(x)|) <= 12B rho + N rho/6 + sum_{j=1}^N log(1+rho/|x-x_0-zeta_j|).

With t_j = x_0 + Re zeta_j we have |x-x_0-zeta_j| >= |x-t_j|. The function s -> log(1+rho/|s|) is even and decreasing in |s|, so its integral over an interval
of length 1 is largest when the interval is centred at 0. Therefore

int_I log(1+rho/|x-x_0-zeta_j|)dx <= 2 int_0^{1/2} log(1+rho/s)ds <= 2 [ rho int_0^1 log(1+1/v)dv + int_rho^{1/2} (rho/s) ds ]
= 2 rho [2 log 2 + log(1/(2rho))] = 2 rho log(2/rho) <= 2 rho log(e/rho).

As log(e/rho) >= 1 and N <= B/log 2 <= 1.45 B, the whole integral is at most (12B + N/6 + 2N) rho log(e/rho) <= (12 + 3.15) B rho log(e/rho)
<= 16 B rho log(e/rho) = 64(n+S) rho log(e/rho). QED

**Corollary 5.4 (good points).** Let E in I be measurable, |E| = delta > 0, 0 < eta < 1, and A = exp( C_1(S+n) rho log(e/rho)/(eta delta) ). The set
F = {x in E : q(x) != 0, q_rho(x) <= A|q(x)|} is measurable and |F| >= (1-eta)delta.
Indeed on E\F (up to the finitely many zeros of q) the integrand of Lemma 5.3 is > log A, so |E\F| log A <= C_1(n+S) rho log(e/rho), i.e. |E\F| <= eta delta.

## 6. Proof of M7

We prove M7 with C_1 = 64. Normalisation as in Section 5; q != 0. Let Lambda_2 = (mu_1,...,mu_m), |mu_j| <= S/2, T_0 = id, T_k = prod_{j=1}^k (d/dx - i mu_j).

**(6.1) T_m q lies in H_{Lambda_1}.** (d/dx - i mu)(x^r e^{i lambda x}) = (i(lambda-mu)x^r + r x^{r-1})e^{i lambda x}: the degree of the polynomial factor of e^{i lambda x} does not grow, and
it drops by one if mu = lambda. If lambda occurs a times in Lambda_1 and b times in Lambda_2, the factor of e^{i lambda x} in q has degree < a+b, so in T_m q degree < a
(it is 0 if a = 0).

**(6.2) Reconstruction.** Put phi_0(x) = e^{i mu_1 x}, phi_k(x) = int_0^x phi_{k-1}(s)e^{i mu_{k+1}(x-s)}ds (1 <= k <= m-1). By induction |phi_k(x)| <= |x|^k/k! for real x. For real x, y

q(x) = sum_{k=0}^{m-1} (T_k q)(y) phi_k(x-y) + int_y^x phi_{m-1}(x-t) (T_m q)(t) dt.

*Proof by induction on m.* m = 1 is the solution formula of q' - i mu_1 q = T_1 q. Step m -> m+1: insert
(T_m q)(t) = e^{i mu_{m+1}(t-y)}(T_m q)(y) + int_y^t e^{i mu_{m+1}(t-s)}(T_{m+1}q)(s)ds into the integral. The first term gives (T_m q)(y)phi_m(x-y) (substitute s = x-t); the
second gives, after exchanging the integrations, int_y^x (T_{m+1}q)(s) [int_s^x phi_{m-1}(x-t)e^{i mu_{m+1}(t-s)}dt] ds = int_y^x phi_m(x-s)(T_{m+1}q)(s)ds.

**(6.3) Cauchy estimate.** Let b = e(S/(2m)+1/rho). For real y and 0 <= k <= m:  |T_k q(y)|/k! <= b^m q_rho(y).

*Proof.* Expanding T_k and using |mu_j| <= S/2 and |q^{(l)}(y)| <= l! rho^{-l} q_rho(y) (Cauchy),

|T_k q(y)|/k! <= (1/k!) sum_{l=0}^k binom(k,l)(S/2)^{k-l} l! rho^{-l} q_rho(y) = rho^{-k} sum_{i=0}^k (v^i/i!) q_rho(y),  v = S rho/2  (i = k-l).

For i <= k <= m, v^i = (v/m)^i m^i <= (1+v/m)^m m^i, so the sum is <= (1+v/m)^m sum_i m^i/i! <= (1+v/m)^m e^m. Since rho < 1, rho^{-k} <= rho^{-m}, and
rho^{-m}(1+v/m)^m e^m = (e(1/rho + S/(2m)))^m = b^m.

**(6.4) End of the proof.** Let A and F be as in Corollary 5.4 and s = sup_E|q|. For y in F: q_rho(y) <= A|q(y)| <= As, so by (6.3)
|T_k q(y)| <= k! b^m A s for 0 <= k <= m. F is measurable, F in E, |F| >= (1-eta)delta > 0, and T_m q is in H_{Lambda_1}; the hypothesis gives

sup_I|T_m q| <= G sup_F|T_m q| <= G m! b^m A s.

Fix one y in F. For x in I we have |x-y| <= 1 and the segment from y to x lies in I. By (6.2)

|q(x)| <= sum_{k=0}^{m-1} |T_k q(y)|/k! + (1/m!) sup_I|T_m q| <= m b^m A s + G b^m A s <= (m+1) G b^m A s,   as G >= 1.

This is M7: sup_I|q| <= (m+1)G(e(S/(2m)+1/rho))^m exp(C_1(S+n)rho log(e/rho)/(eta delta)) sup_E|q|, C_1 = 64. QED

## 7. Proof of M6 (b)

**Scaling.** Replace x by |I|x. Then |I| = 1, the spread is S <= s_0 n, the step D of the progression satisfies D >= pi, delta = |E| >= delta_0.

**Order of the constants** (s_0, delta_0 given; C_1 = 64):
1. eta = 1/200, so log(1/(1-eta)) < 0.006.
2. rho in (0,1/4] with C_1(s_0+1) rho log(e/rho)/(eta delta_0) <= 1/100; possible because rho log(e/rho) -> 0 for rho -> 0.
3. kappa_* in (0,1/100] with x log( e(s_0/(2x)+1/rho) ) <= 1/100 for all 0 < x <= kappa_*; possible because the left side tends to 0 for x -> 0.
4. n_0 = 650; then log(n+1) <= n/100 for n >= n_0 (true for n = 650: 6.479 < 6.5, and n/100 - log(n+1) increases for n >= 99).

Let n >= n_0 and let Lambda be as in (b). Let Lambda_1 be the list of the elements that are different elements of c_0+DZ, Lambda_2 the list of the remaining
elements, m = |Lambda_2| <= kappa_* n, n_1 = n-m >= 0.99 n. Let q in H_Lambda.

**Case m = 0.** H_Lambda consists of the sums in (a), and exp(mean_E log|q|) <= sup_E|q|. By (a) with D|I| >= pi, sup_I|q| <= e^{-0.11(n-1)}(4/delta)^{n-1}sup_E|q|, and
0.11(n-1) >= n/20 for n >= 2.

**Case m >= 1.** Let g in H_{Lambda_1} and F in E measurable, |F| >= (1-eta)delta. Again by (a), now with n_1 terms and the set F,

sup_I|g| <= (4e^{-0.11}/|F|)^{n_1-1} sup_F|g| <= G sup_F|g|,   G = ( 4e^{-0.11}/((1-eta)delta) )^{n_1-1} >= 1.

So the hypothesis of M7 holds. M7 gives sup_I|q| <= Q sup_E|q|, where log Q is the sum of the following four terms; put x = m/n in (0,kappa_*]:

- log(m+1) <= log(n+1) <= 0.01 n;
- log G <= (n-1) log(4/delta) - 0.11(n_1-1) + 0.006 n   (4/delta > 1 and n_1 <= n), and 0.11(n_1-1) >= 0.1089 n - 0.11;
- m log(e(S/(2m)+1/rho)) <= n * x log(e(s_0/(2x)+1/rho)) <= 0.01 n;
- C_1(S+n) rho log(e/rho)/(eta delta) <= C_1(s_0+1) n rho log(e/rho)/(eta delta_0) <= 0.01 n.

Together log Q <= (n-1) log(4/delta) + 0.036 n - 0.1089 n + 0.11 = (n-1) log(4/delta) - 0.0729 n + 0.11 <= (n-1) log(4/delta) - n/20, because 0.0229 n >= 0.11 for
n >= 5. Undoing the scaling, sup_I|q| <= e^{-n/20}(4|I|/|E|)^{n-1} sup_E|q|. QED

## 8. Remarks, sharpness, literature used, what was not checked

**What is used.** M6 (a), (c): nothing but Sections 2-4 (no black box). M7: only black box 1, and only in Lemma 5.1; there any absolute constant instead of 4
would do and would only change C_1. Black boxes 2 and 3 are not needed. M6 (b): (a) and M7.

**Sharpness.** For P(z) = (1-z)^{n-1} and E = {|t| < a} we have sup_T|P| = 2^{n-1} and mean_E log|P| = -(n-1)k(a), so (3.1) is an equality, for every n and a. Hence:
- for D|I| = L <= 2pi the best constant in place of 4 in M6 (a) (geometric mean on the right side, all E in I) is exactly 2K(L/2) = 4e^{1+h(L/2)}/L, for
  every n >= 2: it suffices by (4.1), and it is necessary by p = (1-e^{iDx})^{n-1}, I centred at 0, E = I;
- it is <= 4 if and only if L >= L_0 = 2.7937... (numerical value), so 2.8 is almost the smallest possible number for this form of the inequality;
- at L = pi it is 4e^{-(log 2 - 2G/pi)} = 4e^{-0.110025...}, at L = 2pi it is 2: the numbers 0.11 and 2 are also best possible in this sense.
This concerns the form with the geometric mean; I did not study whether sup_E|p| on the right side allows smaller constants.

**The exponential factor in M7 is needed.** n = 2, m = 1, Lambda_1 = {0}, G = 1, q = 1 - e^{i mu x}, mu -> 0, I = [0,1], E = [0,delta]: sup_I|q|/sup_E|q| -> 1/delta, while
the bound without the exponential factor stays at 2e(1/rho + mu/2).

**Not checked.** Black box 1 itself (used as given) and the question of priority. The numerical values L_0 and those of Section 1 are floating point values; the proof
needs only the two inequalities at L = 2.8 and L = pi in Lemma 2.2 (iii), which are derived there.

**Literature** (published results; none is needed as a black box):
- S. Akhtari, J. D. Vaaler, Lower bounds for Mahler measure that depend on the number of monomials, Int. J. Number Theory (2019), arXiv:1810.12413, Theorem 1.1: a
  non-zero polynomial c_0 z^{m_0} + ... + c_N z^{m_N}, m_0 < ... < m_N, satisfies |c_j| <= binom(N,j) M(P). This is the case E = T of Proposition 3.1. I knew this
  theorem and the idea of differentiating from both ends from the literature; the exact statement was looked up after the proof was written.
- K. Mahler: M(f') <= deg(f) M(f), the case E = T of Lemma 2.1. The reflection of zeros in Step 1 is the usual one from Bernstein's inequality; Step 2 is Littlewood's
  subordination principle, Step 3 the usual passage from truncations to rearrangements.
- Standard tools: Jensen/Blaschke factors, Harnack, Phragmen-Lindelöf for bounded functions, Cauchy's estimates.
