Curated by Paata Ivanisvili

# Paper audit 1: `heat-smoothing-reversible-chains` (N213, heat smoothing on spectral subspaces of reversible Markov chains)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 4, cosmetic 3 (Section 6). All theorems, propositions, lemmas and corollaries are true as printed, with all constants, and their proofs are complete.

- `main.tex` md5 956861aad014f791fce840cf5cf25122 (version 0.95, 14 pages). Start: Thursday 31 December 2026, 1:03 AM PT. End: 1:24 AM PT. **Status: FINAL.** Automated reader, not a referee.
- **The three points that nobody else had read are correct:** Proposition 7.6 (Section 2.1 below), the lower bound of Theorem 1.3 with ω_p and a_p = (p−1)(p−2)/(9p³) (Section 2.2), Theorem 7.4 in the sharp form (Section 2.3).
- The minor corrections concern one sentence on the literature and three sentences that conclude a little more for the cube or for Gauss space than was proved. No theorem, proof or number has to be changed.
- I did not see a report of the second auditor.

## 1. Statements

| Statement | Verdict | Corrections |
|---|---|---|
| (1.2), (1.6)–(1.8) | VALID | – |
| Theorem 1.1, Lemma 2.1, Remark 2.2 (with its numbers) | VALID | – |
| Theorem 1.2, Lemma 3.1 | VALID | – |
| Theorem 1.3(a), lower bound; Lemmas 4.1, 4.2, 4.3 | VALID | – |
| Theorem 1.3(a), upper bound; (4.2)–(4.5), finite chains | VALID | 7 |
| Theorem 1.3(b) | VALID | – |
| Theorem 1.4, Corollary 1.5 | VALID | 5 (notation) |
| Remark 5.1 | VALID WITH FIX | 2 |
| Theorem 1.6 | VALID | – |
| Theorems 7.1, 7.2, Proposition 7.3 | VALID | – |
| Theorem 7.4 | VALID, with [GS, Theorem 1.4, Lemmas 3.1, 3.3, (3.1)] | 4 (use for all functions) |
| Theorem 7.5 and the example | VALID, with [GS, Theorem 1.1(a)] | – |
| Proposition 7.6 and the converse for commuting involutions | VALID | – |
| Remark 7.7 (density, 0.023, finite quotients) | VALID | – |
| Proposition 7.8, (7.2), text on low eigenvalues | VALID | – |
| "Hence a certificate for p = 4 …" (after Proposition 7.8) | VALID WITH FIX | 3 |
| Section 1.4 (literature) | VALID WITH FIX | 1, 6 |

## 2. Proofs (derived again from the printed text; first the three points that nobody else has read)

### 2.1 Proposition 7.6 (non-commuting involutions): correct

| Step | What I derived | Result |
|---|---|---|
| rational data | π(x) = β^\|x\|, w = β^(x+1), β/2, β^(M+1)/2 are rational for rational β; c' = c, since C = 0 | correct |
| the count | y ∈ Y_x has m_{x'} partners in Y_{x'}, each transposition r_{xx'} times: Nf(y) = ½Σ m_{x'} r_{xx'}(f_X(x)−f_X(x')) and m_{x'} r_{xx'} = kl·w(x,x')/π(x) | correct, ½kl·N_X f_X |
| measure | Σ_Y F = kΣ_x π(x)F_X(x), so I_p(f) = ½kl·I_p(f_X), and d = ½kl·d_X | correct |
| converse for commuting σ_i | flipping x_i multiplies ∏_{x_j=−1}σ_j by σ_i in both cases, so E_i^cube F_y = (E_i f)_y; the mean over y preserves both sides | correct |

### 2.2 Lower bound of Theorem 1.3 (exponent ω_p): correct

| Step | What I derived | Result |
|---|---|---|
| Lemma 4.1 | 1−AB has only the powers L+1,…,2L; Σ_{j≤L} C(L−1+j,j) = C(2L,L); hk ≥ (L+1)t/(2L) | correct |
| Lemma 4.2 | conj(d/dt w_p)·h = \|w\|^(p−2)\|h\|²(p/2+(p−2)/2·e^{iα}), α = 2arg(w̄h); the disc lies in the cone of half-angle arcsin(1−2/p) = π/2−θ_p | correct, with the full angle |
| Lemma 4.3 | \|U\| ≤ 8^L·8^(−2L) on the rays for ϱ ≥ ϱ_0; ω(T) = (2/π)arctan((T/ϱ_0)^{π/2θ}); (3L log 2)·½·min{1,r} ≥ log 2 for r ≥ 2/(3L); 4 log 8 = 8.318 < 9 | correct |
| the exponent | 1−2θ_p/π = (2/π)arcsin(1−2/p) = ω_p, cos θ_p = 1−2/p | correct |
| (4.1) | I−P_T has the symmetric weights π(x)P_T(x,y); ½ ≤ 2T·p²/(4(p−1))·I_p(f), T = 9pL^{ω_p}/((p−2)λ_1), so a_p = (p−1)(p−2)/(9p³) | correct |

### 2.3 Theorem 7.4 (Gauss space, sharp form): correct

| Step | What I derived | Result |
|---|---|---|
| quotations | [GS], final version 1.0 (main.tex md5 554533c8…): Theorem 1.4 (convexity for every polynomial f ≢ 0 with complex coefficients), Lemma 3.1 (F ≤ log‖f‖_p), Lemma 3.3 (F(τ) ≥ log‖P_{pτ/2}f‖_p), (3.1); r = p' | as used |
| (7.1) | both bounds tend to log‖f‖_p for τ → 0; the convex F has F'(0+) ≥ −(p/2)I_p(f) | correct |
| the time change | u(τ) = t gives e^{2τ} = 1+(2/r)(e^{2t}−1), 2/r = 2(p−1)/p, exponent (p/2)·τ = (p/4)log(…) | correct |
| ∂_τ w, D_j | A' = B' = x, so ∂_τ w = (x/2)Δw = 2xΣ∂∂̄w; D_j w = −ζ_j w because 1+x = 2A, 1−x = −2B | correct |
| J' | −ru'Re∫Q^{r/2−1}K̄NK w + 2xΣ∫∂∂̄Q^{r/2} w gives the printed braces; u' = rx/(rx+2−r), (1−u')xr/2 = u'(1−r/2) = x r(2−r)/(2(rx+2−r)) | correct, J' ≥ 0 |
| entire K | \|K_σ\|² ≤ C exp((2/r)σ²φ+C\|ζ\|), so some λ with (2/r)σ² < λ < 2/r; density in L²(e^{−φ}) by (3.1), since A > 1 gives K ∈ L²(γ); Hölder with λr/2 < 1; dominated convergence because rA > 1 | correct |
| second inequality, p/2 | Bernoulli with b = 2(p−1)/p ≥ 1; a constant C for all t gives I_p ≥ d/C, so C ≥ p/2 | correct |

### 2.4 All other statements

| Statement | Remarks to my derivation | Result |
|---|---|---|
| (1.6)–(1.8) | Cauchy–Schwarz; the case a > 0 > b with Young's inequality | correct |
| Theorem 1.1, Lemma 2.1 | (2.1) at x = 1 and x = M; Θ(g) = (β−1)(β^m+1)/(β^m−1); κ = 1/2−1/p; eigenvalues in (1,1+δ); Riemann sums with the majorant 2max\|G\|β^{−x/2} | correct |
| Theorem 1.2, Lemma 3.1 | W = v'²/4−v''/2 ∈ [0,1]; annihilator of Z; C_p = (p−1)α_p^{−2} does not depend on D; k_m''(0) = 0, so the odd extensions are C²; F = 0 for t²+1/4 > D | correct |
| Theorem 1.3(b) | e^{−5/2}(8e^{−5/2})^L < 0.054 | correct |
| Theorem 1.3(a), upper bound | (4.2)–(4.5); Σ_{j>n}\|b_j\| ≤ (ℓ/π)e^{V+hℓ−πn/ℓ}; ∫_0^2 log(1+x²)dx = 1.433 < π/2; finite chain = even functions of Section 2 with x = k+1 | correct |
| Theorem 1.4 | Farkas; (5.2); compactness: the two families of forms determine g because the λ_i are positive and different; inverse limit; Markov–Kakutani | correct |
| Corollary 1.5 | N+ε(I−E), rational eigenvalues, common denominator; strict inequality is stable | correct |
| Theorem 1.6 | (6.2), N̂û = ((N+a)u)^, both Hölder steps, 2^{1+p−q} | correct |
| Theorem 7.1 | block variables, continuity in a, separation with a ≥ 0 | correct |
| Theorem 7.2 | tensor powers; h ≠ 0 for large m, so k_0 ≤ nm; q_1 = 1+e²(p−1) | correct |
| Proposition 7.3 | symmetrization of f^{p−1}P_t f; Jensen | correct |
| Theorem 7.5 and example | sgn ψ = sgn ψ_t; law of η_iψ_t(g_i); x cos x ≤ sin x; C w² ≤ π²/4+1 = 3.47 | correct |
| Remark 7.7 | recurrence of φ_θ; M_k = q_k(A); strip κ < (1/2−1/p)log 2; ½(3−2^{1/4}−2^{3/4}) = 0.06450, 0.0645/2.9142 = 0.0221 | correct |
| Proposition 7.8 and the text after it | ℓ_+−ℓ_− = 4√β; (NH)(1), (NH)(2), (N²H)(1) = β−7+5/β; ℓ_−⁴Σβ^xH² ~ (β−1)³ | correct |

## 3. Own tests (`AUDIT_paper_1_code/`; they prove nothing)

| Test | Result | Control |
|---|---|---|
| Proposition 7.6, exact rational arithmetic, 6 random chains | Nf = ½kl·N_X f_X exactly | – |
| Lemma 4.2, p = 2.5, 3, 4, 8, 6000 complex functions | norm never above 1 at arg z = θ_p | θ_p+0.12: norm above 1 for every p |
| Theorem 1.6, 6000 chains, both claims | at most 0.70 of the bound; identity N̂û = ((N+a)u)^ up to 10⁻¹⁴ | – |
| Proposition 7.3, (1.5), (1.6) | no violation | p = 2: equality in (1.5) |
| Theorem 7.4, p = 2 to 10, 24 000 polynomials | both inequalities hold; equality for p = 2 | – |
| ‖e^{uN}K‖_r ≤ 𝒩_τ(K) in its proof | smallest quotient 1.000000 | 1.15u in place of u: 0.01 |
| Lemma 3.1: dist(g,Y)/‖g‖ for R = 3 to 11 | p = 4: 0.989 to 0.998 for D = 3 (increasing), 0.948 to 0.958 for D = 10; the proof gives the limit 1 | p = 2, D = 10: about 0.72 |
| Remark 2.2(b), bases in high precision | 0.5763, 0.4859, 0.4421, 0.4167; limit value 0.3923 | – |
| Section 4.4 for p = 3, 4, 6, ℓ ≤ 80 | all bounds (a), (b), (c); I_p stays bounded, I_p/λ_1 decreases (p = 6: 0.68 to 0.43) | – |
| Correction 3 (even integers as eigenvalues) | positive rates, product rule and parity, unchanged quotients | denominators too small: rates become negative |

The programs in `code_draft/` run and agree with STATUS.md.

## 4. Quotations

| Source | Opened | Result |
|---|---|---|
| [MN14] Lemma 5.4, Remark 5.5; [HMO17] Conjecture 1.1, Theorems 1.3, 1.17, 1.18, Proposition 5.5 | arXiv | right; (1.5) is Theorem 1.18 (correction 6); the remark after Theorem 1.3 covers all symmetric Markov semigroups |
| [HI26] Theorem 1.1; [Cort26] Theorems 1 and 5 | arXiv, hexagonmath.org | right |
| [EI20] Theorem 11, [IN22] | arXiv | right, but only for p < 4+2√2 (correction 1) |
| [GS] (version 1.0, md5 554533c8…), [OL] (version 1.1) | repository | right, also the constant 1/75 and "for all f in L^p" in [GS, after Theorem 1.1] |
| [LP95] Corollary 3.2 | text of a copy | same sector, contractive; the printed title is "Analyticity of submarkovian semigroups", as in the paper |
| [MRSS04] Theorem 3.4, [Str83] Section 6, [CMS00] Theorem 1.2 | text of copies | right; see optional change 3 |
| [CS74], [DST88], [Kes59], [Mey84], [BGL14], [Tur84] | not opened | data of the first four agree with the registry; Lemma 4.1 is proved in the text |

A short search found no earlier statement of Theorem 1.1 or of its consequence for heat smoothing.

## 5. Abstract, introduction, form

- Every sentence of the abstract and of Section 1 was read again after the proofs. Apart from corrections 1, 4, 5 and 6 all of them follow from the theorems. The text says clearly and in several places that the cube stays open for p > 2.
- First page, `pdfauthor`, sentence on the generation of the proofs: as required. No names of companies or products elsewhere, no e-mail addresses. 18 references, all cited.
- Own build: 14 pages, no warnings. With all corrections of Section 6: 15 pages, no warnings, all 54 numbers unchanged.

## 6. Necessary changes (every old text occurs exactly once)

**1** (minor). Section 1.4, "The cube, p > 2", line 132. Not true for all p > 2. In [EI20, (24)] the exponent of t is π/θ_p with θ_p = 2arcsin(2√(p−1)/p), and this is less than 2 only for p < 4+2√2 = 6.83. [IN22, p. 3] says the same: for p > 4+2√2 "better bounds are available due to Meyer".

Old:

```latex
Better exponents of $t$ follow from complex hypercontractivity, see
```

New:

```latex
For $p<4+2\sqrt2$ better exponents of $t$ follow from complex hypercontractivity, see
```

**2** (minor). Remark 5.1, line 403. The conclusion does not follow as printed. (1.3) for all pairs on cubes gives (1.3) everywhere, but a field as in (F) needs also (1.4) at every point. For the cube it would be sufficient that (1.4) is true in the mean, that is E⟨Λz,g(z)⟩ ≥ cdE|f|^p, and Corollary 1.5 does not exclude this. With (1.4) as a pointwise hypothesis the remark is correct.

Old:

```latex
So a field $g$ which depends only on $z(x)=(f_\lambda(x))_\lambda$ and satisfies \eqref{eq:F1} for all pairs $z(x)$, $z(x^{(i)})$ which occur on cubes is a field as in \textup{(F)}, and by Corollary~\ref{cor:nofield} it cannot give the linear rate for the cube. In fact, if
```

New:

```latex
So let a field $g$ depend only on $z(x)=(f_\lambda(x))_\lambda$, and suppose that \eqref{eq:F1} is true for all pairs $z(x)$, $z(x^{(i)})$ and \eqref{eq:F2} for all values $z(x)$ which occur on cubes. Then $g$ is a field as in \textup{(F)}. By Corollary~\ref{cor:nofield} there is no $c>0$ for which such fields exist for all finite sets of positive integers. So pointwise estimates of this kind cannot give the linear rate for the cube. In fact, if
```

**3** (minor). Section 7.5, after Proposition 7.8, line 574. The conclusion is meant for the cube, where all degrees are integers and the product rule has also the parity j ≡ a+b mod 2. The eigenvalues of the walks are real numbers, so a certificate that uses integers or the parity is not excluded by Proposition 7.8 as printed. The gap is closed by the argument of Corollary 1.5. (Proof checked; test: `integer_product_rule.py`.)

Old:

```latex
Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,
```

New:

```latex
In Proposition~\ref{prop:rule} all eigenvalues of $N$ can also be even integers; then $j\equiv a+b$ modulo $2$, as on the cube, but the chain is no longer a walk on a cycle. Indeed, for $j\ne0$ the proof gives the strict inequalities $|a-b|<j<a+b$. So they remain true if we replace $N$ by $N+\eps(I-\E)$ with a small $\eps>0$ and each positive eigenvalue by a sufficiently close rational number, as in the proof of Corollary~\ref{cor:nofield}, and then multiply all eigenvalues by twice a common denominator. The eigenfunctions do not change, so $j=0$ still occurs only for $a=b$.

Hence a certificate for $p=4$ that uses only the eigenvalues of $f$,
```

**4** (minor). After Theorem 7.4, line 507. Section 1.3 and Section 7.2 say that the statement is true in Gauss space "for all functions", but the theorem is proved for polynomials only. One sentence closes this: a dense subspace of the domain that is invariant under the semigroup is a core, and I_p is continuous for the graph norm.

Old:

```latex
For $t\to\infty$ the first inequality contains the bound
```

New:

```latex
The polynomials are dense in $L^p(\gamma)$ and invariant under $P_t$, so they are a core of the generator $N$ in $L^p(\gamma)$. Hence the theorem is true for all $f\ne0$ in the domain of $N$ in $L^p(\gamma)$. For $t\to\infty$ the first inequality contains the bound
```

**5** (cosmetic). Theorem 1.4, line 98. The notation a_p = |a|^{p−2}a is defined for functions only (Section 1.1), and in Theorem 1.3, directly before, a_p is a constant.

Old:

```latex
and put $s(z)=z_1+\dots+z_L$ and $\Phi(a,b)=(a-b)(a_p-b_p)+C(|a|^{p/2}-|b|^{p/2})^2$ for $a,b\in\R$.
```

New:

```latex
and put $s(z)=z_1+\dots+z_L$ and $\Phi(a,b)=(a-b)(a_p-b_p)+C(|a|^{p/2}-|b|^{p/2})^2$ for $a,b\in\R$, where $a_p=|a|^{p-2}a$.
```

**6** (cosmetic). Section 1.4, reference for (1.5), line 130. Inequality (1.5) is literally [HMO17, Theorem 1.18]; Theorem 1.17 is the equivalent statement for the semigroup, and Proposition 5.5 concerns infinite spaces, with another form of the constant.

Old:

```latex
see \cite[Theorem~1.17 and Proposition~5.5]{HMO17}; so the linear rate holds
```

New:

```latex
see \cite[Theorem~1.18, and Theorem~1.17 for the semigroup]{HMO17}; so the linear rate holds
```

**7** (cosmetic). Section 4.4, choice of j_0, line 323. The functions e_j are defined for j ≥ 1 only. For small ℓ (for example p = 4, ℓ = 10) the nearest integer is 0.

Old:

```latex
Let $j_0$ be an integer for which
```

New:

```latex
Let $j_0\ge1$ be an integer for which
```

## 7. Optional changes

1. **Theorem 1.3(a) for p near 2.** Lemma 4.3 may be used with every θ ≤ θ_p. For θ = π/2−1/log(eL) we have L^{1−2θ/π} < e^{2/π} and cos θ ≥ (2/π)/log(eL), so c_p(L) ≥ (p−1)/(27p² log(eL)) whenever arcsin(1−2/p) ≤ 1/log(eL). So a_p → 0 for p → 2 comes only from the choice of θ.
2. **Theorem 1.3(b).** For 1 < r < ∞, r ≠ 2, the proof of (a) gives the time 9L^{ω_r}/(d|1−2/r|), ω_r = (2/π)arcsin|1−2/r|, which is shorter for large L. For r < 2 use that P_z is contractive on L^r in the same sector, by duality.
3. **Credit.** After "cannot vanish on an interval" (line 134) add "(for symmetric spaces this is noted in \cite[Section~6]{Str83})".
4. **Constants a_p, A_p** in Theorem 1.3 and in the abstract: other letters would avoid the conflict with a_p = |a|^{p−2}a.
5. **Remark 7.7 without residual finiteness.** On the ball B_j about the unit let τ_i(x) = xs_i if xs_i ∈ B_j, and τ_i(x) = x otherwise. These are involutions, s_i ↦ τ_i defines a homomorphism of Γ to the permutations of B_j, and a reduced word of length at most j moves the unit to its own value. So the ball of radius ⌊j/2⌋ is embedded in the finite image.
6. **Remark 2.2(b):** "about" → "at most about", because the values come from a numerical minimization.

## 8. Not checked

The proofs of [GS] and [OL] (final papers with their own audits) and the sources marked "not opened" above. The sheet N213 was not part of the task.
