Curated by Paata Ivanisvili

# Second-level hints for `constructor_A2.md` (statements of key lemmas, no proofs)

To be opened only if the reconstruction from `blind_statements_A2.md` alone fails. Record which hints were used.

**H1 (fibres from both sides).** For finite $R\subset\mathbb Z^2$ with nonempty columns $R_{(1)},\dots,R_{(M)}$ (ordered): $\lVert R\rVert\ge\frac{C_0}2\sum_j\lVert R_{(j)}\rVert/\min(j,M+1-j)$. Consequence: if at most $b$ of the $M$ nonempty columns have fewer than $m$ points, then $\lVert R\rVert\ge C_0^2\ln m\cdot\ln\frac M{b+3}$, wherever the bad columns stand.

**H2 (typical translates).** Unfolding in $z_1$: the expected number of columns with $\frac{k_1-z_1}N\in A$ is $N\lvert A\rvert$; for a.e. $z$ columns over null sections are empty; Riemann sums $\frac1N\sum_kh(\frac{k-y}N)\to\int h$ in $L^1(dy)$ for $h\in L^1$, so for fixed $s$ most $z_2$ give $\approx N\lvert W_s\rvert$ points. For P2: a section with essential inner length $\ge N^{-1/2}$ has $\ge\frac14N^{1/2}$ lattice points for a.e. $z_2$.

**H3 (halftoning at all scales).** Fix a smooth bump density $\rho$ on $\mathbb T$ with small support $[-r,r]$ and $\Phi(u,t)=\int_0^t\rho(u-s)ds$. Start with a smooth compactly supported $\theta_0$, $\theta_0=1$ on $[-1,1]^n$, and put $\theta_{i+1}(x)=\Phi(M_{i+1}x_1,\theta_i(x))$ with rapidly growing $M_i$. Key point: the bound $B_{i+1}$ for $\int\lvert\widehat{\theta_{i+1}}\rvert$ does not depend on $M_{i+1}$ (modulation only translates the transform), so $M_{i+1}$ can be chosen after $B_{i+1}$ is known. $\{0<\theta_i<1\}$ shrinks geometrically; $W=\bigcup_i\operatorname{int}\{\theta_i=1\}$. For $n=2$ and $\theta_0=\eta\otimes\eta$ all sections in the $x_2$-direction are symmetric intervals. (Variant of Nazarov–Olevskii, arXiv:1701.09114.)

**H4 (averaging inequality).** $z\mapsto e(-z\cdot t)\sum_k1_W(\frac{k-z}N)e(k\cdot t)$ is periodic; its mean over $[0,1)^n$ is $N^n\widehat{1_W}(-Nt)$.

**H5 (J(a)).** Lattice lines parallel to a primitive $e$ have distance $1/\lvert e\rvert$ from each other, and lattice points on them have distance $\lvert e\rvert$; at least $\frac12rN\lvert e\rvert$ of them cross a ball of radius $rN$ in chords with $\ge N^{c/2}$ points. Apply H1 to $UR$ with $Ue=e_2$.

**H6 (Lemma S).** $\sum_k w_{a,d}(k)^2\approx(\frac{16}3)^2L_1L_2$; a quadrant carries $\frac14$ and a matched edge $\frac12$ of this weight. If $R$ has almost constant density $\theta$ in all small boxes, then $R\triangle S$ has density $\approx1-\theta$ on $S$ and $\approx\theta$ off $S$.

**H7 (Theorem Y′).** (a) In the proof of Theorem Y(a) only the bound from (H$_a$) depends on the junk. Replace it by its expectation over $z$ (unfolding: the expected number of $k$ with $\frac{k-z}N\in A$ is $N^2\lvert A\rvert$), apply Markov's inequality to each pair of scales, and count the pairs that are not bad. (b) Hardy's inequality $\lVert R\rVert\ge\pi^{-2}\lvert\sum_{k\in R,k_i\ne v_i}\frac1{(k_1-v_1)(k_2-v_2)}\rvert$ (sheet, proof of (x)(b)), dyadic rectangles around $Np_0+z$, expectation and Markov's inequality for the total contribution of the wrong points.