Curated by Paata Ivanisvili

# Blind reconstruction A4 (level 1): problem N210, the critical case in the plane

Read before the proofs were written: `blind_statements_A4.md` (md5 ae934ca3aadabe81c3573c6e60f6fbd4), the rules for blind reconstructions, the sheet N210, and `targets/saw-maximal-paths/AUDIT.md`. The hints file and all other files of `saw-maximal-paths-2`, `-3`, `-4` were not opened. Level 1 only. Start 12:34 PT, 22 December 2026; this version 13:12 PT.

## Verdict

| Statement | Verdict |
|---|---|
| I (critical case: exponentially many maximal paths) | **VALID**, complete proof (Section 8) |
| I1 (few closed sites) | **VALID**, complete proof (Section 3) |
| K1 (surgery, deterministic) | **VALID**, complete proof (Section 4) |
| K2 (lens lemma, deterministic) | **VALID**, complete proof with explicit paths; $\rho\ge9$ is enough (Section 5) |
| K3 (a place in $b^*$) | **VALID**, complete proof, for every large odd $M$ (Section 6) |
| J (all laws in the plane) | **VALID**, given the results on the sheet (Section 9) |

No correction of the statements is needed. Two remarks on wording are in Section 10.

**Route.** (1) At $p_c$ the crossing probabilities of rectangles are bounded away from $0$ and $1$ at all scales. So a path that crosses a rectangle of any size can be found with a number of closed sites that has an exponential tail, uniformly in the size. This gives I1. (2) If a maximal path $s$ is open in a square $Q$ and its blocks in $Q$ are not the unique longest open filling of their link set, then $s$ can be changed in $Q$, and the surplus is cut off at the end of $s$. If this happens in linearly many squares, there are exponentially many maximal paths. (3) If the blocks of $s$ in $Q$ are the unique longest open filling and have $m$ places, then surgery at a subset of the places (K1) is a one-to-many map whose inverse is almost determined; so for a *fixed* link set this has probability at most $e^{1-c_Mm}$. (4) The number of link sets that have to be considered is $e^{O((n/K')\log K)}$, where $K=K'M$ is the side of the squares, because for a good position of the grid $s$ changes its square at most $2.5n/K'$ times. By K3 there are at least $n/(162M^2)$ places. So for $K'$ large compared with $M$ the union bound works.

**Constants.** $C,c$ are positive constants; absolute constants may depend on $p_c$. All paths are self-avoiding, nearest-neighbour. $|\cdot|$ is the Euclidean norm, $|\cdot|_\infty$ the maximum norm, $S_t=\{x\in\mathbb Z^2:|x|_\infty=t\}$ (a nearest-neighbour cycle for $t\ge1$).

## 1. Imported facts

**(F1) Crossing in the long and in the short direction** (L. Köhler-Schindler, V. Tassion, *Crossing probabilities for planar percolation*, Duke Math. J. 172 (2023), no. 4, 809–838; arXiv:2011.04618, Theorem 1; statement read in the TeX source). *For every $\rho\ge1$ there is a homeomorphism $\psi_\rho:[0,1]\to[0,1]$ such that for every bond percolation measure $\mathbb P$ on $\mathbb Z^2$ that is invariant under the symmetries of $\mathbb Z^2$ (translations, rotations, reflections) and positively associated, and for all $n\ge1$, $\mathbb P[\mathcal C(\rho n,n)]\ge\psi_\rho(\mathbb P[\mathcal C(n,\rho n)])$. Here $\mathcal C(m,n)$ is the event that a path of open edges crosses $[-m,m]\times[-n,n]$ from left to right.* ($\psi_\rho$ is increasing, so $\psi_\rho(t)>0$ for $t>0$.)

**(F2) BK inequality** (J. van den Berg, H. Kesten, J. Appl. Probab. 22 (1985)). *For independent Bernoulli variables on a finite set and events $D_1,\dots,D_k$ that are all increasing, or all decreasing, the probability that they occur disjointly is at most $\prod\mathbb P(D_i)$.* **Harris' inequality:** decreasing events are positively correlated.

**(F3) Counting.** *The number of nearest-neighbour connected subsets of $\mathbb Z^2$ with $k$ elements that contain a given site is at most $16^k$; for $*$-connected sets (steps to the eight neighbours) it is at most $64^k$.* (Walk around a spanning tree: at most $2(k-1)$ steps.)

Besides these: planar duality in rectangles, and the fact that a finite connected set is surrounded by a $*$-circuit in its outer boundary.

## 2. Critical percolation

Let sites be open with probability $p$. For $a,b\ge1$ let $h_p(a,b)$ be the probability that the rectangle $\{1,\dots,a\}\times\{1,\dots,b\}$ contains an open path from the left column to the right column. $h_p(a,b)$ is a polynomial in $p$, non-increasing in $a$ and non-decreasing in $b$. By duality $1-h_p(b,a)$ is the probability of a closed $*$-path from left to right in $\{1,\dots,a\}\times\{1,\dots,b\}$. We write $h=h_{p_c}$.

**Lemma 2.1.** *For every integer $\rho\ge1$ there is $c_\rho>0$ with $h(\rho N,N)\ge c_\rho$ and $h(N,\rho N)\le1-c_\rho$ for all $N\ge1$.*

*Proof.* *Step 1: there are absolute $\kappa,\kappa_*>0$ with $h(N,3N)\ge\kappa$ and $h(3N,N)\le1-\kappa_*$ for all $N$.* Let $B_v=Nv+\{0,\dots,N-1\}^2$ and $B_v^+=\bigcup_{|w-v|_\infty\le1}B_w$. If an open path leads from $B_v$ to a site outside $B_v^+$, consider its first site outside $B_v^+$, say to the right, and before it the last site that is not to the right of $B_v$. The path between them crosses the right third of $B_v^+$, which has $N$ columns and $3N$ rows, from left to right. So one of four rectangles is crossed in the short direction; call this event $F_v$. It depends only on $B_v^+$, and $\mathbb P_p(F_v)\le4h_p(N,3N)$. If $0$ is joined by an open path to $S_n$, $n\ge3N$, this path visits a connected set of at least $n/N$ squares, and $F_v$ occurs for each of them, because the path has a larger diameter than $B_v^+$. Events $F_v$ for $v$ in one class modulo $3$ are independent. So the probability is at most $16^k(4h_p(N,3N))^{k/9}$, $k=\lceil n/N\rceil$, and this is at most $2^{-k}$ if $h_p(N,3N)\le\kappa:=\frac14 32^{-9}$. Hence $\theta(p)=0$ in this case. If $h_{p_c}(N,3N)<\kappa$ for some $N$, then by continuity $h_{p'}(N,3N)<\kappa$ for some $p'>p_c$, which contradicts $\theta(p')>0$.
The same argument for closed $*$-paths, with $64^k$ in place of $16^k$: if $1-h_{p_c}(3N,N)<\kappa_*:=\frac14 128^{-9}$ for some $N$, then this holds for some $p'<p_c$, and at $p'$ the probability that a given site is joined to distance $n$ by a closed $*$-path is at most $2^{-n/N}$ for $n\ge3N$. If all open clusters were finite at $p'$, every square $\{|x|_\infty\le R\}$ would be surrounded by a closed $*$-circuit. It contains a site $(r,0)$ with $r>R$, which is joined to distance $r$. This has probability at most $\sum_{r>R}2^{-r/N}<1$ for large $R$, a contradiction. So $\theta(p')>0$ with $p'<p_c$, which is impossible.

*Step 2: long crossings.* Call an edge open if both its ends are open. This bond percolation is invariant and positively associated, and $\mathbb P[\mathcal C(m,n)]=h(2m+1,2n+1)$. For $\rho\ge4$ we have $2\rho n+1\ge3(2n+1)$, so (F1) gives $h(2\rho n+1,2n+1)\ge\psi_\rho(\kappa)$. Now call an edge of the dual lattice open if the edge of $\mathbb Z^2$ that it crosses is not open. This percolation is also invariant and positively associated (its increasing events are decreasing in the sites), and by planar duality $\mathbb P[\mathcal C(m,n)]=1-h(2n+2,2m)$ for it. For $\rho\ge4$, $h(2\rho n+2,2n)\le h(6n,2n)\le1-\kappa_*$, so (F1) gives $h(2n+2,2\rho n)\le1-\psi_\rho(\kappa_*)$. By monotonicity (with $4\rho$ in place of $\rho$) the claim follows for all $N\ge4$; for $N\le3$ it is trivial. $\square$

For integers $1\le r<R$ let $\mathcal A(r,R)=\{r<|x|_\infty\le R\}$. We say that it is *crossed* if it contains an open path from $S_{r+1}$ to $S_R$.

**Lemma 2.2.** *There is $c_1>0$ such that at $p_c$, for all $r\ge1$ and $R\in\{2r,3r\}$:*
(a) *$\mathcal A(r,R)$ is crossed with probability at most $1-c_1$;*
(b) *it contains $k$ disjoint open crossings with probability at most $(1-c_1)^k$;*
(c) *$0$ is joined to $S_n$ by an open path with probability at most $(1-c_1)^{\log_4(n/3)}$, $n\ge3$.*

*Proof.* (a) As in the last proof, a crossing contains an open path that crosses one of the four rectangles of the type $\{r<x_1\le R,\ |x_2|\le R\}$ in the short direction. It has $R-r$ columns and $2R+1\le5(R-r)$ rows. By Harris' inequality none of them is crossed with probability at least $c_1:=c_5^4$. (b) is (F2). (c) An open path from $0$ to $S_n$ crosses the disjoint annuli $\mathcal A(4^i,3\cdot4^i)$, $0\le i\le\log_4(n/3)$. $\square$

**Lemma 2.3.** *Let $H$ be a rectangle with $a$ columns and $b$ rows, and $T(H)$ the smallest number of closed sites on a path in $H$ from the left to the right column. Then $\mathbb P(T(H)\ge m)\le(1-h(a,b))^m$ for $m\ge0$.*

*Proof.* For $x\in H$ let $\tau(x)$ be the smallest number of closed sites on a path in $H$ from the left column to $x$ (both ends included). Let $T(H)\ge m$ and $0\le j<m$. Let $\partial_j$ be the set of all $x\in H$ with $\tau(x)=j+1$ that are in the left column (then $j=0$) or have a neighbour $x'\in H$ with $\tau(x')=j$. These sites are closed: an open site $x$ of the left column has $\tau(x)=0$, and an open $x$ has $\tau(x)\le\tau(x')$. Every path in $H$ from left to right meets $\partial_j$, because $\tau\le1$ at its start, $\tau\ge m\ge j+1$ at its end, and $\tau$ changes by at most $1$ in each step: take its first site with $\tau\ge j+1$. So the disjoint sets $\partial_0,\dots,\partial_{m-1}$ of closed sites are disjoint witnesses for the decreasing event that $H$ has no open crossing. Apply (F2). $\square$

## 3. Statement I1

Let $P(w_0=\max)=p_c$. As $0<p_c<1$, the law is not constant. An affine change of $w$ does not change $\Pi_n$; so let the largest value be $1$, the smallest $0$, and the second largest $1-\gamma$, $\gamma>0$.

**Lemma 3.1.** *For every $\varepsilon'>0$ there is $c>0$ such that for large $n$, with probability at least $1-e^{-cn}$, there is a path with $n$ sites from $0$ with at most $\varepsilon'n$ closed sites.*

*Proof.* Let $N\ge1$, $J=\lceil n/N\rceil$, and for $u\ge0$
$$H_u=\{uN+1,\dots,(u+2)N\}\times\{1,\dots,N\},\qquad V_u=\{uN+1,\dots,(u+1)N\}\times\{1,\dots,N\}.$$
Let $T(H_u)$ be as in Lemma 2.3, and $T'(V_u)$ the smallest number of closed sites on a path in $V_u$ from the bottom row to the top row. Take optimal paths for $H_0,V_1,H_1,V_2,\dots,V_{J-1},H_{J-1}$. The path in $V_{u+1}$ meets the paths in $H_u$ and in $H_{u+1}$, because both of these cross $V_{u+1}$ from left to right. So these paths together with the $N+2$ sites $0$ and $(1,j)$, $0\le j\le N$, form a connected set that contains $0$ and a site with first coordinate $(J+1)N>n$. A path in this set from $0$ to this site has more than $n$ sites; its first $n$ sites form a path from $0$ with at most
$$N+2+\Sigma,\qquad\Sigma=\sum_{u<J}\bigl(T(H_u)+T'(V_u)\bigr),$$
closed sites. By Lemmas 2.3 and 2.1, $\mathbb P(T(H_u)\ge m)$ and $\mathbb P(T'(V_u)\ge m)$ are at most $(1-c_2)^m$, uniformly in $N$. So there are $\lambda>0$ and $D<\infty$, independent of $N$, with $\mathbb Ee^{\lambda T}\le D$ for all these variables. The variables $T(H_u)$ with even $u$ are independent, also those with odd $u$, and the $T'(V_u)$. By Hölder's inequality for these three groups $\mathbb Ee^{\lambda\Sigma/3}\le D^{J}$, and $\mathbb P(\Sigma\ge C_5J)\le e^{-J}$ with $C_5=3(1+\log D)/\lambda$. Let $N=\lceil4C_5/\varepsilon'\rceil$. For large $n$ we have $N+2+C_5J\le\varepsilon'n$, and $e^{-J}\le e^{-n/N}$. $\square$

*Proof of I1.* Apply the lemma with $\varepsilon'=\gamma\varepsilon$. If the path in the lemma exists, then the maximal weight is at least $n-\gamma\varepsilon n$. A path with $k$ closed sites has weight at most $n-\gamma k$. So $k\le\varepsilon n$ for every $s\in\Pi_n$. $\square$

## 4. Statement K1

Let $\omega$ be the configuration, $r$ the unique longest open filling of $L$ in $Q$, and $\omega'$ the configuration after the surgeries at the given places. Index the places by $\alpha$; write $U_\alpha$, $e_\alpha=\tau_i$, $f_\alpha=\tau_j$, $\sigma_\alpha=\{\tau_{i+1},\dots,\tau_{j-1}\}$, $q_\alpha=|\sigma_\alpha|=j-i-1$, and let $\ell_\alpha\ge q_\alpha+1$ be the number of sites in $U_\alpha$ of the longest paths in (b).

*The configuration $\omega'$.* The surgeries concern disjoint squares, so they do not interfere. (1) In $\omega'$ the sites of $U_\alpha$ are open, and the only open sites outside $U_\alpha$ with a neighbour in $U_\alpha$ are $e_\alpha$ and $f_\alpha$. (These two are open in $\omega$ and are not closed: by (a) for the other places and since the squares are disjoint.) (2) The sites of $\sigma_\alpha$ are closed. (3) All sites of $V(r)\setminus\bigcup\sigma_\alpha$ are open, because by (a) none of them except $e_\alpha,f_\alpha$ has a neighbour in $U_\alpha$. (4) A site that is open in $\omega'$ and not in $\bigcup U_\alpha$ is open in $\omega$. All sites that occur in $L$ are ends of paths of $r$; so they are not in $U_\alpha$ (which is disjoint from $V(r)$) and not in $\sigma_\alpha$ (inner sites of a path).

*Lower bound.* Replacing in $r$ each segment from $e_\alpha$ to $f_\alpha$ by one of the longest paths in (b) gives an open filling of $L$ in $\omega'$ with $|r|+\sum_\alpha(\ell_\alpha-q_\alpha)$ sites.

*Upper bound.* Let $r'$ be an open filling of $L$ in $\omega'$. If $r'$ visits $U_\alpha$, consider a maximal block of a path of $r'$ in $U_\alpha$. The path does not start or end in $U_\alpha$, so the block is preceded and followed by sites that are open in $\omega'$, lie outside $U_\alpha$ and have a neighbour in $U_\alpha$; by (1) these are $e_\alpha$ and $f_\alpha$, one before and one after the block. As the paths of $r'$ are disjoint and self-avoiding, there is exactly one such block. So $r'$ contains a path from $e_\alpha$ to $f_\alpha$ whose other sites are its sites in $U_\alpha$; their number is $x_\alpha\le\ell_\alpha$. Let $\mathcal D$ be the set of the $\alpha$ for which $r'$ visits $U_\alpha$. Replace these paths by the segments $e_\alpha\sigma_\alpha f_\alpha$ of $r$. By (2) the sites of $\sigma_\alpha$ are not used by $r'$, and they are different for different $\alpha$. So the result $r''$ is a filling of $L$, and by (4) it is open in $\omega$. Hence
$$|r'|=|r''|+\sum_{\alpha\in\mathcal D}(x_\alpha-q_\alpha)\le|r|+\sum_{\alpha\in\mathcal D}(\ell_\alpha-q_\alpha)\le|r|+\sum_{\alpha}(\ell_\alpha-q_\alpha),$$
where the last inequality is strict if $\mathcal D$ is not the set of all places, because $\ell_\alpha-q_\alpha\ge1$. If equality holds everywhere, then all places are in $\mathcal D$, $x_\alpha=\ell_\alpha$, and $|r''|=|r|$, so $r''=r$ by uniqueness. Then $r'$ is $r$ with each segment replaced by one of the longest paths in (b). $\square$

*Remark.* The case $j=i+1$ ($q_\alpha=0$, the edge $e_\alpha f_\alpha$ stays available after the surgery) is included.

## 5. Statement K2

By a translation and a symmetry of $\mathbb Z^2$ let $y=0$ and $\xi=(a,b)$ with $a\ge b\ge0$, so $\rho^2=a^2+b^2$ and $a\ge\rho/\sqrt2$. Let $D=\{z\in\mathbb Z^2:|z-\xi|<\rho\}$; it contains no site of $s$, and
$$z\in D\iff|z|^2<2\langle z,\xi\rangle .\tag{5.1}$$

**(i) Deep sites.** *If $|z-\xi|<\rho-1$, then all neighbours of $z$ are in $D$, so $z$ has no neighbour in $s$. From such a $z$ there is a path to $\xi$ all of whose sites have this property:* move towards $\xi$ in a coordinate in which the present site differs from $\xi$; this decreases the distance. The site $(2,0)$ is deep: $|(2,0)-\xi|^2=\rho^2-4a+4<(\rho-1)^2$, since $4a\ge2\sqrt2\rho>2\rho+3$. If $b\ge a-1$, then $(0,2)$ is deep in the same way, since $4b\ge2\sqrt2\rho-4>2\rho+3$ for $\rho\ge9$.

**(ii) The case $a\ge b+2$.** Let $c=(1,0)$. By (5.1) $c\in D$, and its neighbours $(2,0)$, $(1,1)$, $(1,-1)$ are in $D$: $4<4a$, $2<2(a+b)$, $2<2(a-b)$. So the only neighbour of $c$ in $s$ is $y$. The path from $c$ to $(2,0)$ and on to $\xi$ by (i) has the required properties for both signs.

**(iii) The case $a-b\in\{0,1\}$.** Then $b\ge2$, and $(1,0),(0,1)\in D$ are not in $s$. As $y$ is not an end of $s$, its neighbours in $s$ are $(-1,0)$ and $(0,-1)$. Let $(0,-1)=s_{m+\epsilon}$, $(-1,0)=s_{m-\epsilon}$, $\epsilon=\pm1$.

*Sign $\epsilon$:* let $c=(1,0)$. By (5.1) $(2,0),(1,1)\in D$. The fourth neighbour of $c$ is $(1,-1)$. If it is in $s$, then it is not an end of $s$, so $s$ contains two of its neighbours next to it. The neighbours $(1,0)$ and $(2,-1)$ are in $D$: $5<2(2a-b)$, as $2a-b\ge a$. So $(1,-1)$ is next to $(0,-1)=s_{m+\epsilon}$ in $s$, and it is not $y$; hence $(1,-1)=s_{m+2\epsilon}$. So the neighbours of $c$ in $s$ are among $y$ and $s_{m+2\epsilon}$. Continue with $(2,0)$ and (i).

*Sign $-\epsilon$:* let $c=(0,1)$. Now $(1,1)$ and $(0,2)$ are in $D$, and the fourth neighbour is $(-1,1)$. If it is in $s$, it is not an end, and its neighbours $(0,1)$ and $(-1,2)$ are in $D$: $5<2(2b-a)$, as $2b-a\ge b-1$ and $b\ge5$. So it is next to $(-1,0)=s_{m-\epsilon}$, and $(-1,1)=s_{m-2\epsilon}$. Continue with $(0,2)$ and (i).

All sites of these paths have distance less than $\rho$ from $\xi$. We used that no end of $s$ has distance less than $2$ from $y$, and $\rho\ge9$. $\square$

## 6. Statement K3

Let $M$ be odd, $b=\{|x|_\infty\le\frac{M-1}2\}$, $b^*=\{|x|_\infty\le h^*\}$ with $h^*=\frac{9M-1}2\ge4M$. We prove more: a place whose sets $U$, neighbours of $U$, and segment $\tau_i,\dots,\tau_j$ all lie in $b^*$, on an event that depends only on the configuration in $b^*$.

### 6.1 The event

Given $\pi$, choose $J$ with $(1-c_1)^J\le\frac\pi3$, then $\eta=\frac12\,4^{-J}$, $k$ with $(1-c_1)^{k+1}\le\frac\pi3$, and $\theta=\frac{\eta^2}{10}$. Consider:

- (E1) for some $j\in\{1,\dots,J\}$ the annulus $\mathcal A(N_j,3N_j)$, $N_j=\lfloor4^{-j}M\rfloor$, is not crossed by an open path;
- (E2) $\mathcal A(2M,4M)$ does not contain $k+1$ disjoint open crossings;
- (E3) $X\le\theta M^2$, where $X$ is the number of the $x\in b^*$ from which an open path in $b^*$ leads to a site at $|\cdot|_\infty$-distance at least $M$ from $x$.

For large $M$ each of them fails with probability at most $\frac\pi3$: for (E1) the annuli are disjoint ($3N_{j+1}\le N_j$ for large $M$), so Lemma 2.2 (a) and independence apply; (E2) is Lemma 2.2 (b); for (E3), $\mathbb EX\le81M^2(1-c_1)^{\log_4(M/3)}$, and Markov's inequality applies. So the event has probability at least $1-\pi$. From now on it occurs, $M$ is large depending on $\eta,k$, and $s$ is a path that starts and ends outside $b^*$, visits $b$ and is open in $b^*$. The rest is deterministic.

**(6.1)** *$s$ has no site with $|x|_\infty\le\eta M$.* Otherwise a part of $s$ inside $b^*$ would cross all annuli in (E1); note $\eta M\le N_j$.

**(6.2)** *At most $k$ maximal blocks of $s$ in $b^*$ visit $\{|x|_\infty\le2M\}$, and each of them has at most $\theta M^2$ sites.* Such a block $S$ starts and ends at sites with $|x|_\infty=h^*\ge4M$, since $s$ starts and ends outside $b^*$. So it contains an open crossing of $\mathcal A(2M,4M)$, and different blocks are disjoint; use (E2). The block contains sites with $|x|_\infty\le2M$ and with $|x|_\infty\ge4M$, so for every site of $S$ one of these has distance at least $M$ from it, and it is joined to it inside $S$. Hence $|S|\le X$.

### 6.2 Many touching points

Let $G$ be the nearest-neighbour component of $0$ in $\{x:|x|_\infty\le M,\ \operatorname{dist}(x,s)\ge100\}$ (Euclidean distance; $0$ belongs to this set by (6.1)). Let $\partial G$ be the set of the $x\in G$ that have a neighbour $x'$ with $|x'|_\infty\le M$ and $\operatorname{dist}(x',s)<100$. For $x\in\partial G$, $100\le\operatorname{dist}(x,s)<101$; let $\nu(x)$ be a site of $s$ nearest to $x$. Then $|\nu(x)|_\infty\le M+101\le2M$.

**(6.3)** *$\nu(\partial G)$ has at least $\eta M/404$ elements.* We find at least $\eta M/2$ elements of $\partial G$ on which a function $\varphi$, which is 1-Lipschitz for $|\cdot|$, has different integer values. This is enough: if $\nu(x)=\nu(\tilde x)$, then $|\varphi(x)-\varphi(\tilde x)|<202$.

*Case A: $G$ contains a site with $|x|_\infty=M$.* Let $\varphi(x)=|x|_\infty$ and $\frac M2\le t\le M$. $G$ is connected and contains $0$, so it meets $S_t$. Also $s$ meets $S_t$, because it visits $b$ and leaves $b^*$. Go along the cycle $S_t$ from a site of $G$ to a site of $s$, and let $x'$ be the first site outside $G$ and $x\in G$ the site before it. As $|x'|_\infty\le M$ and $x'\notin G$, $\operatorname{dist}(x',s)<100$. So $x\in\partial G$ and $\varphi(x)=t$.

*Case B: $G\subset\{|x|_\infty<M\}$.* Let $\varphi(x)=x_2$, and let $t$ be an integer with $|t|\le\eta M/2$. By (6.1) the segment from $0$ to $(0,t)$ has distance at least $\eta M/2\ge100$ from $s$, so $(0,t)\in G$. Go from $(0,t)$ to the right up to the last site $x$ before the first site $x'\notin G$; $|x'|_\infty\le M$. So again $\operatorname{dist}(x',s)<100$, $x\in\partial G$, $\varphi(x)=t$. $\square$

By (6.2) and (6.3) one block $S$ of $s$ in $b^*$ contains at least $\eta M/(404k)$ elements of $\nu(\partial G)$. For large $M$ this is more than the number of sites in a disc of radius $1000$. So there are $x_1,x_2\in\partial G$ with
$$y=\nu(x_1)=s_m\in S,\qquad y'=\nu(x_2)=s_{m'}\in S,\qquad|y-y'|\ge1000,\qquad m<m' .$$
Then $m'-m\ge1000$, the sites $s_m,\dots,s_{m'}$ belong to $S\subset b^*$, and $m'-m\le\theta M^2$.

### 6.3 A closed curve in the free region

Let $A_v=20v+\{0,\dots,19\}^2$, $v\in\mathbb Z^2$, and let $\mathcal G$ be the set of all $v$ for which $A_v$ meets $G$. $\mathcal G$ is connected, because $G$ is. Every site of $W=\bigcup_{v\in\mathcal G}A_v$ has distance at least $100-19\sqrt2>73$ from $s$. Let $\mathcal T$ be a spanning tree of $\mathcal G$ (nearest-neighbour edges). For $v\in\mathcal G$ let $C_v$ be the cycle through the four points $20v+(5,5),\ 20v+(15,5),\ 20v+(15,15),\ 20v+(5,15)$. We add the vertices of $\mathcal G$ one by one in an order in which each new $v'$ is joined by an edge of $\mathcal T$ to exactly one earlier $v$. At each step remove the edge of $C_v$ that faces $v'$ and the edge of $C_{v'}$ that faces $v$, and add the two edges of length $10$ that join their ends. The first of these edges is still present, since every edge of $C_v$ faces only one neighbour. Two disjoint cycles become one cycle. At the end we have one cycle through all $4|\mathcal G|$ points; its edges are segments of length $10$ in $W$ between points of the lattice $(5,5)+10\mathbb Z^2$. We call them *long edges*. Let $Z$ be the corresponding closed lattice path. Then:

- (Z1) $Z\subset W$ and $|Z|=40|\mathcal G|\ge\frac1{10}|G|\ge0.3\,\eta^2M^2$ for large $M$, since $G$ contains all $x$ with $|x|_\infty\le\eta M-100$ by (6.1);
- (Z2) two neighbouring sites of $Z$ are consecutive on $Z$. (All sites of $Z$ lie on lines $x_1\in5+10\mathbb Z$ or $x_2\in5+10\mathbb Z$. Two neighbouring sites of this kind lie on one segment between neighbouring points of $(5,5)+10\mathbb Z^2$, and at least one of them is an inner site of it; so this segment is a long edge of $Z$.)

### 6.4 The set $U_0$

$x_1\in\partial G$ has $\operatorname{dist}(x_1,s)=\rho_1\in[100,101)$, and no end of $s$ is within distance $3$ of $y$. By K2 with $\xi=x_1$ and the sign $+$ there are a neighbour $c_1$ of $y$ and a path from $c_1$ to $x_1$ inside $\{|z-x_1|<\rho_1\}$, such that the neighbours of $c_1$ in $s$ are among $s_m,s_{m+2}$ and the other sites have no neighbour in $s$. We continue it inside the square $A_v$ that contains $x_1$ to one of the four points of $C_v$. All sites of the longer path lie within distance $101$ of $x_1$; those in $W$ have no neighbour in $s$. As $c_1$ is next to $s$, it is far from $Z$. Let $g_1$ be the first site on this path that has a neighbour in $Z$, and let $\gamma_1$ be a self-avoiding path from $c_1$ to $g_1$ that uses only sites of the path up to $g_1$. Then $\gamma_1\cap Z=\emptyset$ (a site of this path in $Z$ is not $c_1$, so the site before it would have a neighbour in $Z$), and $g_1$ is the only site of $\gamma_1$ with a neighbour in $Z$. In the same way, with the sign $-$, we get $c_2$ next to $y'$, whose neighbours in $s$ are among $s_{m'},s_{m'-2}$, and $\gamma_2$ from $c_2$ to $g_2$, within distance $101$ of $x_2$. As $|x_1-x_2|\ge1000-202$, $\gamma_1$ and $\gamma_2$ are far from each other. Let
$$U_0=\gamma_1\cup Z\cup\gamma_2 .$$
$U_0$ contains no site of $s$. The only sites of $s$ with a neighbour in $U_0$ are $s_m$, $s_{m'}$ and possibly $s_{m+2}$, $s_{m'-2}$, and $m<m+2,\ m'-2<m'$.

*There is a path from $y$ to $y'$ with at least $\frac12|Z|$ sites in $U_0$ and no others besides $y,y'$:* go through $\gamma_1$, enter $Z$ next to $g_1$, follow the longer arc of $Z$ to a neighbour of $g_2$, and go back through $\gamma_2$. And $\frac12|Z|\ge0.15\,\eta^2M^2>\theta M^2\ge m'-m$.

### 6.5 Two longest paths

Let $\pi_0$ be a longest path from $y$ to $y'$ whose other sites are in $U_0$. Call a long edge of $Z$ *near* if one of its ends has distance at most $140$ from $x_1$ or $x_2$; the number of near long edges is bounded by an absolute constant. As $|\gamma_1\cup\gamma_2|$ is also bounded, for large $M$ the path $\pi_0$ visits a site of $Z$ that lies on a long edge $e$ which is not near. The sites of $e$ have distance more than $101+2$ from $x_1$ and $x_2$ and are far from $s$, so each of them has exactly two neighbours in $U_0\cup\{y,y'\}$, both on $Z$ by (Z2). Hence $\pi_0$ runs through the whole edge $e$.

Let $e$ be horizontal (the other case is the same), with the sites $e_0,\dots,e_{10}$, and let $\Gamma=\{e_5+(i,j):|i|,|j|\le1\}$. The six new sites $e_5+(i,\pm1)$ have distance at least $72$ from $s$, and in $U_0$ they have no neighbours except $e_4,e_5,e_6$, because the sites $e_5+(\pm2,\pm1)$ and $e_5+(i,\pm2)$ are not on the lines in (Z2). Let $U=U_0\cup\Gamma$. The only edges of $U$ between $\Gamma$ and its complement are $e_3e_4$ and $e_6e_7$.

Let $\pi_1$ be a longest path from $y$ to $y'$ whose other sites are in $U$. If we replace $e_4,e_5,e_6$ in $\pi_0$ by
$$e_4,\ e_4+(0,1),\ e_5+(0,1),\ e_5,\ e_5-(0,1),\ e_6-(0,1),\ e_6,$$
we get a path with $4$ more sites. So $\pi_1$ is longer than $\pi_0$ and visits one of the new sites. As its ends are not in $\Gamma$, the part of $\pi_1$ in $\Gamma$ is one path from $e_4$ to $e_6$ (or back) that contains a new site. Its mirror image in the line through $e$ is a different path in $\Gamma$ with the same ends and the same number of sites. So there are at least two longest paths. They have at least $\frac12|Z|\ge m'-m$ sites in $U$.

### 6.6 Conclusion

Let $Q\supset b^*$ be a square that contains no end of $s$ and in which $s$ is open, and let $r$ be the set of the maximal blocks of $s$ in $Q$. The sites $s_m,\dots,s_{m'}$ lie in one block $\tau$. With $\tau_i=s_m$ and $\tau_j=s_{m'}$ and the set $U$: $U\cap V(r)=\emptyset$; (a) holds by 6.4, since $s_{m+2}$ and $s_{m'-2}$ are inner sites of the segment and the new sites have no neighbour in $s$; (b) holds by 6.5, since $j-i=m'-m$. $U$ and its neighbours lie in $\{|x|_\infty\le M+200\}\subset b^*$. So this is a place in $b^*$. $\square$

## 7. A fixed link set: many places and a unique longest filling are unlikely

Let $M$ be odd, $b_u=Mu+\{0,\dots,M-1\}^2$ and $b_u^*=\bigcup_{|w-u|_\infty\le4}b_w$, $u\in\mathbb Z^2$. For $u$ in one class modulo $9$ the squares $b^*_u$ are disjoint. We say that a place *lies in* $b_u^*$ if $U$, its neighbours and the segment $\tau_i,\dots,\tau_j$ lie in $b_u^*$. Let $Q$ be a square, $L$ a link set in $Q$, $\kappa\in\{0,\dots,8\}^2$ and $m\ge1$. Let $E(Q,L,\kappa,m)$ be the event that $L$ has a unique longest open filling $r$ in $Q$, and that for at least $m$ indices $u\equiv\kappa\pmod9$ with $b^*_u\subset Q$ there is a place of $r$ in $b_u^*$. This event depends only on the open and closed sites in $Q$.

**Lemma 7.1.** *There is $c_M>0$, depending only on $M$, with $\mathbb P(E(Q,L,\kappa,m))\le e^{1-c_Mm}$ for all $Q,L,\kappa,m$.*

*Proof.* Let $\omega\in E=E(Q,L,\kappa,m)$ (configurations in $Q$). Choose by a fixed rule $m$ of the indices $u$ and one place in each $b_u^*$. For a set $S$ of $k$ of these indices let $\omega_S$ be the configuration after the surgeries at the places in $S$. It differs from $\omega$ only in $\bigcup_{u\in S}b_u^*$. By K1 the longest open fillings of $L$ in $\omega_S$ are obtained from $r$ by independent choices at the places in $S$, with at least two choices at each of them. So all of them agree outside $\bigcup_Sb_u^*$, and for each $u\in S$ two of them have different edges in $b_u^*$. Therefore $\omega_S$ (with $L$ and $\kappa$) determines $S$, and then $\omega$ up to its restriction to $\bigcup_Sb_u^*$, that is, up to $2^{81M^2k}$ possibilities. Let $\Lambda=\max(\frac{p_c}{1-p_c},\frac{1-p_c}{p_c})$, so $\mathbb P(\omega)\le\Lambda^{81M^2k}\mathbb P(\omega_S)$. Then
$$\binom mk\mathbb P(E)=\sum_{\omega\in E}\sum_{|S|=k}\mathbb P(\omega)\le\Lambda^{81M^2k}\sum_{\omega\in E}\sum_{|S|=k}\mathbb P(\omega_S)\le(2\Lambda)^{81M^2k}\sum_{\omega'}\mathbb P(\omega')=B^k,\qquad B=(2\Lambda)^{81M^2}.$$
As $\binom mk\ge(m/k)^k$, the choice $k=\lfloor m/(eB)\rfloor$ gives $\mathbb P(E)\le e^{-k}\le e^{1-m/(eB)}$ (for $k=0$ this is trivial). $\square$

## 8. Statement I

**8.1 Parameters.** Normalise the largest value to $1$. Choose, in this order: $\pi>0$ with $32\,\pi^{1/810}\le\frac14$; an odd $M$ as in Section 6 for this $\pi$; $c_M$ from Lemma 7.1; an integer $K'\ge400$ with
$$\frac{2.5}{K'}\log\bigl(64e\,(K'M)^6\bigr)\le\frac{c_M}{324M^2};\tag{8.1}$$
$K=K'M$; $\varepsilon=\delta'=\frac1{20M^2K'^2}$; and finally $\delta$ small. Let $n$ be large.

**8.2 Many changeable squares give many maximal paths.** Let $s\in\Pi_n$ and let $(Q_v)$ be a partition of $\mathbb Z^2$ into squares of side $K$. For a square $Q_v$ visited by $s$ let $r_v$ be the set of the maximal blocks of $s$ in $Q_v$ and $L_v$ the set of the pairs of their ends; so $r_v$ is a filling of $L_v$. Let $\mathcal Q$ be the set of the $v$ such that $s$ is open in $Q_v$, no end of $s$ lies in $Q_v$, and there is an open filling $r'_v\ne r_v$ of $L_v$ in $Q_v$ with $|r'_v|\ge|r_v|$.

*Claim: $N_n\ge2^q$ with $q=\lfloor|\mathcal Q|/(K^2+1)\rfloor$.* For $v\in\mathcal Q$ let $\beta_v$ be the first block of $s$ in $Q_v$ that is replaced in $r'_v$ by a different path (with the same ends), and $t_v$ the index in $s$ of its last site. The $t_v$ are different integers less than $n$. Let $\mathcal Q'$ be the set of the $q$ elements with the smallest $t_v$ and $t^*=\max_{\mathcal Q'}t_v$, so $t^*\le n-(|\mathcal Q|-q)$. For $S\subset\mathcal Q'$ let $s^S$ be the path that arises from $s$ if $r_v$ is replaced by $r'_v$ for all $v\in S$. It is a path from $0$ with $n+g$ sites, $g=\sum_{v\in S}(|r'_v|-|r_v|)\ge0$, and its weight is that of $s$ plus $g$, because all sites that are removed or added have the value $1$. Let $\bar s^S$ consist of its first $n$ sites. We removed $g$ sites of value at most $1$, so the weight of $\bar s^S$ is at least that of $s$, and $\bar s^S\in\Pi_n$.
*Different $S$ give different $\bar s^S$.* Let $S\ne S'$, and let $v$ be the element of the symmetric difference with the smallest $t_v$, say $v\in S'$. Before the block $\beta_v$ the paths $s^S$ and $s^{S'}$ agree: a block in $Q_w$ is treated differently only if $w$ is in the symmetric difference, and then $\beta_w$ does not come before $\beta_v$, so the earlier blocks in $Q_w$ are the same in $r_w$ and $r'_w$. Then one of them follows $\beta_v$ and the other a different path with the same ends. Neither of these two paths is an initial piece of the other, since both visit their last site only once. So $s^S$ and $s^{S'}$ differ at a position not later than the end of $\beta_v$ in $s^S$, that is, at a position at most $t_v+\sum_{w\in S}|r'_w|\le t^*+qK^2\le n-|\mathcal Q|+q(K^2+1)\le n$. $\square$

**8.3 Good squares.** Let $\mathcal B$ be the set of the $u$ for which $s$ visits $b_u$; it is connected, contains $0$, and $k_s:=|\mathcal B|\ge n/M^2$. Call $b_u$ *good* if the event of Section 6.1 occurs for it. This event depends only on $b_u^*$ and has probability at least $1-\pi$. For a connected set of $k$ indices, if more than $k/10$ of them are bad, then at least $k/810$ bad ones lie in one class modulo $9$; these are independent. So by (F3) the probability that there is a connected set $\mathcal B\ni0$ with $k\ge n/M^2$ elements, more than $k/10$ of them bad, is at most
$$\sum_{k\ge n/M^2}16^k\,2^k\,\pi^{k/810}\le\sum_{k\ge n/M^2}4^{-k}\le2\cdot4^{-n/M^2}.\tag{8.2}$$

**8.4 The position of the grid.** For $a\in\{0,\dots,K'-1\}^2$ let $Q_v^a=Ma+Kv+\{0,\dots,K-1\}^2$; each $Q_v^a$ is a union of $K'^2$ squares $b_u$. For fixed $u$, $b_u^*$ is contained in one of the $Q_v^a$ for all but at most $K'^2-(K'-8)^2\le16K'$ of the $a$. A step of $s$ goes from one square $Q^a_v$ to another for at most $K'$ of the $a$. So if $a$ is chosen at random, the mean number of the $u\in\mathcal B$ for which $b_u^*$ is not contained in a $Q_v^a$ is at most $16k_s/K'$, and the mean number of steps between different squares $Q_v^a$ is at most $n/K'$. By Markov's inequality there is $a$ such that the first number is at most $40k_s/K'\le k_s/10$ and the second one at most $2.5\,n/K'$. We fix such an $a=a(s)$ and write $Q_v=Q_v^a$.

Let $\mathcal V$ be the set of the $v$ for which $s$ visits $Q_v$, and $R=1+2.5\,n/K'$. The blocks of $s$ in all squares number at most $R$. So $|\mathcal V|\le R$ and $\sum_{v\in\mathcal V}|L_v|\le R$. $\mathcal V$ is connected and contains the index of the square with $0\in Q_v$.

**8.5 The event.** Suppose that $N_n\le2^{\delta n}$, that every path in $\Pi_n$ has at most $\varepsilon n$ closed sites, and that the event in (8.2) does not occur. Let $s\in\Pi_n$. By 8.2, $|\mathcal Q|\le(\delta n+1)(K^2+1)\le\delta'n$, if $\delta\le\delta'/(4K^2)$ and $n$ is large. Call $v\in\mathcal V$ *fine* if $s$ is open in $Q_v$, no end of $s$ is in $Q_v$, and $v\notin\mathcal Q$. Then $r_v$ is the unique longest open filling of $L_v$ in $Q_v$. At most $\varepsilon n+2+\delta'n$ elements of $\mathcal V$ are not fine, and each square contains $K'^2$ squares $b_u$. So the number of the $u\in\mathcal B$ such that $b_u$ is good and $b_u^*\subset Q_v$ for a fine $v$ is at least
$$k_s-\frac{k_s}{10}-\frac{k_s}{10}-(\varepsilon n+\delta'n+2)K'^2\ge\frac{k_s}2\ge\frac n{2M^2},$$
since $(\varepsilon+\delta')K'^2n=\frac n{10M^2}\le\frac{k_s}{10}$. For each such $u$, $s$ starts and ends outside $b_u^*$, visits $b_u$ and is open in $Q_v\supset b_u^*$. By K3, $r_v$ has a place in $b_u^*$. One class $\kappa$ modulo $9$ contains at least $\frac n{162M^2}$ of these $u$. Let $m_v$ be the number of the $u$ in this class with $b_u^*\subset Q_v$ if $v$ is fine, and $m_v=0$ otherwise. So
$$\sum_{v\in\mathcal V}m_v\ge\frac n{162M^2},\qquad E(Q_v,L_v,\kappa,m_v)\ \text{occurs for all }v\in\mathcal V\text{ with }m_v\ge1 .\tag{8.3}$$

**8.6 Union bound.** We count the possible data $(a,\kappa,\mathcal V,(L_v),(m_v))$. There are $K'^2$ values of $a$ and $81$ of $\kappa$; at most $\sum_{j\le R}16^j\le2\cdot16^R$ sets $\mathcal V$; at most $2^R$ sequences $(|L_v|)_{v\in\mathcal V}$ of positive integers with sum at most $R$, and then at most $(K^4)^{\sum|L_v|}\le K^{4R}$ choices of the link sets; and at most $(K'^2+1)^R\le(2K^2)^R$ sequences $(m_v)$ with $0\le m_v\le K'^2$. So there are at most $162K'^2(64K^6)^R$ data. For fixed data with $\sum m_v\ge n/(162M^2)$ the events in (8.3) concern disjoint squares, so they are independent, and by Lemma 7.1 they occur together with probability at most $e^{R-c_Mn/(162M^2)}$. Hence (8.3) has probability at most
$$162K'^2\,\bigl(64e\,K^6\bigr)^{R}\,e^{-c_Mn/(162M^2)}\le C(K',M)\,e^{-c_Mn/(324M^2)}$$
by (8.1), as $R=1+2.5\,n/K'$. Together with I1 and (8.2) we get $\mathbb P(N_n\le2^{\delta n})\le e^{-c'n}+2\cdot4^{-n/M^2}+C(K',M)e^{-c_Mn/(324M^2)}\le e^{-\delta n}$ for large $n$, if $\delta$ is small enough. $\square$

## 9. Statement J

Let $q$ be the probability of the largest value. If $q=1$, the law is constant and $N_n$ is the number of all self-avoiding paths with $n$ sites from $0$, so $N_n\ge2^{n-1}$. If $0<q<1$ and $q\ne p_c$, Theorem 1 on the sheet N210 (parts (a) and (b) for $q<p_c$ and $q>p_c$) gives $\delta>0$ with $\mathbb P(N_n\le2^{\delta n})\le e^{-\delta n}$ for large $n$. If $q=p_c$, this is Statement I. $\square$

## 10. Remarks and tests of the statements

1. *Wording of K3.* "Have a place in $b^*$" has to mean that $U$, the neighbours of $U$ and the segment $\tau_i,\dots,\tau_j$ lie in $b^*$; otherwise K1 could not be applied to places in disjoint squares $b^*$. Section 6 proves this. For Statement I one also needs that the event in K3 depends only on $b^*$ (independence of distant squares in (8.2)); the event of Section 6.1 has this property.
2. *Condition (a).* It allows the inner sites $\tau_{i+1},\dots,\tau_{j-1}$ to have neighbours in $U$. This is needed: the sites $s_{m+2}$ and $s_{m'-2}$ of K2 may be next to $U$. They are inner sites because $m'-m\ge1000$. For $m'=m+1$ the signs in K2 would not help.
3. *Where $p=p_c$ is used.* In I1, because long crossings by open paths have probability bounded below, and in K3. The events (E1)–(E3) are decreasing in the set of open sites, so the proof of K3 works for all $p\le p_c$. For $p>p_c$ it does not: $s$ may contain a positive proportion of the sites of $b^*$, so (E3) can fail, and the free region need not contain a path longer than the segment of $s$ that is to be replaced.
4. *Why the union bound works.* For one square the number of link sets is $K^{O(|L|)}$, and nothing excludes a square in which $s$ has many short blocks. Only the sum over all squares is controlled, by the choice of the grid: $O(n/K')$ blocks against $c\,n/M^2$ places, where $M$ does not depend on $K'$.
5. *Uniqueness in K1 cannot be dropped.* If $\omega$ has a second longest filling that contains the same segments $\tau_i,\dots,\tau_j$ at all places and no site that is closed by the surgeries, then its modifications are longest fillings in $\omega'$ too.
6. *Trivial cases.* For $q=1$ the statement J is trivial, for $q=0$ there is no such law.

## 11. Numerical checks (evidence only)

Own programs in `code_blind_A4/`: `check_K1.py`, `check_K2.py`, `check_place.py` with outputs `.txt`.

- K1: 4000 surgeries in a $9\times7$ rectangle with one or two pairs, 582 of them at two or three places at once. All open fillings before and after the surgery were enumerated. The set of the longest ones was always the predicted one. (Here the sets of different places were only required to be disjoint, not to lie in disjoint squares; the proof in Section 4 needs no more.)
- K2: the explicit paths of Section 5 on 2652 positions near contours of random trees and 1802 near combs of thin fingers, with $\rho\ge9$; 365 of them in the case $a-b\le1$. No failure.
- Sections 6.2–6.5: the set $U$ was built at its true scale (distance $100$, squares of side $20$) for ten pairs of touching points near five different paths with 32 000 or 80 000 sites. In all cases $U$ is disjoint from $s$, (a) holds, all paths through $U$ were enumerated, and there are exactly two longest ones. The inequality $\frac12|Z|\ge m'-m$, which needs $p=p_c$ and large $M$, was not tested.

## 12. Literature (searched at 13:11 PT, after the proofs were complete)

arXiv queries: maximal paths and last-passage percolation; self-avoiding and last passage; self-avoiding and critical percolation; greedy lattice paths; open self-avoiding paths in percolation; longest self-avoiding path and percolation; number of optimal paths. The closest works are those named on the sheet (Duminil-Copin, Kesten, Nazarov, Peres, Sidoravicius 2020 for directed paths; Nakajima 2017; Zhang 2019). None of them treats maximal self-avoiding paths of fixed length at $p_c$. **Statement I is new as far as I can tell.** The ingredients are standard: crossing estimates at $p_c$, the BK inequality, and one-to-many maps in the style of van den Berg–Kesten and of the source. That a rectangle is crossed at $p_c$ with a number of closed sites that has an exponential tail is a standard use of the BK inequality. I did not find K1–K3 in the literature; the searches were short.

## 13. Disclosure

- Level 1: `blind_hints_A4.md` was not opened. Imported from the project: only Theorem 1 of the sheet N210, and only in Statement J.
- At 13:09 PT, after the proofs were written, I noticed in `code_blind_A4/` seven files that are not mine: `REPORT.md`, `surgery_test.cpp`, `surgery_test.out`, `geometry_test.py`, `geometry_test.out`, `critical_places.py`, `critical_places.out` (dated 12:46–13:03 PT). I saw their names and dates in a listing of the folder and opened none of them. Nothing in this report depends on them.
