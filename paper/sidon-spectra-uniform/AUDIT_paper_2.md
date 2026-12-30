Curated by Paata Ivanisvili

# Hostile paper audit 2 — paper/sidon-spectra-uniform (problems N132, N233, N127), whole paper

Auditor 2. Started 2026-12-29 17:17 PST, finished 17:33 PST. Text audited: commit a7c12aa6e, `paper/sidon-spectra-uniform/main.tex`, md5 `2a92be889fbbec1660e439e2b55c42c9`, version 1.0 (draft 1). Numbers of statements and equations are those of the built PDF.
Not read: any other report on this target (`audit_*`, `blind_reconstruction_*`, `AUDIT.md`, `*_paper_1.md`).
Order of work: Sections 6 and 7; Proposition 3.1; Sections 4 and 5; Corollaries 1.3–1.5; Section 9; introduction and abstract; the word "Sidon" on the sheets N132, N233, N127.

## Verdict: ACCEPT WITH FIXES

Theorem 1.1, Theorem 1.2(a) and (b), Proposition 3.1, Lemmas 2.1, 4.1–4.4, 6.1–6.4, 8.1, Propositions 5.1 and 7.1, Corollaries 1.3, 1.4, 1.5, the statement of Section 9.1 and Example 9.1 are correct with the proofs given. I re-derived every step; no constant and no order of choices is wrong. **No fatal issue.** One issue is graded major because the abstract states more than Corollary 1.5 proves; it is repaired by one sentence. The other issues are minor or cosmetic.

## Table: place – what was checked – result

| Place | What was checked | Result |
|---|---|---|
| (1.3) and its equivalence with Theorem 1.1 | both directions; F nonincreasing; subsets of every measure | correct; trivial group, Issue 7 |
| 2.1–2.3, (2.1)–(2.4) | reduction to finite Λ; disjointness; majorant principle for even q; H of sums, products, conjugates, translates; fourth moment with k and R | correct |
| Lemma 2.1 (Turán) | constant 14 ≥ 16e/π; Chebyshev; basis of a f.g. torsion-free group; conditional expectation; line t ↦ y+sl; T_n nondecreasing, ≤ 1 | correct |
| Prop. 3.1, order of constants | η_0 depends on k, R, m only; then A; then δ, N, ε, D | correct; this is what Lemma 4.3 needs |
| Prop. 3.1, Step 1, off-diagonal part | (3.3): coefficient of |ψ|² at v'−v, multiplicity ≤ R; number of eigenvalues > δ is ≤ RA⁴/δ² | correct |
| Prop. 3.1, Step 1, diagonal | translates Λ_l − v_i meet in ≤ R points; Bonferroni; ½N²Rε² ≤ ¼Nδ; contradiction 3/2 A² ≤ A² | correct; second proof below |
| Prop. 3.1, (3.4) | k² pairs (j,l), also j = l; (2δ)^{1/2} = T/(8k) | correct |
| Prop. 3.1, Step 2 | #B ≤ kR(#P+1)^k; tree with k+1 vertices, pigeonhole, path of ≤ k edges gives a non-zero element of P_k | correct |
| Prop. 3.1, (3.5), Step 3 | 1−1/8−1/16 = 13/16; 13/16−2/16−1/16 = 10/16 ≥ 1/2; count D | correct |
| Lemma 4.1 | diagonal sequence, n(i) exists because i ≥ n; I_n ∈ U; monotone sequences | correct; simplification, Issue 8 |
| 4.2, (4.1), (i)–(iii) | independence of representatives, closedness, μ(Z) = 1 | correct |
| Lemma 4.2 | products: η/3 + (1+η/3)η/3 ≤ η, parameter 2q; shifts; limits | correct |
| Lemma 4.3 | one D for all Z' ⊂ Z with μ(Z∖Z') ≤ κ: the polynomials belong to Z, the hypothesis ‖1_{Z'}−φ‖_2 ≤ η_0 to Z'; Gram matrix near the identity | correct |
| Lemma 4.4 | maximal measure, union, closedness | correct |
| Prop. 5.1 | μ(Y_n) = μ(Z)−(n−1)c; mean of b_i; intermediate value theorem on the connected G_i; D+1 translates; largest index n ≥ 1; Y_n+t_n ∈ B | correct |
| 5.1 (proof of 1.2(b)) | negation, (2.1), F(m) as a supremum | correct; monotonicity of F, Issue 2 |
| 5.2 (proof of 1.2(a)) | tightness; convergence for functions of polynomial growth with two ρ-null jumps; e^{λ|x|}, λ < 1/(ae); density of polynomials in L^q(ρ); even P; bound of H by (2naq)^{2n}; decreasing sublevel sets; f = 0 on Z | correct |
| Lemma 6.1 | functional f ↦ Σξ_v f̂(v), measure ν_ξ, f = ∫f_ξ(·+y)dν_ξ(y); Khintchine for complex coefficients and even q | correct |
| Lemma 6.2 | 2π/38 < 1/6; 3·(1/6) = 1/2; q ≤ 2n; C = 2·76² | correct |
| Lemma 6.3 | minimal counterexample; X_s non-empty (0 ∉ Λ) and disjoint; Kϑ³ ≥ 1; A = ∅ | correct |
| Lemma 6.4 | cases u' = u±r; three pairs give 3r = 0 | correct; uses only that Γ has no element of order 3, Issue 5 |
| Proof of Theorem 1.1 | k(K+1) sets with R ≤ 2, a = Sk^{1/2} | correct |
| Prop. 7.1(a) | 2|t| for arcs, δ_N → 0 independently of I, 2+log N; e_γ onto the circle; rγ different | correct |
| Prop. 7.1(b) | negation; normalization; k = 3 in (7.2); no atoms; s = ±∞; P(X_i) for some i | correct |
| Cor. 1.3 | k = ⌈1/β⌉, Horn, Sidon constant 1 | correct |
| Lemma 8.1, Cor. 1.4 | n^b3^{bσ} sets; (⌊n^p⌋/n)^σ; exponents; (1−p)/(2α) = 1+B log 3; number of pairs | correct |
| 8.2, uniform form of Pisier's theorem | gluing in ⊕Γ_n | correct; statement of the criterion, Issue 3 |
| Cor. 1.5, (8.1) | Riesz product, f = f_ξ∗ν_ξ, Bonami's inequality for degree 2, 4·4² = 64, a = 8 | correct |
| 8.3, graph example | R(Λ_1) ≤ 1, R(Λ_2) ≤ 1 | correct; wrong theorem number, Issue 4 |
| 9.1 | trace and Hilbert–Schmidt norm of the projection; d ≤ R(1−μ)/μ; D ≥ 2R/μ(Z) | correct |
| 9.2, Example 9.1 | R(Λ) ≤ 2, substitution x = t/(sy), measure of E_q, |û| ≤ 1/q, lower bound of ‖H_φ‖_4 | correct (also numerically for q = 5,…,17) |
| 9.3 | compared with Wang's text (Sections 1–5 read): hypotheses, (3.4), Theorem 5.1; case s > 0, case s = 0, last statement | correct as a conditional statement; details missing, Issue 6 |
| 1.5, literature | see the list below | correct |
| Abstract | every sentence against the theorems | Issue 1 |
| "Sidon" in the paper | harmonic analysis everywhere; B₂-sets are called B₂-sets | correct |
| "Sidon" on the sheets | N132: "Here and in (x)" = B₂-set, items (vii), (x) and the credit line on graphs use this sense; (xiii)–(xv), the literature section, "What remains open", N127 (8), N233 (x) use the other sense or say B₂-set | correct; one phrase, Issue 9 |
| Labels, citations, PDF | no undefined references, 32 items, all cited | correct |

Literature opened by me and compared with the quotations: Bourgain 1983 (Prop. 3.1, p. 425), Bourgain 1985 (Section 2), Déchamps-Gondim 1972 (Lemmes 6.1–6.3, Théorème 6.1 bis, Remarque 6.2), Bonami 1970 (Ch. II Cor. 4, Ch. III Th. 3, Ch. IV Th. 5), Hare 1988 (introduction and Section 2: Theorems A, B, Lemma 2.2; the constant depends on a neighbourhood that depends on E and S, so it is not uniform), Kahane arXiv:0709.4386 (Section 2, conditions of Section 4), Nazarov–Nishry–Sodin (Section 1.1, Theorem 1.1), Bonami–Révész, Bonami–Demange (Theorem 2.12), Wang (Sections 1–5, not Section 6), the companion papers [Iv1] (abstract), [Iv2] (introduction), [Iv3] (statements of the theorems and Section 1.3). All quotations are correct except the number in Issue 4. Crossref data of [Ha1], [Ha2], [Fo], [FZ], [AM], [ST], [Pi], [Ru], [Ko]: correct. Not opened: Nazarov 1992, 1993, 1995 (the archive and the author's page refused access from this machine; I used the verbatim excerpts of this project and a published summary of Theorem 1.4), Rudin 1960, Miheev, Offord, Ullrich, Favorov, Drury, Horn.

Points of `STATUS.md` that an auditor should attack first: 1 (Prop. 3.1) confirmed, with a second proof of the count; 2 (Lemma 4.3) confirmed; 3 (Prop. 5.1) confirmed; 4 (Section 5.2) confirmed; 5 (Theorem 1.2(a), Prop. 7.1(b), Cor. 1.5) confirmed, but the abstract misquotes Cor. 1.5 (Issue 1); 6 (Section 8.2, Lemma 8.1) confirmed, Issue 3; 7 (Section 9.3) confirmed as a conditional statement, Issue 6; 8 (Section 1.5) confirmed for the sources that I could open.

## Issues

**Issue 1 (major; wording of the abstract, no change of a theorem).** The abstract says: "We also obtain estimates of this kind … for spectra that consist of sums of at most two elements of a dissociate set." Corollary 1.5 proves this only for unions of k sets Λ_j ⊂ Θ_(2) with R(Λ_j) ≤ R, with a function F that depends on k and R. The condition cannot be read into the sentence, and it is a real restriction: for infinite Θ one has R(Θ_(2)) = ∞, because θ_a−θ_c = (θ_a+θ_b)−(θ_c+θ_b) for all b; and for #Θ = n the set of all θ+θ', θ ≠ θ', is not a union of k sets with R ≤ R if n is large (a subset with R ≤ R is a graph in which two vertices have at most R common neighbours, so it has O_R(n^{3/2}) edges by the theorem of Kővári, Sós and Turán, but there are n(n−1)/2 sums). For all sums of two elements the paper proves no uniform estimate. In the same sentence "a random subset of {1,…,n}" needs its size: for the whole set (p = 1) the statement is false, as (1−e^{2πit})^L with L about B log n shows. Replacement of the sentence (the abstract stays below 1920 characters):

```latex
We also obtain estimates of this kind for polynomials on tori whose exponents satisfy a rank condition; for unions of $k$ sets in which every nonzero difference has at most $R$ representations, if all their elements are sums of at most two terms $\pm\theta$ with different elements $\theta$ of a dissociate set; and, with probability tending to $1$, for all polynomials with at most $B\log n$ terms whose frequencies lie in a random subset of $\{1,\dots,n\}$ with $n^p$ elements, $p<1$.
```

**Issue 2 (minor).** Theorem 1.2(b) gives a function F without a monotonicity property. Section 1.7 ("in a sequence of counterexamples … the sets E cannot belong to one class ℰ(A)") and the sheet N132 ("μ(E_n) ≥ m > 0 and C(E_n,Λ^(n)) → ∞ … by (xiv) no subsequence lies in one class") need a bound that is uniform for all measures ≥ m. For Theorem 1.1 and Theorem 1.2(a) monotonicity is automatic, since E may be replaced by a subset; subsets of sets in ℰ(A) need not lie in ℰ(A). The proof gives what is needed if μ(E) = m is replaced by μ(E) ≥ m. Add after Theorem 1.2:

```latex
In both parts $F$ can be chosen nonincreasing, that is, the bound is uniform for all sets $E$ of the given kind with $\mu(E)\ge m>0$.
```

and in Section 5.1 replace the text from "We have to show" to the end of the proof by

```latex
We have to show that the numbers $C(E,\Lambda)$ are bounded for all $G$, all $E\in\cE(A)$ with $E\subset G$ and $\mu(E)\ge m$, and all $\Lambda=\Lambda_1\cup\dots\cup\Lambda_k$ with $R(\Lambda_j)\le R$. Suppose that this is not the case. By \eqref{eq:finite} there are for every $i\in\N$ a group $G_i$, a set $E_i\subset G_i$ in $\cE(A)$ with $\mu_i(E_i)\ge m$, a finite set $\Lambda_i$ as in Section~\ref{s:limits}, and $f_i\in L^2_{\Lambda_i}$ with $\|f_i\|_2=1$ and $\int_{E_i}|f_i|^2\,d\mu_i\le\frac1i$. Then $E=(E_i)$ belongs to $\cB$, $\mu(E)\ge m>0$, and $f=(f_i)\in\cH$ vanishes on $E$. By Proposition~\ref{prop:unique}, $f=0$. This contradicts $\|f\|=1$. So we can define $F(m)$ as the supremum of the numbers $C(E,\Lambda)$ (and $F(m)=1$ if there are no such $E$); this function is nonincreasing. \qed
```

**Issue 3 (minor).** Section 8.2: Pisier's criterion is stated for all Λ ⊂ Γ. It is false for Λ = {0}: this set has the Sidon constant 1 and contains no non-empty quasi-independent set. The proof uses only the other direction, where the hypothesis excludes 0. Replacement of the beginning of the sentence:

```latex
By a theorem of Pisier \cite{Pi} a set $\Lambda\subset\Gamma\setminus\{0\}$ is a Sidon set if and only if there is $\alpha>0$ such that every finite set $X\subset\Lambda$ contains a quasi-independent set with at least $\alpha\,\#X$ elements.
```

**Issue 4 (minor).** End of Section 8.3: "see \cite[Theorem~2]{Iv2}". In the final version of [Iv2] the theorem on clusters is Theorem 3 (Theorem 1 is the theorem on large sets, Corollary 2 its corollary). Replacement: `see \cite[Theorem~3]{Iv2}`.

**Issue 5 (cosmetic).** Section 9.2, first sentence: "We used that G is connected at two places". This is right for Theorem 1.2 only. Replacement:

```latex
In the proof of Theorem~\ref{thm:general} we used at two places that $G$ is connected: in Tur\'an's lemma, and in the proof of Proposition~\ref{prop:unique}, where we need small shifts that change the set $Z$. (In addition, Lemma~\ref{lem:R2} uses that $\Gamma$ has no elements of order $3$, and Proposition~\ref{prop:sets}(a) that every character $e_\gamma$ with $\gamma\ne0$ maps $G$ onto the unit circle.)
```

**Issue 6 (minor).** Section 9.3. The deduction is correct, but four steps are left out.
(a) (9.1) is not stated in [Wa, Section 3.4]; that section proves (3.4), the convergence of all Fourier coefficients of the powers X_n^k along represented frequencies, and allows countably many prescribed sequences. (9.1) follows by the method of moments. Replace "Then for a subsequence the following is true \cite[Section~3.4]{Wa}." by

```latex
Then for a subsequence the following is true. It follows from formula (3.4) in \cite[Section~3.4]{Wa}, where countably many prescribed sequences of frequencies are allowed, by the method of moments: all mixed moments of $X_n$ and of finitely many characters converge, and the limit law is determined by its moments, because $V$ is bounded.
```

(b) X_n must be real with a spectrum that does not contain 0. After "where $J_n$ tends to infinity slowly" insert

```latex
(we number the frequencies such that $u$ and $-u$ are neighbours and choose $J_n$ such that $\{u_{n,j}\colon j\le J_n\}$ is symmetric, so that $X_n$ is real; if $0$ is a frequency of $g_n$ outside this set, its coefficient tends to $0$ and is put into the term $o(1)$)
```

(c) "The set of all $u_j$ is a union of $2k$ sets with Sidon constants at most $S$, since …". Replacement:

```latex
The set of all $u_j$ is a union of $2k$ sets with Sidon constants at most $S$. Indeed, after passing to a subsequence, for every $j$ the frequency $u_{n,j}$ belongs for all large $n$ to the same one of the $2k$ sets. Let $u_j$, $j\in I$, be finitely many elements of one class. The relations between them are generated by finitely many, so they hold for the $u_{n,j}$ if $n$ is large; hence the range of $(e_{u_{n,j}})_{j\in I}$ is contained in the range of $(e_{u_j})_{j\in I}$, and $\sum_{j\in I}|c_j|\le S\|\sum_{j\in I}c_je_{u_{n,j}}\|_\infty\le S\|\sum_{j\in I}c_je_{u_j}\|_\infty$.
```

(d) The last statement is conditional. Replace "So the argument gives a little more:" by "So, if the results of \cite{Wa} are correct, the argument gives a little more:".

**Issue 7 (cosmetic).** Section 1.2, equivalence with (1.3): "E has subsets of every measure between 0 and μ(E)" fails for the trivial group. Replacement of "and $E$ has subsets of every measure between $0$ and $\mu(E)$":

```latex
and $E$ has subsets of every measure between $0$ and $\mu(E)$ (we may assume that $G$ is not trivial; then $\mu$ has no atoms)
```

**Issue 8 (cosmetic).** Proof of Lemma 4.1: I_1 = ℕ, since the condition for n = 1 is empty; so the case "i ∉ I_1" does not occur. Replacement of the three sentences from "Then $I_n\in\cU$" to "for the other $i$":

```latex
Then $I_n\in\cU$, and $I_1=\N$. For $i\in\N$ let $n(i)$ be the largest $n$ with $i\in I_n$; it exists because $i\ge n$ for $i\in I_n$. Put $Z_i=Z_i^{n(i)}$.
```

**Issue 9 (cosmetic, sheet N132, line "Our progress").** "such a bound holds … if both spectra have bounded Sidon constants (in the sense of harmonic analysis), and more generally if R(Λ_1), R(Λ_2) ≤ R and the Λ(q)-constants of Λ_1∪Λ_2 are O(q)". For two spectra the second condition does not contain the first one, because a Sidon set of harmonic analysis can have R = ∞. It contains it only for unions of any bounded number of sets, after Bourgain's decomposition. Replacement of "and more generally if $R(\Lambda_1),R(\Lambda_2)\le R$ and the $\Lambda(q)$-constants of $\Lambda_1\cup\Lambda_2$ are $O(q)$;":

```latex
and also if $R(\Lambda_1),R(\Lambda_2)\le R$ and the $\Lambda(q)$-constants of $\Lambda_1\cup\Lambda_2$ are $O(q)$ (for unions of any bounded number of spectra this second statement contains the first one);
```

## Own derivation of the decisive steps

**1. Dimension bound (Proposition 3.1).** Let T = T_k(m). For f = Σ_(v∈Λ)a_ve_v and real φ, ∫φ|f|² = Σ_(v,u)a_v ā_u φ̂(u−v). Let P be the set of r ≠ 0 with |φ̂(r)| ≥ ε; #P ≤ A²ε^(−2).

*Unpopular part.* For fixed j, l let M_(uv) = φ̂(u−v), u ∈ Λ_l, v ∈ Λ_j, u−v ∉ P∪{0}, and p_r = |φ̂(r)| for r ∉ P∪{0}, p_r = 0 otherwise, ψ = Σp_re_r. For v ≠ v' the entry (M*M)_(v'v) is at most Σ_u p_(u−v)p_(u−v'), a part of the coefficient of |ψ|² at v'−v; each difference occurs at most R times; so the squares of these entries add up to at most R‖ψ‖_4⁴ ≤ RA⁴. Hence at most RA⁴/δ² eigenvalues of the off-diagonal part exceed δ.
*Diagonal, a second proof of the count (second moments instead of Bonferroni).* Let V_0 ⊂ Λ_j, #V_0 = N, with Σ_(u∈Λ_l)p_(u−v)² ≥ δ for v ∈ V_0. Let m(r) = #{(u,v) ∈ Λ_l×V_0: u−v = r} and X = Σ_r p_r²m(r) ≥ Nδ. Since u−v = u'−v' with v ≠ v' means u−u' = v−v' ≠ 0, we have Σ_r m(r)(m(r)−1) ≤ RN². So Σp_r²m(r)² ≤ X+ε²RN² and, by Cauchy–Schwarz, X² ≤ A²(X+ε²RN²). If ε² ≤ δ/(2RN), then ε²RN² ≤ Nδ/2 ≤ X/2 and X ≤ (3/2)A², so N ≤ (3/2)A²/δ. This confirms "less than ⌈2A²/δ⌉ elements".
*Consequence.* Outside N+RA⁴/δ² linear conditions ‖M‖² ≤ 2δ, and the sum over the k² blocks is at most (2δ)^{1/2}k‖f‖² = (T/8)‖f‖².
*Popular part.* Remove all v that have a v' in the same Λ_j with v'−v a non-zero sum of at most k elements of P; these are at most kR(#P+1)^k points. In the graph "u−v ∈ P" on the rest a component with more than k points would contain a tree with k+1 vertices, two of them in one Λ_j, at distance ≤ k in the tree: impossible. On a component f_Δ has at most k terms, ∫_Z|f_Δ|² ≥ T‖f_Δ‖² by Turán's lemma, the error from φ is ≤ η_0k^{1/2}‖f_Δ‖², the error from the unpopular pairs inside Δ is ≤ εk‖f_Δ‖². Summation gives I_1 ≥ (13/16)T‖f‖². With ‖|f|²‖_2 ≤ k(1+R)^{1/2}‖f‖² the total is ≥ (10/16)T‖f‖². The constants are chosen in the order T, η_0 (without A), δ, N, ε, D. ∎

**2. One dimension bound for all large subsets (Lemma 4.3).** φ_i approximates 1_(Z_i) in L⁴ up to η_0/2 with ‖H_(φ_i)‖_4 ≤ A. If Z' ⊂ Z and μ(Z∖Z') ≤ η_0²/16, then ‖1_(Z'_i)−φ_i‖_2 ≤ η_0 for almost all i. So Proposition 3.1 applies to Z'_i with the same φ_i, and D depends on Z only. An orthonormal system of D+1 elements of V(Z') would give for almost all i a space of dimension D+1 on which ∫_(Z'_i)|g|² ≤ ¼T‖g‖². This contradicts the last statement of Proposition 3.1.

**3. Shifts (Proposition 5.1).** Let Z be the largest approximable zero set of f ≠ 0, 0 < μ(Z) < 1. With Y_1 = Z, choose t_n such that μ(Y_n∖(Z−t_n)) = c exactly, Y_(n+1) = Y_n∩(Z−t_n). The function t ↦ μ_i(Y_n∖(Z_i−t)) is continuous, 0 at t = 0 (as t_0 = 0 gives Y_n ⊂ Z termwise), and has the mean μ_i(Y_n)(1−μ_i(Z_i)) → μ(Y_n)(1−μ(Z)) ≥ ½μ(Z)(1−μ(Z)) ≥ 2c. So the value c is attained on a connected group. After D steps μ(Z∖Y_(D+1)) = Dc ≤ κ, so the D+1 translates τ_(t_n)f ∈ V(Y_(D+1)) are dependent; the last one that occurs is a combination of the earlier ones and vanishes on Y_n. So f vanishes on Y_n+t_n ∈ B, hence Y_n+t_n ⊂ Z and μ(Y_n∖(Z−t_n)) = 0 ≠ c. ∎ The proof needs only that B is closed under translates, finite intersections and unions and limits; this is why the class ℰ(A) must control ‖H_φ‖_q for all even q and not only for q = 4.

**4. The zero set is approximable if the Λ(q)-constants are O(q).** For even q, ‖H_(f_i)‖_q ≤ aq. The moments give E e^(λ|f|) < ∞ for λ < 1/(ae) in the limit distribution ρ, so polynomials in x² are dense among even functions in L^q(ρ). An even polynomial P(|f_i|) is a trigonometric polynomial with ‖H‖_q ≤ Σ|p_n|(2naq)^(2n), independently of i. So all sublevel sets {|f_i| ≤ θ} with ρ({θ}) = 0 are in B, and so is their decreasing limit Z. It has μ(Z) ≥ m, because |f_i| ≤ θ on E_i up to measure θ^(−2)/i, and f = 0 on Z because ∫_Z|f|² ≤ θ² for all θ. This does not use any property of the sets E_i.

**5. From the Sidon constant to the hypotheses of Theorem 1.2(a).** S → ‖f‖_q ≤ Sq^{1/2}‖f‖_2 (even q) → #(Λ∩Σ_3(A)) ≤ C#A with C = 2·76²S² → K = ⌈64C³⌉ good sets → R ≤ 2 for each of them (no element of order 3 in Γ) → for k sets: k(K+1) sets with R ≤ 2 and a = Sk^{1/2}. All numbers depend on S and k only, not on G. Independent confirmation of Theorem 1.1: Section 9.3 (if the results of [Wa] are correct) is a different proof without Proposition 3.1.

**6. Random spectra.** If X ⊂ A_n has σ ≤ B log n elements and its largest quasi-independent subset Y has b ≤ ασ elements, then X∖Y lies in the set of the at most 3^b sums over Y. The expected number of such X in A_n with given b, σ is at most n^b3^(bσ)n^(−(1−p)σ) ≤ n^(ασ(1+B log 3)−(1−p)σ) = n^(−(1−p)σ/2), and σ ≥ b/α ≥ 1/α gives n^(−1−B log 3). Sum over at most (B log n)² pairs: O(1/n).

## Attempts to break the statements

- Program `sidon_code_audit2/n132_checks.py` (output in `n132_checks_output.txt`): (3.3) and #(B_i∩B_(i')) ≤ R for 60 random pairs of spectra with R ≤ 3 and three kinds of φ; "good ⇒ R ≤ 2" for some 2300 random good sets of integers (the bound 2 is attained, for example by {1,3,5}); Example 9.1 for q = 5, 7, 11, 13, 17; (8.1) for θ_j = 3^j, q = 4, 6, 8 (largest quotient 0.06); R(Λ_1) = R(Λ_2) = 1 for the incidence graphs of the planes over F_2, F_3, F_5, while R of the union is 3, 4, 6; R = 10 for all sums θ_a+θ_b, a ≠ b, of 12 elements (Issue 1). Nothing contradicts the text.
- Theorem 1.1 without connectedness: false (Section 9.2). With R(Λ) in place of the Sidon constant on groups without elements of small order: false (Example 9.1). Theorem 1.2(b) without control of the majorant: this is Nazarov's question. Corollary 1.4 for p = 1: false. So the hypotheses are used where they are needed.
- Theorem 1.2(b), k = 2: Λ_2 = Λ_1+1, and Λ_1, Λ_2 with many equal cross differences: Step 1 of Proposition 3.1 does not use a bound for the multiplicity of cross differences; I looked for a hidden use and found none (the blocks j ≠ l enter only through M*M, whose indices v, v' lie in one Λ_j, and through B_i∩B_(i'), which uses R(Λ_l)).

## Two remarks

1. *What is answered.* N132: yes for two spectra with bounded Sidon constants, for unions with Λ(q)-constants O(q), and for every union if E lies in one class ℰ(A); the question itself (already two B₂-sets, μ(E) ≤ ½) stays open, and the paper and the sheet say so. N233: yes for polynomials with at most B log n terms; open for more terms. N127: a uniform estimate without a rate for Sidon sets; no implication of the conjecture is decided. The texts claim no more than this, apart from Issue 1.
2. *Novelty and credit.* A search (uniform constants, strictly 2-associated sets, small-ball estimates for Sidon series) gave only results with constants that depend on E: Bonami 1970, Déchamps-Gondim 1972, Miheev 1975, Fournier 1987, Hare 1988 and 1994. I found no earlier uniform estimate for Sidon sets. The credits in Sections 1.2, 1.5 and 1.6 are fair.
