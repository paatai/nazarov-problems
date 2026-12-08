# AUDIT — spherical-harmonic-components (P067-Q14 / N089)

Question (Nazarov–Sodin, ICM 2010): determine c_N = limsup_{n→∞} n^{−2} max_{g∈H_n} N(g), N(g) = number of connected components of the nodal
set of a degree-n spherical harmonic on S². Known: c_N ∈ [1/4, 0.6917 − δ]. STILL OPEN. (The paper's 1/2 concerns nodal domains D; N ≤ D − 1
with equality iff g is nonsingular.)

## Claims under audit (constructor A, finished 2026-12-08 11:50 PT; `constructor_A.md`, md5 58db3c21060e90dfa4fd6d076b579f9f, commit 7d33e95)
Proposition 1 (lower semicontinuity of N; maximisers can be taken nonsingular; max N = max over nonsingular g of D − 1); Proposition 2 (resolution
formula D_+(g) = c(M_+), D_−(g) = 1 + cyc(M_+) near a singular harmonic); Theorem 3 (every g in a neighbourhood U of Y_{n,m} = P_n^m(cos θ)cos mφ
has N(g) ≤ m(n − m + 1); for n = 2m this is the count m(m + 1) of the Eremenko–Jakobson–Nadirashvili / Leydold construction); Theorem 4 (a two-scale
construction g = Y_n^{n/2} − n^{−6} sinⁿθ cos nφ + 2^{−n}n^{−10}Y_n^{n/28}, n ≡ 0 mod 28, gives c_N ≥ 1/4 + c_0, c_0 = 0.00108…), CONDITIONAL on
Lemma T (tube bookkeeping, outlined only), with Lemmas A, P, D proved.

## Launched (2026-12-08 11:55 PT)
- Hostile audit of the frozen file: bc-9dcb8432… → `audit_hostile.md` (+ `code_hostile/`).
- Blind reconstruction, level 1 (H1 = Proposition 1, H2 = Theorem 3): bc-902a6f36… → `blind_reconstruction.md` (+ `code_blind/`).
- Constructor A resumed to prove Lemma T in full in a new file `constructor_A_lemmaT.md` (bc-c2fcd874…); it will get its own audit and a blind
  check of Theorem 4.

## Blind reconstruction, level 1 (bc-902a6f36…, `blind_reconstruction.md`), finished 2026-12-08 12:19 PT — recorded by the coordinator
Both statements **VALID** with complete independent proofs. H1: by the strong maximum principle g takes both signs near every zero, so every
nodal component survives small perturbations (N lower semicontinuous); singular harmonics form the image of a 2n-dimensional manifold, so
nonsingular ones are dense; Alexander duality gives D = N + 1 for nonsingular g. H2: near Y the zero set is one arc along each grid edge; a
Poincaré inequality excludes closed curves in small crossing boxes and polar caps; every oval uses a latitude edge, and at most 2m ovals use exactly
one (each uses two of the 4m polar meridian edges), so N ≤ m(n − m) + m. Numerics: the bound is attained exactly for (n, m) = (4,1), (4,2), (4,3),
(6,3), (6,4), (8,2), (8,4).

## Hostile audit (bc-9dcb8432…, `audit_hostile.md`, md5 f4029f13…), finished 2026-12-08 12:29 PT — recorded by the coordinator
No fatal error in the frozen file. VALID: §1 facts, Proposition 1 (known/folklore), Lemmas A, P, D and the assembly (standard techniques). VALID WITH
FIXES: Lemma 3.1 / Proposition 2 (the edge tubes are as wide as the vertex balls and overlap near vertices; take them narrower), Theorem 3 (wording for
m = 1; the neighbourhood U is not quantified and, given Theorem 4, must be exponentially small in n). Theorem 4: the reduction to Lemma T is VALID WITH
FIXES; Lemma T is plausible and sufficient but unproved, so Theorem 4 stays conditional. c_0(1/28) = 0.0010820723 confirmed by independent
recomputation. Errors elsewhere: Remark 4(b) and §7 item 2 are false (a cuboctahedral checkerboard pattern gives N = 8 > min(f_+, f_−) = 6); Remark
5.4(2) is off by 3.6·10⁻⁷. Novelty: Proposition 1 known/folklore; Proposition 2's formulation new as far as we can tell (elementary planar duality);
**Theorem 3 NEW AS FAR AS WE CAN TELL** (a local, sharp confirmation of Leydold's conjecture near every separable harmonic); Theorem 4 would be new —
no improvement over 1/4 was found anywhere. **Citation required:** J. Leydold, PhD thesis, Vienna 1993, "Nodal properties of spherical harmonics",
Theorem 1 (p. 63: nonsingular harmonics of degree 2k with k² + k + 1 nodal domains) and the Remark on p. 66 (conjecture: this is the maximal number of
nodal domains for nonsingular harmonics of even degree, i.e. c_N = 1/4). Theorem 4, if Lemma T holds, disproves that conjecture for large even degree.

## Coordinator's verdict (interim, 2026-12-08 12:34 PT)
**VERIFIED (hostile audit + blind reconstruction):** Proposition 1 (folklore) and **Theorem 3** (near every separable harmonic Y_{n,m}, every g in a
neighbourhood has at most m(n − m + 1) nodal components; for n = 2m the Eremenko–Jakobson–Nadirashvili / Leydold count is exactly optimal there; new
as far as we can tell), with the fixes above. Proposition 2: hostile only (with the tube fix). **Theorem 4 remains CONDITIONAL on Lemma T**; Lemmas A,
P, D and the reduction are verified by the hostile audit.
**N089 PARTIAL (modest)** in the repository on the strength of Theorem 3. To be revisited when Lemma T is written and audited: a verified Theorem 4
would give c_N ≥ 1/4 + 0.00108 and disprove Leydold's 1993 conjecture for large even degree; it then needs an independent blind check.
Corrections made by the coordinator: NOTE §5 ("perturbing separable harmonics cannot beat 1/4") reworded — Theorem 3 holds only in a small
(non-quantified, at most exponentially small) neighbourhood; the same remark in the openness block of P067-Q14 annotated.

## Theorem 4 (after Lemma T): independent checks
- Lemma T written in full by constructor A (`constructor_A_lemmaT.md`, md5 eefbebd5…, commit 4380792; finished 13:00 PT). Statements-only file for the
  level-2 blind check: `blind_statements_T4.md`.
- Blind reconstruction, level 1 (bc-026d2016…, `blind_reconstruction_T4_L1.md`, md5 4aff1059…), finished 13:42 PT: claim c_N > 1/4 **VALID** with an
  independent construction and proof: n ∈ 28ℕ, g = Ŷ^m − δŶ^n + εŶ^k with m = n/2, k = n/28, δ ≍ 1/n, ε = ½δ sinⁿ(π/6 + η); band crossings resolved by
  −δŶ^n (≈ n²/4 components); in the polar caps (θ < θ* ≈ 0.0971, Φ(θ*) = log 2, Riccati comparison) the grid of εŶ^k dominates and Ŷ^m − δŶ^n is
  negative at its crossings (m/k = 14 = twice an odd number); amplitude bounds by Prüfer and energy arguments only; components counted with
  octagonal Jordan discs. Result c_N ≥ 1/4 + c_0 = 0.2510820…, certified c_N ≥ 0.2510807 by a rigorous one-sided quadrature; numerically the count
  exceeds m(m+1) from n = 2240.
- Pending: hostile audit of Lemma T and Theorem 4 (bc-5eb96163…, `audit_hostile_lemmaT.md`); blind reconstruction, level 2 (bc-20de0fac…).
