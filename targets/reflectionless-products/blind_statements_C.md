# Blind statements C — reflectionless-products (N060), third pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_C.md` or any audit of
it. You may use the verified results of the earlier passes (`AUDIT.md`; the final paper `paper/reflectionless-products/main.tex`,
version 2: definitions of reflectionless measures for the $s$-Riesz transform, the half-line kernel $k$, condition (H1), Theorem L and
Remark `rem:L`, Problem `prob:nonproduct`, Conjecture `conj:growth`), with citations.

**Setting.** $d\ge2$, $s\in(d-1,d)$, $\beta=s-d+1\in(0,1)$, $\kappa_H=\frac{s+2-2d}2$, $\sigma_r=\mathcal H^{d-1}|_{\{|x|=r\}}$ (surface measure of the
sphere of radius $r$ about $0$).

**R1 (concentric spheres).** For every $\lambda>1$ there is exactly one $\kappa=\kappa^*(\lambda)\in(\kappa_H,1+\beta)$ such that
$\mu_{\lambda,\kappa}=\sum_{j\in\mathbb Z}\lambda^{j\kappa}\sigma_{\lambda^j}$ is reflectionless for the $s$-Riesz transform (in the sense of the paper); for every
other $\kappa\in(\kappa_H,1+\beta)$ it is not. Consequently (Problem `prob:nonproduct`) there are reflectionless measures in $\mathbb R^d$ that are not
the image of a product measure $m_{d-1}\otimes\nu$ under a rigid motion.

**R2 (growth exponents).** $\lambda\mapsto\kappa^*(\lambda)$ is continuous with $\kappa^*(\lambda)>1$ for all $\lambda>1$, $\kappa^*(\lambda)\to1$ as $\lambda\downarrow1$ and
$\kappa^*(\lambda)\to1+\beta$ as $\lambda\to\infty$. Hence every exponent $a\in(d,d+\beta)$ is the growth exponent ($\mu(B(0,R))\asymp R^a$) of a
rotation-invariant reflectionless measure.

**R3 (Theorem L's family).** For the atomic self-similar half-line measures $\nu_{\lambda,\kappa}$ of the paper's Theorem L: for every $\lambda>1$ and
every $\kappa\in(\beta,1+\frac\beta2]$, $\nu_{\lambda,\kappa}$ is not $k$-reflectionless (so all of Theorem L's exponents lie in $(1+\frac\beta2,1+\beta)$).

**R4 (self-similar half-line measures).** Let $\lambda>1$, $0<\kappa<1+\beta$, and let $\nu\ne0$ be a locally finite Borel measure on $[0,\infty)$ with
$\nu(\lambda E)=\lambda^\kappa\nu(E)$ for all Borel $E$, satisfying (H1) when $\kappa\ge\beta$. If $\nu$ is $k$-reflectionless, then $\kappa\ge1+\frac\beta2$, with
equality only for $\nu=c\,t_+^{\beta/2}dt$. (So Conjecture `conj:growth` holds for self-similar half-line measures.)

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis.
