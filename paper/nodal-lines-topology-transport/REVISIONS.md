Curated by Paata Ivanisvili

# REVISIONS of paper/nodal-lines-topology-transport

## Version 1.1 (FINAL), 30 December 2026, 12:07 PT

Base: version 1.0 (draft), 30 December 2026, 10:29 PT, `main.tex` md5 fdd6c982f7b9a8cad367ef88ef68e3bb. New `main.tex` md5 0895baa70800bebac455357dfbc603c0. 18 changes. No theorem, lemma or corollary has changed, and no number of a statement or equation; 18 pages as before, 25 references (new: the companion paper II).

**1.** abstract (audit 1, C2; audit 2, 4)

Old:
```latex
(4)~Let $n$ be odd. Almost every
```
New:
```latex
(4)~Let $n\ge11$ be odd. Almost every
```

**2.** abstract (audit 1, C2; audit 2, 4)

Old:
```latex
For the random spherical harmonic of degree $n$ this gives four arms
```
New:
```latex
For the random spherical harmonic of large odd degree $n$ this gives four arms
```

**3.** abstract (audit 1, C2; audit 2, 4)

Old:
```latex
we get a power bound at all scales and for all degrees.
```
New:
```latex
we get a power bound at all scales and for all large degrees.
```

**4.** Section 1.1 (audit 1, C3; audit 2, 2)

Old:
```latex
with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}.
```
New:
```latex
with absolute constants $c,C>0$ that are not explicit \cite[Theorem~1.1]{FPP}. In the lower bound every exponent $C>7$ is possible, with a constant $c$ that depends on it \cite[Theorem~1.1]{FPPb}.
```

**5.** Section 1.3 (audit 1, C5; audit 2, 3)

Old:
```latex
$\chi(r,\ell_0)\le C/r$ for $r\ge1$ \cite[Corollary~4.3]{MRV23}.
```
New:
```latex
$\chi(r,\ell_0)\le C/r$ for $r\ge1$, by the proof of \cite[Corollary~4.3]{MRV23}.
```

**6.** Section 1.4, after (1.2) (audit 1, C3; audit 2, 2)

Old:
```latex
\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.
```
New:
```latex
The exponent $C_2$ is not explicit. By \cite[Theorem~1.3]{FPPb} for every $\delta>0$ there are $c_\delta>0$ and $n_\delta$ with $\pi_4^{(n)}(r)\ge c_\delta r^{-5-\delta}$ for all $n\ge n_\delta$, even or odd, and all $r\ge1$ with $r^{5/2+\delta}\le n$.

\emph{Fast decay.} Our next result concerns fields with fast decay of correlations.
```

**7.** Section 1.4, after (1.3) (audit 1, C4)

Old:
```latex
An example is a field with a smooth spectral density that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum.
```
New:
```latex
An example is a field for which the Fourier transform $\hat q$ is a smooth real function that is carried by a thin annulus $\{1-\eps<|\om|<1+\eps\}$ and invariant under $\vr$, a random wave with a smoothed spectrum.
```

**8.** Section 1.4, after Theorem 1.8 (audit 2, 2)

Old:
```latex
before, for odd $n$ it was known only for $r\le n^{c_2}$.
```
New:
```latex
before, for odd $n$ such a bound was known only for $r\le n^{2/5-\delta}$, $\delta>0$ \cite{FPPb}.
```

**9.** Section 1.4, after Corollary 1.9 (audit 1, O1; audit 2, 2)

Old:
```latex
Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}
```
New:
```latex
Theorem~\ref{thm:oddprob}(b) with $\delta=1$ gives $n^{-7}\ge r^{-7/c_2}$ for $r\le c_1n$.
\end{proof}

If one uses \cite[Theorem~1.3]{FPPb} in place of the second bound in \eqref{eq:even}, the same proof gives every exponent $C>15$, and for even $n$ every exponent $C>5$, with constants that depend on $C$: for $r^{5/2+\delta}\ge n$ we have $n^{-6-\delta}\ge r^{-(5/2+\delta)(6+\delta)}$ and $n^{-2}\ge r^{-5-2\delta}$.
```

**10.** Section 1.5, Merging of clusters (audit 2, 1 (the graphs in the source are quasi-transitive))

Old:
```latex
That mass transport excludes components which are never the smaller partner in a merger is an argument of H\"aggstr\"om, Peres and Schonmann \cite{HPS99} for percolation with increasing density on transitive graphs.
```
New:
```latex
An infinite component cannot send its mass to a finite distinguished part of it; with this principle H\"aggstr\"om, Peres and Schonmann \cite[Section~7]{HPS99} proved for percolation with increasing density on quasi-transitive unimodular graphs that infinite clusters merge infinitely often, in the phase in which there are infinitely many of them. Here the merging components are bounded, and the distinguished part consists of the points that are never in the smaller one of two merging components.
```

**11.** Section 1.5, Fields with fast decay (merger, consequence of audit 2, 2)

Old:
```latex
apart from \cite{FPP}.
```
New:
```latex
apart from \cite{FPP,FPPb}.
```

**12.** Remark 3.5 (audit 1, O2 (confirmed in audit 2))

Old:
```latex
hold for all fields in \cite[Theorem~1.3]{MRV23} that satisfy (F1).
```
New:
```latex
hold for all fields in \cite[Theorem~1.3]{MRV23} that satisfy (F1). (These fields also satisfy (G1) and (G2), by (Q2) and (Q3).)
```

**13.** Section 4.3, first line (proof of Lemma 4.6) (audit 1, C1)

Old:
```latex
Let $0<\theta\le\frac{\beta-5}4$, $\lambda=\log L$ and
```
New:
```latex
Let $0<\theta\le\min\{1,\frac{\beta-5}4\}$, $\lambda=\log L$ and
```

**14.** proof of Lemma 5.2 (audit 2, optional a (also checked in audit 1))

Old:
```latex
Hence $\gamma_1\ne\pm\gamma(g_+)$.
```
New:
```latex
Hence $\gamma_1\ne\pm\gamma(g_+)$. The curve $-\gamma_1\subset-(E\cup U_0)$ does not meet $U_0$, so $\gamma_2\ne-\gamma_1$.
```

**15.** heading of Section 5.3 (merger, layout (no lone heading at the end of a page))

Old:
```latex
\subsection{Four critical zeros do not occur}\label{ss:jets}
```
New:
```latex
\par\ifdim\dimexpr\pagegoal-\pagetotal\relax<4\baselineskip\newpage\fi
\subsection{Four critical zeros do not occur}\label{ss:jets}
```

**16.** (6.2) (audit 2, 5)

Old:
```latex
\qquad16K\eta\le\tfrac N{16}.
```
New:
```latex
\qquad16K\eta<\tfrac N{16}.
```

**17.** proof of Lemma 6.4, Step 1 (audit 2, 5)

Old:
```latex
fill a set of measure at most $2K(2\rho+8\eta)\le\frac N8$.
```
New:
```latex
fill a set of measure at most $2K(2\rho+8\eta)<\frac N8$.
```

**18.** references (new entry) (audit 1, C3; audit 2, 2)

Old:
```latex
\bibitem{MN17}
```
New:
```latex
\bibitem{FPPb}
Curated by Paata Ivanisvili, \emph{Four-arm saddles of random spherical harmonics and large nodal components, II}, companion paper, 2026.

\bibitem{MN17}
```
