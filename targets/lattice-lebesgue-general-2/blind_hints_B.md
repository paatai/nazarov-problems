Curated by Paata Ivanisvili

# Second-level hints for `constructor_B.md` (statements of key lemmas, no proofs)

To be opened only if the reconstruction from `blind_statements_B.md` alone fails. Record which hints were used.

**H1 (cosets).** For an integer matrix $A$ with $\det A\ne0$, $x_0\in\mathbb Z^n$ and finite $R\subset\mathbb Z^n$: $\lVert\{m\in\mathbb Z^n:x_0+Am\in R\}\rVert\le\lVert R\rVert$.

**H2 (B1: the same set at a smaller scale).** For an integer $H\ge1$: $\{m:x_0+Hm\in NW+b\}=\mathbb Z^n\cap(\frac NHW+\frac{b-x_0}H)$. For general $T$ take the integer matrix $A$ next to $HT^{-1}$; the set becomes $\mathbb Z^n\cap(\lambda(I+F)^{-1}TW+A^{-1}(b-x_0))$ with $\lambda=N/H$ and $\lVert F\rVert\le C/H$. The translations $A^{-1}(b-x_0)$, $x_0\in\mathbb Z^n$, form a net of mesh $C/H$. For $b''$ outside of a set of measure at most $C\lambda^nH^{-\gamma}$ no point $\frac{m-b''}\lambda$ is $\frac CH$-close to $\partial(TW)$, and then the set does not change if $A^{-1}(b-x_0)$ is replaced by $b''$.

**H3 (B2, B3).** Fibre inequality from both sides: if at most $b_*$ of the $M$ nonempty fibres have fewer than $m$ points, then $\lVert R\rVert\ge C_0^2\ln m\ln\frac M{b_*+3}$. For typical translates the number of fibres over a set $J$ is about $N\lvert J\rvert$.

**H4 (B5: a lattice of almost periods).** With $\lambda=N^\beta$, $\beta$ small, there are $w_i\in\mathbb Z^n$ with $\lvert w_i-\frac N\lambda e_i\rvert\le CN^{1/2}$ and $\Theta w_i=O(N^{-3\beta})$ mod $\mathbb Z^d$, and $a\in\mathbb Z^n$ next to $b$ with $\Theta a+\sigma_0$ next to a given $\sigma_*$. On the class $a+\sum\mathbb Zw_i$ the set $R$ is $\mathbb Z^n\cap\lambda\,\mathcal U^{\sigma_*}$ up to $C\lambda^{n-\gamma/2}$ points, for almost every $\sigma_*$.
