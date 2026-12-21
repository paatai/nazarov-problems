# Blind reconstruction A — statements-only brief (target `kostlan-variance-lower`, problem N094, lower bound)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below
independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` and `problems/N096-*/problem.tex`;
- verified material on the same ensemble and on neighbouring ones (you may cite any of it by section, after checking that
  the hypotheses of what you cite hold in your setting):
  - the upper bound Var N(f_n) ≤ C_m n^{m/2} for Kostlan's ensemble: `targets/kostlan-variance/` (constructor, audits, blind
    reconstruction);
  - the lower tail of N(f_n) for Kostlan's ensemble (white-noise representation, gnomonic charts, finite-range truncation,
    local means through a Bargmann–Fock coupling, locality and lower semicontinuity of component counts):
    `targets/kostlan-lower-tail/`;
  - the planar and spherical variance argument of N096: `targets/nodal-variance/`;
  - the Bargmann–Fock concentration file `targets/nodal-concentration-bf/`;
- the literature, in particular:
  - F. Nazarov, M. Sodin, arXiv:1507.02017 (NS16), and *Fluctuations in the number of nodal domains*, J. Math. Phys. 61
    (2020), arXiv:2006.07730 (NS20);
  - D. Beliaev, M. McAuley, S. Muirhead, arXiv:2205.09085 (BMM24, Ann. Probab. 2024), arXiv:1908.10708 (BMM22),
    arXiv:2303.07823 (BMM25);
  - C. Hirsch, R. Lachièze-Rey, arXiv:2411.11429; M. McAuley, arXiv:2601.04002;
  - work on random real algebraic hypersurfaces (Gayet–Welschinger, Letendre, Ancona, Diatta–Lerario, and others).

**Forbidden:**
- every other file in `targets/kostlan-variance-lower/` (constructor report, code, audits);
- `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/SIXTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history
  (`git log`, `git show`) of this target and of those files;
- `targets/whitenoise-variance-lower/` (a related target started later).

Write only `targets/kostlan-variance-lower/blind_reconstruction_A.md` and code in
`targets/kostlan-variance-lower/code_blind_A/`.

## Setting
Let m ≥ 2 and n ≥ 1 be integers. Kostlan's ensemble f_n is the centred Gaussian random homogeneous polynomial of degree n in
m + 1 variables, restricted to the unit sphere 𝕊^m ⊂ ℝ^{m+1}, with covariance

  E f_n(x) f_n(y) = (x·y)^n,   x, y ∈ 𝕊^m

(equivalently f_n(x) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α x^α with i.i.d. N(0,1) coefficients ξ_α). Almost surely its zero set
Z(f_n) is a smooth closed hypersurface; N(f_n) denotes its number of connected components. The sheet's question asks for the
order of Var N(f_n). The upper bound Var N(f_n) ≤ C_m n^{m/2} is verified (sheet item (1), `targets/kostlan-variance/`).

## Claims
**L1 (main).** For every m ≥ 2 there are c_m > 0 and n_0(m) such that

  Var N(f_n) ≥ c_m n^{m/2}   for all n ≥ n_0(m).

Together with the verified upper bound this gives Var N(f_n) ≍ n^{m/2}.

**L2 (nodal domains).** The number of nodal domains (components of 𝕊^m ∖ Z(f_n)) equals N(f_n) + 1 almost surely, so the same
two-sided bound holds for it.

**L3 (novelty).** No lower bound for Var N(f_n) of any power order was previously known for Kostlan's ensemble with m ≥ 2.
Check in particular whether BMM24's positivity argument (σ > 0 for planar or Euclidean white-noise fields), NS20, or any work
on random real algebraic hypersurfaces gives, or easily implies, such a bound on the sphere; report KNOWN (citation) or NEW AS
FAR AS WE CAN TELL (searches done).

## What to deliver
- For each claim: VALID (your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (the precise
  missing step). Record that this is a level-1 reconstruction. If level 1 does not close after a serious attempt, say exactly
  which lemma you are missing; the coordinator may then give level-2 statements.
- Constants are not to be chased; constants depending only on m, and non-effective constants, are allowed.
- Pay attention to: the antipodal symmetry f_n(−x) = (−1)^n f_n(x) (correlations do not decay between x and −x); uniformity
  in n of every local estimate; the fact that the nodal level is symmetric (f ↦ −f), so first-order (level-derivative)
  fluctuation mechanisms vanish there; and the order of quantifiers.
- If you transplant a step from the verified files listed above, state exactly which statement you use and check its
  hypotheses in your setting.
- A literature check for L3.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`, files < 1 MB).
