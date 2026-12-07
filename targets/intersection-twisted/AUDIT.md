# AUDIT — target intersection-twisted (P068-Q1 / P076-Q1, problem N107)

## Claims under audit (constructor A, finished 2026-12-07 11:38 PT; `constructor_A.md`)
- Lemma 1: |IK|^n ≤ |K|^{n−1}|I²K| for every star body, equality iff I²K = cK (Lutwak's identity + Hölder); the GL-invariant Busemann ratio
  β(K) = |IK|/|K|^{n−1} is nondecreasing along I-orbits.
- Theorem A (modulo MSY Thm 1.1): n ≥ 3, I^m K = TK (any m ≥ 1, T ∈ GL(n)) ⇒ K is a centred ellipsoid — a complete positive answer to Lutwak's
  question for star bodies, including the twisted equations IK = TK and I²K = cRK. (The scalar periodic case I^{2r}K = cK is implicit in Lin,
  arXiv:2611.23812, Thm 1.2 at m = n − 1, with MSY — per the constructor.)
- Proposition 4.1 (MSY-free): I²K = cRK ⇒ RK = K. Proposition 4.2: exact description of the admissible T.
- Theorem B: global attraction d_BM(I^j K, B_n) → 1 for origin-symmetric convex bodies. Theorems C, D: for star bodies d_BM(I^j K, B_n) → 1 or → ∞.
- Open (Lemma M): no orbit escapes (liminf d_BM < ∞); approximate ball∪cylinder/ball∪disc 2-cycles show β alone cannot give it.

## Launched (2026-12-07 11:38 PT)
- Hostile audit (all claims + literature, especially the novelty of Lemma 1): bc-0dee2f76… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: T1 = Lemma 1, T2 = Thm A, T3 = Prop. 4.1, T4 = Prop. 4.2, T5 = Thm B, T6 = Thms C, D):
  bc-fcd39886… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-fcd39886…, `blind_reconstruction.md`), finished 2026-12-07 12:03 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–3 and the cited theorems only, own proofs. **T1, T2, T3, T5, T6 VALID; T4 VALID WITH FIXES**:
- T1 (Lemma 1): Lutwak's identity gives |IK| = Ṽ_1(K, I²K); Hölder with its equality case gives |IK|^n ≤ |K|^{n−1}|I²K|, equality iff I²K = cK.
- T2 (Theorem A, uses [MSY]): β is GL-invariant and nondecreasing along I, so I^m K = TK forces β(IK) = β(K), hence I²K = cK, hence an ellipsoid.
- T3 (Proposition 4.1, no [MSY], n ≥ 2): the same squeeze plus a volume comparison.
- T4 (Proposition 4.2): the "iff" is right with λ > 0 free; the solution-set clause read literally is false — AB_n solves I^m K = TK only if
  λ = c_m(A), which pins the volume (for even m, λ = |det T|^{1/n}); the corrected clause: the solutions are the ellipsoids AB_n compatible with T
  with the volume fixed by λ.
- T5 (Theorem B): compactness from Busemann, John and Blaschke; cluster points are ellipsoids (equality case + [MSY]); then [FNRZ].
- T6 (Theorems C, D): VALID in the strong form for all star bodies — two iterations of I (n ≥ 4) or three (n = 3) make d_BM-bounded sets
  compact. Side remark: FNRZ's printed Radon decay k^{−(d−2)} should read k^{−(d−2)/2}.
Status: T1–T6 blind-verified (T4 with the fix); hostile audit (bc-0dee2f76…) running — novelty of Lemma 1 to be decided there.

