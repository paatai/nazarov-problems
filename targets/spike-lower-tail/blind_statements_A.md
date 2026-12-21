Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `spike-lower-tail`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex` (in particular items (11), (16)–(18) and (20) with their proofs in brief and
  credits, and "Still open");
- the verified files behind those items, with their audit and blind files: `targets/ns09-lower-tail/` (items (16)–(18)),
  `targets/rm-lower-tail/` (item (11)) and `targets/longrange-lower-tail/` (item (20));
- the literature: Nazarov–Sodin (2009, 2016), Lakshmi Priya (arXiv:2012.10302), Kurlberg–Wigman, Hegde (arXiv:2612.12353),
  Feldheim–Feldheim–Muirhead (arXiv:2605.20587), and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/spike-lower-tail/` (constructor report, code, audits, `AUDIT.md`);
- the in-flight folders `targets/bandlimited-variance-upper/` and `targets/algebraic-variance-limit/`, and any other folder under
  `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/spike-lower-tail/blind_reconstruction_A.md` and code in `targets/spike-lower-tail/code_blind_A/`.

## Setting
- m ≥ 2 unless stated otherwise. F is a centred stationary Gaussian field on ℝ^m with covariance K(x) = E F(x)F(0) =
  ∫ e^{iλ·x} dρ(λ), where ρ is a finite symmetric Borel measure (the spectral measure; note the convention e^{iλ·x}, not
  e^{2πiλ·x}). M_j := ∫|λ|^j dρ(λ). (ρ1)–(ρ4) are the hypotheses of Nazarov–Sodin 2016 (arXiv:1507.02017).
- S ⊂ ℝ^m is a non-empty bounded open set (not necessarily convex), ρ_S := sup_{x∈S}|x|, and N_S(R; F) is the number of connected
  components of Z(F) = F^{−1}(0) that are contained in RS.
- ρ^♯(r) := sup_{|λ|≥1} ρ(B(λ, r)) (open balls).
- Where measurability of N_S(R; F) is not known, probabilities of events {N_S(R; F) = 0} may be read as inner probabilities.

## Claims
**P1 (nodal holes from spectral mass at high frequency).** Assume M_{2+2a} < ∞ for some a > 0. There are c = c(m, ρ_S) > 0 and
C, R_0 < ∞, depending only on m, a, ρ_S and upper bounds for M_0, M_2 and M_{2+2min(a,1)}, such that for R ≥ R_0
P{N_S(R; F) = 0} ≥ (1/8) exp(−C log R / ρ^♯(c/R))   (with exp(−∞) := 0).

**P2 (a necessary condition for the volume speed).** Under the hypothesis of P1: if limsup_{r→0} ρ^♯(r)/(r^m log(1/r)) = ∞, then
liminf_{R→∞} R^{−m}(−log P{N_S(R; F) = 0}) = 0; if the ratio tends to ∞, then R^{−m} log P{N_S(R; F) = 0} → 0. Hence, if for some
κ > 0 the lower tail P{N_S(R; F) < κ vol(RS)} ≤ C_1 e^{−c_1 R^m} holds for all large R, then ρ(B(λ, r)) ≤ C r^m log(1/r) for all
|λ| ≥ 1 and 0 < r ≤ r_0.

**P3 (an example with a smooth, locally bounded density).** For every ε ∈ (0, m) there is an explicit even C^∞ density p > 0 on
ℝ^m, bounded on bounded sets, with all moments finite (so ρ = p dλ satisfies (ρ1)–(ρ4)), such that
−log P{N_S(R; F) = 0} ≤ C R^ε log R for R ≥ R_0. Moreover, for every function ω(R) → ∞ there is such a density with
P{N_S(R; F) = 0} ≥ R^{−ω(R)} for all large R.

**P4 (planar monochromatic waves).** Let m = 2, let ν be an atomless symmetric probability measure on the unit circle, F_ν the
stationary Gaussian field with spectral measure ν, and N_R(F_ν) the number of nodal components of F_ν in the disc of radius R.
With absolute constants c, C: P{N_R(F_ν) = 0} ≥ (1/8) exp(−C log R / ω*_ν(c/R)) for all large R, where ω*_ν(δ) is the largest
ν-mass of an arc of length δ. Combined with Lakshmi Priya's Theorem 1.6 (arXiv:2012.10302), this shows that her speed
1/ω_ν(1/R) is sharp up to a factor log R for every atomless ν, for P{N_R(F_ν) ≤ κπR²} at every κ ∈ [0, c_NS(ν)).

**P5 (the logarithm replaced by log(2 + |λ_0|) for lower deviations).** Let F have C² paths and satisfy (ρ1) and (ρ3), let κ > 0,
and put c := min(1/100, 1/(20ρ_S)). There is C_κ, depending only on κ, m, K(0), ∫λλ^T dρ and M_4, such that for all R ≥ 1 and all
λ_0 with |λ_0| ≥ 1: P{N_S(R; F) < κ vol(RS)} ≥ (1/4) exp(−C_κ log(2 + |λ_0|) / ρ(B(λ_0, c/R))).

**P6 (consequence).** Let F have C² paths and satisfy (ρ1)–(ρ3), and let S be bounded, open, convex, with 0 ∈ S. If for some κ > 0
P{N_S(R; F) < κ vol(RS)} ≤ C_1 e^{−c_1 R^m} for all large R, then ρ = p dλ with p locally bounded and p(λ) ≤ C log(2 + |λ|) for
almost every λ.

**P7 (novelty).** None of P1–P6 is in print for m ≥ 2. Name the closest published results (in any dimension, including m = 1) and
say exactly what they give.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which) and from the literature (with the numbering of the version you read).
- A literature check for P7, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
