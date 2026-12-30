Curated by Paata Ivanisvili

# Paper audit 2 of `paper/reflectionless-scheme` (N051)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 7, cosmetic 5.
File read: `main.tex`, md5 5ccfaf8744e4fdb460d28be019e99a95 (11 pages, 17 references). Started Tuesday 29 December 2026, 21:38 PT; finished 21:54 PT. The report of the other auditor was not opened.

All theorems, lemmas and constants are correct as printed. I derived every step again and found no gap. The fixes concern credits (Issues 1–3), the form in which the criterion of David and Semmes is quoted (Issue 4), and wording.

## 1. Table of the statements

| Statement | Verdict | Remarks |
|---|---|---|
| (1.2): convergence, independence of B; (2.1)–(2.5) | VALID | recomputed; also tested numerically on discrete measures for (n,d) = (1,2), (2,4), (3,4): independence of B, scaling, ⟨φ⟩ = −∫φ R_μ1 dμ |
| Theorem 1 (known) | VALID | given the criterion of David and Semmes with controlled constants; see Issue 4 |
| Theorem 2 (F1) | VALID | contained in Lemma 3.2 |
| Theorem 2 (F2) | VALID | 9ε₀²C₀ = (9/16)ε₁ < ε₁ |
| Lemma 2.1 | VALID | see Section 2 (a) |
| Lemma 2.2 | VALID | both inequalities, also if P ∩ B(x,r) = ∅ |
| Section 2.3, cells | VALID | Käenmäki–Rajala–Suomala, Theorem 2.1 with r = 1/4: inner constant 1/2 − 1/3 = 1/6, outer constant 4/3, so diam Q ≤ 8/3 ≤ 3; c₁ℓ(Q) < (2/3) diam E |
| Theorem 3 (quoted) | quoted correctly | with ε₁ = ε²; I read its proof in [F] (Lemmas 2.1–2.5, 3.1–3.4, Corollary 3.5) and found no gap |
| Lemma 3.1 | VALID | the terms with |x| ≥ 4u or |y| ≥ 4u and the factor ½ are right |
| Lemma 3.2 | VALID | see Section 2 (b) |
| Lemma 4.1 | VALID | see Section 2 (c) |
| Lemma 5.1, Corollary 5.2 | VALID | see Section 2 (d) |
| Section 6.1, constants | VALID | all inequalities checked, also by a program with random parameters |
| Lemma 6.1 | VALID | |
| Proposition 6.2 | VALID | see Section 2 (e) |
| (6.4), bilateral weak geometric lemma | VALID | one sentence is garbled (Issue 5) |
| Section 6.5 | VALID WITH FIX | quotation, Issue 4 |
| Remark 6.3 | VALID | regularity, flatness and the transfer to μ recomputed |
| Remark 6.4 | VALID | |
| Abstract, introduction, comparison | VALID WITH FIXES | Issues 1–3, 6, 7 |

## 2. The points listed in STATUS.md

(a) *Lemma 2.1, almost reflectionless limits.* Correct. The lower bound passes to the limit for every r > 0 because only diam E_j > j is used, so bounded supports are allowed. The corrected test functions satisfy |⟨φ_j⟩| ≤ jM·j^n·j^(−n−2) = M/j. The far part is at most CMϱ^(n+1)/ϱ′, the near-diagonal part at most CMtϱ′^n, both uniformly in j; the order j → ∞, t → 0, ϱ′ → ∞ is right.
(b) *Lemma 3.2, smallest space W.* Correct. Property (3.5) passes to blow-ups, because b_{ν_{a,t}}(z,s) = b_ν(a+tz, ts), and to limits by (2.6); the limits stay in 𝓡 and have 0 in the support. Growth gives k ≥ n, flatness on n-planes excludes k = n, the lower bound excludes supp ν = W for k > n, and e ∈ W. The integral in Lemma 3.1 is invariant under dilations about a, so it vanishes for the blow-up.
(c) *Lemma 4.1.* Correct. F depends on Q₀ only, and φ_Q = 0 outside the ball with half its radius. |II_Q| ≤ (τ/2)(Aℓ(Q))^n after m₀ generations; m₀ does not depend on C_R. The sign I_Q = −∫φ_Q g dμ is right. The exponent 1 + n/2 of |G(Q,Q′)| and the number of cells give, with the weights ℓ(Q)^(n/2), a geometric series in both directions.
(d) *Order of the constants.* ε → η → (A₂,τ₂) → (λ,A₁,τ₁) → N → (A,τ) → κ → C_bad. No constant depends on a later one, and C_R enters only through C_bad. In Corollary 5.2 the index k < i exists for every ρ ∈ [ρ_i, Aρ_i], also for ρ = ρ_i (then k = i−1).
(e) *Proposition 6.2.* Correct. If Q ∈ 𝒲_m(S) and m ≥ N+1, then Q^(N) ∈ 𝒲_{m−N}(S): (a) and (b) for Q^(N) are (a) and (b) for Q with indices shifted by N. The bound was tested on 1500 random trees with random bad cells, random F(T) and the largest family of non-flat cells that Lemma 6.1 allows; the largest quotient of the two sides was 0.875.
(f) *Quoted results.* See Issue 4 and Section 6.
(g) *References to sections and numbers.* Compared with the texts. Jaye–Nazarov 2014 (Section 1, Sections 5 and 7, Proposition 8.5) and 2019 (Question 1.2(b), Sections 2.3, 4 and 7, Proposition 3.1), Nazarov–Tolsa–Volberg (Sections 10, 15), the preprint of 2026 (Proposition 6.3, Theorem 6.4): correct; the quotation from Jaye–Nazarov 2014 is verbatim. Tolsa 2015, Theorem 2.5: correct; Sections 3 and 4: see Issue 1.

## 3. Issues

The new texts below were inserted into a copy of `main.tex`; it compiles without warnings and without overfull boxes, 11 pages. Line numbers refer to the audited file.

### Issue 1 — minor (credit). Section 1.5, lines 116, 118, 120

The plan is attributed to the wrong theorem of Tolsa. His proof that uniform measures are uniformly rectifiable (Theorem 1.2, Section 3) uses Reifenberg flatness and a theorem of David and Toro, not the counting and not the bilateral weak geometric lemma. These are in Section 4, in the proof of Theorem 1.1: the weak constant density condition implies uniform rectifiability. That proof is the closest predecessor of this paper, and the reader should be told so: David and Semmes had used the classification of the uniform measures (n = 1, 2, d−1), and Tolsa replaced it, for all n, by the analogues of (F1) (his Lemma 3.1, by touching balls, in every codimension) and (F2) (Preiss; *almost* flat at infinity is enough, Theorem 2.4(b)). The counting and the flat balls in every codimension are also in UR26 (Lemma 7.1, Proposition 7.2; Proposition 2.3, Lemma 2.4); the sheet names the counting, the paper does not.

Old:
```latex
\emph{Uniform measures and the preprint \cite{UR26}.} The plan ``flat balls in every ball, persistence of flatness, counting, bilateral weak geometric lemma'' is that of Tolsa's proof that uniform measures are uniformly rectifiable \cite[Sections~3 and~4]{Tol15}. There a theorem of Preiss has the role of (F2): a uniform measure is flat if it is flat at infinity. The preprint \cite{UR26} has the same plan for the Riesz transform.
```
New:
```latex
\emph{Tolsa's theorem and the preprint \cite{UR26}.} The plan ``flat balls in every ball, persistence of flatness, counting, bilateral weak geometric lemma'' is that of Tolsa's proof that the weak constant density condition of David and Semmes implies uniform rectifiability \cite[Section~4]{Tol15}. There the limit measures are uniform measures. For $n=1$, $n=2$ and $n=d-1$ David and Semmes had used the classification of these measures. Tolsa replaced it, for all $n$, by two weaker properties: a uniform measure is almost flat somewhere in every ball, at a comparable scale \cite[Lemma~3.1]{Tol15}, and, by a theorem of Preiss, it is flat if it is almost flat at infinity \cite[Theorem~2.4(b)]{Tol15}. The properties (F1) and (F2) are the analogues for reflectionless measures. The preprint \cite{UR26} has the same plan for the Riesz transform: packing of the cells with large oscillation (Proposition~2.2 there), flat balls (Proposition~2.3), persistence of flatness (Theorem~6.4), and counting (Lemma~7.1 and Proposition~7.2).
```

Old:
```latex
to Nazarov, Tolsa and Volberg \cite[Sections~10 and~15]{NToV14}.
```
New:
```latex
to Nazarov, Tolsa and Volberg \cite[Sections~10 and~15]{NToV14}. In every codimension, with the same descent from dimension $k$ to dimension $k-1$, it was used by Tolsa for uniform measures \cite[Section~3.1]{Tol15} and in \cite[Lemma~2.4]{UR26}.
```

Old:
```latex
in the scheme of Jaye and Nazarov, for all $1\le n<d$. The proof does not use
```
New:
```latex
in the scheme of Jaye and Nazarov, for all $1\le n<d$. For uniform measures the corresponding step is due to Tolsa \cite{Tol15}. The proof does not use
```

### Issue 2 — minor (credit). Section 1.1, lines 64, 68; references

The case n = 1, d ≥ 3 is missing, so that it seems to be known only from the unrefereed preprint. It is in H. M. Farag, Pacific J. Math. 196 (2000), Theorem 4 (AD-regular 1-sets in ℝⁿ, kernel (x−y)/δ(x,y)² for every metric δ equivalent to the Euclidean one; curvature method). I read the statement and the proof.

Old:
```latex
\begin{theorem}[known; see \cite{MMV96,NToV14,UR26}]
```
New:
```latex
\begin{theorem}[known; see \cite{MMV96,Far00,NToV14,UR26}]
```

Old:
```latex
by Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$, by Nazarov,
```
New:
```latex
by Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$, by Farag \cite[Theorem~4]{Far00}, with the same method, for $n=1$ and all $d$, by Nazarov,
```

Old:
```latex
\bibitem{F}
```
New:
```latex
\bibitem{Far00}
H.~M.~Farag, \emph{Curvatures of the Melnikov type, Hausdorff dimension, rectifiability, and singular integrals on $\mathbf R^n$}, Pacific J. Math. \textbf{196} (2000), no.~2, 317--339.

\bibitem{F}
```

### Issue 3 — minor (scope). Section 1.2, line 85

The classification for n = 1, d ≥ 3 is not mentioned. The text names n = 1, d = 2, then n = d−1, then 2 ≤ n ≤ d−2.

Old:
```latex
and this is the key step of their proof of Theorem~\ref{th:DS}.
```
New:
```latex
and this is the key step of their proof of Theorem~\ref{th:DS}. For $n=1$ and $d\ge3$ Tolsa states the answer as known \cite[after Question~4.10]{Tol26}, with a reference to \cite{JN14}; the proof in \cite{JN14} is written for $d=2$.
```

### Issue 4 — minor (quotation). Section 6.5, line 483

The text attributes the dependence of θ and M on the data to David and Semmes, Theorem 2.4. The book was not opened (STATUS.md, point 6), and Theorem 1.0.4 of Bate, Hyde and Schul says nothing about constants. The last sentence of Theorem 1 rests on this. The form that is needed (controlled constants, radii below diam E, open balls) is stated and derived from Bate–Hyde–Schul in UR26, Theorem 7.3 and Appendix A. Moreover the balls in Bate–Hyde–Schul are closed (Section 2 there).

Old:
```latex
is uniformly $n$-rectifiable, and $\theta$ and $M$ depend only on $n$, $d$, the constants of regularity and the constants in \eqref{eq:carleson}. The theorem is stated for radii less than $\diam E$, as we need it here, in \cite[Definitions~1.0.1--1.0.3 and Theorem~1.0.4]{BHS23}.
```
New:
```latex
is uniformly $n$-rectifiable. The numbers $\theta$ and $M$ can be chosen depending only on $n$, $d$, the constants of regularity and the constants in \eqref{eq:carleson}. In this form, and for radii less than $\diam E$ as we need it here, the theorem is stated in \cite[Theorem~7.3]{UR26}, where it is derived from \cite{BHS23}. See also \cite[Definitions~1.0.1--1.0.3 and Theorem~1.0.4]{BHS23}, where the constants are not mentioned and the balls are closed. Closed balls make no difference: with them $b_\mu(x,r)$ is at most $2b_\mu(x,2r)$, and if $R\ge\frac12\diam E$, then the radii $r\ge\frac14\diam E$ contribute at most $\log4\cdot\mu(E)\le CR^n$ to the left hand side of \eqref{eq:carleson}.
```

### Issue 5 — minor (wording of a proof). Section 6.4, line 475

"for a fixed plane the sum … is a lower semicontinuous function of the plane" is garbled, and the compactness has to be uniform for (x,r) in a compact set. The claim itself is right.

Old:
```latex
Indeed, for a fixed plane the sum of the two suprema in \eqref{eq:b} is a lower semicontinuous function of the plane, of $x$ and of $r$, because the balls are open; and only planes with $\dist(x,P)\le2r$ matter in the infimum, which form a compact set.
```
New:
```latex
Indeed, let $s(P,x,r)$ be the sum of the two suprema in \eqref{eq:b}. Since the balls are open, $s$ is lower semicontinuous in $(P,x,r)$. We have $s(P,x,r)\le2r$ if $x\in P$, and $s(P,x,r)\ge\dist(x,P)$ for all $P$. So only planes with $\dist(x,P)\le2r$ matter in the infimum, and for $(x,r)$ in a compact set these planes lie in a compact set. Hence the infimum is lower semicontinuous, too.
```

### Issue 6 — minor (title). lines 6 and 39; also the sheet, STATUS.md and problems.yaml

Theorem 1 is not a theorem of David and Semmes; it answers their question. In Section 6.5 "a theorem of David and Semmes" is another statement, the criterion. The usual name is "David–Semmes problem".

Old:
```latex
pdftitle={Reflectionless measures and the David-Semmes theorem in all dimensions}
```
New:
```latex
pdftitle={Reflectionless measures and the David-Semmes problem in all dimensions}
```

Old:
```latex
\title[Reflectionless measures and the David--Semmes theorem]{Reflectionless measures and the David--Semmes theorem\\ in all dimensions}
```
New:
```latex
\title[Reflectionless measures and the David--Semmes problem]{Reflectionless measures and the David--Semmes problem\\ in all dimensions}
```

### Issue 7 — minor (claim). Section 1.1, line 74

Directly after the quotation, "such a generalization" can be read as the full analogue of the proof of Jaye and Nazarov, with a classification. The abstract and Section 1.2 are clear; this sentence should be clear, too.

Old:
```latex
In this paper we carry out such a generalization for all $1\le n<d$.
```
New:
```latex
In this paper we carry out a generalization of this kind for all $1\le n<d$. It contains no analogue of the classification of the reflectionless measures, which is the key step in \cite{JN14}; two weaker properties of these measures take its place.
```

### Issue C1 — cosmetic. Section 1.4, line 110

The factor is gained once in N generations, not in every generation.

Old:
```latex
So the mass of the cells that are not flat decreases geometrically from generation to generation, as long as the oscillation is small.
```
New:
```latex
So, as long as the oscillation is small, the mass of the cells that are not flat decreases by a fixed factor in every block of $N$ generations, for a fixed number $N$.
```

### Issue C2 — cosmetic. Section 1.1, line 68

The list of the pairs is Theorem 1.2 of the companion paper, not Theorem 1.8(d).

Old:
```latex
\cite[Theorem~1.8(d)]{SF}
```
New:
```latex
\cite[Theorems~1.2 and~1.8(d)]{SF}
```

### Issue C3 — cosmetic. Lemma 4.1, end of the proof, line 359

The conclusion is left to the reader.

Old:
```latex
By Schur's test the matrix is bounded by $C(A)$.
```
New:
```latex
By Schur's test the matrix is bounded by $C(A)$. Altogether the lemma holds with $C_{\mathrm{bad}}=C(A)(1+m_0+C_R^2\tau^{-2})$.
```

### Issue C4 — cosmetic. Remark 6.4, line 496

Jaye and Nazarov (2014) classify the measures with bounded Cauchy transform; so the condition "all measures in 𝓡" is not literally their situation.

Old:
```latex
This is the situation in \cite{JN14} and in \cite[Section~7]{JN19}.
```
New:
```latex
This is the situation in \cite[Section~7]{JN19} and, for measures with bounded Cauchy transform, in \cite{JN14}; this bound passes to the limits.
```

### Issue C5 — cosmetic. after Theorem 1, line 68

The paper does not say that the constants are not explicit.

Old:
```latex
This answers a question of David and Semmes \cite{DS91,DS93}.
```
New:
```latex
This answers a question of David and Semmes \cite{DS91,DS93}. Our proof gives no explicit values of $\theta$ and $M$, because it uses compactness several times.
```

## 4. Sheet N051 (`problem.tex`, md5 1236941fadee9f5f47621699e047e9c1, 21 pages; builds without warnings)

Read: header, Section 1, Section 2, the subsection with Theorem S, "What remains open", records, second header. Theorem S agrees with the paper, the outline of the proof is correct, and it says clearly that (DS) is known and that the classification stays open. Three small changes, all minor (inserted into a copy: 21 pages, no warnings):

- **S-1 (line 104; as Issue 2).** Old: `It is due to Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$ and to Nazarov,` New: `It is due to Mattila, Melnikov and Verdera \cite{MMV96} for $n=1$, $d=2$, to Farag \cite[Theorem~4]{Far00} for $n=1$ and all $d$, and to Nazarov,` (with the new reference).
- **S-2 (line 118; as Issue 1).** Old: `is that of Tolsa's theorem on uniform measures \cite[Sections~3 and~4]{Tol15}. There a theorem of Preiss, that a uniform measure is flat if it is flat at infinity, has the role of (F2).` New: `is that of Tolsa's proof that the weak constant density condition implies uniform rectifiability \cite[Section~4]{Tol15}. There the classification of the uniform measures, which David and Semmes had used for $n=1$, $2$ and $d-1$, is replaced for all $n$ by two weaker properties: flat balls in every ball \cite[Lemma~3.1]{Tol15}, and a theorem of Preiss, that a uniform measure is flat if it is almost flat at infinity.`
- **S-3 (lines 112 and 119).** At the end of line 112 add: `The dependence of $\theta$ and $M$ on the constants is stated in \cite[Theorem~7.3]{UR26}.` In line 119 after `\cite[Sections~10 and~15]{NToV14}` insert: `; for every codimension see Tolsa \cite[Section~3.1]{Tol15} (for uniform measures) and \cite[Lemma~2.4]{UR26}`.
- If the title of the paper is changed (Issue 6), change it in the records of the sheet, too.

## 5. Optional

1. (F1) is not only provable by a known argument; as a statement it also follows from Theorem 1, because the truncated Riesz transforms of a measure in 𝓡 are bounded (see the sheet, Section 2). One sentence after Theorem 2 would do; the proof in the paper does not use this.
2. The dependence of θ and M can probably be derived from the qualitative criterion by a construction as in Remark 6.3: if it failed, put scaled copies of pieces of the counterexamples (unions of cells with small boundaries) near one n-plane, far from each other; the union would satisfy the bilateral weak geometric lemma and not be uniformly rectifiable. This is a sketch, not checked in detail.
3. In (1.3) say that b_μ ≤ 2 (take a plane through x).

## 6. Sources

Opened, relevant parts compared: arXiv:1307.1156, 1507.08329, 1310.0658, 1212.5229, 1011.0683, 2306.12933, 2607.16457, 2106.12661, 2509.26547; Farag 2000; the text of the preprint of 2026 (Sections 1, 2, 7, Appendix A; Proposition 6.3 and Theorem 6.4: statements only); [F] and [SF] in the repository (6803ee8d2). For [F] I read the proof of Theorem 3 completely, for [SF] only the statements. Not available: the book of David and Semmes (1993), Vihtilä 1996; Mattila's book was quoted from memory. Not done: a search for further literature.

Formal points: author line, pdfauthor, acknowledgments sentence, no other names of products or companies, no e-mail addresses, no undefined references, 11 pages: all in order.
