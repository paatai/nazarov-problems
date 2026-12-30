# AUDIT — busemann-petty-5-8 (N112 = fifth, N113 = eighth Busemann–Petty problem)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 16:00 PT; `constructor_A.md`, 457 lines)
Both problems OPEN; no counterexample. [proved]: Lemma 1.1, Thm 1.2 (kink balance: every face of a BP5 body is a point or an (n−1)-dimensional strictly convex
zonoid facet; no faces of dimension 1..n−2), Cors 1.4–1.6 (no polytopes, cylinders, double cones; C¹ ⟹ strictly convex; ℝ³ bodies of revolution: polar-disc formula);
Prop. 2.1 (BP8 solutions C^∞₊, given Caffarelli), Prop. 2.2 / Cor. 2.3 (BP5 ∧ BP8 ⟹ ellipsoid, given Petty), Cor. 2.4 (K and K° both BP5 ⟹ ellipsoid, given MSY);
Prop. 2.7 (formal second-order Santaló increase); Lemmas 3.1–3.3, Prop. 3.4, Thm 3.5 (ℝ⁴ bodies of revolution: no ridge, strictly convex, endpoint curvature radii
Z²/R and R²/Z), Thm 3.6 (ℝ⁴: infinite-order contact with the ellipse E_(R,Z); real-analytic ⟹ ellipsoid), Prop. 3.8 (Radon meridians). [numerical]: Conjecture S
(Santaló monotonicity of I) in 271/271 tests; iteration and Newton searches find only the ball. Missing: Lemma F.

## Hostile audit A (bc-2c39682a…, `audit_hostile_A.md`), finished 2026-12-09 16:42 PT — recorded by the coordinator
VALID WITH FIXES; every [proved] claim survives; no fatal or serious mathematical error. Lemma 1.1's kink formula confirmed numerically; Thm 3.6's jet recursion
confirmed exactly to order 22; all six scripts rerun identically. Serious (novelty/attribution): no polytopes for n = 3 is Campi 1999 (n ≥ 4 Zhang 1999); no double
cones is Martini–Mustafaev 2012, Thm 8; no cylinders follows from Brunn in two lines; Thm 1.2 + Alfonseca–Kim 2015 makes BP5 bodies of revolution strictly convex for
all n ≥ 4 (not only n = 4), and "the equator is not a ridge" is known in substance. Minor: c₃ ≈ 0.62 should be 0.67; Conjecture S implies MSY only for convex bodies;
one-line gaps in Thm 1.2(ii), Thm 3.5(c), Cor. 1.6. Novelty: Thm 1.2, the remaining face exclusions, Cors 1.5–1.6, Lemmas 3.2–3.3, Prop. 3.4, the exact n = 4 radii,
Thm 3.6, Prop. 3.8, Prop. 2.7 and Conjecture S NEW AS FAR AS WE CAN TELL; Props 2.1–2.2, Cors 2.3–2.4 KNOWN IN SUBSTANCE (Caffarelli; Petty 1985; MSY).

## Blind reconstruction A (bc-512be65a…, `blind_reconstruction_A.md`), finished 2026-12-09 16:38 PT — recorded by the coordinator
R1, R3, R4, R5 proved from scratch, no extra hypotheses (R4's jet recursion also by exact computer algebra); R2 proved given Caffarelli, Marini–De Philippis 2014 and
MSY Thm 1.1 (hypotheses checked); R6 holds as a formal second-order statement. Discrepancies: R4's positive-curvature hypothesis is redundant; the regularity-free
form of Petty's theorem is Marini–De Philippis 2014 (Petty covered C² bodies).

## Coordinator's verdict (2026-12-09 16:43 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1) for N112 (BP5):**
- every face of a convex body solving BP5 is a point or an (n−1)-dimensional strictly convex facet (a translate of an explicit zonoid); no faces of dimension 1..n−2;
  hence no body with a non-strictly-convex facet, a segment in the boundary, etc. solves BP5 (no polytopes: Campi 1999, Zhang 1999; no double cones:
  Martini–Mustafaev 2012; no cylinders: Brunn — credited); C¹ solutions are strictly convex — Thm 1.2 NEW AS FAR AS WE CAN TELL;
- BP5 bodies of revolution are strictly convex for every n ≥ 4 (Thm 1.2 + Alfonseca–Kim 2015);
- in ℝ⁴, a BP5 body of revolution has the endpoint curvature radii of the ellipse with the same axes, and (smooth near the pole and equator) contact of infinite order
  with it there; real-analytic BP5 bodies of revolution in ℝ⁴ are ellipsoids; a BP5 body of revolution in ℝ⁴ with a Radon meridian is an ellipsoid — NEW AS FAR AS
  WE CAN TELL;
- formal second-order increase of the Santaló functional under I near the ball (new; Conjecture S numerical).
**N112 → PARTIAL (modest).** **N113 (BP8): no progress claimed** — the BP8 statements (regularity; BP5 ∧ BP8 ⟹ ellipsoid; K, K° both BP5 ⟹ ellipsoid) are known in
substance. Apply the hostile's fixes (attributions; c₃; Conjecture S ⟹ MSY for convex bodies only; the three one-line gaps) and the blind's (redundant hypothesis;
Marini–De Philippis). Open: Lemma F (smooth meridians in ℝ⁴), odd n and n ≥ 6, the general problem. Paper: `paper/busemann-petty-5/` (version 1).

## Coordinator's note after the paper audits (2026-12-09 18:59 PT)
Both paper audits of `paper/busemann-petty-5/` (version 1) found the ℝ³ values of Ψ(IK) for bodies that are not of revolution biased upward (the support
function of IK was taken as a maximum over grid points, wrong at first order at ridges and conical points of IK). Corrected by two independent methods:
c₃ ≈ 0.69 (not 0.67 as recorded above); octahedron deficit ratio 0.691, exponent 0.635; Conjecture S still holds in every computed case. The verdict is
unchanged. Both audits also reproduced the least-squares restart and found the multipliers of Proposition D already in ANRY21 §9 (spectral gap in an
unrefereed 2026 preprint); the second-order expansion of the volume product remains new.

## Second pass (constructor B, finished 2026-12-09 21:33 PT; `constructor_B.md`, 414 lines) — bodies of revolution in higher dimensions
N112 remains open (also for bodies of revolution in ℝ⁶). Claims: L1.1, **P1.2** (Euler-operator form of (BP5) for bodies of revolution in every even n = 2k+2;
regularity H ∈ C^k); **P2.1** (n ≥ 5: equatorial expansion h = R cos β + (r_e/2)β² + o(β²) with r_e = (n−4)R(μ′/μ − 1) a global moment ratio; no ridge; strict
convexity without Alfonseca–Kim); **P2.2** (n ≥ 3: polar expansion and r_e r_p = RZ when the meridian is twice differentiable at both endpoints); C2.3 (ellipse
radii ⟺ one moment identity (2.1)); **T3.2** (n = 2k+2 ≥ 6: the formal jet space over (R,Z) is ℝ^(k−1); the ℝ⁴ jet argument cannot close) [proved; negative];
C3.3, T4.1 (infinite-order contact and analytic ⟹ ellipsoid conditional on k−1 moment identities; analytic solutions determined by (R,Z,μ₁..μ_(k−1)));
R3.6 (infinitesimal rigidity at E_(R,Z) within bodies of revolution, n ≥ 3); **Lemmas 5.1–5.3, T5.4** (Radon meridians, every n ≥ 3: if lim_(s→0) b(s) exists — e.g.
the meridian is twice differentiable at the equator — then K is an ellipsoid; comparison with the ellipse family u_b); **P5.5, T5.6** (n = 6..24: no regularity,
via the stable manifold theorem; root condition RC_k checked by exact Routh–Hurwitz counts); **T5.7** (all even n ≤ 122: no regularity, via Perron's theorem
(Coddington–Levinson Ch. 13 §4) and the support-line bound b ≥ −R⁻²; no purely imaginary roots of Q_k for k ≤ 60 by exact tests); secondary n = 5 (endpoint
identities; Radon + C² at the equator ⟹ ellipsoid). Missing: Lemma M₆ (every (BP5) body of revolution in ℝ⁶ with R = Z = 1 has ∫₀^(π/2) ρ⁵ sin ψ dψ = 1).

## Launched (2026-12-09 21:35 PT)
- Hostile audit B (bc-820b2a98…) → `audit_hostile_B.md` (code in `code_hostile_B/`).
- Blind reconstruction B, level 1 (`blind_statements_B.md`: R1 Euler form, R2 endpoint curvatures, R3 Radon meridians with one-point regularity, R4 even n without
  regularity, R5 jet-space dimension; bc-e307056d…) → `blind_reconstruction_B.md` (code in `code_blind_B/`).

## Hostile audit B (bc-820b2a98…, `audit_hostile_B.md`), finished 2026-12-09 22:15 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal and no serious mathematical error.** VALID: L1.1 (classical), L2.0, P2.2 (hypotheses, face argument, curvature lemma), C2.3, L3.1,
C3.3, R3.5, T4.1, T3.2 (independently recomputed), R3.6 (known in substance, ANRY21), L5.1–L5.3 (L5.2 also has a closed form for every c > −1), **T5.4**, **T5.6**,
T5.7′ (conditional), n = 5 results, §6 numerics, Lemma M₆ equivalences. VALID WITH FIXES: P1.2 (attribution; a factor (k−1)! in the converse), **P2.1 — serious
(attribution only):** Alfonseca–Kim, Canad. J. Math. 67 (2015), Lemma 5.2 gives the same second derivative for n ≥ 5 (equivalent to r_e = (n−4)R(μ′/μ − 1)) and
their Theorem 5.4 gives "no ridge" — withdraw "new" and "independent of Alfonseca–Kim"; R3.4 (elevation vs polar angle), R4.2 (one unproved sentence), P5.5
("every other real root is < −1"), **T5.7 — moderate (citation):** Coddington–Levinson Ch. 13 §4 does not contain the quoted Perron statement; correct chain:
the equilibrium is hyperbolic (no purely imaginary roots), so their Theorem 4.1 gives exponential decay and Theorems 4.3, 4.5 give the expansion used; L1.1/P1.2 —
moderate (attribution): the inversion D_k I_k = (k−1)! g is the classical inversion formula (Gardner, Geometric Tomography, Cor. C.2.11; Alfonseca, J. Math.
Anal. Appl. 371 (2010), eq. (8)), regularity in substance Alfonseca 2010 Prop. 8. Independent exact root checks (Sturm sequences in rational arithmetic, certified
root discs): RC_k holds exactly for k = 1..11, fails from k = 12 (pair 0.0112647 ± 4.835913i); no purely imaginary root for k ≤ 60 (gcd = 1; Θ_k ≥ 0.0186 from 2πℤ).
Novelty: KNOWN — L1.1, the inversion in P1.2, L2.0, R3.5; KNOWN IN SUBSTANCE — regularity in P1.2, the r_e formula and strict convexity for n ≥ 5, R3.6; NEW AS
FAR AS WE CAN TELL — Euler form (1.1), P2.1(b),(c), P2.2 and r_e r_p = RZ, C2.3, T3.2, C3.3, R3.4, T4.1, R4.2, L5.1–L5.3, P5.5, T5.4, T5.6, T5.7.
**Note for Paper 95 (final):** its `lem:even` (line 154 calls it new) is the classical inversion formula — KNOWN IN SUBSTANCE; its Theorem B for n ≥ 5 could also
cite Alfonseca–Kim Theorem 5.4. To be corrected in Paper 95 version 2 (or an erratum revision). Awaiting blind B.

## Blind reconstruction B (bc-e307056d…, `blind_reconstruction_B.md`), finished 2026-12-09 22:44 PT — recorded by the coordinator
R1–R5 reconstructed; none false, no extra hypothesis, no constant differs. R3 (Radon meridians, every n ≥ 3: C = Zκ_(n−1)R^(n−1), planar constant 2RZ so Radon ⟺ Hu = RZ;
b ≡ Z⁻² − R⁻²; lim b = κ_e/R − R⁻² under twice differentiability at the equator) proved; R2 proved (r_e = (n−4)R(μ′/μ − 1); r_e r_p = RZ; strict convexity without
Alfonseca–Kim, using the paper's face corollary); R1 proved (δ = (s/2)d/ds, P_k(x) = (x + ½)_k, C′ = N_kZR^(n−1), N_k = (2k−2)!!/(2k−1)!!, H ∈ C^k(0,1]); R4 proved for
k = 2..11 (stable manifold; RC_k sharp, fails at k = 12) and for k = 1 and 12 ≤ k ≤ 64 (Perron + the support-line bound b ≥ −R⁻²; exact checks: no imaginary roots, all
roots simple); R5 verified (formal jet space {a₁ < 0} × ℝ^(k−2), dimension k − 1; one-dimensional for n = 6; the missing global identity for n = 6 is ∫₀¹g = ⅔ZR⁴ + ⅓Z³R²).
Numerics: ellipsoids satisfy (BP5) to 10⁻³¹; a non-elliptic Radon meridian misses (BP5) by 4–12% for n = 3..8. Independence caveat: the "Second pass" claim names in
AUDIT.md were seen (no proofs); disclosed.

## Coordinator's verdict, second pass (2026-12-09 22:46 PT)
**VERIFIED (hostile audit B + blind reconstruction B, level 1)** for bodies of revolution solving (BP5) in ℝⁿ: in every n ≥ 3, a Radon meridian with lim_(s→0) b(s)
existing — e.g. twice differentiable at the equator — gives an ellipsoid; in every even n ≤ 130 (k ≤ 64; stable manifold for n ≤ 24, Perron's theorem plus the
support-line bound beyond) a Radon meridian gives an ellipsoid with no regularity; for n ≥ 3 the endpoint curvature radii satisfy r_e r_p = RZ; for even n = 2k+2 ≥ 6
the formal jet space over (R, Z) has dimension k − 1, so the ℝ⁴ jet argument cannot close, and analytic solutions are determined by (R, Z, μ₁..μ_(k−1)) (ellipsoid iff
k − 1 moment identities hold) — NEW AS FAR AS WE CAN TELL. KNOWN IN SUBSTANCE: the equatorial curvature formula r_e = (n−4)R(μ′/μ − 1) and strict convexity for n ≥ 5
(Alfonseca–Kim 2015, Lemma 5.2 and Theorem 5.4); KNOWN: the even-dimensional inversion formula (Gardner, Geometric Tomography, Cor. C.2.11; Alfonseca 2010), with
regularity in substance (Alfonseca 2010, Prop. 8). Apply the hostile's fixes (attributions; T5.7 citation chain via Coddington–Levinson Theorems 4.1, 4.3, 4.5; minor
fixes). **N112 stays PARTIAL (modest), extended.** Paper 95 version 2: add the higher-dimensional results and correct version 1's labels (Lemma `lem:even` is the
classical inversion formula, KNOWN IN SUBSTANCE; cite Alfonseca–Kim Theorem 5.4 for Theorem B when n ≥ 5). Missing: Lemma M₆ (one moment identity in ℝ⁶).

## Coordinator's correction to the second-pass verdict (2026-12-10 00:43 PT)
The verdict above says "in every even n ≤ 130 … a Radon meridian gives an ellipsoid with no regularity". The hostile audit checked the root conditions only for
k ≤ 60 (n ≤ 122); the blind reconstruction for k ≤ 64 (n ≤ 130). Under the protocol (both passes), the VERIFIED range is **even n ≤ 122**; the cases
124 ≤ n ≤ 130 were checked by one verification pass (blind) only (paper audit 1 of Paper 95 version 2 agrees with an independent exact computation).
Further note (00:51 PT, after paper audit 2 of Paper 95 version 2): Alfonseca–Kim 2015, Lemma 5.2, states only that the radial function of IK is C² on (0, π);
the second derivative at the equator is computed in its proof, and only for odd n. The label KNOWN IN SUBSTANCE for the equatorial formula (n ≥ 5) stands, since
the computation carries over to even n; the paper states it as "in substance in [AK15, proof of Lemma 5.2]".

## Third pass (constructor C, finished 2026-12-10 01:39 PT; `constructor_C.md`, 414 lines) — UNAUDITED
Target: Lemma M₆ (ℝ⁶ connection problem). Claims: **Lemma 1.1 (crossing lemma)**: for planar convex bodies M, N with 0 in both interiors, h_M − h_N and ρ_M − ρ_N have
the same number of cyclic sign changes (Step 1 via conv(M ∪ N) and monotone normals; Step 2 by polarity); Lemma 1.2 (quadrant version for doubly symmetric M vs the
unit disc); Lemma 2.1 ((BP5) for even n = 2k+2, R = Z = 1, in the form J_k(s) = β_k s^(2k−1)(u(s) − 1), J_j = ∫₀^s (g − 1)(s² − z²)^(j−1) dz, dJ_j/d(s²) = (j−1)J_(j−1));
Lemma 2.2 (Rolle step); **Theorem C1**: in every even n ≥ 4 a (BP5) body of revolution with R = Z = 1 and finitely many sign changes of ρ − 1 on (0, π/2) is the ball
(no smoothness); **Corollary 4.1** (unnormalized: finitely many crossings with E_(R,Z) ⟹ K = E_(R,Z)); **Corollary 4.2** (real-analytic meridians (support or radial
function) ⟹ ellipsoid, every even n — makes constructor B's T4.1(c) unconditional and reproves Paper 95 Thm C(d) for n = 4); Cor. 4.3 (M₆ under finiteness);
Props 4.4–4.5 (a counterexample to M₆ must oscillate at interior points, tangent to order k); odd n [failed]; numerics: only ellipsoids found (continuation in μ₁,
deflated starts; defect ≈ 0.21–0.24|m − 1| when μ₁ = m is forced). Missing: Lemma N₆ (no interior accumulation of sign changes).

## Launched (2026-12-10 01:41 PT)
- Hostile audit C (bc-20da351d…) → `audit_hostile_C.md` (code in `code_hostile_C/`).
- Blind reconstruction C, level 1 (`blind_statements_C.md`: R1 crossing lemma, R2 quadrant version, R3 Theorem C1, R4 analytic ⟹ ellipsoid, R5 optional structure at
  an accumulation point; bc-fb450238…) → `blind_reconstruction_C.md` (code in `code_blind_C/`).

## Hostile audit C (bc-20da351d…, `audit_hostile_C.md`), finished 2026-12-10 02:17 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate finding.** Lemma 1.1 (crossing lemma) VALID WITH FIXES (minor: the cited Schneider Thm 1.7.4 does not state the
planar cyclic order of support points — replace by a precise planar reference or the short argument in the report §2.1); exact rational tests: 0 mismatches on 11,488
polygon pairs (tangencies, shared vertices, coinciding edges, up to 14 crossings). Lemma 1.2 VALID (also for any doubly symmetric N; 0 mismatches on 4,500 polygons).
Lemma 2.1 VALID (R = 1 gives J_k(1) = 0; Z = 1 makes both sides compare with the same unit disc). Lemma 2.2 VALID (exact test k ≤ 4: 0 violations in 1,434 cases).
**Theorem C1 VALID** (the chain, the cases k = 1 and m = 0, J_k ≢ 0 iff K ≠ Bⁿ; convexity used only in S⁻(ρ − 1) ≤ S⁻(h − 1)). **Cor. 4.1–4.3 VALID** (analyticity
transfers under T and on the closed interval; consistent with Paper 95 Thm C(d) and B's T4.1(c), which Cor. 4.2 makes unconditional). Prop. 4.4 VALID as stated
(F2: the Summary claims a definite sign of ρ − 1 near the pole — add a part (d), proof supplied, or trim); Prop. 4.5 VALID (F3 wording); §5 odd n [failed] accurate
(strengthened: the half-order Abel integral does not diminish sign changes); §6 numerics VALID (F4–F6 trivial). Novelty: Lemma 1.1 NEW AS FAR AS WE CAN TELL (may be
folklore; closest: support-curve duality of Dobbins–Holmsen–Hubard); Lemma 1.2 NEW (immediate); Lemma 2.1 KNOWN IN SUBSTANCE; Lemma 2.2 KNOWN; **C1, Cor. 4.1, 4.3,
Props 4.4–4.5 NEW AS FAR AS WE CAN TELL; Cor. 4.2 NEW for n ≥ 6** (for n = 4 a new proof of Paper 95 Thm C(d)). No prior treatment of (BP5) bodies of revolution beyond
ANRY21's local result. Note: Zamfirescu (1981): tangent convex curves generically cross infinitely often — Lemma N₆ must come from the equation. Awaiting blind C.

## Blind reconstruction C (bc-fb450238…, `blind_reconstruction_C.md`), stopped 2026-12-10 02:46 PT with a service error before its final reply — recorded by the coordinator
The report (228 lines, last written 02:29 PT, marked 'under construction') contains complete level-1 reconstructions of R1–R4; R5 (optional) was not
reconstructed, and the summary and the numerics section it refers to (§6) were not written; code in `code_blind_C/` (four scripts, no stored outputs). It read only
the statements, NOTE.md, AUDIT.md up to the second-pass correction and Paper 95 v2 (not constructor_C.md, the hostile report or the third-pass sections).
**R1 (crossing lemma) PROVED, no extra hypothesis:** its own proof via the monotonicity of normals of conv(M ∪ N) (a self-contained replacement for the
Schneider citation flagged by the hostile audit) and polarity for the reverse inequality; infinite values included. **R2 PROVED** (S⁻_cyc = 4·S⁻_Q for functions
invariant under both reflections). **R3 PROVED, no smoothness:** the even-dimensional (BP5) equation in integrated form Φ = (k−1)!·J^k ψ, Φ(1) = 0 from R = 1,
and an integrated Rolle lemma give S⁻_Q(ρ − 1) ≥ S⁻_Q(h − 1) + 1 unless K = Bⁿ, which contradicts R2 when the counts are finite; dichotomy: K = Bⁿ or both counts
are infinite. **R4(a) PROVED** (normalization by T = diag(R⁻¹, …, R⁻¹, Z⁻¹); crossings with E_{R,Z} transfer). **R4(b) PROVED** (analytic on the closed interval
⟹ finitely many sign changes ⟹ ellipsoid); remarks: analyticity is needed at the endpoints unless R5's endpoint part holds; for n = 4 a new route to Paper 95
Thm C(d); for even n ≥ 6 the moment conditions of Paper 95 Thm E(c) are removed in the analytic case; no conflict with Thm E(b) (formal versus global). No
discrepancy with the statements.

## Coordinator's verdict, third pass (2026-12-10 02:50 PT)
**VERIFIED (hostile audit C: VALID WITH FIXES; blind reconstruction C, level 1: R1–R4 proved; R5 not reconstructed).** The blind stopped before its summary, but
its proofs of R1–R4 are complete in the report (read by the coordinator) and agree with the hostile audit's line-by-line check. Verified by two passes: the
crossing lemma (C Lemma 1.1) and its quadrant version (Lemma 1.2); **Theorem C1: in every even dimension n ≥ 4, a (BP5) body of revolution with R = Z = 1 whose
radial function crosses the unit circle finitely often on (0, π/2) is the ball (no smoothness)**; Cor. 4.1 (unnormalized: finitely many crossings with E_{R,Z}
⟹ K = E_{R,Z}); **Cor. 4.2: every (BP5) body of revolution in even dimension whose meridian support or radial function is real-analytic on the closed interval
is an ellipsoid.** One pass only (hostile): Cor. 4.3, Props 4.4–4.5, Remark 4.6, §8 (Lemma N₆ ⟹ M₆) and the strengthened negative report for odd n (§5).
Required in the paper: hostile F1 (a precise planar reference; the blind's Lemma 1.1 gives a self-contained proof), F2 (Summary versus Prop. 4.4), F3–F6. Novelty:
Lemma 1.1 NEW AS FAR AS WE CAN TELL (elementary, possibly folklore; closest: Dobbins–Holmsen–Hubard support-curve duality); Theorem C1 and Cor. 4.1 NEW AFAWCT;
Cor. 4.2 NEW for n ≥ 6, for n = 4 a new proof of Paper 95 Thm C(d). **N112 stays PARTIAL (stronger).** Open: the problem itself; even-dimensional solutions of
revolution whose crossings accumulate (Lemma N_n); odd n ≥ 5 beyond the Radon case. Paper 95 version 3 writer and constructor D launched.

## Fourth pass (constructor D, finished 2026-12-10 05:25 PT; `constructor_D.md`, 219 lines, md5 2705345a0db095c00d148963433bf00c) — UNAUDITED
Claims: **Lemma D1** (same-arc crossing lemma: |S⁻_U(h − 1) − S⁻_U(ρ − 1)| ≤ 2 on every open interval U of angles; 5,980 random polygon arcs, no violation, bound
attained); Cor. D1′ (accumulation set 𝒜 closed, reflection-invariant; k-jets of h − 1 vanish at interior points of 𝒜 and their reflections; uses C Prop. 4.5,
hostile-only so far); **Theorem D2 (Lemma N_n: no interior accumulation, even n ≥ 6)** (Euler step + Legendre step with the angle shift ϑ = O(ν^{k−1}F) + a
shrinking-window iteration) ⟹ r_e = 1 (Lemma M₆ for n = 6); **Theorem D3** (contact of order 2k − 1 at the equatorial normal ⟹ h ≡ 1 near both ends; cycle
Fuchsian end → regular end gains ν^k); **Theorem D4: every origin-symmetric convex body of revolution solving (BP5) in every even dimension n ≥ 6 is an
ellipsoid, no smoothness** (given D1–D3, C1, C Prop. 4.5). n = 4: D2 conditional on h ∈ C²; ends open. Odd n: failed (nonlocal half-order step).

## Launched (2026-12-10 05:30 PT)
- Hostile audit D (bc-814cacbf…) → `audit_hostile_D.md` (code in `code_hostile_D/`).
- Blind reconstruction D, level 1 (`blind_statements_D.md`: R1 same-arc crossing lemma, R2 structure at interior accumulation points (incl. C Prop. 4.5), R3 no
  interior accumulation, R4 the two ends, R5 main theorem, R6 n = 4 under C²; bc-5c63bf6b…) → `blind_reconstruction_D.md` (code in `code_blind_D/`).

## Blind reconstruction D (bc-5c63bf6b…, `blind_reconstruction_D.md`, 430 lines, md5 fcc16f9762d0cb5016fa674d0e4a48d8), finished 2026-12-10 05:52 PT — recorded by the coordinator
Level 1 (statements only, `blind_statements_D.md`): **R1–R6 all PROVED; no discrepancy with the statements.** R1 (same-arc crossing lemma, −2 sharp; exact test
on 8000 rational polygons / 102,896 arcs: 0 violations, ±2 attained); R2 (accumulation set closed, reflection-invariant, endpoints included; uses R1, B Prop. 1.2,
Rolle; 0 ∈ 𝒜 iff π/2 ∈ 𝒜); R3 (no interior accumulation, even n ≥ 6: new inequality 0 ≤ h − ρ ≤ Λ|h′|/h at the same angle (Λ = Lipschitz constant of ρ; exactly
tested); with vanishing (k−1)-jet the Euler form is a k-fold integral mapping each window onto its reflection; absorption on ONE fixed window with factor
C·x^{2k−2} — only h ∈ C¹ and the (k−1)-jets used, no shrinking-window iteration); R4 (the same loop at the two ends gains ε^{2k−2}; for n = 6 the hypothesis is
exactly r_e = 1); **R5: every (BP5) body of revolution in even dimension n ≥ 6 is an ellipsoid, no smoothness** (accumulation at π/2 forces R4's hypothesis by Rolle;
R2 at α = 0, R3 in the interior, C1 concludes); R6 (under the stated C², Gronwall). Unrequested, one pass only (blind): for n = 4, if ρ is also C^{1,1} at the two
ends, the body is an ellipsoid. Awaiting hostile audit D.

## Hostile audit D (bc-814cacbf…, `audit_hostile_D.md`, md5 dce7f2bf4b830523195174d95514ceae), finished 2026-12-10 06:06 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate error.** D1 VALID (exact rational test on 19,333 arcs incl. tangencies and coinciding edges; constant 2 attained);
D1′ VALID WITH FIXES (F1: endpoint reflection only half proved — state 'A closed, A ∩ (0, π/2) reflection-invariant, 0 ∈ A ⟹ π/2 ∈ A'; not used by D4); C Prop. 4.5
VALID (second pass); D2 VALID WITH FIXES (F2: constant 2(n−1) false for n ≥ 10, replace by (n−1)(6/5)^(n−2) — any constant works; F3: covering sentence for the
direction windows; F4: degenerate case F(ν_i) = 0 and order of choices); D2′ VALID; D3 VALID WITH FIXES (F5: resolvent identity for the partial fractions; F6: the
pole point in (S4)); **D4 and corollaries VALID** (F7: dependency list — add C Lemma 1.2, B Lemma 1.1, evenness of h about the equator); §5 (n = 4) and §6 (odd n)
accurate as labelled. Most dangerous step (D2 Steps 2–4, the normal–direction angle depending on the unknown): sound, no circularity (shift bounded by F at the
larger window; F halves each step; windows lose at most half their radius); D3's cycle closes the same way. Novelty: **D4 NEW AS FAR AS WE CAN TELL** (only local
results near the ball in the literature); D1–D3 new as stated, methods standard in spirit, D1 possibly folklore.

## Coordinator's verdict, fourth pass (2026-12-10 06:08 PT)
**VERIFIED (hostile audit D: VALID WITH FIXES; blind reconstruction D, level 1: R1–R6 proved, by a partly different route).** Verified by two passes: Lemma D1
(same-arc crossing lemma, −2 sharp); Cor. D1′ in the corrected form (F1); Theorem D2 (no interior accumulation of crossings in even n ≥ 6); Theorem D3 (contact at
the ends ⟹ h ≡ 1 near both ends); **Theorem D4: every origin-symmetric convex body of revolution solving (BP5) in every even dimension n ≥ 6 is an ellipsoid, with
no smoothness assumption**. The blind's route: the inequality 0 ≤ h − ρ ≤ Λ|h′|/h at the same angle and absorption on one fixed window (factor C·x^(2k−2)), no
shrinking windows. One pass only (blind, †): n = 4 under C^(1,1) regularity of ρ at the two ends. Required fixes in the paper: hostile F1–F7. Novelty: D4 NEW AS
FAR AS WE CAN TELL; D1–D3 new as stated (methods standard; D1 possibly folklore). **N112 stays PARTIAL (stronger).** Open: the problem itself (bodies that are not
of revolution); bodies of revolution in ℝ⁴ without extra regularity (crossings accumulating at the pole and the equator); odd n ≥ 5 beyond the Radon case.
Paper 95 version 4 writer launched.

## Fifth pass (constructor E, finished 2026-12-10 07:06 PT; `constructor_E.md`, 434 lines, md5 7ed52da2daa438332d65ff269c6c62e6) — UNAUDITED
Target: n = 4 without smoothness. Claims [proved]: **Theorem E2** (n = 4, the two ends, no regularity hypothesis: h ≡ 1 near the pole and the equator; the R6⁺ loop
closes with the vanishing factor τ(ε) = ε + ℓ_e(ε + δ_e(ε)) in ONE of the two Legendre steps instead of ε²; ℓ_e → 0 because the equator is not a ridge (lem:R4) and
Lemmas G1, G2); **Theorem E1** (n = 4, only h ∈ C¹: no interior accumulation; one-sided R6: accumulation at a from the right transfers to π/2 − a from the left; the
normal cones at the tangency points cannot extend toward the accumulating side; convexity makes the one-sided Lipschitz constants of ρ tend to 0; Gronwall on
one-sided windows); **Theorem E3: every origin-symmetric convex body of revolution in ℝ⁴ solving (BP5) is an ellipsoid, no smoothness** (with D4: every even n ≥ 4);
Lemmas G1, G2 (classical convex analysis); Lemma L (one pass before, re-proved). [numerical] G1 on random polygons; ℓ_e ~ r^(p−1) for superellipses C¹ but not
C^(1,1) at the equator; local Lemma L. Open: odd n, bodies not of revolution.
Hostile audit E and blind reconstruction E (level 1, `blind_statements_E.md`: R1–R4) launched (07:09 PT).

## Hostile audit E (bc-b70b5840…, `audit_hostile_E.md`, md5 e4dc92cd63c302b248fa730c0c67fe14), finished 2026-12-10 07:29 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal, serious or moderate error.** VALID: Lemma L, G1, G2, Lemmas 3.1–3.3, **Theorem E2**, **Theorem E3 (given the verified inputs V1–V6)**,
Corollaries E4, E5. VALID WITH FIXES: Theorem E1. Why the E2 loop closes: every term carries the vanishing factor (the 1/γ of Lemma 3.2 cancelled by the sin y of Lemma
3.1); the equatorial Lipschitz constant → 0 because the equator is not a ridge. Fixes (presentation only): F1 (one constant C₃ for both base points a and b in E1);
F2 (Remark 2 after E2: its closing side sentence needs h′(0+) = 0 — a three-line proof from the equation supplied, or delete; nothing depends on it); F3 (reword the
caveat about the tan argument after Lemma G2); F4 (§9: point to this audit's literature search). Most dangerous step: E1 Steps 3–5 (every ingredient must stay on
the accumulating side) — consistent by hand and numerically. Numerics: G1, monotone normals, E1's comparison-arc mechanism and Lemma L without violations on
random polygons; the equatorial Lipschitz constant → 0 even for a meridian with only a logarithmic modulus of continuity. Novelty: **E3, E4 NEW AS FAR AS WE CAN
TELL** (only local results near the ball); G1, G2 KNOWN (classical); E1, E2 new as stated.

## Blind reconstruction E (bc-842ac41b…, `blind_reconstruction_E.md`, md5 9127936d9e338a4d2bf458e59ed7f167), finished 2026-12-10 07:33 PT — recorded by the coordinator
Level 1 (`blind_statements_E.md`): **R1–R4 all PROVED; none false; no extra hypothesis; only h ∈ C¹ used.** R4 with an exact formula ρ′(ψ±) = −ρ tan(β± − ψ) (β₋ ≤ β₊
the extreme normal angles at the boundary point in direction ψ), so the local Lipschitz constant of ρ tends to 0 wherever the normal is radial (one- or two-sided;
no rate needed); R1 (only the equatorial end needs that smallness; the loop factor C(ε + Λ_e(cε)) → 0 since the equator is not a ridge); R2 (accumulation at a forces
h(a) = 1, h′(a) = 0 and a radial normal limit on the accumulating side; the equation turns left accumulation at a into right accumulation at π/2 − a; Gronwall on the
two mirror windows); **R3: every origin-symmetric (BP5) body of revolution in ℝ⁴ is an ellipsoid** (from R1, R2 and Theorem C1). Noted: the paper's Proposition prop:n4
(and blind D's R6, R6⁺) assumed C² inside and C^(1,1) of ρ at the ends; neither is needed. Numerics: no violation of the planar lemmas.

## Coordinator's verdict, fifth pass (2026-12-10 07:35 PT)
**VERIFIED (hostile audit E: VALID WITH FIXES; blind reconstruction E, level 1: R1–R4 proved).** Verified by two passes: Lemmas G1, G2 (classical; the blind's exact
formula); Theorem E2 (the two ends for n = 4, no regularity hypothesis); Theorem E1 (no interior accumulation for n = 4 with only h ∈ C¹); **Theorem E3: every
origin-symmetric convex body of revolution in ℝ⁴ solving (BP5) is an ellipsoid, with no smoothness assumption** — with the fourth pass's Theorem D4: **(BP5) is settled
for bodies of revolution in every even dimension n ≥ 4 (they are ellipsoids)**; Corollaries E4, E5 (Lemma F and Lemma N₄ of the paper hold; Proposition prop:n4,
Theorem H(b) subsumed). Required fixes: hostile F1–F4 (presentation). Novelty: E3, E4 NEW AS FAR AS WE CAN TELL; G1, G2 KNOWN. **N112 stays PARTIAL (stronger).**
Open: the problem for bodies that are not of revolution; odd n ≥ 5 beyond the Radon case. Paper 95 version 5 writer launched.

## Sixth pass (constructor F, finished 2026-12-10 09:13 PT; `constructor_F.md`, md5 b7b03e3b3e8c0259aa715b498435274c) — UNAUDITED; no audit commissioned
Target: odd dimensions n ≥ 5 for bodies of revolution. **Not reached.** Claimed [proved] (R = Z = 1; m = sign changes of ρ − 1 per quadrant): F1 (a one-sided sign lemma for
the fractional integral I^ν, ν ≥ 1); F2 (for odd n ≥ 5 a non-ellipsoidal solution crosses E_{R,Z} at least twice per quadrant — no lower bound was known for odd n);
F3 (if r_e ≠ Z²/R the signs at all four ends are fixed, so crossings do not accumulate there and a finite m is odd, hence ≥ 3); F4/F6 (accumulation at an end forces
r_e = Z²/R and accumulation at the equator); an exact identity Ψ = −W_K·φ(1−·) − E (W_K > 0 explicit, 0 ≤ E bounded by Lemma L). [conditional] F5: m ≥ (n−1)/2 (Karlin's
variation-diminishing theorem; TP_{k+1} of (t−τ)_+^{k−1/2} assumed, believed classical, not re-derived). [numerical] for n = 5, LP tests: all known sign constraints are
consistent with m = 2 and m = 3 (and sign anti-alignment allows m = 3, 5) — sign counting cannot finish odd n; a proof must use magnitudes. Missing lemma O₅: a (BP5) body of
revolution in ℝ⁵ with R = Z = 1 and finitely many crossings is the ball.
Coordinator's decision (2026-12-10 09:15 PT, owner directive): modest results that do not change the status of N112 (PARTIAL (stronger)); recorded unaudited, no audit
commissioned now.

## Dated note, 2026-12-30 05:37 PT
Problem 5 of Busemann and Petty is solved in the literature for every n ≥ 3: S. Shao, arXiv:2612.41854v1 (submitted on 24 December 2026, 23:00 PT; unrefereed; computer-assisted), Theorem 1.1. Two readers of this project checked the proof independently, repaired one wrong constant (90 ≤ n ≤ 164) and, because the data of the computer tests are not public, the project proved n = 3, 4 and n ≥ 14 again with own certificates (`catalog/recheck/deep_check_N112_A.md`, `catalog/recheck/deep_check_N112_B.md`, `catalog/recheck/code_deep_check_N112_A/`). The results of this record on solutions of Problem 5 (faces, bodies of revolution; 9 and 10 December) are earlier, with other proofs, and stay valid. N112 is now listed as solved in the literature.
