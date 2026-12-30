Curated by Paata Ivanisvili

# N052, N047, paper audit 1: "Reflectionless measures for Riesz transforms of codimension slightly larger than one"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue. All proofs are correct; I found no gap. Necessary changes: ten stray files in the folder (item 1), one missing credit (item 2), the word "supremum" in Theorem 3 (item 3).

- Paper: `paper/reflectionless-below-codimension-one`, version 1; `main.tex` md5 7be9fc73a92255816a0c5f6ca268e3ec, `main.pdf` md5 d6bc48d5dcef87f77e7efbc41d8451aa (11 pages); commit df0d7c180.
- Report finished: 30 Dec 2026, 02:36 PT. The report of the other auditor was not opened. Nothing in the repository was changed.

## 1. Statements

All proofs were derived again by hand, line by line.

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 | VALID | |
| Theorem 2 | VALID | (10.1) is [MP, Theorem E]; the last sentence is [MP, Theorem B] |
| Theorem 3 | VALID WITH FIX | item 3 (wording) |
| (2.1) to (2.5) | VALID | sign in (2.4) checked; third inequality of (2.2) with the split at (mu(B)/Lambda)^(1/s) |
| Lemmas 2.1, 2.2, (2.6) | VALID | constants uniform for 0 <= eps <= 1/2 |
| Lemma 3.1 | VALID | induction with 6^(-2d) against the covering number 6^(di) |
| Corollaries 3.2, 3.3 | VALID | |
| Lemma 4.1 | VALID | both parts |
| Lemma 5.1 (i) | VALID | averaged kernel: 0 <= derivative <= |v|^(-s), also for |v| < rho; the reflectionless property enters once |
| Lemma 5.1 (ii) | VALID | parts rho < tau and rho > 1/tau uniform in j; sign agrees with the model of Remark 10.1 |
| (5.3) to (5.6) | VALID | recomputed; 0 <= g <= 1, |m|^2 <= g, |N : D^2 chi| <= k g |D^2 chi| |
| Lemma 6.1, Steps 1 to 4 | VALID | Step 2 works without a lower density bound because of (6.1); f = -2(e.omega)/omega_d, b = 0 |
| Section 7, attained supremum, limit plane, (7.1), (7.2) | VALID | |
| Lemma 7.1 | VALID | (a) h' <= 0 and nu_(0,t); (b) chain up, across and down, T_j/r_j <= eps_j^(-3 theta_0) |
| Lemma 8.1 | VALID | xi'' >= 2k xi; passes across the support |
| Lemma 8.2 | VALID | tau_j = o(Y_j), exp(C tau_j) = eps_j^(-o(1)); Step 3: h(z) = (a_- - a_+)/2 + o(1) |
| Section 9 (a), (b), (c), (9.1) to (9.3) | VALID | no mass on the hyperplane, because a second derivative is a measure; the same w on both sides |
| Section 9, contradiction | VALID | mean of h over spheres <= h(0) - c R^2 against log R - C; then h is constant |
| Remark 10.1 | VALID | recomputed |
| Remark 10.2 | VALID | an explanation, not a statement with proof |
| Remark 10.3 | VALID | sources opened, see Section 4 |

The six points in `STATUS.md` were attacked separately; all six are correct.

## 2. Necessary changes

**1. (formal) Folder of the paper.** The files `p1.tex`, ..., `p10.tex` are pieces of an old version of `main.tex`. They came into the repository with commit 755388af0 and are not used. The first one still says "NOTHING IN THIS PAPER HAS PASSED THE CHECKS YET" and "Do not publish". Delete all ten files.

**2a. (minor, credit) Section 1.1, last sentence.** There is another recent partial answer to the same question of Tolsa: L. Chen, H. Liu and H. Liu (arXiv:2609.32179, September 2026) prove flatness for two classes of measures with an upper growth bound and a lower mass bound at large scales, for all n, so also for n = d-1. The sheet N052 and several papers of the project cite it; here it is missing.

Old:

```latex
Theorem~\ref{thm:max} is a partial answer for $n=d-1$.
```

New:

```latex
Theorem~\ref{thm:max} is a partial answer for $n=d-1$. Partial answers of another kind, for measures with a lower mass bound at large scales, are due to Chen, Liu and Liu \cite{CLL26}.
```

**2b. (minor) Bibliography.** New item for item 2a.

Old:

```latex
\bibitem{EN18}

```

New:

```latex
\bibitem{CLL26}
L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, preprint, 2026, arXiv:2609.32179.

\bibitem{EN18}

```

**3. (cosmetic) Theorem 3.** F is a function in L^1_loc; on supp mu it is defined only almost everywhere. So "its supremum over R^d" should be the essential supremum, as in Lemma 2.2, (2.6) and Lemma 6.1.

Old:

```latex
If $|F|$ attains its supremum over $\R^d$ at a point of $\R^d\setminus\supp\mu$, then $\mu=c\,\cH^{d-1}|_\Pi$ for a hyperplane $\Pi$ and a constant $c>0$.
```

New:

```latex
If $|F(p)|=\operatorname{ess\,sup}|F|$ for some $p\in\R^d\setminus\supp\mu$, then $\mu=c\,\cH^{d-1}|_\Pi$ for a hyperplane $\Pi$ and a constant $c>0$.
```

Each old text occurs exactly once. Items 2 and 3 were built in /tmp: 11 pages, no undefined references, no overfull boxes.

## 3. Optional improvements

**O1. Section 1.2, maximum principle for d-1 < s < d:** [ENV14] treats the plane and smooth densities (Section 17) and says in Section 22 that the same proof works in every dimension; a pointer and the word "smooth" would help.

Old:

```latex
(for $0<s<1$ see \cite{EN18}, for $d-1<s<d$ see \cite{ENV14})
```

New:

```latex
(for $0<s<1$ see \cite{EN18}, for $d-1<s<d$ and smooth densities see \cite[Sections~17 and~22]{ENV14} and \cite[Section~1]{EN18})
```

**O2. Bibliography, [Ser24]:** the lectures have appeared (Crossref, DOI 10.1090/coll/070).

Old:

```latex
S.~Serfaty, \emph{Lectures on Coulomb and Riesz gases}, preprint, arXiv:2407.21194 (2024).
```

New:

```latex
S.~Serfaty, \emph{Lectures on Coulomb and Riesz gases}, Amer. Math. Soc. Colloq. Publ. \textbf{70}, Amer. Math. Soc., Providence, RI, 2026; arXiv:2407.21194. (Section numbers refer to the arXiv version.)
```

**O3. preamble:** the macro is never used.

Old:

```latex
\newcommand{\cX}{X}
```

New:

```latex
(delete the line)
```

**O4. proof of Lemma 8.2, Step 2:** (8.1) is stated only for |z|, r <= eps_j^(-theta_0); one half sentence shows that it applies.

Old:

```latex
and let $z\in G_j$ be a nearest point. By the last statement
```

New:

```latex
and let $z\in G_j$ be a nearest point; $\varrho$ and $|z|$ are at most $CY_j$, because $z_j\to0$. By the last statement
```

**O5. Section 2, after (2.4):** say that <X.F> = 0 also holds for fields X with finite weighted norm of Section 5 (by cut-off); this is used in the proof of Lemma 5.1.

**O6. Lemma 7.1, proof of (a):** "by continuity in r": the map r -> mu_(z,r) is continuous for the weak convergence; one could say so.

All necessary and optional changes with LaTeX text were also built together: 11 pages, no warnings.

## 4. References and credits

- **Project papers**, compared with their use: [MP] (md5 210ae0e9) Theorems B, E, F; [CI] (md5 30c2b956) Theorem 1, Lemma 2.2; [Z] (md5 8661d1da, version 1.1) Theorem 1, and its reference to Theorem 1 of this paper; [Flat] (md5 78e12486) Theorem 1, the divergence equation and the strong maximum principle. All correct.
- **[JN18]** (arXiv version): Lemma 7.1, Corollary 7.2, Proposition 6.1 (Collapse Lemma), non-degeneracy, Section 8: correct. **[JN19]**: Question 1.2 (a), Section 2.3, Proposition 3.3: correct. **[JN14]** (arXiv version): resolvent identity in Section 9.1, balls that touch the support in Lemma 10.1, AD regular measures: correct. **[EN18]**: Conjecture 1.1, Sections 1 and 2: correct. **[ENV14]** (arXiv version): Section 17 proves the maximum principle in the plane for smooth densities, Section 22 says that the same proof works in every dimension for d-1 < s < d: correct, see O1. **[PT15]**: correct.
- **[Tol26]**: title, pages and Question 4.10 correct. His definition also contains the L^2 bound, which is automatic for nice reflectionless measures ([JN18, Lemma 7.1] and the T(1) theorem). **[Ser24]** (arXiv version): the stress-energy tensor is Definition 6.1 in Section 6.1: correct.
- **[Vih96]**: the article could not be opened. An excerpt found by a search shows the ball that touches the support and the tangent measures in a half-space, as Remark 10.3 says. **[NTV]**: not opened.
- Bibliographic data of [EN18], [ENV14], [JN14], [JN18], [JN19], [NTV], [PT15], [Tol26], [Vih96] checked with Crossref: correct.
- **New item [CLL26]** (item 2): abstract and introduction read (arXiv:2609.32179).
- Novelty: two searches on 30 December 2026 found no text that contains Theorem 1 or Theorem 3. [CLL26] has other hypotheses.

## 5. Sheets

- **N052** (md5 80653a1e27378d7c1d00849f1a5ebc88): Theorem V is Theorem 1; the statement for s = d-1 is Theorem 3, with a correct description of the field; the outline, the credits, the "previous results", and the list of open cases (also for d = 3 and 4 <= d <= 11) agree with the paper.
- **N047** (md5 37bd13c78562d496e40454424ad151f3): the fourth Theorem is Theorem 2; its last sentence is (B); the open cases (i), (ii) are correct.
- When the paper is final, both sheets need one change. Old: `reflectionless-below-codimension-one/\allowbreak main.pdf}, 11~pp.; draft, paper audit pending)`. New: `reflectionless-below-codimension-one/\allowbreak main.pdf}, 11~pp.; paper final, passed two independent paper audits)`.

## 6. Numerical control (own program; no proof depends on it)

Averaged kernel of Lemma 5.1 for d = 3, 4, 6 and eps = 0.05, 0.5: 0 <= |v|^s Kbar <= 1, and |Kbar - K| <= 0.25 rho^2 |v|^(-s-2) for |v| >= 2 rho; |D^2 phi| <= phi; the decomposition (5.3) and the inequalities for g, m, q on random vectors; the solid angle omega_d/2. All agree.

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is correct; no names of technology companies or products elsewhere; no e-mail addresses; no undefined references; all fourteen references are cited; no internal comments in `main.tex`; my build gives the same text as the PDF in the folder.
