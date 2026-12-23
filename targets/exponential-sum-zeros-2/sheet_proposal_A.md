Curated by Paata Ivanisvili

# Proposed text for the sheet N125 (after the audit and the blind reconstruction), and additions to the literature section of `constructor_A.md`

Written 05:07 PT, 22 December 2026. `constructor_A.md` itself was not changed after `MAIN_READY.txt`.

## 1. Additions to Section 7 (literature)

- U. Knab, *Zur lokalen Werteverteilung von Exponentialpolynomen*, Results Math. 7 (1984), 71–75 (zbMATH review read): exponential polynomials Σ P_j e^{Q_j} have at most N−1 zeros in a disc whose radius is half the first jump of the central index. This is the local valency question (the case l = 1), not a count in larger discs.
- Citing works (Semantic Scholar, 22 December 2026): Tijdeman 1971 (71), Hayman 1973 (58), Voorhoeve 1976 (35), the English translation of Nazarov 1992 (1). Titles read; none treats the excess over n−1. Khovanskii–Yakovenko 1996: the service did not answer; the openness check of 6 December had 36 citing works, none on the question.
- D. Novikov, S. Yakovenko, *Rolle models in the real and complex world*, arXiv:2302.03513 (2023), a survey on the Voorhoeve index: does not mention the excess of quasipolynomials.

## 2. Head of the sheet

\textbf{Literature status:} STILL OPEN (see Section~\ref{sec:prev}).\\
\textbf{Our progress:} verified (passed hostile audit and blind reconstruction) --- solved: \emph{yes}. There is an absolute constant $C$ such that every nonzero $p(z)=\sum_{k=1}^nc_ke^{i\lambda_kz}$ with $|\lambda_k|\le1$ has at most $(n-1)+Cr$ zeros in every disc of radius $r$, for all $n$ and $r$. So Problem~1 has a positive answer for all $n,l\in\N$ with one absolute $\delta>0$. The proof is elementary (two pages). New as far as we can tell. Still open, and stronger than the problem: are there at most $n-1$ zeros in every disc of radius $\varepsilon n$ (hypothesis (H) below)?

## 3. Section "Our progress": theorem and proof in brief

\begin{quote}
\textbf{Theorem.} There is an absolute constant $C$ such that the following holds. Let $Q$ be a monic polynomial of degree $n\ge1$ whose roots lie in a closed disc of radius $\Delta$, and let $p\not\equiv0$ be an entire function with $Q(\frac d{dz})p=0$ (for simple roots $\mu_k$: $p=\sum_{k=1}^nc_ke^{\mu_kz}$). Then every closed disc of radius $r>0$ contains at most
\[
(n-1)+C\Delta r
\]
zeros of $p$, counted with multiplicity.
\end{quote}
Consequences: (1) Problem~1 holds for all $n,l\in\N$ and every $\delta<1/C$. (2) The inequality of \cite[\S4.1]{N93}: $|z-z_j|\ge\gamma\frac{j-(n-1)}{n-1}$ for all $j$, with an absolute $\gamma>0$. (3) A set of diameter $d$ contains at most $(n-1)+Cdd'$ zeros, if the frequencies lie in a set of diameter $d'$. So the excess over $n-1$ stays bounded when the number of frequencies grows, for fixed bounded sets of frequencies and of points. Khovanskii and Yakovenko \cite[\S3.4]{KY} had left open whether it can tend to infinity. (4) On circles $|z-z_0|=t$ the mean $m(t)$ of $\log|p|$ satisfies $m(t_2)-m(t_1)\le(n-1)\log\frac{t_2}{t_1}+C\Delta(t_2-t_1)$ for $0<t_1<t_2$.

The coefficient $1$ of $n-1$ is sharp (a zero of order $n-1$). For $r\ge\pi(n-1)$ and $\Delta=1$ the term $C\Delta r$ has the right order: $e^{-iz}(e^{2iz/(n-1)}-1)^{n-1}$ has at least $(n-1)+r/\pi$ zeros in $|z|\le r$.

\smallskip\noindent\emph{Proof in brief.} Let $\Delta=1$, and suppose that $p$ vanishes at $N=n+q$ points $z_1,\dots,z_N$ of the disc. Write $p=Bh$ with $B(z)=\prod_{j=1}^N(z-z_j)$. After a translation and a multiplication by an exponential the frequencies $\mu_k$ and the points $z_j$ have mean zero, $|\mu_k|\le2$ and $|z_j|\le2r$. By Newton's interpolation formula $h(w)$ is the divided difference $p[z_1,\dots,z_N,w]$. By the Hermite--Genocchi formula it is an average of $p^{(N)}$ over the convex hull of $z_1,\dots,z_N,w$. Since $Q(\frac d{dz})p=0$, this gives
\[
h(w)=\sum_{k=0}^{n-1}F_k(w)\,p^{(k)}(0),
\]
where $\sum_{k<n}F_k(w)x^k$ is the remainder of $x^N\int e^{x(t_0w+t_1z_1+\dots+t_Nz_N)}dt$ modulo $Q$. We estimate $F_k$ by Cauchy's formula on a circle $|\zeta|=M$ and $p^{(k)}(0)$ on a circle $|z|=\rho$. If $M\rho=\beta n$ with a small absolute $\beta$, then the factorials gain $\beta^{q+1}$. The choice $M^2=\beta n/r$, $\rho^2=\beta nr$ makes $Q$ and $B$ equal to monomials on these circles up to factors $e^{O(r)}$, uniformly in $n$. Hence
\[
\max_{|w|=\rho}|h(w)|\le Ce^{C'r}\beta^{q+1}\max_{|z|=\rho}|h(z)|\qquad(r\le cn).
\]
For $q\ge C''r$ (and for $q=0$ if $r$ is small) the factor is less than $1$, so $h\equiv0$, a contradiction. For $r\ge cn$ the same argument with $M=4$, $\rho=8r$ gives at most $C(n+r)$ zeros. An argument with only one circle, as in the use of Tur\'an's lemma and Jensen's formula, loses a factor $e^{cn}$ and so cannot give the coefficient $1$. \hfill$\square$

\smallskip\noindent\emph{Credits and novelty.} The question is Nazarov's. The tools (Newton interpolation, the Hermite--Genocchi formula, reduction of a functional modulo the characteristic polynomial) are classical; the choice of two circles, one for the frequencies and one for the zeros, seems to be new. The theorem is new as far as we can tell.

\smallskip\noindent\emph{What remains open} (not part of the problem). Hypothesis (H): is there $\varepsilon>0$ such that $p$ has at most $n-1$ zeros in every disc of radius $\varepsilon n$? The theorem gives at most $n-1+C\varepsilon n$ zeros there, and at most $n-1$ only for radii up to an absolute constant.

## 4. Changes in "Previous results" and in the older part of "Our progress"

- In \cite{vdP}, p.~28, also: Voorhoeve \cite{Voo} proved the bound $2(n-1)+\frac4\pi\Delta r$ by a different argument; Waldschmidt $2(n-1)+5\Delta r$. Both lose the factor $2$ in front of $n-1$.
- \cite{KY}, \S3.4, item~1 (quotation): "It is not clear for the moment whether the Chebyshev excess indeed increases to infinity as $\#\Lambda\to\infty$." Answered by consequence (3). Item~2 there (for which discs the excess is zero) is (H).
- "Best known bounds now and what remains open": replace by a sentence that refers to the theorem.
- Older results of this project: (i) (discs of radius $0.26$ contain at most $n-1$ zeros) stays as the best constant for $l=1$; (ii) is contained in the theorem; (iii)--(vi) stay as results about (H), shortened. The sentence "Already a bound, uniform in $n$, $p$ and $z_0$, for the excess ... in discs of radius $1$ is unknown" must be deleted.
- `paper/exp-sum-zeros` (final) calls Problem 1 open in its title page and in Section 8; a new version or a note is needed (see `constructor_A.md`, Section 5).

## 5. Bibliography entries to add

\bibitem{Kna} U.~Knab, \emph{Zur lokalen Werteverteilung von Exponentialpolynomen}, Results Math.\ \textbf{7} (1984), 71--75, DOI 10.1007/BF03322491.
(Voorhoeve 1976 and van der Poorten 1977 are on the sheet already.)
