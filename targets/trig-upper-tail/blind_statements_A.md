Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `trig-upper-tail`, problem N095(b))

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex` (items (1)–(11) are verified);
- the verified files behind those items, with their audit files: `paper/nodal-concentration-bf/main.tex`,
  `targets/nodal-concentration-bf/` (constructors A and B: zeros on edges, box counts, joint tails),
  `targets/analytic-upper-tail/`, `targets/kostlan-upper-tail/`, `targets/kostlan-lower-tail/` and `targets/rm-lower-tail/`;
- the verified N094 file `targets/trig-variance/` (variance bounds for the same ensembles);
- the literature: Nazarov–Sodin 2016 (NS16, arXiv:1507.02017) and anything else in print. Keep third-party sources in /tmp only.

**Forbidden:**
- every other file in `targets/trig-upper-tail/` (`constructor_A.md`, `code_A/`, any `audit_*` file, `code_audit_A/`,
  `AUDIT.md`);
- the folders `targets/trig-lower-tail/`, `targets/trig-variance-lower/`, `targets/rm-upper-tail/`,
  `targets/algebraic-variance/`, `targets/kostlan-variance-limit/`, `targets/kodaira-lower-tail/`;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of these files and
  folders.

**Write only** `targets/trig-upper-tail/blind_reconstruction_A.md` and code in `targets/trig-upper-tail/code_blind_A/`.

## Setting
- Fix m ≥ 2 and a cutoff Λ, either the cube [−1,1]^m (then L ∈ ℕ) or the closed unit ball (then L ≥ 1 is real). Let
  Λ_L = ℤ^m ∩ LΛ and D = #Λ_L, and let Λ_L^+ contain exactly one of k, −k for each k ∈ Λ_L ∖ {0}.
- With i.i.d. standard Gaussians, the trigonometric ensemble on 𝕋^m = ℝ^m/2πℤ^m is
  f_L(x) = D^{−1/2}(ξ_0 + Σ_{k∈Λ_L^+} √2(ξ_k cos k·x + η_k sin k·x)). Its covariance is K_L(x−y), where
  K_L(x) = D^{−1}Σ_{k∈Λ_L} e^{ik·x}.
- V_L = (2πL)^m. N(f_L) is the number of connected components of Z(f_L) ⊂ 𝕋^m. For δ ∈ (0,1], N^{≥δ}(f_L) is the number of
  components of flat diameter at least δ/L. (Equivalently, for F = f_L(·/L) on ℝ^m/2πLℤ^m, those of diameter at least δ.)
- F_Λ is the centred stationary Gaussian field on ℝ^m with covariance k_Λ(w) = |Λ|^{−1}∫_Λ e^{iξ·w}dξ, and ν_Λ is its
  Nazarov–Sodin constant (NS16, Theorem 1).

## Claims
- **Z1 (the mean).** ν_Λ > 0, and E N(f_L) = (ν_Λ + o(1))V_L as L → ∞, for both cutoffs.
- **Z2 (upper tail at speed L).** For every m ≥ 2, both cutoffs and every ε > 0 there are c, C > 0 with
  P{N(f_L) > (ν_Λ + ε)V_L} ≤ C e^{−cL} for all L ≥ 1.
- **Z3 (large components).** For every m ≥ 2, both cutoffs, every ε > 0 and every δ ∈ (0,1] there are c, C > 0 with
  P{N^{≥δ}(f_L) > (ν_Λ + ε)V_L} ≤ C e^{−cL^{m/(m−1)}} for all L ≥ 1. For m = 2 this is speed L² = L^m. (Use outer probability if
  measurability is an issue, and say so.)
- **Z4 (novelty).** No exponential or stretched-exponential upper tail for N(f_L) in m ≥ 2 is in print. (NS16 §1.6.3 says the
  authors could not prove exponential concentration for these ensembles.) Report KNOWN (with a citation) or NEW AS FAR AS WE CAN
  TELL (with the searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (the failing step or a counterexample), or NOT RECONSTRUCTED (the
  precise missing step). Record that this is a level-1 reconstruction.
- Priority: Z2 for m = 2, then Z3 for m = 2, then both for every m ≥ 3, then Z1 and Z4.
- If a claim does not close after a serious attempt, say exactly which lemma is missing; the coordinator may then give level-2
  statements.
- You may cite the verified items of the sheet (with the exact statement used) and published results, after checking their
  hypotheses. Note that the covariance K_L decays slowly and is not summable over a lattice; say explicitly where your proof
  handles this.
- Numerics in `code_blind_A/` are evidence, never proof: at most 2 cores, `nice -n 10`, files < 1 MB. Constants are not to be
  chased.
- Take timestamps in PT from `TZ=America/Los_Angeles date`, never a future time, and never write company names.
- No git write commands. COPY (never move or delete) files from the shared tool-output folder of this session.
