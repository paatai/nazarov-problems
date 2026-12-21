# AUDIT — target `reflectionless-codim-one` (problem N052)

Curated by Paata Ivanisvili.

## Constructor A (2026-12-20 23:23 PT)
`constructor_A.md` (md5 cff52ce1…, 511 lines) and `code_A/`.

**Claims:**
- **Theorem A:** let Ω be a UR domain (∂Ω uniformly rectifiable and H^{d−1}(∂Ω∖∂_*Ω) = 0) and μ = h H^{d−1}|∂Ω with
  0 < h ≤ C a.e. If μ is reflectionless for the (d−1)-Riesz transform, then Ω is a half-space and h is constant.
- **Corollaries A.1 and A.2:** Lipschitz graphs; two-sided corkscrew domains with Ahlfors regular boundary, including NTA
  and two-sided chord-arc domains.
- **Theorem C:** rotation-invariant reflectionless measures with s-growth vanish for every 0 < s ≤ d−1. The range
  1 ≤ s ≤ d−1 is new; s < 1 is Prat–Tolsa.
- **Method for Theorem A:**
  - reflectionless gives R̃μ ≡ A a.e.;
  - weak two-sided divergence and curl identities by excision and De Giorgi blow-up;
  - the odd gluing is harmonic on ℝ^d;
  - log growth and Liouville finish the proof.
- **Novelty, by the constructor:** new as far as it can tell. Chen–Liu–Liu 2026 assume energy or L² conditions and a
  lower mass bound, and they and Tolsa (ICM 2026, Question 4.10) call the Ahlfors-regular codimension-one case open. The
  constructor's caveat: the gluing argument is short and could be regarded as folklore.

**Next:** a fresh hostile audit (`audit_hostile_A.md`) and a fresh blind reconstruction A from the statements-only brief
`blind_statements_A.md` (claims R1–R3).

## Blind reconstruction A (2026-12-20 23:59 PT)
`blind_reconstruction_A.md` (md5 ed89e705…, 533 lines) and `code_blind_A/`, by bc-afdb36ec, from the statements-only brief.
It read nothing outside the brief's allowed list.

**Verdicts:**
- **R1 (Theorem A): VALID,** by an independent proof. Smoothed fields and the maximal bound HMT Prop. 3.2.1 give the setup. A
  weak-compactness step shows the boundary limit of the field is constant; this is the only place h > 0 enters. Gauss–Green
  with σ = H^{d−1} on the reduced boundary and the half-density limit make the glued field (1 − 2·1_Ω)(F − c) divergence- and
  curl-free. Liouville then gives a constant normal and h, and H^{d−1}(∂Ω∖∂_*Ω) = 0 gives the half-space. It needs no a.e.
  principal values and no transpose identity. Only proviso: Ω ≠ ∅, which is part of HMT Definition 3.1.7.
- **R2(a): VALID,** since Lipschitz graph domains are UR domains.
- **R2(b): VALID,** via HMT Cor. 3.1.9 and Prop. 3.1.5 (David–Jerison), with corkscrews at all scales r < R (R = ∞ for
  unbounded boundary). This is the standard convention; small-scale-only corkscrews are not covered.
- **R3 (Theorem C): VALID,** by an elementary proof:
  - polar disintegration and the test functions g(|x|)x₁/|x| reduce it to a one-dimensional identity;
  - for s < d−1, div K_s > 0 makes every sphere's field strictly outward;
  - for s = d−1, the smoothed shell theorem forces ν = 0.

**Definitions:** the proofs use the JN19 definition. JN13-reflectionless implies JN19-reflectionless, and the two agree for
μ = hσ.

**Literature:**
- R1 for d ≥ 3 is a special case of Tolsa (ICM 2026) Question 4.10, stated there as open.
- R1 is not in Chen–Liu–Liu 2026, which needs finite energy, two-sided density and L² deviation.
- For d = 2, R1 is in Jaye–Nazarov 2014 Prop. 8.5 only when h ≥ c > 0.
- R3 is known only in special cases: 0 < s < 1 (Prat–Tolsa 2015, assuming L² boundedness), and finite-energy radial measures
  (JN19 Prop. 10.2).
- Folklore assessment: the ingredients are classical (cf. the Kenig–Preiss–Toro two-phase gluing), but the statements are
  not in print.

**Numerics** (evidence only): the R3 kernel positivity and the shell formula hold in d = 2–5. For non-flat periodic graphs in
d = 2, T(hσ) stays a distance ≈ 2.2a from the constants, against ≈ 1e−15 for the flat line.

**Verdict pending** the hostile audit A (bc-4e6a7583, running).
