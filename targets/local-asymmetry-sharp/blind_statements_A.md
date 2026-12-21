Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `local-asymmetry-sharp`, problems N081 and N083(a))

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N081-*/problem.tex`, `problems/N082-*/problem.tex`, `problems/N083-*/problem.tex`;
- the verified files behind the N083 sheet: `targets/quasisymmetry-scale/` and `paper/quasisymmetry-scale/`;
- the literature: Nazarov–Polterovich–Sodin (NPS), *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. 127 (2005),
  arXiv:math/0402412v2, Donnelly–Fefferman, and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/local-asymmetry-sharp/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/` not named above; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history
  of this target.

**Write only** `targets/local-asymmetry-sharp/blind_reconstruction_A.md` and code in `targets/local-asymmetry-sharp/code_blind_A/`.

## Setting
- 𝔻 = {|z| < 1} ⊂ ℂ; for continuous h, M_h(r) = max_{|z| ≤ r}|h|. "Area" in the plane is Lebesgue measure.
- (S, g) is a compact connected surface without boundary with a C^∞ Riemannian metric; Δ_g f + λf = 0, f real, f ≢ 0. Metric discs D have
  radius R < inj(S); ½D is the concentric disc of half the radius. ratio(f, D) := Area({f > 0} ∩ D)/Area(D).

## Claims
**A1 (Schrödinger form).** There is an absolute constant c > 0 such that the following holds. Let q ∈ L^∞(𝔻) be real, ‖q‖_∞ ≤ 1/8, and let
F ∈ C¹(𝔻) be real, F ≢ 0, F(0) = 0, ΔF + qF = 0 in 𝒟′(𝔻). Then
Area{z : |z| < 1/4, F(z) > 0} ≥ c/log(3 + β), β = log(M_F(3/4)/M_F(1/8)).
In particular Area{F > 0} ≥ c/log β*(F), with β*(F) = max(β(F), 3) and β(F) = sup over discs D ⊂ 𝔻 of log(max_D|F|/max_{½D}|F|), i.e. NPS
Theorem 3.2 without the factor (log log β*)^{−1/2}.

**A2 (N081).** There is a = a(g) > 0 such that for every λ ≥ 3, every eigenfunction f with eigenvalue λ and every metric disc D of radius
below inj(S) with {f > 0} ∩ ½D ≠ ∅: ratio(f, D) ≥ a/log λ. (The conjecture on the N081 sheet.)

**A3 (larger discs).** There are λ_0 ≥ 3 and b > 0, depending only on g, such that for λ ≥ λ_0, every such f and every metric disc D of radius
R ∈ [λ^{−1/2}, inj(S)) with {f > 0} ∩ ½D ≠ ∅,
ratio(f, D) ≥ (b/log λ)·(1 + log min(R√λ, log λ)).

**A4 (N083(a)).** (i) If f_i are eigenfunctions on (S, g) with eigenvalues λ_i → ∞, D_i are discs of radius r_i < inj(S) centred at zeros of f_i,
and ratio(f_i, D_i) ≤ C/log λ_i with a fixed C, then r_i√λ_i is bounded. (ii) On the round 𝕊², for degrees n_i → ∞ and radii r_i ∈ (0, π),
spherical harmonics f_i ∈ ℋ_{n_i} and discs D_i of radius r_i centred at zeros of f_i with ratio(f_i, D_i) ≤ C/log λ_i for all i and some constant C exist
if and only if sup_i r_i√λ_i < ∞. (For "if" you may use the verified item (D) of the N083 sheet; state exactly what you use.)

**A5 (literature).** A2 (hence the removal of the double logarithm) and A3–A4 are not in print. Check NPS, the works that cite NPS, Logunov–Malinnikova's
review (arXiv:1908.01639), Muirhead–Wigman (arXiv:2604.22567), and whatever you find; say precisely which ingredients of your proofs are known.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step).
- Constants are not to be chased.
- For every imported result (for example the doubling estimate for eigenfunctions), state it with its exact hypotheses and check them, with the numbering
  of the version you read.
- For A5: exact citations of anything that implies A1–A4, or say that none was found, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
