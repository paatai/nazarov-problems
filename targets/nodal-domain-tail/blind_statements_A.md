Curated by Paata Ivanisvili

# Statements for a blind reconstruction (problem N093, target `nodal-domain-tail`)

Only definitions, hypotheses and conclusions. No hint of the proof is given.

For a continuous random function $F$ on $\mathbb R^m$ let $Z(F)=\{F=0\}$ and let $G_0$ be the connected component of $\mathbb R^m\setminus Z(F)$ that contains $0$. Diameter and volume are Euclidean. Put
$$\eta:=\frac{5-\sqrt{13+4\sqrt5}}2=0.157764\ldots,\qquad\frac{\eta}{2-\eta}=0.085637\ldots$$

## Theorem A (exact tail exponents for planar additive fields)

*Hypotheses.* $F(x_1,x_2)=g_1(x_1)+g_2(x_2)$ on $\mathbb R^2$, where $g_1,g_2$ are independent stationary Gaussian processes $g_i(t)=\int_{\mathbb R}q_i(t-s)\,dW_i(s)$ ($W_1,W_2$ independent white noises on $\mathbb R$) with real $q_i\in C^3(\mathbb R)$ such that for some $C_0<\infty$ and $\beta>\frac12$
$$|q_i^{(j)}(t)|\le C_0(1+|t|)^{-\beta}\quad(t\in\mathbb R,\ 0\le j\le3,\ i=1,2),\qquad\int q_1^2=\int q_2^2>0 .$$
(No sign condition on $q_i$ or on the covariances; for instance both covariances may be $\cos(t)e^{-t^2}$.)

*Conclusion.*
$$\lim_{R\to\infty}\frac{\log\mathbb P\{\operatorname{diam}(G_0)>R\}}{\log R}=-\eta,\qquad\lim_{t\to\infty}\frac{\log\mathbb P\{\operatorname{vol}(G_0)>t\}}{\log t}=-\frac\eta{2-\eta}.$$

## Proposition B (lower bounds without any correlation inequality)

(i) Let $m\ge2$ and let $F$ be a centred stationary Gaussian field on $\mathbb R^m$ whose restriction to the plane $\Pi=\mathbb R^2\times\{0\}$ is almost surely $C^1$ with $\nabla(F|_\Pi)\ne0$ on $Z(F)\cap\Pi$ (this holds under the conditions $(\rho1)$–$(\rho3)$ of Nazarov and Sodin). Then for all $R\ge1$
$$\mathbb P\{\text{the ball }|x|\le1\text{ meets a component of }\mathbb R^m\setminus Z(F)\text{ of diameter}\ge R\}\ge\frac1{4R}.$$
(ii) Let $m=2$ and let $F$ be isotropic with a spectral measure supported in $\{a\le|\omega|\le b\}$, $0<a\le b<\infty$ (for instance the random plane wave, $\mathbb E F(x)F(y)=J_0(|x-y|)$). Then for every $\varepsilon>0$ there is $c_\varepsilon>0$ such that $\mathbb P\{\operatorname{diam}(G_0)>R\}\ge c_\varepsilon R^{-1-\varepsilon}$ and
$\mathbb P\{\operatorname{vol}(G_0)>t\}\ge c_\varepsilon t^{-1-\varepsilon}$ for all $R,t\ge1$.

## Proposition C (the lattice model)

Let $(\alpha_i)_{i\in\mathbb Z}$, $(\gamma_j)_{j\in\mathbb Z}$ be independent random variables with one common continuous distribution. Call $(i,j)\in\mathbb Z^2$ open if $\alpha_i>\gamma_j$. Let $\mathcal C$ be the nearest-neighbour open cluster of $(0,0)$ (empty if $(0,0)$ is not open) and let $n(\mathcal C)$ be the number of columns plus the number of rows that
meet $\mathcal C$. There are constants $0<c<C<\infty$ with
$$c\,k^{-\eta}\le\mathbb P\{n(\mathcal C)\ge k\}\le C\,k^{-\eta}\qquad(k\ge1).$$
