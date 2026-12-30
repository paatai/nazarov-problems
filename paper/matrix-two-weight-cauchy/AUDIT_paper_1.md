Curated by Paata Ivanisvili

# N013, paper matrix-two-weight-cauchy: paper audit 1

**Verdict: ACCEPT WITH FIXES** (no fatal, no major issue; 2 minor, 2 cosmetic). Theorems 1.1, 1.2 and 1.4: VALID. Audited: EX/integration/n013/paper/matrix-two-weight-cauchy/main.tex, md5 f0b8bfeeb7510e6a809d64aba66c24d4 (version 0.2).
Started: Tuesday, 29 December 2026, 10:52 PM PT. Finished: Tuesday, 29 December 2026, 11:28 PM PT. The report of the other auditor (n013_AUDIT_paper_2.md) was not opened.

## 0. Decisions

| Theorem | Decision |
|---|---|
| Theorem 1.1 (constant test vectors, every r) | **VALID** |
| Theorem 1.2 (commutators, constant test vectors, no A₂ condition) | **VALID** |
| Theorem 1.4 (i) growth log r, (ii) trace class commutators | **VALID**; (11.1) is quoted from Goldberg, and the quotation is correct |

No fatal, no major issue; 2 minor (credits), 2 cosmetic. The sheet may be strengthened: exact sentences in Section 6.

## 1. Table of all statements

"Derived" = I derived the proof again line by line, with constants and exponents.

| Statement | Verdict | What was checked |
|---|---|---|
| Lemma 2.1, proof of Theorem 1.2 | VALID | derived; r³(r²·r^{1/2}s + s) = r^{11/2}s; 𝒜 ≤ 2‖X‖; invariance under R |
| Proposition 1.3 | VALID | derived (Steps 1 to 3); 196; Σ(π/16)^l = 0.244; also for \|I\| = 1 |
| Lemmas 3.1 to 3.4 | VALID | derived; 28, 56; Bernstein's inequality gives 2n²b |
| Lemma 4.1, setting (4.5), (4.6), Lemma 4.3 | VALID | derived; exponents for γ = 1/8: 5/8 and 2 − 6γ = 5/4 |
| Proposition 4.2 | VALID | from Lemmas 4.3, 5.1, 5.2, 6.2, 7.1 |
| Lemma 5.1 (i), (ii) | VALID | derived; the weak hypothesis (only where L_Q ≠ 0) is enough |
| Lemma 5.2 | VALID | derived; 7/3, 7/48, 7/12 |
| Lemma 6.1 | VALID | derived; 8d²·8d². It also follows, with 4d², from Theorem 1.2 of Chen's preprint |
| Lemma 6.2 | VALID | derived; all four parts |
| Lemma 7.1 | VALID | derived |
| Section 8: (8.1), estimate of V_{j,i}, (8.4), (8.6), (8.7) | VALID | derived; (8.6) also checked numerically |
| Lemma 9.1, Section 9 | VALID | derived; 11.05·4·8^{1/2} < 200; cases (I), (II), (III) |
| Proposition 11.1, Theorem 1.4 | VALID | derived, given (11.1) |
| Remarks 9.2, 9.3, Section 12.1, 12.2 | VALID | derived |
| Section 12.3 | not proved in the paper, says so | consistent with version 0.1 |

## 2. Issues

Line numbers refer to main.tex with the md5 above.

**1. (minor, credit) Section 1.4, "Matrix weights and matrix measures", line 148: the exact growth log r.** Goldberg and Nazarov–Pisier–Treil–Volberg proved the lower bound. The upper bound C(log n)² for the quadratic form is due to N. H. Katz and to Nazarov, Treil and Volberg. (I take this from Goldberg's remarks after his Theorem 1; I did not open Katz or [NTV97].) Replace "the exact growth $\log r$ is due to Goldberg \cite{Go} and to Nazarov, Pisier, Treil and Volberg \cite{NPTV}." by the first text, and add the second one before \bibitem{L} (line 1116):

```latex
the exact growth $\log r$ follows from the upper bound of Katz \cite{Kat} and of \cite{NTV97} and the lower bound of Goldberg \cite{Go} and of Nazarov, Pisier, Treil and Volberg \cite{NPTV}.
```

```latex
\bibitem{Kat} N.~H. Katz, \emph{Matrix valued paraproducts}, J. Fourier Anal.\ Appl.\ \textbf{3} (1997), special issue, 913--921; DOI 10.1007/BF02656495.
```

**2. (minor, credit) Section 1.5, line 153: what is taken from \cite{LSVW}.** (a) The estimate of V_{j,i} in Section 8.1 (decay 2^{−(1−γ)(j−i)}, orthogonality for fixed j−i) is also in their Section 3.2; the paper does not say so. (b) Their b_{S,Q} is B[Q]T1_S, the sum over Q ⊆ P ⊆ S (their Section 3.3); here b_{S,Q} is D[Q]T1_{𝕋∖S}, the sum over P ⊋ S. (c) In ℝⁿ their differences annihilate the polynomials of degree at most n (their Section 1.4), not of degree at most one. Replace "the operators $a_{P,Q}$ and $b_{S,Q}$ of Section~\ref{sec:main}, the way" by the first text and "In that paper the differences annihilate all polynomials of degree at most one, as" by the second one:

```latex
the operators $a_{P,Q}$ and, up to the passage to the complement of $S$, the operators $b_{S,Q}$ of Section~\ref{sec:main}, the estimate for the sums $V_{j,i}$ in Section~\ref{sec:proofmain}, the way
```

```latex
In that paper the differences annihilate all polynomials of degree at most $n$ (of degree at most one on the line), as
```

**3. (cosmetic) Section 11, (11.1), line 1022: small r.** Goldberg's example lives in ℂ^{n+1} and gives c(log n)², which says nothing for r = 2. Insert before "(An earlier result of this kind":

```latex
(For small $r$ take $A_{[0,1)}=1$, all other $A_I=0$, and $f$ constant.)
```

**4. (cosmetic) Lemma 4.3 (i), line 415.** The first bound by N uses t ≤ |P|/2. Replace "give, for $y,y'\in P'$," by:

```latex
give, since $t\le\frac12|P|$, for $y,y'\in P'$,
```

## 3. Own derivations: Theorems 1.1 and 1.2 with constant vectors

**3.1 What has to be shown.** With differences that annihilate only constants, the kernel expanded at the centre x_Q of an arc Q keeps the term (χ(x) − χ(x_Q))·X_k, X_k = ∫_{F_k}k₁(x_Q,y)dσ(y), for the part of T(1_𝕋e) that comes from F_k = {dist(y,P_k) > |P_k|}, P_k the k-th ancestor of Q. In the older proofs this term needs the energy condition, that is, a bound for sums over arbitrary families of disjoint arcs. Here one needs only, for one arc Q,

Σ_k 4^{−k}∫_{P_k}|χ − χ(x_Q)|²⟨dw X_ke,X_ke⟩ ≤ C(d)𝒜₀²⟨M̃_Qe,e⟩.  (*)

**3.2 (*) for d = 1, in three lines.** Let A_i = P_i∖P_{i−1}, W_i = w(P_i), V_k = ∫_{F_k}dist(x_Q,y)^{−2}dσ. The left side is at most C|Q|²Σ_n4^{−n}Σ_iw(A_i)V_{i+n}², because 4^{−k}|P_i|² = 4^{−(k−i)}|Q|². The numbers V_i decrease and W_iV_i ≤ 4𝒜₀² by the A₂ condition. Abel summation gives Σ_iw(A_i)V_i² ≤ Σ_iW_i(V_i² − V_{i+1}²) ≤ 2Σ_iW_iV_i(V_i − V_{i+1}) ≤ 8𝒜₀²V_0, and |Q|²V_0 ≤ 4M̃_Q. The naive bound (each term by A₂ alone) loses the number of scales; the common centre x_Q and the weights 4^{−k} save it. This is Hardy's inequality, and no energy condition is hidden in it.

**3.3 (*) for matrices.** W_i, V_i do not commute, so Abel summation is replaced by Lemma 6.1. I checked it independently: for H > 0, Δ ≥ 0, H^{−1} − (H+Δ)^{−1} ≥ (H+Δ)^{−1}Δ(H+Δ)^{−1}. Step 1 with H = V_i^{−1} + λW_{k,i−1}, Δ = λw_i telescopes, because V_{i+1} ≤ V_i makes R_{i+1}^− ≤ R_i; Step 2 is the dual telescoping for B_k. The parameter λ is removed by Cramer's rule and Lemma 3.4, at the price d² each time.

**3.4 Why (*) is enough.** Lemma 5.1 (ii) needs N_Q = Σ_{P⊇Q}4^{−ℓ(P,Q)}S_P ≤ K·M_Q only where L_Q ≠ 0. Reason: (5.8) follows from the two formulas (5.6), (5.7) for G_Q(λ) by telescoping and uses no hypothesis; K enters only in det(1+λD_Q) ≤ (1+Kλ)^d for the finitely many Q in the sum. If L_Q ≠ 0, then a good arc J of length 2^{−s−1}|Q| lies in Q, and (4.6) gives M̃_Q ≤ C_sΛM_Q. So (*) and the tests give K = C_sΛ(𝔱 + d²𝒜₀)².

**3.5 (4.6) can be achieved.** Lemma 9.1: M_P is small compared with M̃_P only through points y that an end point of a dyadic arc A of the fixed length 2^l|P| separates from J, with 2^l|P| ≥ ½η^{−1/2}(|P| + dist(y,J)). The number l depends on y, |P| and J, not on the random shift. So the probability is at most dist(y,J)/|A| ≤ 2η^{1/2}; Fubini and Markov for tr R give 4rη^{1/2}, and the factor 2^{−2γi} in η makes the sum over the scales converge.

**3.6 Where tests are used.** T(1_Se) for S ∈ 𝒟 (α_k, first term on the right of (8.6)), T(1_{I′}e) for children in (III), T(1_𝕋e) at the top. All vectors are constant. Powers of r: (Λd⁴)^{1/2} with Λ = Cr² gives r³; 𝒜₀ ≤ Cr^{1/2}𝒜 gives r^{5/2}𝒜. For Theorem 1.2, 𝒜₀ ≤ Cr^{1/2}𝔱 by Proposition 1.3 gives r^{11/2}.

## 4. Own derivation: Theorem 1.4

**4.1 Idea.** σ has one atom τ_L with mass 2^{−m}·1 for each leaf L. w has an atom c_I at distance d_I from the cluster {τ_L : L ⊆ I}, whose diameter is at most 2εd_I, and every other τ_L is at a distance of at least d_I/(2ε). So (T₁f)(c_I) ≈ |I|⟨f⟩_I/(c_I − τ_I), and with w_I = d_I²|I|^{−2}A_I the norm of T₁f in L²(w) is (2π)^{−1}(Σ⟨A_I⟨f⟩_I,⟨f⟩_I⟩)^{1/2}, up to Cε2^mr^{1/2}. This is Goldberg's Carleson embedding, of norm at least c₀log r.

**4.2 The tests stay bounded.** T_ϱ on 1_Ge: the vector is constant, so only the scalar measures ⟨A_Ie,e⟩ occur, and the scalar embedding theorem applies (constant 4). T_ϱ* on 1_Ge: ‖T_ϱ*(1_Ge)‖ ≤ Σ_{c_I∈G}x_I with x_I = ⟨w_Ie,e⟩^{1/2}. If d_k decreases so fast that w_{I_n} ≤ 4^{−n}w_{I_k} for k < n (possible, because all A_I are positive definite), this is at most 2(Σx_I²)^{1/2}. Both bounds hold for all arcs G and all ϱ < 1, by |ξ − ϱζ| ≥ 2dist(ξ,ζ).

**4.2a Tests with polynomials of degree at most D** (needed for the sheet, whose tests have degree one). On 1_Gp with p = Σζ̄^ja_j the values lie in a space of dimension D+1. With an orthonormal basis e_0,…,e_D and Cauchy–Schwarz the scalar embedding theorem gives ‖T_ϱ(1_Gp)‖² ≤ 3(D+1)‖1_Gp‖². For T_ϱ* the first D+1 atoms of w in G control all coefficients of q, because a polynomial of degree at most D with D+1 zeros vanishes and w_I > 0. So d_n can be chosen with x_n ≤ 2^{−n}(x_{k_0}² + … + x_{k_D}²)^{1/2} for all k_0 < … < k_D < n, and Σx_I ≤ ((D+1)^{1/2} + 1)‖1_Gq‖. So Theorem 1.4 holds for the tests with polynomials of degree at most D as well, as the paper says in Proposition 11.1 and at the end of (ii).

**4.3 Order of the choices.** m, A_I, f; then ε (depends on m, r); then d₁, d₂, … one after the other. This is consistent, because t_{I_k} contains only d_J with J longer than I_k, so c_{I_k} and w_{I_k} depend on d₁,…,d_k only.

**4.4 (ii).** Direct sum of the examples with log r_n ≥ n and the scaling σ_n → η_n²σ_n, w_n → η_n^{−2}w_n, which leaves the quotients in the tests unchanged. tr w_n(𝕋) can be made as small as one likes (d₁ small), so A and B are Hilbert–Schmidt. The compression of X to the n-th block solves an equation with a unique solution, −T₁, of norm at least cn. So X is unbounded.

## 5. Tests (support only)

My files in EX/n013_audit1_code: lemmas.py, growth.py, growth_degree1.py, attack_constant_tests.py and the four files out_*.txt. The other 17 files there are older (8:32 to 8:46 PM PT); I neither made nor used them.

*lemmas.py.* Lemmas 5.1, 6.1 and 7.1 with random positive semidefinite matrices (also singular ones), as operator norms, that is, for all f at once. Largest ratios: 5.1 (i) 1.000 (claimed 1); 5.1 (ii) 0.13 of 8Kd²; 7.1 0.13 of 8d²; 6.1 1.36 (claimed 64d⁴). Identity (8.6): relative error below 10^{−13}.

*attack_constant_tests.py.* A hill climb for N/(𝔱 + 𝔱*) with N = ‖T₁‖ and the tests on 1_Ie, e constant, all arcs I. It moves the positions and the matrix weights; σ and w have n atoms each. Largest values in all runs (random starts, and starts at the best scalar configuration), evaluated again in 60 digits:

| n | 2 | 4 | 8 | 16 |
|---|---|---|---|---|
| r = 1 | 0.605 | 0.659 | 0.690 | 0.699 |
| r = 2 | 0.605 | 0.666 | 0.677 | 0.693 |
| r = 3 | 0.586 | 0.657 | 0.674 | 0.681 |

Every scalar example is also an example for r = 2 and 3. So where the values for r ≥ 2 are smaller, the climb is incomplete (for r ≥ 2 and n = 16 it made one start). Started at the best scalar configuration it raises the value by at most 1.5 percent when the matrices are free (r = 2 with n = 2, 4, 8; r = 3 with n = 4). I see no sign that constant vectors are weaker for r = 2, 3 than for r = 1. The climb is limited by time, so the last digits are not reproducible.

*growth.py, part 1.* Cantor-like measures with random directions, r = 1, 2, 3, with 2 to 64 atoms: N/(𝔱 + 𝔱*) is at most 0.57 and does not grow with the number of scales.

*growth.py, part 2, and growth_degree1.py.* The construction of Section 11 with random positive definite A_I, r = 2, 3 and m = 1, 2, 3 (not all combinations), in 400 and 600 digits, all arcs, lists of 12 to 48 values of ϱ up to ϱ = 1. The tests are at most 0.18, with constant vectors and with polynomials of degree one (proved bounds: 1.7 to 2.5), and 2π‖T₁‖/‖Carleson embedding‖ lies between 0.998 and 1.010. This checks the bounds for the tests and the reduction to the Carleson embedding. It does not show the growth log r, because the A_I are not Goldberg's and r is small.

Such programs can only refute. They found no counterexample.

## 6. Quoted results, credits, sheet

**Sources.** *Opened:* Goldberg (author's version, complete; Theorem 1 is (11.1) in dyadic form, with c(log n)² for the quadratic form); Li–Shen–Volberg–Wick (abstract, Section 1.4, Sections 3.1 to 3.3, a part of 3.4); Hytönen (Theorem 1.1, Corollary 3.6); Chen (definition (1.2), Theorem 1.2, Proposition 5.2: the constant 2d is optimal, so "sharp constant 4d²" is right); Culiuc–Treil (Lemma 2.2, there with e²n²); Rydhe, arXiv:1608.06728 (introduction, for the statement of [NPTV]). *Title, abstract or single passages:* Bickel–Culiuc–Treil–Wick, Domelevo et al. (both). *Not opened:* all other entries, among them [NPTV], [NTV97], Katz, Kapustin, Rosenblum, Lin–Sine, Badea, Cotlar–Sadosky, Treil–Volberg, Rahm–Sawyer–Wick. The quotation from Nazarov–Volberg agrees with the project's record (catalog/papers/P024.md), including "critirea"; I did not see the article itself. Two short searches for an earlier theorem with two matrix measures found nothing beyond the quoted papers.

**The sheet may be strengthened.** Scope: I compared the first page, Section 2 and Part D of the sheet (md5 29615109…) with the paper and found no mistake there. I did not audit Parts A, B and C. The passages below become out of date if the coordinator accepts (iv) and (v). State of the checks at this moment: writer and one auditor (this report). The word "solved" on the sheet does not depend on (iv) and (v). Line numbers refer to problem.tex.

*(S1) First page, item 2, lines 44 and 48.* Replace "exists if and only if $M_A$, $M_B$ satisfy the joint Poisson-$A_2$ condition (Part~D) and the Cauchy transforms" by "exists if and only if the Cauchy transforms", and "on the functions $\mathbf 1_Ip$, where $I$ is an arc and $p$ a vector polynomial of degree at most one." by:

```latex
on the functions $\mathbf 1_Ie$, where $I$ is an arc and $e\in\C^r$ a constant vector. (A joint Poisson-$A_2$ condition for $M_A$, $M_B$ follows from these tests; see Part~D.)
```

*(S2) "Not settled", line 52.* Replace "The factors in~2 depend on $r$; their true growth is not known. For $r\ge2$ this sheet does not decide whether constant vectors $p$ suffice." by:

```latex
The best factors in~2 grow at least like $\log r$ and at most like $r^{11/2}$; their true growth is not known. For commutators of trace class and infinite rank the same tests are necessary, but not sufficient (Part~D, (v)).
```

*(S3) Part D, after (iii), line 347.* (v) is stated with $\mathfrak T_\varrho$, the tests with $e_0$ and $e_1$; this is stronger than with constant vectors, and Proposition 11.1 with D = 1 gives it (4.2a above).

```latex
\smallskip
\textbf{(iv) Constant vectors suffice.} Let $\mathfrak t_\varrho\le\mathfrak T_\varrho$ be the least number for which the two test inequalities hold for all functions $\mathbf 1_Ie$, $e\in\C^r$ (that is, $e_1=0$). Then $\|T_\varrho\|\le Cr^3(r^{5/2}\mathcal A+\mathfrak t_\varrho)$ with an absolute constant $C$. In the situation of (i) there is a bounded $X$ with $XU_1-U_2X=BA^*$ if and only if $\mathfrak t:=\sup_{0<\varrho<1}\mathfrak t_\varrho<\infty$, and then $\frac12\mathfrak t\le m\le Cr^{11/2}\,\mathfrak t$.

\smallskip
\textbf{(v) Dependence on $r$.} For every $r\ge2$ there are $\sigma$, $w$ with finite disjoint supports, $\mathcal A\le1$ and $\mathfrak T_\varrho\le1$ for all $\varrho<1$, but $\lim_{\varrho\to1}\|T_\varrho\|\ge c\log r$ with an absolute constant $c>0$. There are unitary operators $U_1$, $U_2$ with pure point spectrum and Hilbert--Schmidt operators $A:\ell^2\to\mathcal H_1$, $B:\ell^2\to\mathcal H_2$ for which the tests, now with $e_0,e_1\in\ell^2$, hold with a constant that does not depend on $\varrho$, but there is no bounded $X$ with $XU_1-U_2X=BA^*$. Here $BA^*$ is of trace class.
```

*(S4) "Checks", line 349.* Add at the end (to be changed when the second paper audit is there):

```latex
The additions (iv) and (v) are proved in the paper on Part~D; one auditor has derived both again line by line.
```

*(S5) Comment (3), line 351.* Replace "For $r\ge2$ it is not decided here whether the functions $\mathbf 1_Ie$ suffice." by "For $r\ge2$ they suffice as well, by (iv)."

*(S6) Comment (5), line 351.* Replace "the paper on Part~D contains the second proof" by "these values are for the tests with $e_0$ and $e_1$; the paper on Part~D proves (iv) by a modification of the second proof".

*(S7) Outline, line 363.* Replace "give the rest. \hfill$\square$" by:

```latex
give the rest.

\emph{(iv)} The scheme is the same, but the differences annihilate only the constants, and the averages $g_P$ are formed with constants only. The term of degree one of the kernel remains. For every arc $Q$ it gives a sum over the ancestors of $Q$ with geometric weights, and Hardy's inequality with two matrix weights bounds this sum by means of $\mathcal A$. A second condition on the good arcs, which most arcs satisfy, allows one to compare $\sum_{A\supseteq P}(|P|/|A|)^2\sigma(A)$ with a Poisson integral of $\sigma$.

\emph{(v)} The measure $\sigma$ has an atom $\tau_L$ for each dyadic interval $L$ of length $2^{-n}$, and $w$ has an atom for each dyadic interval $I$ with $|I|\ge2^{-n}$, at a distance $d_I$ from the cluster of the points $\tau_L$ with $L\subseteq I$; the numbers $d_I$ decrease very fast. At this atom $T_1f$ is close to a multiple of the average of $f$ over $I$. So $T_1$ behaves like a dyadic Carleson embedding with matrix coefficients, and the norm of such an embedding can be of order $\log r$ although it is bounded on the test functions \cite{Go,NPTV}. \hfill$\square$
```

*(S8) "Known and new", line 365.* Replace "As far as we can tell, (i)--(iii) are new for $r\ge2$," by the first text, and add the second one to the bibliography:

```latex
Hardy's inequality with two matrix weights, which is used in (iv), was characterized recently by Chen \cite{Ch26} (preprint of December 2026, unrefereed; the paper on Part~D proves the case that it needs). The lower bound $\log r$ for dyadic Carleson embeddings, which is used in (v), is due to Goldberg \cite{Go} and to Nazarov, Pisier, Treil and Volberg \cite{NPTV}. As far as we can tell, (i)--(v) are new for $r\ge2$,
```

```latex
\bibitem{Ch26} J.~Chen, \emph{Hardy's inequalities with matrix weights}, preprint (14 December 2026), arXiv:2612.22148.
\bibitem{Go} M.~Goldberg, \emph{Asymptotic properties of the vector Carleson embedding theorem}, Proc.\ Amer.\ Math.\ Soc.\ \textbf{130} (2002), 529--531; DOI 10.1090/S0002-9939-01-06109-3.
\bibitem{NPTV} F.~Nazarov, G.~Pisier, S.~Treil and A.~Volberg, \emph{Sharp estimates in vector Carleson imbedding theorem and for vector paraproducts}, J. Reine Angew.\ Math.\ \textbf{542} (2002), 147--171; DOI 10.1515/crll.2002.004.
```

*(S9) "What this says about the question", line 367.* After "For compact commutators of infinite rank no such criterion is known" add ", and the tests of Part~D are not sufficient there, not even if $K$ is of trace class".

*(S10) "Open", line 369.* Delete (a′). In (a) replace the sentence in parentheses by "(The best constant $C(r)$ in Part~D grows at least like $\log r$, by (v); its true growth is not known.)".

## 7. Optional improvements

1. Better powers of r. Lemma 6.2 needs only tr(V_kW_k) ≤ 4𝒜₀². With Chen's Theorem 1.2 (norm at most 2√d times the mixed characteristic, which is at most the supremum of (tr V_kW_k)^{1/2}) the factor d⁴𝒜₀² becomes Cd𝒜₀². Then Theorem 1.1 has r³(r𝒜 + 𝔱_ϱ + 𝔱_ϱ*), and Theorem 1.2 has r⁴ in place of r^{11/2}. This uses an unrefereed preprint, so a remark would be enough.
2. State Theorem 1.4 for the tests with polynomials of degree at most D. The proof gives it, and the sheet needs D = 1.
3. Section 1.5, (2): the scalar case in three lines (3.2 above) would help the reader more than the general description.
4. Section 1.4, "Rank one": by Hytönen's Theorem 1.1 (on the line) the global tests on indicators alone are equivalent to the boundedness. So for r = 1 it is also known that no A₂ condition has to be assumed.
5. Section 11: the example is explicit (A_I = c|I|φ_Iφ_I*, φ_I = Σ_{j≤i}(i+1−j)^{−1}r_j(I)e_j for |I| = 2^{−i}, f = Σr_je_j up to a factor). Goldberg says that it is due to Nazarov, Treil and Volberg. With two lines about it the section would be nearly self-contained.

## Log
- 10:52 PM PT STATUS.md, constant_tests.md, Sections 1 and 2 read; Lemma 2.1 and Theorem 1.2 (given 1.1 and 1.3) derived again: correct (r^3(r^2 * r^{1/2}s + s) = r^{11/2}s; A <= 2m; adjoint and invariance under R checked).
- 10:53 PM PT Sections 3 and 4 (Lemmas 3.1 to 3.4, 4.1, 4.3, setting (4.5), (4.6)) derived again: correct. Checked: (3.4), (3.5) 4/3, N = ceil(1/t) in [2t/3,t], Bernstein with R''(0) = p(0)/2, |J||P|/t^3 <= 8|P|^{-1} 2^{-5n/8}, exponent 2-6 gamma = 5/4 >= 1 in Lemma 4.3 (ii).
- 10:54 PM PT Section 5 (Lemmas 5.1, 5.2) derived again: VALID. Lemma 5.1 (ii) with the weak hypothesis holds: (5.8) needs no hypothesis at all, and det(1+lambda D_Q) <= (1+K lambda)^d is used only for the finitely many Q with L_Q != 0; Lemma 3.4 with n = 2d, b = K gives 8Kd^2.
- 10:55 PM PT Section 6 derived again: VALID. Lemma 6.1: R_{i+1}^- <= R_i since V_{i+1} <= V_i, sum <= R_k^- = V_k, p(0) <= 8d^2, then K = 8d^2 gives 64 d^4; the reduction to invertible Z_m is right. Lemma 6.2: alpha, beta, remainder and main term; union of F'_i, i >= k, is F_{k+n}; tr(V_k W_k) <= 4 A_0^2 by (6.5) for k+n; weights 4^{-k}|P_i|^2 = 4^{-n}|Q|^2.
- 10:55 PM PT Sections 7 and 8 derived again: VALID. Lemma 7.1: recursion v_{Q'} = J_Q v_Q + (f_{Q'} - f_Q), (7.5), (7.6), telescoping, p(0) <= 8d^2. Section 8: (8.1), V_{j,i}, identity (8.6) (checked for P inside and outside of S), second term with K = C_s Lambda (t + d^2 A_0)^2, end of the proof with d^2 * d^2 = d^4. So Proposition 4.2 holds as printed.
- 10:57 PM PT Section 9 derived again: Lemma 9.1 VALID (l and |A| depend on y, i, J only; 4 r (8/Lambda)^{1/2} * 11.05 <= 200 r/Lambda^{1/2}); reduction to good arcs, (I), (II), (III) VALID; only 1_I e with constant e is tested. Hence Theorem 1.1: C_s Lambda d^4 with Lambda = C r^2 gives r^3. Section 10 (Proposition 1.3, Steps 1 to 3) VALID: 196, sum_{l>=1}(pi/16)^l = 0.244 < 1/4, N <= 4t/3. So Theorems 1.1 and 1.2 hold as printed.
- 10:58 PM PT Section 11 derived again: Proposition 11.1 and Theorem 1.4 (i), (ii) VALID, given the theorem of Goldberg / Nazarov-Pisier-Treil-Volberg as quoted in (11.1). Checked: positive definite A_I (1/2 + 2^{-m-1} <= 1), (11.2) incl. epsilon d_J(1 - epsilon - 2 epsilon^2) >= (2 epsilon)^{-1} d_I, 3(D+1), sum of x_I, c_{I_k} and w_{I_k} depend on d_1..d_k only, r_I <= C epsilon 2^m, uniqueness of X_n = -T_1, Hilbert-Schmidt norms 4^{-n}.
- 11:00 PM PT Programs (n013_audit1_code): lemmas.py: Lemmas 5.1, 6.1, 7.1 as operator norms and identity (8.6): no counterexample, error 1e-13. growth.py: N/(t+t*) for r = 1, 2, 3 and 2 to 64 atoms, all arcs, constant vectors: at most 0.57, no growth (these families are not very adversarial); Section 11 example in 400 digits: tests at most 0.18, 2 pi ||T_1|| / ||Carleson|| = 1.00.
- 11:03 PM PT Sources: Goldberg Theorem 1 (author's version) = (11.1); upper bound C(log n)^2 is due to Katz 1997 and NTV97 (his Remarks). Chen, Theorem 1.2 and Proposition 5.2: 2d M_2 (optimal) and 2 sqrt(d) B_2. Culiuc-Treil Lemma 2.2 has e^2 n^2. LSVW: polynomials of degree at most n; b_{S,Q} = B[Q]T1_S there; the estimate of V_{j,i} is also theirs (Section 3.2). Sheet N013: first page, Section 2 and Part D read; Parts B and C not.
- 11:04 PM PT decisions, table and issues 1 to 4 written
- 11:04 PM PT Sections 3 and 4 (own derivations) written
- 11:05 PM PT Sections 5 to 7 written (tests, sources, exact sentences for the sheet)
- 11:05 PM PT all replacement texts tried on copies of the paper and of the sheet: every passage occurs once, both compile without errors; finished
- 11:28 PM PT second pass over this report. Corrected: formula numbers of Sections 5 to 8 (they were too high by one or two; also in the entries above and in lemmas.py); Hytonen's article opened (the first draft quoted it unread; the quotation is right); scope of the comparison with the sheet; credits, checks and outline added to the proposed sheet text; (v) stated for tests of degree one (4.2a, growth_degree1.py). New: attack_constant_tests.py. All replacement texts applied to fresh copies again: each passage occurs once, sheet 19 pages, paper 23 pages, no errors
