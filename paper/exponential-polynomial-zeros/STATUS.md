Curated by Paata Ivanisvili

# STATUS — paper/exponential-polynomial-zeros

**Status: DRAFT 1, waits for two paper audits** (draft 1, before the paper audits). Written 22 December 2026, 05:17–05:52 PT.

- Title: "The number of zeros of an exponential polynomial in a disc". 8 pages, `amsart`.
- Target: `targets/exponential-sum-zeros-2` (problem N125; F. Nazarov, Zap. Nauchn. Sem. POMI 201 (1992), p. 120, Problem 1; F. Nazarov, Algebra i Analiz 5 (1993), Section 4.1).
- Main result: at most (n−1) + CΔr zeros in every disc of radius r (C = 3500), for all n and r; positive answer to Problem 1 for all n and l.

| File | md5 |
|---|---|
| `main.tex` (399 lines) | cc387a94b7eb6a11a18986758c6b3dd8 |
| `main.pdf` (8 pages) | 3d3fedc8d95332e9aba4701b1d8e6711 |
| source: `targets/exponential-sum-zeros-2/constructor_A.md` | 1371f2cb0c2ed142c3adeb8998c2c3e2 |
| source: `targets/exponential-sum-zeros-2/audit_hostile_A.md` (verdict: all claims VALID, no required fixes) | 9913d89cc6c431dc3980d0d811a09b7c |

Compilation: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. No git command that writes was run.

## State of the checks of the result
- Hostile audit A (bc-84cc48b2): VALID, required fixes none. Its optional remarks: R1 (case |z−z_j| = 0 in Corollary 3) is in the proof of Corollary 3; R2 (C ≥ 1) is in Section 1.3; R3 (the thesis of Voorhoeve) does not concern the paper, which does not mention the thesis; R4 (Voorhoeve's bound 2(n−1)+(4/π)Δr) is in Section 1.4.
- Blind reconstruction (bc-de3cc5a6): due 07:15 PT, not yet compared. If it demands a correction, it will be added here.

## Deviations from `constructor_A.md`
1. The proof is the audited one. The estimates of its Steps 1 and 2 for Q₊/Q₋, B₊/ρ^N and Φ are now one general statement (Lemma 2.5, for centred data with |μ_k| ≤ M/2, |z_j| ≤ ρ/2, Mρ ≤ (N+1)/2). The parameters and all constants are the same. Lemma 2.5 was tested numerically with random centred data: 25 cases, the inequality holds in each.
2. Lemma 2.1 is proved with a linear functional Θ; the argument is the same.
3. Remark 3.2 of the report (mean square radii) is left out.

## Statements that the two checks of the result do not cover (complete proofs or exact citations in the text; please check them line by line)
1. Proposition 5(b): for frequencies on a segment of length T at most (n−1) + Tr/π zeros. Elementary proof for arithmetic progressions; the general case is Langer's lemma, cited from Nazarov 1993, Lemma 1.3 (read in the archived English draft). The collinear case is also Corollary 2.4 of `paper/exp-sum-zeros`.
2. The consequences for real frequencies: Problem 1 holds for open discs with every δ ≤ π/2 and fails for δ > π/2.
3. The lower bound (n−1) + Δr/π for the maximal number of zeros when r ≥ π(n−1)/(2Δ), n ≥ 2.
4. C ≥ 1, and Problem 1 fails for δ > 1. This uses Pólya's theorem of 1920 on the number of zeros that belong to a side of the polygon of the conjugate frequencies. The statement was taken from the review in zbMATH (JFM 47.0303.04); the original was not seen.
5. Remark 4.1: Corollary 4(b) implies Theorem 1 with the same constant.
6. Section 1.4: with C = 3500 the bounds of Tijdeman, Waldschmidt and Voorhoeve are numerically better for Δr ≥ n/1500 (elementary comparison, checked).
7. Section 4.1: only the implication "non-vanishing of the matrix integral for |ζ| ≤ ε implies at most n−1 zeros for r ≤ εn" is claimed.

## Points that a referee should check first
1. Lemma 2.5: which sums run over the n frequencies and which over the N zeros; the use of the centring in the linear terms.
2. Step 1: 480 + 240 + 1/15 ≤ 721; the term 240rq/n ≤ q/4; log(4e/60) < −1.708; log 60 − 1/4 > 3.84; 3.84·190 > 721.
3. Lemma 2.1 for multiple roots, and the remainder formula in the proof of Lemma 2.2.
4. The literature of Section 1.4. Read in the originals or in scans: Nazarov 1992 (p. 120), Nazarov 1993 (Lemmas 1.3, 4.2, 4.3, Proposition 4.1), Khovanskii–Yakovenko 1996 (Theorem 2, Lemma 4, Section 3.4), Voorhoeve 1976 (Corollary 2.1, Theorem 3), Brudnyi 2001 (Theorem 1.2, Remark 1.4), Friedland 2026 (Lemma B.1). Read as text extracts: Tijdeman 1971 (Theorem 1, (2.3)) and van der Poorten 1977 (Section 4, p. 28). From `paper/exp-sum-zeros`: Tijdeman (2.2) with s = t large, and Hayman 1973, Theorem 7.
