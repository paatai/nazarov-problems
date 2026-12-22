Curated by Paata Ivanisvili

# Hints A7 (level 2) for `blind_statements_A7.md` (the endpoint for balls in every dimension $n\ge3$)

Written by the constructor. Main idea and order of the lemmas only, no proofs. Read the hints one after the other, and only as far as you need them. Please note in your report which numbers you read, and at what time.

Notation: $q=p-1=\frac2{n-2}$, so $(n-2)q=2$; $F=M_\lambda f$, $g=F-f$, $G=\int gF^q$; $S_r(x)=\sup_{r'\ge r}A_{r'}f(x)$; "flux" $\varphi(x,r)=r^{n-2}S_r(x)$. $\theta,\epsilon,\kappa,\kappa_2$ are small constants, chosen in this order.

1. *What to prove.* For $f\in C_c$ and small $\lambda$: $\int f^p\le\frac C\beta\,G$. No square function and no case distinction is needed.

2. *Growth.* The tool of the statements file, averaged over the centres in a ball, gives for $r<R$: $\varphi(y,r)\le C(\frac rR)^\beta\varphi(y,R)+C\int_{|w-y|<R}g(w)\max(|w-y|,r)^{-2}dw$. This is the only place where $\lambda$ enters.

3. *Two inequalities from random walks.* Statements 1 and 2. The walk jumps from $x$ to a uniformly distributed point of $B(x,\varrho(x))$, where $\varrho$ is a Lipschitz function; every jump costs $g(x)$. The potential of the initial measure minus the potential of the exit measure is a local average of the density $W$ of the visits; this gives $W\approx D^{2-n}\varrho^{-2}$ from both sides. For Statement 2 a small part of the uniform measure near each $y\in Y$ is exchanged for a more spread one; $W\ge0$ follows by continuity in the size of the exchange.

4. *Do not charge single poles.* For $q\le1$ the sum of the $p$-th powers of the fluxes of small poles is not controlled if each of them is charged separately. The object is a **chain**: a pair $(x,R)$ with flux $\varphi=\varphi(x,R)$ together with *all* places near $x$ at which the flux is at least $\theta\varphi$ at all scales from $r$ to $R$. Statement 2 shows that at every scale there are at most $N_\theta$ such places.

5. *Height of a chain.* Let $\delta(z)$ be the infimum of $\max(r,|z-y|)$ over all such places $y$ and scales $r$, and $h=\theta\varphi\,\delta^{2-n}$. Then $\delta$ is 1-Lipschitz, $h\le CF$, and $h^q=(\theta\varphi)^q\delta^{-2}$. The *cost* of the chain is $\int gh^q$ over a ball of radius $CR$. If the cost is at most $\kappa\varphi^p$, then the growth lemma shows that the chain has at most $\frac{C}\beta$ dyadic scales, and $\int h^p\le\frac C\beta\varphi^p$.

6. *Floor.* If the cost is too large, do not stop the whole chain at the first bad place. Replace $\delta$ by $\max(\delta,sR)$ with the smallest $s$ for which the cost is at most $\kappa\varphi^p$. If $s>0$, there is equality, and the chain has paid for itself.

7. *Window.* By the bound $N_\theta$ one can choose the radius $b\approx R$ of the region of the chain in such a way that no place of the chain lies in a thin annulus outside of radius $b$. This is used twice: for points $z$ near the boundary of the region, and for the bounded overlap in number 10.

8. *Points above a chain.* Let $z$ be in the region of the chain and $r=\frac\epsilon2\delta(z)$, above the floor. Then $S_r(z)\le C\epsilon^{2-n}h(z)$, since otherwise $z$ itself would be a place of the chain. So, if $f(z)>C_1h(z)$ with $C_1\approx\epsilon^{2-n}$, then $f$ has a peak of size smaller than $\epsilon\delta(z)$ at $z$. For this peak a new chain is started.

9. *Selection of the chains.* Points at which $\int_{B(x,Cr)}g$ is large compared with $r^nS_r(x)$, for some $r$ below the natural scale of $f(x)$, are paid with Vitali's lemma. For the remaining points $x$, as long as $f(x)>C_1h$ for all chains found so far, take the scale at which the first of three things happens: (A) $S_r(x)$ falls to the level $C_1h/2$ of an earlier chain; (N) $\int_{B(x,Cr)}g$ becomes large; (D) the flux falls below a small fraction of its earlier maximum. Choose the points greedily, *by decreasing scale*. In the region of an earlier chain a new chain has a much smaller scale than $\delta$ and a much larger height. The algorithm stops.

10. *Sum over the chains,* $\mathcal T=\sum\varphi_k^p\le CG$. (N): Vitali's lemma at a fixed height. Chains with positive floor (this includes (D)): the costs add up, because at a given point the heights of the different chains grow geometrically, up to a bounded overlap. (A): Statement 1 for the old chain, multiplied by $(\theta\varphi)^q$, bounds the sum of the $\varphi_k^p$ of all its new chains of type (A) by $C\bigl(\theta^q+\epsilon^{-2}\kappa\bigr)\varphi^p$. The powers of $\epsilon$ in the main term cancel, since $C_1^q\approx\epsilon^{-2}$. This is a contraction for every $q>0$.

11. *End.* $\int f^p\le CG+C\sum_k\int h_k^p\le CG+\frac C\beta\mathcal T\le\frac C\beta G$.
