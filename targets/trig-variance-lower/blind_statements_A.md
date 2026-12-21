Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `trig-variance-lower`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N094-*/problem.tex`;
- the verified files behind its items, with their audit files:
  - `targets/kostlan-variance/` (upper bound, Kostlan's ensemble);
  - `targets/kostlan-variance-lower/` (lower bound, Kostlan's ensemble), including its `blind_reconstruction_A.md`;
  - `targets/trig-variance/` (upper bounds for the trigonometric ensembles below, with two-point non-degeneracy lemmas);
- the literature: Nazarov–Sodin 2016 and 2020, Beliaev–McAuley–Muirhead, Granville–Wigman, Buckley–Wigman and anything else in
  print. Keep third-party sources in /tmp only.

**Forbidden:**
- every other file in `targets/trig-variance-lower/`: `constructor_A.md`, `code_A/`, any `audit_*` file, `code_audit_A/` and
  `AUDIT.md`;
- the in-flight folders `targets/trig-lower-tail/`, `targets/trig-upper-tail/`, `targets/algebraic-variance/`,
  `targets/kostlan-variance-limit/`, `targets/whitenoise-longrange/` and `targets/kodaira-lower-tail/`;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of these files and folders.

**Write only** `targets/trig-variance-lower/blind_reconstruction_A.md` and code in `targets/trig-variance-lower/code_blind_A/`.

## Setting
- Fix m ≥ 2. The cutoff is either the cube, Λ_L = {k ∈ ℤ^m : |k|_∞ ≤ L} (the ensemble of Nazarov–Sodin), or the ball,
  Λ_L = {k ∈ ℤ^m : |k| ≤ L}. Here L ≥ 1, D = #Λ_L, and Λ_L^+ contains exactly one of k, −k for each k ∈ Λ_L ∖ {0}.
- With i.i.d. standard Gaussians, f_L(x) = D^{−1/2}(ξ_0 + Σ_{k∈Λ_L^+} √2(ξ_k cos k·x + η_k sin k·x)) on 𝕋^m = ℝ^m/2πℤ^m.
- N(f_L) is the number of connected components of the zero set Z(f_L). V(f_L) is the number of nodal domains, i.e. of components
  of 𝕋^m ∖ Z(f_L).
- Item (3) of the sheet (verified) gives Var N(f_L) ≤ C_m L^m (1 + log L)^m for the cube and ≤ C_m L^{(3m−1)/2} for the ball.

## Claims
- **V1 (lower bound).** For every m ≥ 2 and both cutoffs there are c_m > 0 and L_0(m) such that Var N(f_L) ≥ c_m L^m for all
  L ≥ L_0(m). The constants may be non-effective, for example obtained by compactness.
- **V2 (nodal domains).** Let h ∈ C^∞(𝕋^m), m ≥ 1, have 0 as a regular value. Then N(h) ≤ V(h) ≤ N(h) + 1, and both values occur.
  Consequently Var V(f_L) ≥ c′_m L^m for L ≥ L′_0(m).
- **V3 (novelty).** No lower bound of order L^m, or of any positive power of L, for Var N(f_L) with m ≥ 2 was in print, for either
  cutoff. Report KNOWN (with a citation) or NEW AS FAR AS WE CAN TELL (with the searches done). Say also whether V2 is in print, for
  m = 2 and for m ≥ 3.

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (the failing step or a counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction.
- Priority: V1 for m = 2 and the cube first, then V1 for every m and both cutoffs, then V2 and V3.
- Say explicitly where your proof of V1 handles the slow, non-integrable decay of the covariance kernel D^{−1}Σ_{k∈Λ_L} e^{ik·x}.
- If V1 does not close after a serious attempt, say exactly which lemma is missing; the coordinator may then give level-2
  statements.
- You may cite the verified items of the sheet (with the exact statement used) and published results, after checking their
  hypotheses.
- Numerics in `code_blind_A/` are evidence, never proof: at most 2 cores, `nice -n 10`, files < 1 MB. Constants are not to be
  chased.
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands. COPY (never move or delete) files from the shared tool-output folder of this session.
