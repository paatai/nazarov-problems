Curated by Paata Ivanisvili

# N013, supplement E: statement for a blind reconstruction (self-contained)

**Notation.** $\mathbb T=\mathbb R/2\pi\mathbb Z$. For a finite Borel measure $\mu$ on $\mathbb T$ let $U$ be the multiplication by $e^{ix}$ on $L^2(\mu)$, and for a bounded operator $X$ on $L^2(\mu)$ let
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n,\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$

**Known (may be quoted; it is the subject of another file).** (Lemma C) Let $D_N(X)\to Y$ in the weak operator topology and let $\Theta\in C_c^\infty(\mathbb R\setminus\{0\})$ be odd. For small $r>0$ let $\Theta(t/r)=\sum_nc_n(r)e^{int}$, $|t|\le\pi$, and $\Theta_r[X]=\sum_nc_n(r)U^nXU^{-n}$. Then $\Theta_r[X]\to-\frac i\pi\int_0^\infty\Theta(s)\frac{ds}s\,Y$ weakly as $r\to0$.

**Statement E.** Let $\mu$ be the classical Cantor measure, that is, the law of $\sum_{i\ge1}\omega_i3^{-i}$ with independent $\omega_i$, $P(\omega_i=0)=P(\omega_i=1)=\frac12$, regarded as a measure on $\mathbb T$. If $X$ is a bounded operator on $L^2(\mu)$ for which $W_N^-(X)$ and $W_N^+(X)$ both converge in the weak operator topology, then the two limits are equal.
