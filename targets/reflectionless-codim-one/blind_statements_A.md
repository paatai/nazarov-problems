# Blind reconstruction A — statements-only brief (target `reflectionless-codim-one`, problem N052)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N052-*/problem.tex`;
- the literature:
  - Jaye–Nazarov arXiv:1309.6661 (JN13), and JN19 (J. Eur. Math. Soc. 21 (2019), arXiv:1507.08329, the source of the
    question);
  - Jaye–Nazarov 2014 (the Cauchy case); Prat–Tolsa 2015;
  - Chen–Liu–Liu arXiv:2609.32179;
  - the literature on singular integrals on UR sets and UR domains (David–Semmes; Hofmann–Mitrea–Taylor; the Mitrea et al.
    monographs);
  - David–Semmes, David–Jerison;
  - textbooks (Evans–Gariepy, Maggi, Mattila).

**Forbidden:** every file in `targets/reflectionless-codim-one/` other than this brief. Write only
`targets/reflectionless-codim-one/blind_reconstruction_A.md` and code in `targets/reflectionless-codim-one/code_blind_A/`.

## Definitions
- K(x) = x/|x|^{s+1} on ℝ^d (the s-Riesz kernel).
- A measure μ with μ(B(x,r)) ≤ C r^s is **reflectionless** if ⟨T(fμ), 1⟩ = 0 for every Lipschitz, compactly supported
  scalar f with ∫ f dμ = 0. The pairing is the one of Jaye–Nazarov 2019, §2: the antisymmetrised form ½∬K(x−y)[f(y)ψ(x) −
  ψ(y)f(x)] dμ dμ, plus the absolutely convergent tail ∫T(fμ)(1−ψ) dμ, with ψ = 1 near supp f. The sheet also states it.
  - The 2013 version of Jaye–Nazarov also assumes uniform L²(μ) bounds for the regularised operators.
  - Say whether your proofs work with either definition.
- An open set Ω ⊊ ℝ^d is a **UR domain** if ∂Ω is uniformly rectifiable (Ahlfors regular of dimension d−1) and
  H^{d−1}(∂Ω ∖ ∂_*Ω) = 0. Here ∂_* is the measure-theoretic boundary.

## Claims
- **R1 (Theorem A).** Let d ≥ 2, Ω a UR domain, Γ = ∂Ω, σ = H^{d−1}|_Γ, and μ = hσ with h Borel and 0 < h ≤ C σ-a.e. (no
  positive lower bound assumed). If μ is reflectionless for the (d−1)-Riesz transform, then Ω is an open half-space,
  Γ is a hyperplane, and h is σ-a.e. constant.
- **R2 (corollaries).**
  - (a) Let Γ be the graph of a Lipschitz function ℝ^{d−1} → ℝ, d ≥ 2, and μ = hH^{d−1}|_Γ with 0 < h ≤ C a.e. If μ is
    reflectionless, then Γ is a hyperplane and h is constant.
  - (b) The conclusion of R1 holds for every open set with a two-sided corkscrew condition and an Ahlfors regular boundary,
    in particular for NTA domains with Ahlfors regular boundary and for two-sided chord-arc domains.
- **R3 (Theorem C).** Let d ≥ 2 and 0 < s ≤ d−1. Let μ be a measure invariant under all rotations about the origin, with
  μ(B(x,r)) ≤ C r^s for all x and r. If μ is reflectionless for the s-Riesz transform, then μ = 0.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing).
- Quote exact statements and theorem or equation numbers of the external results you use, and check their hypotheses.
  This applies in particular to the singular-integral facts on UR sets (maximal bound, a.e. principal values, the
  transpose identity) and to the structure theory of sets of finite perimeter.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof.
- A literature check: are R1, R2 or R3 (or the range 1 ≤ s ≤ d−1 in R3) already in print? Check in particular Chen–Liu–Liu
  2026, the works citing Jaye–Nazarov 2019, Tolsa's ICM 2026 survey (Question 4.10), and the two-phase harmonic-measure
  literature.
- Say whether any step could be regarded as folklore.
