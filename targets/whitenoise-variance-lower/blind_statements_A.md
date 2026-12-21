# Blind reconstruction A — statements-only brief (target `whitenoise-variance-lower`, problem N225, Q2: volume-order variance without a sign condition)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below
independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex`;
- the verified variance lower bound for Kostlan's ensemble (problem N094, item (1)(b)): `targets/kostlan-variance-lower/`
  (constructor A, its hostile audit, its blind reconstruction, `AUDIT.md`); you may cite it by section after checking that its
  hypotheses hold in your setting;
- the literature, in particular Beliaev–McAuley–Muirhead: BMM22 (Probab. Math. Phys. 3 (2022); arXiv:1908.10708), BMM24
  (Ann. Probab. 52 (2024); arXiv:2205.09085), BMM25 (Ann. Inst. Henri Poincaré Probab. Stat. (2025); arXiv:2303.07823);
  Hirsch–Lachièze-Rey (arXiv:2411.11429); McAuley (arXiv:2601.04002); McAuley–Muirhead (arXiv:2501.14707); Nazarov–Sodin
  (NS16, arXiv:1507.02017; NS20, J. Math. Phys. 61 (2020)); Azaïs–Wschebor; Adler–Taylor; Bogachev, *Gaussian Measures*; and
  anything else in print. Download third-party sources to /tmp only.

**Forbidden:**
- every other file in `targets/whitenoise-variance-lower/` (constructor report, code, audits);
- `targets/plane-wave-level/` (a related target under construction in parallel);
- `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
  (`git log`, `git show`) of these files and of `targets/whitenoise-variance-lower/`.

Write only `targets/whitenoise-variance-lower/blind_reconstruction_A.md` and code in `targets/whitenoise-variance-lower/code_blind_A/`.

## Setting
- d ≥ 2, and W is white noise on ℝ^d.
- q : ℝ^d → ℝ is C³, q ≢ 0, and |∂^α q(x)| ≤ A(1 + |x|)^{−β} for all x and all |α| ≤ 3, for some A < ∞ and β > d.
- F = q*W, that is F(x) = ∫ q(x − y) dW(y). It is a centred stationary Gaussian field with covariance K(x) = ∫ q(x + z) q(z) dz.
- There is **no condition on the sign of ∫q**; ∫q = 0 is allowed. Examples: q = Δ(e^{−|x|²/2}), q = ∂₁(e^{−|x|²/2}).
- Fix a level ℓ ∈ ℝ. N_LS(R) is the number of connected components of {F = ℓ} contained in the open cube (−R, R)^d, and
  N_ES(R) is the number of connected components of {F ≥ ℓ} contained in (−R, R)^d. This is the convention of BMM24/BMM25:
  components that meet the boundary of the cube are not counted.

## Claims
- **P1 (volume-order variance, no sign condition).** For every ℓ ∈ ℝ and ⋆ ∈ {LS, ES} there are c > 0 and R₀ < ∞ such that
  Var N_⋆(R) ≥ c R^d for all R ≥ R₀.
- **P2 (positivity of the limiting variance).** Assume in addition that q ∈ C⁴ and that the decay bound holds for |α| ≤ 4.
  Then the limit σ²_⋆(ℓ) of Var N_⋆ / volume given by BMM25, Theorem 3, is strictly positive for every ℓ and ⋆. In particular
  Question 1 of BMM25 has a positive answer for this class of white-noise fields. Check BMM25's hypotheses for this class and
  its box convention.
- **P3 (novelty).** Before this work, no lower bound of volume order (equivalently, σ² > 0) for these component counts was known
  for any q*W with ∫q = 0, and none in the range d < β ≤ 5d/2 even when ∫q > 0. Report KNOWN (citation) or NEW AS FAR AS WE CAN
  TELL (searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (the precise
  missing step). Record that this is a level-1 reconstruction.
- Priority: P1 when ∫q = 0, at the level ℓ = 0 and at some ℓ ≠ 0, for both counts; then P1 in the whole range β > d; then P2;
  then P3. If a claim does not close after a serious attempt, say exactly which lemma you are missing; the coordinator may then
  give level-2 statements.
- If you use a published lemma (for example a stratified Morse lemma of BMM24 or BMM25, or a Kac–Rice formula), state it exactly
  and check every hypothesis in your setting, including the non-degeneracy conventions at the boundary and at the corners of the
  cube.
- Constants are not to be chased.
- A literature check for P3.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`, files < 1 MB).
