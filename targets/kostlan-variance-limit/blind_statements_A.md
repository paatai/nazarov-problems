Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `kostlan-variance-limit`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` and `problems/N096-*/problem.tex`;
- the verified target folders named in the audit lines of these two sheets, with their audit files: `targets/kostlan-variance/`,
  `targets/kostlan-variance-lower/` (including its `blind_reconstruction_A.md`), `targets/trig-variance/`,
  `targets/nodal-concentration/` and `targets/nodal-variance/`;
- the literature, in particular:
  - Beliaev–McAuley–Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*
    (Ann. Probab. 2024, arXiv:2205.09085);
  - McAuley, arXiv:2601.04002;
  - Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields* (IMRN 2023, arXiv:2208.04340);
  - Nazarov–Sodin, and anything else in print.
  Keep third-party sources in /tmp only.

**Forbidden:**
- every other file in `targets/kostlan-variance-limit/`: `constructor_A.md`, any `audit_*` file, `code_audit_A/` and `AUDIT.md`;
- any other folder under `targets/` (in particular the in-flight `targets/algebraic-variance/`, `targets/trig-variance-lower/`,
  `targets/kodaira-lower-tail/`, `targets/trig-lower-tail/`, `targets/trig-upper-tail/` and `targets/whitenoise-longrange/`);
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of these files and folders.

**Write only** `targets/kostlan-variance-limit/blind_reconstruction_A.md` and code in `targets/kostlan-variance-limit/code_blind_A/`.

## Setting
- f_n(u) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α u^α on 𝕊^m ⊂ ℝ^{m+1}, m ≥ 2, with i.i.d. standard Gaussians ξ_α, so that
  E f_n(u)f_n(v) = (u·v)^n (Kostlan's ensemble). N(f_n) is the number of connected components of Z(f_n) ⊂ 𝕊^m, and
  N_{ℝP^m}(f_n) is the number of components of Z(f_n)/± in ℝP^m.
- F is the Bargmann–Fock field on ℝ^m, E F(x)F(y) = e^{−|x−y|²/2}. N_BF(Λ_R) is the number of components of Z(F) contained in the
  cube Λ_R, and σ²_BF(m) = lim_{R→∞} Var N_BF(Λ_R)/vol(Λ_R). This limit exists and is positive by Beliaev–McAuley–Muirhead
  (Theorems 1.2 and 1.3), and it is also given by McAuley's formula (arXiv:2601.04002 v2, Theorem 2.3(1)); check the statements
  and the normalizations of the cubes.
- |𝕊^m| is the volume of the unit sphere 𝕊^m, and vol(ℝP^m) = |𝕊^m|/2.
- Items (1) and (1)(b) of the N094 sheet (verified) give c n^{m/2} ≤ Var N(f_n) ≤ C n^{m/2}. You may use the verified files
  behind them, citing the exact statements used.

## Claims
- **H1 (variance asymptotics).** For every m ≥ 2, lim_{n→∞} n^{−m/2} Var N(f_n) = 2|𝕊^m| σ²_BF(m).
- **H2 (corollaries).** The limit in H1 is positive, and the number of nodal domains of f_n on 𝕊^m has the same limit.
- **H3 (projective space).** For m = 2 (all n), and along odd n for every m ≥ 2,
  n^{−m/2} Var N_{ℝP^m}(f_n) → vol(ℝP^m) σ²_BF(m).
- **H4 (antipodal bookkeeping).** Let f be a real homogeneous polynomial of degree n with 0 a regular value of f restricted to 𝕊^m,
  and let N_self be the number of components C of Z(f) ∩ 𝕊^m with C = −C.
  - (a) N(𝕊^m) = 2N(ℝP^m) − N_self.
  - (b) If n is odd, N_self = 1. If m = 2 and n is even, N_self = 0.
  - (c) For every m ≥ 3 and every even n ≥ 4, P(N_self(f_n) ≥ 2) > 0.
- **H5 (novelty).** No asymptotic formula for Var N(f_n) (Kostlan's ensemble, m ≥ 2) was in print. Report KNOWN (with a citation) or
  NEW AS FAR AS WE CAN TELL (with the searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (the failing step or a counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction.
- Priority: H1 first (m = 2 first, if that helps), then H4, H2, H3 and H5.
- Say explicitly how your proof of H1 handles:
  - the localization of the jump (or of whatever replaces it) near a singular point;
  - the convergence of the local fields to Bargmann–Fock fields, uniformly enough for dominated convergence;
  - the identification of the limit with σ²_BF(m), including the factor 2 from the antipodal symmetry.
- State every published input with its hypotheses and an exact reference (theorem number, paper and version).
- If H1 does not close after a serious attempt, say exactly which lemma is missing; the coordinator may then give level-2
  statements.
- Numerics in `code_blind_A/` are evidence, never proof: at most 2 cores, `nice -n 10`, files < 1 MB. Constants are not to be
  chased.
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands. COPY (never move or delete) files from the shared tool-output folder of this session.
