# AUDIT — bonnesen-constant-sections (N110)

## First pass (constructor A; `constructor_A.md`, md5 682f2a930cb15c231b5ce922ca5a6338, commit 66e4280d)
Claims: Theorem 1 (M_K ≡ P_K pointwise ⟹ ball, d ≥ 3, no regularity); **Theorem 2** (a mirror hyperplane and M_K ≡ c_1, P_K ≡ c_2 ⟹ c_1 = c_2 ⟹
ball) with **Corollary 2.1** (bodies of revolution with M_K, P_K constant are balls, globally, every d ≥ 3) and **Corollary 2.2** (the symmetry group
of a non-ball solution in ℝ³ is finite, chiral or S_{4m}); Proposition 2.3 (non-ball constant-brightness bodies of revolution exist); Proposition 2.4
(profile formulas); §4 (exact projection formula; **Proposition 4.4**: P_K − M_K = ½V_f + O(ε³), V_f(u) = ∫_{C_u}(∂_uf − m_u)²; **Theorem 4.5**:
at second order the problem is V_φ ≡ const for the odd part φ; Lemma 4.6: V_φ ≡ 0 ⟺ φ ∈ H_0 ⊕ H_1); §5 **Theorem 5.1** (polynomial rigidity:
the top harmonic of V_φ is β_L proj_{2L}(φ_L²), β_L = 2πL²[P_{2L−2}(0) − P_{L−1}(0)²] > 0); §6 **Theorem 6.1** (finite-dimensional local theorem);
§7 Lemma 7.1 (tensor Funk identity), equation (E), Lemma V (open), Theorem 7.2 (conditional sketch); §8.1 (families through the ball).
- Hostile audit A (bc-2dcbfe9f…, `audit_hostile_A.md`, md5 2adbc57c3c9d6790101a1ab89811f841), finished 05:12 PT: **no fatal error.** VALID: Theorem 1,
  Theorem 2 and Corollaries 2.1–2.2, Proposition 2.3, §5 (Theorem 5.1), Theorem 6.1, Lemma 7.1 and (E). VALID WITH FIXES (minor): §4 (the C² bounds
  on the radial function ρ must be written out; Prop. 4.4, Thm 4.5, Cor. 4.7 are [proved] in the C³ setting only with them), §8.1 (m2: the remark
  "with Lemma V the polynomial hypothesis can be dropped" needs Lemma V for C³ functions). **Serious S1 (novelty):** Theorem 1 is KNOWN in
  substance: the inclusion CK ⊆ ΠK of the cross-section body in the projection body (Petty 1952; Martini, Arch. Math. 52 (1989); Gardner,
  *Geometric Tomography*, §8.3; Makai–Martini 1996) reduces the pointwise case to Nazarov's equal-constant case; also a corollary of Martini's
  characterization. Novelty otherwise: Theorem 2 and Corollaries 2.1–2.2 NEW AS FAR AS WE CAN TELL (folklore-level); the defect formula,
  Theorem 4.5, Theorems 5.1 and 6.1, §8.1 NEW AS FAR AS WE CAN TELL. Numerics reproduce (including an independent re-implementation).
- Blind reconstruction A, level 1 (bc-8b98f1f6…, `blind_reconstruction_A.md`, md5 ab3a86d477089a5db4eeb0dddad9e3cb), finished 05:12 PT, from
  `blind_statements_A.md`: R1 (Theorem 1; via constant width and strict convexity), R2 (Theorem 2 and the symmetry-group statement; the only
  reflection-free, −I-free non-chiral finite groups are S_{4m}), R3 (defect formula and second-order system; only ‖f‖_{C²} small is needed, absolute
  O(ε³) constant), R4 (polynomial rigidity, same constant β_L), R5 (finite-dimensional local theorem; ε_L not explicit), R6 (families; normalized
  to mean width 2 and Steiner point 0; "real-analytic" = analytic in ε into C³ near 0) — all **proved** independently, no extra hypothesis.

## Coordinator's verdict (05:13 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_A.md`:** Theorem 2 with Corollaries 2.1–2.2 — **no body with
a mirror hyperplane, in particular no body of revolution, answers Bonnesen's question, in every dimension d ≥ 3**, and a counterexample in ℝ³ must
have a chiral or S_{4m} symmetry group; Proposition 4.4 and Theorem 4.5 — near the ball the problem reduces at second order to V_φ ≡ const for
the odd part φ of the support function; Theorem 5.1 — no non-linear odd spherical polynomial solves it; Theorem 6.1 — **local rigidity among
convex bodies whose support function is a spherical polynomial of bounded degree**; §8.1 — smooth families of solutions through the ball whose
leading term is a spherical polynomial are flat, and real-analytic ones consist of balls. New as far as we can tell (Theorem 2 folklore-level).
Theorem 1 is correct but KNOWN in substance (Petty–Martini inclusion CK ⊆ ΠK and Nazarov's equal-constant case); Proposition 2.3 known in
substance. Lemma V and the local problem for general smooth bodies remain open. **N110: PARTIAL (modest).** Paper: `paper/bonnesen-sections/`.
