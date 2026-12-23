Curated by Paata Ivanisvili

# N177: independent reading of arXiv:2607.22306v1

**Date and time:** Tuesday, 22 December 2026, 07:44 PST (Pacific time).

## 1. What was read

* **The preprint.** A. Czemerinski, A. Mikheyenko, N. Tannas, P. Yao, *Gelfand-type problem for turbulent jets: sharp $L^\infty$ bound on extremal solutions*, arXiv:2607.22306v1, 24 July 2026, 13 pages. TeX source and PDF, completely, including the appendix. Page and equation numbers below are those of the PDF.
* **The source.** P. V. Gordon, V. Moroz, F. Nazarov, *Gelfand-type problem for turbulent jets*, arXiv:1905.11504v1 (J. Differential Equations 269 (2020), 5959–5996). Read completely; re-derived only where the preprint depends on it: assumptions (1.1)–(1.4), Proposition 1.1, Theorem 1.1, and the statements of Theorems 1.2 and 1.3.
* No earlier check of this preprint was opened. Everything called "derivation" below is my own computation.

## 2. Verdict

**Theorem 1.1 (upper bound): VALID WITH REPAIRS.** The repairs are cosmetic: two lemma numbers are interchanged, one equation number is wrong, and the last step needs the strict inequality (which is available), because $f'$ need not be strictly increasing. The theorem then holds as stated, with $c=2$, $C=8/(IK)$, for **every** solution $A$ of $f'(A)=C\log\alpha$.

**Theorem 1.2 (lower bound): VALID WITH REPAIRS.** One intermediate inequality in the proof of Lemma 4.2 is false (a factor 2 is lost in a substitution). It is harmless: with $4R$ in place of $2R$ the lemma and everything after it stand, because only the independence of $k$ from $\alpha$ is used. A few one-line justifications are missing. The theorem holds with $\tilde c=\tfrac12$ (even $\tilde c=1$) and any $\tilde C<1/(kK)$.

There is no gap, and nothing beyond the standing assumptions is used.

**Answer to the question.**

1. *Is $u^*_\alpha(0)\le cA$, $f'(A)=C\log\alpha$, true for every admissible $f$, without the growth-regularity hypothesis of Theorem 1.3 of the source, with constants independent of $\alpha$?* **Yes** (Theorem 1.1). The hypothesis (1.12)–(1.13) of the source is not used anywhere. The gain is real: $f(t)=(t+e)\log^2(t+e)$ is admissible ($K=1$), but $f'(\Lambda t)/f'(t)\to1$ for every fixed $\Lambda$, so (1.12)–(1.13) fails for all choices of $c_0,c_1,t_0$ (take $t_2=2c_1t_1$, $t_1$ large).
2. *Is there a matching lower bound?* **Yes, on the scale of $f'$**: $f'(u^*_\alpha(0)/\tilde c)\ge\tilde C\log\alpha$ (Theorem 1.2; by Section 8 even with $\tilde c=1$). The two bounds have the same form but different constants $\tilde C<C$ *inside* $f'$. They agree up to a constant factor in $u^*_\alpha(0)$ for $f=(1+t)^p$, $p>1$, for $f=e^t$, and in general under the hypothesis of Theorem 1.3 of the source, but **not** for every admissible $f$; see Section 15, item 1. Section 16 (my addition) shows that $C$ and $\tilde C$ can be taken arbitrarily close to $1/K$ from above and from below, and that $1/K$ is the exact threshold for the class of all admissible $f$.

## 3. The quoted facts

### 3.1 Comparison with the source

| Fact | Source | Preprint | Result of the comparison |
|---|---|---|---|
| Standing assumptions | (1.1)–(1.4): "non-decreasing", "non-increasing" | p. 1: "increasing", "decreasing" | Same class if the words are read non-strictly. Strictness is never used in the proofs, so the theorems hold for the class of the source. |
| Existence of $\lambda^*$, minimal and extremal solutions, no classical solution for $\lambda>\lambda^*$ | Prop. 1.1 i), ii), iv) | p. 1 | Correct. |
| Radial symmetry, semi-stability | Prop. 1.1 iii), (1.6), for $\lambda\in(0,\lambda^*]$ | p. 1, (2), displayed only for $u^\#_{\lambda,\alpha}$ | Correct; it is used at $\lambda=\lambda^*$, which iii) covers. |
| $\lambda^*(\alpha)\sim 2K\alpha/\log\alpha$ | Thm 1.1, (1.9), standing assumptions only | (3) | Correct. |
| $u^*_\alpha\to0$ off the origin, $u^*_\alpha(0)\to\infty$ | Thm 1.2, (1.10) | p. 2 | Correct. |
| Upper bound under (1.12)–(1.13) | Thm 1.3, also $\int_B (u^*_\alpha)^p\to0$, (1.16) | p. 2, "only under additional assumptions" | Correct; the $L^p$ half (1.16) is not mentioned (see 16.3). |

### 3.2 Notation and one inequality

$z=\alpha r^2$, $\bar g(z)=g(\sqrt{z/\alpha})$, $\bar\mu(z)=\exp(\frac12\int_0^z\bar\varphi)$, so $\bar\mu'=\frac12\bar\varphi\bar\mu$; $\bar M(z)=M(\sqrt{z/\alpha})$, $R=\int_0^1M$, $G(v)=\int_v^\infty ds/f$, $F=\frac{\lambda^*}{4\alpha}f$. For $0<z<\alpha$, since $\bar\psi(s)\le\bar M(z)\bar\varphi(s)$ for $s\le z$,

$$\int_0^z\bar\psi\bar\mu\,ds\le 2\bar M(z)\,(\bar\mu(z)-1),\qquad \int_0^z\bar\psi\bar\mu\,ds\le z\bar\mu(z).\tag{N}$$

### 3.3 Derivation of the quoted facts (so that the verdict does not rest on the source)

**(a) Existence.** $0$ is a sub-solution; a solution for $\lambda''$ is a super-solution for $\lambda<\lambda''$; monotone iteration from $0$ gives the minimal solution, radial and increasing in $\lambda$. So the set of $\lambda$ with a classical solution is an interval, $\lambda^*$ is its supremum, and "no classical solution for $\lambda>\lambda^*$" is the definition of $\lambda^*$. That $0<\lambda^*<\infty$ follows, for the large $\alpha$ needed here, from (d).

**(b) Semi-stability.** Let $\lambda<\lambda''<\lambda^*$, $u=u_\lambda$, $w=u_{\lambda''}-u_\lambda$. From $-r\mu w'=\int_0^r\mu\psi(\lambda''f(u_{\lambda''})-\lambda f(u_\lambda))s\,ds>0$ and $w(1)=0$ we get $w>0$ in $B$, and convexity gives $-\nabla\cdot(\mu\nabla w)\ge\lambda\mu\psi f'(u)w$. For $\eta\in C_c^\infty(B)$, $\nabla w\cdot\nabla(\eta^2/w)\le|\nabla\eta|^2$, hence $\int\mu|\nabla\eta|^2\ge\int(-\nabla\cdot(\mu\nabla w))\eta^2/w\ge\lambda\int\mu\psi f'(u)\eta^2$. Only $f\in C^1$ and convexity are used.

**(c) $u^*_\alpha$ is bounded.** First, $f'(t)\to\infty$: if $f'\le L$ then $f(t)\le f(0)+Lt$ and $\int1/f=\infty$. Now apply Sections 5–6 below to $u_\lambda$, $\lambda\in[\lambda^*/2,\lambda^*)$, instead of $u^*_\alpha$ (only the equation and (2) are used): $f'(u_\lambda(0)/2)<8\alpha/(I\lambda)\le16\alpha/(I\lambda^*)$ for $\alpha\ge\alpha_1$. So $\sup_\lambda u_\lambda(0)<\infty$, one passes to the limit in the integral equation, $u^*_\alpha$ is classical, and (2) passes to $\lambda^*$ by monotone convergence.

**(d) $\lambda^*\log\alpha/(2K\alpha)\to1$.** *Upper bound.* For a radial solution with parameter $\lambda$ put $\Gamma=G(\bar u)$. Then $\Gamma'=-\bar u'/f(\bar u)\ge\frac{\lambda}{4\alpha}\frac{\bar\psi(z)}z\int_0^ze^{-(z-s)/2}ds=\frac{\lambda}{2\alpha}\bar\psi(z)\frac{1-e^{-z/2}}z$. As $\Gamma(\alpha)=K$, $\Gamma(0)>0$ and $\psi(r)\ge1-Lr$, integration gives $K\ge\frac\lambda{2\alpha}(\log\alpha-C)$.
*Lower bound.* Let $(\bar\mu Q)'=\bar\mu(\bar\psi+\bar M^2/\alpha)$, $Q(0)=0$, $T(z)=\int_z^\alpha Q\,ds/s$. By (N) and $\frac1\alpha\int_0^z\bar M^2\le2rRM(r)$ ($r=\sqrt{z/\alpha}$) one has $Q\le(2+2R)\bar M$, and $T(0)\le1+4\int_{\alpha^{-1/2}}^1M\frac{dr}r+4R^2\le2\log\alpha+C_1$, since $M$ is Lipschitz near $0$ with $M(0)=1$. Fix $w>0$, $\varepsilon_w=G(w)$, $\kappa'=(K-\varepsilon_w)/(2\log\alpha+C_1)$ and $v=G^{-1}(K-\kappa'T)$. Then $0\le v\le w$, $v(\alpha)=0$ and
$$(-z\bar\mu v')'=\bar\mu f(v)\bigl[\kappa'(\bar\psi+\bar M^2/\alpha)-\kappa'^2f'(v)Q^2/z\bigr].$$
Here $Q^2/z\le C_2(\bar\psi+\bar M^2/\alpha)$ (for $r\le r_0$ with $\psi(r_0)\ge\frac12$ use $Q\le\min(2z,C)$; for $r\ge r_0$ use $z\ge r_0^2\alpha$). So $v$ is a super-solution for $\lambda=4\alpha\kappa'(1-C_2\kappa'f'(w))$, i.e. $\lambda^*\ge\frac{2(K-\varepsilon_w)\alpha}{\log\alpha}(1-o(1))$; let $w\to\infty$.
For the two theorems only the orders are needed: $\lambda^*\ge K\alpha/\log\alpha$ (Theorem 1.1) and $\lambda^*<4K\alpha/\log\alpha$ (Theorem 1.2), for large $\alpha$.

## 4. Section 2 of the preprint: change of variables

Multiplying the radial equation by $r\mu$ and using $\mu'=\alpha r\varphi\mu$ gives $-(r\mu u')'=\lambda^*r\mu\psi f(u)$, hence (4). With $dr/dz=1/(2\alpha r)$ and $s\,ds=dt/(2\alpha)$ one gets $\bar u'(z)=\frac{u'(r)}{2\alpha r}=-\frac{\lambda^*}{2z\bar\mu(z)}\cdot\frac1{2\alpha}\int_0^z\bar\mu\bar\psi f(\bar u)\,dt$: (5), (6) are right. In (2), $\eta'(r)^2r\,dr=2z\bar\eta'^2dz$, so the left side is $4\pi\int_0^\alpha z\bar\eta'^2\bar\mu\,dz$ and the right side is $\frac{\pi\lambda^*}{\alpha}\int_0^\alpha\bar\eta^2\bar\psi\bar\mu f'(\bar u)\,dz$; division by $4\pi$ gives (7). (8) is right. $\bar u\in C^1[0,\alpha]$ with $\bar u'(0)=-F(\bar u(0))$, and $F\circ\bar u\in C^1$. **Correct.**

(9), (10): $\alpha\ge\alpha_1\ge1$, $\psi_0=\psi(\alpha_1^{-1/2})>0$; $\psi_0\le\bar\psi\le1$ and $1\le\bar\mu\le e^{1/2}$ on $[0,1]$. **Correct.**

## 5. Lemmas 3.1–3.4

### Lemma 3.1: $\int_0^zF'(\bar u)\,ds\le e^{1/2}/(\psi_0\log\frac1z)$. Correct for $0<z<1$.
The logarithmic cut-off ($1$ on $[0,z]$, $\log\frac1s/\log\frac1z$ on $[z,1]$, $0$ after $1$) is Lipschitz in $x$, constant near $0$, zero for $r\ge\alpha^{-1/2}$, so it is in $H^1_0(B)$. Left side of (7): $\le e^{1/2}\int_z^1s\cdot\frac{ds}{s^2\log^2(1/z)}=e^{1/2}/\log\frac1z$. Right side: $\ge\psi_0\int_0^zF'(\bar u)$, because $F'\ge0$, $\bar\mu\ge1$, $\bar\psi\ge\psi_0$. At $z=1$ the right side of the lemma is not defined; the endpoint is never used.

### Lemma 3.2: $-\bar u'(z)\ge\psi_0e^{-1/2}F(\bar u(z))$ on $(0,1]$. Correct.
In (6): $\bar\mu(z)^{-1}\ge e^{-1/2}$, $\bar\mu\bar\psi\ge\psi_0$, and $F(\bar u(s))\ge F(\bar u(z))$ for $s\le z$.

### Lemma 3.3: $-\bar u'(z)\le e^{1/2}F(\bar u(0))$ on $(0,1]$. Correct.
Since $\bar\mu(s)\le\bar\mu(z)$ for $s\le z$ one even has $-\bar u'\le F(\bar u(0))$ on all of $(0,\alpha]$.

### Lemma 3.4: $F(\bar u(z))\ge F(\bar u(0))\bigl[1-\frac e{\psi_0\log(1/z)}\bigr]$. Correct for $0<z<1$.
$F(\bar u(0))-F(\bar u(z))=\int_0^zF'(\bar u)(-\bar u')\,ds\le e^{1/2}F(\bar u(0))\int_0^zF'(\bar u)\,ds$ by **Lemma 3.3** (the text says 3.2), then Lemma 3.1.

## 6. Proof of Theorem 1.1

Let $z_1=e^{-e/\psi_0}$ and $I=\psi_0e^{-1/2}\int_0^{z_1}\bigl(1-\frac e{\psi_0\log(1/s)}\bigr)ds$. The integrand is positive on $(0,z_1)$, so $I>0$, and **$z_1$ and $I$ depend on $\psi_0$ only, not on $\alpha$, $f$, $\varphi$**; this is the decisive point. Integrating **Lemma 3.2** (the text says 3.3) over $[0,z_1]$ and inserting Lemma 3.4,
$$\bar u(0)\ge\bar u(0)-\bar u(z_1)\ge I\,F(\bar u(0)).$$
Convexity: $F(\bar u(0))\ge F(\tfrac{\bar u(0)}2)+\tfrac{\bar u(0)}2F'(\tfrac{\bar u(0)}2)>\tfrac{\bar u(0)}2F'(\tfrac{\bar u(0)}2)$, because $F>0$. Hence $F'(u(0)/2)<2/I$ and
$$f'\bigl(\tfrac{u(0)}2\bigr)<\frac8I\,\frac\alpha{\lambda^*}\le\frac8{IK}\log\alpha\qquad(\alpha\ge\alpha_0=\max(\alpha_1,\alpha_2)),$$
where $\alpha_2$ comes from **(3)** (the text says (4)).

*Last step.* The preprint has "$\le$" and concludes $u(0)\le2A$ "since $f'$ is increasing". For a convex $f$ whose $f'$ is constant on an interval, $f'(u(0)/2)\le f'(A)$ does not imply $u(0)/2\le A$. The strict inequality above repairs this: $f'(u(0)/2)<f'(A)$ implies $u(0)/2<A$ for every solution $A$.
*Existence of $A$* (not discussed in the preprint): $f'$ is continuous, $f'\to\infty$ by 3.3(c), and $f'(0)\le f'(u(0)/2)<C\log\alpha$.

So $u^*_\alpha(0)<2A$ for $\alpha\ge\alpha_0$. **Theorem 1.1 is proved.** Numerically $I(1)=0.00914$, so $C\ge875/K$; $C$ is far from optimal (see Section 16). If $\alpha_1$ is taken with $\psi_0\ge\frac12$, then $I\ge I(\frac12)$ is bounded below by an absolute constant, so $C=C_0/K$ with $C_0$ absolute.

## 7. Lemma 4.2: $\int_0^t\kappa\le kt$ on $[0,\alpha]$ for large $\alpha$

**Statement correct; one intermediate inequality is false.** $\kappa(s)=\bar\psi(s)\bar\mu(s)\int_s^\alpha dz/\bar\mu(z)$.

* *Total mass.* Exchanging the order of integration and using (N), $\int_0^\alpha\kappa=\int_0^\alpha\frac1{\bar\mu(z)}\int_0^z\bar\psi\bar\mu\,ds\,dz\le2\int_0^\alpha\bar M(z)\,dz$. With $z=\alpha u^2$, $dz=2\alpha u\,du$:
$$2\int_0^\alpha\bar M\,dz=\mathbf{4}\alpha\int_0^1uM(u)\,du\le\mathbf4R\alpha .$$
The preprint (p. 7) has $2\alpha\int_0^1uM$ and $2R\alpha$. The printed bound $\int_0^\alpha\kappa\le2R\alpha$ is not only unproved but false in general: for $\varphi=1-r/2$, $\psi\equiv1$ one has $2R=4\log2=2.7726$, while $\frac1\alpha\int_0^\alpha\kappa=3.0803$ at $\alpha=10^3$, with limit $4\int_0^1uM=3.0904$. (In general, if $\varphi(1)>0$ and $\psi/\varphi$ is non-decreasing and not constant, then $\frac1\alpha\int_0^\alpha\kappa\to4\int_0^1u\frac\psi\varphi du=4\int_0^1uM\,du>2R$, because $u$ and $M(u)$ are similarly ordered.)
* *Near $0$.* Take $x\in(0,\frac12)$ with $\varphi(\sqrt{2x})\ge\frac12$. For $s\le x\alpha$: $\kappa(s)\le\int_s^{2x\alpha}e^{-(z-s)/4}dz+\alpha e^{-x\alpha/4}\le4+1$ for $\alpha\ge\alpha_3(x)$ (in the second part $\frac12\int_{x\alpha}^{2x\alpha}\bar\varphi\ge x\alpha/4$). Correct.
* *Conclusion.* $t\le x\alpha$: $\int_0^t\kappa\le5t$. $t\ge x\alpha$: $\int_0^t\kappa\le4R\alpha\le\frac{4R}xt$. So $k=\max\{5,\,4R/x\}$ (printed: $2R/x$). It depends on $\varphi,\psi$ only.

Meaning: let $\nu_1(\alpha)$ be the first eigenvalue of $-(z\bar\mu\eta')'=\nu\bar\psi\bar\mu\eta$ on $(0,\alpha)$, $\eta(\alpha)=0$. The computation of Section 8, applied to the first eigenfunction, shows that the lemma gives $\nu_1(\alpha)\ge1/k$; this is what the lower bound rests on.

## 8. Proposition 4.1: positivity of $v$

*Negation of Theorem 1.2.* With $\tilde c=\frac12$: for every $\tilde C>0$ there are arbitrarily large $\alpha$ and a solution $\tilde A$ of $f'(\tilde A)=\tilde C\log\alpha$ with $2u(0)<\tilde A$, hence $f'(2u(0))\le\tilde C\log\alpha$ (the text has "$<$", which does not follow; "$\le$" suffices). By **(3)** (text: (4)), $\lambda^*<4K\alpha/\log\alpha$, so $F'(2u(0))<K\tilde C=:\delta$. Correct.

*Positivity.* Let $\delta k<1$, $0<v_0<u(0)$, and let $z_0\le\alpha$ be the first zero of $v$. On $[0,z_0]$: $v\ge0$, so the bracket in (14) is $\ge0$, $v'\le0$ and $v(s)\le v_0$ (used, not said). As $\bar u\ge0$, all arguments are $\ge0$ and $\tilde F=F$. By the mean value theorem and monotonicity of $F'$, $0\le F(\bar u+v)-F(\bar u)\le F'(u(0)+v_0)v\le\delta v$. Therefore, since $v(z_0)=0$,
$$\int_0^{z_0}v=-\int_0^{z_0}zv'\,dz\le\delta\int_0^{z_0}\kappa v\,ds=\delta\int_0^{z_0}(-v'(t))\Bigl(\int_0^t\kappa\Bigr)dt\le\delta k\int_0^{z_0}t(-v'(t))\,dt=\delta k\int_0^{z_0}v .$$
All integrands are non-negative, so the exchanges are legitimate; $\int_0^{z_0}v>0$ gives $1\le\delta k$, a contradiction. **Correct.**

*Order of the quantifiers.* "For sufficiently small $v_0$ there exists $\alpha$" is loose, because the smallness is $v_0<u^*_\alpha(0)$. Choose $\alpha$ first and then $v_0$, or fix $v_0$ and use $u^*_\alpha(0)\to\infty$.

*Direct form (stronger, same proof).* If $F'(u(0))<1/k$ for some $\alpha\ge\alpha_3$, then by continuity $F'(u(0)+v_0)<1/k$ for some $v_0>0$; the argument above gives $v>0$ on $[0,\alpha]$ and Section 9 gives a contradiction. So **$F'(u^*_\alpha(0))\ge1/k$ for all $\alpha\ge\alpha_3$**: no factor 2 inside $f'$ is needed and one may take $\tilde c=1$.

## 9. Proof of Theorem 1.2

* $w_1=\bar u+v$ solves $(P)_1$, $w_1(0)=\gamma_0=u(0)+v_0$, $w_1(\alpha)=v(\alpha)>0$. Correct.
* *Large $\rho$.* $\tilde f\ge f(0)>0$; the function $\frac1{z\bar\mu(z)}\int_0^z\bar\psi\bar\mu$ is continuous and positive on $(0,\alpha]$ with limit $1$ at $0$, so it is $\ge y>0$, and $w_\rho(\alpha)\le\gamma_0-\frac{\rho\lambda^*f(0)y}4<0$ for large $\rho$. Here $y$ depends on $\alpha$, which is allowed: $\alpha$ is fixed. Correct.
* *Continuity in $\rho$.* $w_\rho\le\gamma_0$, $\tilde f$ is Lipschitz on $(-\infty,\gamma_0]$ with constant $f'(\gamma_0)$, and $\frac1{z\bar\mu}\int_0^z\bar\psi\bar\mu\le1$. So $m(z)=\max_{[0,z]}|w_{\rho_1}-w_{\rho_2}|$ satisfies $m(z)\le C_1\int_0^zm+\alpha C_2|\rho_1-\rho_2|$, hence $m(\alpha)\le\alpha C_2e^{C_1\alpha}|\rho_1-\rho_2|$. Correct.
* *Conclusion.* There is $\rho^*>1$ with $w_{\rho^*}(\alpha)=0$. To be added: $w_{\rho^*}$ is strictly decreasing, so $w(r)=w_{\rho^*}(\alpha r^2)>0$ on $[0,1)$ and $\tilde f(w)=f(w)$; $w'(r)/r$ and $w''(r)$ have the same limit $-\frac12\rho^*\lambda^*f(\gamma_0)$ at $0$, so $w\in C^2(\bar B)$. Thus $w$ is a classical solution of (1) with $\lambda=\rho^*\lambda^*>\lambda^*$, a contradiction.

So for $\alpha\ge\tilde\alpha_0$: $f'(2u^*_\alpha(0))>\tilde C\log\alpha$ for any fixed $\tilde C<1/(kK)$, i.e. $u^*_\alpha(0)>\frac12\tilde A$ for every solution $\tilde A$. $\tilde\alpha_0$ must also satisfy $\tilde C\log\tilde\alpha_0\ge f'(0)$, so that $\tilde A$ exists. **Theorem 1.2 is proved.** The direct form gives $f'(u^*_\alpha(0))\ge\frac{4\alpha}{k\lambda^*}\ge\frac{2-o(1)}{kK}\log\alpha$.

## 10. Propositions 5.1 and 5.2 (appendix)

**5.1 (existence and uniqueness): correct.** On $X=\{v\in C[0,\alpha]:v\le v_0\}$, $T$ maps $X$ into $X$ ($\tilde g>0$, so $Tv$ is non-increasing from $v_0$; the inner quotient extends continuously to $s=0$ by $\tilde g(h(0)+v_0)$). As $\bar\mu$ is non-decreasing and $\bar\psi\le1$, $|Tu-Tv|(z)\le\ell\int_0^z\max_{[0,s]}|u-v|\,ds$, so $\|T^nu-T^nv\|\le\frac{(\ell\alpha)^n}{n!}\|u-v\|$ and a power of $T$ is a contraction. Two small additions: $\ell=g'(\max\{h_0+v_0,0\})$, since $h_0+v_0$ may be negative for general $v_0\in\mathbb R$; and every solution is non-increasing, hence lies in $X$, which gives uniqueness among all solutions. In both applications $h_0+v_0>0$.

**5.2: correct.** Subtracting the two integral equations gives (14). In fact $v_1=\bar u-\bar u(0)$, so $h=\bar u-v_1\equiv u(0)$ and $v=w_1-\bar u$ with $w_1$ the solution of $(P)_1$; the detour is not needed.

## 11. What the constants depend on

| Quantity | Depends on |
|---|---|
| $\alpha_1,\psi_0,z_1,I$ | $\psi$ |
| $\alpha_2$ (from (3)) | $f,\varphi,\psi$ |
| $c=2$; $C=8/(IK)$ | absolute; $f$ (through $K$), $\psi$ (through $\psi_0$) |
| $R,x,k=\max\{5,4R/x\},\alpha_3$ | $\varphi,\psi$ |
| $\tilde c=\frac12$; $\tilde C<1/(kK)$ | absolute; $f$ (through $K$), $\varphi,\psi$ |
| $\alpha_0,\tilde\alpha_0$ | $f,\varphi,\psi$ |
| $v_0,y,\rho',L,C_1,C_2,\rho^*$ | also on $\alpha$; used only for one fixed $\alpha$ |

Where each assumption is used: $f(0)>0$ in Section 9 (large $\rho$); convexity in (2), Theorem 1.1 and Proposition 4.1; $\int1/f<\infty$ in (3) and for $f'\to\infty$; $\int M<\infty$ in (3) and Lemma 4.2; $\varphi>0$ on $[0,1)$ for $M<\infty$; Lipschitz continuity of $\varphi,\psi$ only in (3) (elsewhere continuity at $0$ is enough).

## 12. Errors and misprints, with places and repairs

**Mathematical, all repairable in one line**

1. p. 7, proof of Lemma 4.2, after "Making the substitution": $2\alpha\int_0^1uM(u)du\le2R\alpha$ must be $4\alpha\int_0^1uM(u)du\le4R\alpha$ ($dz=2\alpha u\,du$). The displayed bound $\int_0^\alpha\kappa\le2R\alpha$ is false in general (Section 7). Then on p. 8: $k=\max\{5,\frac{4R}x\}$. No effect on Theorem 1.2.
2. p. 6, last step of Theorem 1.1: $f'(u(0)/2)\le f'(A)$ does not give $u(0)/2\le A$ if $f'$ is constant on an interval. Keep the term $F(\bar u(0)/2)>0$ dropped on p. 5: the inequality is strict.
3. p. 8, first display in the proof of Proposition 4.1: "$f'(2u(0))<\tilde C\log\alpha$" should be "$\le$" (same reason). The next strict inequality for $\lambda^*$ restores "$<$" in (15).
4. pp. 2, 6, 8: existence of $A$, $\tilde A$ is not discussed. $f'\to\infty$ because $\int1/f<\infty$; for $\tilde A$ require $\tilde C\log\tilde\alpha_0\ge f'(0)$.
5. p. 10, end of the proof of Theorem 1.2: positivity of $w$ in $B$ and $w\in C^2$ at the origin are not mentioned (Section 9).
6. p. 8: the inequality $v(s)\le v(0)$ on $[0,z_0]$ is used without a word; it follows from $v'\le0$ there.
7. p. 6, Proposition 4.1: "for sufficiently small $v_0$ there exists $\alpha$" — the smallness depends on $\alpha$ (Section 8).
8. p. 11, Proposition 5.1: $\ell=g'(h_0+v_0)$ is undefined if $h_0+v_0<0$; take $g'(\max\{h_0+v_0,0\})$. Also $\tilde g$ need not be differentiable at $0$; only the Lipschitz bound is needed. pp. 11–12: uniqueness is shown in $X$; add that all solutions are in $X$.
9. pp. 3, 4: Lemmas 3.1 and 3.4 should be stated for $z\in(0,1)$; at $z=1$ the right sides are undefined.

**Wrong references and misprints**

10. p. 5, proof of Lemma 3.4: "inequality in Lemma 3.2" → Lemma 3.3. p. 5, proof of Theorem 1.1: "inequality in Lemma 3.3" → Lemma 3.2.
11. p. 6 "By (4), one can find $\alpha_2$" → (3). p. 8 "From (4) we see" → (3).
12. p. 5 "Proof of Theorem 1" → Theorem 1.1. p. 3 "$\tilde u(0)$" → $\bar u(0)$. p. 4, proof of Lemma 3.3: "$F(u(z))$" → $F(\bar u(z))$.
13. p. 9, first display for $-w'_{\rho'}$: "$\tilde f(w_\rho(s))$" → $\tilde f(w_{\rho'}(s))$. p. 12: "$|Tu(r)-Tu(r)|$" → $|Tu(r)-Tv(r)|$.
14. p. 7: "a exponentially" → "an exponentially". p. 13, [GHH]: "Hedge" → "Hegde".
15. p. 1: "increasing", "decreasing" → "non-decreasing", "non-increasing", as in the source.

## 13. Numerical tests (one low-priority process)

* **Lemma 4.2.** $\frac1\alpha\int_0^\alpha\kappa$ for $\varphi=1-\frac r2,\psi=1$: $2.989,\ 3.080,\ 3.089$ at $\alpha=10^2,10^3,10^4$; printed bound $2.773$; corrected limit $3.090$; corrected bound $4R=5.545$. For $\varphi=\psi=1$ one finds $\sup_t\frac1t\int_0^t\kappa=2$, i.e. $k=2$.
* **Extremal solutions** were computed by shooting together with the linearised equation, for $f=e^t,(1+t)^2,(1+t)^{1.2},(t+e)\log^2(t+e)$ and $(\varphi,\psi)=(1,1)$, $(1-\frac r2,1)$, $(e^{-4r^2},e^{-6r^2})$, $(1-r,\sqrt{1-r})$, $\alpha$ between $10^2$ and $10^6$ (not all combinations). Lemmas 3.1–3.4, $I\,F(u(0))\le u(0)$ and $F'(u^*_\alpha(0))\ge\nu_1(\alpha)$ held in every case.
* **First eigenvalue** $\nu_1(\alpha)$: $0.4490,0.4848,0.4953,0.4995$ for $(1-\frac r2,1)$ at $\alpha=10^2,10^3,10^4,10^6$; $0.4200,0.4936$ for $(1-r,\sqrt{1-r})$ at $10^2,10^4$. This agrees with $\nu_1(\alpha)\to\frac12$ (Section 16).
* **$Kf'(u^*_\alpha(0))/\log\alpha$**, $\varphi=\psi=1$: for $(t+e)\log^2(t+e)$: $1.887,1.304,1.094,1.030,1.009$ at $\log\alpha\approx13,88,966,9896,99679$; limits about $1.425$ for $(1+t)^2$ and $1.832$ for $e^t$.
* **Super-solution of 16.2**, three pieces, for $(1-r,\sqrt{1-r})$ and $\varepsilon=0.5,\ 0.2$: all differential inequalities and both junction conditions held.

These are floating-point tests, not proofs; no step of the verdict relies on them.

## 14. Later events (as of 22 December 2026)

* arXiv interface: one entry, version v1, submitted 24 July 2026, "updated" equal to "published", comment "13 pages", no journal reference, no publisher's identifier, no withdrawal note. The address of a version v2 returns "not found".
* An arXiv search for "turbulent jets" together with "Gelfand" returns only the preprint and the source. One web search found no journal version, no erratum, no withdrawal and no published criticism.
* The abstract book of the Young Mathematicians Conference 2026 (abstract 2.6, by two of the authors) announces the upper bound only; I found the lower bound only in the preprint.

## 15. What the theorems do not give

1. **No two-sided bound for $u^*_\alpha(0)$ up to a constant factor for general $f$.** Let $A_s$ denote a solution of $f'(A_s)=s\log\alpha$. The theorems give $\frac12A_{\tilde C}<u^*_\alpha(0)<2A_C$ with $\tilde C<C$; with the constants of the proofs, $C/\tilde C>7000$ ($C\ge875/K$, and $k>8$ because $R\ge1$, $x<\frac12$).
   * *Good case.* Under (1.12)–(1.13) of the source the bounds are comparable. By convexity $f(2c_1t)\ge2c_1f(t)-(2c_1-1)f(0)\ge c_1f(t)$ for large $t$, so $f'(2c_1t)\ge f'(t)/(1-c_0)$; iterating $m$ times with $(1-c_0)^{-m}>C/\tilde C$ gives $A_C\le(2c_1)^mA_{\tilde C}$. So there $u^*_\alpha(0)\asymp A_C$: the lower bound of the preprint shows that Theorem 1.3 of the source gives the exact order.
   * *Bad case.* For $f(t)=(t+e)\log^2(t+e)$, $A_s=\exp(\sqrt{1+s\log\alpha}-1)-e$, and $A_C/A_{\tilde C}=\exp((\sqrt C-\sqrt{\tilde C}+o(1))\sqrt{\log\alpha})\to\infty$. If $f'$ has long intervals of constancy the ratio can be arbitrarily large for suitable $\alpha$. "Sharp" and "matching" in the title and abstract are to be read on the scale of $f'$.
2. No limit of $f'(u^*_\alpha(0))/\log\alpha$, no asymptotic formula for $u^*_\alpha(0)$, no optimal $C$, $\tilde C$.
3. No explicit $\alpha_0,\tilde\alpha_0$; they depend on the rate in (3), hence on $f$.
4. No statement on $\int_B(u^*_\alpha)^p$, the second half of Theorem 1.3 of the source (it does follow, see 16.3).
5. Nothing on non-minimal solutions, on the profile of $u^*_\alpha$ beyond Lemma 3.4, on non-radial coefficients, or on other dimensions.

## 16. Supplement by the reader (not in the preprint; not needed for the verdict)

**Claim.** For every admissible $f,\varphi,\psi$ and every $\varepsilon\in(0,1)$ there are $c_\varepsilon$ (depending on $\varepsilon$ and $\psi$) and $\alpha_\varepsilon$ (depending on $\varepsilon,f,\varphi,\psi$) such that for $\alpha\ge\alpha_\varepsilon$
$$f'\bigl(u^*_\alpha(0)/c_\varepsilon\bigr)\le(1+\varepsilon)\frac{\log\alpha}K,\qquad f'\bigl(u^*_\alpha(0)\bigr)\ge(1-\varepsilon)\frac{\log\alpha}K .$$
So any $C>1/K$ is allowed in Theorem 1.1 (with $c=c(C)$) and any $\tilde C<1/K$ in Theorem 1.2 (with $\tilde c=1$). For $f=(t+e)\log^2(t+e)$ this gives $\log u^*_\alpha(0)\sim\sqrt{\log\alpha}$, and since $A_s/A_{s'}\to\infty$ for $s>s'$, for this $f$ the upper bound is false if $C<1/K$, whatever $c$ is, and the lower bound is false if $\tilde C>1/K$, whatever $\tilde c>0$ is. Hence $1/K$ is the exact threshold for the class of all admissible $f$.

**16.1 Upper bound.** Test (7) with $\eta_Z(s)=(e^{-s/2}-e^{-Z/2})_+$, $Z$ fixed. As $\alpha\to\infty$, $\bar\varphi,\bar\psi\to1$ uniformly on $[0,Z]$, and $\int_0^Zs\eta_Z'^2\bar\mu\,ds\big/\int_0^Z\eta_Z^2\bar\psi\bar\mu\,ds$ tends to $\frac{\frac14\int_0^Zse^{-s/2}ds}{\int_0^Z(e^{-s/2}-e^{-Z/2})^2e^{s/2}ds}$, which tends to $\frac12$ as $Z\to\infty$. Since $F'(\bar u)$ is non-increasing in $z$, $F'(\bar u(Z))\le\frac12(1+\frac\varepsilon4)$ for $Z=Z(\varepsilon)$ and large $\alpha$.
Next, $P(z)=-z\bar\mu\bar u'$ is non-decreasing. For $z_0<Z$ and $\alpha\ge2Z$: $\bar u(z_0)-\bar u(Z)\le P(Z)\log\frac Z{z_0}$ and $\bar u(Z)\ge\int_Z^{2Z}\frac{P\,ds}{s\bar\mu}\ge P(Z)e^{-Z}\log2$. With $z_0=I/(2e^{1/2})$, Lemma 3.3 and $I\,F(\bar u(0))\le\bar u(0)$ give $\bar u(z_0)\ge\frac12\bar u(0)$. So $\bar u(Z)\ge\bar u(0)/c_\varepsilon$ with $c_\varepsilon=2\bigl(1+e^Z\log\frac Z{z_0}/\log2\bigr)$, hence $F'(\bar u(0)/c_\varepsilon)\le\frac12(1+\frac\varepsilon4)$; multiply by $4\alpha/\lambda^*\le(1+\frac\varepsilon4)\,2\log\alpha/K$.

**16.2 Lower bound.** *Step 1: $F'(u^*_\alpha(0))\ge\nu_1(\alpha)$ for every $\alpha$.* Otherwise choose $v_0>0$ with $q:=F'(u(0)+v_0)<\nu_1(\alpha)$. If $v$ had a first zero $z_0\le\alpha$, then multiplying $-(z\bar\mu v')'=\bar\psi\bar\mu[F(\bar u+v)-F(\bar u)]\le q\bar\psi\bar\mu v$ by $v$ and integrating over $[0,z_0]$ (no boundary terms) gives $\int_0^{z_0}z\bar\mu v'^2\le q\int_0^{z_0}\bar\psi\bar\mu v^2$, which contradicts the variational definition of $\nu_1(\alpha)$ (extend $v$ by $0$). So $v>0$ on $[0,\alpha]$, and Section 9 gives a contradiction.
*Step 2: $\liminf\nu_1(\alpha)\ge\frac12$.* Let $\nu=\frac{1-\varepsilon}2$. A positive $h$ with $w=-zh'/h$ satisfies $-(z\bar\mu h')'\ge\nu\bar\psi\bar\mu h$ if and only if $w'+\frac12\bar\varphi w-w^2/z\ge\nu\bar\psi$; upward jumps of $w$ are allowed, and such an $h$ gives $\nu_1(\alpha)\ge\nu$. Take:
  - for $r\le r_1$, where $\varphi\ge b:=1-\frac\varepsilon4$: $w_1'=\nu-\frac b2w_1+w_1^2/z$, $w_1(0)=0$. The corresponding $h$ is ${}_1F_1(\frac{2\nu}b;1;-\frac{bz}2)>0$ because $\frac{2\nu}b<1$; $w_1\ge0$ is bounded and $w_1\to\frac{2\nu}b<1$ as $z\to\infty$. Here $w_1'+\frac12\bar\varphi w_1-\frac{w_1^2}z=\nu+\frac12(\bar\varphi-b)w_1\ge\nu\ge\nu\bar\psi$;
  - for $r_1\le r\le r_2<1$: $w_2=2\bar M$. Then $w_2'\ge0$ and $\frac12\bar\varphi w_2-\frac{w_2^2}z=\bar\varphi\bar M-\frac{4\bar M^2}z\ge\frac12\bar\varphi\bar M\ge\frac12\bar\psi$ as soon as $\alpha\ge8M(r_2)/(r_1^2\varphi(r_2))$; and $w_2\ge2>w_1$ at the junction for large $\alpha$. If $\varphi(1)>0$ take $r_2=1$ and stop;
  - for $r_2\le r\le1$: $h=1+\hat T$, $\hat T=\int_z^\alpha\hat Q\,ds/s$, $(\bar\mu\hat Q)'=\bar\psi\bar\mu$, $\hat Q(z_2)=4M(r_2)$, $z_2=r_2^2\alpha$. Then $\hat Q\le6\bar M$ and $\hat T(z_2)\le\frac{12}{r_2}\int_{r_2}^1M\,dr\le1$ for $r_2$ close to $1$, independently of $\alpha$; so $-(z\bar\mu h')'=\bar\psi\bar\mu\ge\nu(1+\hat T)\bar\psi\bar\mu$, and at $z_2$ one has $w=\hat Q/(1+\hat T)\ge2M(r_2)=w_2$.

Thus $\nu_1(\alpha)\ge\nu$ for large $\alpha$, and $f'(u^*_\alpha(0))\ge\frac{4\alpha}{\lambda^*}\nu_1(\alpha)\ge(1-\varepsilon-o(1))\frac{\log\alpha}K$. For $\varphi=\psi=1$ Lemma 4.2 with $k=2$ already gives this.

**16.3 The $L^p$ half of Theorem 1.3 of the source also holds for every admissible $f$:** $\int_B(u^*_\alpha)^p\,dx\le C_p(\log\alpha)^{-p}$, $1\le p<\infty$, for large $\alpha$.
(i) $f(s)\le f(0)+sf'(t)$ for $s\le t$ gives $\int_{\sqrt t}^t\frac{ds}{f}\ge\frac{\log t}{4f'(t)}$ for large $t$; the left side tends to $0$, so $f'(t)/\log t\to\infty$ and Theorem 1.1 gives $u^*_\alpha(0)=\alpha^{o(1)}$.
(ii) By 3.3(d), $G(\bar u(\alpha^\delta))\ge c\,\delta K$, so $\bar u\le N_\delta$ for $z\ge\alpha^\delta$.
(iii) For $z\ge2\alpha^\delta$ the part $s\le\alpha^\delta$ of the integral in (6) contributes at most $\alpha^\delta\,\frac{u^*_\alpha(0)}I\,e^{-\alpha^\delta/4}$ to $-z\bar u'$ and the rest at most $\frac{K}{\log\alpha}f(N_\delta)\,2\bar M(z)$; hence $\bar u(z)\le\frac C{\log\alpha}(1+\log\frac\alpha z)$.
(iv) Integrate $\int_B(u^*_\alpha)^p=\frac\pi\alpha\int_0^\alpha\bar u^p\,dz$, using $u^*_\alpha(0)=\alpha^{o(1)}$ on $[0,2\alpha^\delta]$.
