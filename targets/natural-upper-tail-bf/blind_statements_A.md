Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `natural-upper-tail-bf`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- these verified reports, which you may quote by statement number after checking the hypotheses: `targets/nodal-concentration-bf/constructor_B.md`,
  `targets/rm-upper-tail/constructor_A.md`, `targets/analytic-upper-tail/constructor_A.md`, `targets/kostlan-lower-tail/constructor_A.md`;
- the literature (Nazarov–Sodin 2009, 2016, 2020; Beliaev–Muirhead–Rivera; Adler–Taylor; Azaïs–Wschebor; Milnor 1964; Hermite and Kergin interpolation; Fock spaces;
  anything else in print). Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/natural-upper-tail-bf/` (constructor report, code, audits, `AUDIT.md`);
- `targets/NATURAL_SPEED_BRIEF.md` and all files in `targets/natural-upper-tail-bandlimited/`, `targets/natural-upper-tail-kostlan/`, `targets/natural-upper-tail-tube/`;
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/natural-upper-tail-bf/blind_reconstruction_A.md` and code in `targets/natural-upper-tail-bf/code_blind_A/`.

## Setting
m ≥ 2; F is the Bargmann–Fock field on ℝ^m: centred, stationary, Gaussian, covariance e^{−|x−y|²/2}. S is a bounded open convex set with 0 ∈ S. N(u; A) is the number of connected components of
{u = 0} contained in A, N_S(R; F) = N(F; RS), ν = lim t^{−m}𝔼N(F; (0,t)^m) is the Nazarov–Sodin constant. Q_a = a + [0,1)^m for a ∈ ℤ^m.
Peaks: for every bounded component Γ of {F = 0} choose a critical point x_Γ of F with F(x_Γ) ≠ 0 in the bounded region enclosed by Γ, so that different Γ have different x_Γ and x_Γ ∈ A whenever Γ ⊂ A, A convex.
(You may choose the points in your own way, for example as maximum points of |F| in the nodal domain just inside Γ; prove what you need.) N*(A) is the number of these points in A. ℙ* is outer probability.

## Claims
**P1 (main, m = 2: the natural speed).** For m = 2, every S and every ε > 0 there are C, c, R_0 with ℙ{N_S(R; F) > (ν+ε)vol(RS)} ≤ Ce^{−cR²} for R ≥ R_0.

**P2 (every m ≥ 2, speed R²).** The same for every m ≥ 2 (with e^{−cR²}, not e^{−cR^m}).

**P3 (joint tails; core estimate).** For every m ≥ 2:
(i) for every η > 0 there are M ∈ ℕ and c > 0 depending only on m, η with ℙ*{Σ_{a∈𝒞} N*(Q_a)·1[N*(Q_a) ≥ M] ≥ η|𝒞|} ≤ exp(−c(η|𝒞|)^{2/m}) for every finite nonempty 𝒞 ⊂ ℤ^m;
(ii) there are C, c depending only on m with ℙ*{N*(Q_a) ≥ κ_a for all a ∈ 𝒞} ≤ C^{|𝒞|}exp(−c(Σ_aκ_a)^{2/m}) for every finite nonempty 𝒞 ⊂ ℤ^m and all integers κ_a ≥ 1.
In particular, for m = 2, the numbers of components in unit squares have joint exponential tails Π_a Ce^{−cκ_a}. (A version for cells at mutual distance at least a constant D(m) is enough for P1 and P2; say what you prove.)

**P4 (one box).** ℙ*{N*(B(0,1)) ≥ κ} ≤ C exp(−cκ^{2/m}log κ) for all integers κ ≥ 2.

**P5 (all levels; other spectral densities).** P1–P4 hold for the components of {F_ϱ = ℓ}, ℓ ∈ ℝ, where F_ϱ is the centred stationary Gaussian field with an even spectral density ϱ satisfying
c_ϱe^{−a|ξ|²} ≤ ϱ(ξ) ≤ C_ϱe^{−b|ξ|²} almost everywhere, 0 < b ≤ a, with ν(ϱ, ℓ) in place of ν.

**P6 (lower bound).** For every m ≥ 2, ε > 0 and S there are C, R_0 with ℙ{N_S(R; F) > (ν+ε)vol(RS)} ≥ ¼e^{−CR^m} for R ≥ R_0. So for m = 2 the speed R² is exact.

**P7 (large components, m ≥ 3).** Let N^{≥δ}_S(R; F) count the components of {F = 0} in RS of diameter at least δ. For every m ≥ 3, δ ∈ (0,1], ε > 0 and S: ℙ*{N^{≥δ}_S(R; F) > (ν+ε)vol(RS)} ≤ C exp(−cR^{2m/(m−1)}) for R ≥ R_0.
For m = 3 this is the speed of the volume.

**P8 (two-sided, m = 2).** With the verified lower tail of sheet item (16): for m = 2, every ϱ as in P5, every ℓ and ε, |N_S(R; F_ϱ−ℓ) − ν(ϱ,ℓ)vol(RS)| > ε vol(RS) has probability at most Ce^{−cR²}.

**P9 (literature).** P1–P7 are not in print; before, the upper tail for the Bargmann–Fock field was known at speed R only (sheet items (5)–(7), (12)). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P3 for m = 2 (with or without separation), P1, P3 for
  m ≥ 3, P2, P6, P8, P5, P4, P7, P9.
- Partial success is useful: if you prove only P1, say so.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
