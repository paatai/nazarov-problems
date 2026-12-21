Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `algebraic-upper-tail`, problem N095(b))

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex` (in particular items (8), (10), (12), (14), (15) with their proofs in brief and
  credits, and "Still open") and `problems/N094-*/problem.tex`;
- the verified files behind those items, with their audit and blind files: `targets/kostlan-upper-tail/` (item (10)),
  `targets/kodaira-lower-tail/` (item (15)), `targets/kostlan-lower-tail/` (item (8)), `targets/rm-upper-tail/` (item (12)),
  `targets/trig-upper-tail/` (item (14)), `targets/analytic-upper-tail/` (item (9)) and `targets/nodal-concentration-bf/` (item (1));
- the literature: Bergman-kernel asymptotics (Dai–Liu–Ma, Ma–Marinescu, including the exponential off-diagonal estimate of
  arXiv:1310.3776; Letendre's papers), Gayet–Welschinger, Ancona, Nazarov–Sodin, and anything else in print. Keep third-party sources
  in /tmp.

**Forbidden:**
- every other file in `targets/algebraic-upper-tail/` (constructor report, audits, code, `AUDIT.md`);
- the in-flight folders `targets/algebraic-variance-limit/`, `targets/longrange-variance-order/` and `targets/fiid-o2/`, and any
  other folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/algebraic-upper-tail/blind_reconstruction_A.md` and code in `targets/algebraic-upper-tail/code_blind_A/`.

## Setting (as in N095 item (15))
- X is a smooth complex projective manifold of complex dimension m with an anti-holomorphic involution c_X and real locus
  ℝX ≠ ∅; L → X is a holomorphic line bundle with a compatible real structure c_L and a real Hermitian metric h whose curvature
  form ω = (i/2π)R^h is positive. g = π·ω(·, J·), restricted to ℝX; vol = vol_g on ℝX.
- s_d is the standard Gaussian vector of ℝH^0(X, L^d) with the L² inner product ∫_X h^d(s, t) ω^m/m!. N_d is the number of
  components of Z_d = Z(s_d) ∩ ℝX, and N^{≥δ}_d the number of those of diameter ≥ δ d^{−1/2} (intrinsic distance of g on ℝX).
- X̃ → ℝX is the double cover by the unit vectors of ℝL (for h); Ñ_d and Ñ^{≥δ}_d count the components of the lift of Z_d.
- ν = ν_BF is the Nazarov–Sodin constant of the Bargmann–Fock field on ℝ^m (covariance e^{−|x−y|²/2}), and V_d = vol(ℝX) d^{m/2}.
  For (ℂP^m, 𝒪(1), h_FS), s_d is Kostlan's ensemble and the claims below reduce to N095 item (10).
- Events defined by N^{≥δ}_d may be read with outer probability.

## Claims
**P1 (the upper tail, m ≥ 2).** For every ε > 0 there are c > 0 and C < ∞ with P{N_d > (ν + ε)V_d} ≤ C e^{−c√d} for all d ≥ 1.

**P2 (large components).** For every ε > 0 and δ ∈ (0, 1] there are c, C with P{N^{≥δ}_d > (ν + ε)V_d} ≤ C e^{−c d^{s_m}}, where
s_2 = 1 and s_m = m/(2(m − 1)) for m ≥ 3.

**P3 (the double cover).** P1 and P2 hold for Ñ_d and Ñ^{≥δ}_d with 2V_d in place of V_d.

**P4 (two-sided concentration).** With N095 item (15): P{|N_d − νV_d| > εV_d} ≤ C e^{−c√d} for every m ≥ 2.

**P5 (curves, m = 1).** Here N_d is the number of real zeros of s_d, and P{N_d > (1/π + ε) vol(ℝX) √d} ≤ C e^{−c√d}; with item (15)
the number of real zeros concentrates at speed √d in both directions.

**P6 (novelty).** No exponential upper-tail bound at the level of the mean (deviations of order ε·E N_d) for N_d was published for
any real projective manifold other than Kostlan's hypersurfaces (N095 item (10)), for m ≥ 2, nor for real zeros on a general real
algebraic curve (m = 1).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which, and which of their inputs are specific to Kostlan's ensemble or to the round
  sphere) and every Bergman-kernel estimate you use (on-diagonal, near-diagonal and off-diagonal, real or complex points, with the
  normalisations).
- A literature check for P6, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
