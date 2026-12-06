# Blind reconstruction 3 (level 1) — Lemma 4.7: P{Dep(a_0) > K} >= e^{-2K}/600 for K >= 9

Reconstructor: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusion were given).
Sources read: `targets/ROLES.md`; `NOTE.md` §§1–3 only; the companion paper `paper/gef-basins/main.tex` (§2 preliminaries,
§6: Palm expectations, Lemma `meas`, Lemma `mtp`, Proposition `palm`). **Not opened:** `paper/gradient-curve-tail/`,
`constructor_A.md`, `audit_hostile.md`, `blind_reconstruction*.md` (other than this file), `AUDIT.md`, any code in the target.
Consequently no line-by-line comparison with the written proof was possible; the verdict below is on the *claim* (and on the
route suggested in the task message). Scratch code: `/tmp/br3/` (not saved in the repository). Status: COMPLETE (2026-12-06, about 35 minutes).

**Verdict: VALID.** The claim holds, with room: for every K >= 9, P{Dep(a_0) > K} >= e^{-2K}/347, and
P{Dep(a_0) > K} >= e^{-2K}/15.02 for K >= 10.57. The exponent **2** is correct and sharp: an independent elementary argument gives
P{Dep(a_0) > K} <= 1010 e^{-2K} (K >= 9), consistent with the companion upper bound 14620 e^{-2K} stated in the task. The
quadratic limit model predicts that e^{2K} P{Dep(a_0) > K} oscillates log-periodically in [4.92, 5.63] (mean 5.29) for large K
(§6), confirmed by Monte Carlo (§7: 5.288 averaged over K in [6, 24]; 5.68 +- 0.24 at K = 9).
**Caveat on the suggested route:** the estimate "min_{|z|=rho(0)} U <= log(Cs) + O(1), i.e. Dep >= log(1/s) - C" is true but
loses a factor 2 and only yields e^{-4K}. The correct estimate is |g| <= C s^2 on the circle (both the radius and the slope are
O(s)), i.e. **Dep >= 2 log(1/s) - C**, which yields e^{-2K}. If the written proof literally uses Dep >= log(1/s) - C, it proves
only e^{-4K}/const and needs the fix of §2(vi).

---

## 0. Statement reconstructed

- f(z) = sum_{k>=0} xi_k z^k/sqrt(k!), U = log|f| - |z|^2/2, grad U = conj(f'/f) - z (identifying C with R^2,
  <a,b> = Re(a conj b)).
- C(a,rho): for all z in closed D(a,rho) \ {a}: f(z) != 0 and <grad U(z), z-a> >= |grad U(z)| |z-a| / 2 > 0.
- rho(a) = largest 2^{-j} <= 1/2 (j >= 1) with C(a,2^{-j}); Dep(a) = -min_{|z-a| = rho(a)} U(z).
- a_0 = sink of the basin containing 0 (a.s. well defined, NSV Thm 1.2 / companion (N2)).
- **Claim (Lemma 4.7).** For every K >= 9: P{Dep(a_0) > K} >= e^{-2K}/600.

A useful reformulation. For a simple zero at 0 write g(z) = z gt(z), gt(0) = g'(0) != 0, q(z) = z gt'(z)/gt(z) and

    W(z) := z g'(z)/g(z) - |z|^2 = 1 + q(z) - |z|^2 .

Since grad U = conj(g'/g) - z, we get (grad U)(z) conj(z) = conj(z g'/g) - |z|^2 = conj(W) (the |z|^2 is real), so
<grad U(z), z> = Re W(z) and |grad U(z)| |z| = |W(z)|. Hence **C(0,r) <=> g has no zero in closed D(0,r) \ {0} and W(z) lies in
the closed sector S = {Re w >= |w|/2} = {|arg w| <= pi/3}, with W(z) != 0, for all 0 < |z| <= r.** C(0,r) is monotone in r,
W(z) -> 1 as z -> 0, so rho(0) is well defined (positive) whenever 0 is a simple zero.

## 1. The Palm identity E Phi(T_{a_0} f) = E[|xi_1|^2 Phi(g)], g = sum_{k>=1} xi_k z^k/sqrt(k!)

**Step 1 (companion paper).** Prop. `palm` of `paper/gef-basins/main.tex`: for every Borel phase-invariant phi >= 0,
E phi(T_{a_0} f) = E^0_Z[phi] := pi E sum_{a in Z_f cap Q} phi(T_a f) (Q = [0,1)^2, lambda_Z = 1/pi). Its proof uses the mass
transport principle (Lemma `mtp`), the measurability Lemma `meas`(d), and that all basins have area pi (NSV Thm 1.2). I re-read
the proof: mu_f(E) = sum_a phi(T_a f) int 1_E(a,z) 1_{B(a)}(z) dz is covariant (T_{a-w} T_w = c T_a, |c| = 1, phase invariance),
mu_f(Q x C) = pi sum_{a in Q} phi(T_a f), mu_f(C x Q) = int_Q phi(T_{a_z} f) dz, and E phi(T_{a_z} f) = E phi(T_{a_0} f) by
stationarity. Correct.

**Step 2 (Kac–Rice with marks; standard, re-derived).** The companion paper does not state the size-biased description, so I
derive it (it is the usual Palm description of GAF zeros; formally an instance of the weighted Rice formula
[Azaïs–Wschebor 2009, Thm 6.4], which the companion paper also uses). Let phi: H -> [0,inf) be bounded continuous and
psi in C_c(C), psi >= 0. Put F = T_z f (law gamma, coefficients xi'_k
i.i.d. standard). Then f(z) = e^{|z|^2/2} F(0) and f'(z) = e^{|z|^2/2}(F'(0) + conj(z) F(0)). The Kac–Rice formula with a mark
(area formula for the holomorphic map f, applied to Phi(z) = psi(z) phi(T_z f), with the approximate identity
chi_eps = (pi eps^2)^{-1} 1_{D(0,eps)}; a.s. all zeros are simple, and Jensen's formula gives uniform integrability of the
number of w-points in supp psi for |w| <= 1) gives

    E sum_{a in Z_f} psi(a) phi(T_a f) = int psi(z) p_{f(z)}(0) E[ |f'(z)|^2 phi(T_z f) | f(z) = 0 ] dz
                                      = int psi(z) (pi e^{|z|^2})^{-1} e^{|z|^2} E[ |xi'_1|^2 phi(F) | xi'_0 = 0 ] dz
                                      = (1/pi) E[ |xi_1|^2 phi(g) ] int psi .

(The conditioning on xi'_0 = 0 is canonical: xi'_0 is independent of (xi'_k)_{k>=1}, and F given xi'_0 = 0 is g.) Letting
psi increase to 1_Q, E^0_Z[phi] = pi (1/pi) E[|xi_1|^2 phi(g)] = E[|xi_1|^2 phi(g)]. Both sides are finite Borel measures on
the Polish space H (mass 1 for phi = 1, since E|xi_1|^2 = 1) that agree on bounded continuous functions, hence on all Borel
phi >= 0. Combining with Step 1:

    E Phi(T_{a_0} f) = E[ |xi_1|^2 Phi(g) ]  for every Borel phase-invariant Phi >= 0.      (P)

Under the weight |xi_1|^2 only the law of xi_1 changes: |xi_1| has density 2 s^3 e^{-s^2} (instead of 2 s e^{-s^2}), its phase
is uniform, and xi_1, xi_2, (xi_k)_{k>=3} stay independent.

**Step 3 (the functional).** Let Phi_K(g) = 1{g(0) = 0, g'(0) != 0, Dep_g(0) > K}. It depends only on U_g (phase invariant).
It is Borel: g -> gt = g/z is continuous on the closed set {g(0) = 0}; on the open set {min_{|z|<=r} |gt| > 0}, W is jointly
continuous, so {C(0,r)} = {g(0)=0, g'(0)!=0, min_{|z|<=r}|gt| > 0, min_{|z|<=r}(Re W - |W|/2) >= 0, min_{|z|<=r}|W| > 0} is
Borel; {rho(0) = 2^{-j}} = C(0,2^{-j}) \ C(0,2^{-j+1}) (j >= 2), {rho(0) = 1/2} = C(0,1/2); on each of these sets Dep is a
minimum over a fixed circle of a continuous function. Covariance: U_{T_a f} = U_f(. + a), so Dep_f(a) = Dep_{T_a f}(0), and
a_0 is a.s. a simple zero. Hence by (P):

    P{Dep(a_0) > K} = E[ |xi_1|^2 1{Dep_g(0) > K} ].                                        (1)

## 2. Deterministic lemma (the heart of the lower bound)

Notation: s = |xi_1|, R(z) = sum_{k>=3} xi_k z^k/sqrt(k!), T = sum_{k>=3} |xi_k|/sqrt(k!), h(z) = xi_1 z + xi_2 z^2/sqrt2, so
g = h + R.

**Lemma A.** Assume 0 < s <= 1/250, |xi_2| >= 1, T <= 10. Then

    rho(0) < (2/3)|z*| = (2 sqrt2/3) s/|xi_2|   and   Dep_g(0) > 2 log(1/s) - c_A,
    c_A := log[ sqrt2 (10/9 + (16/27)(10/250)) ] = log 1.604871 = 0.473043 .

*Proof.* (i) For |z| <= 1/2: |R(z)| <= T|z|^3, and |R'(z)| <= sum_{k>=3} k|xi_k||z|^{k-1}/sqrt(k!) <= |z|^2 T max_{k>=3} k 2^{-(k-3)}
= 3T|z|^2.

(ii) Put z* = -sqrt2 xi_1/xi_2, so h(z) = (xi_2/sqrt2) z (z - z*), |z*| = sqrt2 s/|xi_2| <= sqrt2/250, and z_1 = (2/3) z*. Then
h(z_1) = (xi_2/sqrt2)(2/3)(-1/3) z*^2 = -(sqrt2/9) xi_2 z*^2, h'(z_1) = xi_1 + sqrt2 xi_2 z_1 = xi_1 - (4/3) xi_1 = -xi_1/3, and
using xi_1 = -xi_2 z*/sqrt2: z_1 h'(z_1) = -(2/9) xi_1 z* = (sqrt2/9) xi_2 z*^2 = **-h(z_1)**. (In the quadratic model the point
z_1 has W = -1, deep outside the sector.)

(iii) Relative errors at z_1 (|z_1| <= 1/2):
delta_2 := |R(z_1)|/|h(z_1)| <= T(8/27)|z*|^3 / ((sqrt2/9)|xi_2||z*|^2) = (8/3) T s/|xi_2|^2 <= (8/3)(10)(1/250) = 0.10667;
delta_1 := |z_1 R'(z_1)|/|h(z_1)| <= 3T(8/27)|z*|^3 / ((sqrt2/9)|xi_2||z*|^2) = 8 T s/|xi_2|^2 <= 0.32.

(iv) So g(z_1) = h(z_1)(1 + e_2) != 0 and z_1 g'(z_1) = -h(z_1)(1 - e_1) with |e_i| <= delta_i, whence
Re(z_1 g'(z_1)/g(z_1)) = -Re[(1 - e_1)(1 + conj e_2)]/|1 + e_2|^2 <= -(1 - delta_1 - delta_2 - delta_1 delta_2)/(1 + delta_2)^2
<= -0.5392/1.2263 < 0.

(v) Therefore <grad U(z_1), z_1> = Re W(z_1) = Re(z_1 g'/g)(z_1) - |z_1|^2 < 0, so C(0,rho) fails for every rho >= |z_1|; hence
rho(0) < |z_1| = (2/3)|z*|.

(vi) On the circle |z| = rho := rho(0) (rho <= 1/2):
|g(z)| <= s rho + (|xi_2|/sqrt2) rho^2 + T rho^3
       < (2 sqrt2/3) s^2/|xi_2| + (4 sqrt2/9) s^2/|xi_2| + (16 sqrt2/27) T s^3/|xi_2|^3
       <= sqrt2 s^2 [10/9 + (16/27)(10/250)] = 1.604871 s^2      (|xi_2| >= 1, T <= 10, s <= 1/250).
**The bound is O(s^2), not O(s):** the radius is O(s) *and* |g(z)|/|z| <= s + |xi_2| rho/sqrt2 + T rho^2 = O(s) there.
Hence U(z) <= log|g(z)| < 2 log s + c_A on the whole circle, and Dep_g(0) = -min U >= -max U > 2 log(1/s) - c_A. QED

*Variant (no derivative bound).* Rouché on |z - z*| = |z*|/4 (|R| <= T(5/4)^3|z*|^3 < (|xi_2|/sqrt2)(3/16)|z*|^2 <= |h| there,
valid for s < 0.0048|xi_2|^2/T) gives a second zero within |z*|/4 of z*, so rho(0) < (5/4)|z*| and Dep > 2 log(1/s) - 1.4347.
This also suffices for the claim (see §3: for K >= 9 the binding case is the cut-off s <= 1/250, not the value of c).

## 3. Integration: the lower bound with constants

Let eps_K = min{1/250, e^{-(K + c_A)/2}}. If 0 < s < eps_K, |xi_2| >= 1, T <= 10 then Lemma A gives Dep_g(0) > 2 log(1/s) - c_A
> K. By (1) and independence of xi_1, xi_2, (xi_k)_{k>=3}:

    P{Dep(a_0) > K} >= E[|xi_1|^2 ; |xi_1| < eps_K] * P(|xi_2| >= 1) * P(T <= 10).

- E[|xi_1|^2; |xi_1| < eps] = int_0^eps 2 s^3 e^{-s^2} ds >= e^{-eps^2} eps^4/2.
- P(|xi_2| >= 1) = e^{-1}.
- E T = (sqrt(pi)/2) sum_{k>=3} (k!)^{-1/2} = 0.886227 * 0.762400 = 0.675659, so P(T <= 10) >= 1 - E T/10 >= 0.932434 (Markov).

Hence P{Dep(a_0) > K} >= 0.171512 e^{-eps_K^2} eps_K^4, and:

| range | eps_K | lower bound |
|---|---|---|
| K >= K* := 2 log 250 - c_A = 10.56988 | e^{-(K+c_A)/2} | 0.171512 e^{-2 c_A} e^{-2K} = 0.06659 e^{-2K} = **e^{-2K}/15.02** |
| 9 <= K < K* | 1/250 | 0.171509 * 250^{-4} = 4.3906e-11 >= 0.002883 e^{-18} >= **e^{-2K}/346.9** |

At K = 9 the target is e^{-18}/600 = 2.538e-11 < 4.391e-11. **So P{Dep(a_0) > K} >= e^{-2K}/347 for all K >= 9; the claim
(1/600) holds.** (With the Rouché variant, c = 1.4347: K* = 9.608, large-K constant e^{-2K}/102.9, and for 9 <= K < 9.608 the
same 4.39e-11 bound gives e^{-2K}/347; the claim still holds.) Note the role of K >= 9: it is exactly what makes the cut-off
s <= 1/250 harmless (e^{-18}/600 <= 0.1715 * 250^{-4} needs 250 <= 286.6).

## 4. Which exponent? (resolving the "??" in the task)

- Under the size-biased law P(|xi_1| < eps) = 1 - (1 + eps^2) e^{-eps^2} ~ eps^4/2.
- If one only had Dep >= log(1/s) - C (the suggested "min U <= log(Cs) + O(1)"), then Dep > K would be guaranteed only for
  s < e^{-K-C}, giving P >= c e^{-4K}: the wrong exponent.
- The correct relation is Dep ~ 2 log(1/s) (Lemma A, and the matching upper bound of §5): near 0, g ~ xi_1 z (1 - z/z*), the
  second zero is at distance |z*| ~ sqrt2 s/|xi_2|, the cone condition fails at radius 0.47509 |z*| (limit model, §6), and
  |g| ~ s * |z*| ~ s^2 on the circle. So Dep > K needs (and, for |xi_2| ~ 1, is implied by) s < e^{-K/2 + O(1)}, which has
  size-biased probability ~ e^{-2K}. **Exponent: e^{-2K}**, as claimed.

## 5. Independent upper bound (consistency with the companion bound 14620 e^{-2K})

**Lemma B.** Let 0 be a simple zero of g, s = |xi_1|, rho = rho(0), B = sum_{k>=2} (k-1) 2^{-(k-2)} |xi_k|/sqrt(k!).
(a) min_{|z|=rho} |g(z)| >= s rho/4, hence Dep_g(0) <= log(4/(s rho)) + 1/8.
(b) C(0, r_0) holds for r_0 = min(1/2, s/(4B)), hence rho >= r_0/2 (rho = 1/2 if r_0 = 1/2).

*Proof.* (a) By C(0,rho), gt is zero-free on a neighbourhood of the closed disk, q = z gt'/gt is holomorphic there, q(0) = 0 and
Re q = Re W - 1 + |z|^2 > -1. Since l(zeta) = 2 zeta/(1 - zeta) maps D onto {Re w > -1} with l(0) = 0, subordination (Schwarz
lemma for l^{-1} o q(rho .)) gives Re q(z) >= l(-|z|/rho) = -2|z|/(rho + |z|). Integrating d/dr log|gt(r e^{it})| = Re q/r from
0 to rho gives log|gt| >= log s - 2 log 2 on |z| = rho. Then U >= log(s rho/4) - rho^2/2 >= log(s rho/4) - 1/8.
(b) For 0 < |z| <= r_0: |gt(z) - xi_1| <= |z| sum_{k>=2} |xi_k| 2^{-(k-2)}/sqrt(k!) <= |z| B <= s/4 and |z gt'(z)| <= |z| B <= s/4,
so |q| <= 1/3 and |W - 1| <= 1/3 + 1/4 < sqrt3/2; the open disk D(1, sqrt3/2) lies inside the open sector |arg w| < pi/3 and
avoids 0. QED

Consequently Dep_g(0) <= log(8/s) + 1/8 if r_0 = 1/2, and Dep_g(0) <= 2 log(1/s) + log B + log 32 + 1/8 otherwise. Under the
size-biased law s is independent of B and P(s < x) <= x^4/2, so

    P{Dep(a_0) > K} <= (1/2) 8^4 e^{1/2} e^{-4K} + (1/2) e^{2(log 32 + 1/8)} E[B^2] e^{-2K}
                    = 3376.6 e^{-4K} + 1009.7 e^{-2K}        (E B^2 = 1.53588, computed exactly from E|xi|^2 = 1,
                                                              (E|xi|)^2 = pi/4),

i.e. **P{Dep(a_0) > K} <= 1010 e^{-2K} for K >= 9.** This is an independent proof that the exponent 2 is sharp, and it is
consistent with (stronger than) the companion's 14620 e^{-2K}. I did not see the companion's proof.

## 6. Limit model: the asymptotic constant

As s -> 0 with xi_2 fixed, g(z* zeta) = xi_1 z* zeta(1 - zeta) + O(s^3) and the -|z|^2 term in W is O(s^2). In the model,
W = (1 - 2 zeta)/(1 - zeta); the closest point to 0 of {W not in S} is at |zeta| = r_b = sqrt((1 - t + t^2)/(4 - 2t + t^2)) at
t = 3 - sqrt7 (W = t e^{+-i pi/3}), r_b = 0.475087 (numerically confirmed, §7). Hence rho(0) = largest dyadic below r_b |z*|, so
r := rho(0)/|z*| = r_b 2^{-{log_2(r_b |z*|)}} in (0.2375, 0.4751], and (min over |zeta| = r of |zeta(1 - zeta)| is r(1 - r))

    Dep_g(0) = 2 log(1/s) + log|xi_2| - (1/2) log 2 - log(r(1 - r)) + o(1),   -log(r(1-r)) in [1.389, 1.709).

Thus, with p(kappa) := e^{2 kappa} int_0^inf y^3 1{F(y) > kappa} dy, F(y) = -2 log y - log(r(1-r)), r = r_b 2^{-{log_2 y}}
(substitute y = r_b |z*|; the prefactor is exactly 1),

    e^{2K} P{Dep(a_0) > K} - E[ |xi_2|^2 p(K + log|xi_2| + c_0) ] -> 0,   c_0 = -2 log(r_b sqrt2) + (1/2) log 2 = 1.141939 .

p is (2 log 2)-periodic (F(y/2) = F(y) + 2 log 2); computed: p ranges over [4.021, 7.589] (a priori between
(1/4)(0.2494)^{-2} = 4.02 and (1/4)(0.1811)^{-2} = 7.62), mean 5.283. Averaging over xi_2 damps the log-periodic oscillation:
the limit curve oscillates in [4.92, 5.63] with period log 4 in K (e.g. 4.918 at K = 8, 5.316 at K = 9, 5.631 at K = 10).

## 7. Numerics (evidence only)

Code in `/tmp/br3/` (not in the repository): `dep.py` (Dep_g(0) for g = sum_{k=1}^{32} xi_k z^k/sqrt(k!): coarse polar scan
of the bad set {W not in S} outward from the rigorous safe radius of Lemma B(b), 32 radii/octave x 256 angles, fine re-check
96 x 4096 of the annulus [0.8d, d] below the candidate dyadic d, then min of U on the circle on 4096 angles + golden-section
refinement), `check_event.py`, `mc.py`, `model_const.py`, `palm_check.py`, `analyze*.py`, `cmp_model.py`. Double precision;
grid checks are evidence, not proof.

**(a) Limit model reproduced.** xi_1 = s, xi_2 = 1, rest 0: fine scan gives r_bad/|z*| = 0.47509 (theory 0.475087); Dep agrees
with the closed form 2 log(1/s) - (1/2) log 2 - log(r(1-r)) to 1e-5 for s = 1e-2 ... 1e-5.

**(b) Lemma A stress test.** 3000 random configurations in E (s log-uniform in [1e-6, 1/250], |xi_2|^2 = 1 + Exp(1), T <= 10)
and 1152 adversarial ones (s = 1/250, |xi_2| = 1, the whole budget T = 10 put into xi_3 or xi_4, 24 x 24 phases): no violation;
min over samples of Dep - (2 log(1/s) - c_A) = 1.519 (random), 1.599 (adversarial); max rho(0)/((2/3)|z*|) = 0.712 and 0.518.
(The margin ~1.5 matches the limit model: Dep - 2 log(1/s) - log|xi_2| in [1.042, 1.362) vs the proven -0.473.)

**(c) Lemma B check.** On all 60000 MC samples below: Dep <= log(4/(s rho)) + 1/8 (min slack 0.82), the combined bound of §5
(min slack 1.14), and rho >= r_0/2: no violations.

**(d) Plain MC under the size-biased law** (|xi_1|^2 ~ Gamma(2,1), n = 30000):

| K | P{Dep > K} | e^{2K} P |
|---|---|---|
| 1 | 0.4362 +- 0.0029 | 3.22 |
| 2 | 0.0944 +- 0.0017 | 5.16 |
| 3 | 0.0139 +- 0.0007 | 5.62 |
| 4 | 2.07e-3 +- 2.6e-4 | 6.2 +- 0.8 |

**(e) Importance-sampled MC** (|xi_1| log-uniform on [1e-7, 3], weight 2 s^4 e^{-s^2} log(3e7); n = 30000):

| K | P{Dep(a_0) > K} | e^{2K} P |
|---|---|---|
| 5 | 2.27e-4 | 4.99 +- 0.23 |
| 8 | 5.62e-7 | 4.99 +- 0.24 |
| **9** | **8.65e-8** | **5.68 +- 0.24** (claim: >= 1/600 = 0.00167; companion upper: <= 14620) |
| 10 | 1.25e-8 | 6.06 +- 0.30 |
| 12 | 1.80e-10 | 4.77 +- 0.21 |
| 16 | 6.25e-14 | 4.94 +- 0.22 |
| 20 | 2.33e-17 | 5.49 +- 0.27 |
| 24 | 8.56e-21 | 6.01 +- 0.30 |

Over K in [6, 24] (step 0.25) the MC mean of e^{2K} P is 5.288 vs the limit-model mean 5.288; per-K deviations from the
(log-periodic) model curve have rms 1.05 standard errors. For s < 1e-4 the samples give Dep - 2 log(1/s) - log|xi_2| in
[1.029, 1.362] (model: [1.042, 1.362) + o(1)). So **P{Dep(a_0) > K} ~ 5.3 e^{-2K}**, about 3200 times the claimed lower bound
and 2800 times below the companion upper bound.

**(f) Direct check of the Palm identity (P) for this functional.** `palm_check.py`: GEF with xi_0..xi_140; descend from 0
along the trajectories of V = z|f|^2 - f conj(f') (= |f|^2 (-grad U), same oriented curves) with unit-speed RK4,
h = min(0.01, 0.3|f/f'|), until |f/f'| < 1e-6; Newton-polish a_0; Taylor coefficients of T_{a_0} f by a 256-point FFT on
|zeta| = 1; then the same Dep routine. n = 14000 (two seeds; 0 failed descents; max |a_0| = 2.53, median 0.74), compared
with the size-biased MC of (d):

| quantity | direct (T_{a_0} f) | size-biased g |
|---|---|---|
| E\|(T_{a_0}f)'(0)\|^2 = E\|f'(a_0)\|^2 e^{-\|a_0\|^2} | 1.997 +- 0.012 | 2 (exact; unbiased law would give 1) |
| P{rho = 1/2} | 0.6875 | 0.6890 |
| P{Dep > 1} | 0.4379 +- 0.0042 | 0.4362 +- 0.0029 |
| P{Dep > 2} | 0.0951 +- 0.0025 | 0.0944 +- 0.0017 |
| P{Dep > 3} | 0.0138 +- 0.0010 | 0.0139 +- 0.0007 |
| Dep quantiles 5/25/50/75/95% | 0.192 0.553 0.894 1.479 2.292 | 0.197 0.552 0.890 1.475 2.288 |

Two-sample KS on Dep: D = 0.0056, p = 0.92; on |(T_{a_0}f)'(0)| vs size-biased |xi_1|: D = 0.0057, p = 0.92. So (P),
including the |xi_1|^2 size bias, is confirmed for this functional.

## 8. Verdict and issue list

**VALID** (level-1 blind reconstruction of the claim; written proof not seen).

1. Claim holds: P{Dep(a_0) > K} >= e^{-2K}/347 for all K >= 9 (and >= e^{-2K}/15.02 for K >= 10.570), via (P) and Lemma A on
   the event {0 < |xi_1| <= 1/250, |xi_2| >= 1, T <= 10}, exactly the event suggested. The constant 1/600 has a factor ~1.7
   of room at K = 9 (where the cut-off s <= 1/250 binds) and much more for larger K.
2. Exponent: **e^{-2K}**, and it is sharp: independent upper bound P{Dep(a_0) > K} <= 1010 e^{-2K} for K >= 9 (Lemma B,
   subordination + explicit safe radius), consistent with the companion's 14620 e^{-2K}. True asymptotics:
   e^{2K} P -> log-periodic curve in [4.92, 5.63] (limit model), MC 5.29 on average over K in [6, 24].
3. Mechanism: Dep_g(0) = 2 log(1/|xi_1|) + log|xi_2| + O(1) when |xi_1| is small; the factor 2 comes from |g| ~ |xi_1| * rho
   with rho ~ |xi_1|/|xi_2| (cone failure at 0.475 |z*|, second zero at |z*| = sqrt2 |xi_1|/|xi_2|).
4. **Point to check in the written proof:** the route stated in the task ("min U <= log(Cs) + O(1), i.e.
   Dep >= log(1/s) - C") would give only e^{-4K}; the proof must use the s^2 bound |g| <= s rho + |xi_2| rho^2/sqrt2 + T rho^3
   <= C s^2 on |z| = rho(0) (§2(vi)). If it does, no fix is needed.
5. The size-biased Palm description (P) is not stated in the companion paper; it follows from its Prop. `palm` plus the
   standard Kac–Rice/Palm computation of §1 Step 2 (also confirmed numerically in §7(f)). A written proof should cite or
   include that step.
