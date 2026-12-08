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
Status: hostile passed; blind reconstruction (bc-df539bbb…) running.

