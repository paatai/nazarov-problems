Curated by Paata Ivanisvili

# N130, paper/one-sided-uncertainty-distribution (version 0.9): paper audit 1

Started: Tue Dec 29 11:40:05 PM PST 2026. Finished: Tue Dec 29 11:54:37 PM PST 2026.

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue, 2 minor, 6 cosmetic. No theorem, constant or proof has to be changed.

**Read:** `paper/one-sided-uncertainty-distribution/main.tex`, md5 cf5b91ef9244fdb29a5f2a1a73fc8198 (593 lines, 12 pages), branch at 2fa3287e9; the PDF of the branch has the same text as my own build (no warnings except three "Token not allowed" lines for bookmarks). Also read: STATUS.md, sheet N130 (md5 897a5f1aec6d38ec01bc03bc3a169449), the theorems of the three companion papers. I did not open the report of the other auditor.

## 1. Statements

| Statement | What I derived again | Verdict |
|---|---|---|
| (1.2), Nazarov, Cor. 2.3 | form ∫_a^∞Φ²+∫_b^∞Ψ² ≥ (1/130)e^{−66ab}‖f‖²; same in the project's record of the author's file and in three other papers | VALID as quoted |
| Theorem 1.1 | C_* = 5/c, M_k = ½exp(C_*a_kb_k); c(C_*a_kb_k−log 2) ≤ 4a_kb_k is false for large k. a_k and b_k are independent sequences, only k → ∞ is a limit | VALID |
| Theorem 1.2 | see Section 2, C | VALID |
| Corollary 1.3 (a), (b) | (b) Ba^p = B′b^{p′} = s, C_*ab = ϑs, ϑ < 1, exp(e^{ϑs}−e^s) → 0; (a) ab = o(s). The factor 2 in Φ² = O(exp(−2e^{Bt^p})) absorbs the constant | VALID |
| Theorem 1.4 | see Section 2, B; C_2 = 17 | VALID |
| (Q1) ⇒ (Q2) ⇒ (Q3); "4π² is best" | choice of a, b as in Corollary 1.3; SOU, Theorems on lower bound and sharpness | VALID |
| (2.1), (2.2) | (1/π)∫t^{−1/2}/(1+t²)dt = 1/√2 | VALID |
| Lemma 2.1 | ω^{−ω}(1−ω)^{−(1−ω)} ≤ 2; the case ω = 1; p^{ω−θ}r^{1−ω} ≤ (p+r)^{1−θ} | VALID |
| Lemma 2.2 | ω_{iy}(E) ≤ 1/32, 15/32 > 7/16, Hölder 16/7 and 16/9 | VALID |
| Lemma 2.3 | orientation, vertical sides r_j → ∞, T → ∞, η → 0 | VALID |
| Theorem 2.4 (corona, sequences) | Treil–Wick, arXiv 1208.3410, (1.1): infinitely many functions, 1 ≥ Σ\|f_k\|² ≥ δ², Σg_kf_k = 1 (no conjugation), δ ≤ 1/2, ‖g‖ ≤ Cδ^{−2}log(1/δ) ≤ C_0δ^{−3} | VALID (issue 3) |
| Proposition 3.1 | see Section 2, A; final constant 17C_4 | VALID |
| Proposition 4.1 | 1/2−1/(2π) = 0.3408 > 1/3; \|v̂(ξ)\| = B\|W(ξ−iη)\|; 6Bε^{7/48}+2Bε^{1/3} ≤ 8Bε^{7/48}; B ≤ ε^{−0.0629}; 0.0828 > 1/14 | VALID |
| Remark 5.1 | same count of steps for every good point | VALID |
| (6.1) | \|{\|f\| ≥ f*(a)}\| ≥ a if f*(a) > 0; f* ≤ Φ | VALID |
| Remark 7.1 | g = conj f̂, ĝ = conj f | VALID WITH FIX (issue 1) |
| Remark 7.2 (new) | tail ≤ e^{−2πs²}; ⟨f,ψ⟩ = ⟨f_1,ψ⟩; 0.99−4·0.05 = 0.79; holds for every constant C_2 | VALID |
| Remarks 7.3, 7.4 | heuristic text, correct; see optional 1 | VALID |

## 2. The deciding steps, derived again

**A. Proposition 3.1.** After the dilation |Σ| ≤ 1/64 and |E| ≤ 2/75.
– *Multiplier.* σ = |Σ_L| ≤ L|Σ| ≤ 1/32; mean of log|q_L| = −mσ+(1−σ)·mσ/(1−σ) = 0, so q_0 = 1 is possible; |q_L| ≤ e^{m/31} = K. On Σ the multiplier is ε, outside of Σ it is ≤ K: ‖r_L‖² ≤ (K²+1)ε².
– *Outside of e_L.* x < 0, k ≥ 1, x ∉ E+kL give x−kL ∈ ℝ_−∖E. Only values of u to the left of x are used; so no condition on u over ℝ_+ is needed. u−A_L = r_L−(T_Lu_0−u_0) there: ≤ 2(K+1)ε.
– *(3.4).* |{L ∈ [1,2]: x−kL ∈ E}| = |E∩[x−2k,x−k]|/k; the sum of 1/k over τ/2 ≤ k ≤ τ is ≤ 3/2 (equality for τ = 2; ≤ 1/2+log 2 for τ > 2). Integration against P_z gives the bound for *every* z. The good L depend on z; this does no harm, because only ∫e^{−2mω_z(e_L)}dL ≥ e^{−2mγ} is used. |e_L| may be infinite; O_L exists nevertheless.
– *Gluing.* ‖g‖ ≤ C_0max(8,ε^{−3γ}) ≤ 8C_0ε^{−3γ}. On e_L the factor |O_L| = ε pays for the bad bound ‖u−A_L‖ ≤ 2K: 16K²ε²+4K²ε² = 20K²ε², √20 < 5. Exponents: 3/25+1/31 = 0.1523 ≤ 0.153, 1−0.1523 ≥ 0.847, 7/16·0.847−9/16·0.153 = 0.2845.
– *Boundary values.* g, F ∈ H^∞(𝓗), J ∈ H²(𝓗) have strong limits a.e.; Fubini and a subsequence identify the limits of F and J with (O_L(x)), (O_L(x)A_L(x)). Correct.

**B. Theorem 1.4.** φ(x)−φ(x−s) = 16|E∩(x−s,x)|−s, so good points are the points of the running minimum of φ; a component I has φ > φ(x_I) inside, so |I| ≤ 16|E∩I|. For x_0 = −∞ the set Y_0 is not empty. In a dense step x_* ∉ I, so sup I ≤ x_* belongs to 𝒢. Two consecutive steps use more than c_5/b of |E|, so N ≤ 1+2ab/c_5, also if E has infinitely many pieces (own test on 400 random sets). The hypotheses of 3.1 and 4.1 hold for f_i = f1_{(x_i,∞)} with ε_i = ε+μ_i, because P_− of the part that was cut off has norm μ_i. M_i ≥ 14^{−i}M−(14/13)log C_3; M ≥ 14^N(4log C_3+6400ab) keeps M_i ≥ 3200ab. f_1 = P_−(f1_{(−∞,−X)}) on (−∞,−X).

**C. Theorem 1.2, order of the limits.** a_kb_k < c_0log M_k and 2C_1c_0 = 1/2 give M_k′ ≥ M_k^{1/2}; a_k, b_k ≤ log M_k because both are ≥ 1. η_k = b_k(M_k′)^{−1/2} → 0, η_kX_k ≤ C_2a_kb_k(M_k′)^{−1/2} → 0, θ_kM_k′ = ¼(M_k′)^{1/2} → ∞. So on a *fixed* compact I ⊂ ℝ_− all four terms tend to 0 for k → ∞; there is only one limit, and nothing is interchanged. It does not matter whether a_k or b_k stays bounded. Step 2: M_kθ_k′ ≥ ¼M_kmin(1,y/(|x|+log M_k)) → ∞. The general f: log(M+log‖f‖) ≥ ½log M for large M. Theorem 1.1 follows from Theorem 1.2 along the sequence (a_k,b_k) of its hypothesis (1.4).

## 3. Own tests (short programs)

Sum over k: supremum 1.5 at τ = 2. Mean of ω_z(e_L) over L for 40 random sets with 1 to 7 pieces, 120 points z: at most 0.63·(3/2)|E|. Lemma 2.1 and Lemma 2.2 (E empty) for 300 random rational functions of H²: quotients ≤ 0.68 and ≤ 0.35. Remark 7.2: tails for a = 2, 3, 5 below e^{−2M}. No violation.

## 4. Issues with exact replacement texts (lines of main.tex)

**1. Minor. Remark 7.1, line 540.** (1.7) alone is not enough; ‖f‖ ≤ 1 and M ≥ exp(C_1(1+ab)) are needed, too. Replace
```latex
under the hypothesis \eqref{eq:hypR} there is $h\in L^2(\R)$
```
by
```latex
under the hypotheses of Theorem~\ref{t:R} there is $h\in L^2(\R)$
```

**2. Minor. After Theorem 1.2, line 100.** The reason is incomplete: (1.6) contains A_f and B_f, and "f is far away from ℝ_−" makes only A_f small. Replace the first sentence by
```latex
The number $M(f)$ must depend on $f$, because $f$ and $\hat f$ can both be concentrated far away from $\Rm$: for $f(x)=2^{1/4}e^{-\pi(x-r)^2+2\pi irx}$ with $r>0$ we have $A_f(M)=B_f(M)=0$ for all $M\le\pi r^2$.
```
(|f̂(ξ)| = 2^{1/4}e^{−π(ξ−r)²}, and both integrals over ℝ_− are ≤ ½e^{−2πr²}.)

**3. Cosmetic. Theorem 2.4, line 235.** Step 6 of Proposition 3.1 uses C_4 = 8C_0 ≥ 1 (ε+5C_4ε^{0.847} ≤ 6C_4ε^{0.847}). Replace `There is an absolute constant $C_0$` by `There is an absolute constant $C_0\ge1$`.

**4. Cosmetic. Section 1.4, line 138.** The power of e^{−M} is not fixed, it depends on ab, see (1.8). Replace
```latex
``tiny'' means at most a fixed power of $e^{-M}$.
```
by
```latex
``tiny'' means at most $e^{-c'M}$, where $c'>0$ may depend on $ab$.
```

**5. Cosmetic. Section 1.4, lines 146 and 148.** The integral can be small; it is at least a small power of e^{−M}. Replace `\int_\ell^{2\ell}|O_L(z)|^2\,dL\ \text{ is not small, for all }z .` by
```latex
\int_\ell^{2\ell}|O_L(z)|^2\,dL\ge\ell\,e^{-cM}\quad\text{for all }z\in\Cp,\ \text{with a small }c .
```
and `So there are analytic functions $g_L$ of moderate size with $\int g_LO_L\,dL=1$` by `So there are analytic functions $g_L$ with $\int g_LO_L\,dL=1$ whose size is at most a small power of $e^M$`.

**6. Cosmetic. Section 1.3, line 133.** Theorem C of [SHARP] is (Q1); (Q2) is the corollary after it. Replace `and \cite[Theorem~C]{SHARP} for (Q1) and (Q2)` by `and \cite[Theorem~C]{SHARP} for (Q1), and so for (Q2)`.

**7. Cosmetic. Section 1.3, line 125.** Replace `for the corresponding quantities. We expect` by `for the corresponding quantities and all large $M$. We expect`.

**8. Cosmetic. Section 7, line 563.** c log M is not ≥ 1. Replace `Let $\rho:[1,\infty)\to[1,\infty)$ be` by `Let $\rho:[1,\infty)\to[0,\infty)$ be`.

(All replacements were applied to a copy: it compiles, 12 pages, no overfull boxes, no undefined references.)

## 5. Optional improvements

1. *Remark 7.3 can be made precise.* Section 6 uses only a_kb_k/M_k′ → 0, if one takes η_k = (b_k/(a_kM_k′))^{1/2}: then η_k ≤ η_ka_k = (a_kb_k/M_k′)^{1/2} → 0 and M_k′η_k/b_k = (M_k′/(a_kb_k))^{1/2} → ∞. So if Theorem 1.4 were true with M′ ≥ M/2 for all M ≥ C(1+ab)^s, then (1+A_f(M))(1+B_f(M)) ≥ cM^{1/s} would follow, for s > 1. With M_{i+1} ≥ M_i−CM_i^{1/2} this is s = 2.
2. Sources of Theorem 2.4: a book reference with a complete proof for sequences would help, for example N. K. Nikolskii, *Treatise on the shift operator*, Springer 1986, Appendix 3 (named for this purpose in arXiv math/0702754; I did not open the book).
3. Corollary 1.3 (a): "p, q > 1" follows from 1/p+1/q < 1 and can be deleted.

## 6. Credits, introduction, formal points

- The two sentences of the quotation agree word for word with the project's record P005 of the author's file (draft lines 2339–2377), and the omission is marked. Section 1.3 says plainly that Morgan's rates of decrease are not covered. So the introduction does not claim more than the theorems. N92, p. 121: "Хорошего аналога … получить не удается": described correctly.
- Nazarov's translates with a periodic multiplier are credited (Sections 1.4 and Remark 3.2); the corona theorem for sequences is credited to Rosenblum, Tolokonnikov and Uchiyama, in agreement with arXiv math/0409494 and 1208.3410. [KNS, Section 1.1] lists only the theorem on complements of finite measure for two half-lines: correct. Amrein–Berthier is cited without a statement. Companion papers: described correctly (SHARP Theorem C; SOU: e^{−4π²ab+K(a+b)} as lower bound for all f ≠ 0, sharp for a dense G_δ set; OSM).
- Sheet N130: Theorems U, R and Corollary V are Theorems 1.1, 1.2, 1.4 and Corollary 1.3, with the same constants and hypotheses.
- First page, pdfauthor, sentence in the acknowledgments: correct. No company or product name elsewhere, no e-mail address, no undefined reference. Bibliography: 11 entries agree with Crossref, [KNS] and [Mal] with arXiv ([Mal] is on the journal's list of accepted papers, 15 January 2026). Not checked: the pages of [BD], and [HJ].

**Sources that I could not open:** Nazarov's archived file (no answer), Trent 2002, Rosenblum 1980, Tolokonnikov 1981.
