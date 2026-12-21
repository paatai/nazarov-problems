# Blind reconstruction A — statements-only brief (target `potential-clusters`, problems N092(i) and N095(b))

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1). Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N092-*/problem.tex` and `problems/N095-*/problem.tex`;
- the verified material on the lower tail: every file in `targets/trig-lower-tail/` (N095 item (13)) and `targets/kostlan-lower-tail/`
  (item (8));
- the literature, in particular:
  - F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009) (NS09), and
    *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*,
    J. Math. Phys. Anal. Geom. 12 (2016) (NS16), Theorems 1 and 3;
  - A. Weinstein, *Asymptotics of eigenvalue clusters for the Laplacian plus a potential*, Duke Math. J. 44 (1977); V. Guillemin,
    Adv. Math. 27 (1978) and Adv. Math. 42 (1981); A. Uribe, Adv. Math. 58 (1985); S. Zelditch, arXiv:0803.4334;
  - Y. Canzani, J. Galkowski, B. Keeler, arXiv:2211.09644; Y. Canzani, B. Hanin, arXiv:1411.0658 and arXiv:1610.09438;
  - Gaussian isoperimetry (Borell 1975; Sudakov–Tsirelson 1974).

**Forbidden:**
- every other file in `targets/potential-clusters/` (constructor report, audits, code);
- every other target folder not listed above, in particular `targets/bandlimited-lower-tail/`, `targets/bandlimited-variance/`,
  `targets/ns09-lower-tail/` and `targets/longrange-lower-tail/`;
- `catalog/recheck/second_check_N092.md`, `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`,
  `PROGRESS.md`, and the git history of this target.

Write only `targets/potential-clusters/blind_reconstruction_A.md` and code in `targets/potential-clusters/code_blind_A/`.

## Setting
- S² is the round unit sphere (area 4π). V ∈ C^∞(S²) is real, P_V = −Δ + V, and v_∞ = ‖V‖_∞.
- For n > v_∞, H_n^V is the span of the eigenfunctions of P_V with eigenvalues in I_n = [n(n+1) − n, n(n+1) + n], and
  f_n^V = Σ_j ξ_jψ_j for an orthonormal basis (ψ_j) of H_n^V and ξ_j i.i.d. N(0, 1). For V = 0 this is the Gaussian spherical harmonic f_n
  of degree n.
- N(f) is the number of connected components of the zero set of f. a > 0 is the constant of NS09, Theorem 1.1:
  N(f_n)/n² → a for V = 0 (in probability, with exponential concentration).

## Claims
**P1 (clusters).** For n > v_∞, the interval I_n contains exactly 2n + 1 eigenvalues of P_V (with multiplicity), each within v_∞ of
n(n+1).

**P2 (local limit).** In normal coordinates at any x ∈ S², rescaled by 1/n, the normalized covariance kernel of f_n^V converges to
J_0(|u − v|) (the random plane wave) in C^r on compact sets, for every r, uniformly in x.

**P3 (law of large numbers).** E|N(f_n^V)/n² − a| → 0 as n → ∞. In particular N(f_n^V)/λ → a in probability, λ = n(n+1).

**P4 (exponential lower tail).** For every ε > 0 there are c > 0 and n_1 with P{N(f_n^V) < (a − ε)n²} ≤ e^{−cn} for n ≥ n_1.

**P5 (nodal domains).** For large n, almost surely 0 is a regular value of f_n^V and the number of nodal domains equals N(f_n^V) + 1;
so P3 and P4 hold for the number of nodal domains.

**P6 (degree windows, V = 0).** For f the Gaussian combination of the spherical harmonics of degrees n ≤ k ≤ n + w, with w = w(n) and
w/n → 0, the lower tail of P4 holds at speed equal to the dimension (w + 1)(2n + w + 1).

**P7 (novelty).** Neither P3 nor P4 was published for any potential V ≢ 0 (or any non-round metric) on S² for a single cluster.

## Optional
The upper tail P{N(f_n^V) > (a + ε)n²} ≤ e^{−cn} is not claimed. If you see how to prove it, or why the proof of NS09 for V = 0 does
not transplant, say so.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - how you compare the cluster projector of P_V with that of −Δ (and in which norms);
  - NS16 Theorems 1 and 3 and how you check their hypotheses (tameness) on S²;
  - every statement you take from `targets/trig-lower-tail/` or `targets/kostlan-lower-tail/`: say exactly which, and why its
    hypotheses hold on the sphere;
  - any step of NS09 that you reuse for P4, read for perturbations of spherical harmonics.
- A literature check for P7.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
