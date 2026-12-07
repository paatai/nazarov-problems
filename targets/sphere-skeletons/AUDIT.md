# AUDIT — target sphere-skeletons (P037-Q7, problem N069)

## Claims under audit (constructor A, finished 2026-12-07 09:21 PT; `constructor_A.md`; classification open even for N = 3)
- Theorem 1: structure on the sphere for MS configurations (connected skeleton, N disc faces of area 4π/N, S = N + M − 2, isthmus ⇔ loop saddle;
  (f) a degree-2 loop vertex forces N = 2). Proposition 2 (a.s. nondegenerate critical points); Proposition 3 (realisation principle).
- Lemmas 3.1–3.2, Theorem 4: critical points = fixed points of z ↦ conj(R(z)), R = p′/(Np − zp′), maxima attracting; M ≤ 2N − 4, S ≤ 3N − 6,
  #crit ≤ 5N − 10 (Khavinson–Neumann argument), sharp for N = 3, 4, 6, 12.
- Theorem 5: 𝒯₁, 𝒯₂ exactly; figure-eight and theta in 𝒯₃ (𝒯₃ ⊂ six maps; = {figure-eight, theta} conditional on Conjecture C).
- Families: dipoles, Platonic configurations, petals, nested chains. Open: Lemma P (no persistent saddle connection), Conjecture C.

## Launched (2026-12-07 09:21 PT)
- Hostile audit (all claims + literature): bc-797d7d24… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: S1 = Thm 1, S2 = Prop. 2, S3 = Lemmas 3.1–3.2 + Thm 4, S4 = Thm 5): bc-d11255dd… →
  `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-d11255dd…, `blind_reconstruction.md`), finished 2026-12-07 10:04 PT — recorded by the coordinator
From `blind_statements.md`, `NOTE.md` §§1–5 and [Iva3] only, own proofs. **S1, S2, S4 VALID; S3 VALID WITH ONE CORRECTION**:
- S1 (Thm 1): the flow modelled by a polynomial vector field with sinks at the points; basins are discs swept from small discs around the
  points, area 4π/N from div(−∇V) = N/2 and Green's formula; faces and connectedness from connected basin boundaries; S = N + M − 2 by
  Poincaré–Hopf; isthmus ⇔ loop saddle by the Jordan curve theorem and Euler's formula.
- S2 (Prop. 2): ∂_zV is a submersion in the point positions; Sard.
- S3 (Lemmas 3.1–3.2, Thm 4): at critical points R′ = −∂²V/∂∂̄V, so nondegenerate maxima are attracting fixed points of z ↦ conj(R(z)); Fatou
  puts a critical point of R in each immediate basin, giving M ≤ 2N − 4 (hence S ≤ 3N − 6, #crit ≤ 5N − 10); Platonic cases by symmetry and
  exact counts. **Correction:** "a local maximum iff |R′(z₀)| < 1" (constructor's Lemma 3.2, and the blind statement) fails at a degenerate
  maximum (a = {±1/√3, ±i}, z = 0, where |R′| = 1); the correct statement is "a nondegenerate local maximum iff |R′(z₀)| < 1", which is all
  the bounds need (they concern MS configurations).
- S4 (Thm 5): a = {−t, 0, t} gives the figure-eight at t = 1 and the theta at t = √3; positive probability by structural stability; the
  six-map list from M ≤ 2 and rotation systems.
Blindness incident (disclosed in the file): at 17:57 UTC a keyword search displayed nine lines of `NOTE.md` §6 (one-line statements and tags of
items L4, L6, L7, L7′, L9, L10; no proofs), after §§1–5 of the reconstruction, including the six-map list and its enumeration, were written;
nothing there was changed afterwards (later edits: rigor and citation fixes, listed in its §6). Coordinator's assessment: independence intact;
the reconstruction counts as level 1.
Status: S1–S4 blind-verified (S3 with the correction); hostile audit (bc-797d7d24…) running.

