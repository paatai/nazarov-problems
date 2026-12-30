Curated by Paata Ivanisvili

# N129, paper turan-measurable-gaps ("Turán's lemma for measurable sets: frequencies without large gaps"): paper audit 1

**Verdict: ACCEPT WITH FIXES** (no fatal, no major issue; paper: 1 minor (credit), 1 cosmetic; sheet: 1 minor (credit), 1 cosmetic). All theorems and lemmas are VALID, in particular Lemma 3.2 and Lemma 2.3. Audited: paper/turan-measurable-gaps/main.tex, md5 f8c1298b853955379442a32d41575718 (version 1), commit 839ebf735; sheet problems/N129-sharp-constant-in-tur-n-s-lemma/problem.tex, md5 61eb24351deef19320789c9a006e5fb1.
Started: Wednesday, 30 December 2026, 12:23 AM PT. Finished: Wednesday, 30 December 2026, 12:43 AM PT. The report of the other auditor (n129_AUDIT_paper_gaps_2.md) was not opened.

## 1. Table of all statements

"Derived" = I derived the statement and its proof again, with all constants.

| Statement | Decision | What was checked |
|---|---|---|
| (1.2) | VALID | [L1, Theorem 1.3] with real frequencies; c_n(r) ≤ nρ^{n−1} by Laplace; c_n(r) ≤ (4r)^{n−1}, since P_k(2r−1) ≤ binom(2k,k)r^k |
| Theorem 1.1 | VALID | derived (Section 4, first proof) |
| Theorem 1.2 | VALID | derived (alternation in V_0, sign of ℓ_j, Lemma 2.3, limit h\|I\| = π) |
| Corollary 1.3 | VALID | derived; coefficients may be 0 |
| Theorem 1.4 | VALID | derived (all of Section 5); 20.988 < 21 |
| Lemma 2.1 | VALID, known | derived; it is Theorems 2 and 3 of Voorhoeve 1979 (issue 1) |
| Corollary 2.2 | VALID, (b) known | derived; (b) is Corollary 3 of Voorhoeve 1979 (issue 1) |
| Remark on dimensions after it | VALID | derived |
| **Lemma 2.3** (case of equality) | VALID | derived, see 3.2 |
| Lemma 3.1 | VALID | derived |
| **Lemma 3.2** (Goluzin, area method) | VALID | derived, see 3.1; cosmetic issue 2 |
| Lemma 3.3 (a), (b), Remark 3.4 | VALID | derived; −2 log cos 1.095 = 1.56157 < π/2; 2.19474 |
| Lemma 4.1, choice of the nodes, (4.1), (4.2) | VALID | derived |
| Remark 4.2 | VALID | limit 2 sin((h\|I\|−2π)/2) computed from [L2, Lemmas 10.2, 10.3] |
| Lemma 5.1 | VALID | derived; sharp for one interval with all poles in its midpoint |
| 5.2 to 5.7 | VALID | derived, all numbers |
| Section 6 | VALID | agrees with the theorems |

## 2. Issues

Line numbers refer to main.tex with the md5 above. **Fatal: none. Major: none. Paper: 1 minor, 1 cosmetic. Sheet: 1 minor, 1 cosmetic (issue 3).**

**1. (minor, credit; must be repaired) Section 1.3 "Zeros", line 105; Lemma 2.1, line 115; Corollary 2.2(b), line 140; bibliography.** Lemma 2.1 and Corollary 2.2(b) are not new. M. Voorhoeve, *A generalization of Descartes' rule*, J. London Math. Soc. (2) 20 (1979), 446–456, proves for f = Σc_k exp(α_k z) with real α_k and c_k ≠ 0: the total variation of arg f on the real line is at most Σ|Arg(c_{k+1}/c_k)| (Theorem 2 = Lemma 2.1(a)); |2πN − (s−r)(α_m−α_1)| is at most the sum of the angles on the two boundary lines (Theorem 3 = Lemma 2.1(b)); if (s−r)(α_{k+1}−α_k) < π for all k, then N ≤ m−1 (Corollary 3 = Corollary 2.2(b), first for gaps smaller than π/l; the case π/l follows by smaller strips). I read the preprint (Mathematisch Centrum, ZW 115/78, ir.cwi.nl/pub/6828), not the journal version. So "is a refinement of this bound" needs the credit, and "The general lower bounds that we know depend on the largest frequency and not on the gaps" is no longer true. I found nothing like Lemma 2.3 (case of equality, needed for Theorem 1.2) in his paper.

Line 105: replace "Lemma~\ref{lem:zeros} is a refinement of this bound. It shows that there are at most $n-1$ zeros if all gaps are at most $\pi/l$." by

```latex
Voorhoeve \cite{Vo} refined this bound by means of the angles between neighbouring terms of $p$. Lemma~\ref{lem:zeros} is contained in his Theorems~2 and~3, and by his Corollary~3 there are at most $n-1$ zeros if all gaps are smaller than $\pi/l$. We give a short proof, because we also need the case of equality (Lemma~\ref{lem:monotone}).
```

In the same line delete the last sentence, "The general lower bounds that we know depend on the largest frequency and not on the gaps."

Line 115: insert before `\begin{lemma}\label{lem:zeros}`

```latex
The next lemma and part (b) of the corollary after it are due to Voorhoeve \cite[Theorems~2 and~3, Corollary~3]{Vo}.
```

Bibliography, after [Tu] (line 460):

```latex
\bibitem[Vo]{Vo}
M.~Voorhoeve, \emph{A generalization of Descartes' rule}, J. London Math. Soc. (2) \textbf{20} (1979), no.~3, 446--456. We use the numbering of the preprint ZW 115/78, Mathematisch Centrum, Amsterdam, 1978.
```

The same credit is missing on the sheet (issue 3).

**2. (cosmetic) Lemma 3.2, proof, lines 199 and 207.** The sign in Green's formula depends on the orientation of Γ, and the last formula uses F(z,ζ) = F(ζ,z) and Σδ_ν = 0. Replace "let $\Gamma$ be the image of the circle $|\zeta|=R$ under $G$" by the first text and "Finally $\sum_{\mu,\nu}\gamma_\mu\delta_\nu F(z_\mu,z_\nu)=\sum_\nu\delta_\nu g(z_\nu)=\sum_{j\ge1}g_jy_j$" by the second one:

```latex
let $\Gamma$ be the image of the positively oriented circle $|\zeta|=R$ under $G$
```

```latex
Finally, since $F(z,\zeta)=F(\zeta,z)$ and $\sum_\nu\delta_\nu=0$, we have $\sum_{\mu,\nu}\gamma_\mu\delta_\nu F(z_\mu,z_\nu)=\sum_\nu\delta_\nu g(z_\nu)=\sum_{j\ge1}g_jy_j$
```

**3. (minor credit and cosmetic, sheet only) problem.tex, line 170 and the "Proof in brief" of the sixth item.** (a) The zero count needs the credit. Replace "(1) The argument principle and Descartes' rule on vertical lines give: if all gaps are at most $h$, then no sum $p\ne0$ with these frequencies has more than $n-1$ zeros in an open vertical strip of width $\pi/h$." by the first text, and add the second one to the bibliography. (b) F has at most N poles, so "Boole's identity $|\{|F|>y\}|=2N/y$" must be "Boole's identity $|\{|F|>y\}|\le2N/y$".

```latex
(1) If all gaps are at most $h$, then no sum $p\ne0$ with these frequencies has more than $n-1$ zeros in an open vertical strip of width $\pi/h$. This is due to Voorhoeve \cite[Corollary~3]{Vo}; the proof uses the argument principle and Descartes' rule on vertical lines.
```

```latex
\bibitem{Vo} M.~Voorhoeve, \emph{A generalization of Descartes' rule}, J. London Math. Soc.\ (2) \textbf{20} (1979), no.~3, 446--456; DOI 10.1112/jlms/s2-20.3.446.
```

## 3. Own derivations (Lemma 3.2, Lemma 2.3 and the main steps)

**3.1 Lemma 3.2 (Goluzin by the area method).** The function (G(z)−G(ζ))/(z−ζ), with G′(z) on the diagonal, is holomorphic, symmetric and free of zeros in 𝔻×𝔻, which is simply connected. So F exists and is symmetric.
- *Branch at ∞.* Let max|z_μ| < R′ < R. The complement of G({|ζ| ≤ R′}) in the sphere is a simply connected domain that contains M. There Ψ′(w)dw = Σγ_μ dw/(w−G(z_μ)) is holomorphic, also at ∞, because Σγ_μ = 0 gives Ψ′ = O(w^{−2}). So Ψ exists and is bounded at ∞.
- *Expansion.* The derivative of Ψ(G(ζ)) is g′(ζ) + Σγ_μ/(ζ−z_μ), and Σγ_μ/(ζ−z_μ) is the derivative of Σγ_μ log(1−z_μ/ζ), again because Σγ_μ = 0. So the coefficients of Ψ∘G on |ζ| = R are g_j for ζ^j and −x_j/j for ζ^{−j}, j ≥ 1.
- *Sign.* For a bounded domain Ω with positively oriented boundary ∫_Ω|Ψ′|²dA = (1/2i)∫_{∂Ω}Ψ̄dΨ. For M cut off at |w| = ρ the outer circle gives O(ρ^{−1}) → 0, and Γ is run through in the negative direction. This gives the minus sign. For Σa_mζ^m one has ∮Ψ̄dΨ = 2πiΣm|a_m|²R^{2m}. So the area is π(Σ|x_j|²R^{−2j}/j − Σj|g_j|²R^{2j}) ≥ 0, as printed.
- *Limit.* |x_j| ≤ Cq^j with q = max|z_μ| < 1, so the first sum tends to Q(γ) by dominated convergence, the second one increases to Σj|g_j|².
- *End.* Σγ_μδ_νF(z_μ,z_ν) = Σδ_νg(z_ν) by the symmetry of F, and g_0 disappears since Σδ_ν = 0. Then Cauchy–Schwarz with the weights j and 1/j. The points z_μ need not be different. The bound is attained for the Koebe function, real points and γ = δ. **VALID.**

**3.2 Lemma 2.3.** n ≥ 2, l = β−α, hl < π.
- *No coefficient is 0.* If inner coefficients vanish, a gap that consists of k ≥ 2 old gaps has the term μl + ang(α) + ang(β) < kπ + 2π ≤ 2πk, strictly; the k's add up to n−1; so 2πN < 2π(n−1). If the first or last coefficient vanishes, the k's add up to at most n−2. Both contradict N = n−1.
- *Equality.* Each term of (2.1) is at most 2π (four cases: 2(φ+m), 2π, 2|φ|, 2m). A slightly wider strip still satisfies the gap condition, so q ≠ 0 on both lines. From 2π(n−1) = (λ_n−λ_1)l + V_β − V_α and V_β ≤ Var_β ≤ Σang_j(β), −V_α ≤ Σang_j(α) all inequalities are equalities. V_β = Var_β means that the argument is nondecreasing in y. With d/dy arg q(β+iy) = Im(iq′/q) = Re(q′/q) the claim follows.
- *Real intervals.* For β ∈ (τ,b] and α < a close to a the strip contains [a,τ] and h(β−α) < π. At the real point β the inequality is (log|q|)′(β) ≥ 0. In Theorem 1.2 it is used with τ = t_n′ and b = x. **VALID.**

**3.3 Sign rule.** Φ_f = κ′(s)Φ_G, and e^B has the exponent B = ΣΣγ_μδ_νF with γ = (1,0,−1), δ = (0,1,−1). For real points z = tan(u/2) one has 1−z² = cos u/cos²(u/2) and 1−z_1z_3 = cos((u_1+u_3)/2)/(cos(u_1/2)cos(u_3/2)), so Q(γ) ≤ −log(cos u_1 cos u_3) ≤ −2 log cos 1.095 < π/2. Hence Re e^B > 0.

**3.4 Closing the gaps.** Seen from the node t_j the other nodes move towards t_j: t_i″ = t_i − (δ_i−δ_j). One node at a time, first those to the right of t_j from the inside to the outside, then those to the left; no two nodes meet, and no node meets x. By the sign rule |ℓ_j(x)| does not decrease. The compression σ maps E′ onto J because E′ is closed; Fekete points in J give |ℓ_j| ≤ 1 on J, and (1.2) for J ⊂ [a,x] gives the factor c_n(r) with |[a,x]|/|J| ≤ r.

**3.5 Theorem 1.4.** The step that could hide a gap is the existence of the maximal pair: W ≤ m+ε near c = b (for a zero of order m at b by divided differences, |p(t)| ≤ |p^{(m)}(b)||t−b|^m/m!), W → −∞ for x → −∞, W upper semicontinuous. For x* = c* the comparison with c > c* gives W ≤ m, a contradiction. The maximum in x at an interior point gives Re p′(0) = −m and |p(t)| ≤ (1+|t|)^m for t ≤ 0, and Im p′(0) and σ have opposite signs. All later estimates follow with the printed numbers.

## 4. Tests (support only; EX/n129_gaps_audit1_code)

- `constants.py`: all numbers of Sections 1, 3 and 5 in 40 digits: correct. c_n(r) ≤ min{nρ^{n−1}, (4r)^{n−1}} for n ≤ 60.
- `lemmas.py`: Lemma 3.2 for 40000 random data (Koebe function and its square root transform, z+cz², Möbius maps): quotient at most 1.000000, attained. Lemma 2.3 for 250 lists with real and complex zeros. Lemma 3.3 for up to 1000 configurations in 60 digits, also with h(b−a) = 2.6 and 3.1415 without symmetry: no wrong sign (this supports the last sentence of Remark 3.4).
- `theorems.py`: Theorems 1.1, 1.2 and 1.4 against linear programming (1200 random lists and sets, n ≤ 6, r ≤ 12): the largest quotient by c_n(r) is 0.55.
- `poles.py`: Lemma 5.1 in 4000 cases: no violation; equality for one interval with all poles in its midpoint.

Such tests can only refute. They found no counterexample.

## 5. Sources, introduction, sheet

**Opened.** Friedland, arXiv:2606.24823, Theorem 1.2 (geometric mean, absolute constant not specified, complex exponents): quoted correctly. Nazarov–Sodin–Volberg, arXiv:math/0108212, Section 2 ("a Markov-type 'moving zeroes' argument"): quoted correctly. Voorhoeve (preprint, issue 1). The companion papers [L1] (version 1), Theorem 1.3, and [L2] (version 1.3), Theorems 1.1 and 1.2, Proposition 1.4, Lemmas 10.2 and 10.3: numbers and statements agree. **Crossref data compared:** Langer, Nehari, Troch, Carnicer–Mainar–Peña. **Not opened:** Nazarov 1993 (the archived draft could not be reached; Theorem 1.5 with 316 agrees with catalog/papers/P005.md, but I could not check the numbers "Section 1.4" and "Lemma 1.3"), Goluzin's book, Boole, Turán, Remez, Troch, Carnicer–Mainar–Peña, Nehari and Langer (texts).

**Introduction and abstract.** Every sentence follows from the theorems, except for the paragraph "Zeros" (issue 1). "In general it is false" (moving zeros for exponential sums) is right: for n = 2 the derivative is (h/2) sin(h(x−x*)/2)/(sin(h(x−s)/2) sin(h(x*−s)/2)), and its sign changes when h(x−x*) exceeds 2π. Three searches found no earlier version of the main theorems.

**Turán's lemma in 5.5** is quoted with the constant 4e from a book that neither the integrator (STATUS.md) nor I opened. This is harmless: (1.2) with c_n(r) ≤ (4r)^{n−1} contains it (optional item 1).

**Sheet** (md5 61eb24351deef19320789c9a006e5fb1). First page, the items on lists without large gaps and on the constant 21, "Open" (1) and "What would be enough for lim sup A_n^meas = 4" agree with the paper and are correct; the reduction to finitely many ratios is right. Repairs: issue 3. I did not audit the other items, in particular not Theorem 10.1 of the third paper. After the audits: "draft, paper audit pending" in the last paragraph of "Our progress", and "the fourth is a draft" on the first page.

**Formal points.** Author line, pdfauthor, acknowledgment sentence: correct. No other names of companies or products, no e-mail addresses. Rebuild: 10 pages, no errors, no undefined references, no overfull boxes, text identical with the delivered PDF; all 13 references are cited.

**Record of the target.** `targets/turan-measurable-all-ratios/AUDIT.md` lists Lemma Z and Corollary Z1 without a source; the credit to Voorhoeve belongs there, too.

## 6. Optional improvements

1. Section 5.5: "Turán's lemma \cite{Tu} for intervals $J\subset I$ (it also follows from \eqref{eq:interval}) is the inequality". Then Theorem 1.4 does not depend on an unopened source.
2. Lemma 3.2: one can remark that the bound is sharp (Koebe function, real points, γ = δ).
3. Remark 3.4: say up to which value the sign rule was tested (here: h(b−a) up to 3.1415, n ≤ 7).

## Log
- 12:23 AM PT md5 checked; STATUS.md read
- 12:24 AM PT Section 2 derived: Lemma 2.1 (indicatrix, Descartes, argument principle with the signs of all four sides), Corollary 2.2 (four cases, Hurwitz), remark on dimensions: VALID. Lemma 2.3: VALID (a missing inner coefficient gives a term < k pi + 2 pi <= 2 pi k for k >= 2, a missing outer one loses a gap; equality forces V_beta = total variation, so the argument increases; d/dy arg q = Re q'/q; use on [a,tau] correct, n = 1 trivial). Lemma 3.1: VALID.
- 12:26 AM PT Section 3: Lemma 3.2 derived line by line: VALID (F symmetric, holomorphic on D x D; Psi' dw = O(w^-2) dw is holomorphic at infinity since sum gamma = 0, so Psi exists on a simply connected neighbourhood of M; int_M |Psi'|^2 = -(1/2i) int_Gamma conj(Psi) dPsi with Gamma counterclockwise, circle at infinity gives 0; = pi (sum |x_j|^2 R^-2j / j - sum j |g_j|^2 R^2j); R -> 1 by monotone / dominated convergence; g_0 drops out since sum delta = 0). Lemma 3.3 (a), (b), Remark 3.4 (2.1947): VALID.
- 12:26 AM PT Section 4: Lemma 4.1 (order of moves, signs, translation), map sigma onto J, (4.1), (4.2), proofs of Theorems 1.1 and 1.2 (Fekete points; Haar space V_0 of dimension n-1, n alternation points, sign (-1)^(n-j), Lemma 2.3 on [t_n', x]), Corollary 1.3, limit h|I| = pi: VALID. Remark 4.2: limit 2 sin((h|I|-2pi)/2) confirmed by hand.
- 12:27 AM PT Section 5 derived: Lemma 5.1 (compact E, N_0 = 0, continuity and subharmonicity in z_k on the sphere minus E, Boole, integral (1+1/a) log(1+a), concavity of e^l), 5.2 (concavity over E_1, E_2), 5.3 (W upper semicontinuous; k < m, k = m with divided differences; maximum exists; x* = c* excluded), 5.4 (Re p'(0) = -m, choice of sigma, q has at most m terms), 5.5 (Turan with 4e also follows from (1.2); Poisson integral), 5.6 (Poisson-Jensen, 2R/(R-t)^2, Fourier series, Schwarz-Pick in a strip), 5.7: VALID.
- 12:29 AM PT Tests: constants.py (all numbers of Sections 1, 3, 5 correct in 40 digits; c_n(r) <= min for n <= 60); lemmas.py: Lemma 3.2 on 40000 random data (ratio at most 1, attained for the Koebe function), Lemma 2.3 (250 lists, complex zeros), Lemma 3.3 (1000 configurations, also h(b-a) = 2.6 and 3.1415 without symmetry): no violation
- 12:31 AM PT theorems.py: Theorems 1.1, 1.2, 1.4 against linear programming (1200 random lists and sets, n <= 6, r <= 12): largest value/c_n(r) = 0.55, no violation
- 12:31 AM PT Companion papers: [L1, Theorem 1.3] (Imaginary parts 0) gives the first part of (1.2), and c_n(r) <= (4r)^(n-1) follows from P_k(2r-1) <= binom(2k,k) r^k; [L2, Theorems 1.1, 1.2, Proposition 1.4, Lemmas 10.2, 10.3] are quoted correctly (versions 1 and 1.3); Remark 4.2 recomputed from Lemmas 10.2, 10.3: limit 2 sin((h|I|-2 pi)/2)
- 12:35 AM PT Sources: Friedland, Theorem 1.2 (geometric mean, absolute constant not specified, complex exponents) and NSV, Section 2 (Markov-type moving zeroes) read: quoted correctly. Crossref: Langer, Nehari, Carnicer-Mainar-Pena agree. Nazarov 1993: archived draft not reachable (connection refused); Theorem 1.5 with 316 agrees with catalog/papers/P005.md
- 12:35 AM PT Literature search (3 queries): M. Voorhoeve, A generalization of Descartes' rule, J. London Math. Soc. (2) 20 (1979), bounds the variation of the argument and the zeros in a strip by the angles between neighbouring terms: to be compared with Lemma 2.1
- 12:36 AM PT ISSUE (credit): Voorhoeve 1979 (preprint ZW 115/78 of the Mathematisch Centrum, read page by page at ir.cwi.nl/pub/6828): Theorem 2 = Lemma 2.1(a) (total variation of the argument on a line <= sum |Arg(c_{k+1}/c_k)|), Theorem 3 = Lemma 2.1(b), Corollary 3 = Corollary 2.2(b) ((s-r)(alpha_{k+1}-alpha_k) < pi for all k implies at most m-1 zeros in the strip). The sentences of Section 1.3 ("a refinement"; "The general lower bounds that we know depend on the largest frequency and not on the gaps") must be changed
- 12:37 AM PT Sheet: items 5 and 6, first page, 'Open' (1) and 'What would be enough' compared with the paper: correct (reduction to finitely many ratios checked); line 170 needs the credit to Voorhoeve
- 12:38 AM PT poles.py: Lemma 5.1 in 4000 random cases (real, complex and multiple poles): no violation
- 12:39 AM PT Sections 1 and 2 of this report written
- 12:39 AM PT Sections 3 to 6 of this report written
- 12:42 AM PT all replacements of Section 2 applied to copies: each passage occurs once; paper 10 pages, sheet 12 pages, no errors, no undefined references; numbers of statements unchanged
- 12:43 AM PT finished
