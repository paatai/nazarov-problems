Curated by Paata Ivanisvili

# Paper audit 2: "The coefficient problem in general Banach spaces" (draft 1)

**Verdict: ACCEPT WITH FIXES.** FATAL 0, MAJOR 0, MINOR 8.

- **Date:** 22 December 2026, first version 05:15 PT, final version 05:31 PT (new in it: Sections 6 and 7; the findings and `fixes.diff` are unchanged).
- **Audited file:** `main.tex`, md5 d2abd1ff94f6b992b9758dc53a651364 (11 pages). The task named the md5 1b44b90d728235bd738328b63de855de; the file was replaced at 04:50:09 PT, before this audit began to read, and `STATUS.md` names the new md5. The whole new version was read.
- **Patch:** `code_audit2/fixes.diff` (all MINOR fixes together). It applies with `patch -p1`; the patched file compiles three times without warnings, 11 pages.
- **Optional:** `code_audit2/optional_shifts.diff` (Theorem 6 with arbitrary shifts, Section 5 below), and a remark on the loss in one stage (Section 6, no patch). Both need a second reader before they are used.
- The files of paper audit 1 were not opened.

## 1. Result of the reading

Every line of every proof was read, and every step was computed again by hand. There is no gap and no wrong constant.

| Statement | Checked twice before? | Proof complete and correct? |
|---|---|---|
| Theorem 1 for every γ > 2 + 4 log₂(1/c) | one check only | **yes** |
| Theorem 1: from Σa_j² ≤ 1/e to Σa_j² ≤ 1; (b) from (a) | new in the paper | **yes** |
| Theorem 2, first bound 9c⁻³s^(−1/2) | read by the writer only | **yes** |
| Theorem 2, second bound | yes | **yes** |
| Section 3.1 (a) with the factor Q^(1/2)(1+½ ln Q)^(γ/2); (b), (c) | (a) new in form | **yes** |
| Corollary 3, derived from Theorem 1(a) | new in the paper | **yes** |
| L(V) ≤ √m/d(V) | yes | **yes** |
| Corollaries 4 and 5 | yes | **yes** |
| Section 3.5 | no check | **yes**; the dual condition is quoted (finding 3 gives a direct proof) |
| Theorem 6, complex scalars / real scalars | yes / new in form | **yes / yes** |
| Remark 4.1 | no written check | **yes** |
| Proposition 7 and the remark after it | yes | **yes** |
| Example in Section 1.4 (c = 2^(−1/2)) | – | **yes** |

### Points named in the task

1. *Definitions and quantifiers.* The dual condition has positive b_j for all indices. Section 2.1 passes to finitely supported b_j ≥ 0 with any constant c₀ < c; the loss is Σ|b_j−b_j′||x_j(f)| ≤ c−c₀ by (1.1). After that only one number c₀ < c is used, which depends on (c, γ) alone. So "every constant smaller than c" is sufficient, and this is what Corollaries 4 and 5 use. The shifts z_j occur only in u_j = z_j + x_j; differences u_j(F)−u_j(G) = x_j(F−G) do not contain them. Hence no condition on z_j is needed. In every rescaling (Step 2 of Section 2.4, second bound of Theorem 2, Section 3.1(a) and (c)) the shifts are scaled by the right factor.
2. *Lemma 2.2, where the exponent comes from.* With h = Rc₀w^(1/2)f the mean of D(F±h) is at most D + R²c₀²w − 2R(Rc₀²w − w) = D − R(Rc₀²−2)w. This is negative if and only if R > 2/c₀².
3. *Constants.* D_α(F_n) ≤ R^(−2n)ρ_n, because only indices with |u_j(F_n)| < R^(−n)a_j contribute. So the cost of stage n is (Rc₀/μ)R^(n+1)ρ_{n+1}^(−1/2)R^(−2n)ρ_n = C₁R^(−n)ρ_n^(1−θ/2). As c₀ → c, R → 2/c₀², θ → 2 the exponent 2 ln R/ln θ tends to 2 log₂(2/c²) = 2 + 4 log₂(1/c), so (2.6) can be reached for every admissible γ. C₃ = (2/(2−θ))(1+ln(1+2C₂)) gives both conditions in (2.8). All constants depend on (c, γ) only.
4. *Limits.* D_α and m_α are finite sums or convergent series, since Σα_j² < ∞ and Σ|x_j(h)|² ≤ ‖h‖². In Lemma 2.3 the sets B_i are finite, and the number of steps is at most D_α(F)/(μρ). F = lim F_n exists by (2.5) (this is the only use of completeness), and |u_j(F)−u_j(F_n)| ≤ ‖F−F_n‖ holds for every j. No further limit is taken.
5. *Corollary 3.* V is the unit ball of its span; a_j′ = 2^(−1/2)max(a_j, m^(−1/2)) has Σa_j′² ≤ 1 and ln(e/a_j′) ≤ 1 + ½ ln(2m) ≤ (3/2) ln(em). Correct for both scalar fields.
6. *Corollary 4.* The quotation and the scope agree with Ball's text (Section 3.4: "The obvious question is 'For which X is this true?' A natural guess would be 'Spaces of cotype 2.'"; unit vectors, upper 2-estimate, square-summable (w_i), |φ(x_i)| > w_i). The proof is right: some choice of signs has norm at least 1/q, and x_j = y_j/M on X = Y* satisfies (1.1).
7. *Theorem 6.* T_n*x_j ∈ Y_n by reflexivity, also for j > n; the norm of u_j is at least βΛ_i^(1/2) for n_{i−1} < j ≤ n_i; Σα_j² ≤ 4/3; one functional φ serves all j; 2(4/3)^(1/2) < 3. For 𝕂 = ℝ the set 𝕊^ℕ is {±1}^ℕ, and (1.7) is used with the mean over ±1; nothing else changes.
8. *Proposition 7.* Σa² ≤ 1/4 + 3/16 = 7/16; the nearest integer l to −u_nr_n/t satisfies |l| ≤ r_n because r_n is an integer; |x_{n,l}(F)| ≤ |t|/(2r_n) ≤ n/(2r_n) < n/r_n for n ≥ |t|. The passage to a_j with small sum in (1.4) after the proposition is right.
9. *Abstract and introduction* claim what is proved, with one inaccuracy for real scalars (finding 1).

Numerical checks (evidence only): `code_audit2/check_steps.py`, output `check_steps.txt`: Lemma 2.1; the constants of Section 2.4; Section 3.1(a); the proof of Theorem 1 run as a program in ℓ²_d with an adversary who chooses f; Proposition 7(ii); the two optional statements. No violation.

## 2. Findings

All are MINOR. The exact texts are in `fixes.diff`; every old text occurs exactly once in the file.

1. **MINOR (abstract).** "operators from duals of 2-uniformly PL-convex spaces" is right for complex scalars only. For real scalars Theorem 6 needs 2-uniform convexity.
   *New:* "… by means of operators from duals of $2$-uniformly convex spaces or, for complex scalars, of $2$-uniformly PL-convex spaces, and we give".
2. **MINOR (Section 2.4, Step 1; Section 2.5).** "Since n is the least integer with (2.8), we have θⁿ ≤ θC₃ ln(e/a_j)" uses that n−1 is admissible, that is, n ≥ 1. This is true, because a_j² ≤ 1/e = ρ₀, but it is not said. The same half sentence is missing for the second bound of Theorem 2, where n ≥ 1 because ln(e/s) > 1.
   *New (Step 1):* "Since $a_j^2\le\frac1e=\rho_0$, we have $n\ge1$, and $n-1$ does not satisfy (2.8). Hence $\theta^n\le\theta C_3\ln\frac e{a_j}\le2C_3\ln\frac e{a_j}$."
   *New (Theorem 2):* "Since $\ln\frac es>1$, we have $n\ge1$ and $\theta^n\le\theta\ln\frac es\le2\ln\frac es$. So …".
3. **MINOR (Section 3.5).** The dual condition for these spaces is quoted from a remark in the list of open questions of a companion preprint. A direct proof takes five lines and gives an explicit constant: by the inequalities of Khinchin and Minkowski the mean of ‖Σ±b_jψ_j‖_{L¹} is at least 2^(−1/2)(Σb_j²(∫|ψ_j|)²)^(1/2) ≥ 2^(−1/2)β, so some f₀ with |f₀| ≤ 1 has Σb_j|(f₀,ψ_j)| ≥ β/2; an approximation g ∈ X with ‖f₀−g‖ ≤ β/4 and ‖g‖ ≤ A(β/4) has Σb_j|(g,ψ_j)| ≥ β/4; hence c = β/(4A(β/4)). The text is in the patch; the citation stays as "compare".
4. **MINOR (Section 1.1).** "2-uniformly PL-convex" is used one page before it is explained.
   *New:* "($\K=\C$; the definition is recalled in \eqref{eq:conv})".
5. **MINOR (Section 1.3, credit).** For n unit vectors with biorthogonal functionals of norm 1 and equal weights the bound of order log n in [MO] is better than what Corollary 4 gives (order (ln n)^(γ/2) with γ > 2), and it does not need the upper 2-estimate. The paper should say so.
   *New:* "… at most $\log n$; he does not need \eqref{eq:upper}. In this special case his bound is better than the one that follows from Corollary~\ref{cor:ball}, which is of order $(\ln n)^{\gamma/2}$ with $\gamma>2$."
6. **MINOR (Section 1.4, example).** "are never close in ℓ² to the sequence 1,0,0,…" is vague.
   *New:* "but $|x_1(f)|=|x_2(f)|$ for every $f$, and so the distance in $\ell^2$ between $(|x_j(f)|)_j$ and the sequence $1,0,0,\dots$ is at least $2^{-1/2}$."
7. **MINOR (Section 1.5 (2)).** A reader will ask whether the exponent 2 + 4 log₂(1/c) is natural. It is not: for c = 1 and z_j = 0 there is no loss, since (1.1) and (1.2) then force |x_j(f)| = b_j.
   *Added:* "We have not looked for the best exponent. For $c=1$ and $z_j=0$ nothing is lost at all, because then \eqref{eq:B} and \eqref{eq:D} give $|x_j(f)|=b_j$ for all $j$."
8. **MINOR (Section 1.2).** ℕ is not defined, and ln(ej) needs j ≥ 1.
   *New:* "for $J=\N=\{1,2,\dots\}$".

## 3. Sources and credit

| Cited | Compared with | Result |
|---|---|---|
| Nazarov 1997: definition, one constant for all (a_j), conjecture, finite subsystems, L^p and C(T), U(𝕋) with γ > 2, a_j ∈ (0,½), Kislyakov's theorem, Part 5 | the author's English text (archived) | both quotations word by word right; all statements right. Pages 272, 273, 282, 284 of the original as in the companion paper [CP], where they were compared with the original |
| Ball 1991 | arXiv:math/9201218, Theorem 1 (every Banach space, countably many planks, arbitrary centres) | right |
| Ball 2001, Section 3.4 | author's version | right |
| Lust-Piquard 1997, last section | full text: Example (c) (ℓ² embeds in E₀(X)), Proposition 15, "general coefficient problem", quotation of Ball's theorem | right; the conjecture is neither stated nor decided there |
| Kislyakov 1988, Part II, Section 1 | full text ("Theorem on Massiveness", which refers to the paper of 1981, Section 2) | right |
| MathOverflow 22587 | full text of the question, the answers and the comments | right; see finding 5 |
| Verreault, Section 5.3 | arXiv:2203.05540v2 | right; neither of the two questions is mentioned |
| [LS] Question 1.4, Theorem 1.5, Proposition 3.7; [CP] Theorems 1, 5, 8(a), Corollaries 4, 6, Propositions 4.2, 5.1, (1.7), Sections 1.5, 5.4, 8 (2); [HI] Corollary 1.5, Lemma 2.2 | the present PDFs of the three papers | all numbers and statements right |
| Bibliographic data | Crossref, zbMATH; Kislyakov 1981 with the list of references of Kislyakov 1988 | right |

*Is a result already known?* Searched on 22 December 2026: arXiv (24 queries: coefficient problem, large spaces, plank problem and theorem with Banach spaces, cotype, functionals; Bang's lemma; the theorem of de Leeuw, Katznelson and Kahane; upper and lower 2-estimates), DataCite (12 queries), three web searches. Nothing on the two questions for general spaces, and no form of Theorem 1, Theorem 2 or Corollary 4. The nearest recent papers (arXiv:2503.14133, 2605.06025: Fourier coefficients of continuous functions; 2609.36163: a short proof of Ball's theorem) do not touch them. The sentence "As far as we know, the results of Section 1.2 are new" is justified.

## 4. House style

Author line and `pdfauthor` are "Curated by Paata Ivanisvili". The disclosure sentence stands exactly once, in the unnumbered Acknowledgments subsection. There are no names of products or companies in the text; the name of the site in reference [9] belongs to the citation. No e-mail address. No internal jargon. An analyst who does not know the source can read the paper: all notions are defined, except for the two points in findings 4 and 8.

## 5. Optional addition: Theorem 6 with arbitrary shifts

Theorems 1 and 2 allow shifts z_j, Theorem 6 does not. The same proof gives them, with the same constant 3/(kβ²). `code_audit2/optional_shifts.diff` (to be applied after `fixes.diff`; it also applies without it) contains the new statement and a complete proof of the same length.

*Statement.* Under the hypotheses of Theorem 6, for all a_j ≥ 0 with Σa_j² ≤ 1 and all z_j ∈ 𝕂 there is F ∈ X with ‖F‖ ≤ 3/(kβ²) and |z_j + x_j(F)| ≥ a_j for all j.

*Proof (short form).* Y, T, u_j, α_j as in the paper; s_j = ½kβ²z_j. For finite N maximize Ψ(ζ) = ½‖y(ζ)‖² + Re Σ_{j≤N} ζ_jα_js_j over 𝕊^N, y(ζ) = Σ_{j≤N} ζ_jα_ju_j. At a maximum point let h = ζ_jα_ju_j. If ζ_j is replaced by ξζ_j, Ψ does not increase; the mean over ξ and (1.7) give ½‖y−h‖² + ½k‖h‖² ≤ ½‖y‖² + Re(ζ_jα_js_j), because the mean of ξ is zero. Take φ_N with ‖φ_N‖ = ‖y‖ and φ_N(y) = ‖y‖². Then ½‖y−h‖² ≥ ½‖y‖² − Re φ_N(h). So ½k‖h‖² ≤ α_j|φ_N(u_j)+s_j|, that is, |φ_N(u_j)+s_j| ≥ ½kβ²a_j for j ≤ N. A weak* cluster point φ of (φ_N) satisfies this for all j, since u_j ∈ Y; F = 2(kβ²)⁻¹Tφ is the solution, and ‖F‖ ≤ 2(4/3)^(1/2)/(kβ²).

The finite sets are needed, because Σα_js_j need not converge.

## 6. Optional remark: with shifts, a loss in one stage cannot be avoided

Section 1.5 (2) says that every stage of the proof loses a constant factor R > 2/c² in the level. The following example shows that Lemma 2.3 needs a large ratio R if c is small. It does not show that the logarithm in Theorem 1 is necessary.

*Statement.* Let R ≥ 1 and c = (2+8R³)^(−1/2). For every K < ∞ there are a finite-dimensional real Hilbert space X, functionals x₀,…,x_m on X with (1.1) and the dual condition with the constant c, and shifts z₀ = 0, |z_j| = R (j ≥ 1), such that every F ∈ X with |z_j + x_j(F)| ≥ 1 for all j has ‖F‖ ≥ K.

So F = 0 reaches the level R at all indices except one, but the level 1 cannot be reached at all indices at a cost that depends only on R and c. In Lemma 2.3 take α_j = 1, ρ = ½ and F = 0; then D_α(0) = R², and the lemma would give such a bound. Hence for this ratio R and this c there is no lemma of this kind; it needs R > ½(c^(−2)−2)^(1/3). In particular the exponent γ ≥ 2 log₂R that the method gives must grow at least like (4/3) log₂(1/c).

*Proof.* Write β = c, q = (R+½)/(R−½) and ξ_i = 2β(R−½)q^(−i) for 0 ≤ i ≤ I, where q^(I+1) ≥ 2βK. Take a finite rooted tree in which every vertex that is not an end point has the children (i,+), (i,−), 0 ≤ i ≤ I, and in which all paths from the root to an end point have L+1 vertices, (L+1)/(4β²) ≥ K². Let X = ℓ² of the set of vertices. For the root let x₀(f) = βf₀ and z₀ = 0. For a child j = (i,±) of p let x_j(f) = βf_j + ξ_if_p and z_j = ∓R.
- *(1.1).* Σ_j|x_j(f)|² ≤ Σ_j(2β² + 4Σ_iξ_i²)f_j², and 4Σ_iξ_i² ≤ 16β²(R−½)²/(1−q^(−2)) = 8β²(R²−¼)²/R ≤ 8β²R³. So the factor is at most β²(2+8R³) = 1.
- *Dual condition.* ‖x_j‖ ≥ β. The mean of ‖Σ_j±b_jx_j‖² is Σ_jb_j²‖x_j‖² ≥ β², so some choice of signs gives a functional of norm at least β.
- *One vertex forces the next one.* Let 1/(2β) ≤ |f_p| < K. Choose i with q^i ≤ 2β|f_p| < q^(i+1); then R−½ ≤ ξ_i|f_p| < R+½. For the child j with the right sign |z_j + ξ_if_p| ≤ ½. So |z_j + x_j(f)| ≥ 1 gives β|f_j| ≥ ½, that is, |f_j| ≥ 1/(2β).
- Let ‖f‖ < K and |z_j + x_j(f)| ≥ 1 for all j. Then |f₀| ≥ 1/β, and there is a path from the root to an end point with |f_j| ≥ 1/(2β) at all its L+1 vertices. So ‖f‖² ≥ (L+1)/(4β²) ≥ K², a contradiction. ∎

## 7. Files

| File | md5 |
|---|---|
| `main.tex`, audited, unchanged at the end of the audit | d2abd1ff94f6b992b9758dc53a651364 |
| `code_audit2/fixes.diff` | f3604779e2cd7ddc0fbcf36fd584857f |
| `code_audit2/optional_shifts.diff` | d922448c73bee8e7f699f62e395cd262 |
