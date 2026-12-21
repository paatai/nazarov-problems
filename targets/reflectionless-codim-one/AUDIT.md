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

## Hostile audit A (2026-12-21 00:12 PT)
`audit_hostile_A.md` (md5 713d764e…, 364 lines) and `code_hostile_A/` (4 scripts with outputs), by bc-4e6a7583, on
constructor_A.md md5 cff52ce1… (unchanged). The auditor did not read the blind file. **There is no mathematical error and no gap.**

**Verdicts:**
- **Theorem A:** VALID (editorial fixes F1, F2, F7). Corollary A.1 (Lipschitz graphs): VALID.
- **Corollary A.2:** VALID, checked against MMMMM22 (2.47)–(2.48), after David–Jerison. It covers two-sided corkscrew domains
  with AR boundary, NTA domains with AR boundary, and two-sided chord-arc domains.
- **Lemma A.4, Lemma A.5(a),(b), Steps 3–5, Remarks R4–R6:** VALID.
- **Theorem C(ii)** (s = d−1): VALID. **Theorem C(i)** (0 < s < d−1): VALID WITH FIXES. F4 repairs the d = 2 step of the
  shell lemma; for d ≥ 3 it is valid as written.
- **The report's "Known parts" sentences:** INVALID as worded (F5).
- **Novelty:** no prior statement of A or C found.
- **Numerics:** code_A re-runs byte-identically. Four independent scripts agree: the shell lemma for d = 2–6, the Theorem C
  pairing by Monte Carlo, Lemma A.4(2) on a wedge and a slab, and Lemma A.5(a) on a non-convex polygon.

**Fixes** (none changes a proof):
- **F1.** JN13 Definition 4.2 pairs T_μ(1) with ψ. For Λ-good μ, ⟨T_μ(1),ψ⟩_JN13 = −⟨T(ψμ),1⟩_JN19, and hσ is Λ-good.
- **F2.** Cite the half-space lemma: Mitrea–Mitrea–Mitrea, Geometric Harmonic Analysis I, §5.10, after Hofmann–Mitrea–Taylor
  2007.
- **F3.** Credit JN19 §10, Proposition 10.2 (coordinate tests) for Theorem C.
- **F4.** Lemma C.2 for d = 2: use O(d)-equivariance and the reflection in the line ℝy.
- **F5.** JN19 Proposition 3.3 and JN13 Proposition 1.3 concern nice measures, and PT15 assumes an L²-bounded Riesz transform.
  Theorem C is new for 1 ≤ s ≤ d−1; for 0 < s < 1 it reproves the rotation-invariant case of PT15 without the L² hypothesis.
- **F6.** The JN14 flatness result is Proposition 8.5 of arXiv:1307.1156v1 (the only arXiv version). The sheet's
  "Proposition 9.1" is corrected.
- **F7.** Credit line: two-phase gluing (Kenig–Toro, Kenig–Preiss–Toro) applied to the renormalized single-layer potential.
  JN14 Lemma 9.2 (the resolvent identity) is the planar analogue.

## Coordinator verdict (2026-12-21 00:12 PT): VERIFIED — N052 red → half
Both checks pass. The blind reconstruction A proved R1, R2(a), R2(b) and R3 VALID by independent routes, and the hostile audit
found no error or gap.

**Recorded on the sheet:**
- Theorem A for UR domains (Ω ≠ ∅, as in HMT Definition 3.1.7), with 0 < h ≤ C.
- The corollaries for Lipschitz graphs, two-sided chord-arc domains and two-sided corkscrew/NTA domains with AR boundary
  (corkscrews at all scales).
- Theorem C for rotation-invariant measures, 0 < s ≤ d−1, with F4 applied in the brief proof.

Credit follows F2, F3, F5 and F7. The sheet's previous results get F6 (Proposition 8.5) and the L² hypothesis of PT15 (F5).

**Cross-record on N051** (famous list, recording only, no attack). An n-AD-regular measure with support ∂Ω, for a UR domain
Ω, has the form hσ with h bounded above and below. By F1 and the blind's definitions check, the JN13/JN14 "good reflectionless"
class falls under Theorem A. So N051's question holds for n = d−1 whenever the support bounds a UR domain. N051 red → half,
with a short note pointing to N052.
