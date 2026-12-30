Curated by Paata Ivanisvili

# REVISIONS of paper/nodal-four-arms-projective-2

## Version 1.1 (FINAL), 30 December 2026, 12:49 PT

Base: version 1.0 (draft), 30 December 2026, 11:06 PT, `main.tex` md5 29fcedcea6bd87a6be84d552b11f6be7. New `main.tex` md5 e12815b6d49afb935a696fe2a9380fb3. 18 changes (25 places). No theorem, proposition or corollary has changed, and no number of a statement or equation; 24 pages and 25 references as before.

**1.** Section 1.1 (audit 2, 5)

Old:
```latex
Nazarov and Sodin \cite[Question~6.2]{NS10} asked for the mean of this number, in particular for $R=n^{1-\alpha}$ with $0<\alpha<1$.
```
New:
```latex
Nazarov and Sodin \cite[Question~6.2]{NS10} asked: ``Estimate the mean number of large components of the nodal set whose diameter is much bigger than $1/n$. For instance, of those whose diameter is comparable to $n^{-\alpha}$ with $0<\alpha<1$.'' We study $\E N_R(f_n)$, in particular for $R=n^{1-\alpha}$.
```

**2.** Section 1.2, after Theorem 1.4 (audit 1, 7)

Old:
```latex
In simulations of two readers of this project $L_n$ was about
```
New:
```latex
In simulations, which are not used in the proofs, $L_n$ was about
```

**3.** Section 1.3, before (1.1) (audit 2, 6)

Old:
```latex
Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ with a very small $\kappa>0$ \cite{NFA,VU}, and
```
New:
```latex
Known are $cn^{1+\kappa}\le\Var N(f_n)\le Cn^{5/2}$ for large $n$, with a very small $\kappa>0$ \cite{NFA,VU}, and
```

**4.** Section 1.3, after (1.1) (audit 2, 6)

Old:
```latex
with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.
```
New:
```latex
for $n\ge n_0(\eps)$, with an absolute constant $\kappa_0>0$ \cite[Theorem~1.3]{NFA}.
```

**5.** Section 1.5, Sign changes and noise (audit 1, optional 2; audit 2, optional 2)

Old:
```latex
For Gaussian fields hypercontractivity was used in this way by Rivera \cite{Riv21} and by Muirhead, Rivera and Vanneuville \cite{MRV23} to bound the variance of the level at which a percolation event occurs, see also Chatterjee \cite{Cha14}.
```
New:
```latex
For Gaussian fields hypercontractivity was used in this way by Rivera \cite{Riv21}, for the level at which a loop that is not contractible appears on a torus, and by Muirhead, Rivera and Vanneuville \cite{MRV23}, for crossing events; they bound the variance of the level at which the event occurs, see also Chatterjee \cite{Cha14}.
```

**6.** Section 3.2, before (3.1) (audit 1, 5; audit 2, 10 (text of audit 2))

Old:
```latex
By \cite[Lemma~2.2]{LNC}, in the units of $X$,
```
New:
```latex
By \cite[Lemma~2.2(b)]{LNC}, in the units of $X$,
```

**7.** Section 3.2, after (3.1) (audit 1, 5; audit 2, 10 (text of audit 2))

Old:
```latex
at the points of $B(y,4)$ is at most $e^{-2k}$.
```
New:
```latex
at the points of $B(y,4)$ is at most $e^{-2k}$, by the proof of \cite[Lemma~2.2(d)]{LNC}.
```

**8.** Section 6.2, before Lemma 6.1 (audit 1, 8)

Old:
```latex
A direct estimate as in \cite[Lemma~4.1]{FPP} gives only $R_1^4n^{-2}$.
```
New:
```latex
A direct estimate as in the proof of \cite[Lemma~4.1]{FPP} gives only $R_1^4n^{-2}$ for each term of the sum.
```

**9.** Lemma 6.1(b) (audit 1, 1; audit 2, 1 (text of audit 2))

Old:
```latex
\textup{(b)} If $n\ge R_1$, then
```
New:
```latex
\textup{(b)} If $n\ge10R_1$, then
```

**10.** Lemma 6.2 (audit 1, 1; audit 2, 2 (same text))

Old:
```latex
in a disc of radius $100R_1$.
```
New:
```latex
in a disc of radius $10R_1$.
```

**11a.** Lemma 7.1, proof of (a) (audit 2, 8)

Old:
```latex
and let $e_0=x,e_1,\dots,e_q$ be a maximal subset
```
New:
```latex
and let $p_0=x,p_1,\dots,p_q$ be a maximal subset
```

**11b.** Lemma 7.1, proof of (a) (audit 2, 8)

Old:
```latex
There are less than $J^2+1$ distances $|e_j-e_l|$,
```
New:
```latex
There are less than $J^2+1$ distances $|p_j-p_l|$,
```

**11c.** Lemma 7.1, proof of (a) (audit 2, 8)

Old:
```latex
For this type $|e_j-e_l|<s_{i-1}$ is an equivalence relation
```
New:
```latex
For this type $|p_j-p_l|<s_{i-1}$ is an equivalence relation
```

**12.** Lemma 7.1, proof of (b) (audit 1, 2; audit 2, 3 (text of audit 2))

Old:
```latex
where $Q_0$ is as large as we like if $\delta_6$ is small. So $\E\cN_y^2\le C$,
```
New:
```latex
where $Q_0$ is as large as we like if $\delta_6$ is small; the exceptional event in Lemma~\ref{lem:clusters} comes from (Q4), so its probability is $O(R^{-A})$ for every $A$. So $\E\cN_y^2\le C$,
```

**13a.** Lemma 8.1 (audit 1, 3; audit 2, 4 (version of audit 1))

Old:
```latex
\ge c\,\pi_4^{\mathbb F}(\rho)-R^{-20}$ for $R^{1/2}
```
New:
```latex
\ge c\,\pi_4^{\mathbb F}(\rho+1)-R^{-20}$ for $R^{1/2}
```

**13b.** Lemma 8.1, proof (audit 1, 3; audit 2, 4 (version of audit 1); first sentence after audit 2)

Old:
```latex
on $B(q,5R_1)$, up to a negligible event. Divide $B(q,1)$
```
New:
```latex
on $B(q,5R_1)$, up to a negligible event. In these coordinates the distances of the two spaces differ on $B(q,5R_1)$ by at most $CR_1^3n^{-2}<1$. So, for $x\in B(q,1)$, a function with the property $A_{\rho+1}(x)$ in the space of $\mathbb F$ has the property $A_\rho(x)$ in the space of $\mathbb G$. Divide $B(q,1)$
```

**13c.** Lemma 8.1, proof (audit 1, 3; audit 2, 4 (version of audit 1))

Old:
```latex
has the property $A_\rho(x)$ is at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho)-e^{-R}$.
```
New:
```latex
has the property $A_{\rho+1}(x)$ is at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho+1)-e^{-R}$.
```

**13d.** Lemma 8.1, proof (audit 1, 3; audit 2, 4 (version of audit 1))

Old:
```latex
with probability at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho)-O(R^{-28})$
```
New:
```latex
with probability at least $c\,a|Q|\,\pi_4^{\mathbb F}(\rho+1)-O(R^{-28})$
```

**13e.** Lemma 8.1, proof, last display (audit 1, 3; audit 2, 4 (version of audit 1))

Old:
```latex
c\,a\,\pi_4^{\mathbb F}(\rho)-O(R^{-27})\le
```
New:
```latex
c\,a\,\pi_4^{\mathbb F}(\rho+1)-O(R^{-27})\le
```

**13f.** proof of Theorem 1.3 (audit 1, 3; audit 2, 4 (version of audit 1))

Old:
```latex
\ge c\,\pi_4^F(R/\eta)-R^{-20}\ge
```
New:
```latex
\ge c\,\pi_4^F(R/\eta+1)-R^{-20}\ge
```

**14.** Remark 8.2(b) (audit 1, 7)

Old:
```latex
(b) In the audit records of this project there is a second proof of Theorem~\ref{thm:arms}. It moves
```
New:
```latex
(b) There is a second proof of Theorem~\ref{thm:arms}, which is not given here. It moves
```

**15.** Section 9.1, definition of the clusters (audit 1, 6)

Old:
```latex
The \emph{clusters} are the sets $\mathfrak c=\mathcal C\cap B(x_j,R_{i(x_j)})$.
```
New:
```latex
The \emph{clusters} are the sets $\mathfrak c=\mathcal C\cap B(x_j,R_{i(x_j)})$. (In this construction the discs $B(\pm x_j,R_{i(x_j)})$ are closed.)
```

**16.** Lemma 9.2, proof (audit 2, 9; audit 1, optional 5 (text of audit 2))

Old:
```latex
does not meet $\{d(\cdot,\mathfrak c)\le2r_0\}$. Then $g^+=g^-$ in a neighbourhood of its closure, so it is a component
```
New:
```latex
does not meet the open set $\{d(\cdot,\mathfrak c)<2r_0\}$. Then $g^+=g^-=h$ on its closure, so it is a component
```

**17.** Section 9.3, after (9.3) (audit 1, 4; audit 2, 7 (text of audit 2))

Old:
```latex
where $C$ is an absolute constant that comes from the position of the centre and is at most $5$.
```
New:
```latex
where the first factor comes from the position of the centre, and $C\le7$ in the exponent.
```

**18.** Remark 9.10 (audit 1, 7)

Old:
```latex
The audit records of this project contain a second proof of Theorem~\ref{thm:explicit}, which stays closer to \cite{FPP}:
```
New:
```latex
There is a second proof of Theorem~\ref{thm:explicit}, which is not given here and stays closer to \cite{FPP}:
```
