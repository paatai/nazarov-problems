Curated by Paata Ivanisvili

# AUDIT — target `lattice-lebesgue-general-2` (N223; n = 2; 22 December 2026, PT)

**Question.** Nazarov's conjecture (E. R. Liflyand, Online J. Anal. Comb. 1 (2006), #5, Section 4.2): L_N(W) ≥ c(W) ln^nN for every bounded W ⊂ ℝ^n that contains a ball. (N) means: ‖ℤ²∩(NW+z)‖ ≥ c ln²N for all real N ≥ N₀ and all z ∈ ℝ².

## Verdict on part 1 (`constructor_A.md`; 22 December 2026, 08:45 PT): VERIFIED — partial result, stronger than before
- **Lemma E, Theorem X.** A lattice half-plane of slope α has an integral ≥ 0.035 over the frequency box {‖t₁‖ ≍ 2^{−a}, ‖t₂‖ ≍ 2^{−d}} if ⅚ ≤ |α|2^{a−d} ≤ 6/5. So the multiscale localization for corners extends to straight edges of the matching slope, with stability in weighted density.
- **Theorem Y.** (N) holds as soon as, near one point p₀, W agrees with (a) one side of a C² arc with non-zero curvature and a horizontal tangent at p₀, or (b) a corner with sides parallel to the axes, up to wrong lattice points of small density in thin bands along the arc, or in rectangles at the corner, at all small scales. Other rational directions are allowed. Elsewhere W is arbitrary. Constants: 10^{−3} in (a), every c < π^{−2} in (b).
- **Exponentially thin cusps.** A disc with cusps of width te^{−1/t}, inwards and outwards, at a dense set of points and at all scales, has ‖ℤ²∩(NW+z)‖ ≥ cK^{−1/2}N^{1/2}(ln N)^{−3/2} for large N, under (C1) (number of the cusps) and (C2) (near one point they are not longer than their distance from it).

N223 stays **partial**, literature status STILL OPEN: general bounded W, also bounded open sets.

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` | 8b3ed4a9abb4dc1fe786b1c478387e7a (audited), 2a1747dd81cef2799d3fb966f92c8a86 (now) | since the audit only the last section, "Errata after the audit", was added |
| `audit_hostile_A.md` | 5211baba28d4534f7a56a453347b471b | hostile audit |
| `blind_statements_A.md` | 8afddfc8be82f6aba1dd889fe9c0de26 | statements given to the reconstruction |
| `blind_reconstruction_A.md` | cae22b2aeb7e5af2f3d7ccf2fd9e14a3 | blind reconstruction, level 1; the hints (`blind_hints_A.md`) were not opened |

`code_A/`, `code_audit_A/`, `code_blind_A/`: numerical tests; no proof uses them.

## Checks
- **Hostile audit A** (07:24–07:42 PT). All statements VALID, no gap; four fixes of wording, scope and credit.
- **Blind reconstruction A** (level 1; complete proofs 07:53, final 08:12 PT). All statements VALID, own proofs, no correction. New: the short proof of (b) with the constant π^{−2} (8.1) and the power growth for the disc with cusps (8.2).
- **Third reading** (08:37–08:45 PT) by the recorder, who is the author of the hostile audit and opened the reconstruction after his own verdict was final. Read line by line, Section 8 included (8.4 is a sketch); correct. Own tests of the inequality in 8.1 for 40 random sets, and of the norms of the disc with up to 982 cusps for N ≤ 1024 (between 2.1√N and 2.4√N).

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

## Fixes
F1–F4 of the audit are listed as errata at the end of `constructor_A.md` and respected on the sheet, together with the improvements of the reconstruction.

## Known and new
- **New as far as we can tell:** Lemma E, Theorem X for edges, Theorem Y(a), the application to cusps.
- **Known in substance:** Theorem Y(b), which is a geometric form of item (ix)(c) of the sheet. The method for the disc with cusps is the classical one for curved boundaries (Liflyand 2006, Theorem 1.3; Liflyand, Ramm, Zaslavsky 1996). The inequality in 8.1 is Hardy's test function in each variable.
- Without wrong points Theorem Y gives nothing new: power growth is known near a clean arc, and a clean corner is an exposed point (item (iii)). What it adds is stability: item (iv) allows N^{2−ε} wrong points, here their density only has to tend to 0.
- Searches of 22 December 2026 by three readers: arXiv, Crossref, web. New reference on the sheet: E. Liflyand, A. Podkorytov, *Growth of Lebesgue constants*, Trans. A. Razmadze Math. Inst. 180 (2026), 167–174 (opened; it does not mention the conjecture).

## Not part of this record
- **Theorem S** (`audit_hostile_A.md`, Section 5): exponentially thin cusps on a ball in every dimension, at most Kh^{−A} of them of length ≥ h, without (C2). Written by the auditor; it needs a second reader. It is not on the sheet.
- **Part 2:** `constructor_A2.md`, `READY_A2.txt`, `blind_*_A2.md` (sets of positive measure, typical translates, the continuous transform). Not checked yet.

## Open
The conjecture for general bounded W, already for n = 2. A planar counterexample must have wrong points of positive density at arbitrarily small scales along every arc as in (a) and at every corner as in (b). Families of exponentially thin cusps without (C1), (C2) are not settled by this record.

## Outdated statements (not changed)
`paper/lattice-lebesgue/main.tex`, l. 205 (Section "What remains open", item 1: "The model case is a domain with exponentially thin cusps … at all places and at all scales"), and `targets/quasiperiodic-halos/AUDIT.md`, l. 88 (the same sentence): settled for a disc under (C1), (C2).

## Recorded
22 December 2026, 08:45 PT: sheet N223 (items (x), (xi)), index entry `/tmp/coord/yaml/N223.yaml` (with the field `papers`), `/tmp/coord/log/N223.md`, `/tmp/coord/progress/N223.md`, `catalog/openness/ATT_attributed.md` (one line).
