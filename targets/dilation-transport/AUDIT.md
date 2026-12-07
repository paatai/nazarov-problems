# AUDIT — dilation-transport (N105 / P051-Q2)

## Hostile audit (with literature-novelty duty) — 2026-12-07

Curated by Paata Ivanisvili. Audited version: `constructor_A.md` and `NOTE.md` as of 2026-12-07 (first pass). Full report:
`audit_hostile.md`; scratch code: `code_audit/`.

| Item | Verdict |
|---|---|
| T1 (with L2, P3, P4) | VALID |
| P6 | VALID WITH FIXES |
| P7 (incl. product-measure Knothe/Brenier extension) | VALID |
| P8 | VALID |
| C5 (by citation of [BN Lemma 3.3]) | VALID (localization, not transport) |
| R5′ | correctly labelled [conditional] |
| N7 | numerics reproduced; tag [numerical] correct |

Issues (all minor; full details in `audit_hostile.md`):
- T1 (optional): state that K is the supporting interval of μ; record A_δ = A∩Ã; note that the proof uses only κ-concavity of
  the two tail functions, a slightly larger class (numerical controls show this condition cannot be dropped); the citation
  [NSV, Observation 1] for the gap reduction is loose.
- P6: lift bad intervals in endpoint form [NSV Remark]; justify κ-concavity of μ∘P^{-1} via
  P^{-1}(tA′+(1−t)B′) ⊇ tP^{-1}(A′)+(1−t)P^{-1}(B′).
- P7: necessarily C ⊄ A_δ, so P7 excludes only proofs that use (H_T) alone. Reword constructor_A §9(a) to "cannot be made
  sharp using only (H_T)".
- N7: `code_A/ht_explicit.py` scans gap-length fractions, not a gap of mass 5%; correct the description.
- R5′: κ-concavity of the needles is automatic; the first-moment truncation and smoothing steps remain to be written.

Interpretation: T1 answers the "even in dimension one" part of [BN p. 56] in the model-transport sense: monotone maps
ν_κ → μ on each side of each gap, with no localization, surgery or rearrangement of μ. It is not a single global plan, and
n ≥ 2 is not done by transport (C5 uses Lovász–Simonovits bisection). P7 is a meaningful but scoped obstruction to the
Bourgain–Bobkov scheme. Recommendation: record P051-Q2 as partially answered.

Novelty (OpenAlex `cites:` lists for BN, Fradelizi, NSV, Bobkov 2007; arXiv; web; primary texts only):
- T1: NEW AS FAR AS WE CAN TELL. The half-line transport step [BN Lemma 6.1] and the gap skeleton [BN Lemma 4.2] are KNOWN;
  L2 is PARTLY KNOWN (NSV's integration by parts); P4 is new.
- P7: NEW AS FAR AS WE CAN TELL.
- P6: a KNOWN technique plus T1.

## Blind reconstruction, level 1 (bc-8aec76c8…, `blind_reconstruction.md`), finished 2026-12-07 02:31 PT
Given only Claims T1 (sharp 1D inequality by model transport) and P7 (obstruction for κ = 0, μ = e^x dx on (−∞,0)). Verdicts: **T1 VALID**,
**P7 VALID**, no missing step. T1: replace A_δ by its closed core G (same μ-measure); each gap I satisfies μ(I∖A) ≤ L(μ(I)) with
L(g) = 1 − Φ(1−g) convex, L(0) = 0, so the gap bounds sum to the theorem; interior gaps split at γ with F(γ):R(γ) = F(α):R(β), the two pieces
handled by the decreasing/increasing monotone maps to ν_κ; κ-concavity used only on half-lines (it makes the map ν_κ → μ concave); per piece a
transfer lemma (weighted one-sided sparsity ⟹ Lebesgue sparsity when the weight is heavier far from the anchor) and a bathtub step; homogeneity
of the power mean makes the two piece bounds add up exactly. P7: the segment condition reduces to |B′∩(0,y]| ≤ δ(y + log(1+(1−m)e^{−y}));
B = a full interval just left of log m plus a sparse comb further left, explicit m and comb spacing for every δ. Numerics (evidence): LP checks
of the gap and transfer bounds, 307 random sets, P7 for δ ∈ [0.02, 0.98]; no violation.
Coordinator's comparison with `constructor_A.md`: the same route (closed core and gaps §2; transfer Lemma L2 §3; boundary gaps P3 and interior
gaps split at a transport centre P4; superadditivity of χ = 1 − φ(1−·) §6) and, for P7, a construction of the same type (§9). Hostile audit
pending.

## Coordinator's conclusion (2026-12-07 02:33 PT)
- **T1 VERIFIED (passed hostile audit and blind reconstruction):** the sharp dilation inequality (1.5) of Bobkov–Nazarov for every κ-concave
  probability measure on an interval (κ ∈ (−∞,1]) by model transport — monotone maps ν_κ → μ on each side of each gap of the closed core, with
  κ-concavity used only through these maps; no localization, surgery or rearrangement of μ.
- **P7 VERIFIED:** for κ = 0 and every δ ∈ (0,1) the Bourgain–Bobkov information (H_T) along the plan's own segments plus log-concavity does
  not imply the sharp inequality (scope: excludes proofs that use (H_T) alone).
- Hostile-checked only: P6 (cylindrical sets, with fixes), P8 (naive set transfer fails), the Knothe/Brenier product extension of P7; C5
  (n ≥ 2 by localization, cited; not a transport proof); R5′ conditional.
- N105 status: **partial** (the question asks for a proof by a transference plan; answered for n = 1 in the model-transport sense, one map
  per side of each gap, not a single global plan; n ≥ 2 by transport open). Novelty: T1 and P7 new as far as we can tell.

