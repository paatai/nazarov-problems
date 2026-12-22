Curated by Paata Ivanisvili

# Hostile audit C of Theorem D3 (dimension three, arbitrary coefficients)

Tuesday 22 December 2026, Pacific time. Start 01:51 PT. FIRST VERSION 02:50 PT.
**Object:** `blind_reconstruction_d3_B.md` (final text of 01:47 PT), md5 7311dd90697d40ccb2e10da9361a91d1. Statements: `blind_statements_d3.md`, md5 64910e28f60fc068b04df9f66317703d.
**Black boxes compared:** [cA] = `constructor_A.md`, md5 64e3bca4ab34981274157ca206710435; [cB] = `constructor_B.md`, md5 851b966a31bcd945070a8ca50bdad3d6.
The auditor has not worked on this target before. Not opened: `blind_reconstruction_A.md`, `blind_reconstruction_d3_A.md`, all other `audit_*` files, `AUDIT.md`, `sph_d3_notes.md`, `blind_hints_d3.md`. Code and outputs: `code_audit_d3_C/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| (a) Sph(p,3) for 1 ≤ p < 4/3, arbitrary h | **VALID** |
| (b) weak type endpoint for the cone multiplier in ℝ⁴, 1 < p < 4/3 | **VALID** (from (a) and [HNS2, Cor. 1.3]) |
| (c) endpoint local smoothing in ℝ³, 4 < q < ∞ | **VALID** |
| (d) the same for p < 3/2, q > 3, given (LS)₃ and (RS)₃ | **VALID** (the implication; the two estimates themselves were not examined) |
| Discrete inequality (Theorem 7.2), both smoothings, with the gain for dense sets | **VALID** |
| Section 2: for d = 3 the L² estimate [cB, Prop. 7.1] is false for general sets | **VALID** |
| (a) fails for p ≥ 3/2 | **VALID** |

I found no gap. Every line of Sections 2–8 was recomputed.
