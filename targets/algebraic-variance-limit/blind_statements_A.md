Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `algebraic-variance-limit`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex`, `problems/N095-*/problem.tex` and `problems/N096-*/problem.tex`;
- the verified files behind N094 items (1)–(6), with their audit and blind files:
  - `targets/kostlan-variance-limit/` (item (6): the limit for Kostlan's ensemble on 𝕊^m);
  - `targets/algebraic-variance/` (item (5): Var N_d ≍ d^{m/2} on every real projective manifold);
  - `targets/kostlan-variance/` and `targets/kostlan-variance-lower/` (items (1)–(2));
  - the other verified target folders named in the audit lines of the N094 sheet;
- the literature: Bergman-kernel asymptotics (Dai–Liu–Ma, Ma–Marinescu, Letendre's papers), Gayet–Welschinger, Beliaev–McAuley–
  Muirhead, McAuley, Severo, Nazarov–Sodin, Letendre–Puchol, Ancona–Letendre, real algebraic geometry texts, and anything else in
  print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/algebraic-variance-limit/` (constructor report, audits, code, `AUDIT.md`);
- the in-flight folders `targets/algebraic-upper-tail/`, `targets/longrange-variance-order/` and `targets/fiid-o2/`, and any other
  folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/algebraic-variance-limit/blind_reconstruction_A.md` and code in `targets/algebraic-variance-limit/code_blind_A/`.

## Setting
- (X, c_X) is a smooth complex projective manifold of complex dimension m ≥ 2 with an anti-holomorphic involution c_X whose real
  locus ℝX is non-empty; (L, c_L) is an ample real holomorphic line bundle with a real Hermitian metric h of positive curvature R^L.
- ω = (i/2)R^L and g = ω(·, J·), restricted to ℝX. For (ℂP^m, 𝒪(1), h_FS) with the standard conjugation, ℝX = ℝP^m and g is the
  quotient of the round metric of the unit sphere 𝕊^m, so vol_g(ℝP^m) = ½|𝕊^m|.
- s_d is the standard Gaussian vector of ℝH^0(X, L^d) with the L² inner product ∫_X h^d(s, t) ω^m/m!. N_d is the number of
  connected components of Z(s_d) ∩ ℝX, and Ω_d the number of components of ℝX ∖ Z(s_d).
- For (ℂP^m, 𝒪(1), h_FS), s_n is Kostlan's ensemble f_n of degree n, a homogeneous polynomial on ℝ^{m+1} restricted to 𝕊^m.
  N(f_n) is the number of components of Z(f_n) ⊂ 𝕊^m and N'_n the number of components of Z(f_n)/± ⊂ ℝP^m (so N'_n = N_n for
  X = ℂP^m). N_self(f_n) is the number of components C of Z(f_n) with −C = C.
- σ²_BF(m) > 0 is the limiting variance per unit volume of the number of nodal components contained in a cube for the
  Bargmann–Fock field on ℝ^m (covariance e^{−|x|²/2}), as in N094 item (6).

## Claims
**P1 (Kostlan on ℝP^m, all degrees).** For m ≥ 2, lim_{n→∞} n^{−m/2} Var N'_n = ½|𝕊^m| σ²_BF(m), along all n (even n included
for m ≥ 3).

**P2 (self-antipodal components).** n^{−m/2} Var N_self(f_n) → 0; hence n^{−m/2} |Var N(f_n) − 4 Var N'_n| → 0. The number of
components of ℝP^m ∖ Z(f_n) has the same limit as N'_n.

**P3 (every real projective manifold).** lim_{d→∞} d^{−m/2} Var N_d = vol_g(ℝX) σ²_BF(m).

**P4 (nodal domains).** The same limit holds for Ω_d.

**P5 (the double cover).** Let X̃ → ℝX be the double cover by the unit vectors e of ℝL (for h), and Ñ_d the number of components
of the zero set of f̃_d(e) := h^d(s_d, e^{⊗d}) on X̃. Then lim_d d^{−m/2} Var Ñ_d = 4 vol_g(ℝX) σ²_BF(m), and the number of
components of Z(s_d) ∩ ℝX whose preimage in X̃ is connected has variance o(d^{m/2}).

**P6 (novelty).** For m ≥ 2, no limit of d^{−m/2} Var N_d (or of the variance of any Betti number of Z(s_d) ∩ ℝX) was published for
any real projective manifold other than the case covered by N094 item (6) (Kostlan with m = 2 or n odd); for m = 1 (real zeros on
curves) variance asymptotics are known.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which) and the Bergman-kernel asymptotics you use (near-diagonal expansion and
  off-diagonal decay, with the normalisations).
- Check the normalisation of g and of the constant: the Kostlan case of P3 must agree with P1 and with N094 item (6).
- A literature check for P6, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
