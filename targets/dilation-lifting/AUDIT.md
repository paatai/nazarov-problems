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
