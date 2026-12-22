Curated by Paata Ivanisvili

# N127 (third pass): obstruction report

Constructor, wave 2. Started 02:14 PT, Tuesday 22 December 2026; first version of this note 03:40 PT.
**Status: OBSTRUCTION.** I do not claim a new theorem on N127. Main problem N127. Both open directions are tied to one small-ball
lemma for dense random subsets of the cube that I could neither prove nor refute (Section 3): if it holds, direction (ii) fails for q <= 4;
if it fails at a density where lambda_p stays bounded, direction (i) fails for p < 4. Some elementary facts are proved along the way (Section 2); they are tools,
not a step on the question. The backup N132 was tried afterwards, see `SKETCH.md`.

Notation as on the sheet: lambda_p(F), K_p(F), (b)_p, (c)_p. T^r-model: F in {0,…,n−1}^r, f(z) = sum_{m in F} c_m z^m on T^r, Haar
probability P. The digit map m -> sum_j m_j N_j (N_j growing fast) turns F into a set of integers. It changes lambda_p and K_p as little as we
wish, and gluing (sheet, item (1)) turns a family F_r into one set Lambda. Q_f := |f|^2 P (a probability measure if ||f||_2 = 1).

## 1. What was tried

| idea | direction | where it stops |
|---|---|---|
| dense random subsets F_r of {0,1}^r, density 2^(−eps r), 0 < eps < log_4(3/2) | (ii) false for q <= 4 | needs a dimension-free small-ball estimate for sets with exponentially large lambda_4 (Section 3) |
| the same family below the lambda_p threshold | (i) false for p < 4 | needs that this estimate FAILS; heuristics say it holds (Section 3.1) |
| positive proof of (i) | (i) true | contains uniform bounds C(E) <= F(mu(E)) for all Sidon sets (2.8), in particular for two dissociate sets (N132, open); for Zygmund spectra and p = 4 it contains the improvement u^(−1/2) -> u^(−1+eps) in N128/N133 (2.7) |
| coordinator's lead (b): random subsets of [N] at the critical Lambda(q) density | (ii) | fails for a simple reason (2.6) |
| fibre constructions F = {(x, y)} with a good projection | (ii) | the problem moves into one fibre (2.5) |
| twisted cubes {(x, h(x))}, h random | (ii) | same local structure as random sets, no easier (3.2) |
| reverse hypercontractivity (Mossel–Oleszkiewicz–Sen) | (ii) | controls the smoothing over a constant fraction of the coordinates only (3.2) |
| Poisson hypercontractivity (Weissler) | (ii) | gives P_s(|f|^2) ≈ 1 exponentially well, but this does not exclude holes (3.2) |

## 2. Rigorous observations (elementary; proofs included)

**2.1 (c)_4 is a Mahler-measure condition.** K_4(Lambda) < infinity iff inf{ M(f) : f in L^2_Lambda, ||f||_2 = 1 } > 0, where
M(f) = exp(int log|f|) is the geometric mean.
*Proof.* log_−|f| <= log(1+1/|f|) <= log_−|f| + log 2 pointwise. Also 0 <= int log_+|f| <= (1/2) int |f|^2 = 1/2, so int log_−|f| and
−int log|f| differ by at most 1/2. []
So (c)_4 says ||f||_2 <= C M(f) on L^2_Lambda: the limit p -> 0 of the property ||f||_2 <= C||f||_p, p < 2. For 0 < p < 2 this property
is open in p (Bachelis–Ebenstein, Pacific J. Math. 54 (1974) 35–38, for 1 <= p < 2; K. E. Hare, Proc. Amer. Math. Soc. 104 (1988) 829–834,
for 0 < p < 1); since M(f) <= ||f||_p, the endpoint p = 0 implies all of them, in particular item (2) of the sheet.

**2.2 Chain identity (relative entropy along the coordinates).** In the T^r-model with n = 2 (multilinear f), ||f||_2 = 1, and for any
order of the coordinates,
  log(1/M(f)^2) = D(P || Q_f) = sum_{j=1}^r E_P[ d(tau_j) ],   Ent(|f|^2) = D(Q_f || P) = sum_{j=1}^r E_{Q_f}[ d*(tau_j) ],
where, after integrating z_1, …, z_{j−1}, the vector of partial coefficients splits as A_j + z_j B_j (A_j, B_j in C^(2^(j−1)), functions of
z_{>j}), tau_j = 2|<A_j,B_j>|/(|A_j|^2+|B_j|^2) in [0,1], d(tau) = −log((1+sqrt(1−tau^2))/2) and d*(tau) = int (1+tau cos t) log(1+tau cos t) dt/2pi.
Both are about tau^2/4 for small tau; d(1) = log 2. Equivalently tau_j(w) = 2|E_{Q_f}[ conj(z_j) | z_{>j} = w ]|.
*Proof.* Chain rule for relative entropy with the product measure P. The conditional density of z_j given z_{>j} under Q_f is
|A_j + z B_j|^2/(|A_j|^2+|B_j|^2) = 1 + tau_j cos(·), and E_z log(a + 2 Re(zc)) = log((a + sqrt(a^2 − 4|c|^2))/2) (Jensen's formula). []
For prod_j (1+z_j)/2^(r/2) every tau_j equals 1. The first step is the identity E log|f| = E log max(|g_0|,|g_1|) for f = g_0 + z_1 g_1.

**2.3 Two inequalities.** (a) If V >= 0 and E_P V = 1, then P(V < eta) <= E_P[−log V]/(log(1/eta) − 1) for eta < 1/e.
*Proof.* With pi = P(V < eta): E[−log V] >= pi log(1/eta) + E[−log V; V >= eta] >= pi log(1/eta) + (1−pi) log(1−pi) >= pi(log(1/eta) − 1),
using Jensen on {V >= eta} and E[V; V >= eta] <= 1. []
(b) For every order and every eta in (0,1): log(1/M(f)^2) <= (2.3/eta) Ent(|f|^2) + log 2 · sum_j P(V_{<=j} < eta), where V_{<=j}(z_{>j}) =
|A_j|^2+|B_j|^2 = E_{z_1..z_j}|f|^2 is the marginal density of Q_f.
*Proof.* E_P d(tau_j) <= E_P[d(tau_j); V >= eta] + log 2 · P(V < eta) <= eta^{−1} E_Q[d(tau_j)] + log 2 · P(V < eta), and d <= 2.3 d* on [0,1]. []
(b) recovers the Mahler form of the sheet's (6b) (separated F, bounded lambda_4, P(V_{<=j} < eta) decays like (1−kappa)^j for a random
order). With only lambda_{q_0} bounded (q_0 < 4) the entropy term is bounded, Ent(|f|^2) <= (2/(q_0−2)) q_0 log lambda_{q_0}, and everything
reduces to the lower tails P(V_{<=j} < eta), summed over j. This is the missing lemma of Section 3 in its weakest form.

**2.4 Separation makes Q_f k-wise uniform.** If any two points of F differ in at least kappa r coordinates, then for every set K of fewer
than kappa r coordinates the marginal of Q_f on z_K is the uniform measure, for every f in L^2_F with ||f||_2 = 1.
*Proof.* The marginal density is sum_h hat(|f|^2)(h) z_K^h over h supported in K; for h != 0 these are differences of points of F with
fewer than kappa r nonzero coordinates, so they vanish. []
Remark: k-wise uniform densities can have holes in general (2·1_S with S = {even number of j with Re z_j < 0} is (r−1)-wise uniform and
vanishes on half of T^r), but these examples need unbounded degree in each variable; with degree <= n−1 per variable no such example is known.

**2.5 Fibre inequality.** Let F in Z^r x Z^s, H its projection to Z^s and F_eta = {x : (x,eta) in F}. Then
lambda_4(F) <= lambda_4(H) · max_eta lambda_4(F_eta).
*Proof.* Write f = sum_eta Q_eta(z) w^eta. For fixed z, E_w|f|^4 <= lambda_4(H)^4 U(z)^2 with U = sum_eta |Q_eta|^2, and
||U||_2 <= sum_eta ||Q_eta||_4^2 <= max_eta lambda_4(F_eta)^2 · sum_eta ||Q_eta||_2^2. []
Consequence: if H is a good set (bounded lambda_4, separated, so that (6b) controls the w-variables), a large lambda_4(F) forces a fibre with
large lambda_4; the functions Q(z) w^eta with spec Q in F_eta lie in L^2_F, so that fibre must itself be a set with large lambda_4 and good
small-ball behaviour. Fibre constructions only move the problem.

**2.6 Lead (b) of the task fails.** A set S in [1,N] of size L N^{2/q} (random or not) violates the necessary condition of the sheet's item (3)
for (c)_p with p > q when L N^{2/q} > 1 + 2(pi e^2 K N)^{2/p}, that is, for large N. So it cannot refute (c)_p => (b)_q for p > q. In Z one needs
sets without long progressions; the cube {0,1}^r (no 3-term progressions) is the natural model.

**2.7 Direction (i) at p = 4 for Zygmund spectra.** For Lambda with R(Lambda) < infinity, (c)_q for all q < 4 is equivalent (up to the usual
eps) to mu{|f| <= e^{−u}} <= C(s,R) u^{−s} for all s < 1 (||f||_2 = 1). Known: s = 1/2 with C = C·R (N133, the power 2 without loss);
the integrability of log|f| itself fails (N128); the arc example (sheet N133, item (5)) shows that the exponent s cannot
exceed 1. So (i) at p = 4, already for Zygmund spectra, is the open part of N128/N133.

**2.8 Direction (i) contains a uniform statement for all Sidon sets.** (Sharper than O1(b) of the previous note.) If (b)_p => (c)_q holds
for all Lambda for ONE pair (p,q), then for every S there is a function F_S with C(E,Lambda) <= F_S(mu(E)) for all sets Lambda with Sidon
constant (harmonic-analysis sense) at most S and all E with mu(E) > 0.
*Proof.* Rudin's inequality: lambda_p(Lambda) <= C_0 S sqrt(p). By the finite form (sheet, item (1)), K_q(Lambda) <= Phi(S) =: K. If ||f||_2 = 1 and
int_E|f|^2 = eta, then |f|^2 <= 2 eta/mu(E) on half of E, so K >= (mu(E)/2) log^{(q−2)/2}(1 + (mu(E)/(2 eta))^{1/2}), which bounds 1/eta. []
For a quasi-independent set this is known: two representations a−b = a'−b' of a nonzero integer force a = b' or a' = b, a third one is
impossible, so R <= 2 and Nazarov's theorem applies. For general Sidon sets I found no such statement in the literature
(brief search); the case of two quasi-independent sets is part of the open test case of N132. A Sidon set for which it fails would refute
(i) for all pairs (p,q).

**2.9 Thresholds for the random cube family** (used in Section 3; numerical values from the closed form E|1+z|^q = 2^q Gamma((q+1)/2)/
(sqrt(pi) Gamma(q/2+1))). Let theta_q = 2 log_2(||1+z||_q/sqrt2). For F_r random of density 2^{−eps r}, the flat function shows
lambda_q(F_r) >= 2^{(theta_q − eps) r/2} − O(1) -> infinity for theta_q > eps. With p(eps) defined by theta_{p(eps)} = eps:
p(0.05) = 2.240, p(0.1) = 2.512, p(0.2) = 3.180, p(0.2925) = 4.000; near 2, p(eps) − 2 = eps/0.2213 + O(eps^2).
(The flat function is rho P/sqrt|F| + noise, P = prod(1+z_j); its peak carries L^2-mass rho = 2^{−eps r} and most of the L^q-mass.)

## 3. The missing lemma

**(SB_eps).** Let F_r be the random subset of {0,1}^r with density 2^{−eps r}. With probability at least 1/2, every f in L^2_{F_r} with
||f||_2 = 1 satisfies P(|f| <= e^{−u}) <= C(eps) u^{−s} for all u > 0, with some s > (p(eps) − 2)/2 (about 2.26 eps for small eps).

If (SB_eps) holds with exponent s, then gluing (sheet, items (1) and (5)) gives a set that satisfies (c)_p for p < 2+2s and is not a
Lambda(q)-set for q > p(eps); so (c)_p => (b)_q fails for p(eps) < q < p < 2+2s. If it holds for every eps in (0, log_4(3/2)) and every s
(as the heuristics below suggest), direction (ii) fails for every q in (2,4], hence, with item (6), for every p > 2. The decay required
for q < 4 is very weak: a bound log(1/M(f)) <= G(eps), uniform in r, for every eps suffices (by 2.1, (c)_4 gives (c)_p for all p <= 4).
If, on the contrary, the small-ball estimate fails at a density where lambda_p(F_r) stays bounded (p < p(eps)), direction (i) fails for p < 4.
The conjecture predicts the third possibility: K_q(F_r) bounded exactly for q < p(eps).

### 3.1 Evidence for (SB_eps) (heuristic, not a proof)
- Exact alignment (tau_j = 1) at a step means that f = (1 + lambda(z_{>j}) z_j) h with |lambda| = 1. If lambda is constant or a monomial, the
  spectrum of h and a translate of it both lie in the fibres over z_j = 0 and z_j = 1; k such steps need a set of density 2^{−eps r 2^k},
  so k <= log_2(1/eps) + o(1). This matches the largest Hilbert cubes in F_r (dimension about log_2(1/eps)); they cost only a bounded gap.
- G(eps) must tend to infinity as eps -> 0 (a Hilbert cube of dimension k in F_r gives a function with log(1/M(f)) = (k/2) log 2, and
  k reaches about log_2(1/eps)); for each fixed eps this is harmless.
- Point zeros are irrelevant in high dimension (a zero of any order at a point gives smallness on a set of measure e^{−cr}).
- Restrictions of structured functions to F_r are noise-dominated: g restricted to F_r equals rho g + (noise of L^2-norm about sqrt(rho)||g||).
- Removing the exponentially rare close pairs makes F_r separated at scale kappa r with H(kappa) < eps, so 2.4 applies (k-wise uniformity).
- For eps >= 0.2925 the lemma holds after removing few points: by coupling, F_r^{eps} is a random subset of the endpoint family of the
  sheet's item (6d), so its lambda_4 is bounded and (6b) applies. The previous pass found only bounded structures numerically at |F| = 2^{r/2}.

### 3.2 Why the known methods stop
- L^2 method of (6b): P(V_J < 1/4) is bounded through E_J Var(V_J) <= (1−kappa)^k (lambda_4^4 − 1); here lambda_4^4 is about
  2^{r(log_2(3/2) − 2 eps)}, so k must be proportional to r and the fibre estimate costs 3^k.
- Truncation of |f|^2 creates Fourier mass at low weight; it equals minus that of the peak part (|f|^2 − M)_+, which is only bounded by M.
- Poisson smoothing: by Weissler's hypercontractivity on the circle, ||P_{s_1 s_2}(|f|^2) − 1||_2 <= s_1^{kappa r}(lambda_{2t}^2 + 1) with
  s_2 = sqrt(t−1), exponentially small; but a density with P_s G ≈ 1 can still vanish on half of the torus.
- Reverse hypercontractivity (Mossel–Oleszkiewicz–Sen, GAFA 2013, Cor. 1.11 with q = 0, p = theta) gives E log N_theta(|f|^2) >=
  −C(theta,q_0) log lambda_{q_0}
  dimension-free for the resampling operator N_theta, but only for a constant fraction theta of resampled coordinates, and N_theta can erase
  the whole Mahler gap (example: products of k factors (1 + prod_{j in B_l} z_j) with large blocks B_l).
- Twisted cubes {(x,h(x))}: conditional on either group of variables one sees a full cube; the twist only helps if a uniform version of
  "random phases are rarely product-like" is available, which is again (SB).

### 3.3 Smallest missing statement
For separated sets the lemma reads: a k-wise uniform (k = kappa r) density G = |f|^2, f of degree <= n−1 in each variable, with
||G||_{t} <= C for some t > 1, satisfies E_J P(E_{z_J} G < 1/2) <= phi(|J|) with phi(k) -> 0 (k -> infinity), uniformly in r. Then the proof of (6b), with
||f||_{2t} in place of lambda_4, gives P(|f| <= eps) <= phi(k) + C^k eps^{1/2} for n = 2, so a small-ball estimate with a rate governed by phi.
This is a function-level form of the sheet's (ML) (there lambda_{q_0}(F), q_0 = 2t). For the separated versions of F_r (close pairs removed)
and phi(k) = O(k^{−s}) it would do the job of (SB); one would still have to check that the removal keeps lambda_q -> infinity (the removed
fraction is exponentially small). I found no counterexample: the parity examples need unbounded degree per variable, and products of
many factors over disjoint blocks are not separated.

## 4. References used
Sheets N127, N128, N132, N133; `targets/lambda-p-log-integrability-2/NOTE.md`; `targets/lambda-p-direction-two/constructor_A.md` (statements of
Theorems 1, 2 only). G. F. Bachelis, S. E. Ebenstein, Pacific J. Math. 54 (1974) 35–38. F. B. Weissler, J. Funct. Anal. 37 (1980) 218–234
(hypercontractivity of the Poisson semigroup on the circle). E. Mossel, K. Oleszkiewicz, A. Sen, Geom. Funct. Anal. 23 (2013) 1062–1097,
arXiv:1108.1210 (Theorem 1.12, Corollary 1.11).
