Curated by Paata Ivanisvili

# Revisions of paper/coefficient-problem-reduction

**Version 1.1 (final), 30 December 2026.** Merge of two independent paper audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`; both ACCEPT WITH FIXES, no fatal and no major issue). No theorem, corollary, proposition or lemma has changed, and no number of a statement or equation. Two small gaps are closed: strategies with a total cost below 1 in the proof of Proposition 9, and the possible new levels in Remark 6.1(a). One false sentence (Remark 6.1(b), "exactly the task of a counterexample") and one sentence that was false as printed ("finite list" of signs) are corrected. Credits for C(T), for the choice of signs in Bang's method and for the incomplete example are more exact.

**Version 1.0 (draft), 30 December 2026, 00:25 PT.** First version, 13 pages, `main.tex` md5 e85806c71d56366b2e11f03e7ef97c93.

## Where the two reports propose different texts for one place

1. *C(T) (Section 1.3).* The text of audit 2 (it names the hypothesis that is used, and the audited paper [CPB, Remark 4.1] for complex functions), with the last clause of audit 1.
2. *Bang's method (Section 1.5).* The text of audit 2 (more references); the content is the same.
3. *Proof of Proposition 9.* The text of audit 2 with one number Λ = 3/2 Λ₀; at the end it now says Λ₀ = 2/3 Λ ≥ …, as in audit 1.
4. *Remark 6.1(a).* The text of audit 2. It contains the point of audit 1 (the supply R₀ and the cost γ = 2|b|), and it says with which numbers z_j the supply is compared. Audit 2 is also right that (1.9) contains v ∈ |b|V, hence |v| ≤ |b|, which the adversary does not respect; the remark now names "the inequality in (1.9)".

## All changes of main.tex, old and new text (A1 = audit 1, A2 = audit 2)

**1. abstract** (A1.1; minor). Old:
```latex
on which the same two conditions hold for slightly changed functionals;
```
New:
```latex
on which the same two conditions hold, with almost the same constant, for the functionals $x_j/\tau_j$ with suitable weights $1\ge\tau_1\ge\tau_2\ge\dots>0$;
```

**2. abstract** (A1 optional 5, A2 optional 7; optional). Old:
```latex
are eigenvectors of weakly compact operators that tend to the identity.
```
New:
```latex
are eigenvectors of the adjoints of uniformly bounded weakly compact operators on $X$ that tend to the identity.
```

**3. Section 1.1, before (1.2)** (A2.7; minor). Old:
```latex
If $X$ is $C$-large, then it satisfies the following \emph{dual condition}
```
New:
```latex
If $X$ is large, then it is $C$-large for some $C$ \cite[p.~272]{Na}. If $X$ is $C$-large, then it satisfies the following \emph{dual condition}
```

**4. Section 1.2, after Theorem 2** (A2 optional 6; optional). Old:
```latex
$L(V)\le C\,d(V)^{-6}\ln(em)$ \cite{MM}
```
New:
```latex
$L(V)\le C\,d(V)^{-6}\ln(em)$ \cite[Corollary~4]{MM}
```

**5. Section 1.2, completeness** (A2.8; minor (credit)). Old:
```latex
The dual condition holds with every $c<1$, but by Baire's theorem
```
New:
```latex
The dual condition holds with every $c<1$ \cite[Proposition~3.7]{LS}, but by Baire's theorem
```

**6. Section 1.3, after Corollary 4** (A1.5; minor). Old:
```latex
they cannot be taken from a finite list in general, even if $L(V)=1$.
```
New:
```latex
they cannot be taken from a list whose length has a bound that does not depend on $m$, not even if $L(V)=1$.
```

**7. Section 1.3, after Theorem 5** (A1.7; minor). Old:
```latex
So the approximations $F_i$ may be much too large at far indices, but they must not have the wrong sign there and be much larger than $v$.
```
New:
```latex
So the approximations $F_i$ may be much too large at far indices, but there a part with the wrong sign must be small compared with $|v_j|$, and everywhere it must be at most a constant times $|v_j|$.
```

**8. Section 1.3, Example (1)** (A1 optional 6; optional). Old:
```latex
whose spherical harmonics have degrees in a given set.
```
New:
```latex
whose expansions in spherical harmonics contain only degrees in a given set.
```

**9. Section 1.3, Example (2)** (A2 optional 8; optional). Old:
```latex
that is, translations act on $X$ isometrically
```
New:
```latex
that is, left translations act on $X$ isometrically
```

**10. Section 1.3, last paragraph** (A1.4, A2.5; minor (credit)). Old:
```latex
For $X=C(T)$ the second question has a positive answer for all Bessel families in $L^2$, by Nazarov's theorem \cite[Part~3]{Na}, and for characters on the circle and homogeneous spaces it follows by the known argument
```
New:
```latex
For $X=C(T)$ the second question has a positive answer for all Bessel families in $L^2$: finite $C$-largeness gives $\|x_j\|\ge\frac1C$ for all $j$, and this is sufficient by Nazarov's theorem \cite[Part~3]{Na} for real functions and by \cite[Remark~4.1]{CPB} for complex ones. For characters on the circle and homogeneous spaces a positive answer follows by the known argument
```

**11. Section 1.4, after Proposition 9** (A2 optional 2; optional). Old:
```latex
is known, and not about the numbers $L(V)$.
```
New:
```latex
is known, and not about the numbers $L(V)$. For the overwriting corrections themselves see Remark~\ref{rem:overwrite}(a).
```

**12. Section 1.5** (A1.6, A2.6; minor (credit)). Old:
```latex
Random signs are a classical tool for the coefficient problem, from de~Leeuw, Katznelson and Kahane to Bang's method in \cite{Na}. There they are used to find a solution. Here they remove the interaction
```
New:
```latex
The choice of signs is a classical tool for the coefficient problem: de~Leeuw, Katznelson and Kahane \cite{dLKK} use random signs, and in Bang's method \cite{Bang,Na} the signs are chosen by an extremal property. There the signs are used to find a solution. Here random signs remove the interaction
```

**13. Section 2.2, proof of (c)** (A2.9, A1 optional 7; cosmetic). Old:
```latex
So (c) follows from the proof of (a), which uses only \eqref{eq:Dfin}.
```
New:
```latex
So (c) follows from the proof of (a) with $c=\frac1C$, which uses only \eqref{eq:B} and \eqref{eq:Dfin}; again we may assume that $c_0\ge\frac c2$.
```

**14. Section 3, before Proposition 3.2** (A2 optional 3; optional). Old:
```latex
It is not empty: if $F_n$ solves the first $n$ inequalities for the target $u$ with $\|F_n\|\le C$, then a cluster point $s$
```
New:
```latex
It is not empty: finite $C$-largeness, applied to the indices $j\le n$ with $u_j>0$ and to the normalized target, gives $F_n$ with $\|F_n\|\le C$ that solves the first $n$ inequalities for the target $u$, and a cluster point $s$
```

**15. Section 3, after Proposition 3.2** (A2.10, A1 optional 1; cosmetic). Old:
```latex
at every target $u_0\ge a$; but
```
New:
```latex
at every target $u_0\ge a$ with $|u_0|<1$; but
```

**16. Remark 3.3(a)** (A1 optional 4, A2 optional 1; optional (both audits)). Old:
```latex
This space is $C$-large for every $C>1$.
```
New:
```latex
This space is $1$-large, since $L(V_i)=1$ for all $i$.
```

**17. Section 4, proof of Corollary 6** (A2 optional 3; optional). Old:
```latex
Since $X$ is finitely $C$-large, for every $n$ there is $G_n\in X$
```
New:
```latex
Since $X$ is finitely $C$-large and $\sum_{j\le n}w_j^2a_j^2\le1+\kappa$, for every $n$ there is $G_n\in X$
```

**18. Section 4.1** (A1 optional 3; optional). Old:
```latex
have this property if one uses more and more characters
```
New:
```latex
have this property after division by their integrals, if one uses more and more characters
```

**19. Section 5, proof of (1.9)** (A1 optional 2; optional). Old:
```latex
and $|v|\le|b|$, so that
```
New:
```latex
and the Euclidean norm of $v$ is at most $|b|$, so that
```

**20. Section 6, proof of Proposition 9** (A1.2, A2.1; minor). Old:
```latex
This proves the proposition: a strategy that always wins with a total cost of at most $\Lambda$ needs the opposite of \eqref{eq:game}, hence $\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.
```
New:
```latex
This proves the proposition. Let a strategy always win with a total cost of at most $\Lambda_0$. A move with the cost $\gamma$ increases $\|x\|$ at most by $(1+\eta)\gamma$, and $\|x\|\ge1$ after a win; so $\Lambda_0\ge\frac1{1+\eta}\ge\frac23$. Hence \eqref{eq:game} is false for $\Lambda=\frac32\Lambda_0\ge1$, and this gives $\Lambda_0=\frac23\Lambda\ge c(\eta)(\ln m)^{\eta/3}$, because $\frac1{2.8}>\frac13$.
```

**21. Section 6, the answer to one move** (A2.4; minor). Old:
```latex
He takes $2l_k$ elements of the supply.
```
New:
```latex
He takes $2l_k$ elements of the supply, different ones for different $k$.
```

**22. Remark 6.1** (A1.3, A2.2 for (a); A2.3 for (b); minor). Old:
```latex
\begin{remark}
(a) By the same proof, with the cost $2|b|$ in place of $|b|$ and $\frac\eta2$ in place of $\eta$, all corrections with $b_j=0$ or $b_j\ge|w_j|$ for every $j$, which use of every new vector only \eqref{eq:near}, have a total cost of at least $c(\eta)(\ln m)^{\eta/6}$ in the worst case. Indeed, let $x_j=|w_j|\sqrt m$. If $b_j>0$, the possible new levels are $b_j\sqrt m\pm x_j\le2b_j\sqrt m$, and an index of $R_k$ is counted in $l_k$ if $2b_j\sqrt m>t_k$. In the supply the adversary chooses the signs of the $v_j$ with $b_j>0$ such that the smaller level occurs for $\eps=1$ if $j\in A$ and for $\eps=-1$ if $j\in A'$. (b) The answers of the adversary are not known to come from one convex set $V$. To find such a set is exactly the task of a counterexample.
```
New:
```latex
\begin{remark}\label{rem:overwrite}
(a) The same proof shows: all corrections $w\pm v$ with $b_j=0$ or $b_j\ge|w_j|$ for every $j$, which use of every new vector $v$ only the inequality in \eqref{eq:near}, have a total cost $\sum|b|$ of at least $c(\eta)(\ln m)^{\eta/6}$ in the worst case. Let $x_j=|w_j|\sqrt m$, and let $z_j=2b_j\sqrt m$ if $b_j>0$ and $z_j=x_j$ if $b_j=0$. If $b_j>0$, the possible new levels are $b_j\sqrt m\pm x_j\le z_j$. We take the cost $\gamma=2|b|$ and $\frac\eta2$ in place of $\eta$; then $\|z\|\le\|x\|+\gamma$, and $\frac\eta2\gamma=\eta|b|$. Between the choices of $b$ and $v$ the numbers $z_j$ take the place of the $x_j$: an index of $R_k$ is counted in $l_k$ if $z_j>t_k$, the set $R_0$ is defined by $z_j\le t_0$, and the elements of the supply are compared with $t_k$ by means of $z_j$. The adversary chooses the sign of $v_j$ such that the smaller level occurs for $\eps=1$ if $j\in A$ and for $\eps=-1$ if $j\in A'$. If this level is greater than $t_k$, he changes $|v_j|$ such that it becomes $t_k$; for this an error of at most $(z_j-t_k)/\sqrt m$ is sufficient. (b) The answers of the adversary are not known to come from one convex set $V$. Even if they did, this would only show that overwriting is expensive for this $V$, and not that $L(V)$ is large.
```

**23. References, [LS]** (A2 optional 6; optional). Old:
```latex
\emph{On two questions of Nazarov about large spaces in the coefficient problem}, companion preprint, 2026.
```
New:
```latex
\emph{On two questions of Nazarov about large spaces in the coefficient problem}, companion preprint, version~1.1, 2026.
```

**24. date** (merge; version). Old:
```latex
\date{Version 1.0, 30 December 2026}
```
New:
```latex
\date{Version 1.1, 30 December 2026}
```

## Dated note (06:16 PT, 30 December 2026): a note in Section 1.6

1. `main.tex`, line 190 of the old text (end of Section 1.6; inserted)
   - Old:
```
whereas for the bodies that come from the set $W$ in Theorem~\ref{thm:compact} we know only that $d\ge(1-\delta)/C$.
```
   - New:
```
whereas for the bodies that come from the set $W$ in Theorem~\ref{thm:compact} we know only that $d\ge(1-\delta)/C$.

\emph{Note added on 30~December 2026.} For a positive answer to the second question each of two finite-dimensional statements is enough that are formally weaker than a positive answer to the finite-dimensional question: a body in the Euclidean unit ball that is large on two sets of coordinates is large on their union, with a bound that does not depend on the dimension; or finite largeness is stable under small perturbations of the functionals \cite[Theorems~2 and~3]{FS}. Both statements are open.
```
2. `main.tex`, line 495 of the old text (bibliography; inserted)
   - Old:
```
\bibitem{Fort}
```
   - New:
```
\bibitem{FS}
Curated by Paata Ivanisvili, \emph{Finite subsystems and large Banach spaces in the coefficient problem}, manuscript, 2026.

\bibitem{Fort}
```

No theorem, proof or number of a statement changed; the new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 eed795e40429a477773fdb9a4bcb7a7a (before: 966c8229b2be512d222864a747692dc4), `main.pdf` 13 pages.
