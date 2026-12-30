Curated by Paata Ivanisvili

# N066: paper `near-saddle-connections`, version 1.0: paper audit 1 (hostile referee)

**Verdict: ACCEPT WITH FIXES.** Fatal: 0. Major: 0. Minor: 2. Cosmetic: 6. All proofs were derived again line by line; no gap was found. No theorem, lemma or proof has to change: the fixes concern credits and sentences in the introduction and in one remark.
Read: `main.tex` md5 1ef49c631d3f972132b8c2e7b417586b (609 lines), `main.pdf` md5 656d09e343246f5e3abcaa9fbb18bf2b (14 pages), commit df0d7c180; sheet N066 `problem.tex` md5 47bb98c1f3ccb009c14baddc2a91ae0f. Started 30 December 2026, 02:25 PT; finished 02:43 PT. The report of the second auditor was not opened.

## 1. Table of statements

| Statement | Verdict |
|---|---|
| Theorem 1.2 (thin saddles), Section 3 | VALID, granted (N1)–(N4) |
| Proposition 1.3 (one estimate would suffice) | VALID |
| Theorem 1.6 (price of short near-connections), Sections 4–6 | VALID |
| Theorem 1.7 | VALID |
| Theorem 1.8 | VALID |
| Corollary 1.9 | VALID; the sentence after it claims more (fix 2) |
| Lemmas 2.1, 2.2, 2.3 | VALID |
| Proposition 2.4 (chains) | VALID; Steps 2, 3 of [AT, Theorem 3.1] read, constants as quoted |
| Lemmas 4.2, 4.3 | VALID |
| Lemmas 5.1, 5.2, 5.3 | VALID |
| Lemma 6.1, bound (6.2) | VALID |
| Remark 6.2 | not proved as worded (fix 7) |
| Propositions 7.1, 7.2, Lemma 7.3 | VALID |

## 2. Necessary fixes (old and new text; every old text occurs exactly once; all were applied to a scratch copy, which compiles without warnings)

**1 (minor (credit)). Section 1.5, line 155.** [NSV07, Section 12.3] already says that N_z is the number of saddles connected with the sink a_z ("Clearly, N_z equals the number of saddle points of the potential U connected with the sink a_z by gradient curves"). [GB, Lemma 7.3] has the exact form with a proof: zeros are counted, not saddles, because of double edges and loops. The sentence gives the whole credit to [GB].
Old:
```latex
The description of neighbours by saddles, and the fact that almost surely there are no gradient curves from saddle to saddle, are from \cite{GB}.
```
New:
```latex
That the neighbours of a basin are given by the saddles joined to its zero is said in \cite[Section~12.3]{NSV07}. The exact form, which allows for double edges and loops (see (E4) in Section~\ref{s:as}), and the fact that almost surely there are no gradient curves from saddle to saddle, are from \cite{GB}.
```

**2 (minor). Section 1.3, sentence after Corollary 1.9, line 149.** The sentence claims more than the corollary. That the near-connections of a T-thin pair are as close as Ce^{-2T} to the separatrix is proved only in regular cells and for the arc at the distance r_1 from s (Lemma 4.3). The corollary makes no assumption on regularity, and the arc for which both near-connections are long can be any admissible arc. The new sentence is exactly the corollary.
Old:
```latex
So if $e^{-cN}$ is the right order in \eqref{known}, then in a typical basin with $N$ neighbours almost $\frac34N$ of the saddles have, for some admissible arc, two near-connections of precision $\exp(-cN^{2/3})$ that both leave the disc of radius $D$ around the saddle, for every fixed $D$.
```
New:
```latex
So if $e^{-cN}$ is the right order in \eqref{known}, then in a typical basin with $N$ neighbours almost $\frac34N$ of the saddles belong to a pair that is $T$-thin with $T=cN^{2/3}$ and that has, for some admissible arc, two near-connections which both leave the disc of radius $D$ around the saddle, for every fixed $D$.
```

**3 (cosmetic). Section 1.6, line 158.** A lower bound for the speed is proved only for the separatrix that starts at s (Lemma 5.3, step (i)). For the other one, steps (ii) and (iii) give "strictly to the right", and this is enough. The sheet says it correctly.
Old:
```latex
Then the separatrix that starts at the saddle $s$ moves to the left, and the separatrix that ends at the saddle at the end of the near-connection, followed upwards, moves to the right, both with a speed that is bounded below.
```
New:
```latex
Then the separatrix that starts at the saddle $s$ moves to the left, with a speed that is bounded below, and the separatrix that ends at the saddle at the end of the near-connection, followed upwards, moves to the right.
```

**4 (cosmetic (credit)). Section 1.6, proof of Lemma 5.1, references, line 158, 342, 606.** For arcs the approximation theorem is due to Walsh (1927); Lavrentiev's theorem on compact sets without interior points is later and more general. [GB] credits Walsh for the same step; the two papers should agree.
Old:
```latex
by a theorem of Lavrentiev.
```
New:
```latex
by a theorem of Walsh \cite{Wal27}.
```
Old:
```latex
By Lavrentiev's theorem, a special case of Mergelyan's theorem \cite[Theorem~20.5]{Rud87}, there is
```
New:
```latex
By Walsh's theorem on polynomial approximation on arcs \cite{Wal27}, a special case of Mergelyan's theorem \cite[Theorem~20.5]{Rud87}, there is
```
Old:
```latex
\emph{Real and complex analysis}, third edition, McGraw-Hill, New York, 1987.
```
New:
```latex
\emph{Real and complex analysis}, third edition, McGraw-Hill, New York, 1987.
\bibitem{Wal27} J.~L.~Walsh, \emph{\"Uber die Entwicklung einer Funktion einer komplexen Ver\"anderlichen nach Polynomen}, Math.\ Ann.\ \textbf{96} (1927), 437--450, doi:10.1007/BF01209180.
```

**5 (cosmetic). Section 1.1, line 61.** The question of the source should be quoted; its wording is short.
Old:
```latex
In \cite[Question~12.4]{NSV07} the authors ask for the order of decay of $\PP\{N_z>N\}$ as $N\to\infty$.
```
New:
```latex
Question~12.4 of \cite{NSV07} reads: ``Find the order of decay of $\PP\{N_z>N\}$ as $N\to\infty$.''
```

**6 (cosmetic). Section 1.2, after Proposition 1.3, line 94.** Proposition 1.3 is stated for gamma <= 1 only, so "By (1.1)" is not a complete reason for gamma > 1.
Old:
```latex
By \eqref{known} it cannot hold with $\gamma>1$.
```
New:
```latex
By \eqref{known} it cannot hold with $\gamma>1$, because the proof of Proposition~\ref{p:red} works for every $\gamma>0$ and would give $p>\frac75$.
```

**7 (cosmetic). Remark 6.2, line 473.** "is a random variable with a bounded density" is not proved; (6.2) with m = 1 is only the bound for the distribution function. The statement that the order is natural also needs that the density does not vanish at 0.
Old:
```latex
For $m=1$ and fixed $D,K$ the order $e^{-2T}$ is natural: the distance between a separatrix and a near-connection is a random variable with a bounded density.
```
New:
```latex
For $m=1$ and fixed $D,K$ we expect that the order $e^{-2T}$ is the right one: \eqref{prod} is the bound that follows if the distance between a separatrix and a near-connection has a bounded density, and we see no reason why this density should vanish at $0$. We do not prove this.
```

**8 (cosmetic (notation)). Section 3, "Positions", line 270.** N_0 is the random number N_z for z = 0 here, but in Section 8 it is a constant.
Old:
```latex
Let $N_0\ge N$, and let $b_k,s_k$ be as in \eqref{choice}.
```
New:
```latex
Let $N_z\ge N$ (for $z=0$), and let $b_k,s_k$ be as in \eqref{choice}.
```

With these fixes the paper has 15 pages; the last one contains only the new reference (a slightly longer page 14 avoids this).

## 3. The points of attack in STATUS.md

1. **Lemma 5.3.** Signs: with F_θ = F+θ(F′−F) the field changes by −conj(Q_θ), and X∧(−conj Q) = Im(XQ). (i) ω′ = 2ω+Im(XQ_θ); V is bounded on the unstable manifold and |X| = O(e^{λt}) with λ > 2, so ω(0) = ∫_{−∞}^0 e^{−2t}Im(XQ_θ)dt ≥ (v/8)·length ≥ cv. (ii) the same with t → ∞, ω(0) < 0. (iii) At a saddle on β the vector X_{F′} is to the left of τ_− and of τ_+; I checked both turns: for τ_+ = iτ_− it lies in the quarter plane between −τ_− and τ_+, for τ_+ = −iτ_− in the left angle of 270°. β′ can only leave the closure of the left part through β, and there it is pushed back; the cases ζ = x = x′ and ζ = z(F) are covered. c_1, c_2 come from lengths and from Lemma 5.2, not from η. Correct.
2. **Lemma 5.2.** Near an inner saddle the arc stays in the closed sector between the incoming and the outgoing branch; there x ≥ −C|ζ|², y ≤ C|ζ|², so the limit direction is ατ_−+β′τ_+ with α, β′ ≥ 0, α²+β′² = 1, and α+β′ ≥ 1. Correct. For ζ = q_k a reason is missing, but clear (optional item 1).
3. **Lemma 6.1, Section 6.1.** p_n ≠ s_n because U(p_n) < U(s_n), so |p_n−y_n| ≥ 3r_1; Lemma 4.2 applies with x = y not critical. p = q_k(F), since γ comes close to the end of γ_α and U_F(p) is the minimum on γ. The sets E_α(η) are closed by Lemma 4.2. Correct.
4. **Section 6.2.** κ depends on the finitely many φ_α, so R depends on D, K only. Cov(Re⟨f,e_i⟩, Re⟨f,e_j⟩) = ½Re⟨e_i,e_j⟩; t has the covariance ½M^{−1} and a density ≤ π^{−m/2}(det M)^{1/2}. In the cell where |t′_j−t_j| is largest Lemma 5.3 gives |t′−t|_∞ ≤ 2η/c_1. Correct.
5. **Theorem 1.2.** Recomputed: 12/35 < e^{−1}; 18ϱ² = 0.045N; exponents −N/4+N/16+N/16 = −N/8 and 3ϱ² = 0.0075N; c(β)N^{1/2}M^{3/2} = NY; r_0²/(32M) = (N/Y)^{2/3}/(51200C_1); Q(0,16R) = Q(0,N²/4) ⊂ D(0,N²). The estimate holds for every w ∈ B(e_k)∩D(s_k,1). Correct.
6. **Proposition 2.4.** [AT], Steps 2 and 3, read: they use only (K1) and (K3); the brackets are β_1, β_2 with n_1 = ⌈n/100⌉; ε ≤ ½ is needed there and is required here. At most 25 cells are lost. Correct.
7. **Proposition 7.2.** The order r, B, n_* is consistent: (2/r)^{n/20} ≤ e^{−3bn}, B² ≥ 16bL_r², 5d−5 < n. The number of net points cancels κ_j^{−2}. Lemma 7.3: |G_F−G_P| ≤ (d+6)M(2/r)^{d+1} ≤ the left side of (7.2). Correct.
8. **Quotations:** Section 4.

Also derived again: (2.2), (2.3), Lemma 2.2 (factor 3^{n+1}), Lemma 2.3 (variance ½, so e^{−t²/L²}), the exponents in Proposition 1.3, K^{−4/5} in Proposition 7.1, the union bounds in Section 8.

## 4. References and credits

- **[NSV07]**, arXiv v3 opened: Theorems 1.2, 1.4, 4.3, Lemmas 2.6, 3.1, 4.1, 4.2, 7.2 agree with (N1)–(N4), (2.4), (E1), (E2). Section 8.1 contains exactly the length–time–drop inequality that is credited. Question 12.4 is on page 52 of the PDF, as the sheet says. Credit missing: fix 1.
- **[GB]** (`paper/gef-basins`, final): Theorems 2.4, 3.1, Lemmas 2.5, 7.3, Proposition 4.1 as quoted. Its proof of Theorem 3.1 contains the Melnikov integral and the polynomial perturbation, as Section 1.5 says.
- **[AT]** (`paper/allocation-tails`, final): Theorem 2 = (1.1), formula (2.4), Theorem 3.1 as quoted. **[BT]** (`paper/basin-tails`, final): the earlier, weaker bounds. All three titles are correct.
- **[KN06]**, arXiv version opened: Theorem 1 needs relatively prime p, q and degree > 1; both hold in Lemma 7.3 (d ≥ 2, simple zeros).
- Crossref agrees for [BLM13], [KN06], [NSV07] and for Walsh's paper (fix 4). Not opened: the books [BLM13] and [Rud87] (the quoted theorems are the usual ones) and Walsh's paper (the publisher's page did not load).
- **Novelty:** two short web searches (30 December 2026) found nothing on the tails of N_z and nothing on joint probabilities of near-connections. This agrees with Section 1.5. For Proposition 7.2 see optional item 5.
- **Formal points:** first page, pdfauthor and acknowledgments are as required; no other names of companies or products, no e-mail addresses; three runs give the same text as the delivered PDF, no warnings.

## 5. Sheet N066

Compared sentence by sentence: the first page, the subsection "What a basin with N neighbours forces" (lines 155–194) and the line on the paper (206). (U) = Theorem 1.2, (missing) and the exponent p = Proposition 1.3, Theorems A, B, C = Theorems 1.6, 1.7, 1.8, (V) = Proposition 2.4, "Consequence" = Corollary 1.9, "Two estimates for cells" = Propositions 7.1, 7.2: the hypotheses and the constants agree. The outlines of the proofs and "What is still open" are correct. The other parts of the sheet were not checked. Changes:


**S1 (necessary). "Credit", line 190.** The sentence is false as printed: for a real connection and a real perturbation the first variation vanishes identically ([GB], Remark 3.6). True is what the paper says in Section 1.5. The same words are in `targets/neighbour-tail-order-3/AUDIT.md`, "Known and new". Old:
```latex
The first variation of the distance of two separatrices (a Melnikov integral), and the fact that it does not vanish along an exact connection, are in \texttt{paper/gef-basins}.
```
New:
```latex
The first variation of the distance of two separatrices (a Melnikov integral), and the fact that along an exact connection it is not zero for a suitable polynomial perturbation, are in \texttt{paper/gef-basins}.
```

**S2 (with fix 4). "Proof of Theorem A, in outline", line 184.** Credit, see fix 4. Old:
```latex
polynomials are dense in the continuous functions on it (Lavrentiev);
```
New:
```latex
polynomials are dense in the continuous functions on it (Walsh);
```

**S3 (with fix 4). "Credit", line 190.** Credit, see fix 4. Old:
```latex
Lavrentiev's theorem on polynomial approximation (a case of Mergelyan's theorem, \cite[Theorem~20.5]{Rud87}).
```
New:
```latex
Walsh's theorem on polynomial approximation on arcs (a case of Mergelyan's theorem, \cite[Theorem~20.5]{Rud87}).
```

**S4 (after the merge). "State of the checks", line 192.** State of the paper; the exact words depend on the merge. Old:
```latex
The paper is a draft; its two paper audits are pending.
```
New:
```latex
The paper passed two independent paper audits, which also derived (U), (V) and the proof of Theorem~A again.
```

Line 206 (version, pages, "draft, paper audits pending") changes with the merge. Fix 1 needs no change on the sheet, which gives no credit for the description of neighbours by saddles.

## 6. Optional improvements

1. **Proof of Lemma 5.2, line 364:** give the reason. Old: `Let $\zeta=q_k$. Then for large $n$ the points $\zeta_n$ lie on $\sigma_{F_n}$,` New: `Let $\zeta=q_k$. As $U_{F_n}$ decreases along the arcs in $\cB_\rho(F_n)$, which end with $\sigma_{F_n}$, for large $n$ the points $\zeta_n$ lie on $\sigma_{F_n}$,`
2. **(E1), line 182.** Old: `have the full degree and simple zeros.` New: `have the full degree and simple zeros, because their coefficients are independent Gaussian variables.`
3. **Section 5.2, line 348** (used in the proof of Lemma 6.1 for p = q_k(F)). Old: `are saddles $q_i(F)$ close to $q_i$, $0\le i\le k$.` New: `are saddles $q_i(F)$ close to $q_i$, $0\le i\le k$, and $U_F(q_i(F))$ decreases in $i$.`
4. **Notation.** In Lemma 5.3, its proof and Section 6.2 the letter F′ is a second function, but F′ is the derivative in (1.5), (2.1) and in F_θ′/F_θ in the same proof. Better: \widetilde F.
5. **Section 1.5, context for Proposition 7.2.** New sentence after "cells of low regularity are rare (Proposition 7.1).": `For large classes of Gaussian fields all moments of the number of critical points are finite \cite{GS24}; that theorem gives only the first two moments here, because the field $G=f'-\ov zf$ satisfies $\partial_{\ov z}^2G=0$.` New reference: `\bibitem{GS24} L.~Gass, M.~Stecconi, \emph{The number of critical points of a Gaussian field: finiteness of moments}, Probab.\ Theory Related Fields \textbf{190} (2024), no.~3--4, 1167--1197, doi:10.1007/s00440-024-01273-5, arXiv:2305.17586.`
6. **Abstract, line 49.** Old: `Outside an event of probability $e^{-N^{7/5}}$,` New: `Outside an event of probability at most $Ce^{-N^{7/5}}$,` (as in Theorem 1.2).
7. **Section 1.5, line 155.** Old: `is also from \cite[Section~8]{NSV07}.` New: `is also from \cite[Sections~8.1 and~12.2]{NSV07}.` (Section 12.2 states that the travel time has the tail e^{−2t}, that is, Lemma 2.1.)

## 7. Tests (evidence only; `n066_paper_near_audit1_code/`)

- `near_tests.py`, A: the bound (2.4) holds for all j, k ≤ 25.
- `near_tests.py`, B: Lemma 5.3 for F_0 = (z²−A²)((z−e)²+h²)((z+e)²+h²), A = 1.5, e = 0.3, h = 1. The descending arc goes from the saddle 0.8007 along the real axis to the saddle 0, turns by 90° and ends at the saddle 0.9715i. For 400 random pairs F, F′ = F+vφ+g with 10^{−5} < v < 10^{−2} and ‖g‖ = 0.02·v‖φ‖ the difference (x′−a(F′))−(x−a(F)) is at least 4.27·v, to the right, as the lemma says.
- `code/variation_check.py` of the paper: my run gives the same output (26 cases, relative errors at most 6.5·10^{−7}); it confirms the signs in steps (i) and (ii).
- No numerical test of Theorem 1.2 and of Sections 7 and 8.

## 8. Not checked

- The proofs of the quoted theorems of [NSV07], and those in [GB] and [AT] except Steps 2 and 3 of Theorem 3.1.
- The books and Walsh's paper (see Section 4).
- The constructor's text and the blind reconstruction were not compared with the paper; I read only `AUDIT.md` and `FIXES.md` of the target.
