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

## Hostile audit (all claims + formalization + literature; bc-197a9444…, `audit_hostile.md`), finished 2026-12-07 08:14 PT — recorded by the coordinator
**Fatal error: Lemma M′ (A6) is false**, also in case (b) of Theorem 5.1, the only place where it is used: m = 1, K = (−∞, 10), V = 1 − x (x ≤ 0),
1 + 0.01x (0 ≤ x < 10), b = δ = 0.01: LHS = 0.99883250946715…, RHS = 0.99888901344171… (relative defects up to 22% in this family). Hence
Theorem 5.1 (A7) is an implication from a false hypothesis; Q2 (κ < 0) is open again.
Verdicts: A1, A4, A5, A9 VALID. VALID WITH FIXES: A2 (add μ(A_δ) > 0; handle point masses), A3 (one citation), A8 (cite [DT] = paper/
dilation-transport Prop. 8.2, not 8.3; it covers monotone C² maps only). Formalization: fair as a first cut, but the κ > 0 negatives follow
from the class definitions by one Jensen step (Push needs only that step); the classes exclude what the Brunn–Minkowski argument uses (a
data-dependent parameter, other sets, nonlinear combination); so Q1 is answered only for these narrow classes and Q3 only partly.
Literature: A1 known (Bobkov–Melbourne, Probab. Surveys 13 (2016) 57–88, Lemma A.3; NSV 2002 Claim; [DT] Prop. 8.1); A2 and A4 partly known
(Borell's marginals; the κ < 0 model as a gamma mixture of exponentials); the Jensen barrier (A3) and A5 new as far as we can tell; no
derivation of a κ ≠ 0 dilation inequality from κ = 0 found.

## Coordinator's conclusion (2026-12-07 08:14 PT)
- **N104 VERIFIED partial, modest (hostile + blind):** A1 (lifting exactness; known), A2 (reduction to 1/N-concave marginals; partly known),
  A3 (Jensen barrier: no linear derivation in (Lin) gives (K_κ), κ > 0, in particular not (1.3); near-definitional but precise; new AFAWCT;
  correction 0 < |A_δ| < |K| at extremal configurations), A4 (gamma mixture lossless at the model; partly known), A5 (naive mixture lemma
  false; new). A8 with fixes (hostile only).
- WITHDRAWN: A6 (Lemma M′) — false (hostile's high-precision counterexample); A7 void. The failure of Lemma M′ is recorded as a numerical
  finding, not a verified theorem.
- Open: derivations outside the narrow classes (data-dependent parameters, other sets, nonlinear combination); κ < 0.

