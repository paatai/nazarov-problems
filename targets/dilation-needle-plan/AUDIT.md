Curated by Paata Ivanisvili

# AUDIT — target `dilation-needle-plan` (N105, every dimension: Monge's map; 22 December 2026, PT)

**Note, 29 December 2026, 19:12 PT: the status of N105 has changed** (superseded: partial again since 31 December 2026, see the last line of this file)**.** Since 29 December 2026, 19:09 PT, N105 is **solved as printed; the answer is yes**. The word "partial" below (heading of the verdict, section "Status") describes the state of 22 December 2026. This is a change of the reading of the printed sentence, decided by three new readers (3 of 3: `catalog/recheck/panel_N105_A.md`, `panel_N105_B.md`, `panel_N105_C.md`); no theorem and no verdict of this file changed. For n ≥ 2 the proof is also a localization argument, and this sentence stays next to the label. Not asked in print, and open: a proof for n ≥ 2 that does not split μ into measures on segments. Details: entry N105 of that day in `catalog/recheck/LOG.md`.

**Question of the source** (Bobkov–Nazarov 2007, §1, p. 56): "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma …". On record before: dimension one, yes, by the increasing map (`targets/dilation-transport`); n ≥ 2, counterexamples for the Knothe map and the Brenier map (`targets/dilation-transport-2`). The route with the cost |x−y| was item (d) of the sheet, for smooth densities with a finite first moment, and was not counted.

**Condition (I_T).** T maps C to ℝⁿ with T_#μ_C = μ, and A has density at least 1−δ on [x,y] for every y ∈ [x,T(x)] and (almost) every x ∈ C. The sharp inequality is μ(A) ≥ φ(μ(C)), φ(u) = (δu^κ + 1 − δ)^{1/κ}.

## Verdict (22 December 2026, 06:57 PT): VERIFIED — partial result for N105

| Statement | Hostile audit A (final 06:56 PT) | Blind reconstruction A, level 1 (final 06:57 PT; first version with the same proofs 06:50 PT) |
|---|---|---|
| Theorem 1(a): for every κ-concave probability measure μ (κ ≤ 1) and every Borel set C, μ(C) > 0, a map T with T_#μ_C = μ and a 1-Lipschitz u with \|x−T(x)\| = u(x)−u(T(x)); optimal for \|x−y\| if the first moment is finite | VALID | VALID, own complete proof |
| Theorem 1(b): for this T, (I_T) implies the sharp inequality, for all δ and A | VALID | VALID, own complete proof, given two facts (below) |
| Corollary 2: inequality (1.5) in every dimension from this one map | VALID | VALID |
| Proposition 3: u is unique on K up to a constant, T is unique among the maps that are monotone on almost every ray; no moment condition | VALID | VALID, own proof; n ≥ 2 is not used |
| Theorem 4: a second plan with (b), by bisection only | VALID WITH FIXES (F1) | not among its statements: **one check only** |
| "In the literal sense the answer is yes in every dimension" | accepted only together with the sentence on localization (F2) | not its task |

*The two facts used without proof by the blind reader:* Borell's description of κ-concave measures (Borell 1975, refereed), and the theorem in dimension one of this project (`targets/dilation-transport/AUDIT.md`; paper `dilation-transport`, Theorem 1.2, for Borel source sets at the end of its Section 8.2). The hostile audit checked the passage to Borel sets and the "almost every x" version again.

**The two proofs are different in three places.**
- *Potential without a first moment.* Constructor: limit of the dual potentials for the restrictions of μ to large balls. Blind reader: cyclically monotone limit of optimal matchings of random samples, and Rockafellar's formula.
- *Needles.* Constructor: Theorem 1.4 and Lemma 4.2 of Klartag's memoir for Lebesgue measure on K, then multiplication by the density (Hölder). Blind reader: an own proof that Lebesgue measure on an open convex set disintegrates along the rays of every 1-Lipschitz function, with a density on almost every ray that is a product of n−1 positive affine functions. So the result does not depend on the memoir.
- *Uniqueness.* Constructor: truncation of u₂−u₁. Blind reader: u₁−u₂ has the same distribution under μ_C and μ.

**Disclosure of the blind reader.** At 06:10 PT, in another task, a search over the whole repository printed three lines of `targets/dilation-transport/blind_reconstruction_B.md`: for smooth positive densities with a finite first moment the inequality follows from Klartag's needle theorem and the one-dimensional theorem on each needle; truncation and smoothing for the rest. The reader did not open that file and did not open the hints. The idea of needles is also visible in the statements themselves (transport rays). The proofs use neither smoothing nor truncation of the measure. Counted as level 1.

**Independence and third reading.** The audit was final before the auditor opened the reconstruction. The recorder is the same reader as the auditor. While recording (07:10 PT) this reader read the proofs of the reconstruction (Sections 1–7) line by line and found no gap.

## Files
| File | md5 | State |
|---|---|---|
| `constructor_A.md` | `377fdf10edaee5789807c2131ec7dffb` | the version that was checked (06:40 PT) |
| `constructor_A.md` | `93858585d6806cc064033bfc2f996a45` | now: the same text and the section "Errata after the audit" |
| `blind_statements_A.md` | `7272e00ea7bd15df905431802081a08e` | statements given to the blind reader |
| `blind_hints_A.md` | `c007cd0a4d007b4f11937a19d8542125` | not opened by the blind reader |
| `audit_hostile_A.md` | `b0bbd44ef2a5d03a5266f18d5b3effd1` | final, 06:56 PT |
| `blind_reconstruction_A.md` | `c136cf442331d080bb7ec9bf4e51cff7` | final, 06:57 PT |
| `SKETCH.md` | `c0861bd28143c80e992ed665b9d44a73` | |

Programs: `code_audit_A/`, `code_blind_A/` (evidence only; no proof depends on them).

## Fixes (hostile audit, Section 3)
All minor, no argument changes; applied as errata at the end of `constructor_A.md`.
- **F1** (Theorem 4 only): the set that defines the map must be restricted to a Borel set of good points x, so that it is a graph.
- **F2** (interpretation): "literal sense" only together with the sentence that for n ≥ 2 the proof is a localization argument. Used on the sheet and in the index.
- **F3** (credit): Klartag states the sharp inequality on manifolds himself (memoir, Section 5.3, inequality (2)). While recording it was found that the passage is only in the published memoir (2017), not in arXiv:1408.6322v1; the sheet says so.

The blind reader asked for no correction.

## Status: partial
In the literal sense the question has a positive answer in every dimension: for every C there is one canonical plan (the increasing map for n = 1, Monge's map for n ≥ 2) such that the density of A on the initial pieces of its segments gives (1.5). It is not counted as a solution, for these reasons:
1. for n ≥ 2 the proof decomposes μ into the transport rays, which are Klartag's needles, and the source contrasts transference plans with localization;
2. the inequality was stated with these needles before (Klartag 2017, Tsuji 2021);
3. for C ⊂ A_δ condition (I_T) holds for every map T, so for (1.5) the plan contributes only the decomposition into rays.

Three further readers gave an opinion on the status word (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`, as of 07:10 PT): all three say "partial"; for reader 1 it is a close call. If the word is ever changed, the only acceptable form is "solved in the literal sense" with the sentence on localization next to it.

## Known and new
- *Known.* (1.5): Nazarov–Sodin–Volberg (κ = 0), Bobkov–Nazarov, Fradelizi. (1.5) from needles built by L¹ transport: Klartag 2017, Section 5.3; Tsuji 2021 (needles that fix the proportion of the dilated set; rearrangement in dimension one, Remark 4.2). Transport rays and optimal maps that are monotone on rays: Evans–Gangbo, Trudinger–Wang, Caffarelli–Feldman–McCann, Ambrosio, Feldman–McCann. Uniqueness of the monotone optimal map for densities with compact support: Feldman–McCann 2002, Theorem 1.2. Uniqueness of the potential with a finite first moment: Klartag, Corollary 4.7. Bisection: Payne–Weinberger, Gromov–Milman, Lovász–Simonovits, Kannan–Lovász–Simonovits.
- *New as far as we can tell* (searches of both readers, 22 December 2026). The information on the initial pieces of the segments of one plan is sufficient in every dimension, for every Borel set C and every κ ≤ 1. The new ingredient is the theorem in dimension one of this project; the step from dimension one to n is standard. Theorem 1(a) and Proposition 3 without a moment condition are small additions.

## What stays open
1. For n ≥ 2: a proof of (1.5) by a transference plan that does not decompose the measure into needles (Problem 11.1(b) of `paper/dilation-transport`), or a theorem that excludes it.
2. For n ≥ 2: whether the Knothe map or the Brenier map suffices if one also uses the density of A on other segments through the points of C (Problem 11.1(a) there).

## Recorded
Sheet N105: Theorem 1, the uniqueness, and the new head line; the former item (d) is replaced by Theorem 1. **Not on the sheet:** Theorem 4 (one check only). Outdated in the paper, not changed: `paper/dilation-transport/main.tex`, lines 163, 865, 867 (the restriction to smooth densities with a finite first moment) and 1232 (Problem 11.1: in the literal sense answered; its part (b) stays open).

**Note (22 December 2026, 22:13 PT).** The remark "outdated in the paper, not changed" is settled: `paper/dilation-transport`, version 4 (final, 22 December 2026, 07:55 PT), contains the results of this target as Theorem 1.7, Corollary 1.8 and Proposition 11.5 and asks again for a proof without needles. The problem numbers above belong to version 3.

**Note, 31 December 2026, 05:27 PT: N105 is partial again** (from 29 December, 19:09 PT, to 31 December: solved as printed). Two new readers applied the stricter rule of 30 December: `catalog/recheck/strict_1231_3.md`, `strict_1231_8.md`. For n ≥ 2 the proof is a localization argument, the method that the source uses “instead” of transference plans, and no theorem has removed this objection. No theorem and no verdict of this file changed. Open: a proof for n ≥ 2 that does not split μ into measures on segments.
