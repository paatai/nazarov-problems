# Blind reconstruction A — statements-only brief (target `analytic-upper-tail`, problem N095(a), upper tail beyond Bargmann–Fock)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below
independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex` (items (1)–(8) of "Our progress" are verified);
- the verified files behind items (1)–(7): `targets/nodal-concentration-bf/` (constructors A and B, their audits and blind
  reconstructions, `AUDIT.md`) and the final paper `paper/nodal-concentration-bf/` (items (1)–(4)); you may cite them by section
  after checking that their hypotheses hold in your setting;
- the literature, in particular NS16 (arXiv:1507.02017), Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760), McAuley
  (arXiv:2601.04002), Lakshmi Priya (arXiv:2012.10302), Rivera–Vanneuville, Beliaev–Muirhead–Rivera, Hörmander (*The Analysis of
  Linear Partial Differential Operators I*, Gevrey classes), and anything else in print.

**Forbidden:**
- every other file in `targets/analytic-upper-tail/` (constructor report, code, audits);
- `targets/kostlan-upper-tail/` (a related target under review in parallel);
- `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
  (`git log`, `git show`) of these files and of `targets/analytic-upper-tail/`.

Write only `targets/analytic-upper-tail/blind_reconstruction_A.md` and code in `targets/analytic-upper-tail/code_blind_A/`.

## Setting
As on the sheet: W is white noise on ℝ², F = q*W for a real kernel q, S ⊂ ℝ² is a bounded open convex set containing the
origin, N_S(R;F) is the number of components of Z(F) contained in RS, ν > 0 is the Nazarov–Sodin constant of F, and
N^{≥δ}_S(R;F) is the number of components of Z(F) contained in RS with diameter at least δ.

**The analytic class 𝒜.** q ∈ 𝒜 if q is real on ℝ², q ≢ 0, and for some τ > 0, A < ∞ and β > 2, q extends holomorphically to
the tube T_τ = {x + iy ∈ ℂ² : |y| < τ} with |q(x + iy)| ≤ A(1 + |x|)^{−β} on T_τ. (Examples: the Bargmann–Fock kernel,
e^{−xᵀMx} with M positive definite, sech x₁ sech x₂, and (1 + |x|²)^{−γ} with γ > 1, whose covariance decays only like |x|^{−2γ}.)

**The Gevrey class 𝒢^𝔰.** For 𝔰 ≥ 1: q is real, smooth, q ≢ 0, and |∂^α q(x)| ≤ A B^{|α|} (|α|!)^𝔰 (1 + |x|)^{−β} for every
multi-index α and every x, for some A, B < ∞ and β > 2. For 𝔰 > 1 this class contains compactly supported kernels, i.e.
finite-range fields.

## Claims
In each claim ε > 0 and δ ∈ (0, 1] are fixed, and c > 0, C < ∞, R₀ < ∞ depend on q, S, ε (and δ).
- **Y1 (upper tail at speed R).** For q ∈ 𝒜: P{N_S(R;F) > (ν + ε) vol(RS)} ≤ C e^{−cR} for R ≥ R₀.
- **Y2 (large components at speed R²).** For q ∈ 𝒜: P{N^{≥δ}_S(R;F) > (ν + ε) vol(RS)} ≤ C e^{−cR²} for R ≥ R₀ (ν counts all
  components).
- **Y3 (two-sided concentration at speed R).** For q ∈ 𝒜: P{|N_S(R;F) − ν vol(RS)| > ε vol(RS)} ≤ C e^{−cR} for R ≥ R₀.
- **Y4 (Gevrey kernels).** For q ∈ 𝒢^𝔰, 𝔰 ≥ 1: P{N_S(R;F) > (ν + ε) vol(RS)} ≤ C exp(−c R^{1/𝔰}) and
  P{N^{≥δ}_S(R;F) > (ν + ε) vol(RS)} ≤ C exp(−c R^{2/𝔰}) for R ≥ R₀. In particular, for every compactly supported q in some
  Gevrey class 𝔰 > 1, the upper tail holds at a stretched-exponential speed.
- **Y5 (novelty).** No exponential or stretched-exponential upper-tail bound for N_S(R;F) was previously known for any planar
  field that is not an eigenfunction field, other than the Bargmann–Fock result of sheet item (5) (unpublished). Report KNOWN
  (citation) or NEW AS FAR AS WE CAN TELL (searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction. Priority: Y1 and Y2 (for the whole class 𝒜, including the
  power-law kernels), then Y3, then Y4. If a claim does not close after a serious attempt, say exactly which lemma you are
  missing; the coordinator may then give level-2 statements.
- If you transplant a step from the verified Bargmann–Fock proofs, state exactly which statement you use and what replaces each
  Bargmann–Fock-specific input: entire analytic continuation, Gaussian decay of correlations, rotation invariance, and unit
  variances. Be explicit about how the finite-range approximation F_r = (qχ_r)*W is used when q decays only like a power.
- Constants are not to be chased.
- A literature check for Y5.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`, files < 1 MB).
