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

## Second pass (constructor B; `constructor_B.md`, md5 4c7e87f7721177cc9e5475e25a16d49c, commit 8229a72a)
Target: ranked item 27, "Problem single": the sharp inequality from one global transference plan. Claims: §1 (closed core, P3 in half-line form,
Lemma 1.1), §2 (the monotone plan T: μ_C → μ, gaps and centres, ray information (I2), Lemmas 2.1–2.2); **Theorem R** ((I2) for the single plan
⟹ μ(A) ≥ φ(μ(C)), no loss; decomposition of the gaps by the plan's centres and a share identity); equality (≤ 2 gaps); **Corollary R′** (sharp
Bobkov–Nazarov in n = 1 from the single plan μ_{Ã} → μ); hierarchy (H_T) ⊊ (I2) ⊊ core property; V0 (unrestricted plans vacuous); H (Hölder
equality); V (variable-time Jacobian estimate fails for one boundary gap); §6 product cases, **Proposition K2** (n = 2, Knothe plan, supergraph
cores, monotone ray density), K′ (ℝ^n via the L¹-optimal plan = Klartag's needles).
- Hostile audit B (bc-405e5963…, `audit_hostile_B.md`, md5 251b7746e18bd58fbecacd46fa52a507), finished 06:06 PT: **no fatal error.** VALID: §1,
  §2, Theorem R, equality, R′, hierarchy, V0, product cases; VALID WITH FIXES: H, K2, K′, the "global structure" claims; V confirmed by interval
  arithmetic (0.65254 < 0.72023). **Serious:** (1) K′'s route (needles plus a sharp one-dimensional step) is already in Klartag's memoir (p. 65)
  and in Tsuji 2021, so it is not new, and it is a localization proof, not a transference plan; (2) "no superadditivity" and "one canonical map"
  do not distinguish R from the first pass's T1 and must be reworded. Novelty: Theorem R NEW AS FAR AS WE CAN TELL; K′ adds only its 1D step.
  Status: the dimension-one case is answered (one global plan; each piece estimated through a model map); n ≥ 2 is not answered by
  transference plans.
- Blind reconstruction B, level 1 (bc-7fc6ec2b…, `blind_reconstruction_B.md`, md5 bc1397ef68b8330348eb076cbb537a1d), finished 06:07 PT, from
  `blind_statements_B.md`: R1 (Theorem R; countably many gaps need only additivity), R2 (Corollary R′, with the closed core Ã applied to A ∪ Ã),
  R3 (equality; sharp — equality also occurs with two components split by one core point at the transport centre), R4 (K2 under (a), (b); the
  correct Jacobian bound is det DT_t ≥ ((1−t) + t√det DT)²), R5 (K′ via Klartag with n ≥ 2, N = 1/κ, smooth density, finite first moment, T
  monotone at every core point on each needle; the approximation steps go through) — all **proved** independently; no claim false.

## Coordinator's verdict, second pass (06:09 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_B.md`:** **Theorem R and Corollary R′ — in dimension one the
sharp Bobkov–Nazarov inequality follows from the ray information of one global transference plan** (the monotone plan from the normalized
restriction of μ to the closed core Ã onto μ; information on initial pieces of its transport segments; each piece estimated through the
canonical model map ν_κ → μ), which answers the case singled out in the source ("not known ... by virtue of suitable transference plans, even in
dimension one"); the equality structure; the information hierarchy, with (H_T) insufficient (first pass, P7) and (I2) sufficient; the
interval-certified obstruction V for variable-time Jacobian estimates; Proposition K2 (n = 2, Knothe plan, a class of supergraph cores). NEW AS
FAR AS WE CAN TELL (Theorem R). K′ is valid (under Klartag's hypotheses) but its route is known (Klartag's memoir; Tsuji 2021) and it is a
localization proof, so it does not count as a transference-plan proof in ℝ^n. **N105 stays PARTIAL (stronger):** a transference-plan proof for
n ≥ 2 (beyond K2's class) remains open; the missing lemma is K2 without the monotonicity hypothesis (a two-dimensional L2). Paper: version 2 of
`paper/dilation-transport/`.

## Third pass (constructor C, finished 2026-12-10 04:44 PT; `constructor_C.md`, md5 ded6da173189aad0c458de00f0fd504c) — UNAUDITED; no audit commissioned
Task: Proposition K2 without the monotonicity hypothesis (b), assuming (I2) along all Knothe rays (Problem prob:K2). Not proved in general. Claimed [proved]: C1
(under (a) every boundary-ray density is κ-concave); C2 (K2 with (b) replaced by a per-ray share condition (S), using (I2) along the boundary rays; sharp
constant; (S) and (b) incomparable [numerical]); C4 ((S) ⟺ s·w·ρ′(0) ≤ (1 − κ)(1 − s)ρ(0)²); C2″ (a class of uniform-square cores where (b) fails and the sharp
bound holds); C3 (a small weakening of (b)); C6 (uniform square: closed form of the best bound from boundary rays alone; sharp iff ∫(r₁ − r₀)₊ ≤ 2(1 − √s)²);
C7 (counterexample: boundary rays alone do not suffice — some B satisfies (I2) on every boundary ray with μ(K∖B) < φ(μ(C)); interior rays must be used).
[numerical] the same comb sets pass (I2) on 15,858 interior segments. Missing: the 'interior combs' lemma of §8. Coordinator's decision (2026-12-10 04:52 PT, under
the owner directive to spend compute on main results): the results are modest and do not change the status of N105 (PARTIAL); recorded unaudited, no audit
commissioned now (to be revisited only if capacity frees).

## Later development (22 December 2026)
Problem prob:K2, that is Proposition K2 without hypothesis (b) under (I2) along all Knothe rays, has a **negative** answer, and so has the general question for the Knothe map and for the Brenier map in every dimension n ≥ 2: `targets/dilation-transport-2/AUDIT.md` (verified). So the "missing lemma" named above is false.
