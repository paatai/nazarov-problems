Curated by Paata Ivanisvili

# Blind statements (problem N138, slug mps-alternating-cosets)

Only definitions, hypotheses and conclusions. No proof ideas. (For a second level: `blind_hints_A.md`.)

## Definitions
$e(x)=e^{2\pi ix}$. A finite set $\Lambda=\{\lambda_1<\dots<\lambda_N\}\subset\mathbb R$ is *1-separated* if $\lambda_{j+1}-\lambda_j\ge1$ for all $j$. The number $j$ is the *rank* of $\lambda_j$. A *lattice run* of $\Lambda$ is a non-empty set of consecutive elements of $\Lambda$ that lies in one coset $\theta+\mathbb Z$ of $\mathbb Z$ (gaps larger than $1$ inside a run are allowed).

## Theorem 1
For all $Q\ge1$ and $0<\kappa\le1$ there is $c=c(Q,\kappa)>0$ with the following property. Let $\Lambda=\{\lambda_1<\dots<\lambda_N\}$ be 1-separated with $\lambda_j-\lambda_1\le Qj$ for $1\le j\le N$. Suppose that $\Lambda$ is the disjoint union of lattice runs $\Gamma_1,\dots,\Gamma_s$, in increasing order, such that the ranks $r_i$ of $\min\Gamma_i$ satisfy $r_{i+1}\ge(1+\kappa)r_i$ for $2\le i<s$. Then
$$\int_{-1/2}^{1/2}\Bigl|\sum_{j=1}^Na_je(\lambda_jt)\Bigr|\,dt\ \ge\ c\sum_{j=1}^N\frac{|a_j|}j\qquad\text{for all }a_1,\dots,a_N\in\mathbb C .$$
(The constant does not depend on $N$, $s$, the lengths of the runs, or their cosets.)

## Corollary 2
There is an absolute constant $c>0$ such that the same inequality holds for all $m\ge1$, all $\theta_1,\dots,\theta_m\in[0,1)$, the set $\Lambda=\bigcup_{i=1}^m\bigl(\theta_i+\{2^i,2^i+1,\dots,2^{i+1}-2\}\bigr)$ and all complex coefficients.

## Known facts that may be used
The construction of McGehee, Pigno and Smith (the case $\Lambda\subset\mathbb Z$); Ingham's inequality $\max_j|a_j|\le2\int_{-1/2}^{1/2}|\sum_ja_je(\lambda_jt)|dt$ for 1-separated frequencies. The lower $L^2$ bound $\int_{-1/2}^{1/2}|\sum a_je(\lambda_jt)|^2dt\ge c\sum|a_j|^2$ is false for 1-separated frequencies in general, also for the sets of Corollary 2.
