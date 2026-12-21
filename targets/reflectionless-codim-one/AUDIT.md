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
