Curated by Paata Ivanisvili

# N013, supplement C: statements for a blind reconstruction (self-contained)

**Notation.** $\mathbb T$ is the unit circle, written as $\mathbb R/2\pi\mathbb Z$ with the distance $|x-y|\le\pi$; $B(x,r)$ is the open arc with centre $x$ and radius $r$. For a finite Borel measure $\mu$ on $\mathbb T$ let $U$ be the multiplication by $e^{ix}$ on $L^2(\mu)$. For a bounded operator $X$ on $L^2(\mu)$ and $N\ge1$ let
$$W_N^-(X)=\frac1N\sum_{n=1}^NU^nXU^{-n},\qquad W_N^+(X)=\frac1N\sum_{n=1}^NU^{-n}XU^n,\qquad D_N(X)=W_N^-(X)-W_N^+(X).$$
"Weakly" means: in the weak operator topology.

**Known (may be quoted; it is the subject of another file).** (Theorem A) If $\mu$ is a singular measure without atoms and it is *not* true that for every $\varepsilon>0$ $\mu\{x\in\operatorname{supp}\mu:\mu(B(x,2r))>(1+\varepsilon)\mu(B(x,r))\}\to0$ as $r\to0$, then there is a bounded $X$ on $L^2(\mu)$ with $\operatorname{rank}(XU-UX)=3$ for which $D_N(X)$ does not tend weakly to $0$.

**Statement C.** Let $\mu$ be a finite Borel measure on $\mathbb T$ and let $X$ be a bounded operator on $L^2(\mu)$ for which $D_N(X)$ converges weakly to an operator $Y$ as $N\to\infty$. Let $A\subset\mathbb T$ be a Borel set and let $K>1$ be a number such that for every $\varepsilon>0$
$$\liminf_{r\to0}\ \mu\{x\in A\cap\operatorname{supp}\mu:\ \mu(B(x,Kr))>(1+\varepsilon)\,\mu(B(x,r))\}=0 .$$
Then $Yf=0$ for every $f\in L^2(\mu)$ that vanishes outside $A$.

**Statement C′.** Let $0<\lambda<\frac13$ and let $\mu_\lambda$ be the law of $\sum_{i\ge1}\omega_i\lambda^i$, where the $\omega_i$ are independent and $P(\omega_i=0)=P(\omega_i=1)=\frac12$; $\mu_\lambda$ is regarded as a measure on $\mathbb T$.
(i) There is a bounded $X$ on $L^2(\mu_\lambda)$ with $\operatorname{rank}(XU-UX)=3$ for which $D_N(X)$ does not tend weakly to $0$.
(ii) If $X$ is a bounded operator on $L^2(\mu_\lambda)$ for which $W_N^-(X)$ and $W_N^+(X)$ both converge weakly, then the two limits are equal.
