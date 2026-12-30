Curated by Paata Ivanisvili

# REVISIONS: paper/reflectionless-codimension-one-growth

## Version 1.1, final (30 December 2026, 07:08 PT), md5 of `main.tex`: 5c211d210df1693722b0cf4821df700c

All fixes of the two paper audits. A1-n and A2-n are the issues of `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, A1-On and A2-On their optional improvements. No statement of a theorem, proposition, lemma or corollary and no displayed formula was changed; all of them keep their numbers. The references after [1] have new numbers, because one entry was deleted.

**1. Abstract** (A1-2(a), A2-3). Reason: the source is a companion paper of this project; the survey of 2026 says that the case is not known. Old:

```latex
For Ahlfors--David regular measures it was known; here
```

New:

```latex
For Ahlfors--David regular measures this was proved in a companion paper; here
```

**2. 1.2, after Theorem 1** (A1-2(b), A2-3). Reason: the same. Old:

```latex
For Ahlfors regular measures the theorem is known \cite[Theorem~1]{Flat}, and
```

New:

```latex
For Ahlfors regular measures the theorem was proved in the companion paper \cite[Theorem~1]{Flat}, and
```

**3. 1.3, The question** (A1-2(c), A2-1(b)). Reason: the list was not complete; the word "known". Old:

```latex
Three partial results were known in this case. Tolsa
```

New:

```latex
In this direction there are the following partial results. Tolsa
```

**4. 1.3, The question** (A1-1, A2-1(a), A2-O1). Reason: Theorem 1.2 of Chen, Liu and Liu assumes a density between two positive constants; their Theorem 1.1 is mentioned. Old:

```latex
or if it is carried by a Lipschitz graph and certain integrability conditions at infinity hold. Finally,
```

New:

```latex
or if it is carried by a Lipschitz graph with a density that lies between two positive constants, and the graph and the density satisfy certain integrability conditions at infinity; in the second case $\mu$ is Ahlfors regular. They also prove that the support lies in an $n$-plane if a certain energy of $\mu$ in the directions orthogonal to a fixed $n$-plane is finite \cite[Theorem~1.1]{CLL26}. For $n=d-1$ let $w$ be the potential of $\mu$ from Lemma~\ref{lem:refl}. If $w$ attains its infimum over the support at a point of the support, then $\mu$ is flat by \cite[Theorem~4]{Flat}. Finally,
```

**5. 1.3, Tools of Jaye and Nazarov** (A2-6). Reason: the statement in the source is about Lebesgue measure. Old:

```latex
and vanishes almost everywhere on the support \cite[Corollary~6.6]{JN18}
```

New:

```latex
and vanishes at Lebesgue almost every point of the support \cite[Corollary~6.6]{JN18}
```

**6. 1.3, Tools of Jaye and Nazarov** (A1-O1). Reason: hypothesis of the quoted corollary. Old:

```latex
Weak limits of reflectionless measures are reflectionless \cite[Corollary~8.5]{JN18}.
```

New:

```latex
Weak limits of reflectionless measures are reflectionless, if the growth constants are uniform \cite[Corollary~8.5]{JN18}.
```

**7. 1.3, Stationary functions** (A2-2; A1-4 (found in the merge)). Reason: arXiv:2503.23318 was withdrawn by its author (16 May 2025); number of the theorem in the companion paper. Old:

```latex
see \cite[Theorem~3]{Flat}, and for two-valued harmonic functions \cite{CW25,SW16}
```

New:

```latex
see \cite[Theorem~4]{Flat}, and for two-valued harmonic functions \cite{SW16}
```

**8. Remark 9.3** (A1-4 (found in the merge)). Reason: number of the theorem in the companion paper (Theorem 1, Corollary 2, Theorem 3, Theorem 4 there). Old:

```latex
then it is flat for every $n$ \cite[Theorem~2]{Flat}.
```

New:

```latex
then it is flat for every $n$ \cite[Theorem~3]{Flat}.
```

**9. References** (A2-2). Reason: the same; the entry is deleted. Old:

```latex
\bibitem{CW25}
L.~Cheng and L.~Wang, \emph{A regularity theory for stationary two-valued harmonic functions}, preprint, 2025, arXiv:2503.23318.
```

New: nothing (the entry is deleted).

**10. Proposition 5.2, Step 4** (A2-4). Reason: which of the two radii of Lemma 5.1 is meant. Old:

```latex
Lemma~\ref{lem:off} for balls of radius $\frac\tau{32}$,
```

New:

```latex
Lemma~\ref{lem:off} with $2s=\frac\tau{32}$,
```

**11. Proposition 6.1, Step 2** (A1-O2). Reason: radii of the mean values. Old:

```latex
The mean value property and \eqref{eq:gi} give for $|y|<\frac\lambda4$
```

New:

```latex
The mean value property on balls of radius $\frac\lambda4$ and $\frac\tau2$ and \eqref{eq:gi} give for $|y|<\frac\lambda4$
```

**12. Proof of Lemma 7.1** (A2-5). Reason: the number eta_0 must be less than 1. Old:

```latex
Then for every $i\ge1$ it fails with $\eta_0=\frac1i$
```

New:

```latex
Then for every $i\ge2$ it fails with $\eta_0=\frac1i$
```

**13. Proof of Lemma 7.1** (A1-O3). Reason: reason written out. Old:

```latex
Moreover $S_i<\infty$, because $t\ge2s$ on $D$.
```

New:

```latex
Moreover $S_i<\infty$, because $\kappa_{u_i}/\rho\le\gamma t^{-d-1-\alpha}$ by \eqref{eq:hypsup} and $t\ge2s$ on $D$.
```

**14. 8.2, Case B (iii)** (A2-O4). Reason: which optimal pairs are used at the point 0. Old:

```latex
By Lemma~\ref{lem:structure} we have $v=v(0)+|V|$ on a ball $B(0,\vr)$ with a harmonic function $V$, and $|\nabla V(0)|=1$ by (ii).
```

New:

```latex
We apply Lemma~\ref{lem:structure}; at the point $0$ we take the optimal pairs with $b\ge1-Ct^{1/2}$ from (ii). So $v=v(0)+|V|$ on a ball $B(0,\vr)$ with a harmonic function $V$, and $|\nabla V(0)|=1$.
```

**15. 9.2, after Lemma 9.4** (A1-O4). Reason: monotonicity alone does not give the sign; W_z(0+)=0 is needed (derived in both reports). Old:

```latex
the third one by the monotonicity of the Weiss energy.
```

New:

```latex
the third one because $W_z$ is nondecreasing and $W_z(0+)=0$.
```

## Version 1.0 (30 December 2026, 06:39 PT), md5 of `main.tex`: 7f04450f9572b70cfc7dd9add2f27a54

First complete version. There is no older version, so there is nothing to compare. The differences from the source texts and the use of the corrections of the hostile audit are listed in `STATUS.md`.
