Curated by Paata Ivanisvili

# N052, N047, paper audit 2: "Reflectionless measures for Riesz transforms of dimension slightly larger than an integer"

**Verdict: ACCEPT WITH FIXES.** No fatal and no major issue; every proof is correct, given the quoted results of the companion paper [CI]. Necessary changes: one incomplete justification (item 1, Lemma 2.1), one credit that is too weak (item 2, the case 0 < s < 1; also on the sheet N052, item 5), and two cosmetic points (items 3, 4).

- Paper: `paper/reflectionless-near-integers`, version 1; `main.tex` md5 05dc71a7cd158b2548123c4ee0499682, `main.pdf` md5 53940d6262a5cb1b66ad9fa09aa8c0cc (9 pages); checkout at commit 5e85821a6 (contains 755388af0).
- Report finished: 30 Dec 2026, 02:00 PT. The report of the other auditor was not opened. Nothing in the repository was changed.

## 1. Statements

All proofs were derived again by hand, line by line.

| Statement | Verdict | Remarks |
|---|---|---|
| Theorem 1 | VALID | a = 2(s-n) gives kappa >= 1 and kappa < kappa_c; no constant depends on s, kappa, mu |
| List of the pairs with (1.3) | VALID | recomputed for all d < 400; smallest difference outside d <= 11, min(n,d-n) <= 3 is 0.0123 (n = 4, d = 16) |
| Theorem 2 | VALID | constants may depend on s; (7.1) is [MP, Theorem E] |
| (2.1) to (2.4) | VALID | |
| Lemma 2.1 | VALID WITH FIX | item 1 |
| Lemma 2.2 | VALID | sign of the pairing, Fubini and c(z) = -c(y) checked |
| Lemma 3.1, (3.1) to (3.3) | VALID | exponents a and kappa/2 in the Schur kernel, antisymmetry in x and y, factor a/(s'-1) recomputed |
| Lemma 4.1 | VALID | uniform in s; the example H^(n+1) after it gives 1/(s-n), as stated |
| Lemma 5.1 | VALID | the short proof is complete |
| Lemma 5.2 | VALID | identities for p_1, p_2, sigma/2 - p_1 = M_1 - 2, 4f' recomputed; both assertions |
| Lemma 5.3 | VALID | uniform up to (s,kappa) = (n,2): g = Re G - a G_1 is positive on the compact set |
| Lemma 5.4 | VALID | |
| (6.1), Lemma 6.1 | VALID | 1 - s' + sigma = a; the integral is O(a) |
| Lemma 6.2 | VALID | log 3 < 4 + log(1/8); 4^(-s) <= 1/16 |
| Proposition 8.1 | VALID | every step of Sections 2 to 6 checked for s = n |
| Remark 8.2 | VALID as a sketch | trace formula recomputed; agrees with `blind_reconstruction_Z.md`; that proof itself was not audited here |
| Remark 8.3 | VALID | |

The six points named in `STATUS.md` were attacked separately: 1, 2, 3, 5 are correct; 4 (Lemma 2.1) needs item 1; 6 (literature) needs item 2.

## 2. Necessary changes (old text, new text)

Each old text occurs exactly once. All changes together were built in /tmp: 9 pages, no undefined references, no overfull boxes; the sheet N052 with item 5 builds as well.

**1. (minor) Section 2.2, proof of Lemma 2.1.** The hypothesis (s <= 3, or s >= d-3, or d <= 11) enters [CI, Sections 3-7] through [CI, Lemma 3.1], and there it is used twice: for the sign of the multipliers, and for the lower bound c_l min(xi^2, |xi|^(-d)) as xi -> 0, uniformly in kappa. The second use is not positivity of beta_l for xi != 0. For the present s it is also correct: for l = 0 it is the second assertion of Lemma 5.2 (a >= s-n > 0, and the limit computed in its proof is continuous in kappa); for l >= 1 nothing is needed, because as xi -> 0 the argument Theta_l tends to 0 (l >= 2) or to T(a_1) <= pi/2 (l = 1), uniformly in kappa.

Old:

```latex
This assumption is used in \cite[Sections~3--7]{CI} only for the positivity of the multipliers $\beta_l$ for $0\le\kappa\le\kc$. For our $s$ this positivity is Lemma~\ref{lem:sign} below, and the proof of Lemma~\ref{lem:sign} does not use the present lemma.
```

New:

```latex
This assumption is used in \cite[Sections~3--7]{CI} only in \cite[Lemma~3.1]{CI}, that is, for the bounds $\beta_l(\xi)\ge c_l\min\{\xi^2,|\xi|^{-d}\}$, $0<\kappa\le\kc$, where $c_l>0$ may depend on $s$ and $l$. They hold for our $s$ as well. The multipliers are positive for $0\le\kappa\le\kc$ by Lemma~\ref{lem:sign} below. Large $|\xi|$ are treated as in \cite{CI}. For $\xi\to0$ and $l=0$ use the second assertion of Lemma~\ref{lem:sign}; here $a\ge s-n>0$, and the limit in its proof is continuous in $\kappa$. For $\xi\to0$ and $l\ge1$ the argument of $k_l(\xi)$ stays away from $\pi$, and no assumption is needed. The proof of Lemma~\ref{lem:sign} does not use the present lemma.
```

**2a. (minor, credit) Section 1.3, first sentence.** The case 0 < s < 1 is settled without restriction. The published version of [JN19] says (Section 1.3, after Theorem 1.3): "Question 1.2 has been answered for s in (0,1) by Prat and Tolsa". [PT15] assumes that the Riesz transform is bounded on L^2(mu), but for a 1-nice reflectionless measure this is automatic: by [JN18, Lemma 7.1] the regularized transforms of 1 are bounded uniformly, the kernel is odd, and the non-homogeneous T(1) theorem applies. Without this remark the list of open cases in Section 1.5, which does not mention 0 < s < 1, does not follow from Section 1.3.

Old:

```latex
for $0<s<1$ and measures whose $s$-Riesz transform is bounded on $L^2(\mu)$, by Prat and Tolsa \cite{PT15};
```

New:

```latex
for $0<s<1$, by Prat and Tolsa \cite{PT15} (they assume that the $s$-Riesz transform is bounded on $L^2(\mu)$; for a $1$-nice reflectionless measure this follows from \cite[Lemma~7.1]{JN18} and the $T(1)$ theorem for non-homogeneous spaces \cite{NTV});
```

**2b. (minor) Bibliography.** New item for item 2a.

Old:

```latex
\bibitem{PT15}
```

New:

```latex
\bibitem{NTV}
F.~Nazarov, S.~Treil and A.~Volberg, \emph{The $Tb$-theorem on non-homogeneous spaces}, Acta Math. \textbf{190} (2003), no.~2, 151--239.

\bibitem{PT15}
```

**3. (cosmetic) Bibliography, [JN19].** The question is quoted verbatim from the arXiv version; in the published version the wording of (a) is slightly different ("is then mu necessarily the zero measure?").

Old:

```latex
J. Eur. Math. Soc. \textbf{21} (2019), no.~2, 549--583; arXiv:1507.08329.
```

New:

```latex
J. Eur. Math. Soc. \textbf{21} (2019), no.~2, 549--583; arXiv:1507.08329. (The question is quoted from the arXiv version.)
```

**4a. (cosmetic) source, Section 1.3.** Internal working notes in a public source file; to be resolved or removed when the paper becomes final (three places).

Old:

```latex
% AUDIT, BLIND (Theorem Y, second paper): when both checks are done, add to this subsection:
% "The case in which $s$ is slightly smaller than $d-1$ is treated by a different method in \cite{Y}."
```

New:

```latex
(delete these lines)
```

**4b. (cosmetic) source, Section 1.5.** Same point as in the item before.

Old:

```latex
% AUDIT, BLIND (Theorem Y): when both checks are done, replace the second sentence by:
% "Among them are the $s$ that are slightly smaller than an integer $2\le n\le d-2$; there the factor $a$ in \eqref{eq:mainintro} is not small. (For $s$ slightly smaller than $d-1$ see \cite{Y}.)"
```

New:

```latex
(delete these lines)
```

**4c. (cosmetic) source, after Proposition 8.1.** Same point as in the item before.

Old:

```latex
% AUDIT (claim of the blind reconstruction, Sections 3 to 6, not checked by a second reader):
% "The proof in Remark \ref{rem:second} does not use \eqref{eq:good}; so Proposition~\ref{prop:integer} holds for all integers $2\le n\le d-2$."
```

New:

```latex
(delete these lines)
```

**5a. (minor) sheet N052, Previous results, item on s in (0,1).** Same point as item 2a.

Old:

```latex
\item \emph{(a), $s\in(0,1)$:} Prat--Tolsa \cite{PT15}, for measures whose $s$-Riesz transform is bounded in $L^2(\mu)$
(the setting of \cite{JN13}).
```

New:

```latex
\item \emph{(a), $s\in(0,1)$:} the answer is yes, by Prat--Tolsa \cite{PT15}; the published version of \cite{JN19} says so after Theorem~1.3. They assume that the $s$-Riesz transform is bounded in $L^2(\mu)$
(the setting of \cite{JN13}); for the measures of the Problem this holds automatically, by \cite[Lemma~7.1 of the arXiv version]{JN18} and the $T(1)$ theorem for non-homogeneous spaces (Nazarov--Treil--Volberg).
```

**5b. (minor) sheet N052, after Theorem I.** Same point as in the item before.

Old:

```latex
(a) is settled for $s\in(0,1)$ (under the $L^2(\mu)$ bound assumed in \cite{PT15}),
```

New:

```latex
(a) is settled for $s\in(0,1)$,
```

Why the boundedness in item 2a is automatic (my argument, please check): let mu be 1-nice and reflectionless. By [JN18, Lemma 7.1] the functions T_{mu,delta}(1) are bounded uniformly in delta, and by [JN18, (3.16)] their differences are the differences of K_delta * mu. So "T1" is bounded modulo constants. The kernels K_delta are odd, so weak boundedness is trivial and T*1 = -T1. The non-homogeneous T(1) theorem gives uniform bounds on L^2(mu).

## 3. Optional improvements

1. Lemma 5.2, second assertion: say that the lower bound is uniform for 0 <= kappa <= kappa_c; then item 1 becomes shorter.
2. Section 1.3: for d-1 < s < d the maximum principle is known for smooth densities ([EN18, Section 1]).
3. Before (6.1): beta_0 is even, and s + kappa/2 < n+1, so Lemma 5.3 applies.
4. Proof of Theorem 2: |f| <= T, because f vanishes outside B(0,T) and has Lipschitz constant 1.
5. Section 1.4: name the file of the "unpublished text" when it is in the repository.
6. The companion paper `reflectionless-cubic-identity` (Section 1, "for measures with bounded Riesz transform") has the same restriction as item 2a; change it at its next revision.

## 4. Quotations and credits

- **[CI]** (md5 30c2b956): Theorems 1, 2, 7 (b), (1.7), Lemma 2.2, Sections 3.3 and 9, Proposition 7.2 compared with their use: correct, apart from item 1. B_x(y,z) is the symmetrization of the integrand of (1.7). Sections 3 to 7 were read completely for the places where the hypothesis enters: only Lemma 3.1 there.
- **[RSF]** (md5 0c08345c): Theorem 1.2, Corollary 1.3 (d), Lemma 4.2; **[MP]** (md5 210ae0e9): Theorems E, F: correct.
- **[JN19]**: Question 1.2 verbatim from the arXiv version (item 3); Section 2.3, Proposition 3.3 correct. **[JN18]** (arXiv version): Sections 3, 5, 8, Lemma 7.1 correct. **[EN18]** (arXiv version): Conjecture 1.1, Theorem 2.3, Sections 1 and 2 correct. **[PT15]** (arXiv version): correct, see item 2.
- Bibliographic data of [EN18], [JN18], [JN19], [PT15], [Vih96] and of the new item were checked with Crossref. **Not opened:** [Vih96] (Theorem 5 seen only in an excerpt; it agrees with the use) and the article of Nazarov, Treil and Volberg.
- A search on 30 December 2026 found no other result for non-integer s in (1,d-1) and general 1-nice measures.

## 5. Sheets

- **N052** (md5 6c781933e9e6b1d01ba5893b8d536270): Theorem IV is Theorem 1 of the paper; item (viii), the list of open cases and the credits agree with the paper. Item 5 is needed.
- **N047** (md5 ad557a13abee7285dd097decc6149ee0): the third Theorem is Theorem 2 of the paper; no change.
- Both sheets contain commented passages (AUDIT, BLIND) on results that are not yet checked; they are not printed.

## 6. Numerical tests (own programs; only a control)

1. Lemmas 5.2, 5.3 for (n,d) = (2,4), (3,5), (2,9), (5,11), (4,15), (5,12), (7,12), (3,30), n <= s <= n+eps_0, 0 <= kappa <= 2, l <= 15, xi from 1e-7 to 60: sin Theta_l > 0 everywhere, and beta_0(xi)/min(xi^2/(a^2+xi^2), xi^(-d)) stays bounded below, also near (s,kappa) = (n,2).
2. Item 1: for xi -> 0 and 0 <= kappa <= kappa_c, Theta_0 -> pi with sin Theta_0 >= c xi, 0 < Theta_1 <= pi/2 up to O(xi), and Theta_l -> 0 for l = 2, 5.

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; the acknowledgments sentence is correct; no names of technology companies or products elsewhere; no e-mail addresses; no undefined references; all eight references are cited; my build gives the same text as the PDF in the folder.
