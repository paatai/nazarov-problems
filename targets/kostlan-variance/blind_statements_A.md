# Blind reconstruction A — statements-only brief (target `kostlan-variance`, problem N094)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N094-*/problem.tex`;
- the verified N096 material, used as published input:
  - the paper `paper/nodal-variance/main.tex`, a variance bound for spherical harmonics by a BV / heat-flow identity, which
    passed two paper audits;
  - the folder `targets/nodal-variance/`;
- the literature: Nazarov–Sodin 2016 [NS16], Beliaev–McAuley–Muirhead, Beliaev–Muirhead–Rivera, Gayet–Welschinger, Milnor,
  textbooks.

**Forbidden:** every file in `targets/kostlan-variance/` other than this brief. Write only
`targets/kostlan-variance/blind_reconstruction_A.md` and code in `targets/kostlan-variance/code_blind_A/`.

## Setting
- Let m ≥ 2 and n ≥ 1. Kostlan's ensemble on S^m ⊂ R^{m+1} is
  f_n(u) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α u^α,
  with ξ_α i.i.d. N(0,1), so that E f_n(u) f_n(v) = (u·v)^n.
- N(f_n) is the number of connected components of Z(f_n) = {u ∈ S^m : f_n(u) = 0}.
- E N(f_n) ≍ n^{m/2} (Gayet–Welschinger; Nazarov–Sodin).

## Claims
- **K1 (main).** For every m ≥ 2 there is C_m < ∞ with Var N(f_n) ≤ C_m n^{m/2} for all n ≥ 1.
- **K2.** Almost surely the number of nodal domains (components of S^m ∖ Z(f_n)) equals N(f_n) + 1. Hence K1 holds for the
  number of nodal domains too.
- **K3. Pivotal structure** (the ingredients of the N096-type identity, now for Kostlan, every m ≥ 2, n ≥ 3). Identify a
  coefficient vector ξ ∈ R^D with its polynomial, and let Δ ⊂ R^D be the discriminant: the polynomials whose restriction to
  S^m has a singular zero.
  - (a) N is locally constant on R^D ∖ Δ.
  - (b) Δ is the union of Δ_reg and Δ_sing, where H^{D−1}(Δ_sing) = 0. On Δ_reg the singular zeros are exactly one
    antipodal pair ±p, and they are nondegenerate critical points of any Morse index 0, …, m.
  - (c) N jumps by at most 2 across Δ_reg.
  - (d) Consequently N ∈ BV_loc, and the N096-type identity Var N = ∫_0^1 Φ′(t) dt holds, with Φ′ given by a two-point
    Kac–Rice integral over Δ_reg × Δ_reg.

  You may organise the proof differently. If you reach K1 by another route, say so; K3 then needs a verdict only for the
  parts you use.
- **K4. Two-point non-degeneracy.** For u, v ∈ S^m at geodesic distance θ = ρ/√n with 0 < ρ < π√n, the joint Gaussian law
  of (f_n, ∇f_n) at u and v is non-degenerate in the sense needed for K3 and K1. The quantitative version used for the
  integral near the diagonal must be uniform in n ≥ 3.
  - State precisely what you need and prove it.
  - Take care at θ near π: f_n(−u) = (−1)^n f_n(u).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing).
- Check every hypothesis of each external theorem you use.
- In particular, decide whether the N096 near-diagonal integrability argument works in every dimension m ≥ 2. If it does
  not, give a replacement.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof. For example: two-point covariance eigenvalues, or a
  Monte Carlo estimate of Var N on S² (Var N / n should stay bounded).
- A literature check: is any variance bound of order n^{m/2}, or any bound better than trivial, for Kostlan component counts
  already in print?
