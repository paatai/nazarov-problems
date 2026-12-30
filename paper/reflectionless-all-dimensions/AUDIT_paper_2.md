Curated by Paata Ivanisvili

# Paper audit 2: paper/reflectionless-all-dimensions/main.tex (N041, N045, N050, N055, N060)

**Verdict: ACCEPT WITH FIXES.** No fatal issue, no major issue, 3 minor and 6 cosmetic ones. All theorems are true as printed, and all proofs are complete and correct. They use from outside only the results of [SF] for 1 < s ≤ 3 (Theorem 1.1) and standard theorems; no proof uses a computation. The parts that had been checked by the integrator only (Lemma 3.4, Remark 3.5, the products in Theorem 1.6(b), Theorem 1.7(a), (b), the common form of Theorem 1.8, Remarks 9.6, 9.7) and the exponents of Theorem 1.2 for s > 5 were derived again.

md5 of the main.tex that is read: cf87ff32ddaf8a6b7f750aca744bbc0c (commit e23ed82f7). Started 29 December 2026, 21:26 PT. Order of reading: Sections 9, 8, 7, 6, then 1 to 5. The report of the other auditor (n041_AUDIT_paper_1.md) is not opened.

## Table of statements

| Step | What was checked | Result |
|---|---|---|
| Section 9.1 (random walk) | (1.14) with h = 1{0 not in supp ν}g; reversibility (9.1); stationarity of (ν−X_n, D_{n+1}); martingale; sixth moment by Burkholder | VALID |
| Lemma 9.2 | H_1 finite because F·abs(log F) is bounded; induction H_n = H_{n−1}+I_n, Gibbs with e^{−abs(y)²/(2n)}, Jensen | VALID |
| (9.2), Lemma 9.3 | mean ergodic theorem, A invariant; Donsker–Varadhan with the truncated linear function, both cubic inequalities, error C_ε n^{−1/2}; trace limit gives ½ rank A | VALID |
| Lemma 9.4 | G∗G = (π/2)^{d/2}g, sign, transport of h; a(ν) invariant; Fubini in the last line follows from the same bound with absolute values inside | VALID (one line to add, see issues) |
| Lemma 9.5 | A ≤ I from a = 1{u·Au > 1}u; V invariant; range of A | VALID |
| Prop. 9.1, Theorem 1.8 | conditioning on {k(ν) = k}, equality case, Fourier argument, case k(ν) = 0 | VALID |
| Corollary 1.9, Remarks 9.6, 9.7 | compactness, (1.14) for the limit law, s ≥ k ≥ s_1 ≥ s; lattice example with σ(α) | VALID |
| Lemma 8.1 | vague limits, closed balls, correction X_n with ψ, convergence of both integrals off null sets | VALID |
| Lemma 8.2 | compact class 𝒯; (8.1) with M ≥ 8R, domains differ only for 2r ≤ abs(y) ≤ 6r; m > s; nearest point, half space, second blow-up; minimal dimension | VALID |
| Theorem 1.7(a) | negation with A = L = n, c = 1/n; claim with η; constants depend on s, d, Λ, ε_0 only (no norm of R enters) | VALID |
| Theorem 1.7(b), (8.3), (8.4) | weak limit f; Schur's test with weights 2^{−ks/2}; both sums recomputed; the count C·2^{(k'−k)s} uses only density, growth and bounded overlap | VALID |
| Theorem 1.7(c), derivation of Vihtilä's theorem after it | Lebesgue points of f; density point of E | VALID |
| Open problem (5), statement on ε_0 | (1.14) and scale invariance give (0,1) in D | VALID |
| Theorem 1.5 (Section 7.1) | scaling (A is invariant), far field, doubling at a good point, count of the other points, I_x with τ = τ_0Aϑ, two good points, eigenvalues of G, order of the constants | VALID (one sentence of the introduction overstates it, see issues) |
| Theorem 1.6(a) | (7.5), Euler identity (7.6) with sign, L(φ) = v∫φ, Y = v·x on the support, second moments, dim V = s, uniqueness of the density | VALID |
| Theorem 1.6(b) | constant C(a,b), analytic continuation to a = s−1, b = k−s, both forces recomputed, monotonicity of f, weak form | VALID |
| Theorem 1.6(b), products with m_j | c_j, admissibility for s+j, truncation in x′ and y′ | VALID |
| Section 7.4 | exponent (s−k)/2 checked in one variable by two Beta integrals (reflection formula) | VALID |
| Quotations [JN13, Lemma 5.1], [JN18, Lemma 7.1], [JNT, Lemma 4.4], [Pig], Vihtilä's theorem as stated in [JN19] and [JNRT20] | compared with the arXiv texts; Vihtilä's article itself could not be opened | OK |
| Section 6.1, Lemma 6.1 | normalisation to Λ = 1, (6.3), (a) to (d); cubes in (c), θ_{S_ϱν}(0,1/ϱ) = θ_ν(0,ϱ)^{−1} | VALID |
| Lemma 6.2 | use of (b) with G, Cauchy–Schwarz, logarithmic sums | VALID |
| Section 6.2 | tightness, support, continuity with the value 0, uniform integrability, (1.10), (1.11), lower semicontinuity of J and T_R, admissibility | VALID |
| Lemma 6.3, (6.4), (6.5) | scaling factor r^s/u² = 1/(uθ_μ); TT* and Schur's test for r′ ≤ r and r′ > r; Fatou; Σ_n/Z_n < 1/n | VALID |
| (6.6) and the passage to the limit | identity with φ_R, uniform smallness in probability, open sets in 𝓜_1, countable dense family of fields | VALID |
| Theorem 1.4 and the remark on integers s | flat measures satisfy (1.10), (1.11) | VALID, given Theorem 1.1 |
| Section 3.1, (3.1) to (3.3) | coordinates, exponent −h−λ, sign of ∂_wΦ, transformation of both forms | VALID |
| Lemma 3.1, (3.4) to (3.6) | multinomial expansion, Fourier inversion, D_ϱ ≥ D/2, normalisation of the Gamma formula | VALID |
| Theorem 1.3(a) | \hat k_n = (1/λ)Re[(γ+iτ)Z]; h = 2 explicitly; h < 2: argument in (−π/2, π/2), Stirling uniformly, three regimes; η depends on s, κ only | VALID (also numerically) |
| Lemma 3.3 | coefficient by coefficient; product formula, convexity of log(1+y²/x²), ratio q_{n+2}/q_n, polynomial P (symbolically), values 3(j−1)(j−2) and (4j−5)(j−1) | VALID |
| Lemma 3.4 (integrator only) | (3.10), small w, large w, order of ε and η | VALID |
| Theorem 1.3(b), Remarks 3.2, 3.5 | multiplication by 2D^{−κ}; Remark 3.5: c² ≤ j(s−2), positive denominators, identity for the upper bound, best j | VALID |
| Corollary 3.6, Lemma 3.7 | R^{d+1}, last component; identity for ψ²X, factor 2 by symmetry | VALID |
| Section 10, item (3) | two clusters, bracket tends to ϑu − log((e^u+1)/2) | VALID as a sketch |
| Section 5.1, (5.1) to (5.3) | choice of κ in the three ranges, exponents β, δ, tails, U ≤ CR^{g/s}, condition (2.2) | VALID |
| Lemma 5.1 | both ranges of x, (5.5), exponent δ+g−s = g−β, absorption | VALID |
| (5.6), (5.7) | recursion α ≤ g + max{0, (α−κ)/(2δ)}, fixed point, α < s−1 in all cases | VALID |
| Lemma 5.2 | D² of the power, Fourier transform with factor (d+1−s)/(s−1), no term at ξ = 0, s = 3 | VALID |
| (5.10), (5.11) | DX = Φ_1 I − a⊗a, midpoint expansion, use of (2.3), derivative of H | VALID |
| (5.12), integration, (5.8), (5.9) | C_1 before ε_1, first bound E ≥ cR^κ against r^{1−s+2g}, shift of the integrals | VALID |
| Theorem 1.2, Remark 5.3 | contradiction for g in (s/2, g_s); 3s/4 for κ ≤ s/2+1 | VALID |
| Section 4.1, (4.1), (4.2) | growth ε(R)R^{2s/3} from three balls, ω(R) → 0, both error estimates, Lemma 2.2 | VALID |
| Theorem 1.1, s > 3 | 1+s/3 ≤ κ < s−1 in both ranges, E_1 and E_2 → 0, monotone 𝓔 | VALID |
| Lemmas 4.1, 4.2 | dyadic sum, S_{ε,δ} (distance of 0 from the segment is at least cM), factor 1/6 and 2S, Cauchy property | VALID |
| (4.3) | antisymmetry of the first two terms; cancellation of the terms m^{−s}M^{−s} verified directly | VALID |
| Theorem 1.1, s ≤ 3, Steps 1 to 3 | T(μ_R) = f_R, triple integral 0, truncation to F_M, functional with two moments, α′ = 0 | VALID, given the quotations from [SF] |
| Lemma 2.1 and the comparison with [JN19, Section 2.3] | change of the ball, sign −𝓑_μ(f e_i), equivalence of both definitions | VALID |
| (2.1), Lemma 2.2 | layer formulas, L(X) = v·∫X, test field φ(abs(x)/R)v | VALID |
| Quotations [SF, Theorem 1.2, Cor. 1.3(a), Lemma 2.1, (5.10)] | compared with paper/riesz-square-function; numbers and hypotheses right (every s in (1,3], every d > s, growth with any Λ) | OK |
| Quotations of [JN19] (Section 2.3, Questions 1.2, 10.4, Prop. 3.3, 9.2, 10.2, Lemma 10.1), [Tol25, Cor. 1.4], [Tol26, Question 4.10], [BDKY] | compared with the arXiv versions | OK |
| Quotations of [Gr] (Theorem 3, Theorem C, Section 14, Remark 14.22), [RP, Theorem I], [RM], [SFR] | compared with the companion papers in the repository | numbers right; two statements are not up to date, see issues |
| Section 1.4, inequality with even j | convexity of l ↦ t^l cosh((κ/2−1+l)w), also for t ≤ 0 | VALID |
| Comparison of finite Wolff and Riesz energy (Section 1.3) | exponents 2s/3 and (s−1)/2, small scales | VALID |
| Sheets N041, N045, N050, N055, N060, parts added on 29 December 2026 | compared with the theorems of the paper | OK, one inexact phrase on N041 |
| Bibliography | Crossref (the 13 entries with DOI, and [ENV10]) and arXiv; all cited, no undefined reference, 29 pages rebuilt | OK |
| Novelty of Theorem 1.7 | an earlier quantitative form of Vihtilä's theorem exists for d−1 < s < d: Jaye, Nazarov, Volberg, arXiv:1204.2135, Proposition 3.1; it is not cited | statement new for general s, credit missing, see issues |
| Novelty of Theorem 1.8, Corollary 1.9 | compared with [BDKY] (Theorems 1, 3, 5, inequality (11)) and with the main theorems of Lee and of Ganguly–Lee–Peres as shown by the search; two web searches | nothing found that contains them |
| Own programs | virial_checks.py (identities and bounds of Section 3, Remark 3.5), form_checks.py (Theorem 1.3 and Lemma 5.2 in the limit of high dimension: for κ = (s+1)/2 the smallest Q/𝓔 found on positive measures is 0.45, on signed ones it is negative from s = 15 on; Section 10 (3)), one_scale_checks.py ((9.3) for random finite measures, n·I_n → k/2 for lattices, σ(α)), example_checks.py (Theorem 1.6(b), Section 7.4) | OK |

## Issues

No fatal and no major issue. Three minor issues (1 to 3: one missing credit, one sentence of the abstract that is false for s = 7, one incomplete account of what is known) and six cosmetic ones (4 to 9). Every old text occurs exactly once; `n041_paper_audit2_code/fixes.py` contains all fixes as data and writes patched copies of main.tex and of the sheets N041 and N045; these compile (29, 10 and 6 pages, no undefined reference, no overfull box).

### Issue 1 (minor, credit). Theorem 1.7: a quantitative form of Vihtilä's theorem is known for d−1 < s < d

B. Jaye, F. Nazarov and A. Volberg, *The fractional Riesz transform and an exponential potential*, St. Petersburg Math. J. 24 (2013), 903–938, arXiv:1204.2135, Section 3 "A quantitative variant of Vihtilä's theorem". Proposition 3.1 there: let d−1 < s < d and let the Riesz transform of the finite measure μ be bounded by 1 almost everywhere in R^d. Then the points x of the ball ½B_0 with μ(B(x,r)) > δr^s for all r in [2^{−q}r_0, r_0/4] have measure at most (1/q)exp(Cδ^{−β})μ(B_0), β = (s−d+2)/(s−d+1). The authors write that the restriction to s > d−1 "is perhaps not so important for getting a quantitative version of Vihtilä's theorem". Neither statement contains the other: Theorem 1.7 covers all non-integer s, uses the energy ∫abs(R_ε μ)²dμ and gives one oscillating field for each dense ball with few light balls; Proposition 3.1 has an explicit dependence on δ and q. So Theorem 1.7 stays new as far as I can see, but this paper has to be named in the text (it is already in the bibliographies of the sheets N041 and N045), and item 6 of "What is new" in STATUS.md has to be corrected.

**1a. Line 192.** Before `For integers $s$ the theorem is false; an example is $\cH^s$ on a disc.` insert:
`For $d-1<s<d$ another quantitative form of Vihtil\"a's theorem is due to Jaye, Nazarov and Volberg \cite[Proposition~3.1]{JNV}: if $\mu$ is finite and $\|K*\mu\|_{L^\infty(\R^d)}\le1$, then for every ball $B(x_0,r_0)$ and every $q\in\N$ the points $x\in B(x_0,\frac{r_0}2)$ with $\mu(B(x,r))>\eps_0r^s$ for all $r\in[2^{-q}r_0,\frac{r_0}4]$ have measure at most $\frac1q\exp(C\eps_0^{-\beta})\,\mu(B(x_0,r_0))$, $\beta=\frac{s-d+2}{s-d+1}$. The constants of Theorem~\ref{thm:frequent} come from a compactness argument and are not explicit.`

**1b. Line 240.** After `and for non-integer $s$ this was done by Vihtil\"a \cite{Vih}.` add: `The proof of \cite[Proposition~3.1]{JNV} makes Vihtil\"a's argument quantitative and avoids limits of measures.`

**1c. Bibliography**, before `\bibitem{LTh}`: `\bibitem{JNV} B.~Jaye, F.~Nazarov, and A.~Volberg, \emph{The fractional Riesz transform and an exponential potential}, St. Petersburg Math. J. \textbf{24} (2013), no.~6, 903--938, \href{https://doi.org/10.1090/S1061-0022-2013-01272-6}{doi:10.1090/S1061-0022-2013-01272-6}; arXiv:1204.2135.`

**1d. Sheet N041, line 183.** After `(i) is a quantitative form of the theorem of Vihtil\"a \cite{Vih96}; the method is that of \cite{JN13,JN19}.` add: `For $d-1<s<d$ another quantitative form, with an explicit dependence on $\varepsilon_0$, is \cite[Proposition~3.1]{JNV13}.`
**1e. Sheet N045, line 101.** After `the norm of $R^s_\mu$ does not enter $L$ and $c$.` add: `(For $d-1<s<d$ another quantitative form, with an explicit dependence on $\varepsilon_0$, is \cite[Proposition~3.1]{JNV13}.)`

### Issue 2 (minor, false for s = 7). Abstract, line 49

For s = 7 the number κ = (s+1)/2 is 4, and by Theorem 1.3(a) the form is coercive on signed measures in every dimension. The sentence is true for s > 7 only (κ > 4; [Gr, Remark 14.22(b)]).

**2.** Old: `although the same quadratic form is indefinite on signed measures if the dimension is large.`
New: `although for $s>7$ the same quadratic form is indefinite on signed measures if the dimension is large.`

### Issue 3 (minor, literature). What is known on Question 10.4 of [JN19]

Section 1.3 says that Theorem 1.2 gives nothing for all large R and then lists only the earlier results for sequences of radii; Section 10 (1) presents the question for all large R without any known case. The companion paper [RM] answers it positively in three ranges (Corollary 4(a)), [Gr, Theorem 1] has a power bound for all large R and every s > 1, and [RM, Theorem 3(b)] has the exponent (2/3)⌈s⌉ along a sequence, which is larger than g_s = s−1 for 2 < s < 11/3 and 4 < s < 13/3 (see also [Gr, Remark 14.21]). The header of the sheet of N055 names the three ranges and the power bound; the paper does not.

**3a. Line 234.** Old: `For all large $R$ it gives nothing. In this form, for a sequence of radii, the question was answered before`
New: `For all large $R$ it gives nothing; in that case the answer is known to be yes for $1<s<\frac{1+\sqrt{97}}6$, for $2<s<\frac{1+\sqrt{17}}2$ and, if $d\le11$, for $3<s<\frac{5+\sqrt{217}}6$ \cite[Corollary~4(a)]{RM}, and for every $s>1$ one has $\mu(B(0,R))\ge cR^b$ for all large $R$ with some small $b=b(s)>0$ \cite[Theorem~1]{Gr}. For a sequence of radii the question was answered before`

**3b. Line 234.** After `If $d\le19$ or $s\ge d-3$, then \cite[Theorem~3]{Gr} gives all $g<s-1$.` add: `For non-integer $s$ with $s\le3$, or $s\ge d-3$, or $d\le11$, the exponent $g=\frac23\lceil s\rceil$ is known \cite[Theorem~3]{RM}; it is larger than $s-1$ if $2<s<\frac{11}3$ or $4<s<\frac{13}3$.`

**3c. Line 1303.** Old: `\emph{Question~10.4 of \cite{JN19} for all large $R$.} The proof`
New: `\emph{Question~10.4 of \cite{JN19} for all large $R$.} We do not know the answer for the $s\in(1,d-1)$ that are not covered by \cite[Corollary~4(a)]{RM}, in particular for integers $s\ge2$. The proof`

### Issue 4 (cosmetic). Line 123, range of (1.7)

[SFR, Theorem 1.2] in its final version has d ≤ 58, and [SFR, Theorem 1.8(a)] is (1.7) for these pairs.
**4.** Old: `among them all with $d\le57$, or $s\le14$, or $d-s\le14$ \cite{SF,SFR}.`
New: `among them all with $d\le58$, or $s\le14$, or $d-s\le14$ \cite[Theorem~1.4]{SF}, \cite[Theorems~1.2 and~1.8(a)]{SFR}.`

### Issue 5 (cosmetic). Theorem 1.5 is described too strongly

The bound is ε·m with m = ν(B(x_0,Nr)), the mass of the large ball. If B(x_0,r) has less mass than εm, the theorem says nothing about it. So it is not true that "most of its mass in a smaller ball" lies near a subspace. In the abstract "nearly flat" suggests dimension s.
**5a. Line 159.** Old: `So if $\nu$ is light in a ball, compared with the masses far away, then most of its mass in a smaller ball lies near a subspace of dimension at most $s+1$.`
New: `So if $\nu$ is light in the ball $B(x_0,Nr)$, compared with the masses far away, then all but a small fraction of the mass of this ball lies outside $B(x_0,r)$ or near an affine subspace of dimension at most $s+1$.`
**5b. Line 49.** Old: `We also show that the light parts of a reflectionless measure are nearly flat, that`
New: `We also show that the light parts of a reflectionless measure are concentrated near affine subspaces of dimension at most $s+1$, that`

### Issue 6 (cosmetic). Line 198, Mecke's theorem

Mecke's Satz 2.5 (quoted in [LTh, Section 2, (2.7)]) assumes that the zero measure has probability 0, and the stationary measure is only σ-finite; for a finite measure seen from a random point it is infinite.
**6.** Old: `In general \eqref{eq:mtp} means that $\nu$ is a Palm version of a stationary random measure, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite{LTh}.`
New: `In general, if $\P(\nu\ne0)=1$, then \eqref{eq:mtp} holds if and only if the law of $\nu$ is the Palm measure of a $\sigma$-finite stationary measure on $\cM$, see Mecke \cite[Satz~2.5]{Mec} and Last and Thorisson \cite[Section~2]{LTh}.`

### Issue 7 (cosmetic). Proof of Lemma 9.4, line 1251: one line on Fubini

The last step integrates h(ν−y,−y) in y under the integral in x; this needs absolute convergence, which follows from the same bound with absolute values inside.
**7.** Old: `is bounded. So we may apply \eqref{eq:mtp} to $h$.`
New: `is bounded, also if the integrand in the definition of $h$ is replaced by its modulus. So we may apply \eqref{eq:mtp} to $h$, and Fubini's theorem can be used below.`

### Issue 8 (cosmetic). Line 485: a statement without proof or reference

**8.** Old: `The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. A more careful argument, with a computer-assisted check of inequalities for elementary functions, gives a constant that does not depend on $s$ either. We do not need this.`
New: `The constant $\eta$ of this proof tends to $0$ very fast as $s\to\infty$. We do not need a better one.`

### Issue 9 (cosmetic). Sheet N041, line 165

For 3 < s < 9 the proof of Theorem 1.1 uses κ = 1+s/3 < 4, and then the form is non-negative for signed measures as well.
**9.** Old: `that is non-negative for positive measures in every dimension, but not for signed ones (sheet of problem N055).`
New: `that is non-negative for positive measures in every dimension; for large $s$ and $d$ it is not non-negative for signed ones (sheet of problem N055).`

## Optional improvements

1. Question 10.4 of [JN19] ends with the sentence that the case ε = s/2 would be of special interest; one clause in Section 1.3 could say that it is not reached (g_s < s).
2. Line 1082: the exact locator in Vihtilä's article is Theorem 6 (measures with c_1r^s ≤ μ(B(x,r)) ≤ c_2r^s and bounded transform on L²(μ)); I know it only from the publisher's text shown by a search engine.
3. Remark 9.6: δ depends also on the metric dist.
4. Lemma 9.3 is sharp: for the counting measure on αZ^k one has n·I_n → k/2 (numerically 1.008 for k = 2, n = 60); a half sentence would explain why the exponent in Theorem 1.8(a) is exact.
5. STATUS.md, "What is new", item 6: name [JNV, Proposition 3.1]; item 5: "nearly flat" as in Issue 5.

## The points of STATUS.md

1. Lemma 3.3: positivity coefficient by coefficient is Schoenberg's argument (Lemma 3.1); the reduction to y = 0 and the polynomial P are right (P checked symbolically). 2. Lemma 3.4: the choice of ε (small) before η is consistent for small and large w. 3. Theorem 1.2: recursion, fixed point g+(g−κ)/(s−κ), and α < s−1 are right in all three ranges of s. 4. Theorem 1.1, s ≤ 3: the quotations of [SF] are exact; the two moments (4.4) are those of [SF, (5.7)] for degree 0. 5. (6.5) and the limit of the pairing: right. 6. Theorem 1.7: no norm of R enters; the count in (8.4) is right; closed balls are upper semicontinuous under vague limits, as used. 7. Theorem 1.8: all entropies are finite; one step of the mean ergodic theorem suffices; Lemma 9.4 holds for invariant a(ν). 8. Literature: Issues 1, 3, 4; for Theorem 1.8 I found no earlier statement that contains it. 9. Numbers in [SF], [SFR], [Gr], [RP], [RM]: right.

## Log
Pacific time, 29 December 2026. 21:26 start; reading order Sections 9, 8, 7, 6, 3, 5, 4, 2, 1, 10. 21:42 all sections read once, sources and companion papers compared. 21:44 literature search. 21:48 issues written. 21:51 numerical tests of the forms finished. The repository was only read. n041_AUDIT_paper_1.md was not opened. Not opened: Vihtilä's article, Eilertsen, Li–Tam, Mecke (used through [LTh]), Mattila's book. Automated reader.
