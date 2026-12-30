Curated by Paata Ivanisvili

# STATUS: paper/sqg-gradient-growth-2 (problem N165)

Status: DRAFT, paper audits pending

"Every power below one for the gradient growth in the critical surface quasi-geostrophic equation". Version 1, 30 December 2026, 02:07 PT, 13 pages, amsart, 18 references. Target: `targets/sqg-gradient-growth-7`. N165 stays partial.

| file | md5 |
|---|---|
| main.tex | cd4db5ad44f9a8dcdf571e31d04621f8 |
| main.pdf | fd5613d414b04ab92bbb6bb94b6712c1 (contains a time stamp) |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no overfull lines (one page 1.5 pt too high).

## Sources
| source | md5 |
|---|---|
| T: proof_A.tex, the audited text | c21b921b956a8ccd98573608d59ad23e |
| H: hostile audit, VALID | 667a802dff37c3af3251fa78c34e812d |
| B: blind reconstruction, PROVED at level 2 (statements of the lemmas known, no proofs) | 5d33788cfbbe77dd8eb5084c2f422c2f |

**The integrator is the author of B.** So B and the integrator count as one reader.

**Numbering.** Section k of T is Section k+1 here (T, Lemma 3.1 = Lemma 4.1, and so on). T, Theorem 1.1 = Theorem 1.2; T, Theorem 7.1 = Theorem 1.1.

## Deviations from T
1. *Lemma 7.1:* new proof of the first inequality, from B (bathtub principle; 𝒢/ρ is even and decreasing in |x₁|). It replaces the comparison of 𝒢 at two points, so issue 5 of H does not arise. **Read by nobody but its author.**
2. *Lemma 7.2:* the constant C₃ of T is 1. T bounds ∂₁u_{*1} from above by C; here it is ≤ γs₁ by the signs on the axes, from B. *Proposition 7.4:* K ≥ 40+12C₀ accordingly. **Read by nobody but its author.**
3. Issues 2, 3, 4, 6 of H (cosmetic) are carried out with his texts: Lemma 5.1 (range of ψ_b), Lemma 4.1 (dominated convergence), Proposition 4.2 (subgradient), Proposition 7.4 (semiconvexity).
4. Issue 1 of H: the paragraph after Theorem 1.2 (the periods depend on κ; no statement on data bounded in C¹(𝕋²)).
5. The comparison theorem of the earlier paper is quoted as Theorem 3 of version 3. T calls it Theorem 1.3, which is wrong.
6. New: introduction, credits (Section 1.2), Remark 8.1 with its short proof.
All other proofs are those of T, word for word.

## Points for the paper auditors
1. Deviations 1 and 2. 2. Lemma 4.1 and Proposition 4.2 (no spectral gap). 3. Lemma 5.1: the use of (5.1) and the kernel on the torus. 4. Lemma 6.1 (scaled 2×2 system). 5. Loss of derivatives and domains in Proposition 6.4. 6. Order of the constants (end of Section 2).
7. References. Opened or checked in a data base today: Cabré–Erneta–Felipe-Navarro (two), Alberti–Ambrosio–Cabré, Chen–Zhang (data only; their content as reported by H). The other data are those of the sheet and of the earlier paper.
