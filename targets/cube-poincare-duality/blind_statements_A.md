Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `cube-poincare-duality`, problems N207 and N205)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N207-*/problem.tex`, `problems/N205-*/problem.tex`, `problems/N206-*/problem.tex`;
- the paper `paper/poincare-cube-lp/main.tex` (verified; it contains the results recorded on N205);
- the literature: Ivanisvili–Nazarov–Volberg, *Square functions and the Hamming cube: Duality* (arXiv:1706.01930) and *Hamming cube and martingales* (C. R. 2017);
  Ben-Efraim–Lust-Piquard; Ivanisvili–Li–van Handel–Volberg (arXiv:1811.05584); Durcik–Ivanisvili–Roos (arXiv:2407.12674); and anything else in print. Keep
  third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/cube-poincare-duality/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/` (in particular `targets/poincare-cube-lp/`); `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git
  history of this target.

**Write only** `targets/cube-poincare-duality/blind_reconstruction_A.md` and code in `targets/cube-poincare-duality/code_blind_A/`.

## Setting
Ω = {−1,1}^n with the uniform probability measure, expectation 𝔼. For f: Ω → ℝ, ∂_j f(x) = (f(x) − f(S_j x))/2, where S_j flips the j-th coordinate,
|∇f|² = Σ_j (∂_j f)², Δ = Σ_j ∂_j (so Δχ_S = |S|χ_S on Walsh functions). For g: Ω → ℝ let Tg = ∇Δ^{−1}(g − 𝔼g), a vector field with n components.
c_p and T_p are the largest constants with c_p(𝔼|f|^p − |𝔼f|^p) ≤ 𝔼|∇f|^p and T_p 𝔼|f − 𝔼f|^p ≤ 𝔼|∇f|^p for all n and all real f; κ_p = c_p^{1/p}.

## Claims
**C1 (main).** For every p ∈ [4/3, 2], every n ≥ 1 and every f: Ω → ℝ, 𝔼|f|^p − |𝔼f|^p ≤ 𝔼|∇f|^p. For p < 2 equality holds if and only if f is constant or
f = c x_j for some j and c.

**C2 (the constants).** c_p = T_p = κ_p = 1 for every p ∈ [4/3, 2].

**C3 (dual form).** For every q ∈ [2, 4], every n and every g: Ω → ℝ, |𝔼g|^q + 𝔼|Tg|^q ≤ 𝔼|g|^q. For 2 < q ≤ 4 equality holds if and only if g is constant or
g = c x_j.

**C4 (the question of N205 near p = 2).** For 4/3 ≤ p < 2, κ_p ≠ s_{p'} and (1 − κ_p)/(1 − s_{p'}) = 0, so both forms of the question on the N205 sheet have a negative answer.

**C5 (Hilbert-space-valued functions).** For 1.9991 ≤ p ≤ 2 and every f with values in a Hilbert space (in particular complex f),
𝔼|f|^p ≤ 𝔼(|𝔼f|² + |∇f|²)^{p/2} ≤ |𝔼f|^p + 𝔼|∇f|^p. (Any explicit or non-explicit p_0 < 2, uniform in n, in place of 1.9991 is an equally good reconstruction.)

**C6 (Gauss space).** For every N, every φ ∈ C²(ℝ^N) with bounded first and second derivatives and every p ∈ [4/3, 2], ∫|φ|^p dγ_N − |∫φ dγ_N|^p ≤ ∫|∇φ|^p dγ_N.

**C7 (small p).** T_p < 1 for 1 ≤ p ≤ 1.1122, because the test function behind item (iv) of the N205 sheet (see the paper) is odd, hence has mean zero. So the infimum of the p_1 with
c_p = 1 on [p_1, 2] lies in [1.1122, 4/3].

**C8 (literature).** C1–C3 and C5 are not in print; for real functions in all dimensions the equality c_p = 1 or T_p = 1 was known only for p = 2 (N205 records it near p = 2 in every
fixed dimension, and for Gauss space near p = 2). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C1 and C2 (try the whole range [4/3, 2]; if you get only a smaller interval [p_0, 2] with p_0 < 2 independent of n, say so), C3, C4, C5, C7, C6, C8.
- A finite computation in exact arithmetic is acceptable as part of a proof. It must be reproducible by a script in `code_blind_A/`, and the file must state exactly what finite statement the
  script proves and why it suffices. Floating-point computation is evidence only.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- At most 2 cores, `nice -n 10`.
