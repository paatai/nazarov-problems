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
Status: T1–T6 blind-verified (T4 with the fix).

## Hostile audit (all claims + literature; bc-0dee2f76…, `audit_hostile.md`), finished 2026-12-07 12:28 PT — recorded by the coordinator
**No fatal error.** VALID (modulo MSY Thm 1.1, FNRZ Thm 1 and standard facts): Lemmas 2.1–2.4, **Lemma 1** with its equality case, Lemma 2,
**Theorem A** for every period m and every T ∈ GL(n), Propositions 4.1 (MSY-free), 4.2, §4.4, **Theorems B, C, D**, Lemma 6.1, §6.4, §6.5(a)–(b).
VALID WITH FIX: Remark 3.1 (F1: a line showing that I respects null sets). INVALID AS TAGGED (not fatal; nothing depends on them): §6.5(c)–(d)
and `NOTE.md` C10 (F4: the leading-order model's hypothesis is false — off by up to 11.5% in a regime holding 77.5% of the volume; the exact
first-step constant is 0.986, not 1.081; the cylinder/disc family is not invariant; retag [heuristic]; a weak form of (d)(i) is provable in a few
lines). §7 numerics: evidence only; exact Banach–Mazur distances confirm lingering at 7–33 for about 9 steps; "the model improves as r → 0" is false
(F5). Literature (F2, F3): **Lemma 1 is known in substance** — Wei–Wang–Lu, Ann. Polon. Math. 113 (2015) 243–252, Thm 4.2 at i = 0 (index
misprint), and verbatim as inequality (7.3) in Lin, arXiv:2611.23812 (Nov 2026, unrefereed); the mechanism is the standard dual class reduction
(Lutwak–Zhang 1997). **The scalar periodic case** I^{m}K = cK follows at once from Lin 2026 + MSY. **The GL-twisted case and Theorems B–D** were not
found anywhere (the twisted case is a three-line corollary of the known inequality, GL-invariance and MSY).

## Coordinator's conclusion (2026-12-07 12:28 PT)
- **VERIFIED (hostile + blind):** Theorem A — for n ≥ 3, every star body K with I^m K = TK (any m ≥ 1, any T ∈ GL(n)) is a centred ellipsoid; in
  particular Lutwak's question (FNRZ) has a positive answer, and the twisted equations IK = TK, I²K = cRK have only ellipsoidal solutions. Ingredients:
  the monotonicity of the Busemann ratio along I-orbits (Lemma 1, known in substance: Wei–Wang–Lu 2015; Lin 2026) and the published theorem of
  Milman–Shabelman–Yehudayoff (Invent. Math. 2025). We found no statement of the full answer in the literature (Spektor 2026 calls m ≥ 3 open); the
  scalar case is an immediate corollary of Lin 2026 + MSY. Also verified: Proposition 4.1 (MSY-free), Proposition 4.2 (with the blind's fix:
  the volume of the solution is fixed by λ), Theorem B (global attraction to the ball modulo GL for origin-symmetric convex bodies), Theorems C, D
  (for star bodies d_BM(I^j K, B_n) → 1 or → ∞) — new as far as we can tell.
- RETAGGED [heuristic]: §6.5(c)–(d) (approximate 2-cycles), `NOTE.md` C10.
- **N107: SOLVED** (answer yes; credit as above). Open (beyond the question): whether some star-body orbit escapes (Lemma M), i.e. global attraction
  for all star bodies.

