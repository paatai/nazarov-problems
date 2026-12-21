# Blind reconstruction A — statements-only brief (target `longrange-lower-tail`, problem N095)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1). Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex` and `problems/N225-*/problem.tex`;
- the verified material on the lower tail: every file in `targets/rm-lower-tail/` (N095 item (11): white-noise fields q*W with
  integrable kernels, including its Proposition D on long-range kernels), `targets/trig-lower-tail/` (item (13)) and
  `targets/kostlan-lower-tail/` (item (8));
- the literature, in particular:
  - F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009) (NS09), and
    *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random functions*,
    J. Math. Phys. Anal. Geom. 12 (2016) (NS16);
  - N. Feldheim, O. Feldheim, S. Muirhead, *Persistence and entropic repulsion of stationary Gaussian fields with spectral singularity
    at the origin*, arXiv:2605.20587;
  - D. Beliaev, S. Muirhead, A. Rivera, arXiv:1811.08169; A. Rivera, H. Vanneuville, arXiv:1711.05009; D. Beliaev, S. Muirhead,
    I. Wigman, arXiv:1901.09000; M. McAuley, arXiv:2601.04002; S. Muirhead, F. Severo, arXiv:2206.10723 and arXiv:2206.10724;
  - Gaussian isoperimetry (Borell 1975; Sudakov–Tsirelson 1974).

**Forbidden:**
- every other file in `targets/longrange-lower-tail/` (constructor report, audits, code);
- every other target folder not listed above, in particular `targets/ns09-lower-tail/`, `targets/whitenoise-longrange/`,
  `targets/bandlimited-lower-tail/` and `targets/potential-clusters/`;
- `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this
  target.

Write only `targets/longrange-lower-tail/blind_reconstruction_A.md` and code in `targets/longrange-lower-tail/code_blind_A/`.

## Setting
- m ≥ 1. W is white noise on ℝ^m (an isonormal Gaussian process on L²(ℝ^m)), and for q ∈ L²(ℝ^m), F = q*W, F(x) = W(q(x − ·)).
- **(H_β):** q ∈ C³(ℝ^m) is real, q ≢ 0, and |∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, with β ∈ (m/2, m]. So q is square integrable
  but need not be integrable, and the covariance of F need not be integrable. Example: q_β(x) = (1 + |x|²)^{−β/2}.
- Λ_t = (−t/2, t/2)^m. For a continuous g and a bounded open U, N(g; U) is the number of connected components of g^{−1}(0) contained
  in U. S is a bounded open convex set containing 0, and N_S(R; g) = N(g; RS). For ℓ ∈ ℝ,
  ν(ℓ) := sup_{t>0} t^{−m} E N(F − ℓ; Λ_t) ∈ [0, ∞].
- The speed: Ψ_β(R) = R^{2β−m} for m/2 < β < m, and Ψ_m(R) = R^m/log²R for β = m.

## Claims
**Q1 (the constant).** Under (H_β): N(F − ℓ; U) is a random variable, ν(ℓ) = lim_{t→∞} t^{−m} E N(F − ℓ; Λ_t), and 0 < ν(ℓ) < ∞,
for every ℓ ∈ ℝ.

**Q2 (lower tail, upper bound on its probability).** Under (H_β), for every ℓ, every κ < ν(ℓ) and every S there are c > 0 and R_0 with
  P{N_S(R; F − ℓ) < κ vol(RS)} ≤ ½ exp(−c Ψ_β(R))  for R ≥ R_0.

**Q3 (excursion sets).** The same as Q2 for the number of components of {F ≥ ℓ} contained in RS, with its own constant
0 < ν⁺(ℓ) ≤ ν(ℓ) in place of ν(ℓ).

**Q4 (the converse, at every level).** If moreover q(x) ≥ a(1 + |x|)^{−β} for all x (some a > 0), then for every ℓ, every κ > 0 and
every S there are C < ∞ and R_0 with P{N_S(R; F − ℓ) < κ vol(RS)} ≥ ¼ exp(−C Ψ_β(R)) for R ≥ R_0.

**Q5 (the speed).** Hence, for q as in Q4 and 0 < κ < ν(ℓ): −log P{N_S(R; F − ℓ) < κ vol(RS)} ≍ Ψ_β(R), with no logarithmic gap.

**Q6 (spectral densities).** Let m/2 < β < m and let F be a centred stationary Gaussian field on ℝ^m with spectral density p ≥ 0,
p ≢ 0, p(λ) ≤ A|λ|^{2β−2m} for 0 < |λ| ≤ 1 and p(λ) ≤ A|λ|^{−2m−7} for |λ| ≥ 1. Then Q2 and Q3 hold with speed R^{2β−m}. If moreover
p(λ) ≥ a|λ|^{2β−2m} near 0, Q4 holds with speed R^{2β−m}.

**Q7 (the empty event).** For q as in Q4 and every ℓ: P{F > ℓ on R S̄} ≥ ¼ exp(−C Ψ_β(R) log R). Hence
Ψ_β(R) ≲ −log P{N_S(R; F − ℓ) = 0} ≲ Ψ_β(R) log R.

**Q8 (novelty).** No lower-tail bound at any speed for component counts of Gaussian fields with non-integrable covariance was published.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - every statement you take from `targets/rm-lower-tail/` (say exactly which, and why its hypotheses hold without integrability of q);
  - Gaussian isoperimetry or any Cameron–Martin argument, and how you handle the infinite-dimensional white noise;
  - the persistence results of Feldheim–Feldheim–Muirhead, if you use them, and how their speed compares with Ψ_β.
- Say where exactly the decay rate β enters your proof of Q2, and whether your bound there is sharp.
- A literature check for Q8.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
