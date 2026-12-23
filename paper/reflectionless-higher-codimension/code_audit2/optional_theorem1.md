Curated by Paata Ivanisvili

# A stronger form of Theorem 1 (optional, for a second reader)

Paper: `paper/reflectionless-higher-codimension`, final version of 22 December 2026. Numbers without the letter S, such as (2.3), (3.4), (C2), (F7), Lemma 2.3 and [17], refer to that version, and so does "Section". The sections of this file are called Parts 1–7, and "Step" without a section means a step of Part 4. [17] is `paper/flat-reflectionless-measures` (final).

**State: one reader only, the second paper auditor, who found it. It is not in the paper and not on the sheets.** If a second reader confirms it, `code_audit2/optional_theorem1.diff` puts it into the final `main.tex` (`patch -p1`; tested: 24 pages, no warnings). The older `code_audit2/optional_density.diff` contains part (a) only and is superseded.

## Part 1. Statement

Let $2\le n<d$ and $\mu\in\mathcal R=\mathcal R(d,n,c_0,C_0)$, $\Sigma=\operatorname{supp}\mu$, $S$ the singular set. Let
$$\Theta(x)=\lim_{r\to0}r^{-n}\mu(B(x,r)).$$
The limit exists for almost every $x\in\Sigma$, and $\mu=\omega_n^{-1}\Theta\,\mathcal H^n$ on $\Sigma\setminus S$, because $\mu(S)=0$ (Lemma 2.4) and $\Sigma\setminus S$ is a $C^1$ manifold.

**Theorem 1′.**
- **(a)** Let $U$ be a nonempty relatively open subset of $\Sigma$. If for almost every $x\in U$ we have $\mu(B(x,r))\le\Theta(x)\,r^n$ for all $r>0$, then $\mu$ is flat.
- **(b)** There is $\kappa_1>0$, depending only on $d,n,c_0,C_0$, such that $\mu$ is flat if for almost every $x\in\Sigma$ we have $\mu(B(x,r))\le(1+\kappa_1)\,\Theta(x)\,r^n$ for all $r>0$.

**(b) contains Theorem 1.** Let $c\,r^n\le\mu(B(x,r))\le(1+\kappa_0)\,c\,r^n$ for all $x\in\Sigma$, $r>0$, with $\kappa_0\le1$. Then $\mu/c\in\mathcal R(d,n,1,2)$ and $\Theta\ge c$. So $\kappa_0=\min(1,\kappa_1(d,n,1,2))$ is allowed.

**What is new against Theorem 1.** No lower bound of the ratio by its value elsewhere is needed: the density $\Theta$ may vary from point to point. Part (a) is local in the point $x$. The theorem of Kirchheim and Preiss is not used. In words: a measure in $\mathcal R$ that is not flat has, in every piece of its support, points at which the density ratio is larger at some positive scale than in the limit $r\to0$.

## Part 2. Why this is plausible (not part of the proof)

Let $x$ be a point near which $\Sigma$ and the density of $\mu$ are smooth. Then the computation in Step 1 of Section 4 gives the identity
$$\int_0^\infty\Bigl(\frac{\mu(B(x,r))}{r^n}-\Theta(x)\Bigr)\frac{dr}{r^2}=\int\frac{\operatorname{dist}(y,x+T_x)^2}{|x-y|^{n+3}}\,d\mu(y).\tag{S0}$$
Indeed, $\operatorname{tr}_{T_x}D^2u_s(x)+\partial_s^2\widetilde u(x,s)=(n+1)\int\operatorname{dist}(y,x+T_x)^2(|x-y|^2+s^2)^{-(n+3)/2}d\mu(y)$ by (3.1), and $\operatorname{tr}_{T_x}D^2u_s(x)=\Delta_\Sigma(u_s|_\Sigma)(x)-\mathbf h\cdot\nabla u_s(x)\to0$ as $s\to0$. The left side of (S0) is $\frac1{n+1}\lim_{s\to0}\partial_s^2\widetilde u(x,s)$ by formula (S6) in Part 4. For such a point one $x$ is enough: if the ratio never exceeds its limit, then $\Sigma\subset x+T_x$.

The paper proves only that $\Sigma\setminus S$ is $C^1$ (in fact $C^{1,1/2}$). The proof below replaces the Laplacian on $\Sigma$ by the minimal-surface argument of Section 3.3 and needs no more regularity.

Test of the signs in (S0) with the two terms that vanish here: `optional_theorem1_check.py`, unit spheres in dimensions 2 to 5 and 8, agreement to 15 digits. For the unit sphere $S^2\subset\mathbb R^3$, which is not reflectionless, the identity reads $3\pi=-\pi+4\pi$.

## Part 3. Step 0: a sharper form of (1.5)

Let $A$, $Y$, $T$ be as in Section 3.3. So $A\subset\Sigma\setminus S$ is a bounded Borel set, $\partial Y=\partial[A]$, and $T$ has least mass among the chains with $\partial T=Z=[A]+Y$. For $y\in Y\setminus\Sigma$ let $(\nabla u)^\perp(y)$ be the component of $\nabla u(y)$ orthogonal to the approximate tangent space of $Y$ at $y$. **Claim:**
$$b\,\mu(A\setminus Y)+\int_{T\setminus\Sigma}\operatorname{tr}_TD^2u\,d\mathcal H^{n+1}\le\int_{Y\setminus\Sigma}|(\nabla u)^\perp|\,d\mathcal H^n.\tag{S1}$$

*Right side.* In Step 1 of Section 3.3 the chain $\Psi_\#([0,s]\times Z)$ is swept out by $Z$ under the flow of $-X$. Its mass is at most the integral of the Jacobian of $\Psi$ over $[0,s]\times Z$. At $(0,y)$ this Jacobian is $|X(y)\wedge\tau_1\wedge\dots\wedge\tau_n|=|X^\perp(y)|$, where $\tau_i$ is an orthonormal basis of the approximate tangent space of $Z$ at $y$, and it changes by $O(s)$, because $X$ is $C^1$ with compact support. So (3.6) holds with $|X^\perp|$ in place of $|X|$. With $X=\nabla u_\varepsilon$ and $\varepsilon\to0$ this gives (3.7) with $|(\nabla u)^\perp|$ in place of $|\nabla u|$; on $\Sigma\setminus S$ the whole gradient $\nabla u_\varepsilon$ tends to $0$.

*Left side.* Let $A'\subset A\setminus Y$ be compact, and let $N_\varepsilon$ be the set of all points at distance less than $R\varepsilon$ from $A'$. In Step 3 of Section 3.3 only points $y\in T\cap N_\varepsilon$ contribute to $\int_{A'}F_\varepsilon\,d\mathcal H^n$. So
$$\int_{A'}F_\varepsilon\,d\mathcal H^n\le(1+\eta)\,\omega_nR^n\int_{T\cap N_\varepsilon}\operatorname{tr}_TD^2u_\varepsilon\,d\mathcal H^{n+1}.$$
Let $y\in T\setminus\Sigma$. Since $A'\subset\Sigma$ is compact, $y\notin N_\varepsilon$ for small $\varepsilon$, and $\operatorname{tr}_TD^2u_\varepsilon(y)\to\operatorname{tr}_TD^2u(y)$ by (2.7) in $\mathbb R^{d+1}$. All these traces are nonnegative. By Fatou's lemma
$$\int_{T\setminus\Sigma}\operatorname{tr}_TD^2u\,d\mathcal H^{n+1}\le\liminf_{\varepsilon\to0}\int_{T\setminus N_\varepsilon}\operatorname{tr}_TD^2u_\varepsilon\,d\mathcal H^{n+1}.$$
Add the two inequalities and use (3.8) and the new (3.7):
$$\frac{b\,\theta_R\,\mu(A')}{1+\eta}+\int_{T\setminus\Sigma}\operatorname{tr}_TD^2u\,d\mathcal H^{n+1}\le\int_{Y\setminus\Sigma}|(\nabla u)^\perp|\,d\mathcal H^n.$$
Let $\eta\to0$, $R\to\infty$, $A'\uparrow A\setminus Y$. This is (S1).

## Part 4. Proof of (a)

Suppose that $\mu$ is not flat. For $x\in\Sigma\setminus S$ let $T_x$ be the tangent space of $\Sigma$ at $x$. $C'$ denotes constants that may depend on $\mu$ and on a compact subset of $\Sigma\setminus S$.

### Step 1: the tilt of $\Sigma$ is $o(s^{1/2})$

**Claim.** For every $x\in\Sigma\setminus S$
$$\int_{B(x,s)}\operatorname{dist}(y,x+T_x)\,d\mu(y)=o(s^{n+3/2})\qquad(s\to0),\tag{S2}$$
and on a compact subset of $\Sigma\setminus S$ the left side is at most $C's^{n+3/2}$ for $0<s\le1$.

1. *$E(x,s)\le\mathcal E(x,s)\le C's^{1/2}$ on compact subsets.* By Lemma 2.3(i) $E(x,r)\to0$ as $r\to0$. If $E(x,2r)$ is small, then $E(y,r)$ is small for all $y\in\Sigma$ near $x$. So by compactness one radius $r$ serves for the whole compact set, and (F7) applies.
2. *$E(x,s)=o(s^{1/2})$.* [17, Lemma 3.4] says: if $\mathcal E(x,r)\le\varepsilon_1$, then $E(x,s)\le\frac12\mathcal E(x,r)$ for $\frac r4\le s\le r$. The proof is by contradiction. It starts with measures $\mu_j$ with $\delta_j=\mathcal E_{\mu_j}(0,1)\to0$ and $E_{\mu_j}(0,s_j)>\frac12\delta_j$, and it ends with $E_{\mu_j}(0,s_j)=o(\delta_j)$. The number $\frac12$ occurs only in these two places. So for every $\vartheta>0$ there is $\varepsilon_1(\vartheta)>0$ such that $\mathcal E(x,s)\le\varepsilon_1(\vartheta)$ implies $E(x,s)\le\vartheta\,\mathcal E(x,s)$. Since $\mathcal E(x,s)\le C's^{1/2}\to0$, the claim follows.
3. *Planes.* Let $P_t$ be an optimal plane for $E(x,t)$. By [17, Lemma 3.1] with the radius $t/2$, $|\operatorname{dist}(y,P_t)-\operatorname{dist}(y,P_{t/2})|\le C(E(x,t)+E(x,t/2))\,s$ for $y\in B(x,s)$, $0<t\le s$. By Lemma 2.3(ii) the planes $(P_t-x)/t$ tend to $T_x$, so $\operatorname{dist}(y,P_t)\to\operatorname{dist}(y,x+T_x)$ as $t\to0$. Add over $t=s,\frac s2,\frac s4,\dots$:
$$|\operatorname{dist}(y,P_s)-\operatorname{dist}(y,x+T_x)|\le Cs\sum_{k\ge0}E(x,2^{-k}s)=o(s^{3/2})\qquad(y\in B(x,s)).$$
4. *Conclusion.* $\int_{B(x,s)}\operatorname{dist}(y,P_s)\,d\mu\le(C_0s^n)^{1/2}(s^{n+2}E(x,s)^2)^{1/2}=o(s^{n+3/2})$. With 3. this is (S2). The uniform bound follows in the same way from 1.

### Step 2: the gradient at height $s$ above $\Sigma\setminus S$

Let $\widetilde u$ be the potential on $\mathbb R^{d+1}$ and $u_s=\widetilde u(\cdot,s)$, as in Section 3.2. Let $x\in\Sigma\setminus S$, and let $v_s(x)$ be the component of $\nabla u_s(x)\in\mathbb R^d$ orthogonal to $T_x$. **Claim:**
$$|v_s(x)|=o(s^{1/2})\quad(s\to0),\qquad|v_s|\le C's^{1/2}\ \text{ on compact subsets of }\Sigma\setminus S,\ 0<s\le1.\tag{S3}$$
Subtract (2.3) in $\mathbb R^{d+1}$ at the points $(x,s)$ and $(x,\sigma)$, $0<\sigma<s$, and let $\sigma\to0$. Since $\nabla u_\sigma(x)\to0$ by (3.4),
$$\nabla u_s(x)=\lim_{\sigma\to0}\int(x-y)\Bigl[(|x-y|^2+s^2)^{-\frac{n+1}2}-(|x-y|^2+\sigma^2)^{-\frac{n+1}2}\Bigr]d\mu(y).$$
The bracket is at most $C\min(|x-y|^{-n-1},s^2|x-y|^{-n-3})$ in absolute value, and the component of $x-y$ orthogonal to $T_x$ has length $\operatorname{dist}(y,x+T_x)$. Let $a(t)=\sup_{0<t'\le t}t'^{-n-3/2}\int_{B(x,t')}\operatorname{dist}(y,x+T_x)\,d\mu(y)$; so $a(t)\to0$ as $t\to0$ by (S2), and $a(t)\le C'$ for $t\le1$. Split into shells $2^is\le|x-y|<2^{i+1}s$.
- Shells with $i<0$: at most $C\sum_{i<0}(2^is)^{-n-1}a(s)(2^{i+1}s)^{n+3/2}\le C\,a(s)\,s^{1/2}$.
- Shells with $i\ge0$ and $2^{i+1}s\le1$: at most $C\sum_is^2(2^is)^{-n-3}a(2^{i+1}s)(2^{i+1}s)^{n+3/2}\le C\,s^{1/2}\sum_i2^{-3i/2}a(2^{i+1}s)=o(s^{1/2})$.
- The rest, $|x-y|\ge\frac12$: at most $Cs^2\int_{|x-y|\ge1/2}|x-y|^{-n-2}\,d\mu(y)\le Cs^2$.

### Step 3: a vertical chain in $\mathbb R^{d+1}$

$\Sigma\setminus S$ is dense in $\Sigma$, so there is $x_0\in U\setminus S$. Let $A=\Sigma\cap B(x_0,\varrho)$ with $\varrho\in(0,\frac14)$ so small that $\overline A\subset U\setminus S$; further conditions on $\varrho$ follow in Step 4. By (C6) we may assume $\mathcal H^{n-1}(\Sigma\cap\partial B(x_0,\varrho))<\infty$. By (C5) $\partial[A]$ has finite mass and is carried by $\Sigma\cap\partial B(x_0,\varrho)$. From now on $\varrho$ is fixed, and $o(\cdot)$ refers to $s\to0$. For $0<s<\varrho$ let
$$Y_s=[A]\times\{s\}+\partial[A]\times[0,s].$$
Modulo 2, $\partial([A]\times[0,s])=[A]\times\{0\}+[A]\times\{s\}+\partial[A]\times[0,s]=[A]+Y_s$. So $\partial Y_s=\partial[A]$. Let $T^{(s)}$ have least mass in $\mathbb R^{d+1}$ among the chains with boundary $[A]+Y_s$. The nearest point projection to the convex hull of $\overline A\times[0,s]$ has Lipschitz constant 1 and fixes this boundary. So we may assume that $T^{(s)}$ lies in this convex hull.

We apply (S1) in $\mathbb R^{d+1}$ to $\mu\in\mathcal R(d+1,n,c_0,C_0)$, with $\widetilde u$ in place of $u$. The set $S$ is the same, $\mathcal H^n(A\cap Y_s)=0$ and $\mathcal H^n(Y_s\cap\Sigma)=0$. Let $W(x,s)=\partial_s\widetilde u(x,s)$. At $(x,s)$, $x\in A$, the gradient of $\widetilde u$ is $(\nabla u_s(x),W(x,s))$ and the tangent space of $Y_s$ is $T_x\times\{0\}$; the normal component has length $(W^2+|v_s|^2)^{1/2}$. On $\partial[A]\times[0,s]$ the last coordinate direction is tangential, so the normal component has length at most $|\nabla u_t(x)|$. Hence
$$b\,\mu(A)+\int_{T^{(s)}\setminus\Sigma}\operatorname{tr}_{T^{(s)}}D^2\widetilde u\,d\mathcal H^{n+1}\le\int_A\bigl(W(x,s)^2+|v_s(x)|^2\bigr)^{1/2}d\mathcal H^n(x)+\int_0^s\int_{\partial[A]}|\nabla u_t|\,d\mathcal H^{n-1}\,dt.\tag{S4}$$

- *The wall.* $|\nabla u_t|\le\Lambda$, and $\nabla u_t\to0$ on $\Sigma\setminus S$ as $t\to0$ by (3.4). By dominated convergence the last integral is $o(s)$.
- *The horizontal part of the gradient.* $W(x,s)\ge\int_{B(x,s)}s\,(2s^2)^{-(n+1)/2}d\mu\ge c$. Since $(W^2+v^2)^{1/2}\le W+v^2/(2W)$, the first integral on the right is at most $\int_AW(x,s)\,d\mathcal H^n+C\int_A|v_s|^2\,d\mathcal H^n$. By (S3) and dominated convergence the last term is $o(s)$.
- *The vertical part.* By the last component of (2.3) in $\mathbb R^{d+1}$ and by integration over the balls $B(x,r)$,
$$W(x,s)=\int\frac{s\,d\mu(y)}{(|x-y|^2+s^2)^{(n+1)/2}}=\int_0^\infty\frac{(n+1)\,s\,r}{(r^2+s^2)^{(n+3)/2}}\,\mu(B(x,r))\,dr.\tag{S5}$$
If $\mu(B(x,r))$ is replaced by $\Theta(x)r^n$, the last integral becomes $b\,\Theta(x)/\omega_n$, by (1.3). Therefore
$$W(x,s)-\frac{b\,\Theta(x)}{\omega_n}=(n+1)\,s\int_0^\infty\frac{r\,\bigl(\mu(B(x,r))-\Theta(x)r^n\bigr)}{(r^2+s^2)^{(n+3)/2}}\,dr.\tag{S6}$$
By the assumption in (a) this is at most $0$ for almost every $x\in A$. So $\int_AW(x,s)\,d\mathcal H^n\le\int_Ab\,\omega_n^{-1}\Theta\,d\mathcal H^n=b\,\mu(A)$.

Together: $\displaystyle\int_{T^{(s)}\setminus\Sigma}\operatorname{tr}_{T^{(s)}}D^2\widetilde u\,d\mathcal H^{n+1}\le o(s)\quad(s\to0).\qquad$ (S7)

### Step 4: the left side of (S7) is at least $cs$

*Mass of $T^{(s)}$.* Let $\pi$ be the orthogonal projection of $\mathbb R^{d+1}$ to the $(n+1)$-plane $T_{x_0}\oplus\mathbb Re_{d+1}$. If $\varrho$ is small, then $A$ is a graph over a part of $x_0+T_{x_0}$, so $\pi$ is injective on $A\times[0,s]$. The chain $\pi_\#(T^{(s)}+[A]\times[0,s])$ has no boundary, so it is $0$ by (C4). Hence $\mathbf M(T^{(s)})\ge\mathbf M(\pi_\#([A]\times[0,s]))=c_2s$ with $c_2=\mathcal H^n(\pi(A))>0$.

*Trace.* For every $(n+1)$-dimensional subspace $H$ of $\mathbb R^{d+1}$
$$\int_{|y-x_0|\ge1}\frac{|(x_0-y)_{H^\perp}|^2}{|x_0-y|^{n+3}}\,d\mu(y)>0.$$
Otherwise $\Sigma\setminus B(x_0,1)\subset x_0+H$. Then all blow-downs of $\mu$ have their support in an $(n+1)$-plane, they are flat by (F5), and $\mu$ is flat, a contradiction. The integral with $z$ in place of $x_0$ in the integrand is a continuous function of $(z,H)$ for $|z-x_0|\le\frac12$, and the set of all $H$ is compact. So there are $c_1>0$ and $\varrho_1>0$ such that it is at least $c_1$ for all $H$ and $|z-x_0|\le2\varrho_1$. By (2.7) and (3.1) $\operatorname{tr}_HD^2\widetilde u(z)\ge(n+1)c_1$ for these $z\notin\Sigma$. We take $\varrho\le\varrho_1$. The convex hull of $\overline A\times[0,s]$ lies in the ball $|z-x_0|\le2\varrho$, and $\mathcal H^{n+1}(\Sigma)=0$. So the left side of (S7) is at least $(n+1)c_1c_2s$. The constants $c_1$, $c_2$ do not depend on $s$. For $s\to0$ this contradicts (S7). $\square$

## Part 5. Proof of (b)

Suppose that there is no $\kappa_1$. The condition in (b) is invariant under similarities, since $\Theta$ of $A\mapsto r^{-n}\mu(\mathcal T(A))$ is $\Theta\circ\mathcal T$. As in Step 2 of Section 4 (by (F6), (F1), (F2)) there are $\mu_j\in\mathcal R$ that satisfy the condition with $\kappa_1=\frac1j$, with $0\in\Sigma_j$, $E_{\mu_j}(0,1)\ge\varepsilon_0/2$ and $\mu_j\to\mu\in\mathcal R$.

**Claim.** $\mu(B(x,r))\le\Theta(x)r^n$ for all $r>0$ and almost every $x\in\Sigma$.

Let $x\in\Sigma\setminus S(\mu)$ be a point where $\Theta(x)$ exists, and let $0<\eta<\frac14$. For almost every small $t\in(0,\eta)$
$$\mu(\partial B(x,t))=0,\qquad\mu(B(x,t))<(1+\eta)\Theta(x)t^n,\qquad\mathcal H^n(\Sigma\cap B(x,t))>(1-\eta)\omega_nt^n.$$
Fix such a $t$. For large $j$ the second and the third inequality hold for $\mu_j$ and $\Sigma_j$ as well: the second by weak convergence; the third because $[\Sigma_j\cap B(x,t)]\to[\Sigma\cap B(x,t)]$ in the flat norm (Lemma 2.5) and the mass is lower semicontinuous (C1). Let $\Theta_j$ be the density of $\mu_j$. The mean value of $\Theta_j$ over $\Sigma_j\cap B(x,t)$ with respect to $\mathcal H^n$ is $\omega_n\mu_j(B(x,t))/\mathcal H^n(\Sigma_j\cap B(x,t))<\frac{1+\eta}{1-\eta}\Theta(x)$. So the set of all points of $\Sigma_j\cap B(x,t)$ at which $\Theta_j$ is at most this number has positive measure, and it contains a point $x_j$ for which the condition with $\kappa_1=\frac1j$ holds. For $r>t$ we have $B(x,r-t)\subset B(x_j,r)$, hence
$$\mu(B(x,r-t))\le\liminf_j\mu_j(B(x,r-t))\le\liminf_j\,(1+\tfrac1j)\Theta_j(x_j)r^n\le\frac{1+\eta}{1-\eta}\,\Theta(x)\,r^n.$$
Let $\eta\to0$; then $t\to0$. So $\mu(B(x,r'))\le\Theta(x)r^n$ for all $r'<r$, and the claim follows.

By (a) with $U=\Sigma$ the measure $\mu$ is flat. So $E_{\mu_j}(0,1)\to0$ by (2.2), a contradiction. $\square$

## Part 6. What a second reader should check first

1. **Step 1, item 2.** The claim on the proof of [17, Lemma 3.4]: the number ½ is used only at the beginning and at the end. This is the only place where a proof, and not only a statement, of another text is used. Without the "o" the proof fails: from $|v_s|\le C's^{1/2}$ alone the error in Step 3 would be of the same order $s$ as the gain in Step 4.
2. **(S1):** the normal component on the right side, and the additional term on the left side. It is used in $\mathbb R^{d+1}$, so the regularization of Section 3.2 then lives in $\mathbb R^{d+2}$.
3. **Step 3:** $\partial Y_s=\partial[A]$ modulo 2, the tangent planes of the two parts of $Y_s$, and the sign in (S6).
4. **Step 4:** the order of the choices. First $x_0$, $c_1$, $\varrho$, then $c_2$, then $s\to0$.
5. **Part 5:** the choice of $x_j$. No convergence of the densities $\Theta_j$ is used, only their mean value over a small ball.

## Part 7. Credits and limits

- For uniform measures the computation behind (S0) is, in another form, the identity of Engelstein and Guillén-Mola [11, Lemma 3.1]. The searches described in `AUDIT_paper_2.md`, Section 4, and one separate web query found no text with (a) or (b).
- The statement does not touch the open question. A measure in $\mathcal R$ that is not flat may well have larger density ratios at positive scales.
- If one shows that $\Sigma\setminus S$ and the density are smooth, then (S0) holds at every regular point, and (a) needs only one point $x$. I have not tried to prove this.
