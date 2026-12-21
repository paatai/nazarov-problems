Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `algebraic-variance`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` and `problems/N096-*/problem.tex`;
- the verified files behind the N094 items, with their audit files:
  - `targets/kostlan-variance/` (upper bound for Kostlan's ensemble on 𝕊^m, through the variance identity of N096);
  - `targets/kostlan-variance-lower/` (lower bound for Kostlan's ensemble), including its `blind_reconstruction_A.md`;
  - `targets/trig-variance/` (upper bounds on the torus, with two-point non-degeneracy lemmas);
  - the other verified target folders named in the audit lines of these two sheets;
- the literature: Bergman-kernel asymptotics (Dai–Liu–Ma, Ma–Marinescu, Letendre's survey of them), Gayet–Welschinger, real
  algebraic geometry texts, Nazarov–Sodin, Beliaev–McAuley–Muirhead, and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/algebraic-variance/`: `constructor_A.md`, any `audit_*` file, `code_audit_A/` and `AUDIT.md`;
- the in-flight folders `targets/trig-variance-lower/`, `targets/kostlan-variance-limit/`, `targets/kodaira-lower-tail/`,
  `targets/trig-lower-tail/`, `targets/trig-upper-tail/` and `targets/whitenoise-longrange/`;
- any other folder under `targets/`;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of these files and folders.

**Write only** `targets/algebraic-variance/blind_reconstruction_A.md` and code in `targets/algebraic-variance/code_blind_A/`.

## Setting
- (X, c_X) is a smooth complex projective manifold of complex dimension m ≥ 2 with an anti-holomorphic involution c_X, whose real
  locus ℝX = Fix(c_X) is non-empty.
- (L, c_L) is an ample holomorphic line bundle with a compatible real structure, and h is a real Hermitian metric on L
  (c_L^*h = h̄) with positive Chern curvature R^L.
- ω = (i/2)R^L and dV_X = ω^m/m!. Replacing ω by a constant multiple changes nothing below.
- ℝH^0(X, L^d) is the real vector space of real holomorphic sections, with the inner product ∫_X h^d(s, t) dV_X. s_d is its
  standard Gaussian vector: Σ_j ξ_j S_j for an orthonormal basis (S_j) and i.i.d. standard Gaussians ξ_j.
- N_d is the number of connected components of Z(s_d) ∩ ℝX, and Ω_d is the number of connected components of ℝX ∖ Z(s_d).
- For (ℂP^m, 𝒪(1), h_FS) with the standard conjugation, s_d is Kostlan's ensemble of degree n = d, and Z(s_d) ∩ ℝX is a Kostlan
  hypersurface of ℝP^m.
- Gayet–Welschinger proved E N_d ≍ d^{m/2}; you may use this after checking the statement.

## Claims
- **G1 (upper bound).** There is C = C(X, L, h) with Var N_d ≤ C d^{m/2} for every d ≥ 1.
- **G2 (lower bound).** There are c = c(X, L, h) > 0 and d_0 with Var N_d ≥ c d^{m/2} for every d ≥ d_0. Hence
  Var N_d ≍ d^{m/2} ≍ E N_d. The constants may be non-effective, for example obtained by compactness.
- **G3 (nodal domains).** The bounds of G1 and G2 hold for Ω_d as well.
- **G4 (Kostlan comparison).** Let f_n be Kostlan's ensemble on 𝕊^m and N(f_n) the number of components of its zero set in 𝕊^m.
  - (a) For m = 2, N(f_n) = 2N_n − 1{n odd} almost surely, where N_n counts the components in ℝP², so Var N(f_n) = 4 Var N_n.
  - (b) For m ≥ 3 and every even n ≥ 4, with positive probability at least two components in ℝP^m have connected preimage in
    𝕊^m, so N(f_n) = 2N_n − const fails.
- **G5 (novelty).** No bound of order d^{m/2}, upper or lower, for Var N_d on a real projective manifold was in print, not even for
  Kostlan hypersurfaces of ℝP^m. Report KNOWN (with a citation) or NEW AS FAR AS WE CAN TELL (with the searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (the failing step or a counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction.
- Priority: G1, then G2, then G3, G4 and G5.
- State every Bergman-kernel input you use with its hypotheses and an exact reference (theorem number, paper and version). Say
  explicitly how you obtain two-point non-degeneracy of (s_d, ∇s_d) uniformly in d, down to the diagonal.
- You may cite the verified items of the sheets (with the exact statement used) and published results, after checking their
  hypotheses.
- If G1 or G2 does not close after a serious attempt, say exactly which lemma is missing; the coordinator may then give level-2
  statements.
- Numerics in `code_blind_A/` are evidence, never proof: at most 2 cores, `nice -n 10`, files < 1 MB. Constants are not to be
  chased.
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands. COPY (never move or delete) files from the shared tool-output folder of this session.
