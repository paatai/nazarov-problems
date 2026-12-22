Curated by Paata Ivanisvili

# AUDIT — target `lattice-lebesgue-general-2` (N223; 22 December 2026, PT)

**Question.** Nazarov's conjecture (E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2): L_N(W) ≥ c(W) ln^nN for every bounded W ⊂ ℝ^n that contains a ball. (N) means: ‖ℤ^n∩(NW+b)‖ ≥ c ln^nN for all real N ≥ N₀ and all b ∈ ℝ^n. Part 1 is about n = 2, part 3 is about every n. *Typical translates satisfy the bound f(N)*: the measure of the b ∈ [0,1)^n with ‖ℤ^n∩(NW+b)‖ < f(N) tends to 0 as N → ∞.

## Verdict on part 1 (`constructor_A.md`; 22 December 2026, 08:45 PT): VERIFIED — partial result, stronger than before
- **Lemma E, Theorem X.** A lattice half-plane of slope α has an integral ≥ 0.035 over the frequency box {‖t₁‖ ≍ 2^{−a}, ‖t₂‖ ≍ 2^{−d}} if ⅚ ≤ |α|2^{a−d} ≤ 6/5. So the multiscale localization for corners extends to straight edges of the matching slope, with stability in weighted density.
- **Theorem Y.** (N) holds as soon as, near one point p₀, W agrees with (a) one side of a C² arc with non-zero curvature and a horizontal tangent at p₀, or (b) a corner with sides parallel to the axes, up to wrong lattice points of small density in thin bands along the arc, or in rectangles at the corner, at all small scales. Other rational directions are allowed. Elsewhere W is arbitrary. Constants: 10^{−3} in (a), every c < π^{−2} in (b).
- **Exponentially thin cusps.** A disc with cusps of width te^{−1/t}, inwards and outwards, at a dense set of points and at all scales, has ‖ℤ²∩(NW+z)‖ ≥ cK^{−1/2}N^{1/2}(ln N)^{−3/2} for large N, under (C1) (number of the cusps) and (C2) (near one point they are not longer than their distance from it).

## Verdict on part 3 (`constructor_B.md`; 11:46 PT): VERIFIED — partial result
Let W ⊂ ℝ^n be bounded, |W| > 0, and let the upper Minkowski dimension of ∂W be less than n, that is, |(∂W)_η| ≤ Cη^γ for 0 < η ≤ 1 with some γ > 0.
- **B1 (transfer).** If T ∈ GL_n(ℝ), κ < γ/(n+γ), and typical translates of TW satisfy the bound f(N), then ‖ℤ^n∩(NW+b)‖ ≥ f(N^κ) for all b and all large real N. So for these sets typical translates decide (N), and (N) is invariant under linear maps.
- **B2.** For n ≥ 2, inf_b‖ℤ^n∩(NW+b)‖/ln N → ∞.
- **B3.** For n = 2: if in one direction, rational or not, the sections of positive length without an interval of length δ (up to null sets) have measure at most C exp(−c(ln 1/δ)^a), 0 < a ≤ 1, then the norms are ≥ c′(ln N)^{1+a} for all b; a = 1 gives (N).
- **B7.** For n = 2: (N) holds if for one ν ∈ S¹ the set of the t ∈ (0,h) for which the section at the distance t from the supporting line contains no segment of length δ has measure O(δ^{γ′}); for example, if these sections contain segments of length ct^A. W need not be open or connected.
- **B5, B6.** Quasi-periodic sets {k : ((k−b)/N, k·θ₁+τ₁, …, k·θ_d+τ_d) ∈ 𝒰} with d Diophantine frequencies and a window 𝒰 whose boundary has dimension less than n+d: the bound c ln^nN, uniformly in b and τ, if the slices of 𝒰 satisfy (N) for a set of positive outer measure, for example for semialgebraic 𝒰 with interior points; and growth faster than ln N always (n ≥ 2, |𝒰| > 0).

N223 stays **partial**, literature status STILL OPEN: general bounded W, also bounded open sets.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 8b3ed4a9abb4dc1fe786b1c478387e7a (audited), 2a1747dd81cef2799d3fb966f92c8a86 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 5211baba28d4534f7a56a453347b471b | hostile audit |
| `blind_statements_A.md` | 8afddfc8be82f6aba1dd889fe9c0de26 | statements given to the reconstruction |
| `blind_reconstruction_A.md` | cae22b2aeb7e5af2f3d7ccf2fd9e14a3 | blind reconstruction, level 1; the hints (`blind_hints_A.md`) were not opened |
| `constructor_B.md` | a3f5df876c4e772825d642c6ba7633c4 (audited), 2269222da0fbeaae9929c3cc67b66e37 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_B.md` | 58730c66d7e90e5eeadd57e367ea9388 | hostile audit of part 3 |
| `blind_statements_B.md` | 62883e23852b6e668631248ab83a59eb | statements given to the reconstruction |
| `blind_reconstruction_B.md` | 35c692008ec4dfe097197c7bc2e2f649 | blind reconstruction, level 1; the hints (`blind_hints_B.md`) were not opened |
| `PAPER_FIXES_B.md` | 8c0f504b4f42eba70133af35c820252f | corrections for `paper_addition_B.diff` |

`code_A/`, `code_audit_A/`, `code_audit_B/`, `code_blind_A/`, `code_blind_B/`: numerical tests; no proof uses them.

## Checks
- **Hostile audit A** (07:24–07:42 PT). All statements VALID, no gap; four fixes of wording, scope and credit.
- **Blind reconstruction A** (level 1; complete proofs 07:53, final 08:12 PT). All statements VALID, own proofs, no correction. New: the short proof of (b) with the constant π^{−2} (8.1) and the power growth for the disc with cusps (8.2).
- **Third reading** (08:37–08:45 PT) by the recorder, who is the author of the hostile audit and opened the reconstruction after his own verdict was final. Read line by line, Section 8 included (8.4 is a sketch); correct. Own tests of the inequality in 8.1 for 40 random sets, and of the norms of the disc with up to 982 cusps for N ≤ 1024 (between 2.1√N and 2.4√N).
- **Hostile audit B** (10:10–10:55 PT; verdicts saved 10:48 PT). All statements VALID, no gap; seven fixes of wording, scope and credit.
- **Blind reconstruction B** (level 1; proofs written down 10:21, final 10:30 PT). All statements VALID, own proofs, no correction; B4 with the conclusion of Theorem Y′ as a black box. The proofs of B1 and B5 are shorter: λ = N^κ exactly, and in B5 an average over the slices instead of one fixed slice. The sheet follows them.
- **Third reading of part 3** (10:50–11:05 PT) by the recorder, who is the author of the hostile audits and opened the reconstructions after his own verdicts were saved. Read line by line; correct.

Part 1:

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| Lemma E, Theorem X | VALID | VALID (constants 0.048 and 0.0486) | in the outline of (x)(a) |
| Theorem Y(a) | VALID | VALID | (x)(a), outline |
| Theorem Y(b), constant 10^{−3} | VALID | VALID | contained in (x)(b) |
| Theorem Y(b), every constant below π^{−2} | third reading: VALID | proved, 8.1 | (x)(b), with proof |
| Corollary Z, disc, with ln²N | VALID | VALID | contained in (xi) |
| the same disc, growth N^{1/2}(ln N)^{−3/2} | third reading: VALID | proved, 8.2 | (xi), outline |
| Corollary Z, corner version | VALID | VALID | (xi), last sentence |
| Wider cusps, for example of width t(ln 1/t)^{−1−ν} | third reading: VALID | proved, 8.3 | no: at a tip near which there is no other cusp, item (iii) of the sheet applies to such wide cusps, for W or for its complement |

Part 3:

| Statement | Hostile audit | Blind reconstruction | On the sheet |
|---|---|---|---|
| B1 | VALID | VALID (f need not be monotone) | (xii)(a), with proof |
| B2 | VALID | VALID | (xii)(b), with proof |
| B3 | VALID | VALID | (xii)(c), with proof |
| B4 | VALID, given Y′ | VALID, given Y′ | no: Theorem Y′ belongs to part 2 |
| B5(a), (b) | VALID | VALID | (xiii)(a), (b), with proof |
| B6 | VALID | VALID | (xiii)(a), last sentence |
| B7 | VALID, also for sets that are not open | VALID, also for open sets that are not connected | (xii)(d), with proof |

## Fixes
F1–F4 of the audit are listed as errata at the end of `constructor_A.md` and respected on the sheet, together with the improvements of the reconstruction. F1–F7 of audit B are errata at the end of `constructor_B.md`; the sheet respects them.

## Known and new
- **New as far as we can tell:** Lemma E, Theorem X for edges, Theorem Y(a), the application to cusps.
- **Known in substance:** Theorem Y(b), which is a geometric form of item (ix)(c) of the sheet. The method for the disc with cusps is the classical one for curved boundaries (Liflyand 2006, Theorem 1.3; Liflyand, Ramm, Zaslavsky 1996). The inequality in 8.1 is Hardy's test function in each variable.
- Without wrong points Theorem Y gives nothing new: power growth is known near a clean arc, and a clean corner is an exposed point (item (iii)). What it adds is stability: item (iv) allows N^{2−ε} wrong points, here their density only has to tend to 0.
- **Part 3, new as far as we can tell:** B1 and its use of cosets as translates of the same set at a smaller scale; B2 for sets that are not covered by item (vi) of the sheet; B3 and B7 for directions that are not rational; B5 for several frequencies or general windows. *Known:* restriction to cosets and almost periods are standard tools; for ν parallel to a lattice vector the example in B7 is item (ix)(a) of the sheet; item (vi) of the sheet does not need the condition on the boundary.
- New credit on the sheet: L. Brandolini, Colloq. Math. 65 (1993), 51–59, Theorem 2 (order N^{(n−1)/2} for non-convex sets with a smooth boundary; found by a reader of the paper draft, statement read by the recorder).
- Searches of 22 December 2026 by three readers: arXiv, Crossref, web. New reference on the sheet: E. Liflyand, A. Podkorytov, *Growth of Lebesgue constants*, Trans. A. Razmadze Math. Inst. 180 (2026), 167–174 (opened; it does not mention the conjecture).

## Not part of this record
- **Theorem S** (`audit_hostile_A.md`, Section 5): exponentially thin cusps on a ball in every dimension, at most Kh^{−A} of them of length ≥ h, without (C2). Written by the auditor; it needs a second reader. It is not on the sheet.
- **Part 2:** `constructor_A2.md`, `READY_A2.txt`, `blind_*_A2.md` (sets of positive measure, typical translates, the continuous transform), and Theorem B4 of part 3, which uses Theorem Y′ of part 2. The hostile audit `audit_hostile_A2.md` found all statements VALID. The second check is not finished: at 11:45 PT `blind_reconstruction_A2.md` had proofs for all statements except Theorem Y′(a), which was marked as not reconstructed, and no final verdicts. Nothing of this is on the sheet.
- **`audit_hostile_B.md`, Section 5** (one reader so far). *Theorem E:* for sets with a boundary of dimension less than n, (N) is equivalent to ∫_{[−N,N]^n}|1̂_W| ≥ c ln^nN for all large N. *Theorem L:* B7 at every point at which W or its complement is locally exposed. *5.1:* in B3 and B7 the length of the sections may replace the length of the segments in them, and the direction in B3 may depend on δ.
- **`blind_reconstruction_B.md`, Section 8** (written by the reader; read by the recorder, correct). *8.1:* a criterion for (N) in all dimensions by thin sections in measure, for sets with a regular boundary after one linear map. *8.2:* sets that depend on N. *8.3:* B3 in all dimensions.

## Open
The conjecture for general bounded W, already for n = 2. A planar counterexample must have wrong points of positive density at arbitrarily small scales along every arc as in (a) and at every corner as in (b). If its boundary has dimension less than 2, then the bound fails for typical translates of all its linear images, thin sections are not rare in any direction, and near every supporting line there are sections, at arbitrarily small distances t, without a segment of length t^A, for every A. Also open: the bound c ln²N for typical translates of every bounded W ⊂ ℝ² with |W| > 0. Families of exponentially thin cusps without (C1), (C2) are not settled by this record.

## Outdated statements (not changed)
`paper/lattice-lebesgue/main.tex`, l. 205 (Section "What remains open", item 1: "The model case is a domain with exponentially thin cusps … at all places and at all scales"), and `targets/quasiperiodic-halos/AUDIT.md`, l. 88 (the same sentence): settled for a disc under (C1), (C2).

## Recorded
22 December 2026, 08:45 PT: sheet N223 (items (x), (xi)), index entry `/tmp/coord/yaml/N223.yaml` (with the field `papers`), `/tmp/coord/log/N223.md`, `/tmp/coord/progress/N223.md`, `catalog/openness/ATT_attributed.md` (one line).

22 December 2026, 11:46 PT: part 3 without B4: sheet N223 (items (xii), (xiii)), index entry `/tmp/coord/yaml/N223.yaml` (`our_status`), `/tmp/coord/log/N223.md`, `/tmp/coord/progress/N223.md`, `catalog/openness/ATT_attributed.md` (one line), errata in `constructor_B.md`, `PAPER_FIXES_B.md`.
