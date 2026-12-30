Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6), second part: blind reconstruction of Claims 1 to 7

Start time (PT): Wed Dec 30 07:11:54 AM PST 2026. End time (PT): Wed Dec 30 07:14:53 AM PST 2026

Files read for this part: blind_inputs/n191_2_blind_statements.md (md5 e8171b02a908efb897e7b89b40973248). The statement of Theorem P (needed for Claim 7) is known to me from the first part (constructor_A.md of packing-cantor-sums-5, Section 1). No audit file and nothing of packing-cantor-sums-6 was opened.

| Claim | Verdict | Remarks |
|---|---|---|
| 1 | PROVED (level 1) | A(x) - B(y) is a non-zero polynomial |
| 2 | PROVED (level 1) | leading terms at the finite places |
| 3 | PROVED (level 1) | explicit bound for J |
| 4 | PROVED (level 1) | also for degenerate points with a' = 0 or b' = 0 |
| 5 | PROVED (level 1) | with a computable bound for J |
| 6 | PROVED (level 1) | the same proposition, at the point (a', b') |
| 7 | PROVED (level 1) | as a statement about the criterion of Theorem P, which is only a sufficient condition |

# 0. Notation and two estimates

For a coincidence $(J,K,c)$ let $A(x)=(1-x)\sum_{i=0}^L\varepsilon_ix^{J+i}\in\mathbb Z[x]$ and $B(y)=(1-y)\sum_{j=0}^{L'}\varepsilon'_jy^{K+j}\in\mathbb Z[y]$, so that $A(a)=B(b)$. Let $M=J+L+1=\deg A\ge1$, $N=K+L'+1=\deg B\ge1$. The leading coefficient of $A$ is $-\varepsilon_L=\pm1$, the lowest one is $\varepsilon_0=1$, at $x^J$; the same for $B$ with $N$, $K$.

**Lemma 0.** *(a) Let $v$ be a finite place of a number field $F$ and $x\in F$. If $v(x)>0$, then $v(A(x))=J\,v(x)$. If $v(x)<0$, then $v(A(x))=M\,v(x)$. If $v(x)\ge0$, then $v(A(x))\ge0$.*
*(b) Let $x\in\mathbb C$, $0<|x|<\frac12$ or $|x|>2$. There is $\kappa(x)<\infty$, independent of $J$ and the digits, with $\big|\log|A(x)|-J\log|x|\big|\le\kappa(x)$ if $|x|<\frac12$, and $\big|\log|A(x)|-M\log|x|\big|\le\kappa(x)$ if $|x|>2$. The same holds for $B$ with $K,N$.*

Proof. *(a)* The coefficients are integers, so all have $v\ge0$, and the lowest and the highest one are $\pm1$. For $v(x)>0$ the term of degree $J$ is the only one of smallest valuation, for $v(x)<0$ the term of degree $M$. *(b)* Let $0<|x|<\frac12$. Then $\big|\sum_i\varepsilon_ix^i\big|$ lies between $1-\frac{|x|}{1-|x|}=\frac{1-2|x|}{1-|x|}>0$ and $\frac1{1-|x|}$, and $1-|x|\le|1-x|\le1+|x|$. Let $|x|>2$ and $z=\frac1x$. Then $A(x)=-x^{M}(1-z)\sum_{i=0}^L\varepsilon_{L-i}z^i$, where $|\varepsilon_L|=1$ and $|z|<\frac12$; use the first case for $z$. $\square$

**(0.1)** *With $c_4=c_4(a,b)$, $|J\theta-K|\le c_4$ for every exact coincidence of $(a,b)$.* This is Lemma 0(b) for $x=a$, $y=b$, divided by $\log\frac1b$.

# 1. Claims 1 and 2

**Claim 1: PROVED.** $A(x)-B(y)\in\mathbb Q[x,y]$ is not the zero polynomial, because $\deg A=M\ge1$. It vanishes at $(a,b)$. So $a,b$ are algebraically dependent. $\square$

**Claim 2: PROVED.** Let $A(a)=B(b)$. If $v(a)<0\le v(b)$, then $v(A(a))=M\,v(a)<0\le v(B(b))$ by Lemma 0(a), a contradiction. The case $v(b)<0\le v(a)$ is the same. If $v(a),v(b),w(a),w(b)<0$, then $M\,v(a)=N\,v(b)$ and $M\,w(a)=N\,w(b)$, so
$$MN\,v(a)\,w(b)=N v(b)\cdot M w(a)=MN\,w(a)\,v(b)$$
and $v(a)w(b)=w(a)v(b)$. $\square$ (Neither $\theta\notin\mathbb Q$ nor the size of $a,b$ is used; this is needed for Claim 4.)

# 2. Claims 3 and 4

**Proposition 2.1.** *Let $a',b'$ be non-zero algebraic numbers and $v$ a finite place of $\mathbb Q(a',b')$ with $v(a')>0$, $v(b')>0$. There is $C$ such that $J\le C$ for every exact coincidence $(J,K,c)$ of $(a,b)$ for which also $A(a')=B(b')$.*

Proof. By Lemma 0(a) $J\,v(a')=K\,v(b')$. So $K=\kappa J$ with $\kappa=\frac{v(a')}{v(b')}$, a positive rational number. By (0.1) $J\,|\theta-\kappa|\le c_4$, and $\theta\ne\kappa$ because $\theta\notin\mathbb Q$. So $J\le c_4/|\theta-\kappa|$. $\square$

**Claim 3: PROVED.** Proposition 2.1 with $(a',b')=(a,b)$. $\square$

**Claim 4: PROVED.** $\Gamma$ is the zero set of the ideal $\mathcal I=\{P\in\mathbb Q[x,y]:P(a,b)=0\}$. For an exact coincidence of $(a,b)$, $A(x)-B(y)\in\mathcal I$, so $A(a')=B(b')$ for all $(a',b')\in\Gamma(\overline{\mathbb Q})$; this is the asserted identity with the same $J,K$ and digits.

*Hypothesis of Claim 2 at $(a',b')$.* The proof of Claim 2 uses only the identity $A(a')=B(b')$ and the finite places. It gives a contradiction (also if one of the numbers is $0$, with $v(0)=+\infty$: if for instance $v(a')<0$ and $b'=0$, then $v(A(a'))<0\le v(B(0))$). So $(a,b)$ has no exact coincidence.

*Hypothesis of Claim 3 at $(a',b')$.* If $a'b'\ne0$, Proposition 2.1 shows that $\operatorname{Lev}(a,b)$ is finite. The estimate (0.1) is used for the real pair $(a,b)$, the valuation for $(a',b')$.

*Degenerate points* (if $v(0)=+\infty$ is admitted in the hypothesis). If $a'=0\ne b'$, then $B(b')\ne0$ by Lemma 0(a), so $A(0)\ne0$ and $J=0$. If $b'=0\ne a'$, in the same way $K=0$, and $J\le c_4/\theta$ by (0.1). If $a'=b'=0$, take a point of the normalization of $\Gamma$ over $(0,0)$, and let $p,q$ be the orders of vanishing of the functions $x,y$ there; $1\le p,q<\infty$, since $x$ and $y$ are not identically $0$ on the irreducible curve $\Gamma$ ($a,b\ne0$). As $A(x)=B(y)$ on $\Gamma$ and $A(x)$, $B(y)$ have the lowest terms $x^J$, $y^K$, $Jp=Kq$; now argue as in Proposition 2.1 with $\kappa=\frac pq$. $\square$

# 3. Claims 5 and 6

**Proposition 3.1.** *Let $a',b'$ be units of a number field $F$ with $|\sigma(a')|,|\sigma(b')|\notin[\frac12,2]$ for every embedding $\sigma:F\to\mathbb C$. There is a computable $C=C(a,b,a',b')$ such that $J\le C$ for every exact coincidence $(J,K,c)$ of $(a,b)$ for which also $A(a')=B(b')$.*

Proof. For the archimedean places $v$ let $x_v=n_v\log|\sigma_v(a')|$, $y_v=n_v\log|\sigma_v(b')|$, so $l(a')=(x_v)$, $l(b')=(y_v)$; all $x_v,y_v\ne0$, and $\sum_vx_v=\sum_vy_v=0$, because $a',b'$ are units. As $A,B\in\mathbb Z[x]$, $A(\sigma_v(a'))=B(\sigma_v(b'))$. By Lemma 0(b) there is $c_3=c_3(a',b')$ with

(3.1) $|M_vx_v-N_vy_v|\le c_3$ for all $v$, where $M_v=J$ if $x_v<0$, $M_v=M$ if $x_v>0$; $N_v=K$ if $y_v<0$, $N_v=N$ if $y_v>0$.

*Case 1: $x_vy_v<0$ for some $v$.* Then $M_vx_v$ and $-N_vy_v$ do not have opposite signs, so $J|x_v|\le M_v|x_v|\le c_3$.

*Case 2: $x_vy_v>0$ for all $v$.* Let $\mathcal P=\{v:x_v<0\}$, $\mathcal Q=\{v:x_v>0\}$; the same sets belong to $y$, and both are non-empty, because the sums are $0$. By Dirichlet's theorem $l(\mathcal O_F^*)$ is a discrete subgroup of a real vector space. Hence *$l(a')\ne\theta\,l(b')$*: otherwise the numbers $\{m\theta+n:m,n\in\mathbb Z\}$, which are dense in $\mathbb R$ as $\theta\notin\mathbb Q$, would give elements $m\,l(a')+n\,l(b')=(m\theta+n)\,l(b')\ne0$ of this group arbitrarily close to $0$ (note $l(b')\ne0$).

*Case 2a: $x_v\ne\theta y_v$ for some $v\in\mathcal P$.* By (3.1) $|Jx_v-Ky_v|\le c_3$, and by (0.1) $|K-J\theta|\le c_4$. So $J\,|x_v-\theta y_v|\le c_3+c_4|y_v|$.

*Case 2b: $x_v=\theta y_v$ for all $v\in\mathcal P$.* Then $\sum_{\mathcal Q}x_v=-\sum_{\mathcal P}x_v=-\theta\sum_{\mathcal P}y_v=\theta\sum_{\mathcal Q}y_v>0$. If all quotients $x_v/y_v$, $v\in\mathcal Q$, were equal, they would be equal to $\theta$, and $l(a')=\theta l(b')$. So there are $v,w\in\mathcal Q$ with $D=x_vy_w-x_wy_v\ne0$. By (3.1) $|Mx_v-Ny_v|\le c_3$ and $|Mx_w-Ny_w|\le c_3$. Multiply by $y_w$ and $y_v$ and subtract: $M|D|\le c_3(y_v+y_w)$. As $J<M$, this bounds $J$.

The case and the numbers $x_v,y_v,D$ depend only on $a,b,a',b'$. So $J\le C$. $\square$

**Claim 5: PROVED.** Proposition 3.1 with $(a',b')=(a,b)$. $\square$

**Claim 6: PROVED.** By Claim 4 every exact coincidence of $(a,b)$ satisfies $A(a')=B(b')$. Apply Proposition 3.1 with $F=\mathbb Q(a',b')$. $\square$

(The irrational number $\theta$ is that of the real pair $(a,b)$. Nothing is assumed about $\log|\sigma(a')|/\log|\sigma(b')|$.)

# 4. Claim 7

**Theorem P** (packing-cantor-sums-5, used as proved). *Let $H(n)\subset\{0,\dots,n-c_1-1\}$ and $L(n)=\sum_{J<n-c_1,\,J\notin H(n)}\varphi_{n-J}(\xi_J)$. If $|H(n)|\le H$ and $L(n)\le\Lambda$ for infinitely many $n$, then $P^s(C_a+\lambda C_b)>0$.*

The claim is made precise as follows.

**Claim 7: PROVED.** *Let $\mathcal J$ be a finite set of levels, and suppose that there are sets $H(n)\subset\{0,\dots,n-c_1-1\}$ and numbers $H,\Lambda$ with*
$$|H(n)|\le H,\qquad\sum_{J<n-c_1,\ J\notin H(n)\cup\mathcal J}\varphi_{n-J}(\xi_J)\le\Lambda\qquad\text{for infinitely many }n .$$
*Then $P^s(C_a+\lambda C_b)>0$.* So the levels in $\mathcal J$ can be left out in the criterion, however large $\varphi_{n-J}(\xi_J)$, $J\in\mathcal J$, is.

Proof. Apply Theorem P with $H'(n)=H(n)\cup(\mathcal J\cap\{0,\dots,n-c_1-1\})$ and the bounds $H+|\mathcal J|$, $\Lambda$; neither depends on $n$. $\square$

In particular, for $\lambda=1$ and a pair with $\operatorname{Lev}(a,b)$ finite (Claims 1–6), take $\mathcal J=\operatorname{Lev}(a,b)$: all levels with an exact coincidence can be removed, without any condition on the number of digits of the coincidences.

# 5. Remarks

1. *What is quoted.* Dirichlet's unit theorem (only that $l(\mathcal O_F^*)$ is discrete), and Theorem P for Claim 7. Everything else is proved here. No result on linear equations in units is needed.

2. *How $\theta\notin\mathbb Q$ enters.* Not in Claims 1, 2. In Claims 3–6 through (0.1): $K/J$ is close to $\theta$, while a finite place forces $K/J$ to be a fixed rational number, and the archimedean places would force $l(a')=\theta\,l(b')$.

3. *Interpretation.* Claim 7 is a statement about the sufficient criterion of Theorem P. It does not say that positivity is decided by the remaining levels: Theorem P is an implication in one direction.

4. *Points to look at first.* Lemma 0(b) (bounds that do not depend on the digits; here $|\sigma(\cdot)|\notin[\frac12,2]$ is used); Case 2b of Proposition 3.1; in Claims 4 and 6 the fact that $\theta$ belongs to $(a,b)$ and the valuations or absolute values to $(a',b')$; the degenerate points in Claim 4.

5. *Not checked:* Theorem P itself, novelty, literature.
