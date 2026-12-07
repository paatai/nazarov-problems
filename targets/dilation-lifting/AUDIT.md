# AUDIT — target dilation-lifting (P051-Q1, problem N104)

## Claims under audit (constructor A, finished 2026-12-07 07:40 PT; `constructor_A.md`; question not settled in general)
"Deduce" formalized as the classes (Cyl), (Lin), (Push), (1D+) (`NOTE.md` §2).
- A1, A2: cylinder liftings are exact; (1.3) in all dimensions ⟺ (K_{1/N}) for 1/N-concave marginals (the missing step is (1.1) ⇒ (1.3) in a
  fixed dimension).
- A3: Jensen barrier — every (Lin) derivation outputs at most μ(A_δ)^δ; no (Lin) derivation gives (K_κ), κ ∈ (0,1], in particular not (1.3).
- A4: κ < 0, the gamma mixture is lossless at the model ν_κ. A5: the naive mixture lemma is false (√2(π+2)/8 < 10/11).
- A7: (K_κ), κ < 0, n = 1, from (LC) in (1D+) by the gamma mixture — conditional on Lemma M′ (A6, numerical evidence only).
- A8: (Push) in dimension one forces T affine (by citation). A9: Hölder in s cannot prove Lemma M′.

## Launched (2026-12-07 07:40 PT)
- Hostile audit (all claims + formalization + literature): bc-197a9444… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: C1 = A1, C2 = A2, C3 = A3, C4 = A4, C5 = A5): bc-126f0743… → `blind_reconstruction.md`.

## Blind reconstruction, level 1 (bc-126f0743…, `blind_reconstruction.md`), finished 2026-12-07 08:01 PT — recorded by the coordinator
From `blind_statements.md` only, own proofs:
- C1 (A1) VALID: along any segment of K̃, Ã's share equals A's share of the projected segment; for ⊂, only segments with x as an endpoint are
  tested, and these always lift.
- C2 (A2) VALID: (a) from C1 and ν(K̃ ∩ P⁻¹S) = μ(S); (b) a 1/N-concave μ is the marginal of a convex body {y ∈ p^{1/(N−d)}(x)Q}; apply (1.3) to its
  closure (boundary points are null).
- C3 (A3) VALID with one correction: the extremal-configuration clause needs 0 < |A_δ| < |K| (A = K fails it); proof by Jensen and u^δ < φ_κ(u).
  Assessment: (Lin) means averaging (LC) over log-concave pieces of μ, so C3 is near-definitional; it excludes relative cores, other sets or δ′,
  nonlinear aggregation, non-affine maps and other inputs.
- C4 (A4) VALID: exponential components, π = Gamma(m, 1), Laplace transform (1 + a/m)^{−m}.
- C5 (A5) VALID: G = 5/6 and ∫₀¹ √(1 − t²/2) dt = √2(π+2)/8 ≈ 0.90891 < 10/11.

