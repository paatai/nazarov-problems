Curated by Paata Ivanisvili

# Revisions: paper/bergman-angular-mass-sectors

## Version 1.3 (15:25 PT, 29 December 2026): dead links marked; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 20.

1. version line (line 34 of the text before)
   Old:
```tex
\date{Version 1.2, 22 December 2026}
```
   New:
```tex
\date{Version 1.3, 29 December 2026}
```

2. reference: the public repository is no longer accessible (line 477 of the text before)
   Old:
```tex
file \nolinkurl{ortel-smith-bergman-angular-mass.md}.
```
   New:
```tex
file \nolinkurl{ortel-smith-bergman-angular-mass.md} (no longer public on 29~December 2026).
```

3. reference: the public repository is no longer accessible (line 480 of the text before)
   Old:
```tex
file \nolinkurl{ortel-smith-bergman-sharp-weighted-angle.md}.
```
   New:
```tex
file \nolinkurl{ortel-smith-bergman-sharp-weighted-angle.md} (no longer public on 29~December 2026).
```

md5 before: `main.tex` a2c01203c7746c6d4a5d628254daf1bd; after: `main.tex` c4f7efb161de9f3452ce6b7686f6c7b3, `main.pdf` 12938d92b1bb0c68a526f71712959650, 10 pages. Every old string occurred exactly once.

## Version 1.2 (17:03 PT, 22 December 2026): credit for an earlier proof; the paper stays FINAL

Reason: `catalog/recheck/sweep5_B.md`, Section 3.1; `catalog/recheck/deep_check_N062_A.md`, `catalog/recheck/deep_check_N062_B.md`. Theorem 1 for integrable functions, Theorem 2 and the conjecture of Ortel and Smith are in two public texts of A. Vázquez Velasco of 18 December 2026, three days before our proof. No statement, no proof and no number of a statement or formula changed.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract: one sentence of credit.
   - Old: `holds, for all such $f$ with a finite right-hand side, if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions. The proof combines`
   - New: `holds, for all such $f$ with a finite right-hand side, if and only if $p(2-2\eps/\pi)<2+\beta$, and the condition is the same for univalent functions. Except for the statement on the essential range, these results were first proved by A.~V\'azquez Velasco in two public texts of 18~December 2026. The proof given here was found independently, three days later; it has the same plan and different estimates. It combines`
3. Section 1.1, last sentence.
   - Old: `Here (1.6) is the inequality of Theorem~\ref{t:MS} for arbitrary sectors. In this paper we answer the question in the affirmative.`
   - New: `Here (1.6) is the inequality of Theorem~\ref{t:MS} for arbitrary sectors. The answer is yes. This was first proved by V\'azquez Velasco \cite{Vaz1} on 18~December 2026. In this paper we give another proof, which was found later and independently; see the end of Section~\ref{ss:earlier}.`
4. Theorem 1: name in the heading.
   - Old: `\begin{theorem}\label{t:main}`
   - New: `\begin{theorem}[V\'azquez Velasco \cite{Vaz1}]\label{t:main}`
5. Theorem 2: name in the heading.
   - Old: `\begin{theorem}\label{t:weights}`
   - New: `\begin{theorem}[V\'azquez Velasco \cite{Vaz2}]\label{t:weights}`
6. Section 1.2, end: the first proof of the conjecture.
   - Old: `is equivalent to the validity of \eqref{e:MS} for all $f\in L^1_a$ with $f(0)=0$; we use only one direction of this equivalence, and we include the proof.`
   - New: `is equivalent to the validity of \eqref{e:MS} for all $f\in L^1_a$ with $f(0)=0$. In this way V\'azquez Velasco \cite{Vaz1} was the first to prove the conjecture. We use only one direction of the equivalence, and we include the proof.`
7. Section 1.3: a label.
   - Old: `\subsection{Earlier results}`
   - New: `\subsection{Earlier results}\label{ss:earlier}`
8. Section 1.3: the cases known before.
   - Old: `For functions that are not univalent, the inequality was known in two cases. The first`
   - New: `For functions that are not univalent, the inequality was known in two cases before \cite{Vaz1,Vaz2}. The first`
9. Section 1.3: the failure of the inequality.
   - Old: `the estimates are stated there without details. We give a complete proof, with functions that are holomorphic across the circle, and include the remaining exponents $\frac12<p<1$.`
   - New: `the estimates are stated there without details. As far as we know, the first complete proof, which includes the remaining exponents $\frac12<p<1$, is that of V\'azquez Velasco \cite{Vaz2}, with the functions $-z(1-rz)^{-(2+\beta)/p}$. We give another one, with the functions $1-(1-rz)^{-\alpha}$, $\alpha=2-2\eps/\pi$.`
10. Section 1.3, last paragraph (before: the sentence on what is new).
   - Old: `As far as we know, Theorem~\ref{t:main}, Theorem~\ref{t:weights}(a) and Corollary~\ref{c:extremal} are new, except for the special cases of Theorem~\ref{t:main} and Theorem~\ref{t:weights}(a) listed above.`
   - New: `\emph{Priority.} Theorem~\ref{t:main} for $f\in L^1_a$, Theorem~\ref{t:weights} and the conjecture of Ortel and Smith were first proved by A.~V\'azquez Velasco, in two public texts of 18~December 2026 \cite{Vaz1,Vaz2} (not refereed; automated assistance disclosed by the author). Our proof is of 21~December 2026. It was found without knowledge of these texts; we learned of them on 22~December, after version~1.1 of this paper. The two proofs have the same plan: if $f$ omits the sector, a power of $-f$ has positive real part, and this gives an estimate near the circle; normal families extend it to functions with little mass in the sector; then one sums over all scales. The details are different: V\'azquez Velasco uses Harnack's inequality, harmonic measure and dyadic rows of boxes, and we use a bound for integral means and an average over the affine maps of a half-plane. As far as we know, the statement of Corollary~\ref{c:extremal} on the essential range and Remarks~\ref{r:halfplane}, \ref{r:infinite} and~\ref{r:small} are new.`
11. Bibliography: two new entries at the end.
   - Old: `Academic Press, New York, 1974, 375--391.

\end{thebibliography}`
   - New: `Academic Press, New York, 1974, 375--391.

\bibitem{Vaz1}
A.~V\'azquez Velasco, \emph{The Ortel--Smith angular mass conjecture for the Bergman space}, public text, 18~December 2026, 05:47~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop}, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/28440f42b028534dbdfe44bb82d70b2729019552/research/major-open-problems-2026-12-16/analysis/ortel-smith-bergman-angular-mass.md}{commit 28440f42b0}, file \nolinkurl{ortel-smith-bergman-angular-mass.md}.

\bibitem{Vaz2}
A.~V\'azquez Velasco, \emph{The sharp angular threshold in every power-weighted Bergman space}, public text, 18~December 2026, 05:48~PT, same repository, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/c87e2f54e301dad08f990bbba14335750f3fae86/research/major-open-problems-2026-12-16/analysis/ortel-smith-bergman-sharp-weighted-angle.md}{commit c87e2f54e3}, file \nolinkurl{ortel-smith-bergman-sharp-weighted-angle.md}.

\end{thebibliography}`

md5: `main.tex` a2c01203c7746c6d4a5d628254daf1bd, `main.pdf` adc3799cb55f5da5ef9002668ea0fc10 (version 1.1: 8003ab015ddbde8f7d0e783af513f408, 5574c715b15d2ca1b94ed245f451f3be). 9 pages, as before. Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull boxes. No git command that writes was run.

## Version 1.1 (02:04 PT, 22 December 2026): stronger Corollary 3, three complements; the paper stays FINAL

Reason: the optional statements of the two paper audits, approved by the coordinator on 22 December 2026. Who proved and who checked each of them: `STATUS.md`. Theorems 1 and 2 and their proofs are unchanged. The numbers of all theorems, sections and formulas are the same as in version 1; new are Remarks 4.2 and 5.1.

1. Version line on the first page.
   - New: `\date{Version 1.1, 22 December 2026}`
2. Abstract, the consequence for extremal dilatations.
   - Old: `the arguments of an extremal dilatation $\kappa$ of the disc are dense in the unit circle, unless $\kappa=k|\varphi|/\varphi$ with a constant $k$ and an integrable holomorphic function $\varphi$. This was conjectured by Ortel and Smith.`
   - New: `the essential range of an extremal dilatation $\kappa$ of the disc contains the circle $\{|w|=\|\kappa\|_\infty\}$, unless $\kappa=k|\varphi|/\varphi$ with a constant $k$ and an integrable holomorphic function $\varphi$. In particular, except in this case the arguments of $\kappa$ are dense in the unit circle, as conjectured by Ortel and Smith.`
3. Section 1.2, after Theorem 2: one more sentence.
   - New: `The hypothesis $f\in A^p_\beta$ in~(a) can be omitted: if $f$ is holomorphic in $\D$, $f(0)=0$ and $m(f;\D)=\infty$, then \eqref{e:cond} implies $m\bigl(f;f^{-1}(\Sigma_\eps)\bigr)=\infty$ (Remark~\ref{r:infinite}).`
4. Corollary 3, second alternative.
   - Old: `or for every non-empty open arc $I\subset\T$ the set $\{z\in\D:\kappa(z)\ne0,\ \kappa(z)/|\kappa(z)|\in I\}$ has positive area.`
   - New: `or the essential range of $\kappa$ contains the circle $\{|w|=k\}$; that is, for every $w_0$ with $|w_0|=k$ and every $r>0$ the set $\{z\in\D:|\kappa(z)-w_0|<r\}$ has positive area.`
5. The paragraph after Corollary 3: "In other words" is now "In particular", and one sentence on the theorem of Huang is added.
   - New: `By Corollary~\ref{c:extremal}, his theorem in this form also remains true for every $\theta<\pi$.`
6. Section 1.5.
   - Old: `we have no explicit lower bound for it. The function $f(z)=z$ shows that $\delta(\eps)\le\eps/\pi$. We do not know`
   - New: `we give no explicit lower bound for it. The function $f(z)=z$ shows that $\delta(\eps)\le\eps/\pi$, and Remark~\ref{r:small} shows that $\delta(\eps)\le24\eps^2$ for $\eps\le\frac18$. We do not know`
7. Remark 4.1 (half-plane): the statement is now "if and only if (1.2) holds". The first half of the proof is unchanged. In the second half the single function −(1−iw)^{−α}, which settles only q > 2+β, is replaced by the functions F_a(w) = −(1−iw)^{−a}, α < a < 2, a → α, with an exact formula for their masses.
8. New Remark 4.2 (functions of infinite norm): if (1.2) holds, f(0) = 0 and m(f; 𝔻) = ∞, then m(f; f^{−1}(Σ_ε)) = ∞.
9. New Remark 5.1 (small sectors): for 0 < ε ≤ 1/8 the best constant in Theorem 1 is at most 24ε², even for univalent functions.
10. Proposition 6.1: the same change of the statement as in Corollary 3. Case 1 of the proof is unchanged. Case 2 is new and shorter: if |κ − w_0| ≥ r almost everywhere, w_0 = ke^{it_0}, then Re(κe^{−it_0}) ≤ k − r²/(2k), and Theorem 1 with ε = r²/(4k²) gives a contradiction.

md5: `main.tex` 8003ab015ddbde8f7d0e783af513f408, `main.pdf` 5574c715b15d2ca1b94ed245f451f3be (version 1: 6847dfda9eefc9e56fadb17aa3338c85, 604ace1445c0a9ca22d16995487f1317). 9 pages, 8 before. Build: pdfTeX, four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied. No git command that writes was run.
