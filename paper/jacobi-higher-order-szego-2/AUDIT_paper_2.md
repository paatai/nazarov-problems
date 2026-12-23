Curated by Paata Ivanisvili

# Paper audit 2 — `paper/jacobi-higher-order-szego-2` (problem N149)

Tuesday 22 December 2026, 11:45–12:07 PT. Audited: `main.tex` md5 `8b283bcc60ddac63974eb207359e5f0b` (draft 1, 20 pages), unchanged at the end. The other audit was not opened.

## Verdict: ACCEPT WITH FIXES — 0 FATAL, 0 MAJOR, 6 MINOR

All theorems, corollaries, lemmas and propositions are correct as printed, and every proof is complete. The fixes concern wording and two missing index ranges. They are in `code_audit2/fixes.diff` (md5 `30bc9f46fcf2bae40c215b9d4d6955ef`; `patch -p1` in the paper folder; tested on a copy: no warnings, no overfull lines, 20 pages).

## 1. Proofs, line by line

Every formula was derived again by hand.

- **Section 2.** Schur recursion, (2.2), (2.3), Taylor expansion (2.4): correct. Lemma 2.1: correct (truncation error at most 2M bounded terms; weak lower semicontinuity of the partial sums of −log(1−|f|²)). Lemma 2.2: the symbols of the quartic part, g* = −g, the residues and the signs −X, −X, X, X are right. Lemma 2.3: (K1)–(K3) right, also the reduction to w_k(2(x_a+x_b)(x_c+x_d) − x_ax_b − x_cx_d).
- **Section 3, Lemma 3.1 (new proof of the paper, checked before only by its writer): complete and correct.** (3.1): transfer matrices, det = z, ½‖T^R‖ ≤ |𝔞| ≤ ‖T^R‖. Step 2: no terms of order t² and t⁴; expansion of the period matrix; 32·π/16/π = 2. Step 3: elements of finite order are dense in the closed group; all relations that occur (in 𝒦₆, in 𝒩_τ, and in the grouping by τ) have length at most 6, and "τ is not critical" is an open condition.
- **Section 4.** (4.1), (4.2) right. Proposition 4.1: all error terms recomputed, including resonances τ that are critical points (splitting into low and high frequencies), and the cases (K2) with different types. Order of the constants: ϰ depends on W only, then δ₀, then δ; correct. Lemma 4.2 and the proof of Theorem 1: correct.
- **Section 5.** (5.2) agrees with the source. Lemma 5.1 (a) (new proof, by R distant copies): complete and correct; (b), (c), (d) correct. Lemma 5.2 correct. (5.5) and Γ₂ = B(ξ) recomputed. **Lemma 5.3 (new proof): complete and correct**; the factor ½ comes from (5.7), and ∫W_A log(1−zf₀) = 0 for n₀ ≥ deg W_A.
- **Section 6.** Lemma 6.1 correct. Lemma 6.2: (6.1)–(6.3), the division by s near π𝐙, the order 2 min(m₁,m₂) − 1 of g₂, and g₃ = 0 at resonant triples of type 2 (the case (K1) applies, since otherwise some ω_i ∈ π𝐙): correct. All estimates recomputed. Proposition 6.3 correct.
- **Section 7.** (F1)–(F4), both directions of Theorem 2, (ii) ⇔ (iii), (7.1), Corollaries 1.1 and 1.2: correct. The uniform ℓ² bound for x^{(n)} − Γ(α^{[n]}) holds, because at most three entries with j ≥ 2n are not zero.
- **Section 8.** Lemma 8.1 (orders 1, 2, 3), Lemma 8.2, (8.5)–(8.8), Lemma 8.3: correct. **Proposition 8.4 (not on the sheet): proof complete and correct**; (8.9), tr Π³, tr(ΠN*N) and k_i + S_i = −2h_{i−1} recomputed. Theorem 3 correct.
- **Section 9.** Lemma 9.1, (9.1), (9.2), Theorem 4: correct; the gauges of J and of its truncations differ by a constant orthogonal matrix on the common range.
- **Example after Corollary 1.1 (not on the sheet): correct** (the constant wave has the coefficient (1+c)² because c ≠ 0).

The statements agree with Theorems 12–14 of the sheet. The paper claims nothing beyond the sheet except Proposition 8.4 and the example.

## 2. MINOR issues (all in `fixes.diff`)

1. *Abstract.* "it is false in general if multiplicity 3 is allowed" reads like a result of this paper; it is due to Yan (and to the first paper). New: "if multiplicity 3 is allowed, it is known to be false in general".
2. *Section 1.2.* "necessary but not always sufficient" is ambiguous. If both multiplicities occur, the right side of (1.2) is never sufficient. New text with a one-line example: α_n = (n+2)^{−1/5}e^{−iθ_kn}, m_k = 1. (Then α ∈ ℓ⁶, (S−e^{−iθ_k})α ∈ ℓ², and the last sequence in (iii) is a non-zero multiple of α up to ℓ², so it is not in ℓ⁴.)
3. *After (1.5).* "B(x)_j is a real quadratic form in x_j,…,x_{j+2K−1}" is true only for the interpolation polynomials, while any P_ω with the stated values are allowed. Reworded.
4. *After Theorem 2.* "There is no assumption on the eigenvalues of J outside [−2,2]": added "beyond J ∈ 𝒥".
5. *Corollary 1.1.* The ranges n ≥ 1 for y_{2n} and n ≥ 0 for y_{2n+1} are missing (p₀ is not defined).
6. *Section 4.1(b).* ε depends also on the symbol σ, because the representation of σ holds only near (ω_i).

Not changed, for information: numerically the inequality in Lemma 3.1 is an equality. The paper needs and claims only "≥".

## 3. Citations

Opened: Nazarov–Peherstorfer–Volberg–Yuditskii (version 3: Theorem 1.4, formula (10), Corollary 2.3, Lemma 6.8, Theorem 6.4, quotation in Section 6.3), Lukic 2013 (Conjecture 1.2, Theorem 1.3) and 2016 (Theorem 1.1), Simon–Zlatoš (Theorems 1.3, 1.4), Golinskii–Zlatoš (Theorem 1.4), Du (Theorems 4.19, 4.52, 5.12), Breuer–Simon–Zeitouni (Theorem 9.1), Damanik–Killip–Simon (Theorem 10.1), Laptev–Naboko–Safronov (Theorem 1.2), Yan 2018 and 2026, Piao, Rouault, Gamboa–Nagel–Rouault, Missaoui, and the first paper (Theorems 1–6, Proposition 7.2): all contain what is attributed to them. In Du's Theorem 4.19 the last condition is (S−1)α ∈ ℓ⁴; under his hypothesis this is equivalent to (S−1)²α ∈ ℓ⁴, so the sentence in Section 1.5 is right. arXiv:2601.12332 is withdrawn. Bibliographic data agree with Crossref. *Not opened:* Simon's two volumes (the relations (1.6) were confirmed by check (1) of `check_line.py`), Kupin 2004 (the number of the theorem was not checked), Denisov 2004 and Denisov–Kupin (data only).

Search for further work (seven arXiv queries, one web search, 12:05 PT): nothing that overlaps and is not cited.

## 4. Form

Author line, pdfauthor and the acknowledgment are as required; no other names, addresses or product names; no internal jargon. Clean build. The list of open cases in Section 1.7 is complete for the theorems of the two papers.

## 5. Numerical checks (evidence only; `code_audit2/`)

Own code; the local terms are computed from their definitions, not from the formulas of the paper.
- `check_circle.py`: Lemma 2.2 for random periodic sequences (relative error 4·10⁻⁸), (3.1), Lemma 3.1 for three configurations with resonances (left/right between 1.000000 and 1.00002).
- `check_line.py`: Lemma 5.3 (12 digits); quadratic part of H_A; Theorem 2 for periodic waves at up to three zeros, with and without resonances: the mean of the local terms is of order ε⁶ with B, of order ε⁵ without the products of waves of different types, of order ε⁴ without B; Lemma 8.1; Proposition 8.4 (error/ℳ tends to 0) and Theorem 3; (9.2) and the gauge for m = 2, 3 (9 digits).
- `check_mixed.py`: the vanishing of the components at 0 and π in Lemma 6.2 for resonant frequencies; (7.1) and Corollary 1.1.
