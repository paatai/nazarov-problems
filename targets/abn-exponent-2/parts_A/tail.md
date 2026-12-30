Curated by Paata Ivanisvili

# 4. Bearing on the question, and what stays open

**What the theorems say about κ*.** The value κ* is a supremum over all pairs. Theorems 1–3 show that the exponent π cannot be exceeded by pairs in which one set consists of two intervals (equal lengths; or distance ≥ a quarter of the total length; or in the range of Theorem 2) or of boundedly many intervals with gaps that are not too small. They do not determine κ*. The general bounds π ≤ κ* ≤ 8 log 2 are unchanged.

**Open, in increasing generality.**
1. Two intervals of different lengths at small distance, Σ arbitrary (Corollary 4: exponent < 1.10π). Critical: a short interval close to a long one.
2. M ≥ 3 intervals with gaps below the bound of Theorem 3. The bound by the hull gives the exponent π·(length of the hull)/|S|.
3. Pairs in which both sets need an unbounded number of intervals on the natural scales. No tool of this report applies; the switching argument of Theorem 3 costs log M per change of the dominating pieces, and Proposition 6 shows that a loss of this kind is real for separated pieces.

**Heuristic reductions (not proved; details in the log).**
- (SH), log 1.15: for finite unions, semiclassically, the exponent π would follow from θ_j(x) ≥ E_xθ_j(X_τ) − C on S, where e^{θ_j(x)} is the norm of F ↦ F_j(x) on PW_Σ with the norm of L²(ℝ∖S) and F_j is the part of F with spectrum in the j-th interval of Σ. In all numerical tests (60 random pairs, |S||Σ| = 6.5) (SH) held up to 0.06.
- (Conv), log 1.36: it would also follow if log C(S′∪(S″+h),Σ) is convex in h up to o(|S||Σ|). Lemma CM is the case of an interval Σ. Numerically (4 shapes, areas 6.5 and 11.5) convexity holds up to oscillations of size O(1).
- For Σ = two intervals (SH) means that an extremal function has at least as many zeros near S as a sequence of density |gap of Σ| (a local Sturm–Hurwitz statement; log 1.28, 1.29).
**Mechanisms that fail** (log): monotonicity of the norm when a gap is closed with the other set fixed is false as an exact statement and, for combs, at the exponential scale; the certificate behind Theorem 1 does not exist for unequal pieces if the delay is replaced by an arbitrary inner function (tested numerically for areas 4 and 6); the constraints used for Theorem 2 (types, |F_1|²−|F_2|², determinant, ghost gain, hull), tested numerically with Σ = one interval, do not beat the bound by the hull when the short interval has at most 5 % of the total length and the distance is at most 0.3 %.
**Search for a larger exponent.** What was really tested: random search with local optimization, 2–3 intervals on both sides, areas |S||Σ| < 1.5 (larger areas in that program were spoiled by quadrature errors); a search with two unequal intervals S and up to 4 intervals Σ at area 4, where the optimizer always degenerated to two intervals; 60 random pairs at area 6.5 (through (SH), up to O(1) in the logarithm); combs, where the exponent is explicit. No pair above two intervals was found. This is weak evidence only.

# 5. Literature

Searched on 29 December 2026: six web queries, listed in log 1.51; main theorems of the following papers read, not the complete papers.
- **Known:** the comparison for one interval: Donoho–Stark (small area), Baeza-Guasch arXiv:2307.04558 (first version: |S||Σ| ≤ 1; the current abstract requires |Σ|·(essential diameter of S) ≤ 1), Abreu–Speckbacher arXiv:2607.19192 (all areas; preprint); stability: arXiv:2610.01299. For characteristic functions of two intervals and an interval Σ: K. Oganesyan, arXiv:2406.14921, Theorem 3 (bringing the intervals together increases the concentration).
- **Related, no overlap found:** numbers of eigenvalues in (ε,1−ε) for unions of intervals: Landau–Widom 1980, arXiv:2609.14946, arXiv:2610.32082; higher dimensions: Jaming math/0612367; restriction estimates: arXiv:2502.13786.
- **Verdict:** Theorems 1–3, Corollary 4, Proposition 6: NEW AS FAR AS WE CAN TELL. Theorem 5: KNOWN; for the proof with Boole maps no source was found (one query only). Not searched: MathSciNet, zbMATH, books.
- **Credit for tools:** Slepian–Pollak and Slepian (prolate functions, discrete prolate sequences), Fuchs (asymptotics), Boole / Letac / Aaronson (Boole maps), Brascamp–Lieb–Luttinger and Riesz (rearrangement), Nazarov 1993 (Turán lemma, a priori bound), Krein and Cotlar–Sadosky (certificates of the type used in Theorem 1), and the sheet of N131 (reduction to finitely many intervals; log|F| along the Cauchy process as a submartingale).

# 6. Steps an auditor should attack first

1. Section 3.1, Proposition 5 (D ≥ 1−λ on I): signs in the equations (3.5), (3.7), the maximum principle for L and W. Section 3.1, (4.3): the use of Φ∘m ∈ H^∞ up to logarithms at the end points of Σ and boundedness at the poles of m.
2. Section 3.2, Lemma 3 (ghost inequality): the direction of the inequality for the inner factor, Λw ≤ (arg p̃)′, and the factor e(hξ) with the right sign.
3. Section 3.2, Lemma 7: the correction ζ_1 = −𝓗(ϑχ_N), its sup norm, and (4.2) in the zone ε < |F| < 2ε.
4. Section 3.2, Case 1/Case 2 at ξ_0; the use of T_Q ≤ T_2+2 off G for the SHORTER interval.
5. Section 3.2, Lemma 6: the rearrangement for the optimal stopping problem and the explicit solution.
6. Section 3.3, Step 1 (Turán lemma with polynomial coefficients, choice of c, L), Step 3 (choice of k; m ≥ T_{L_k} − log M on G_1), Step 4 (number of phases).
7. Section 3.4: the grid computation.

# 7. Proposed text for the sheet

```latex
\item (New as far as we can tell, 29~December 2026.) \emph{One set in two or in boundedly many intervals, the other one arbitrary.} Let $\Sigma$ be any set with $0<|\Sigma|<\infty$. By $C(E,\Sigma)=C(\Sigma,-E)$ the roles of the two sets can be exchanged.
(i) If $E$ is a union of two intervals of equal length, at any distance, then $C(E,\Sigma)\le C(J,I)$ for intervals $J,I$ with $|J|=|E|$, $|I|=|\Sigma|$.
(ii) If $E$ is contained in two intervals of lengths $l_1,l_2$ at distance $d\ge\frac14(l_1+l_2)$, then $C(E,\Sigma)\le C(1+T)^Ce^{\pi T}$ with $T=(l_1+l_2)|\Sigma|$ and $C$ depending only on $d/(l_1+l_2)$.
(iii) Let $\gamma(q)=2\,\mathrm{artanh}\sin\frac{\pi q}2$. If $E$ is contained in $M$ intervals of length at most $s$ with mutual distances at least $h>0$, then for every $\eta\in(0,1]$
\[C(E,\Sigma)\le C(M,h/s,\eta)\,\exp\Bigl(\bigl[(s+h)\gamma\bigl(\tfrac{s}{s+h}\bigr)+\eta s\bigr]|\Sigma|\Bigr).\]
So the exponent is $\pi$ if $E$ is the union of these intervals and $(s+h)\gamma(\frac s{s+h})\le\pi|E|$, for example for three intervals of equal length $s$ with gaps at least $0.0124\,s$.
What remains open: two intervals of different lengths at small distance, small gaps between three or more intervals, and all pairs in which neither set consists of boundedly many intervals. For two general sets still only $\pi\le\kappa^*\le8\log2$ is known.

% additional bibliography
\bibitem{BG} O.~Baeza-Guasch, \emph{Phase symmetrization and a no-aliasing concentration principle in Paley--Wiener spaces}, arXiv:2307.04558.
\bibitem{Oga} K.~Oganesyan, \emph{Quadratic spectral concentration of characteristic functions}, arXiv:2406.14921.
\bibitem{Sle78} D.~Slepian, \emph{Prolate spheroidal wave functions, Fourier analysis, and uncertainty. V: The discrete case}, Bell System Tech.\ J.\ \textbf{57} (1978), 1371--1430.
```
