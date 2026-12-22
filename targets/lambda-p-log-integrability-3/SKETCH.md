Curated by Paata Ivanisvili

# N127, third pass (wave 2): sketch of the ideas

Started 02:14 PT, Tuesday 22 December 2026. **Main problem: N127.** Backup: N132. Outcome: OBSTRUCTION, see `NOTE.md` (03:40 PT).
Notation of the sheet: lambda_p(F), K_p(F), (b)_p, (c)_p; T^r-model: F in {0,1}^r (or {0,…,n−1}^r), functions f(z) = sum_{m in F} c_m z^m on T^r
with Haar probability P; the digit map m -> sum m_j N_j with fast growing N_j turns F into a set of integers and changes lambda_p and K_p as
little as we wish (sheet, item (5)).

Open parts: (i) (b)_p => (c)_q for 2 < q < p; (ii) (c)_p => (b)_q for 2 < q <= 4, q < p.

## Idea 1 (opposite to the conjecture, part (ii)): dense random subsets of the cube — BLOCKED
F_r = random subset of {0,1}^r, density 2^{−eps r}. lambda_q(F_r) -> infinity for q > p(eps) (flat function; p(eps) − 2 ~ 4.5 eps near 2,
p = 4 at eps = 0.2925). A uniform small-ball estimate with a very weak decay would refute (ii) for q in (p(eps), …). Blocked: lambda_4 is
exponentially large, so the L^2 argument of the sheet's (6b) needs k ~ r averaged coordinates; truncation, Poisson hypercontractivity and
reverse hypercontractivity do not close the gap (NOTE, 3.2).

## Idea 2 (part (i), negative): the same family below the Lambda(p) threshold — no mechanism
Every mechanism for small values on large sets (point zeros, cubes, products, near-cubes, restrictions of structured functions) either
needs structure that F_r does not have (cubes of dimension > log_2(1/eps)) or is noise-dominated after restriction to F_r.

## Idea 3 (part (i), positive) — contains N132
(b)_p => (c)_q for one pair (p,q) implies C(E) <= F(mu(E), Sidon constant) for all Sidon sets (NOTE, 2.8), in particular for unions of two
dissociate sets (O1 of the previous pass); for Zygmund spectra and
p = 4 it is the open part of N128/N133 (u^(−1/2) -> u^(−1+eps)).

## Idea 4 (reformulation) — proved, elementary
(c)_4 <=> uniform Mahler bound; chain identity log(1/M(f)^2) = D(P||Q_f) = sum_j E_P d(tau_j) with conditional alignments tau_j; dual chain for
Ent(|f|^2); inequality gap <= (2.3/eta) Ent + log 2 · sum_j P(V_{<=j} < eta); separation => Q_f is (kappa r)-wise uniform; fibre inequality
lambda_4(F) <= lambda_4(H) max lambda_4(F_eta). See NOTE, Section 2.

## Idea 5 (twisted cubes {(x,h(x))}) — no easier than Idea 1
Conditioning on either group of variables leaves a full cube; with an injective good projection lambda_4 stays bounded (fibre inequality).

## Idea 6 (coordinator's lead (b), random subsets of [N] at the critical density) — fails
They violate the progression condition (sheet, item (3)) of (c)_p for every p > q (NOTE, 2.6).

## Backup N132 (03:40–03:55 PT) — no new idea
Read the sheet and Sections 3, 9 of `paper/zygmund-union`. The N133 local estimate (Gram determinants of arbitrary small shifts) does not help
with the count of bad directions for unions. For E = {x : rx mod 2pi in an arc of length a} (r a near-period of E) the shifts s allowed by the
growth step satisfy rs <= a/(4n), so they rotate the relative phase e^{irs} of a cross pair (lambda, lambda+r) too little to leave its bad
direction; shifts of size pi/r would be needed, and they move E off itself. A two-scale heuristic for the test case (A_p with displacements
<= 2p) gives deep zeros only on sets of measure about 1/p, consistent with (S).
