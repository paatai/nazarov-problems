Curated by Paata Ivanisvili

# N127 (wave 2): Lambda(p)-sets versus uniform log-integrability — sketch of the triage

Started 22:24 PT, Monday 21 December 2026. Folder `targets/lambda-p-log-integrability-2/` (the folder
`targets/lambda-p-log-integrability/` holds the verified record of the fourteenth pass and is not touched).

**Main problem: N127.** Backup: N130 (`targets/one-sided-distribution/`), only if N127 is blocked.

Notation of the sheet: lambda_p(F) = best constant in ||f||_p <= C ||f||_2 (spec f in F); K_q(F) = sup of
int log^{(q-2)/2}(1+1/|f|) over ||f||_2 = 1, spec f in F. (b)_p: lambda_p < infinity; (c)_q: K_q < infinity.
Open: (i) (b)_p => (c)_q for some/all 2 < q < p; (ii) (c)_p => (b)_q for q <= 4.
By the finite form (verified item (1) of the sheet) everything is about finite sets.

## Idea 1 (negative answer to (i)): smallness without large lambda_p

Goal: finite F with lambda_p(F) <= C and f, ||f||_2 = 1, spec f in F, |f| <= e^{-u} on a set of measure
delta(u) with delta(u) u^s -> infinity for every s > 0.

Bookkeeping of all mechanisms I could find (u = smallness exponent, delta = measure):

| mechanism | spectrum | u, delta | lambda_p |
|---|---|---|---|
| zero of order m at a point | m points in [0,N] | u ~ m, delta ~ m/N | >= c (m^{p/2}/N)^{1/p}... Rudin: m <= C N^{2/p} |
| (1-z)^N on an arc | interval [0,N] | u ~ N, delta = 1/3 | ~ N^{1/2-1/p} |
| Riesz product / Hilbert cube dim k | {0,1}^k | u ~ 0.35 k, delta -> 1 | c_p^k, c_p = ||1+z||_p/sqrt2 > 1 |
| products of k factors | F_1 x ... x F_k | adds | multiplies |
| independent blocks (lacunary unions) | union of N_j + F_j | governed by G^2 = sum |P_j|^2 | ~ sup_j lambda_p(F_j) |
| dense linear codes over F_2 (rate > 0.94), lifted to {0,1}^r | separated (distance ~0.006 r) | code kernel tiny on most of T^r | exponential (L^2 mass on a set of measure e^{-cr}) |

Point zeros: total budget sum of orders <= C N^{2/p} at frequency scale N (Rudin); contribution
sum L^{s+1}/N <= C N^{q/p-1} -> 0 for q < p. So point zeros only show that the epsilon is needed (sheet item (7)).
Arcs are impossible for well-spread sparse F (Gram matrix of 1_I on F is mu(I) Id + O(log m * m/N)).
General principle that I could not break: smallness on a set of measure 1 - delta forces
lambda_p >= delta^{-(1/2-1/p)} (Hoelder), and every mechanism that produces smallness on moderate sets is
"low-dimensional structure" (progressions, cubes, products), whose lambda_p grows at least polynomially in u.
In the T^r model the dimension-free small-ball estimate (sheet (6b)) kills every Hamming-separated candidate
with bounded lambda_4; a counterexample must use p < 4, non-separated sets, or unbounded digit range.

**Status: FAILED (no mechanism).** Not a proof that none exists.

## Idea 2 (positive answer to (i)): Nazarov's expansion scheme

Nazarov's proof for R(Lambda) < infinity (see `paper/zygmund-union/main.tex`, Prop. N): (N1) C(E) bounded for
mu(E) close to 1 (holds for Lambda(p) by uniform integrability: C(E) <= 2 if mu(complement) <= (2 lambda_p^2)^{-p/(p-2)});
(N2) counting: few eigenvalues of the compression T_E below 1/K(mu(E)). For Lambda(p) sets the Hilbert-Schmidt count
fails (example Lambda = {N_j} cup {N_j+1}: infinitely many orthogonal f with int_E |f|^2 <= mu(E)^3 ||f||^2), and
(N2) with polynomial N, K is equivalent to what we want.

**Obstruction (reduction).** If (b)_p => (c)_q holds for all Lambda for ONE pair (p,q), then, by the finite form,
sup{K_q(F) : lambda_p(F) <= C} < infinity for every C. A union D_1 cup D_2 of two quasi-independent (dissociate)
sets has lambda_p <= 2 C_0 sqrt(p) (each D_i is Sidon with an absolute constant, Rudin's inequality for Sidon sets,
triangle inequality for disjoint unions) and R(D_i) <= 2 (quasi-independence excludes four distinct elements in
l1-l2 = l3-l4; only 2 l1 = l2+l3 can remain). So (i) for one pair (p,q) gives Nazarov's uniform bound
C(E, D_1 cup D_2) <= F(mu(E)) for unions of two dissociate sets, a special case of Nazarov's own open question N132
(open as far as we know; two passes of this project did not settle N132; smallest open case there: two B_2-sets).
For p <= 4 the whole case "two sets with R <= R_0" is included, since such unions have lambda_4 <= sqrt2 (1+R_0)^{1/4}.

**Status: BLOCKED** at the counting hypothesis (N2) for unions; no new idea for it.

## Idea 3 (negative answer to (ii) for q <= 4): the missing lemma (ML)

Method of sheet item (6): needs finite F in {0..n-1}^r with a dimension-free power small-ball estimate and
lambda_q(F) -> infinity, q <= 4. Since lambda_q <= lambda_4 for q <= 4, lambda_4 must be unbounded, and the proof of
(6b) (Parseval for V_J - 1 = T_J(|f|^2 - 1)) is unavailable.

What I checked:
- Positivity of T_J gives V_J >= T_J min(|f|^2, M); the bounded part has L^2 control, and
  E_J E_z |T_J W - EW|^2 <= M e^{-kappa k} + ||P_low (|f|^2 - M)_+||_2^2, where P_low = projection onto
  frequencies with support < kappa r. The last term is the obstruction: truncation of |f|^2 can create
  low-degree Fourier mass, coming from near-additive quadruples m_1+m_2-m_3-m_4 of small support.
  Hypercontractivity bounds it only by (t'-1)^{s/2}||g||_t on degree s, useless for s ~ r/k.
- The natural general substitute (random restriction / noise on L^t tail spaces, t = q_0/2 in (1,2)) is FALSE in
  general: heat smoothing fails for 1 < t < 2 (Heilman-Ivanisvili 2026, recorded on N213).
- Small ball for dense separated codes FAILS (code kernel), so sets with large lambda_q must be sparse
  (Bourgain-type); for those, small ball is unknown.

**Status: BLOCKED** at (ML).

## Decision (about 23:30 PT)

N127 is blocked at three precise points: (i) positive needs N132-type counting for unions of two dissociate sets;
(i) negative has no mechanism (all known smallness mechanisms have lambda_p growing with u); (ii) for q <= 4 needs
(ML), whose natural proof route is refuted by the failure of heat smoothing for exponents below 2.
I move to N130 (backup) and return to N127 only if a new idea appears. See `targets/one-sided-distribution/SKETCH.md`.
