Curated by Paata Ivanisvili

# AUDIT: target `dilation-self-improvement-3` (problem N104, text D3; 30 December 2026, PT)

**Subject.** Bobkov and Nazarov (2007, p. 55) on the way from the dimension-free dilation inequality (1.1) |A| ≥ |A_δ|^δ|K|^(1−δ) to the sharp one (1.3) |A|^(1/n) ≥ δ|A_δ|^(1/n) + (1−δ)|K|^(1/n): "it is not clear whether one can go in the opposit direction". The derivation that was known before (`targets/dilation-averages`) did not need (1.1); for this reason the review of the pull request had set the label back to partial. The new text derives (1.3) from (1.1) in a way in which (1.1) is the only inequality that is used, and it proves a converse for homogeneous measures.

## Verdict: VERIFIED (hostile audit VALID, two theorems with a cosmetic fix; blind reconstruction PROVED at level 1 for every statement)

| Claim | Hostile audit (11:25 to 11:42 PT) | Blind reconstruction (11:36 to 11:55 PT) |
|---|---|---|
| Theorem 1, Corollary 1: (1.1) for caps and one parameter, in all dimensions, gives (1.3) for all n, K, A, δ | VALID | PROVED, level 1 (with (D) and with (D*)) |
| the same from the weak form (D*): constants c_N with c_N^(1/N) → 1, any exponent δ' < 1, powers of μ | VALID | PROVED, level 1, shorter |
| Theorem 2, Corollary 2: for homogeneous measures with a smooth density (S) for caps and one δ gives (1.1) in all dimensions | VALID | PROVED, level 1, other tubes |
| Theorem 2': the same for all locally integrable densities | VALID WITH FIXES (C2, cosmetic) | PROVED, level 1, other proof |
| Theorem 3 (a) to (e): weaker forms of (1.1) do not suffice; homogeneity is needed | VALID | PROVED, level 1, (b) and (c) with other lemmas on segments |
| Theorem 4: (1.1) in all dimensions characterizes log-concave measures | VALID WITH FIXES (C1, cosmetic) | PROVED, level 1 |
| Proposition 3: the number of dimensions, ε^(−2) up to log² | VALID | PROVED, level 1, with the same constants |
| the sentence "(1.1) cannot be left out" | true for the class of homogeneous measures, without meaning for the volume alone; wording to be changed (C3, C4) | not asked |

**What every text on this result has to say** (hostile audit, Section 3; conditions of the three votes):
1. (1.1) is used for half-space cuts (caps) of convex bodies, in all higher dimensions, and not for the set A.
2. For the volume alone the Brunn–Minkowski inequality for convex bodies can take the place of (1.1). What remains is then the known proof of (1.3).
3. The second half, the reduction to segments, is the known proof (Nazarov, Sodin, Volberg; Bobkov, Nazarov; Fradelizi).
4. "Necessary", "cannot be left out" and "needed in unboundedly many dimensions" are proved for the class of homogeneous measures, and only for it.
5. Not known, a wish of ours: a derivation without a reduction to segments, or one that applies (1.1) to sets made from A and gets more from it than the definition of A_δ.

## Files
| File | md5 | Content |
|---|---|---|
| `constructor_v1_audited.md` | 819f63e610b14709c93263ee77160b27 | audited text |
| `constructor.md` | ce9dae84768f5ee277deea57ae40d74f | version 2: the same text with the fixes C1 to C4 (list in its Section 13) |
| `MAIN_READY.txt`, `code/` | | announcement and tests of the constructor |
| `audit_hostile.md`, `audit_code/` | 8ef6847ea368e2ca9f573cad8105b694 | hostile audit, programs |
| `blind_statements.md` | dfad162a157b6d3f724854709194dfc0 | statements given to the blind reader |
| `blind_reconstruction.md`, `blind_code/` | e94126d8b08e271837d18913fa224b51 | blind reconstruction, programs |
| `integrator_code/` | | test of the inequality on a segment as it is printed (linear programmes) |
| `check_sheet_proof.md` | 8b92c105f4d1424e669cbd3b394cbcc3 | independent reading of the proof that is printed on the sheet |

## Fixes
| Fix | Content | Carried out |
|---|---|---|
| C1 | Theorem 4: the lower limit of the averages is finite | `constructor.md`, Section 8; paper, proof of Theorem 1.5 |
| C2 | Theorem 2': an exactly homogeneous version of the density | `constructor.md`, Appendix; paper, proof of Proposition 6.4 |
| C3 | "cannot be left out" only for the class of homogeneous measures; for the volume alone the Brunn–Minkowski inequality can take the place of (1.1) | `constructor.md`, introduction, after Theorem 2, Section 12; sheet, label sentence and page 1; paper, Section 1.6 |
| C4 | the answer names the Brunn–Minkowski inequality and the reduction to segments; "needed in unboundedly many dimensions" only for the class | `constructor.md`, Sections 10 and 12; sheet, page 1 and Section 4; paper, after Proposition 1.4 |

## Read by the integrator (third reader), 11:46 to 11:54 PT
Every line of the audited text was derived again by hand: Propositions 1, 1*, 2, 3, Lemmas A, B, C, D, U, W, Theorems 1, 2, 2', 3, 4. **No error was found.** The audit and the blind report agree with this. Points that I noticed:
1. *Two limits or one.* The constructor lets first m and then c tend to infinity; the blind reader takes c = m^(1/4) and needs one limit. Sheet and paper use the second form.
2. *Lemma C.* The constructor uses the decreasing rearrangement of the density. The blind reader needs only that the density is unimodal and that ν([0,s])^(1/α) and ν([s,1])^(1/α) are concave. Sheet and paper have a shorter version of the second proof: the levels of the density are compared at one point y with ψ(δc+(1−δ)y) = ψ(y).
3. *Needles for the volume.* The densities on segments come directly from the volumes of the sections and the Brunn–Minkowski inequality in dimension n − 1, which (1.1) gives as well. So atoms need not be excluded. The paper does the same for homogeneous measures with thin slabs.
4. *The wish as it is worded in the votes.* "A derivation that applies (1.1) to sets made from A" exists: the derivation through discs in `targets/dilation-averages` does this. But there (1.1) gives no more than the definition of A_δ. So sheet and paper say: "… and gets more from it than the definition of A_δ".
5. *Duality.* The theorem of `targets/dilation-averages` (every bound for all A with C ⊂ A_δ is an average of the definition) is not touched. It says that an average exists if the bound is true. In order to find it one needs information about volumes, and this comes now from (1.1).

## What in print differs from the checked texts
The proof of Theorem 1 on the sheet (Section 3) is a shorter version of the proofs in the audited text and in the blind report. **It was read line by line by one more independent reader, who had seen no other report: `check_sheet_proof.md`, 12:02 to 12:15 PT, verdict CORRECT WITH FIXES** (three small additions of missing reasons and one optional one; no gap, no other inequality used silently). All four are carried out on the sheet, and in the paper where they apply.

In the paper `dilation-homogeneous` the same proof is written for homogeneous measures. The passages that nobody but the integrator had read when this file was written are listed in its `STATUS.md`: the arrangement of Lemma 3.3 (densities on thin slabs of each body), Lemma 4.1 for a general exponent α, Step 2 of the proof of Proposition 5.1 if the density vanishes on a part of the cone, and the last remark of Section 10. Both paper audits derived these places again: the proofs are correct; the last sentence of the remark in Section 10 was false as printed and is corrected (version 1.0).

## Votes and label
The three readers who had voted 3 to 0 for "partial" on 29 December voted again on 30 December (11:55, 11:56 and 12:00 PT), by the stricter rules 8 to 10 of the panel (every earlier objection has to be removed by a theorem): **3 to 0 for "solved, the answer is yes"**, each about 70 to 30: `catalog/recheck/panel_N104_v4_A.md` (md5 0762bef441c7c9c7a5386b1e715567a8), `panel_N104_v4_B.md` (66a4737197b243e59c5718d54d331fe4), `panel_N104_v4_C.md` (2d706e60f2617e34ffde13394f5891b4). All three set conditions for the print; where they are fulfilled: `INTEGRATION.md`, part (b).

History of the label: partial on 29 December 2026; solved from 06:53 PT to 10:26 PT on 30 December for the derivation through discs, which did not need (1.1); set back to partial by the review of the pull request for exactly this reason; the present derivation gets the Brunn–Minkowski inequality from (1.1), and this removes the objection.

## Recorded
2026-12-30, 12:21 PT, commit d4d7849f9. N104: **partial → solved**, the answer is yes; literature status UNCLEAR. Counts: 114 solved here (97 solved, 17 disproved), 41 partial, 82 solved in the literature, 0 open. All checks were made by automated readers, not by human referees.

Entered at 12:24 PT: `problems.yaml` (N104; its target is this folder now), `catalog/openness/D_convex.md` (P051-Q1), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. The label was not reviewed again; Paata Ivanisvili can still decide otherwise.

Added at 12:49 PT: the paper `dilation-homogeneous` is final since commit feecf0353 (12:46 PT; version 1.0, two independent paper audits). Entered: `problems.yaml` (N104, state of the paper), `catalog/recheck/LOG.md`, `PROGRESS.md`, `STATE.md`. N104 stays **solved**, with the same limits; the label was not reviewed again.
