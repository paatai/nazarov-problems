Curated by Paata Ivanisvili

# Paper audit 2: `paper/busemann-petty-high-dimensions` (draft 2, 22 December 2026)

- Audited file: `main.tex`, md5 3a29b9c0edab567d86f652893188bf0f (823 lines, 16 pages), the same at the start (13:36 PT) and at the end.
- Fixes: `code_audit2/fixes.diff`, md5 71bf3496ff55ef8f8cd480bb44cc7414 (`patch -p1` in the paper folder; the patched file compiles in three runs without warnings, 16 pages).
- *Independence.* `audit1.md` and `code_audit1/` were not opened. I read `STATUS.md` and the `AUDIT.md` of the target. Disclosure: I am the author of blind reconstruction B of the target, from which the proof of Proposition 3.1 and parts of Section 4.2 are taken. All other proofs were new to me in this form.

## Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10

All four theorems are proved. I derived every numbered formula again. No step of a proof has to be changed; the ten fixes concern one wrong sentence in the abstract, the outline of the proofs, wording and one bibliographic entry.

## 1. Statements and proofs

| Statement | Result of the line-by-line check |
|---|---|
| (2.1)–(2.3), Lemmas 2.1–2.3 | correct. The numerator in the display before (2.3) was expanded: the difference is (n−6)k²+n((n−6)k−2) |
| Proposition 3.1 | correct, also for bodies with one or two large singular values (case s₁² > V/2) |
| Lemma 3.2 | correct; the constants depend only on (ii) |
| Lemma 4.1 | correct; −𝓛H, the coefficients b_j and the boundary terms derived again; (4.3) checked numerically for n = 8, 11, 30, 100 and k ≤ 10 with a different formula for γ_{k,j} |
| Lemmas 4.2, 4.3 | correct (powers of j: 5/2, then 9/2, then (1−t²)^(−11/2)) |
| Lemma 4.4, Proposition 4.5 | correct; the mean of \|X\|⁻³P_kl vanishes by (i), n ≥ 5 is enough for W^{1,2} |
| Lemma 5.1, both forms | correct |
| Proposition 5.2 (new form, no additive error) | **complete and correct**. The absorption needs only Λ^{3/4}n^{−1/4} → 0 |
| Theorem 3 | correct |
| Remark 5.3(a) | the lower bound N(r) ≥ cn⁻² for the cube: **complete and correct**. The number 0.54 (formal) was found again by hand: n(n+4)·‖ψ₄‖² with ‖ψ₄‖² ≈ μ₄²‖r₄‖² ≈ 0.54n⁻³; degree 6 contributes only O(n⁻³) |
| Remark 5.3(b), exponent ε < 1/3 | **correct**. The conditions are: Proposition 5.2, 3ε/4 < 1/4; (5.6), 2ε < 1; the factor in Theorem 4 (with n^{3ε} for the logarithms), 3ε < 1 |
| Lemma 6.1, Proposition 6.2, Theorem 1 | correct |
| Lemma 7.1 | **complete and correct**: median argument, the bound for \|∇F\|, the passage to general bodies (the constants are uniform because the covariance matrices converge), and (b) |
| Proposition 7.2, Step 1 | **complete and correct**. (7.4) was derived in all four cases (near/far in x and y); in the case near/near the discrete product rule gives the four terms of the text, and ⟨v_s,w_t⟩ is a convex combination of the four scalar products. E(ζ²ζ′²) = τ⁴ by independence. Powers of n: n^{−1}·n^{ℓ−m}, n^{−3/2}·n^{ℓ−m+1/2}, n^{−2}·n^{ℓ−m+1}, all equal to n^{ℓ−m−1} |
| Proposition 7.2, Step 2 | **complete and correct**, including the part \|X−X′\| > 1 (for X by Lemma 4.4, for X′ by Lemma 6.1) |
| Theorem 4, (1.3), Theorem 2 | correct. In Section 7.3, θ ≤ 1 is needed for Lemma 7.1; it follows from θ log n < c₀ for large n (fix 8) |
| Remark 7.3(b) | correct |
| Remark 7.3(c) | **correct**: D(IK) ≈ n(n+4)·9(n+1)^{−2}ε²‖Q‖² and D(K,(IK)°) ≈ (3n(n+3)/2)·((n+4)/(n+1))²ε²‖Q‖², quotient 6/((n+3)(n+4)). Numerically for n = 3, 4, 5, 8 (`check_quotient.py`) |
| Proposition 8.1 with its last two sentences, the remark on n = 2 and on the hexagon | **complete and correct** |

Bold: statements that `STATUS.md` marks as checked once or not at all.

## 2. Issues (all MINOR; exact replacements in `fixes.diff`)

1. *Abstract:* "the volume product of an intersection body is always almost maximal" is false as it stands. In the usual sense intersection bodies belong to star bodies. The cross-polytope is a limit of such bodies, and its volume product is exponentially smaller than κ_n². Theorem 3 is about convex K. New: "of the intersection body of a convex body".
2. *Section 1.3:* "new as far as we know" → "as far as we can tell" (house style).
3. *Section 1.4:* the position is not "close to the isotropic position"; its covariance matrix is comparable to the identity.
4. *Section 1.4:* the moments of ⟨u,v⟩ *are* not moments of a log-concave vector; they are bounded by such moments (Lemma 3.2(c)).
5. *Section 1.4:* the contribution of the high degrees to b is not "very small" compared with the bound for 𝓔; it is at most Cn⁻².
6. *Section 1.4, Problem 5:* "δ ≤ Cn𝓔" omits the same contribution; it has the same bound Cn⁻²δ.
7. *Section 1.5:* for small n Theorem 3 says nothing, so (1.1) is open for all bodies that are not close to an ellipsoid, not only for those with almost maximal volume product.
8. *Section 7.3:* say that θ ≤ 1 for large n.
9. *Section 8:* Lemma 2.3 is used for n ≥ 3, but Section 2.1 assumes that n is large outside Section 8. The lemma holds in every dimension; say so.
10. *[Reu26]:* the paper has appeared: Trans. Amer. Math. Soc. 379 (2026), no. 5, 3043–3061 (zbMATH).

## 3. Citations

- *Opened at the source:* Busemann–Petty 1956, pp. 91, 92 (both quotations are exact; the planar case of Problem 8 is stated there without proof); Klartag 2023 (Theorem 1.2, (1.1), (1.4)); Carbery–Wright (Theorem 8, exponents as used in (CW)); Lovász–Vempala (Theorem 5.14(e)); Alfonseca–Nazarov–Ryabogin–Yaskin 2021 (Sections 1, 2: theorem, invariance, meaning of (P8)); Milman–Shabelman–Yehudayoff (Section 9.2: the quotation is exact); Alfonseca–Kim (Theorem 2, Remark 3); Balestro–Martini–Shonoda (Theorem 6.2); Ivaki (Section 1); Fish–Nazarov–Ryabogin–Zvavitch (abstract, Section 1); Eldan–Klartag (use of Brenier's map and of a Poincaré inequality).
- *Abstracts:* the three preprints of Remark 5.3(b), Lin–Xiong, Lin–Tang.
- *Bibliographic data:* checked with Crossref, DataCite, zbMATH and arXiv. All correct except [Reu26]. Lutwak 1993 was not found there; its data agree with the bibliography of Milman–Shabelman–Yehudayoff.
- *Not opened:* Lutwak 1986, 1988, 1993, Hensley, Fradelizi, Borell, Busemann 1949, Caffarelli, Figalli–Maggi–Pratelli, Liu–Xiong–Yang, Day, Petty, Schneider.
- *Companion papers:* the statements quoted from [Iv1] (Conjecture S), [Iv2] (Theorems 1, 2, Section 6) and [Iv3] (Theorems 1 and 3) are there, and the titles agree.
- *Search* (arXiv interface, 13:46 PT): no earlier result on Problem 5 or 8 for general bodies in high dimensions, nothing like Theorems 3 and 4. A short search.

## 4. Claims and style

The abstract and the introduction claim nothing beyond the theorems, apart from no. 1. The open cases are stated correctly (abstract, Section 1.5). The logarithmic factor (log n)³ of Theorem 4 differs from the sheet, which has (log n)⁵; the paper has a complete proof. Author line, metadata and the sentence in the Acknowledgments are as prescribed. No jargon, no overfull lines.
