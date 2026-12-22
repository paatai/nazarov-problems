Curated by Paata Ivanisvili

# N013, second supplement: hints for the blind reconstruction of Statement A₃ (use only if stuck, one after the other)

1. (c) ⟹ (a): see `blind_hints_A.md`. For (b₃) ⟹ (c) let $\mu$ be a singular probability measure without atoms, $V=(I-2(\cdot,1)1)U$, and let $\nu$ be the spectral measure of $V$ and the vector $1$. If $\operatorname{rank}(TV-VT)\le1$, what is the largest possible rank of $TU-UT$?
2. Let $\Phi:L^2(\nu)\to L^2(\mu)$ be the unitary operator with $\Phi1=1$ that intertwines the multiplication by $e^{iw}$ and $V$. For $u\in C^2$ one has $\Phi^*u=\int u\,d\mu-i\int(u(x)-u(w))\cot\frac{x-w}2d\mu(x)$. The Herglotz functions of $\mu$ and $\nu$ satisfy $G_\mu G_\nu=1$.
3. Use $T$ with the kernel $\frac{i\beta(z)\alpha(w)}{1-e^{i(z-w)}}$ on $L^2(\nu)$, $\alpha,\beta\ge0$ with disjoint supports. Show that $-\operatorname{Im}(D_N(X)1,1)$ is, up to $O(1/N)$, $\frac2N\iint\beta(z)\alpha(w)(|P_N|^2+|P_{N+1}|^2)d\nu d\nu$, where $4P_N$ is the kernel of $U^N$ on $L^2(\nu)$ up to a unimodular factor.
4. Lower bound for $P_N$: compute the Hilbert–Schmidt norm of the commutator of $U^N$ with $\varphi(V)$, $\varphi$ smooth, once in $L^2(\nu)$ and once in $L^2(\mu)$.
5. If (c) fails, there are many arcs $J$ of length $s\approx1/N$ with two separated parts of comparable measure. Near $J$ the measure $\nu$ has very little mass; so operators that live near such arcs tend strongly to zero as $s\to0$, and infinitely many of them can be added.
