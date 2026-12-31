Curated by Paata Ivanisvili

# REVISIONS: `paper/reflectionless-near-planes`

## Version 1.1 (FINAL), 30 December 2026, 12:12 PT

Base: version 1.0. New `main.tex` md5 0102b1496c2032f22890f83f769fdfd4. Two changes; no number has changed except those of the references.

**1.** dated note in Section 1.4 (proposed by paper audit 2 of the second paper, O6)

Old:
```latex
We have no result for a random measure as in \cite[Theorem~1.4]{RA} that is not recurrent.
```
New:
```latex
We have no result here for a random measure as in \cite[Theorem~1.4]{RA} that is not recurrent. (\emph{Note added on 30 December 2026.} In the second part \cite{II} it is shown that near a $k$-plane the density decays at all points of the support, and that a random measure of this kind, recurrent or not, does not look like an $m$-plane or a $k$-plane from far away.)
```

**2.** new reference II

Old:
```latex
\bibitem{NI} Curated by Paata Ivanisvili,
```
New:
```latex
\bibitem{II} Curated by Paata Ivanisvili, \emph{Reflectionless measures near planes II: a Liouville theorem}, companion paper, 2026 (\path{paper/reflectionless-near-planes-2/main.pdf} in the same repository).
\bibitem{NI} Curated by Paata Ivanisvili,
```

## Version 1.0 (FINAL), 30 December 2026, 11:36 PT

Base: draft of 30 December 2026, 10:14 PT, `main.tex` md5 27d3f4fc45f67134788596640769d00f. New `main.tex` md5 05e67a78037bf3b73b9eb42c1ccb9c5e. 27 changes. No statement of a theorem, lemma or corollary has changed (Corollary 9.1: the word "recurrent" is added), no number has changed. 24 pages (before: 23), 25 references (before: 15).
New argument: change 3 (Section 1.2), for which pairs (1.5) can hold. In the proofs only Lemma 6.2(i) has changed (constants and the vectors a_j).

**1.** abstract, sentence on doubling (audit 1, 2)

Old:
```latex
Hence a reflectionless measure for which the integral of the squared density with respect to $dr/r$ diverges at almost every point is doubling, with a constant that depends only on $s$ and $d$.
```
New:
```latex
Hence such a measure is doubling, with a constant that depends only on $s$ and $d$, if the integral of its squared density with respect to $dr/r$ diverges at almost every point; by a companion paper this can happen only if $d\ge59$.
```

**2.** Section 1.1, the two conjectures; range of [CI]; assumption of [PT15] (audit 1, 1a, audit 2, 1, audit 2, 3)

Old:
```latex
conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The answer to the question of Jaye and Nazarov is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s\le\frac43$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}. For the other $s$ it is open.
```
New:
```latex
conjectured more, namely that the boundedness is equivalent to a bound for the Wolff energy of $\mu$. The second conjecture, and with it the first one, is known for $0<s<1$ \cite{MPV05}, for $d-1<s<d$ \cite{JNRT20}, and, by the companion paper \cite[Theorems~1.2 and~1.8]{SQ}, for all non-integer $s\in(1,d)$ with $\min(s,d-s)\le14$ or $d\le58$. For most of the other pairs $(s,d)$ both are open. These results do not answer the question of Jaye and Nazarov; what they say about it is explained after Corollary~\ref{cor:doubling}. The answer to this question is known to be no if $d-1<s<d$ \cite{JN13,JN19}, if $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite{CI}, if $s$ is slightly smaller than $d-1$ \cite{BC}, and if $s$ is slightly larger than certain integers \cite{NI}; also for $0<s<1$ \cite{PT15}, where it is assumed that the $s$-Riesz transform is bounded on $L^2(\nu)$ (for nice reflectionless measures this is always so, see after Corollary~\ref{cor:doubling}). For the other $s$ it is open.
```

**3.** Section 1.2, after Corollary 1.3: for which pairs (1.5) can hold (audit 1, 1b, audit 2, 1)

Old:
```latex
are false, see Section~\ref{sec:remarks}. The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, then there is a random reflectionless measure
```
New:
```latex
are false, see Section~\ref{sec:remarks}.

\emph{For which pairs can \eqref{eq:recurrent} hold?} Let $\nu\ne0$ be a nice reflectionless measure. Its truncated $s$-Riesz transforms, suitably normalized at infinity, are uniformly bounded \cite[Lemma~7.1]{JN18}. So the $s$-Riesz transform is bounded on $L^2(\nu)$, by the $T(1)$ theorem of Nazarov, Treil and Volberg \cite{NTV03}. If $\min(s,d-s)\le14$ or $d\le58$, it follows by \cite[Theorems~1.2 and~1.8(a)]{SQ} that the integral in \eqref{eq:recurrent} is finite for $\nu$-almost every $z$. Hence for these pairs no nice reflectionless measure satisfies \eqref{eq:recurrent}, and Corollary~\ref{cor:doubling} is empty. It restricts a possible counterexample to the question of Jaye and Nazarov only if $d\ge59$ and $14<s<d-14$. Theorems~\ref{thm:planes}(b) and~\ref{thm:light} say something new for more pairs, but not for all, see Section~\ref{ss:new}.

The condition \eqref{eq:recurrent} is natural in the following sense. If the Wolff energy of finite measures cannot be controlled by their $s$-Riesz transform, which again is possible only if $d\ge59$ and $14<s<d-14$ \cite{SQ}, then there is a random reflectionless measure
```

**4.** Section 1.3, source of the example on a half-space (audit 1, 7, audit 2, 4)

Old:
```latex
the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure.
```
New:
```latex
the density $\dist(x,\partial)^{(1+s-k)/2}$ gives a reflectionless measure, see \cite[Section~7.4]{RA}.
```

**5.** Section 1.4, first paragraph: earlier results (audit 1, 4, audit 2, 1, audit 2, 2)

Old:
```latex
For $1<s<d-1$ we know no earlier result on places at which a reflectionless measure is light, on the behaviour near planes, or on doubling. Jaye and Nazarov proved several general facts on reflectionless measures: weak limits, nowhere dense supports, and bounds at places at which the field of the outer masses is large \cite{JN18}. In \cite{RA} it is shown that at a very light place most of the mass lies near an affine subspace of dimension at most $k$, and in \cite{CB} the question of Jaye and Nazarov is answered for measures whose balls of the same radius have comparable masses.
```
New:
```latex
Jaye and Nazarov proved several general facts on reflectionless measures. They studied weak limits, and they showed that the field of the outer masses is small at a point of the support near which the measure is light \cite[Section~8 and Lemma~6.4]{JN18}; the support of a nice reflectionless measure is nowhere dense \cite[Theorem~1.4]{JN13}, \cite[Proposition~9.2]{JN19}. In \cite{RA} it is shown that at a very light place most of the mass lies near an affine subspace of dimension at most $k$. In \cite{CB} the question of Jaye and Nazarov is answered for measures whose balls of the same radius have comparable masses; for this class a bound like the last one in Corollary~\ref{cor:doubling} is \cite[Theorem~1.9]{CB}. For integers $s$ there is a preprint of Chen, Liu and Liu \cite{CLL}: a nice reflectionless measure that agrees with a flat measure outside of a ball is flat.

Let $1<s<d-1$, and let $\nu\ne0$ be nice and reflectionless. If $s\le3$, or $s\ge d-3$, or $d\le11$, then $\nu(B(x,r))=o(r^t)$ as $r\to0$ for $\nu$-almost every $x$ and every $t<k$ \cite[Theorem~5]{CI}, and about almost every point $\nu$ is at small scales close to multiples of $\cH^k$ on $k$-planes, in the normalization $r^{-k}$ \cite[Theorem~6]{CI}. So for these pairs the decay in Theorems~\ref{thm:planes}(b) and~\ref{thm:light} holds at almost every point of $\nu$, without a hypothesis on planes or light places. Hence for nice measures these two statements are of interest only for the other pairs, where $d\ge12$ and $3<s<d-3$, and Corollary~\ref{cor:doubling} only for $d\ge59$ and $14<s<d-14$. Theorem~\ref{thm:planes}(a) and Proposition~\ref{prop:below} are new for all pairs for which the existence of nice reflectionless measures $\nu\ne0$ is open.

For clusters of masses that are light in comparison with the field of the distant masses, forerunners of our results are in \cite{G1,G2}. Such a cluster lies in a thin neighbourhood of a $k$-plane \cite[Proposition~5.3]{G1}, \cite[Theorem~6.1]{G2}, its energy does not sit at small distances \cite[Theorem~4.1]{G2}, and for non-integer $s>3$ it is not close to an $m$-plane, in a sense that involves all larger scales \cite[Theorem~10.12]{G2}. There the cluster has to be flat up to a negative power of a large parameter. Theorems~\ref{thm:planes}(a) and~\ref{thm:energy} need no such hypothesis. For non-integer $s\in(1,d-1)$ we know no earlier result on doubling without the assumption of comparable balls.
```

**6.** Section 1.4, credits for the tools; what is new (audit 1, 5, audit 2, 1)

Old:
```latex
The heights over a plane are treated by the usual scheme of improvement of flatness. New, as far as we can tell, are Theorem~\ref{thm:energy}, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the entropy argument in Section~\ref{sec:flat}, the treatment of the mass that escapes to infinity as a part of the limit object, and the theorems above.
```
New:
```latex
The heights over a plane are treated by the usual scheme of improvement of flatness. That the component of $K$ normal to a plane gives a positive energy for the heights, and that the limit of the normalized heights solves an equation with a fractional Laplacian, was used for integers $s$ in \cite{UR26,CB}; a similar blow-up is in \cite[Section~11]{JNT18}. The inequality \eqref{eq:posdef}, the stress tensor of the small scales and the bound for its rank are from \cite[Lemma~2.3 and Section~3]{CB}, where all balls of the same radius have comparable masses. The tidal matrix of the distant masses was used in \cite[Theorem~1.5]{RA} and \cite[Lemma~4.2]{CB}. The stationary chain of cubes in Section~\ref{sec:flat} is a CP-chain in the sense of Furstenberg \cite{Fur08}, extended by the masses outside of the cube, and that a local dimension is an average of entropies is well known, see Hochman and Shmerkin \cite[Sections~4 and~7]{HS12}; another entropy argument, with the heat semigroup and for a smaller class of measures on $m$-planes, is in \cite[Lemmas~10.8 and~10.10]{G2}. New, as far as we can tell, are Theorem~\ref{thm:energy} in this generality, the average of the energy identity over its centres with respect to the measure itself, by which an error term without sign disappears, the use of the chain of cubes for a bound on the number of scales that are not flat, the treatment of the mass that escapes to infinity as a part of the limit object, and the theorems above, with the restrictions that were just described.
```

**7.** Section 1.4, what the results say (audit 1, 1c, audit 2, 1)

Old:
```latex
They restrict a possible counterexample $\nu$. If \eqref{eq:recurrent} holds, then $\nu$ is doubling,
```
New:
```latex
They restrict a possible counterexample $\nu$, mainly for the pairs that are not covered by \cite{CI} and \cite{SQ}. If \eqref{eq:recurrent} holds, which is possible only if $d\ge59$ and $14<s<d-14$ (Section~\ref{ss:results}), then $\nu$ is doubling,
```

**8.** Section 3.2, the metric is invariant under orthogonal maps (audit 1, 6)

Old:
```latex
is a compact metrizable space; $\sfd$ is a fixed metric on it.
```
New:
```latex
is a compact metrizable space; $\sfd$ is a fixed metric on it that is invariant under the orthogonal maps of $\R^d$ (from any metric $\sfd_0$ we get such a metric as the maximum of $\sfd_0(OS,OS')$ over the orthogonal maps $O$).
```

**9.** Remark 3.3, end of the iteration (audit 1, optional 3)

Old:
```latex
We iterate up to $q\approx\frac1r$.
```
New:
```latex
We iterate as long as $q+3l\le\frac1r$.
```

**10.** Lemma 6.2, the vectors $a_j$ depend on $R$ (audit 1, 3a)

Old:
```latex
and $\supp Y\subset B(0,\frac R2)$ this says, after division by $h_j^2$, that with constant vectors $a_j$
```
New:
```latex
and $\supp Y\subset B(0,\frac R2)$, $R\ge1$, this says, after division by $h_j^2$, that with constant vectors $a_j$, which depend on $R$,
```

**11.** display (6.3), the number stands on a line of its own (audit 1, 8)

Old:
```latex
J(y)v_j(y)\bigr]d\nu_j(y),\qquad|b_j(x)|\le C(|v_j(x)|+|x|)\ \text{ for }|x|\le\tfrac R2 .
\end{split}
```
New:
```latex
J(y)v_j(y)\bigr]d\nu_j(y),\\
&|b_j(x)|\le C(|v_j(x)|+|x|)\quad\text{for }|x|\le\tfrac R2 .
\end{split}
```

**12.** Lemma 6.2, what $a_j$ contains (Fix 5 of the hostile audit) (audit 1, 3b)

Old:
```latex
The last inequality follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}.
```
New:
```latex
Here $a_j=h_j^{-1}\bigl(c_j^\perp-p_j\int_{|y|>R}J\,d\nu_j\bigr)$, where $c_j^\perp$ is the component of $c_j$ normal to $W_j$ and $p_j$ is the point of $W_j$ nearest to $0$; indeed, the component of $y$ normal to $W_j$ is $h_jv_j(y)+p_j$. This formula gives no bound for $a_j$ that is uniform in $j$; such a bound will follow from \eqref{eq:veq}. The inequality for $b_j$ follows from $|J(x-y)-J(y)|\le C|x||y|^{-s-2}$, \eqref{eq:vL2} and the Cauchy--Schwarz inequality; it is the reason for the exponent $s+3$ in \eqref{eq:height}.
```

**13.** Lemma 6.2(i), constants in the bound for $a_j$ (audit 1, 3c)

Old:
```latex
$|a_j|\le C(\cD(q_0+1)^{1/2}+1)$, and with the inequality before, $|a_j|^2\le C\mathsf a(q_0+3)+C$.
```
New:
```latex
for $q\ge q_0$ we get $|a_j|\le C\cD(q_0+1)^{1/2}+C_q$, because by \eqref{eq:vL2} the pairs with $|x-y|>1$ contribute at most $C+C\int_{B_R}(1+|y|)^{-s-1}|v_j|\,d\nu_j\le CR$. With the same $R$ we have, as before, $\cD(q_0+1)\le C\mathsf a(q_0+3)+C_q(1+|a_j|)$. Hence $|a_j|^2\le C\mathsf a(q_0+3)+C_q$.
```

**14.** Remark 10.1, the first example (audit 2, 5)

Old:
```latex
with a unit vector $e$ orthogonal to $V$, is reflectionless by symmetry.
```
New:
```latex
with a unit vector $e$ orthogonal to $V$, is reflectionless. Indeed, a plane at distance $t$ acts with a normal force $c\,t^{m-s}$. The sum of these forces, taken symmetrically about one of the planes, is $0$ on this plane, and a change of the centre of the sum changes nothing, because $t^{m-s}\to0$ as $t\to\infty$. The same remark applies to the next example.
```

**15.** Remark 10.1, the first example, next sentence (audit 2, 5 (merger: the pronoun))

Old:
```latex
For small $\delta$ it is close to a $k$-plane at the scale $1$,
```
New:
```latex
For small $\delta$ the sum of the measures $\cH^m$ on these planes is close to a $k$-plane at the scale $1$,
```

**16.** display (8.4), two lines (audit 1, optional 2)

Old:
```latex
\nu_j(B(z_j,r_i))\,r_i^{-s-1}\le f_i(q)\le4^{-(i_1-1-i)}c_4\ \ (i_2\le i<i_1),\qquad\nu_j(B(z_j,r_i))\,r_i^{-s-1}\le\kappa_jr_{i_2}^{-s-1}\ \ (1\le i<i_2) .
```
New:
```latex
\begin{split}
\nu_j(B(z_j,r_i))\,r_i^{-s-1}&\le f_i(q)\le4^{-(i_1-1-i)}c_4\qquad(i_2\le i<i_1),\\
\nu_j(B(z_j,r_i))\,r_i^{-s-1}&\le\kappa_jr_{i_2}^{-s-1}\qquad(1\le i<i_2) .
\end{split}
```

**17.** Corollary 9.1, the word "recurrent" (audit 2, optional 3)

Old:
```latex
let $\bP$ be as above, and suppose that $\int_0^1\theta_\nu(0,r)^2\frac{dr}r=\infty$ almost surely.
```
New:
```latex
let $\bP$ be as above, and suppose that it is recurrent, that is, $\int_0^1\theta_\nu(0,r)^2\frac{dr}r=\infty$ almost surely.
```

**18.** proof of Corollary 9.1, no atoms (audit 1, optional 4)

Old:
```latex
Then $u(\nu)\le C\sum_{i\ge0}2^{-i}\theta_\nu(0,2^{-i})$, so
```
New:
```latex
Admissible measures have no atoms, so $u(\nu)\le C\sum_{i\ge0}2^{-i}\theta_\nu(0,2^{-i})$ and
```

**19.** reference JN18 (audit 1, 4c)

Old:
```latex
no.~2, 599--638; arXiv:1409.8556.
```
New:
```latex
no.~2, 599--638; arXiv:1409.8556. (Numbers refer to the arXiv version.)
```

**20.** new reference CLL (audit 1, 4b)

Old:
```latex
\bibitem{ENV14} V.~Eiderman,
```
New:
```latex
\bibitem{CLL} L.~Chen, H.~Liu and H.~Liu, \emph{Rigidity of reflectionless Riesz measures and Sobolev estimates for Riesz transforms on Lipschitz graphs}, unrefereed preprint, arXiv:2609.32179 (2026).
\bibitem{ENV14} V.~Eiderman,
```

**21.** new reference Fur08, HS12 (audit 1, 5b)

Old:
```latex
\bibitem{JN13} B.~Jaye
```
New:
```latex
\bibitem{Fur08} H.~Furstenberg, \emph{Ergodic fractal measures and dimension conservation}, Ergodic Theory Dynam. Systems \textbf{28} (2008), no.~2, 405--422.
\bibitem{HS12} M.~Hochman and P.~Shmerkin, \emph{Local entropy averages and projections of fractal measures}, Ann. of Math. (2) \textbf{175} (2012), no.~3, 1001--1059; arXiv:0910.1956.
\bibitem{JN13} B.~Jaye
```

**22.** new reference JNRT20, JNT18 (audit 1, 1d, audit 1, 5d, audit 2, 1)

Old:
```latex
\bibitem{MPV05} J.~Mateu,
```
New:
```latex
\bibitem{JNRT20} B.~Jaye, F.~Nazarov, M.~C.~Reguera and X.~Tolsa, \emph{The Riesz transform of codimension smaller than one and the Wolff energy}, Mem. Amer. Math. Soc. \textbf{266} (2020), no.~1293; arXiv:1602.02821.
\bibitem{JNT18} B.~Jaye, F.~Nazarov and X.~Tolsa, \emph{The measures with an associated square function operator bounded in $L^2$}, Adv. Math. \textbf{339} (2018), 60--112; arXiv:1612.04754.
\bibitem{MPV05} J.~Mateu,
```

**23.** new reference NTV03 (audit 1, 1e)

Old:
```latex
\bibitem{Pat76} S.~J.~Patterson,
```
New:
```latex
\bibitem{NTV03} F.~Nazarov, S.~Treil and A.~Volberg, \emph{The $Tb$-theorem on non-homogeneous spaces}, Acta Math. \textbf{190} (2003), no.~2, 151--239.
\bibitem{Pat76} S.~J.~Patterson,
```

**24.** new reference UR26 (audit 1, 5c)

Old:
```latex
\bibitem{Wei99} G.~S.~Weiss,
```
New:
```latex
\bibitem{UR26} \emph{Riesz transforms and uniform rectifiability in higher codimension}, unrefereed preprint dated 24 September 2026, released 6 October 2026, DOI 10.83295/x64v-efgw.
\bibitem{Wei99} G.~S.~Weiss,
```

**25.** new reference G1, G2 (audit 2, 1)

Old:
```latex
\bibitem{NI} Curated by Paata Ivanisvili,
```
New:
```latex
\bibitem{G1} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii}, companion paper, 2026 (\path{paper/reflectionless-growth-all-radii/main.pdf} in the same repository).
\bibitem{G2} Curated by Paata Ivanisvili, \emph{Growth of reflectionless measures for Riesz transforms at all large radii, II: the remaining orders}, companion paper, 2026 (\path{paper/reflectionless-growth-remaining-orders/main.pdf} in the same repository).
\bibitem{NI} Curated by Paata Ivanisvili,
```

**26.** new reference SQ (audit 1, 1f, audit 2, 1)

Old:
```latex
(\path{paper/reflectionless-all-dimensions/main.pdf} in the same repository).
```
New:
```latex
(\path{paper/reflectionless-all-dimensions/main.pdf} in the same repository).
\bibitem{SQ} Curated by Paata Ivanisvili, \emph{Square functions, Riesz transforms and all odd kernels of dimension greater than one}, companion paper, 2026 (\path{paper/square-function-riesz-all-odd-kernels/main.pdf} in the same repository).
```

**27.** Section 7, 27 places (audit 2, 6)

the number $K$ in the choice (7.1) of the constants and in the parts (b) to (g) -> the number $\varkappa$ (the kernel keeps the name $K$)

## 30 December 2026, 21:37 PT: a dated note on the range (no change of version)

From `main.tex` md5 `0102b1496c2032f22890f83f769fdfd4` to `68f37dcdd2279e458c2c9c77fdf60a1e`. The old text occurs exactly once in the old file; the new text is the old one with the note added at its end.

Old:
```latex
with $\min(s,d-s)\le14$ or $d\le58$. For most of the other pairs $(s,d)$ both are open.
```
New:
```latex
with $\min(s,d-s)\le14$ or $d\le58$. For most of the other pairs $(s,d)$ both are open. (\emph{Note added on 30~December 2026.} Both are now known also for $14<\min(s,d-s)\le15$ and for $d\le62$, in part with the help of a computer; the present list of pairs is on problem sheet N041 of the same collection. So the condition $d\ge59$, $14<s<d-14$ in this paper can be replaced by $d\ge63$, $15<s<d-15$.)
```
