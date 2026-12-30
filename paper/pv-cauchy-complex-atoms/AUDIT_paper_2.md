Curated by Paata Ivanisvili

# Paper audit, auditor 2: paper/pv-cauchy-complex-atoms (N054, commit f2feac670)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 1, cosmetic 2. No fix touches the mathematics. md5 of main.tex read: 998249a16a89df4c82a6355d0af124db (9 pages, commit f2feac670). Finished: 30 December 2026, 00:38 PT.
Not read: the report of the other auditor (n054_AUDIT_paper_atoms_1.md).

## 1. Table of statements

| Statement | Verdict | Remark |
|---|---|---|
| Theorem 1.1(b), residue formula; (a) from (b) (2.1) | VALID | re-derived |
| Remark 1.2 (expansion at an atom) | VALID | the last step (the term (w−z)(𝒞ν′)² tends to 0 in measure) is not written; clear |
| Lemma 2.1 (compactness) | VALID | checked: tail ∫_{|u|>R′}|u|^{−2} ≤ 2M/R′, constants c_k(R′) bounded, diagonal argument |
| Theorem 1.1(c), Steps 1, 2, 4 | VALID | r_A exists and T_{r_A} = A; gradient of s; mean value of 1/(y−u); C_rν(x) → 0 |
| Theorem 1.1(c), Step 3 | VALID | a(r) = |G∩B(x,r)|/(πr²) with the fixed set G = {Re(𝒞ν/q) > 0}, so it is continuous in r (I first doubted this and checked it separately); limit points 0, 1; choice of ϱ_k; c₀ = 0 |
| Remark 2.2 | VALID | Besicovitch–Moore–Preiss for the restriction to the set |
| Theorem 1.1(b) (2.4) | VALID | uses Theorem 1.6 (see below) |
| Theorem 1.3(a) (3.1) | VALID | re-derived: d_{k+1} ≤ 2^{−n_{k+1}}d_k, (3.1) for corrections of other atoms, Cases 1 and 2 |
| Theorem 1.3(b) (3.2) | VALID | (3.2) re-derived; O'Neil's compactness argument (needs V irreducible for n ≥ 3: rank of σ is n) |
| Theorem 1.3(c) (3.3) | VALID | three masses and the family (1, ω, ω², d) re-derived (u_i = β(a_i−d)) and checked numerically for 20 random d (residual 2·10^{−15}); the exceptional family 1, 1, ω, ω²: 300 random starts of a least-squares search found no solution with separated points |
| Lemma 4.1(a) | VALID | Plemelj signs b_± = b₀ ∓ iπ; Stein–Weiss with kernel 1/(x−t): 2|E|/sinh y; Hölder 6/5, 6 (15/4 ≤ 10) |
| Lemma 4.1(b) | VALID | cosh, sinh at ∓iπ/2; jump −2πi g = 2Ψ_+; ∮_Γ J_n(w)dw/(w−z) = 0; limit n → ∞ by Vitali |
| 4.2 Choice of points and sets, (4.1), (4.2) | VALID | E₁ is perfect, dyadic annuli; A_j, z_i, A_c have positive mutual distances (¾|z_j−z_c|, ⅞r_j); |b_j′(z_j)| ≥ l_j/(8s_j²) |
| Lemma 4.2 (4.3), (4.4) | VALID | every constant recomputed: 36τ_c, 66τ_c, 132k₀, 72τ_j, |R_j| ≤ 204k₀; (5/3)G_j+1 ≤ U_j; continuity and Tychonoff |
| Theorem 1.4 (4.5) | VALID | 10|m_j|/s_j, F_N = 𝒞ν_N (entire, → 0), limit N → ∞, closed null set, constant term at z_j, ½(F_++F_−) = 0 on A_j |
| Corollary 1.5(a) | VALID (quoted) | [S, Theorem 4(c)] |
| Corollary 1.5(b), (c) | VALID | three-atom solution re-derived; (c) from Theorem 1.4 and Theorem 1.6 |
| Theorem 1.6 (quoted) | VALID | (a) = [S, Theorem 2(b)]: X(ν) contains every point where C(ν) exists; (b) = [Z, Theorem 1] with h = 0; numbers checked in the PDFs of the companions |
| Section 5 (open questions) | VALID | |I| = 2 can never vanish, so "2 < |I|" is right; "limits … of algebraic solutions" = sheet (A), (B) |
| Sheet, part (I)(a), (c), (d) and "Proofs in brief", "Novelty" | VALID | agree with the paper; (I)(b) is not in the paper and was not re-checked here |
| Formal points | OK | pdfauthor, first page, acknowledgment sentence exact, no other product names, no e-mail, no "??" |
| Section 1.1, 1.4: quotations and literature | VALID WITH FIX | JN (Section 1.2) and MPV quotes checked in the arXiv sources, wording correct; NO Theorem 2, LY (±1; −1, 2) checked; issue 1 |

## 2. Issues

**1. (minor, credit) Section 1.4, "Structure of the solutions" (line 122).** "For positive measures this is a consequence of a theorem of Tolsa \cite{To}". Tolsa's theorem allows an additional part of zero linear density; that this part vanishes for a solution is [Z, Theorem 1] (the companion paper [Z] itself says that its structure theorem "combines Theorem 1 with a theorem of Tolsa"). For complex measures the full statement is [S, Theorem 1]; [Z] has it only under a density condition. Replace the sentence by
```latex
For positive measures this follows from a theorem of Tolsa \cite{To} and from \cite[Theorem~1]{Z}, which excludes a part of zero linear density; for complex measures see \cite[Theorem~1]{S}.
```

**2. (cosmetic) Section 1.4, line 124 (Newton–Ostrovskyi).** Their Theorem 2 gives a non-zero kernel vector of the skew-symmetric matrix; some circulations may be 0. Replace "for suitable complex circulations" by
```latex
for suitable complex circulations, not all zero,
```

**3. (cosmetic) Section 1.1, line 56 (quotation).** The source (arXiv:1409.8556, Section 1.2) has a capital letter: "The full characterization of them is still unknown". Replace by ``[t]he full characterization of them is still unknown''.

## 3. Optional improvements

1. Section 2.3, Step 3: add one line why a(r) is continuous: a(r) = |G∩B(x,r)|/(πr²) with the fixed set G = {Re(𝒞ν/q) > 0}. (I first took the claim to be false.)
2. Section 2.1, proof of Remark 1.2: add "and (w−z)(𝒞ν′)² → 0 in measure, because 𝒞ν′(z+ry) is bounded in measure".
3. Section 4.2: say once that the sets A_j and the points z_i have positive mutual distances (dist(z,A_c) ≥ ¾|z_j−z_c| for z ∈ A_j, dist(z_j,A_c) ≥ ⅞r_j); this is used in Section 4.4.
4. Sheet (I)(d), "Proofs in brief": the sketch describes the constructor's proof (e^{b/2}R_+ + e^{−b/2}R_−, iteration); the paper prints another one (product of the functions Φ_j, Tychonoff). One half-sentence would help.

## 4. What was not checked

Sources not opened: O'Neil 1987 (the publisher's page asked for a verification; the constructor and the hostile auditor have opened it), Calderón 1977, Stein–Weiss 1959, Hampton–Moeckel 2009, Mattila, Preiss (used in their well-known form). The sheet item (I)(b) (approximation with the same atoms) is outside the paper and was not re-checked.
Numerical support: script for Theorem 1.3(c) (four and three masses, search for the exceptional family) in /tmp, not kept.
