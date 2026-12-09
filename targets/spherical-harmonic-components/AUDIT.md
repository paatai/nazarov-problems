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
- Blind reconstruction, level 2 (bc-20de0fac…, `blind_reconstruction_T4_L2.md`, md5 0e468198…), finished 13:50 PT, from `blind_statements_T4.md`:
  Lemma T(a) (band, every n ∈ 28ℕ, n ≥ 1008; at band crossings (D4) of Lemma D needs the local gradient bound γ ≤ 2.1εnE(p_ij), the global bound being
  about 2ⁿ too weak), Lemma T(b) (caps, n ≥ N_0(η); the stated N_0 = 1008, 1008, 2268, 6188 are correct, κ_h ≤ ½ binding), item 5 (each certified
  curve is a connected component of Z(g); distinct faces give disjoint components; via a general certification lemma), Proposition C (including the
  ρ_n bound) and Theorem 4 all **VALID**; no constant or threshold corrected. c_0(1/28) = 0.00108207226, c_N ≥ 0.25108207. Notes: at n = 1008 the
  certified count is 0.2498n², below n²/4 — the gain appears only for larger n (the paper must state an explicit degree from which the count exceeds
  n²/4 + n/2, i.e. from which Leydold's conjecture fails); for m′ odd the southern-cap ovals come from cells with h < 0 (cosmetic). The classical 1D
  facts (Lemmas A, P) were taken as given after a check against the literature.
- Hostile audit of Lemma T and Theorem 4 (bc-5eb96163…, `audit_hostile_lemmaT.md`, md5 e62cfb37…), finished 13:53 PT: no gap. Frozen inputs, Lemma B,
  Lemmas A*, A″, P*, P_h, part (a) (band, all n ∈ 28ℕ, n ≥ 1008), part (b) (caps; N_0(η) = 1008, 1008, 2268, 6188 for η = 0.01, 0.005, 0.002, 0.001),
  Proposition C (N(g) ≥ m(m−1) + 2m′(ρ_n − 1)⁺ with the bound on ρ_n) and Theorem 4 **VALID**; Fact Z and Lemma T0 **VALID WITH FIXES**:
  F1 (Fact Z only for μ ≥ 1; false for μ = 0, never used), F2 (Lemma T0 (e4): extend the estimate of (e3) to the full ball width, one line; Step 5
  does not need it); cosmetic C1 (Lemma P*.2: "n even" → "m even"), C2 (rename s_c in §5.2), C3 (one rounding convention for ρ_n). No hidden o(1)
  terms; monotonicity in n proved factor by factor and checked for every n ∈ 28ℕ up to 2·10⁶. Numerics (independent scripts): all 1D bounds hold for
  the actual Ferrers functions (Lemmas A(ii), A″ within 0.6% of sharp; proofs correct); at n = 1008 and 2268 the predicted saddles, signs, boundary
  zeros and tube crossings at the hardest band and cap crossings confirmed in high precision; a full nodal count is infeasible (gaps ~10⁻¹⁵⁸).
  Explicit instances: n = 2128, η = 0.005: N(g) ≥ 1 133 312 > m(m+1) = 1 133 160 (smallest n ∈ 28ℕ found with a proved count above m(m+1); with
  η = 0.005 the proved count exceeds m(m+1) for every n ∈ 28ℕ from 2128 on); n = 2268, η = 0.002: N(g) ≥ 1 287 576. Certified curves are regular,
  hence stable, and nonsingular harmonics are dense, so there is a nonsingular harmonic of degree 2268 with at least 1 287 577 nodal domains
  > k² + k + 1 = 1 287 091 (k = 1134). Novelty: NEW AS FAR AS WE CAN TELL (arXiv; OpenAlex citing works of EJN (38), Nazarov–Sodin 2011 (37),
  Leydold 1996 (43); web; Leydold's thesis read: Theorem 1 p. 63, Remark p. 66) — no lower bound c_N > 1/4 and no counterexample to Leydold's
  nonsingular conjecture anywhere. The auditor's recommended blind checks of Lemma T0 and of Lemma D at the cap crossings were already done by the
  level-2 reconstruction (Lemma T(a), T(b), certification lemma), and the level-1 reconstruction reached c_N > 1/4 with its own construction.

## Coordinator's verdict on Theorem 4 (2026-12-08 13:58 PT)
**VERIFIED (hostile audit + two blind reconstructions, levels 1 and 2):** **Theorem 4** — c_N ≥ 1/4 + c_0(1/28) = 0.2510820723…, where
g = p_n^{n/2}(θ)cos(nφ/2) − n^{−6} sinⁿθ cos nφ + 2^{−n}n^{−10} p_n^{n/28}(θ)cos(nφ/28) (L²-normalised Ferrers functions), n ∈ 28ℕ, has
N(g) ≥ m(m−1) + 2m′(ρ_n − 1)⁺ nodal components (m = n/2, m′ = n/28, ρ_n explicit), which exceeds m(m+1) for every n ∈ 28ℕ with n ≥ 2128.
Consequently, for these degrees n = 2k there are nonsingular spherical harmonics with more than k² + k + 1 nodal domains (e.g. n = 2268: at least
1 287 577 > 1 287 091), which **disproves the conjecture in Leydold's 1993 thesis (Remark, p. 66)** that k² + k + 1 is the maximal number of nodal
domains of a nonsingular harmonic of even degree 2k. (Leydold's published conjecture for all harmonics, ½n(n+2) nodal domains for even n, is not
affected.) NEW AS FAR AS WE CAN TELL. Fixes for the write-up: F1, F2, C1–C3 above; the first hostile audit's fixes (tube widths in Lemma 3.1 /
Proposition 2; Theorem 3 wording for m = 1 and the unquantified neighbourhood; drop Remark 4(b) and §7 item 2, which are false; Remark 5.4(2) off by
3.6·10⁻⁷); the level-2 notes (state the explicit degree 2128; southern-cap ovals for m′ odd come from cells with h < 0).
**N089 PARTIAL (substantial)** in the repository: Theorem 4 (the conjectured value c_N = 1/4 is false) together with Theorem 3 (no small perturbation
of a separable harmonic beats 1/4) and Proposition 1 (folklore). Open: the value of c_N; any upper bound for c_N below the Pleijel-type 0.691 − δ.
Paper writer launched: `paper/spherical-harmonic-components/`.

## Constructor B (better order ratio; finished 2026-12-08 16:52 PT; `constructor_B.md`) — recorded by the coordinator (not audited)
Claims (unaudited): the best admissible ratio is m/m′ = 13 (m′ = n/26) with c₀(1/26) = 0.0010859512827… (interval-certified), 3.88·10⁻⁶ above the
verified c₀(1/28) and within 3·10⁻⁸ of the best non-integer ratio; Theorem B c_N ≥ 1/4 + c₀(1/26) = 0.2510859512827… with explicit constants (odd
ratios need a new cap step — grid crossings shifted along the meridians — since the paper's cap argument fails for them; N₀ = 1014, 2340, 6396 for
η = 0.005, 0.002, 0.001; the count exceeds (n/2)(n/2+1) for every n ≥ 2158 in 26ℕ); a third scale would add ≈ 1.4·10⁻⁸ heuristically (at most 10⁻¹⁶ without
an extra cap resolver). Decision: not audited — the gain is in the sixth decimal; the verified record (c_N ≥ 0.2510820723…, ratio 28) and the final
paper stand. The useful conclusion for the record is that the two-scale method is essentially exhausted near 1/4 + 0.001086; a different mechanism
is needed for a substantial improvement.
