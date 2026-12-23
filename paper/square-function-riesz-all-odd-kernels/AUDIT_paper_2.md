Curated by Paata Ivanisvili

# Paper audit 2 of `paper/square-function-riesz-all-odd-kernels` (draft 1)

- Audited file: `main.tex`, md5 `2d6f9cfb08d85f4dda80af25f18b6549` (28 pages); `anc/verify.py` 20dc9f2269af0c2163aa5c539679ba27, `anc/certificates.json` e2269c35e10d9c21f94519f41b53b3ad.
- Tuesday 22 December 2026, 08:56–09:21 PT. The file of the other auditor was not opened. Disclosure: I wrote the hostile audits A2 and A3 of the target of N058, on which Theorem 1.5 rests; the proof printed here is the other one (blind reconstruction A2).

## 1. Verdict

**ACCEPT WITH FIXES.** FATAL 0, MAJOR 1, MINOR 6. All theorems are correct as printed and all proofs are complete. The major point concerns sentences that are out of date (N056), not mathematics. Fixes: `code_audit2/fixes.diff` (tested: applies with `patch -p1`, 28 pages, no warnings, no overfull lines).

## 2. Issues

| No. | Place | Issue and fix (exact text in `fixes.diff`) |
|---|---|---|
| **M1** (MAJOR) | after Theorem 1.8; Section 1.8 | The question of Jaye and Nazarov on homogeneous kernels (N056) is presented as answered for positive pairs only. It is answered for all non-integer s ∈ (1,d) in `paper/homogeneous-kernels-wolff-energy`. Both places are corrected, and the paper is cited as [HKW]. |
| m1 | Section 1.1, conditions (ii), (iv) | [JNT18, Theorem 1.3] has ψ ∈ C^∞([0,∞)) in (ii) and does not repeat the growth condition in (iv). The text attributes the changed form to [JNT18]. One sentence with a reference to [SFD, Section 1.1]. |
| m2 | Section 1.9 (plan) | "uses only Definition 1.1 and Section 2.1" is not right: Lemma 7.2 uses Proposition 6.1. |
| m3 | Section 1.8 | "for the others we do not know": by Proposition 5.4 there is no positive kernel for s = 61, d ≥ 97 and s = 31, d ≥ 91 either; and by Theorem 1.3 no regular one if s ≥ 60 and d−s ≥ 32. |
| m4 | Section 1.6 | Credit: for s = 1, d = 2 the Riesz transform alone implies (i) by Tolsa (Publ. Mat. 48 (2004), 445–479). |
| m5 | (3.3) | κ is the order in Theorem 1.3 and a constant here; say so. |
| m6 | bibliography | items [HKW], [Tol04]. |

## 3. What was checked

**Statements that had one check or none before (STATUS, "Which proofs are printed").**

| Statement | Result |
|---|---|
| Definition 2.2, Lemma 2.3 (regularity from (C2)) | proof complete and correct: g_e = ξ^{N_e}·smooth because the n-th derivative of (1+ξ)^c at 0 is a polynomial in c of degree n; 2e+N_e ≥ 1−s; the change from ∂_u, ∂_v to ∂_{x_i} costs at most ℓ_i^{−1} in all three cases |
| Lemma 3.2 | correct: factors 2^{j(s+1)+k(s−1)}; both sums; local integrability needs only s < d and s−1 < d |
| Theorem 1.3, Step 1 | correct: the three cut-off functions have disjoint supports; in F̂₃ the derivative in z for fixed w is −∂_{x₁}; the cost of a derivative in the common point x_c is ℓ_c^{−1}; F̂₀ has no part at the origin, since −2s > −2d |
| Theorem 1.3, Steps 2–4 | correct: signs in (A1) for the three pairs of frequencies; c₀^{−2}\|γ_l\|² is the factor in (1.4) |
| "Regularity" in (R3) | correct: s′−1 > j is the condition 1 < s |
| Theorem 1.2 from the rules | correct, including the interval [s+1,s+53−d] and the pairs d′ = d+17 |
| `anc/verify.py` | does what Section 4 and Section 5.4 say; run again: same output |
| Theorem 1.8: list of places in [RSF] | complete. I read [RSF], Sections 5–9 for this purpose. The kernel enters only in Propositions 5.1–5.3 and Theorem 1.7. "Good" is used once more in the subsection on the additive term, which is not claimed here |

**The other proofs**, derived again line by line, no objection: Lemmas 2.1, 2.4 (Jacobian β/(θ²(1−θ)²), the four Gamma factors), Proposition 2.5 (continuation from both sides; the terms with c = 0,1,2,… give 0), Corollary 2.6; Lemma 3.1, (R2), (R3); Section 5 (Lemma 5.1(b) by the two substitutions; Lemma 5.2: the measures β_l^η, Fatou; Lemma 5.3(c); Proposition 5.4); Proposition 6.1; Lemma 7.1 (im log k_l = (d+1−s)(s+1)τ/(8|β|²)+…, odd in τ, Schwarz lemma for τ ≤ l/4), Lemma 7.2; the brackets (8.1), the identity (8.3), Propositions 8.2, 8.4, 8.5, Lemma 8.3 (divergence with respect to m_s, the two moments); Proposition 9.1 (cos θ_z = (q−pγ)/r, the three integrals (9.2), I₀ = I₁ = 0 for each form that remains in (2), (4), (5)); the proofs of (1.5) and (1.6); Section 10 (four cases; order λ, κ, ε; λ′ does not depend on κ; the dimension count in Case 3).

**Computations** (`code_audit2/`, standard library and exact arithmetic unless noted).
- `check_certificates.py` (18 seconds; output `check_certificates.txt`): own program with other algorithms. (C1), (C2) by Taylor coefficients; positivity by Bernstein subdivision instead of Sturm sequences and multipliers. All 14 kernels and both dual certificates are confirmed; the numbers printed in Sections 4 and 5.4 agree with the file.
- The kernel of order 13 is confirmed for all dimensions d ≥ 19 by a different argument: the coefficients of the powers of γ in k_B have positive Fourier transforms, |Γ(ξ_n−9+it)|²·t²·Q₁(ξ_n,t²)/n! up to a constant, ξ_n = (n+13)/2, and Q₁(ξ_n,T) > 0 for all n ≥ 0 and T ≥ 0.
- `check_formulas.py` (evidence): Proposition 2.5 against quadrature of (2.3) for orders 13 and 15, d = 30, 56 (relative difference 10⁻⁶ to 10⁻²¹); (8.1), (8.4), (8.3) for the three pairs of fields exactly.

**Imports and sources.** [RSF], Theorem 1.1, (1.3), Corollary 1.3, Lemmas 2.1, 4.5, Propositions 5.1–5.3 and [SFD], Lemmas 2.2, 2.3, Section 2.3: statements and proofs hold for the ranges in which they are used. The relation of the multipliers of B^♯ for the orders κ and d−κ (end of Section 3): derived from [RSF, (1.3)], correct. [JNT18]: Theorems 1.1–1.3, 3.1, (2.3), Lemma 4.2, Section 8, and the quotation on p. 6; [JN19], Theorem A.1, Lemma A.2; [JN16], p. 3; [DT26], Corollary 1.4; [RdVT10], [MV09b]: read at the source, cited correctly. The published items were compared with Crossref (22 of 25 were found there): no error. Searches of today (three queries on the Riesz transform and the Wolff energy, on direct proofs for square functions, and on rectifiability in higher codimension) found nothing that is missing.

**House style.** Author line, `pdfauthor`, Acknowledgments sentence: correct. No other names of tools or companies. No undefined symbols, no overfull lines.

## 4. Optional

1. **Supplement A5** (`targets/riesz-null-forms-integer/constructor_A5.md`: min(s,d−s) ≤ 14; hostile audit VALID, blind reconstruction VALID). In the notation of the paper its kernel of order 15 is a monomial kernel with 95 terms and exponents in [−11,6] that satisfies (C1) and (C2). It suffices to integrate it over one additional variable: this gives (14,d) for all d, and the rest of Theorem 1.2(a) with 14 in place of 13 follows from (R1)–(R3) as before. The multipliers of the integrated kernel are series with positive coefficients, of which only finitely many terms can be negative; so no condition such as d > 2s is needed. I verified the two positivity statements of A5 with the routines of `check_certificates.py` (n ≤ 12: thirteen numerators; 13 ≤ n < 100 one by one; n ≥ 100 with 57 boxes).
2. **Supplement A6** (`constructor_A6.md`; hostile audit VALID; blind reconstruction not finished at the time of this report): seven kernels in dimension 60 would replace the thirteen kernels of Table 1, with larger ranges (all real s for d ≤ 57). It would make the set Σ in (1.3) simpler: the pairs (s₁,60) with s₁ = 17, 19, …, 43.

## 5. Files

`code_audit2/fixes.diff` (md5 a6c3d4095da99c913cdcc78a464c12ce), `check_certificates.py`, `check_certificates.txt`, `check_formulas.py`, `check_formulas.txt`.
