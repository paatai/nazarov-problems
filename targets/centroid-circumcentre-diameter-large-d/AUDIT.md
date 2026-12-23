Curated by Paata Ivanisvili
# AUDIT — target `centroid-circumcentre-diameter-large-d` (N121; 22 December 2026, PT)

## Files
| File | md5 | Remark |
|---|---|---|
| `constructor_A.md` (constructor bc-697ba599, 11:01 PT) | 59a160c3a7c3ccd8f685eb73a110808e | audited version e85b252ea6b14bf968e639c4a0e2d6ce; only "Errata after the audit" was added |
| `corrections_A.md` (same constructor, 11:04 PT) | e50bbdc10f796aa8801b41cc861f97d2 | six corrections and additions to remarks; no statement and no step of a proof changes |
| `blind_statements_A.md` | b0eb9cf61876993c471bcfdc33324f88 | statements for the blind reader |
| `audit_hostile_A.md` (bc-3c41b338) | a0e0e3c8964de8adfc8081bd69ddf912 | final 11:19 PT |
| `blind_reconstruction_A.md` (bc-01706c60) | 1542e319899489985a6054e36ce3add1 | level 1, final 11:21 PT; the hints were not used |

## Verdict (12:32 PT): VERIFIED, a further partial answer to N121
Let G_d = sup|g−o|/diam K over all convex bodies K ⊂ ℝ^d (Δ_d on the sheet and in `../centroid-circumcentre-3`).
1. **Theorem 1 (a).** G_d > √((k−1)/(2(k+1)))·(d−k+1)/(d−k+2) for 2 ≤ k ≤ d−1. Hence G_d > (1/√2)(d−1)/(d+3) for d ≥ 3, and G_d > (d−2)/(2(d−1)) > c_d/2 for every d ≥ 5.
2. **Theorem 1 (b).** |g−o| ≤ (1/√2)(1−4/d+C·d^{−3/2})·diam K for every d ≥ 2 and every K, with an absolute constant C that is not given. So G_d = (1/√2)(1−4/d)+O(d^{−3/2}).
3. **Theorem 2.** If |g−o| ≥ (1/√2)(1−(4+o(1))/d)·diam K_d, then diam K_d = √2(1+(1+o(1))/d)·R, and every set of contact points with o in its convex hull has at least (½−o(1))d elements.

* **Hostile audit (11:19 PT): VALID**, all claims; no mathematical fix. F1 (required) concerns only the proof sketch in Section 9: contact points with ⟨g,p_j⟩ > d^{−1/2} must be left out. In the errata; the sheet says it.
* **Blind reconstruction, level 1 (11:21 PT): VALID**, all claims, no correction, complete own proofs. The bodies for (a) are nearly the same. For (b) the same lemma on the contact points (no eigenvalue of Σλ_jp_j⊗p_j exceeds ½D²−1, R = 1), but other test functions, with a free parameter a; Theorem 2 follows from the inequality 4√a−½a²T ≤ d(1−|g|)+O(d^{−1/2}), T = d(½D²−1), near a = 1. *Disclosure of the reader:* it had seen some lines of status reports on N121 on the same day, with nothing about large dimension or a method.
* **Third reader (the recorder).** I read the constructor's text, and the blind reconstruction line by line (Lemmas 1–3, all estimates in the proof of Proposition 4, Sections 4 and 5, all numbers in the proof of (a)): no error found. The lower bounds were also checked with an own program (c_d < (d−2)/(d−1) in ball arithmetic for 5 ≤ d ≤ 400).

No proof depends on a computation.

## Relation to earlier results
Proposition 4 (ii), (iii) of `../centroid-circumcentre-3/constructor_A.md` (G_d → 1/√2; G_d > c_d/2 for d ≥ 5) is contained in Theorem 1. For single dimensions the bounds there are better than (a), for example G_5 > 0.3905.

## Known and new
Known: Jung's theorem; the planar case (Eggleston 1969: G_2 = c_2/2); Brunn–Minkowski, Grünbaum. New as far as we can tell: Theorem 1 (b), the rate in (a), Theorem 2. Searches: constructor 10:56 PT, auditor 11:13–11:15 PT, blind reader 11:15–11:20 PT; for d ≥ 3 nothing on this pair and the diameter.

## The sheet
Theorem 1 is Theorem B (c), Theorem 2 is Theorem B (d). The sheet describes the ideas of the proofs; the complete proofs are here.

## Open
The value of G_d for every fixed d ≥ 3. The best error term in (b). (Note of 14:45 PT: d = 3 is settled, G_3 = c_3/2; see `../centroid-circumcentre-diameter/AUDIT.md`.)

## Recorded
Sheet N121 (stays partial), the index entry, `catalog/openness/D_convex.md` (last line of P139-Q3), log and progress entries, at 12:32 PT.
