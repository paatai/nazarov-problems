Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES.** Read: `main.tex` of `paper/two-weight-no-finite-certificate`, md5 f6f29bbbcc492bd1411623af73547705, and the PDF, 8 pages. Started 30 December 2026, 12:13 PT, finished 12:28 PT. Fatal 0, major 0, minor 3 (the abstract says more than the theorems in two places; one sentence on [DC]), cosmetic 5.

# Paper audit 1 of 2: `paper/two-weight-no-finite-certificate` (N017)

Rules: briefs/PAPER_AUDIT_BRIEF.md. The report of auditor 2 was not opened. All theorems and proofs are correct as printed, also Theorem 1.6, which had one reader only.

## 1. Statements
| Statement | Result | What I did |
|---|---|---|
| Section 2.1 (independent symbols) | VALID | the relations have real coefficients, so they hold on −V, too; rows 0 and 1 of A are unit vectors |
| (2.1), (2.2), Remark 2.1 | VALID | tr(PG) ≥ tr P and G₁₁ ≥ 1 on the ball; the sum over z needs A > L+n |
| Section 2.3 (restriction to Π) | VALID WITH FIX | Fourier transform of the error term computed; issue 5 |
| **Lemma 2.2** | VALID | see Section 3; tested on a system with annihilators that are not polynomials |
| Theorem 1.2, Corollary 1.3 | VALID | ∫|x|^(−a)dx″ = c|x′|^(n−2−a); exponent > −2 and < 0 |
| Remark 1.4(a), (b) | VALID | (a) with C = C₁; (b) one of the two derivatives is not 0 |
| Lemma 3.1, (3.2) | VALID | g ∈ L¹(dx; C(𝕋^K)), Fejér means; covariance ½Q(ω) |
| Theorem 1.5, both cases, Remark 3.2 | VALID | Laplace transforms for z ↦ zzᵀ and (s,t) ↦ (s²,t²) |
| **Theorem 1.6** and the text after it | VALID | see Section 3 |
| Abstract, Section 1.1 | VALID WITH FIX | issues 1, 2, 3, 6, 8 |
| Sections 1.3 to 1.5 | VALID | issue 7 (language) |

## 2. Issues
Every Old text occurs exactly once; all changes together compile: 8 pages, no undefined references, no overfull boxes, no number changes.

**Issue 1 (minor).** The abstract claims the result for any other homogeneous multiplier operators, and by the definition in Section 1.1 their symbols are only measurable. Corollary 1.3 needs symbols that are smooth on an open dense set, and Section 1.5 says that other symbols are not excluded. (This is point I4(a) of the hostile audit of the source; the abstract does not carry it out.) The sentence after the corollary has the same fault.

1a. abstract, line 43. Old:
```latex
the images of $f$ under any finite number of other homogeneous multiplier operators.
```
New:
```latex
the images of $f$ under any finite number of other homogeneous multiplier operators whose symbols are smooth on an open dense set.
```

1b. Section 1.2, after Corollary 1.3, line 77. Old:
```latex
So for no such operator $T$ on $\R^n$, $n\ge2$, the existence of a certificate with a given finite set of auxiliary operators is a criterion for the two-weight inequality,
```
New:
```latex
So for no such operator $T$ on $\R^n$, $n\ge2$, is the existence of a certificate with a given finite set of auxiliary operators of this kind a criterion for the two-weight inequality,
```

**Issue 2 (minor).** The growth condition (1.5) is missing in the abstract; Section 1.5 says that expressions without it are not excluded. (Point I4(c) of the hostile audit.)

2. abstract, line 43. Old:
```latex
that no local expression $\Phi(x,f(x),Tf(x))$, quadratic or not, whose integral is zero
```
New:
```latex
that no local expression $\Phi(x,f(x),Tf(x))$ of polynomial growth, quadratic or not, whose integral is zero
```

**Issue 3 (minor).** "Only for trivial pairs of weights" is not what [DC] proves for the systems in the plane: [DC, Theorem 1.7] says only that v is bounded on bounded sets. And [DC, Proposition 6.1] is for n = 3; all n ≥ 3 are in Remark 6.2 there.

3. Section 1.1, line 53. Old:
```latex
conditions of this form hold only for trivial pairs of weights. But for $n\ge3$ and the system of all Riesz transforms of order two they are not trivial \cite[Proposition~6.1]{DC}.
```
New:
```latex
conditions of this form hold only for weights $v$ that are bounded on bounded sets, and in the first two cases only if $v\le b\le Cu$ with constants $b,C$. But for $n\ge3$ and the system of all Riesz transforms of order two they hold for some unbounded weights \cite[Proposition~6.1 and Remark~6.2]{DC}.
```

**Issue 4 (cosmetic).** The projection onto a cone Λ satisfies m(−ξ) = conj m(ξ) only if Λ = −Λ, and its symbol is smooth on a dense set only if the boundary has no interior points.

4. Section 1.2, after Corollary 1.3, line 77. Old:
```latex
directional Hilbert transforms, and projections onto finitely many cones in the frequency space.
```
New:
```latex
directional Hilbert transforms, and projections onto finitely many cones $\Lambda=-\Lambda$ with piecewise smooth boundaries in the frequency space.
```

**Issue 5 (cosmetic).** For n ≥ 3 the symbols are only measurable outside of V, so their restrictions to the null set Π have no meaning there.

5. Section 2.3, line 164. Old:
```latex
and let $T_j^\Pi$ be the operators on $\Pi=\R^2$ with the symbols $m_j|_\Pi$.
```
New:
```latex
and let $T_j^\Pi$ be the operators on $\Pi=\R^2$ with the symbols $m_j|_\Pi$. We apply them only to functions in $\cS_{V_\Pi}(\R^2)$; so only the values of $m_j$ on the cone over $V_\Pi\cup(-V_\Pi)$ are needed, where $m_j$ is smooth.
```

**Issues 6 to 8 (cosmetic, language).** A double negation in the abstract; two phrases.

6. abstract, line 43. Old:
```latex
characterizes the two-weight inequality, for no operator $T$ with a smooth homogeneous symbol that is not constant.
```
New:
```latex
characterizes the two-weight inequality for any operator $T$ with a smooth homogeneous symbol that is not constant.
```

7. Section 1.3, last sentence, line 115. Old:
```latex
and here the condition $a>n-2$ comes from.
```
New:
```latex
and this is where the condition $a>n-2$ comes from.
```

8. Section 1.1, line 53. Old:
```latex
This suggests to admit more operators in the vector $F$,
```
New:
```latex
This suggests admitting more operators in the vector $F$,
```

## 3. The points named in STATUS.md
**Lemma 2.2.** Polarization: replace a by e^(iθ)a in f = a+ā; this gives ∫ΣN_jk T_jf conj(T_kg) = 0 for f̂, ĝ supported in the cone Λ. For fixed ξ = λω(φ) the vector ξ+η has the angle φ+δ, tan δ = η·τ/(λ+η·ω). The orders 0, 1, 2 in 1/λ give B(μ,μ) = 0 near η₀, then (η·τ)B(μ,μ′) = 0 and (η·τ)²B(μ,μ″) = 0. Differentiation in φ gives B(μ′,μ′) = 0 where η·τ(φ) ≠ 0. If η₀·τ(φ) = 0, the matrices μ′(ψ)μ′(ψ)* with ψ ≠ φ near φ span a finite-dimensional, hence closed space, which contains the matrix for φ. Correct. A_φ is tempered by (2.2) and has its spectrum in {0}.

**Section 2.3.** With y = x″/R the error has the Fourier transform Σ_l η_l g_jl(ξ′,η/R)f̂₂(ξ′)χ̂(η), which is bounded in C_c^∞. So the cross terms are at most CR^(−1)∫|N|(1+|x′|)^(−L)dx.

**Theorem 1.6.** Hölder with q and p/2 gives ∫hu(1+|x′|)^(−L′)dx < ∞ for L′ ≥ 2L/p, so Theorem 1.2 applies to (hu, gv) for every admissible g, and ∫(gv)dx″ is bounded on bounded sets. If v ≠ 0, take E with c ≤ v ≤ 1/c and |E_x′| ≥ c on E′, and g = α(x′) on E with α ∈ L^q(E′) unbounded; this is possible since q < ∞. Then ∫g^qv dx ≤ C‖α‖_q^q ≤ 1, but ∫gv dx″ ≥ c²α. Correct; C and the auxiliary operators may depend on g. For the Hilbert transform I compared the form of the criterion with Sadosky's Theorem 8.2 (one weight): with f = gω^(1/q) and an iteration of the u-boundedness it is this form.

**Theorem 1.5, Case 2.** (g₁, g₂−s₀g₁) has the covariance diag(α²,β²), 0 < β² < q₁α²; the sum over the four signs gives 4u|s|^p−2v|s₀s+t|^p−2v|s₀s−t|^p ≥ 0.

## 4. Quotations and sources
| Source | Result |
|---|---|
| Nazarov, Treil, Volberg, arXiv:math/9711209, Section 8 | verbatim, right section |
| Nazarov, Treil, Volberg, arXiv:math/0702758, footnote 1 | verbatim |
| Cotlar, Sadosky 1975, Section 5, remark (e) | verbatim ("the most important question is to extend the above considerations to L^p and R^n"; text in a digital library, found with a web search) |
| Cruz-Uribe, Pérez 2002, introduction | verbatim, no proof there |
| Sadosky 2008, Section 8 | opened: criterion in L^p for one weight |
| [DC] Theorem 1.5, Proposition 6.1, Remark 6.2, Section 1.3 | compared with the repository; issue 3 |
| Cotlar, Sadosky 1979, 1983, 1990; García-Cuerva, Rubio de Francia; Coifman, Fefferman | not opened |

Bibliographic data of CF, CS75, CS90, NTV99, NTV08 agree with Crossref (the paper gives the arXiv title of NTV99; the title in the journal is "The Bellman functions and two-weight inequalities for Haar multipliers"); pages of CP and S08 with the title pages.

## 5. Numerical and symbolic checks (evidence only)
`n017_AUDIT_paper_NFC_1_code/check_certificates.py` with its output.
- Lemma 2.2 for all R_jR_k in ℝ³ and N from a vector field that tends to two different rigid motions for x₃ → ±∞: N contains e^(−x₃²)sin x₁ cos x₂, but A_φ(x′) = −6x₁−2x₂−4.
- The certificate of [DC] for u = v = |x|^(−a) is positive for n = 3, 4, 5 at a = −n+0.1, −1, 0, n−2.1 and not at a = n−1.9. So the bound n−2 is sharp, as the paper says.
- Theorem 1.5: the matrices Q(ω) span dimension 3 or 2 as in the two cases. Lemma 3.1: the integral converges to the mean over the angles for a discontinuous c(x).

## 6. Formal points and sheet
First line, author line, pdfauthor and acknowledgments sentence are in order; no other names of products, no e-mail address; all references cited; my build has the text of the delivered PDF. Sheet N017 (md5 e995d98b), Theorem 8(iv), (v) and the paragraph after it, has all hypotheses and agrees with the paper.

## 7. Optional
- O1. Theorem 1.6 needs only ∫h^qu dx < ∞, not ≤ 1.
- O2. The proof gives a bound for the degree in Theorem 1.2: deg P < L−2, since ∫_Π|A_φ|(1+|x′|)^(−L)dx′ < ∞ by (2.2). So v = 0 if ∫u(1+|x′|)^(−2)dx < ∞.

## Log
- 12:13 PT: started. 12:19 PT: read line by line, everything derived. 12:24 PT: numerical checks finished. 12:26 PT: corrections compiled. Then sources and report.
