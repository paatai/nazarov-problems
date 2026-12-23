Curated by Paata Ivanisvili

# N029, question (b), the endpoint $p_0=\frac n{n-2}$ for balls: what is proved, and the obstruction for $n\ge4$

Role: constructor A, 22 December 2026. This is a note for later work. Everything under "Heuristics" is unproved.

**Proved** (constructor's claims; audits: see `AUDIT.md`). $n=3$: the order is exactly $\lambda$ for all $f$ (`constructor_A6.md`, not yet audited). $n\ge3$: the order is exactly $\lambda$ on radial non-increasing functions (`constructor_A5.md`, audited). **Open:** $n\ge4$, all $f$: between $\lambda^2$ and $\lambda$.

**Notation** of `constructor_A6.md`: $q=p_0-1=\frac2{n-2}$, $g=M_\lambda f-f$, flux $a(y,s)=s^{n-2}A_sf(y)$, $G=\int gF^q$. Goal: $\int f^{p_0}\le\frac C\lambda G$.

**What seems to carry over to all $n\ge3$** (not written out): additivity of the fluxes at a point, $\sum_ia_i|x-y_i|^{2-n}\le CF(x)$ for all poles $y_i$ that are still alive at $x$ (Lemma B); growth of the flux (Lemma C); the packing argument for late payers.

## Where the proof for $n=3$ stops

1. *Small poles.* A pole with flux $a_i$ is charged to $g(x)$ with the weight $a_i^q|x-y_i|^{-2}=\alpha_i(x)^q$, $\alpha_i=a_i|x-y_i|^{2-n}$. Additivity bounds $\sum\alpha_i$ by $CF$, for every ratio $2^j$ of the two scales. For $q>1$ this and the growth $\alpha_i\le C2^{-j\beta}F$ give $\sum_j\sum_i\alpha_i^q\le\frac C\beta F^q$. For $q=1$ ($n=4$) the sum over $j$ diverges. For $q<1$ ($n\ge5$) already $\sum_i\alpha_i^q$ is not controlled: $N$ poles with $\alpha_i=F/N$ give $N^{1-q}F^q$. So pointwise charging is too expensive; a small pole must not pay for itself after it has become a part of a larger one.
2. *Slow decay.* Lemma A (most of $\|f\|^{p_0}$ is seen at scales where the averages drop by a fixed factor) uses $p_0>2$. For $p_0\le2$, functions whose averages change by a small factor at each of many scales are not covered.

## Heuristics: why $\lambda$ should be the order for all $n$

*Tree model.* Fluxes add up when poles merge, new mass increases a flux, $g$ destroys it. Let $\Phi(a)=a^{p_0}/p_0$. As $\Phi$ is superadditive and all fluxes vanish at infinity, $\int a^qd\mu_+\le\int a^qd\mu_-\le CG$, where $\mu_\pm$ is the created and the destroyed mass. Along a chain either the flux grows at least at the rate $c\lambda$ per scale or $g$ pays, so $\lambda\int f^{p_0}\le C\int a^qd\mu_++CG\le C'G$.

*A possible proof by generations.* Let $K$ be a large constant and $N_k$ the number of structures at which the flux passes the level $K^k$. If one can prove the mass balance
$$N_kK^k\le C\,N_{k+1}K^{k+1}+C\,(\text{mass destroyed at flux level }K^k)\qquad\text{with }C\text{ independent of }K,$$
then multiplication by $K^{kq}$ and summation give $\sum_kN_kK^{kp_0}\le CK^{-q}\sum_kN_kK^{kp_0}+C_KG$, so $\sum_kN_kK^{kp_0}\le C_KG$ for *every* $q>0$. Each structure stays at one level for at most $C_K/\lambda$ scales. This would give the order $\lambda$ for all $n$.
*What is missing:* (i) a definition of the structures for which the destroyed masses at different levels do not use the same part of $g$ (a point $x$ near a high peak can lie in structures of many levels; the packing argument of `constructor_A6.md`, §5, handles this only if the flux of the pole is comparable with the total flux at its scale); (ii) a replacement of Lemma A for $p_0\le2$, which counts mass, not drops by a fixed factor.

*No sign of a smaller order.* We found no example with a gain $o(\lambda)$. Lattices of poles on $N$ scales, each with a small part $\frac1N$ of the flux, are the natural candidates for $n\ge5$; there the fluctuations of the sum over the scales make $g$ larger than the charging argument sees, and the inequality survives.

*Added on 22 December 2026, 09:39 PT:* `constructor_A6.md` passed the hostile audit and the blind reconstruction (`AUDIT.md`, Part 6); so the case n = 3 is settled. The text on n ≥ 4 is unchanged, and everything under "Heuristics" is still unproved.

*Added on 22 December 2026, 11:27 PT:* the case n ≥ 4 is settled, too: `constructor_A7.md` passed the hostile audit and the blind reconstruction (`AUDIT.md`, Part 7). Its chains are a definition of the "structures" asked for above. The statement "Open: n ≥ 4" of this note is no longer true.
