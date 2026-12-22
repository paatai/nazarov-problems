Curated by Paata Ivanisvili

# Blind statements, second result (problem N138, slug mps-alternating-cosets)

Only definitions, hypotheses and conclusions. No proof ideas. (For a second level: `blind_hints_A2.md`.)

## Definitions
$e(x)=e^{2\pi ix}$. A finite set $\Lambda=\{\lambda_1<\dots<\lambda_N\}\subset\mathbb R$ is *1-separated* if $\lambda_{j+1}-\lambda_j\ge1$ for all $j$. An *arc* of $\mathbb R/\mathbb Z$ of length $\eta$ is the image of an interval $[a,a+\eta]$ under $\mathbb R\to\mathbb R/\mathbb Z$.

## Theorem 2
For all $0\le\eta<\frac12$ and $Q\ge1$ there is $c=c(\eta,Q)>0$ with the following property. Let $\Lambda=\{\lambda_1<\dots<\lambda_N\}$ be 1-separated with $\lambda_j-\lambda_1\le Qj$ for $1\le j\le N$, and suppose that the residues of $\lambda_1,\dots,\lambda_N$ modulo $1$ lie in one arc of $\mathbb R/\mathbb Z$ of length $\eta$. Then
$$\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je(\lambda_jt)\Bigr|\,dt\ \ge\ c\sum_{j=1}^N\frac{|a_j|}j\qquad\text{for all }a_1,\dots,a_N\in\mathbb C .$$

## Corollary 3
Let $0<\theta<1$, $\theta\ne\frac12$, and $Q\ge1$. There is $c(\theta,Q)>0$ such that the same inequality holds for all finite 1-separated $\Lambda\subset\mathbb Z\cup(\theta+\mathbb Z)$ with $\lambda_j-\lambda_1\le Qj$ and all complex coefficients.

## Known facts that may be used
The construction of McGehee, Pigno and Smith (the case $\Lambda\subset\mathbb Z$); Kadec's theorem on Riesz bases of exponentials; the Paley–Wiener theorem. For $\eta\ge\frac12$ the lower $L^2$ bound $\int_{-1/2}^{1/2}|\sum a_je(\lambda_jt)|^2dt\ge c\sum|a_j|^2$ can fail for such sets.
