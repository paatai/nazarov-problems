Curated by Paata Ivanisvili

# AUDIT — target `reflectionless-scheme-all-dimensions` (problem N051; 29 December 2026, PT)

**Subject.** Jaye and Nazarov (arXiv:1307.1156, Section 1) write that a generalization of their proof to higher dimensions "would answer a longstanding problem of David and Semmes". Their proof uses that every 1-AD-regular reflectionless measure in the plane is flat (Proposition 8.5). For 2 ≤ n ≤ d−2 the analogous classification is open. This target shows that the scheme works for all integers 1 ≤ n < d without the classification.

## Verdict (29 December 2026, 21:02 PT): VERIFIED (hostile audit and blind reconstruction passed)

𝓡 is the set of all reflectionless measures μ ≠ 0 with c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for all x ∈ supp μ and all r > 0; b_μ(x,r) is the bilateral distance between supp μ and the best n-plane in B(x,r), divided by r.

1. **(F1).** For every ε > 0 there is λ ∈ (0,¼) such that every ball B(x,r) with x ∈ supp μ, μ ∈ 𝓡, contains z ∈ supp μ ∩ B(x,r/2) with b_μ(z,s) < ε for some s ∈ [λr,r/4].
2. **(F2).** There is ε₀ > 0 such that μ ∈ 𝓡 is flat if b_μ(x₀,R) ≤ 2ε₀ for one x₀ ∈ supp μ and all R ≥ 1. This is a special case of Theorem 3 of `paper/flat-reflectionless-measures` (Theorem 2 on the sheet).
3. **(DS), known.** If μ is n-AD-regular and its n-Riesz transform is bounded on L²(μ), then μ is uniformly n-rectifiable, with constants that depend only on the data. The proof uses (F1), (F2), compactness, almost orthogonality, a counting argument, and the theorem of David and Semmes on the bilateral weak geometric lemma.

*Not claimed:* that all measures in 𝓡 are flat for 2 ≤ n ≤ d−2. This stays open (N051, N052).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S_v1.md` | ef01c34965889edf57f448a9a6680f31 | version 1, announced 20:31 PT |
| `constructor_S.md` | f23f0d05ebdc4a7b3d80de88c52813cd | version 2, 20:41 PT, the audited text |
| `blind_statements_S.md` | 7e51a2a6bd9b346c8231037b73dcc874 | statements given to the blind reader |
| `audit_hostile_S.md` | 193c367abc4239986f88ce26ba517569 | hostile audit |
| `blind_reconstruction_S.md` | 682536f205a6eeec10d98f43e69e6aa5 | blind reconstruction, level 1 |
| `paper/reflectionless-scheme/main.tex` | 5ccfaf8744e4fdb460d28be019e99a95 | paper, draft, version 1 |
| sheet N051, `problem.tex` | 1236941fadee9f5f47621699e047e9c1 | Theorem S |

The two reports were written in the exchange folder under the names `n051_audit_hostile.md` and `n051_blind_reconstruction.md`. The copies here are unchanged.

## Checks

| Claim | Hostile audit (20:45–20:53 PT) | Blind reconstruction (20:44–21:02 PT) |
|---|---|---|
| (F1) | VALID | PROVED (Section 1 there), from compactness, touching balls and flatness on n-planes |
| (F2) | VALID; the proof of the quoted Theorem 3 was read again completely and is correct | used as given; in the appendix an independent proof of the case that is needed, and of the full Theorem 3 |
| Large oscillation is rare (Lemma 1) | VALID | PROVED (Lemma 3 there), another write-up with a weak limit of R_{μ,t}1_F |
| Small oscillation: flat balls, persistence (Lemmas 2, 3) | VALID | PROVED (Lemmas 2, 4, 5, 6 there) |
| Non-flat cells form a Carleson family (Prop. 4) | VALID | PROVED (Section 5 there), by another counting: geometric decay below a cell |
| (DS), unbounded supports | VALID | PROVED |
| (DS), bounded supports | VALID WITH FIX S1 | PROVED up to the same criterion of David and Semmes, for r < diam |
| Circularity | none | none |

No statement was false. Both readers are automated readers. The hostile auditor later wrote the sheet, the paper and this file; the paper has had no independent audit yet. *(Added on 31 December 2026: it has had two paper audits since then. `paper/reflectionless-scheme` is final, version 1, 29 December 2026, 22:04 PT.)*

## Fixes and where they were carried out

| Fix (hostile audit, Section 1) | Carried out |
|---|---|
| **S1.** For bounded supports the criterion of David and Semmes must be quoted in a form with radii below diam E, or the case must be reduced to unbounded supports | Sheet: step 5 of the outline quotes Bate, Hyde and Schul, arXiv:2306.12933, Definitions 1.0.1–1.0.3 and Theorem 1.0.4. Paper: Section 6.5 (same quotation) and Remark 6.3 (complete reduction: add an n-plane at the distance 2 diam E) |
| **S2.** The counting argument is not new: Tolsa 2015, Section 4; preprint of 2026, Lemma 7.1 and Proposition 7.2 | Sheet: comparison, second bullet. Paper: Section 1.5 |
| **S3 (i)** say for which measures (F1), (F2) hold | Sheet and paper: definition of the class 𝓡 in the theorem |
| **S3 (ii)** λ < ¼ | Sheet and paper: λ ∈ (0,¼) in (F1) |
| **S3 (iii)** "the theorem of David and Semmes" was ambiguous | Sheet: (DS) is written out. Paper: Theorem 1 |
| **S3 (iv)** credits for (F1), (F2) and the plan | Sheet: comparison, bullets 2 to 4. Paper: Section 1.5 |
| **S3 (v)** the classification stays open | Sheet: header, "What was known", "What remains open". Paper: abstract, Sections 1.2 and 1.5 |
| **S3 (vi)** (F1) and (F2) are on the sheet already; new is that Theorem 2 of the sheet is enough for the scheme | Sheet: last bullet of the comparison |
| **S4 (i)** n = 1: the literature treats d = 2 | Sheet: "for n = 1, d = 2". Paper: Section 1.1 |
| **S4 (ii)** sup ∅ = 0 | Paper: (1.3) |
| **S4 (iii)** cells of several generations | Paper: Section 2.3 (a cell is a pair of a set and a generation; ratio ¼; exact partitions of Käenmäki, Rajala and Suomala) |
| **S4 (iv), (v)** two superfluous constants | Paper: not used any more |

Added by the integrator (21:23 PT): Jaye and Nazarov themselves carried out the scheme for all n, for general singular integrals, *under the assumption* that all regular reflectionless measures are flat (J. Eur. Math. Soc. 21 (2019), Proposition 3.1 and Section 7; criterion: local convexity). This is said on the sheet and in the paper.

## Which proof is in the paper

A mix. The compactness lemmas and the proof of (F1) follow the constructor (one lemma for measures with small oscillation, which contains (F1)). The Carleson estimate and the counting follow the blind reader: below a cell without large oscillation the mass of the non-flat cells decays geometrically. This needs fewer constants than the pointwise counting. Only Theorem 3 of `paper/flat-reflectionless-measures` is quoted from the project; that a measure of 𝓡 on an n-plane is flat is read off from it, and the lemma on touching balls is proved. New small steps that no second reader has seen: the induction over dyadic radii in Corollary 5.2, the exact constants of the cells, and the proof of (3.2) without truncations. *(Added on 31 December 2026: both paper auditors have checked these steps: valid.)*

## Known and new

*Known:* (DS) for n = 1, d = 2 (Mattila, Melnikov, Verdera 1996), n = d−1 (Nazarov, Tolsa, Volberg 2014), 2 ≤ n ≤ d−2 (preprint, DOI 10.83295/x64v-efgw, unrefereed; the argument works for all 1 ≤ n < d; see N046). The touching-ball argument (Vihtilä 1996; Nazarov, Tolsa, Volberg, Sections 10 and 15). The plan and the counting (Tolsa 2015). The mechanism of (F2) (preprint of 2026, Proposition 6.3 and Theorem 6.4). The scheme under the assumption of the classification (Jaye, Nazarov 2019).

*New as far as we can tell:* (F1) and (F2) replace the classification in the scheme of Jaye and Nazarov for all 1 ≤ n < d; so Theorem 2 of the sheet (one flat blow-down is enough) already implies (DS), by a soft argument.

## External results that are quoted and not proved

1. The theorem of David and Semmes: bilateral weak geometric lemma implies uniform rectifiability, with constants that depend only on the data (book of 1993, Part I, Theorem 2.4). The book was not at hand; the statement was compared with Tolsa 2015, Theorem 2.5, with arXiv:2306.12933, Theorem 1.0.4, and with the list in `catalog/recheck/deep_check_N046_A.md`.
2. Dyadic cells: Käenmäki, Rajala, Suomala, Proc. Amer. Math. Soc. 140 (2012), Theorem 2.1 (read in arXiv:1011.0683).
3. `paper/flat-reflectionless-measures`, Theorem 3 (final, two paper audits; read again by the hostile auditor; independent proof by the blind reader).

## Decision on the status (29 December 2026, 9:45 PM PT)

A panel of three readers (D, E, F) voted 3 to 0 for "stays partial": `catalog/recheck/panel_N051_D.md`, `_E.md`, `_F.md`. The missing part is the classification for 2 ≤ n ≤ d−2 (first case n = 2, d = 4). The sheet got one more quotation of the authors (arXiv:1309.6661, p. 3), which member E had found; md5 of the published `problem.tex`: 4ea981d093847ec16e81c61394d5b2c8.
