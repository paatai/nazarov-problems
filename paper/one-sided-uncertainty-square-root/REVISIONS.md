Curated by Paata Ivanisvili

# REVISIONS: `paper/one-sided-uncertainty-square-root`

## Version 1.0, 30 December 2026, 01:49 PT (main.tex md5 d319a3133c2f68697aa36fc901f67b9d)

Against version 0.9 (md5 e551d4ba2022dc0fb9f46b33a9dea891). All changes come from the two paper audits. No theorem, constant or number of a statement or equation has changed. "1-2" means audit 1, item 2.

**1. Remark 6.1** (minor; audit 1-1): counts only two of the losses of a step.

Old: `But there are $2\sqrt{ab/\kappa}$ steps, so the total loss is again $\exp(-C\sqrt{ab})$.`

New: `But there are $2\sqrt{ab/\kappa}$ steps, so already these two losses give the factor $\exp(-C\sqrt{ab})$ again. The other losses, on the vertical line in Step~6 of that proof and in Lemma~\ref{l:transfer}, are a constant fraction of $M$ for every $\kappa$.`

**2. sentence after Proposition 3.1** (minor; audit 2-1 (and 1-4)): E has to be sparse at 0; the text of audit 2 is used.

Old: `There is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.`

New: `Apart from the sparseness of $E$ at $0$, there is no assumption on the number, the size or the position of the pieces of $E$ and $\Sigma$.`

**3. Section 1.4, "One corner"** (minor; audit 1-2): credit for the combinations of translates.

Old: `Nazarov's one-sided combinations of translates for a continuum of periods, which are glued by the corona theorem.`

New: `Nazarov's one-sided combinations of translates \cite[Section~2.5]{N93}, here for a continuum of periods, which are glued by the corona theorem.`

**4. Corollary 1.3** (cosmetic; audit 1-3): hypothesis f in L^2 added.

Old: `Let $\Phi$ and $\Psi$ majorize $|f|$ and $|\hat f|$ in distribution on $\Rm$, and let $p,q>0$. Then`

New: `Let $f\in L^2(\R)$, let $\Phi$ and $\Psi$ majorize $|f|$ and $|\hat f|$ in distribution on $\Rm$, and let $p,q>0$. Then`

**5. Lemma 3.3** (cosmetic; audit 1-5): hypothesis "sparse at 0" named in the lemma.

Old: `Let $a>0$ and $s\ge0$, let $|E|\le a$, $\nm{u\one_{\Rm\sm E}}\le\eps$ and`

New: `Let $a>0$ and $s\ge0$, let $E$ be sparse at $0$, $|E|\le a$, $\nm{u\one_{\Rm\sm E}}\le\eps$ and`

**6. Section 4.3** (cosmetic; audit 1-6): what is exchanged by (S2).

Old: `By (S2) this number does not change if we exchange $(f,T)$ and $(f^\sharp,S)$.`

New: `By (S2) this number does not change if we replace $(f,T,S)$ by $(f^\sharp,S,T)$.`

**7. keywords** (cosmetic; audit 1-7): a theorem that the text does not mention.

Old: `decay in distribution, Amrein--Berthier theorem, Morgan's theorem`

New: `decay in distribution, Morgan's theorem`

**8. Section 1.3** (cosmetic; audit 2-2): "admissible" was not defined; exact place in [SOU].

Old: `Every admissible $C$ in (Q1) is at least $4\pi^2$ \cite{SOU}.`

New: `Every constant $C$ as in (Q1) is at least $4\pi^2$ \cite[Corollary~4(iv)]{SOU}.`

**9. proof of Lemma 4.3, dense step** (cosmetic; audit 2-3): two reasons added.

Old: `Then $T_{i-1}>-\infty$, and there are no good points in $(T_{i-1},T_{i-1}+s)$ for some $s>0$.`

New: `Then $T_{i-1}>-\infty$, because there are good points arbitrarily far on the left and $|E\cap(-\infty,x)|\to0$ for $x\to-\infty$. Since $|E\cap(T_{i-1},x)|\le a_*$ for $x$ close to $T_{i-1}$, there are no good points in $(T_{i-1},T_{i-1}+s)$ for some $s>0$.`

**10. proof of Theorem 1.4** (cosmetic; audit 2-4): Proposition 4.2 needs delta <= 1.

Old: `because both earlier corners have the index sum $k-1$.`

New: `because both earlier corners have the index sum $k-1$; and $\delta_{k-1}<1$ if $M_{k-1}\ge3200\,ab$.`

**11. Section 1.2, after Theorem 1.2** (optional; audit 2, optional 2): relation to the first paper.

Old: `there is $ab$ in place of $\sqrt{ab}$, and $\log M$ in place of $\log^2M$.`

New: `there is $ab$ in place of $\sqrt{ab}$, and $\log M$ in place of $\log^2M$. Since $\sqrt{ab}/(ab)\to0$ for $a,b\to\infty$, \cite[Theorem~1.1]{OSU} is now true with every positive constant in place of the constant $C_*$ there.`

**12. Section 1.2, after Corollary 1.3** (optional; audit 2, optional 1): relation to the first paper.

Old: `and (b) is the border case $\frac1p+\frac1q=1$.`

New: `and (b) is the border case $\frac1p+\frac1q=1$. Both cases there are contained in case (a) here.`

## Dated note, 30 December 2026, 12:45 PT (version number and status unchanged)

`main.tex` md5 1e71b6350d068f6280fa36903635babe, before d319a3133c2f68697aa36fc901f67b9d. No theorem, no proof and no number was changed. The new sentences were not read by the auditors of this paper.

**Section 6, after "Open questions".** New, after `A natural first step is \eqref{eq:power}: is there a number $\theta>0$ with $(1+A_f(M))(1+B_f(M))\ge M^\theta$ for every $f\ne0$ and all $M\ge M(f)$?`:

```latex
\emph{Note added on 30~December 2026.} The three questions are still open, but now it is known that a small product requires a special structure of the exceptional sets. Let $f\ne0$ and $0<\theta<1$, let $M$ be large in terms of $f$ and $\theta$, and let $E,\Sigma\subset\Rm$ be sets outside of which $f$ and $\hat f$ have norm at most $e^{-M}$ on $\Rm$; if $(1+|E|)(1+|\Sigma|)\le M^{1-\theta}$, then for at least $M^{\theta/4}/\log^2M$ integers $i$ there are points $x,y$ of $E$, or of $\Sigma$, with $2^i\le|x|<2^{i+1}$ and $cM^{1-\theta/2}\le|x|\,|x-y|\le CM$, where $c$ and $C$ are absolute constants \cite[Corollary~1.3]{OSU3}.
```

**references, end of the list.** New, after `\bibitem{Tre} T.~T.~Trent, \emph{A new estimate for the vector valued corona problem}, J. Funct. Anal. \textbf{189} (2002), no.~1, 267--282.`:

```latex
\bibitem{OSU3} Curated by Paata Ivanisvili, \emph{A one-sided uncertainty principle for decay in distribution, III: critical distances at many scales}, companion paper, 2026.
```

