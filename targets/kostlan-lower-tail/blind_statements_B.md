# Blind brief B — target kostlan-lower-tail (N095(b)): optimality of the speed along odd degrees

Curated by Paata Ivanisvili

You are a blind reconstructor. Prove the claim below from the hypotheses, using only this brief, `targets/ROLES.md`, the N095 sheet
(`problems/N095-*/problem.tex`, including its items (1), (2) and (8)) and the published literature. Do NOT open any other file in
`targets/kostlan-lower-tail/` (in particular not `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` or `AUDIT.md`).

## Setting
- m ≥ 1. Kostlan's ensemble of degree n on S^m ⊂ ℝ^{m+1}: f_n(x) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α x^α with ξ_α i.i.d. N(0,1), i.e. the
  centred Gaussian field on S^m with E f_n(x)f_n(y) = (x·y)^n.
- N(f_n) is the number of connected components of the zero set Z(f_n) = {x ∈ S^m : f_n(x) = 0}.
- ν_BF = ν_BF(m) > 0 is the Nazarov–Sodin constant of the Bargmann–Fock field on ℝ^m (covariance e^{−|x−y|²/2}), so that
  E N(f_n) = (ν_BF + o(1)) vol(S^m) n^{m/2}.
- Known (sheet item (8), verified): for every ε > 0, P{N(f_n) < (ν_BF − ε)vol(S^m)n^{m/2}} ≤ Ce^{−cn^{m/2}} for all n, and
  P{N(f_n) = 0} ≥ e^{−C′n^{m/2}} for all even n ≥ n_*.
- For odd n, f_n(−x) = −f_n(x), so Z(f_n) ≠ ∅ and P{N(f_n) = 0} = 0.

## Claim K5 (to prove or refute)
For every m ≥ 1 there are C″ < ∞ and n_* such that for every odd n ≥ n_*:

    P{N(f_n) ≤ 2} ≥ exp(−C″ n^{m/2}),

and for m ≥ 2 the event can be taken inside {N(f_n) = 1}. Consequently, for every 0 < ε < ν_BF,
P{N(f_n) < (ν_BF − ε)vol(S^m)n^{m/2}} ≥ exp(−C″ n^{m/2}) for all large n of either parity, so the speed n^{m/2} of the lower
tail is optimal along every subsequence of degrees.

## What to write
`targets/kostlan-lower-tail/blind_reconstruction_B.md` (and code, if any, in `targets/kostlan-lower-tail/code_blind_B/`):
a complete proof (or a refutation), every step justified, cited theorems with exact hypotheses, constants only qualitatively (no
constant chasing); a verdict line `K5: VALID | INVALID | INCONCLUSIVE`; your weakest points; a short literature check (is K5 known,
e.g. for m = 1 in the persistence literature for random polynomials?). Numerics are evidence only.
