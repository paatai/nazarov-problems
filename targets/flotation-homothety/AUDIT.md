# AUDIT — flotation-homothety (P144-Q1 / N123)

## Claims under audit (constructor A, finished 2026-12-08 07:18 PT; `constructor_A.md`)
No counterexample. **Theorem 9**: if origin-symmetric planar K_n satisfy K_n^{D_n} = λ_nK_n with D_n → 1/2 and, after linear maps, converge in C² to a C²_+ body
K_0, then K_0 is an ellipse; **Corollary 10**: the continuation route from smooth non-elliptic Radon bodies to symmetric counterexamples fails (exact
obstruction k(x) = k(x*) at order λ², with k(x)k(x*) = c^{−4}); compactness form. Ingredients: Lemma 1 (cap-area reformulation; planar Meyer–Reisner identity;
midpoint characterization), Proposition 2 (limits are Radon bodies), Lemmas 3–4 (uniform second-order expansion, Ψ₂ = −h³κ_y/(6a³)), Lemmas 5–7 (conjugacy
involution; centro-affine relation), Lemma 8 (quadratic defect). Numerics: solves started at Radon bodies converge back to the disc. Main gap: Lemma L* (local
rigidity near ellipses uniform as D → 1/2); non-smooth Radon limits (e.g. the affine-regular hexagon) remain a possible source of counterexamples.

## Launched (2026-12-08 07:20 PT)
- Hostile audit (all claims + literature): bc-44fc5471… → `audit_hostile.md`.
- Blind reconstruction, level 1 (G1 = Lemma 1, G2 = Prop. 2, G3 = Lemma 4, G4 = Lemmas 5, 7, G5 = Lemma 8, G6 = Theorem 9 + Cor. 10): bc-df539bbb… →
  `blind_reconstruction.md`.

## Hostile audit (bc-44fc5471…, `audit_hostile.md`), finished 2026-12-08 07:47 PT — recorded by the coordinator
No gap; **overall VALID WITH FIXES**. Lemma 1 VALID WITH FIXES (F1: the uniform slope bound in the approximation step needs a corrected justification);
Proposition 2, Lemmas 3–8 VALID (Lemma 6 only a formal tool); **Theorem 9 VALID** (simplification: Lemma 8 is not needed — the trivial F ≥ F∘ψ suffices; the
C²_+ hypothesis on K₀ is redundant); Corollary 10 VALID WITH FIXES (F2: "every C² neighbourhood …" is false as written — replace by "there exist η, ε > 0 such
that …"; F3: "the continuation route fails in the C² topology"). Independent numerics confirm the key identities (c⁴k(x)k(x*) = 1 to 10⁻¹⁰ on an exact
non-elliptic Radon body). Novelty: Theorem 9, Corollary 10 and the single-body corollary NEW AS FAR AS WE CAN TELL; Proposition 2 known (Zawalski 2025);
Lemma 1(b) known (Meyer–Reisner 1991); Lemma 5 classical; Lemma 7's identity unstated but follows in one line from Balestro–Martini–Teixeira 2018 (cite it);
residual risk: Marcondes–Stancu 2026 read in abstract only.
Status: hostile passed.

## Blind reconstruction, level 1 (bc-df539bbb…, `blind_reconstruction.md`), finished 2026-12-08 07:48 PT — recorded by the coordinator
All six claims **VALID** with complete own proofs (numerics evidence only): G1 (Lemma 1; key step: for symmetric K the cap reflected through the chord midpoint
stays inside K, so every support line of K_δ cuts off exactly δ; the parenthetical needs λ ∈ (0,1); strict convexity suffices); G2 (Prop. 2; (a) even
‖Φ_λ − Φ₀‖ ≤ λR²/2 for every λ); G3 (Lemma 4; "common modulus" read as a modulus of ∂²_u on |u| ≤ r/2 with λ ≤ r/(2R)); G4, G5 (Lemmas 5, 7, 8; C_*
explicit); G6 (Theorem 9 + Corollary 10: on the limit body G3 and G5 force k(p) = k(p*), and G4 gives k(p)k(p*) = c⁻⁴, so k is constant and K₀ is an
ellipse). No substantive repair.

## Coordinator's verdict (2026-12-08 07:48 PT)
**VERIFIED (hostile audit + blind reconstruction): Theorem 9** — C² limits (after linear normalisation) of origin-symmetric planar solutions of K^D = λK with
D → 1/2 are ellipses; **Corollary 10** (with F2, F3) — the continuation route from smooth non-elliptic Radon bodies to symmetric counterexamples fails in the
C² topology; compactness form. Supporting: Lemma 1 (with F1), Proposition 2 (known: Zawalski 2025), Lemmas 3–8. Credits: Meyer–Reisner 1991 (Lemma 1(b)),
Zawalski 2025 (Prop. 2), Balestro–Martini–Teixeira 2018 (Lemma 7's identity follows in one line). **N123 PARTIAL**: the symmetric global case for a single D,
local rigidity uniform as D → 1/2 (Lemma L*) and non-smooth Radon limits remain open.

