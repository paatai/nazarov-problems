Curated by Paata Ivanisvili

# Paper audit 1: paper/cantor-sums-algebraic (N189/N190), hostile referee 1

- **Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. 7 minor issues (credits, exactness of statements about the literature), 2 cosmetic ones. No proof has to be changed.
- main.tex read: md5 1c2e47a92d2391ba98064d3d59bd438e (1270 lines, 26 pages), commit 210d5686e. Time: 29 Dec 2026 20:46 PT.
- The other auditor's report was not opened. The target folder (constructor text, hostile audit, blind reconstruction) was not opened either; everything below was derived from the paper and the sources. STATUS.md was read; its 11 points to attack are all covered (points 1–2: items 1, 2 of Section 2; 3–10: table and items 3–6; 11: Sections 3 and 5).

## 1. Table of all statements

| Statement | Result | What I checked |
|---|---|---|
| Thm 1.1, Thm 1.2 | VALID | scaling λ′ = λc_b/c_a, exchange of β and γ, Hausdorff–Young, dependence of t on {a,b} only |
| Remark 1.3 | VALID | M(θ) = θ ⇔ integer, Pisot or Salem |
| Remark 1.4 (table) | VALID | all sums, the minimal polynomials, norms, gap condition, range 5 ≤ q ≤ 25 recomputed (table_examples.py) |
| Lemmas 2.1–2.4 | VALID | constant in 2.4(b): 16e^{2C}D; brute force: ratio ≤ 0.57 |
| (H1)–(H4), Lemma 3.1 | VALID | sign of ρ_v, Northcott argument |
| Theorem M | VALID quotation | arXiv:1707.07519, Theorem 2: identical |
| Theorem EF, (3.2) | VALID quotation | arXiv:1008.2340: Theorem 1.2, (1.5)–(1.7), Lemma 15.3; same normalization of the absolute values, S any finite set, T independent of x |
| Lemma 3.2 | VALID | A_3 = Dr admissible, nonvanishing of Λ from Lemma 3.1 |
| Lemmas 3.3, 3.4 | VALID | Galois step, archimedean and p-adic case of (iv), D = 1 |
| Lemma 4.1 | VALID | telescoping in (d), q_b = b^{1−D}P_b′(b) |
| Lemma 5.2 | VALID | number of disjoint intervals c·log d/log log d |
| Lemma 5.3 | VALID | see Section 2 |
| Prop. 5.4 | VALID | tree, W_j ⊃ (d/Υ_q,d], number of expensive levels, G(M)/M → 0 |
| Lemmas 6.1, 6.3, 6.4 | VALID | all inequalities; decoder and Claim tested by brute force (5 configurations, 2000 integers, 0 errors) |
| Lemmas 7.1–7.4, Prop. 7.5 | VALID | exponent 1−(s_β+s_γ)log₂(1/ϱ) < 0; (2.8) applies to G; comparison with F_{d,n,0} uniform in d |
| Lemmas 8.1, 8.2, Prop. 8.3 | VALID | 1/240 < 1/200 < 1/60 < 1/30; n_0 independent of d |
| Lemmas 9.2–9.4, cut | VALID | window L_0, clock values, (9.8) also numerically |
| Lemmas 9.5, 9.6 | VALID | three cases, mean over χ (visibility does not depend on χ) |
| Lemma 9.7 | VALID | see Section 2 |
| Lemma 9.9, end of Sec. 9, Remarks 9.8, 9.10 | VALID | q_*+1 ≥ cy^{13} against total range e^{Cy⁴}, 𝔇 = O(y⁷) |
| Remarks 11.1, 11.2 | VALID | Borel–Cantelli: ≤ e^{Cr} numbers ζ′ of height ≤ r; t < 2.13 and t < 2.09 recomputed |
| Sheets N189 (Theorem 1), N190 (Theorem E) | VALID | agree with the paper; both compile without undefined references |

## 2. The points that decide the validity (own derivation)

1. **Theorem EF and Lemma 5.3.** The source gives, for fixed (K, S, forms, c_{iv}, δ), one subspace T and intervals [Q_i,Q_i^ω) that do not depend on x. In the proof the data are (n, case, position of x, r_{iv}): the case fixes the place (v_0 or v_*) and the position the coordinate that is replaced by X_1+…+X_n; c_{iv} = (r_{iv}−r̄_v)/C_8 and δ = σ_*/(4nC_8) are functions of the profile. Only Q = e^{C_8d} and x depend on the witnesses. So the exceptional levels depend on the profile only. (3.1): Σ_v max_i c_{iv} ≤ #S·2(C_7+1)/C_8 = 1. H_Q(x) ≤ exp(dΣ_v r̄_v) ≤ Q^{−δ}. x ∉ T, because no nonempty subsum vanishes and T needs at least one. n = 2: (x, lz, (1−l)z) has the subsums x+lz, x+(1−l)z, z, x+z; the first two are ≠ 0 for one of l = 2, 3, 4. S contains the places where q_β, q_γ are not units, so all terms are (S-unit)·(S-integer) and Σ_{v∈S}log|z|_v = Σ_{v∈S}log|k|_v ∈ [0, 2s+C]. Constants: C_6, C_7 come from heights ≤ Cd with s ≤ d and do not see C_Υ; then C_Υ (8d/C_Υ ≤ σ_*d/8), then C_5. Count: Σ_{n≤2(q+1)²+1} e^{Cn log 2n} = e^{O(q² log 2q)}.
2. **Theorem M.** Used with t ≤ 3 for β, γ, ζ in a real field, exponents d, −e, 1 (zero exponents omitted); A_3 = Dr ≥ max(Dh(ζ), |log ζ|, 0.16) by (H2). ζR ≠ 1 since h(R) ≥ ρ_*d−C and h(ζ) ≤ a_0d.
3. **Lemma 9.7.** With s = i+5r−D_β+m the corrections at the stages of I_2 give Σa_eΔ_{m−D_β+e} = 0 for D_β ≤ m ≤ M_1; α_1 = α ∈ Q(β), |α−u_0| ≤ Cβ^{−(l−5r+1)}, h(α) ≤ Cr with a constant that comes from |Δ_m| ≤ β^{m}|u_0|+4/3, m < D_β, so it does not see C_11. |u_0| ≥ cβ^{4r}e^{−r/C_10} gives α ≠ 0. For γ: ℓ^+ ≤ ℓ_0 because i+5r−1 ≥ L_0, so all clock values in [ℓ_{i+l},ℓ^+] occur, and ℓ^+−m with m ≥ D_γ is reached by an advance in I_2. (NP): M_1 ≤ C(1+h(α)) ≤ Cr against M_1 ≥ (C_11−5)r; λ is not used. (Alg): the exponent in (9.18) is C_12r−l log β, and Lemma 3.2(a) in Q(β,γ,λ) needs C_13r ≤ a_0h; true because r ≤ √h, h > R.
4. **Lemma 7.3 and (2.2).** ∫I_n ≤ 2+CΣ_i 2^i ϱ^{log_β 2^i+log_γ 2^i}, and ϱ^{log_b 2^i} = 2^{−is_b log₂(1/ϱ)}; so (2.2) is exactly the convergence condition.
5. **Contact point (Section 9.1).** Finitely many (d,n) matter for all t, since P−g(d) ≤ 0 for g(d) ≥ log(2β^N+1) while P_{0,0,t}−g(0) = log 3−(log 2)² > 0. The integral of −M_N′/(M_N log²M_N) over [τ/2,τ] is ≤ 1/log M_N(τ) ≤ τ/2.
6. **Lemma 6.4.** The decoder uses only: b(a) from the word, Pay, and one admissible q = q_{a−1}; "failure" is tested for all integers q, so the unknown q_{a−1} is covered. Field lengths are functions of what has been read.

## 3. Issues (every fix was applied to a copy of main.tex; it compiles, 26 pages, no undefined references)

**1 (minor; Section 1.1, line 86).** The statement in [PS] is a conjecture, not only a question ("it is natural to conjecture that C_a+C_b actually has positive measure", last section); the questions are not quoted verbatim.
Old: `and they asked whether $|C_a+C_b|>0$.`
New: `and in the last section of \cite{PS} they call it natural to conjecture that $|C_a+C_b|>0$.`
Old: `For $\lambda=1$ they left open whether $\mu_a*\mu_b$ is always absolutely continuous, and they repeated the question on $|C_a+C_b|$ \cite[Sections~4 and~5]{NPS}.`
New: ``For $\lambda=1$ they left the question open: ``It is still possible that $\mu_a*\mu_b$ is absolutely continuous whenever $d_a+d_b>1$ and $\log b/\log a\notin\Q$'' \cite[after Theorem~4.1]{NPS}. They also recalled the question of \cite{PS} ``whether $C_a+C_b$ has positive Lebesgue measure whenever $d_a+d_b>1$ and $\log b/\log a\notin\Q$'' \cite[Section~5]{NPS}.``

**2 (minor; line 88).** With the definition of Section 1.2 a Pisot number is not an integer; so the description of E omits the integers, which is the case of the source. (2 is excluded: μ_{1/2} is Lebesgue measure.)
Old: `it contains the reciprocals of all Pisot and Salem numbers,`
New: `it contains the reciprocals of all integers $\ge3$, of all Pisot numbers and of all Salem numbers,`

**3 (minor, credit; line 102).** The null sets for (1/3,1/4) are also proved in [H1, Section 1.3] and [H4, Theorem 1.6].
Old: `for a dense $G_\delta$ set of $\lambda$ \cite{Bra,CS}.`
New: `for a dense $G_\delta$ set of $\lambda$ \cite{Bra,CS}; for $(a,b)=(\frac13,\frac14)$ this is also proved in \cite[Section~1.3]{H1} and \cite[Theorem~1.6]{H4}.`

**4 (minor, credit; lines 145 and 151).** [H1] does not treat arbitrary digit sets: the digits are taken from sets D ⊆ {0,…,a−1}, E ⊆ {0,…,b−1} with at least two elements (arbitrary real digits are in [H2]).
Old: `which treats two integer bases with arbitrary digit sets and weights at every algebraic $\lambda$.`
New: `which treats two integer bases $b,b'$, arbitrary sets of at least two of the digits $0,\dots,b-1$ and $0,\dots,b'-1$ with arbitrary positive weights, and every algebraic $\lambda$.`
Old: `(In \cite{H1} the digit sets and weights are arbitrary; there blocks`
New: `(In \cite{H1} arbitrary sets of ordinary digits and arbitrary weights are allowed; there blocks`

**5 (minor, credit; Remark 1.3, line 124).** [H3, Section 4.2] uses M(θ) > θ exactly as here: through a second embedding, archimedean or at a prime dividing the leading coefficient, at which θ is greater than 1. Since "every real λ under (NP)" is announced as new, this should be said.
Old: `the condition $M(\theta)>\theta$ plays a similar role in \cite{H3}.`
New: `the condition $M(\theta)>\theta$ plays a similar role in \cite{H3}; there, too, it is used through a second place at which $\theta$ has absolute value greater than $1$ \cite[Section~4.2]{H3}.`

**6 (minor, credit; Section 1.3, "Other results", line 156).** Absolute continuity for almost every λ is the classical projection theorem, not a result of [ShS] (the sheet N189 says this correctly).
Old: `For almost every $\lambda$, and outside a set of $\lambda$ of Hausdorff dimension $0$, absolute continuity of $\nu^\lambda_{a,b}$ is due to Shmerkin and Solomyak \cite[Theorem~D]{ShSo}, for all pairs with $d_a+d_b>1$.`
New: `Let $d_a+d_b>1$. For almost every $\lambda$ the measure $\nu^\lambda_{a,b}$ is absolutely continuous by the classical projection theorem for measures (Marstrand, Kaufman, Mattila); Shmerkin and Solomyak \cite[Theorem~D]{ShSo} proved that the set of the exceptional $\lambda$ has Hausdorff dimension $0$.`

**7 (minor; sheet N189, Section "Previous results" and "Credit and novelty").** Same point as issue 4.
Old: `The general theorem treats two multiplicatively independent integer bases with arbitrary digit sets and weights, if the sum`
New: `The general theorem treats two multiplicatively independent integer bases, arbitrary sets of at least two ordinary digits in each base and arbitrary positive weights, if the sum`
Old: `for two integer bases and arbitrary digit sets; it has not been refereed.`
New: `for two integer bases and arbitrary sets of ordinary digits; it has not been refereed.`

**8 (cosmetic; Remark 1.4, table).** With the definition of the paper 3 and q are not Pisot numbers.
Old: `$(2+\sqrt3,3)$ & $1.157\ldots$ & Pisot numbers & algebraic\\` New: `$(2+\sqrt3,3)$ & $1.157\ldots$ & $2+\sqrt3$ Pisot & algebraic\\`
Old: `& $\ge1.001\ldots$ & Pisot numbers, $q\in\Z$ & algebraic\\` New: `& $\ge1.001\ldots$ & $1+\sqrt2$ Pisot, $q\in\Z$ & algebraic\\`

**9 (cosmetic; sheet N189, item "All pairs outside an exceptional set").** Same as issue 2.
Old: `it contains the reciprocals of all Pisot and Salem numbers, and`
New: `it contains the reciprocals of all integers $\ge3$, of all Pisot numbers and of all Salem numbers, and`

## 4. Optional improvements

1. After Lemma 3.4: "Parts (i)–(iii) are a quantitative form of a classical argument of Pisot; compare \cite[Lemma~4.2]{H3}."
2. Section 1.1: for almost every pair (a,b) with d_a+d_b > 1 positive measure of C_a+C_b is due to B. Solomyak (Indag. Math. 1997); this is quoted in [H4].
3. Section 1.2: a computable number outside E is constructed in \cite{CS}; one could say so where "no number in closed form" is mentioned.
4. Section 1.3: for one series also the papers of Cohen and of Kittle and Kogler that are quoted in [H3].
5. Theorem EF uses the letter q for the number of the sets I_i; in Lemma 5.3 q is the bound for the corrections. Use p in Theorem EF, as in the source.

## 5. Credits to S. Hokanson: comparison with the repository, commit c0dc6d1b50

All locators in [H1] were compared with the PDF of that commit (Theorem 1.1(iv), Corollary 1.3; Sections 3.3, 4, 4.1, 5, 6.3, 7.2, 8; Lemmas 3.3, 4.2–4.4, 5.1, 5.3, 5.4, 6.3–6.7, 7.5–7.10, 8.2, 8.4, 8.5; Propositions 4.5, 6.8, 7.1, 8.1; Remarks 5.5, 7.11): number and subject agree. The L^r claim with r > 2 is Theorem 1.1(iv) with q = 2 (Corollary 1.3 says L²). [H2]: Theorem 1.1(B3) under its condition (Dio) covers all pairs with powers in ℤ, one of them irrational, for every real λ, as stated in Section 1.3. [H4]: Theorems 1.1, 1.3, as stated. Formal points: author line, pdfauthor and the acknowledgment sentence are as required; no e-mail address; no other names of products.

## 6. Not checked

The proofs of the two quoted theorems; the preprint [Br] (not publicly indexed; its result is confirmed by the later note 2612.02339 that quotes it); the published versions of the arXiv papers. A short search (arXiv, web) found no competing result for algebraic ratios.
Programs: `n189_paper_audit1_code/` (audit1_checks.py, table_examples.py, apply_fixes.py, apply_fixes_sheets.py).
