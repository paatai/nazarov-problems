# AUDIT — target lattice-lebesgue (ATT-nazarov-lebesgue-constants-ball-lower-bound, problem N223)

## Claims under audit (constructor A, finished 2026-12-07 06:14 PT; `constructor_A.md`; conjecture left open)
- Theorem 1 + Corollary 1.1: (C) for all bounded W ⊃ ball ⟺ the lattice statement (Q*_n); if (Q*_n) fails, W = [0,1)ⁿ ∪ Z (Z ⊂ ℚⁿ countable) is a
  counterexample; (C) in dimension n ⇒ (C) in dimension n − 1.
- Lemma 2 (coset restriction); Proposition 3 / Corollary 3.1 (Yudin's theorem re-proved, constant depending only on n and the inradius).
- Theorem 4 + Corollary 4.1: n = 2, fat extreme (H) ⇒ L_λ ≥ (C₀²/(48γ)) ln² λ; covers sets star-shaped w.r.t. a disc, Lipschitz domains, polygons,
  polynomial cusps. Theorem 4′: n ≥ 2, locally convex extreme ⇒ c lnⁿ λ.
- Theorem 5 + Corollary 5.1: protrusions on ≤ N^{1−ε} hyperplanes are removable.
- Open: (Q*_2). [CORRECTED 2026-12-07 09:17 PT: the four-cusp square (Example O) is NOT open — it satisfies the conjecture by localization at a corner of
  the square (constructor B, Corollary C2, verified; in substance Travaglini 1993); fibre/coset methods alone give ln N · ln ln N there.]

## Launched (2026-12-07 06:14 PT)
- Hostile audit (all claims + literature): bc-c711b807… → `audit_hostile.md`.
- Blind reconstruction A, level 1 (`blind_statements_A.md`: A1 = Thm 1, A2 = Cor. 1.1, A3 = Lemma 2, A4 = Thm 5 + Cor. 5.1): bc-71e7a647… →
  `blind_reconstruction_A.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: B1 = Thm 4, B2 = Cor. 4.1, B3 = Thm 4′): bc-16ec5805… → `blind_reconstruction_B.md`.

## Blind reconstruction A, level 1 (bc-71e7a647…, `blind_reconstruction_A.md`), finished 2026-12-07 06:28 PT — recorded by the coordinator
From `blind_statements_A.md` only. **A1 (Theorem 1) VALID** ((b)⇒(a′): the ball contains a translate of Q_N with N ≍ λ; converse by
Bertrand primes p_j and W = [0,1)ⁿ ∪ ⋃ p_j⁻¹(R_j \ Q_{p_j}), coprimality giving only O_C(1) extra points at scale p_j). **A2 (Corollary 1.1)
VALID** (product with {0,…,N−1}). **A3 (Lemma 2) VALID** (characters of the annihilator; dilation x ↦ qx measure preserving). **A4 (Theorem 5 +
Corollary 5.1) VALID** (a hyperplane meets ≤ q^{n−1} residue classes; q > p leaves a free coset; Bertrand q ≤ 2p_N; a translation-uniform
convex-body bound proved by induction from Hanson's inequality, Yudin not needed). Minor caveats: read ε ≤ 1 in Corollary 5.1; in the
example, the subsets of lines must be bounded (W bounded).

## Blind reconstruction B, level 1 (bc-16ec5805…, `blind_reconstruction_B.md`), finished 2026-12-07 06:33 PT — recorded by the coordinator
From `blind_statements_B.md` only. **B1 (Theorem 4) VALID**: GL₂(ℤ) change of coordinates making π the first coordinate, Hanson level by
level, (H) gives the point counts, MPS needs only those; constant C₀²/(48γ) for λ ≥ max((|π|(2/s₀)^γ/κ)², e^{6γ}). **B2(a)–(c) (Corollary 4.1)
VALID** with γ = 1 in every direction ((a) cone from any point to the disc; (b), (c) an open sector at a minimising boundary point).
**B2(d): the ln² conclusion VALID, but the wording "in every lattice direction" is false for (d)** — counterexample: a cusp plus a zero-width
spike fails (H) in direction (−1, 0); (d) satisfies (H) in its own direction π, which is all Theorem 4 needs. **Required fix (C4.1):** state
(H) "in every lattice direction" only for (a)–(c), and "in the direction π" for (d). **B3 (Theorem 4′) VALID** with c = C₀ⁿ/(2ⁿ·6ⁿ⁻¹·n!):
Hanson in direction π, slices near the extreme contain balls of radius ∝ λs, a translation-uniform convex-body bound proved by induction
from MPS and Hanson (Yudin not needed).

## Hostile audit (all claims + literature; bc-c711b807…, `audit_hostile.md`), finished 2026-12-07 06:51 PT — recorded by the coordinator
**No fatal error.** VALID: Theorem 1, Corollary 1.1, Lemma 2, Proposition 3, Corollary 3.1, Corollary 4.1(a), Theorem 4′ (constant a_n/2),
Corollary 5.1, §8. VALID WITH FIXES (all minor): Theorem 4 (F1: λ₀ = max{(2^γ|π|/(κs₀^γ))², 9^γ}; F2: allow open segments), Corollary 4.1(b)
(F2, F3: constants; a one-line cone at the boundary point), 4.1(c) (F4, wording), 4.1(d) (F5, wording; with blind B: (H) in the direction π
only), Theorem 5 (F6: discard hyperplanes containing no lattice points), §7 (F7, three wording fixes). Ledger remarks L1–L4 (L2: withdraw
"the uniformity statement may be new" — DEKL 2017, (1.10)). Computer checks of the Theorem 1 set identity, Lemma 2, the Theorem 5 residue
count, (F6) and the Example O numbers.
Literature: nothing found settles (C). Known: Proposition 3 / Corollary 3.1 (Yudin 1979, same proof; uniform version in DEKL 2017),
Corollary 4.1(c) (polygons: Nazarov–Podkorytov 1995 §0 item 1), as known; Travaglini, Colloq. Math. 65 (1993), Thm 1). Partly known:
Theorem 4′ (Yudin's method; localisation at a vertex in Travaglini 1993; statement not found). Standard: Lemma 2. New as far as we can tell:
Theorem 1, Corollary 1.1, Theorem 4, Corollary 4.1(a), (b), (d), Theorem 5, Corollary 5.1.

## Coordinator's conclusion (2026-12-07 06:51 PT)
- **N223 VERIFIED partial (hostile + blind A + blind B; conjecture open):** (C) ⟺ (Q*_n), with a counterexample W = [0,1)ⁿ ∪ Z (Z ⊂ ℚⁿ countable)
  if (Q*_n) fails; (C) in dimension n ⇒ dimension n − 1; n = 2: L_λ(W) ≥ (C₀²/(48γ)) ln² λ under a fat extreme (H) in one lattice direction —
  sets star-shaped w.r.t. a disc, Lipschitz domains (Ω ⊂ W ⊂ Ω̄), polygons (known), polynomial cusps (in their own direction); n ≥ 2: locally
  convex extreme ⇒ c lnⁿ λ; protrusions covered by ≤ N^{1−ε} hyperplanes are removable (e.g. a disc ∪ bounded subsets of finitely many lines).
- Fixes to apply in a paper: F1–F7, L1–L2 (hostile); ε ≤ 1 and bounded line subsets in Corollary 5.1 (blind A); (H) for 4.1(d) only in
  the direction π (blind B).
- Open: (Q*_2). [CORRECTED 2026-12-07 09:17 PT: the four-cusp square (Example O) is NOT open — it satisfies the conjecture by localization at a corner of
  the square (constructor B, Corollary C2, verified; in substance Travaglini 1993); fibre/coset methods alone give ln N · ln ln N there.]

## Constructor B (bc-ce67d81c…, `constructor_B.md` v3), finished 2026-12-07 08:38 PT — claims under audit (unaudited)
- Lemma 1 (localization by μ̂(· − v), Travaglini's vertex localization); Theorem C (clean corners of admissible cones); Theorem C′ (convex caps);
  Corollary C1; **Corollary C2: Example O satisfies the conjecture** (‖ℤ² ∩ (NW_O + b)‖ ≥ (C₀²/16)[ln²(0.0041N) − 2.41], N ≥ 343) — this would
  refute constructor A §7 (and the paper's §7) that Example O is open; in substance a remark of Travaglini (1993) on partially polygonal sets;
  Corollary C3: the conjecture for planar W with a curved locally convex boundary arc, a cone at an extreme point, or a boundary that is a finite
  union of C² arcs (cusps allowed); Corollary C4 (one clean corner of Q_N suffices).
- Theorems A₀/A (multiscale localization), Lemma Q, Theorem B (perturbation), Lemma W, Corollaries B1–B4 (clean right angles with constants free
  of C₀; protrusions on lines; wedges/cusps; sparse protrusions); Proposition D (structure of a counterexample to (Q*_2)); Fact F (fractional
  relaxation false); Proposition E (quasi-periodic dithering; (BA) for α = (θ, θ²), θ cubic; general α conditional on Schmidt).
- Open: (Q*_2) for protrusions of positive density near every corner at almost all scales, not quasi-periodic (missing lemma ML-B).

## Launched (2026-12-07 08:38 PT)
- Hostile audit B (all of constructor B + literature): bc-e4291412… → `audit_hostile_B.md`.
- Blind reconstruction C, level 1 (`blind_statements_C.md`: localization part C1–C6): bc-dcb40884… → `blind_reconstruction_C.md`.
- Blind reconstruction D, level 1 (`blind_statements_D.md`: multiscale part D1–D7): bc-861cef63… → `blind_reconstruction_D.md`.
- Consequence for the paper (`paper/lattice-lebesgue/`, round-1 re-reviews running): finalization deferred until constructor B's results are
  verified and incorporated (its §7 presents Example O as open).

## Independent confirmation of Corollary C2 (2026-12-07 08:47 PT)
Paper audit 1's re-review (bc-97987381…) found, independently of constructor B, that Example O is not open: W_O coincides with the square near each
corner (cusp half-width ≤ 1/e < ½), and Travaglini's vertex localisation (Colloq. Math. 65 (1993), pp. 107, 110) gives L_N(W_O) ≳ ln² N
(checked by proof and numerically). Recorded as supporting evidence for C2; the formal verification is by hostile B and blind C.

## Blind reconstruction D, level 1 (bc-861cef63…, `blind_reconstruction_D.md`), finished 2026-12-07 09:07 PT — recorded by the coordinator
From `blind_statements_D.md` only. **All seven claims VALID**, own proofs: D1 (|F∗ν| ≤ |F|∗μ, Tonelli; enlarged dyadic shells overlap ≤ 2×2,
K = 4); D2 (Re g_L = ½ + ½ρ_L, Im g_L = ½∫ρ_L(u)cot π(s−u)du; 0.1321 and 0.0174 reproduced); D3 (D1 + quadrant model; Cauchy–Schwarz and
Parseval for the error); D4 (tail bound; a lattice line costs O(1/min L); summation by parts for (c); caveat: ε ≤ 1 in (b)); D5 (constants
reproduced); D6 (Poisson summation); D7 (norm argument for cubic θ; Minkowski's second theorem gives a sublattice on one coset of which R_N is a
convex lattice set; Hanson + MPS give (2/9 − o(1))C₀² ln² N, implying the stated bound for N ≥ N₀(α); the constants 1344 and 1/12 not re-derived).

## Blind reconstruction C, level 1 (bc-dcb40884…, `blind_reconstruction_C.md`), finished 2026-12-07 09:12 PT — recorded by the coordinator
From `blind_statements_C.md` only, own proofs:
- C1 (Lemma 1, localization) VALID: the localized series is the μ-average of shifted copies of F_f.
- C2 (Theorem C, clean corners) VALID: Fejér tent weight (≥ ¼ near the corner, norm 1) + C1, then Hanson's fibre inequality along π from the
  vertex, MPS on fibre i (≥ λi − q points); the right-angle constants (0.0318, 2.41) reproduced for the convex type; the complementary type has
  the extra −1 (so that line holds only with −ε, as in the theorem's general form).
- C3 (Theorem C′, convex caps) VALID with the stated constants (Brunn's concavity: ≥ ⌈λi⌉ − 1 points on fibre i).
- **C4 (Corollary C2: Example O satisfies the conjecture) VALID**: the corner (1,1) of the square is a clean right angle of radius (½ − e⁻¹)N.
- C5 (Corollary C3, tame planar sets) VALID (for regular C² arcs): (a) a rational direction near a single-point face gives small caps, then C3;
  (b) extremality forces admissibility, then C2; (c) nonzero curvature ⇒ (a), otherwise W is a polygon ⇒ (b).
- **C6 (Corollary C4(i)) INVALID as stated**: R = Q_N with r → ∞ is a counterexample (the right side grows with r); true with r ≤ N, and the
  one-sided case holds. Required fix: add r ≤ N (equivalently use min(r, N)).

## Hostile audit B (constructor B + literature; bc-e4291412…, `audit_hostile_B.md`), finished 2026-12-07 09:17 PT — recorded by the coordinator
**VALID WITH FIXES; no fatal error.** Valid as written: Lemma 1, Theorems C, C′, Corollaries C1, C2, C3(b), C4(ii), Theorems A₀/A, Lemma Q,
Theorem B, Lemma W, Corollaries B1–B4, Fact F, Proposition E, (BA) for cubic θ. Fixes: C3(a) a smaller s₀ so that the cap section has positive
length; C3(c) the arcs must be regular and embedded; C4(i) needs r ≤ N; Proposition D item 2: drop "for L₁ = 8 and every L₂" and "at every
scale"; B3: reword the cusp remark; F6 novelty wording; §8: the sentence "≤ 1.5 for a, b ≤ 4" is false (ratio 1.845 at (4,4); no proof uses it).
Example O: constructor A's §7 claim that it is open is refuted by C2 (checked by hand and numerically). Constructor B's §8 numerics reproduce for
N ≤ 256 apart from that sentence.
Literature: C2 is in substance a remark of Travaglini (Colloq. Math. 65 (1993)) on partially polygonal sets, without written proof; C3: the curved
case is Liflyand–Ramm–Zaslavsky, J. Fourier Anal. Appl. 2 (1996) 287–301 (power growth ≳ N^{1/2}); every cusp domain in class (c) has a curved arc,
so the claim "covered by no earlier result we know" must be withdrawn; Theorem C partly known (Travaglini's sketch); C4(ii) known (Kolomoitsev–
Lomako, Trans. AMS 370 (2018), Thm 4.2); new as far as we can tell: Theorem C′, Theorems A/B, Lemma Q, Corollaries B1–B4, Proposition D,
Proposition E. (Ash–De Carli 2009 assert the p = 1 lower bound for every bounded set without proof; treated as unsupported.)

## Coordinator's conclusion on constructor B (2026-12-07 09:17 PT)
- **VERIFIED (hostile B + blind C + blind D), with the fixes above:** localization (Lemma 1; Theorem C clean corners; Theorem C′ convex caps;
  Corollaries C1, C2 — Example O satisfies the conjecture —, C3 tame planar sets (regular embedded C² arcs; curved case known by LRZ 1996),
  C4 with r ≤ N); multiscale localization and the perturbation theorem (A₀/A, Lemma Q, Theorem B, Lemma W, Corollaries B1–B4: clean right angles
  with constants free of C₀, protrusions on lines, wedges/cusps, sparse protrusions); Proposition D (structure of a counterexample, item 2 weakened);
  Fact F; Proposition E (quasi-periodic dithering, (BA) for cubic θ; general α conditional on Schmidt).
- N223 remains VERIFIED partial (conjecture open). Open: (Q*_2) for protrusions of positive density near every corner at almost all scales that
  are not quasi-periodic (missing lemma ML-B).
- Paper: version 2 required (R5 of paper audit 1; constructor B's verified results).

## Third round (constructor B2, second pass; `constructor_B2.md`, md5 8b905ae21708aeee43ff1fb610d44f9f, commit 175383f4)
Target: the missing lemma ML-B (the paper's Problem prob:MLB) and (Q*₂) for a class of sets R. Claims: Lemmas 1.1–1.3; **Theorem 1** (every
Λ-doubly Lipschitz set, e.g. the diamond and Z² ∩ (NP + b) for convex polygons P without horizontal or vertical edges, has O_{c,K,Λ}(log N) good
pairs, so ML-B fails, with C = 2); **Theorem 2** (random halos with a smooth profile: with probability ≥ 0.4, ‖R‖ ≥ c_φN and at most K + O(log N)
good pairs); **Theorem 3** ((Q*₂) for unions of m convex sets K_i ⊂ [−CN, CN]² with Q_N ⊂ R = Z² ∩ ∪K_i: ‖R‖ ≥ C_0² ln²N/(1728·9^m) for
N ≥ (1344m√C)^{4·3^{m+1}}); **Theorem 4** (rectilinear sets, at most m cuts per axis: ‖R‖ ≥ 0.00218(log₂N − 3 − (m−1)(2log₂m + 35.3))₊², absolute
constant, no upper containment); B2-8 (thin frames, by Hanson); B2-9; §6 consequences for the route; §7 numerics.
- Hostile audit B2 (bc-308a4178…, `audit_hostile_B2.md`, md5 ef1b26c01f759a05c1746f61dee2c1c2), finished 04:10 PT: **no fatal error.** Lemmas 1.1–1.3
  and B2-9 VALID; Theorems 1–4 and B2-8 VALID WITH FIXES (ten minor fixes: wording, citations). **Serious S1:** the conclusion of §6.2 and §0.1
  that no "one matched witness per scale" statement can prove (Q*₂) does not follow — the halo has norm ≍ N and the diamond satisfies ML-B in a
  suitable frame; ML-B restricted to ‖R‖ ≤ A ln²N with R-dependent frames is not refuted and would still suffice (replacement text given).
  Five numerical claims of §7 are inaccurate (no proof uses them). Novelty: fixed configurations are known (Travaglini 1993, Theorem 1,
  attributed to Podkorytov; Nazarov–Podkorytov 1995; they also follow from the paper's thm:fat with cor:protrusions(ii)); Theorems 3 and 4 are
  new only in their uniformity (pieces and cuts may depend on N; an absolute constant and no upper containment in Theorem 4); the negative
  answer to ML-B is new (ML-B is the paper's own problem); Ash–De Carli's assertion for all bounded sets is unsupported.
- Blind reconstruction B2, level 2 (bc-baa0d94a…, `blind_reconstruction_B2.md`, md5 8d819bbb7efacfd81d13d7f24a8a509a), finished 04:16 PT, from
  `blind_statements_B2.md`: R1 (ML-B fails for the diamond and all doubly Lipschitz sets), R2 (Theorem 3, with N₀ = (500m√C)^{4·3^{m+1}}), R3
  (Theorem 4, with c = 0.00243 and C(m) = 3 + (m−1)(27 + log₂(m−1))), R4 (thin frames, without R ⊂ [−CN, CN]²) — all proved independently; no claim
  false. Blind-only remarks (not audited, not claimed): octagons refute ML-B for 1 < C < 3/2; read literally ML-B fails for N ≤ 7; for C = 1 its
  large-N form holds.

## Coordinator's verdict, third round (04:18 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_B2.md`:** Theorem 1 and Theorem 2 — **the missing lemma ML-B
of the paper has a negative answer** (diamond; all doubly Lipschitz sets; random halos), so the route "ML-B ⇒ (Q*₂)" is closed as stated;
Theorem 3 — (Q*₂) for unions of boundedly many convex sets, uniformly in N-dependent pieces; Theorem 4 — (Q*₂) for rectilinear sets with an
absolute constant and no upper containment; B2-8 (thin frames). New as far as we can tell, with the novelty of Theorems 3 and 4 restricted to
uniformity (fixed configurations are classical). **§6.2 and §0.1 are corrected per S1:** ML-B restricted to sets of small norm, with R-dependent
frames, remains open and would suffice. §7 numerics are evidence only (five values inaccurate). **N223 stays PARTIAL (slightly stronger)**;
Conjecture C and (Q*₂) remain open. Paper: version 3 of `paper/lattice-lebesgue/`.
