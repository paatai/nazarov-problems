Curated by Paata Ivanisvili

# Blind reconstruction A, symmetric bodies (level 1): the smallest volume of bodies of constant width with many symmetries

Input: `blind_statements_A_symmetric.md` (md5 6a0a03b31769a6e64ba6649408f62775) and `/tmp/work/RULES_BLIND2.md`; I also know my own report `blind_reconstruction_A.md` and `blind_statements_A.md`. Nothing else of the target folder was opened, no sheet, no git history. Started 22 December 2026, 04:04 PT. First version with all proofs 04:14 PT, final version 04:19 PT.

## 0. Verdicts

| Claim | Verdict | What is proved here |
|---|---|---|
| Theorem 5(a): $\Phi_G(K)\ge\Phi_G(M_n)$ for all $n$, all $G$, all $G$-invariant $K$ of constant width $2$ | **VALID** | complete proof (Section 2) |
| Theorem 5(b): $\operatorname{Vol}K\ge e^{-\varepsilon_nn}\operatorname{Vol}M_n$ if $k_n(\log n)/n\to0$; the smallest effective radius tends to $r_0$ | **VALID** | complete proof (Sections 3, 4), with an explicit $\varepsilon_n$ |
| Theorem 5(c): the same limit $r_0$ for bodies with the symmetries of a regular $n$-simplex | **VALID** | complete proof (Section 5) |

No correction of the statements is necessary. Used from the black boxes: $M_n$ has constant width $2$; the two upper bounds $\limsup(\operatorname{Vol}M_n/\kappa_n)^{1/n}\le r_0$ and $\limsup(\operatorname{Vol}U_n/\kappa_n)^{1/n}\le r_0$ together with the properties of $U_n$ quoted there; Jung's theorem (only for a ball inside $K$, in (b)). The lower bound $\liminf(\operatorname{Vol}M_n/\kappa_n)^{1/n}\ge r_0$, which (b) and (c) need and which is not among the black boxes, is proved in Section 4.

*Idea.* Let $x\in K$ maximize the product of the gaps. The reciprocals of the gaps of $x$ then form a concave sequence $\lambda$, and $\Phi_G(K)$ is determined by the support function of $K$ at a vector $\theta(\lambda)$ whose coordinates have sum $0$ in every block. The product of the $\lambda_i$ does not change if $\theta$ is replaced by $-\theta$. The diameter of $K$ and the reversal of the order of the coordinates give an upper bound for $h_K(-\theta)$, hence a lower bound for $h_K(\theta)=2|\theta|-h_K(-\theta)$; and a rearrangement of $\lambda$ shows that $M_n$ is the worst case. For the volume: the convex hull of the orbit of $x$ has the volume $e^{o(n)}n^n\Phi_G(K)$ (one block), and this is also an upper bound for the volume of an invariant convex body.

---

## 1. Notation and first facts

The blocks are $b=1,\dots,k$; the coordinates in the block $b$ are numbered $x^b_1,\dots,x^b_{n_b}$. Let $N=n-k=\sum_b(n_b-1)$ and
$$\mathcal W=\{x\in\mathbb R^n:\ x^b_1\le x^b_2\le\dots\le x^b_{n_b}\ \text{for all }b\},\qquad u^b_i(x)=x^b_{i+1}-x^b_i\quad(1\le i<n_b).$$
$\mathcal W$ is a convex cone, every $G$-orbit meets it, and $\operatorname{gap}_G(x)=\prod_{b,i}u^b_i(x)$ for $x\in\mathcal W$. So $\Phi_G(K)=\max_{K\cap\mathcal W}\prod u^b_i$ for $G$-invariant $K$. If $N=0$, all empty products are $1$ and (a) is trivial; let $N\ge1$. Blocks with $n_b=1$ contribute nothing to sums and products over $i$.

Let $\mathcal L$ be the set of all families $\lambda=(\lambda^b_i)_{0\le i\le n_b}$ with $\lambda^b_0=\lambda^b_{n_b}=0$ and $\lambda^b_i>0$ for $0<i<n_b$. Let $\pi(\lambda)=\prod_b\prod_{0<i<n_b}\lambda^b_i$, and let $\theta=\theta(\lambda)\in\mathbb R^n$ be the vector $\theta^b_i=\lambda^b_{i-1}-\lambda^b_i$ $(1\le i\le n_b)$. Its coordinates have the sum $0$ in every block, and by summation by parts
$$\langle y,\theta(\lambda)\rangle=\sum_b\sum_{0<i<n_b}\lambda^b_i\,(y^b_{i+1}-y^b_i)\qquad(y\in\mathbb R^n).\tag{1.1}$$
$\lambda^b$ is concave on $\{0,\dots,n_b\}$ if and only if $\theta^b$ is nondecreasing. Let $\mathcal L_c$ be the set of the $\lambda\in\mathcal L$ with concave $\lambda^b$ for all $b$.

*Rearrangement.* If $\theta$ is nondecreasing in every block, then $\langle y,\theta\rangle$ does not decrease if the coordinates of $y$ are put into nondecreasing order in every block. So for $G$-invariant compact $K$, $h_K(\theta)=\max_{y\in K\cap\mathcal W}\langle y,\theta\rangle$.

**Lemma 1.1.** Let $K$ be a $G$-invariant compact convex set with $\Phi_G(K)>0$. Let $x\in K\cap\mathcal W$ with $\operatorname{gap}_G(x)=\Phi_G(K)$ and $\lambda^b_i=1/u^b_i(x)$ for $0<i<n_b$, $\lambda^b_0=\lambda^b_{n_b}=0$. Then $\sum_{b,i}\lambda^b_iu^b_i(y)\le N$ for all $y\in K\cap\mathcal W$; $\lambda\in\mathcal L_c$; $h_K(\theta(\lambda))=N$; and $\Phi_G(K)=1/\pi(\lambda)$.

*Proof.* The concave function $\sum\log u^b_i$ on the convex set $K\cap\mathcal W$ has its maximum at $x$, where it is differentiable. So its derivative in the direction $y-x$ is $\le0$: $\sum\frac{u^b_i(y)-u^b_i(x)}{u^b_i(x)}\le0$. This is the first claim. By (1.1) it says $\langle y,\theta\rangle\le N=\langle x,\theta\rangle$ for $y\in K\cap\mathcal W$, $\theta=\theta(\lambda)$. Let $i<j$ be two indices in a block $b$, and let $\tau\in G$ be the transposition of $x^b_i$ and $x^b_j$. For small $\varepsilon>0$ the point $y=(1-\varepsilon)x+\varepsilon\tau x$ belongs to $K$ and to $\mathcal W$, because all $u^b_i(x)$ are positive. So $0\ge\langle\tau x-x,\theta\rangle=(x^b_j-x^b_i)(\theta^b_i-\theta^b_j)$ and $\theta^b_i\le\theta^b_j$. Hence $\lambda\in\mathcal L_c$, and $h_K(\theta)=N$ by the remark on rearrangement. $\square$

**Lemma 1.2.** Let $K'\subset\mathbb R^n$ be compact and $G$-invariant. Then $h_{K'}(\theta(\lambda))\ge N\,(\pi(\lambda)\Phi_G(K'))^{1/N}$ for all $\lambda\in\mathcal L$.

*Proof.* Take $x'\in K'\cap\mathcal W$ with $\operatorname{gap}_G(x')=\Phi_G(K')$. By (1.1) and the inequality between the arithmetic and the geometric mean $h_{K'}(\theta(\lambda))\ge\sum\lambda^b_iu^b_i(x')\ge N(\pi(\lambda)\Phi_G(K'))^{1/N}$. $\square$

---

## 2. Proof of (a)

For a function $\varphi$ on $\{0,1,\dots,m\}$ let $\mathsf E(\varphi)=\sum_{j=1}^m(\varphi(j)-\varphi(j-1))^2$. So $|\theta(\lambda)|^2=\sum_b\mathsf E(\lambda^b)$. We use two facts.

**(E1)** *If $\varphi(0)=0\le\varphi$ and $\mu$ is the least concave majorant of $\varphi$, then $\mathsf E(\mu)\le\mathsf E(\varphi)$.* The function $\mu$ interpolates $\varphi$ linearly between consecutive points where $\mu=\varphi$; these include $0$ and $m$. On each such interval of length $l$, $(\sum\Delta\varphi)^2\le l\sum(\Delta\varphi)^2$.

**(E2)** $\mathsf E(\varphi\vee\psi)+\mathsf E(\varphi\wedge\psi)\le\mathsf E(\varphi)+\mathsf E(\psi)$ *for the pointwise maximum and minimum.* For one step from $(\varphi,\psi)=(a,a')$ to $(b,b')$ both sides are equal if $(a-a')(b-b')\ge0$. If $a\ge a'$ and $b\le b'$, the difference (right side minus left side) is $(b-a)^2+(b'-a')^2-(b'-a)^2-(b-a')^2=2(a-a')(b'-b)\ge0$.

**Proposition 2.1.** For every $\lambda\in\mathcal L_c$ there is $\lambda''\in\mathcal L_c$ such that for $\theta=\theta(\lambda)$, $\theta''=\theta(\lambda'')$:
(i) $\pi(\lambda'')\ge\pi(\lambda)$; (ii) $|\theta''|\le|\theta|$; (iii) every compact $G$-invariant set $K$ of diameter at most $2$ satisfies $h_K(-\theta)\le\sqrt2\,|\theta''_-|$.

*Proof.* We construct $\lambda''$ in every block separately. Fix a block, write $m=n_b\ge2$, $\lambda=\lambda^b$, and let $i_0\in\{1,\dots,m-1\}$ be an index with $\lambda_{i_0}=\Lambda:=\max\lambda$. Let
$$\varphi_1(j)=\begin{cases}\lambda_j&j\le i_0\\\Lambda&j\ge i_0\end{cases},\qquad\varphi_2(j)=\begin{cases}\lambda_{m-j}&j\le m-i_0\\\Lambda&j\ge m-i_0\end{cases}\qquad(0\le j\le m).$$
Both functions are concave, nondecreasing, $0$ at $0$ and positive for $j\ge1$. Moreover
$$\lambda_i=\min(\varphi_1(i),\varphi_2(m-i))\quad(0\le i\le m),\qquad\mathsf E(\lambda)=\mathsf E(\varphi_1)+\mathsf E(\varphi_2).\tag{2.1}$$
Let $\varphi^\vee=\varphi_1\vee\varphi_2$, $\varphi^\wedge=\varphi_1\wedge\varphi_2$, $i_1=\min(i_0,m-i_0)\le\frac m2$. Then $\varphi^\vee(j)=\Lambda$ for $j\ge i_1$ and $\varphi^\wedge(j)=\Lambda$ for $j\ge m-i_1$. Let $\mu$ be the least concave majorant of $\varphi^\vee$; it is nondecreasing, $\mu(0)=0$, $\mu\le\Lambda$, and $\mu(j)=\Lambda$ for $j\ge i_1$. Put
$$\lambda''_i=\mu(i)\ \ (0\le i\le i_1),\qquad\lambda''_i=\varphi^\wedge(m-i)\ \ (i_1\le i\le m).$$
Both formulas give $\Lambda$ for $i=i_1$. $\varphi^\wedge$ is concave as the minimum of concave functions; so $\lambda''$ is concave and nondecreasing on $[0,i_1]$, concave and nonincreasing on $[i_1,m]$, hence concave. It is positive for $0<i<m$ and $0$ at the ends.

*(i)* $\prod_{0<i<m}\lambda''_i=\prod_{0<j<i_1}\mu(j)\cdot\Lambda\cdot\prod_{0<j<m-i_1}\varphi^\wedge(j)\ge\prod_{0<j<i_1}\varphi^\vee(j)\varphi^\wedge(j)\cdot\Lambda\cdot\prod_{i_1\le j<m-i_1}\varphi^\wedge(j)$. Here $\varphi^\vee\varphi^\wedge=\varphi_1\varphi_2$. Let $i_1=i_0$. For $i_0\le j<m-i_0$ we have $\varphi_1(j)=\Lambda\ge\varphi_2(j)$, so $\varphi^\wedge(j)=\varphi_2(j)$, and the last expression is $\prod_{0<j<i_0}\varphi_1(j)\cdot\Lambda\cdot\prod_{0<j<m-i_0}\varphi_2(j)=\prod_{0<i<m}\lambda_i$. If $i_1=m-i_0$, exchange $\varphi_1$ and $\varphi_2$.

*(ii)* The differences of $\lambda''$ on $[0,i_1]$ are those of $\mu$, which is constant afterwards; those on $[i_1,m]$ are up to the sign those of $\varphi^\wedge$. By (E1), (E2), (2.1) $\mathsf E(\lambda'')=\mathsf E(\mu)+\mathsf E(\varphi^\wedge)\le\mathsf E(\varphi^\vee)+\mathsf E(\varphi^\wedge)\le\mathsf E(\lambda)$. Sum over the blocks.

*(iii)* The negative coordinates of $\theta''^b$ are the numbers $-(\mu(i)-\mu(i-1))$, $i\le i_1$, as far as they are not $0$. So $|\theta''_-|^2=\sum_b\mathsf E(\mu^b)$. Let $\mu^s(i)=\min(\mu(i),\mu(m-i))$. This is symmetric about $\frac m2$; since $i_1\le\frac m2$, it equals $\mu$ on $[0,i_1]$, $\Lambda$ on $[i_1,m-i_1]$, and it decreases symmetrically on $[m-i_1,m]$. So $\mathsf E(\mu^s)=2\,\mathsf E(\mu)$. By (2.1) $\lambda_i\le\min(\varphi^\vee(i),\varphi^\vee(m-i))\le\mu^s(i)$.
Let $q\in K$ with $\langle q,-\theta\rangle=h_K(-\theta)$. As $-\theta$ is nonincreasing in every block, we may assume that $q$ is nonincreasing in every block. Let $\delta^b_i=q^b_i-q^b_{i+1}\ge0$, let $\sigma\in G$ reverse the order of the coordinates in every block, and $p=\frac12(q-\sigma q)$, i.e. $p^b_i=\frac12(q^b_i-q^b_{n_b+1-i})$. Then $p^b_i-p^b_{i+1}=\frac12(\delta^b_i+\delta^b_{n_b-i})$, and by (1.1) and the symmetry of $\mu^s$
$$h_K(-\theta)=\sum_{b,i}\lambda^b_i\delta^b_i\le\sum_{b,i}\mu^{s,b}(i)\,\delta^b_i=\sum_{b,i}\mu^{s,b}(i)\,\frac{\delta^b_i+\delta^b_{n_b-i}}2=-\langle p,\hat\theta\rangle\le|p|\,|\hat\theta|,\qquad\hat\theta=\theta(\mu^s).$$
$\sigma q\in K$, so $|p|\le1$; and $|\hat\theta|^2=\sum_b\mathsf E(\mu^{s,b})=2|\theta''_-|^2$. $\square$

**Theorem 2.2.** Let $K$ be a $G$-invariant body of constant width $2$ in $\mathbb R^n$, or in a $G$-invariant subspace $H$ of $\mathbb R^n$ that contains all vectors whose coordinates have the sum $0$ in every block. Then $\Phi_G(K)\ge\Phi_G(M_n)$.

*Proof.* $\Phi_G(K)>0$, because $K$ has interior points in $H$, and the interior contains points with different coordinates in every block. Let $\lambda$ be as in Lemma 1.1, $\theta=\theta(\lambda)\in H$, and $\lambda'',\theta''$ as in Proposition 2.1. $K$ has diameter $2$, so
$$N=h_K(\theta)=2|\theta|-h_K(-\theta)\ge2|\theta|-\sqrt2\,|\theta''_-|\ge2|\theta''|-\sqrt2\,|\theta''_-| .$$
$\theta''_-\ne0$, and the point $\sqrt2\,\theta''_-/|\theta''_-|$ has nonnegative coordinates and the norm $\sqrt2$, so it belongs to $M_n$. Hence $h_{M_n}(-\theta'')\ge\sqrt2\,|\theta''_-|$. $M_n$ has constant width $2$, therefore by Lemma 1.2 and (i)
$$N\ge2|\theta''|-h_{M_n}(-\theta'')=h_{M_n}(\theta'')\ge N\big(\pi(\lambda'')\Phi_G(M_n)\big)^{1/N}\ge N\big(\pi(\lambda)\Phi_G(M_n)\big)^{1/N}=N\Big(\frac{\Phi_G(M_n)}{\Phi_G(K)}\Big)^{1/N}.\qquad\square$$

For $H=\mathbb R^n$ this is Theorem 5(a).

---

## 3. Volume and gaps

**Lemma 3.1 (upper bound).** Let $K'$ be a compact convex $G$-invariant subset of $\{|x|\le2\}$ in $\mathbb R^n$. Then $\operatorname{Vol}K'\le4^k\,n^{k/2}\,\prod_bn_b^{n_b}\;\Phi_G(K')$.

*Proof.* If $N=0$, then $\operatorname{Vol}K'\le4^n$. Let $N\ge1$. If $\Phi_G(K')=0$, then $K'$ has no interior points. Let $\Phi_G(K')>0$. $\operatorname{Vol}K'=\prod_bn_b!\cdot\operatorname{Vol}(K'\cap\mathcal W)$. The coordinates $(x^b_1,u^b_1,\dots,u^b_{n_b-1})_b$ on $\mathcal W$ have the Jacobian $1$; $|x^b_1|\le2$, and by Lemma 1.1 the $u^b_i\ge0$ satisfy $\sum\lambda^b_iu^b_i\le N$. The volume of this simplex is $\frac{N^N}{N!}\prod\frac1{\lambda^b_i}=\frac{N^N}{N!}\Phi_G(K')\le e^N\Phi_G(K')$. With $n_b!\le e\sqrt{n_b}\,(\frac{n_b}e)^{n_b}$ we get $\operatorname{Vol}K'\le4^ke^{n-k}\Phi_G(K')\,e^{k-n}\prod_b\sqrt{n_b}\,n_b^{n_b}$. $\square$

**Lemma 3.2 (orbits).** There is an absolute constant $C$ with the following property. Let $m\ge2$, let $p$ be a concave function on $\{0,\dots,m\}$ with $p(0)=p(m)=0$ and $p(l)>0$ for $0<l<m$, and let $x_1<\dots<x_m$ with $x_{l+1}-x_l=1/p(l)$. Let $P(x)$ be the convex hull of the points that arise from $x\in\mathbb R^m$ by permutations of the coordinates. Then
$$\operatorname{Vol}_{m-1}P(x)\ge m^m\prod_{0<l<m}\frac1{p(l)}\;e^{-e(m)},\qquad e(m)=C\,m^{2/3}\log(m+1).$$

*Proof.* *Gap coordinates.* A point $y$ with $y_1\le\dots\le y_m$ and $\sum y_l=\sum x_l$ is determined by the numbers $\xi_l\ge0$, $y_{l+1}-y_l=\frac{\xi_l}{p(l)}$. On the hyperplane $\{\sum y_l=\mathrm{const}\}$ the $(m-1)$-dimensional volume element is $m^{-1/2}\prod dv_l$ in the coordinates $v_l=y_{l+1}-y_l$. (On $\mathbb R^m$ the coordinates $(\bar y,v)$, $\bar y$ the mean value, have the Jacobian $1$, and $\sqrt m\,\bar y$ is the orthogonal coordinate.) So
$$\operatorname{Vol}_{m-1}P(x)=\frac{m!}{\sqrt m}\prod_{0<l<m}\frac1{p(l)}\cdot\operatorname{Vol}\{\xi\in\mathbb R_+^{m-1}:y\in P(x)\}.\tag{3.1}$$

*When is $y\in P(x)$?* For nondecreasing $y$ with $\sum y_l=\sum x_l$: $y\in P(x)$ if and only if $\sum_{l>m-j}y_l\le\sum_{l>m-j}x_l$ for $1\le j<m$ (Rado). Indeed, by separation and rearrangement $y\in P(x)$ means $\langle y,\vartheta\rangle\le\langle x,\vartheta\rangle$ for all nondecreasing $\vartheta$, and these are the combinations of $\pm(1,\dots,1)$ and of the vectors $\mathbf 1_{\{l>m-j\}}$ with nonnegative coefficients. In terms of the gaps, $\sum_{l>m-j}(y_l-\bar y)=\sum_{0<l<m}\varkappa_j(l)(y_{l+1}-y_l)$ with
$$\varkappa_j(l)=\min(j,m-l)-\frac{j(m-l)}m .$$
$\varkappa_j$ is concave on $\{0,\dots,m\}$, vanishes at $0$ and $m$, and is positive between. So $y\in P(x)$ if and only if
$$\sum_{0<l<m}\frac{\varkappa_j(l)}{p(l)}\,\xi_l\le\sum_{0<l<m}\frac{\varkappa_j(l)}{p(l)}\qquad(1\le j<m).\tag{3.2}$$

*Slow variation.* Let $f\in\{p,\varkappa_j\}$. By concavity and $f(0)=f(m)=0$: $f(l)\ge l\,(f(l+1)-f(l))$ and $f(l)\ge(m-l)(f(l)-f(l+1))$. So $1-\frac1{m-l}\le\frac{f(l+1)}{f(l)}\le1+\frac1l$. Hence for $D\ge2$ and $D\le l<l+1\le m-D$ the function $\varkappa_j/p$ changes between $l$ and $l+1$ at most by the factor $\frac{1+1/D}{1-1/D}\le e^{3/D}$ or its inverse.

*Many good $\xi$.* Let $L=\lceil m^{1/3}\rceil$, $\eta=m^{-1/3}$, $D=\lceil3L/\eta\rceil$. If $2D+L\ge m$, then $m$ is bounded by an absolute constant; in this case we only use that (3.2) holds for all $\xi\in[0,1]^{m-1}$, so that by (3.1) $\operatorname{Vol}_{m-1}P(x)\ge\frac{m!}{\sqrt m}\prod\frac1{p(l)}$, which is enough if $C$ is large. Let $2D+L<m$. Choose $r=\lfloor\frac{m-2D+1}L\rfloor$ disjoint intervals (runs) of $L$ consecutive integers in $[D,m-D]$. Let $\xi_l\in[0,1]$ for the $l$ outside of the runs, and $\sum_{l\in J}\xi_l\le e^{-\eta}L$, $\xi_l\ge0$, for every run $J$. On a run, $\max_J\frac{\varkappa_j}p\le e^{3L/D}\min_J\frac{\varkappa_j}p\le e^\eta\min_J\frac{\varkappa_j}p$. So
$$\sum_{l\in J}\frac{\varkappa_j(l)}{p(l)}\xi_l\le e^\eta\min_J\frac{\varkappa_j}p\cdot e^{-\eta}L\le\sum_{l\in J}\frac{\varkappa_j(l)}{p(l)},$$
and (3.2) holds. The volume of the set of these $\xi$ is $\big((e^{-\eta}L)^L/L!\big)^r$. By $L!\le e\sqrt L\,(\frac Le)^L$ its logarithm is at least $r(L-\eta L-1-\frac12\log L)$, and $rL\ge m-2D-L$, $r\le\frac mL$. So it is at least
$$m-2D-L-\eta m-\frac mL\Big(1+\frac12\log L\Big)\ge m-C\,m^{2/3}\log(m+1).$$
With (3.1) and $\frac{m!}{\sqrt m}\ge(\frac me)^m$ the Lemma follows. $\square$

**Proposition 3.3.** Let $K\subset\mathbb R^n$ be a $G$-invariant body of constant width $2$. Then
$$\operatorname{Vol}K\ge\exp\Big(-C\,k\log(n+1)-\sum_be(n_b)\Big)\prod_bn_b^{n_b}\;\Phi_G(K)$$
with an absolute constant $C$ and $e(\cdot)$ from Lemma 3.2 ($e(1)=0$).

*Proof.* Let $x\in K\cap\mathcal W$ and $\lambda\in\mathcal L_c$ be as in Lemma 1.1 (if $N=0$, let $x\in K$ be arbitrary). $K$ contains the convex hull of $Gx$, which is the product $P=\prod_bP(x^b)$ (a point in blocks with $n_b=1$). By Lemma 3.2 with $p=\lambda^b$, $\operatorname{Vol}_{n-k}P\ge\prod_bn_b^{n_b}e^{-e(n_b)}\cdot\Phi_G(K)$. $P$ lies in a translate of $F^\perp$, where $F$ is the $k$-dimensional space of the vectors that are constant in every block. By Jung's theorem $K$ is contained in a ball $B(z_0,R)$, $R<\sqrt2$. A point whose distance from all points of $K$ is at most $2$ belongs to $K$. (If $z\notin K$, $x$ is the point of $K$ nearest to $z$ and $u=\frac{z-x}{|z-x|}$, then $x-2u\in K$ and $|z-(x-2u)|>2$.) So $K\supset B(z_0,2-R)\supset B(z_0,\frac12)$. For $y\in P$ and $z\in F$, $|z|\le1$, the point $(1-\frac1n)y+\frac1n(z_0+\frac12z)$ is in $K$. These points form a set of volume $(1-\frac1n)^{n-k}\operatorname{Vol}_{n-k}P\cdot(\frac1{2n})^k\kappa_k$, and $(1-\frac1n)^{n-k}\ge\frac1e$, $\kappa_k\ge k^{-k/2}$. $\square$

---

## 4. Proof of (b)

$M_n$ is invariant under all permutations of the coordinates, and $|v|^2=|v_+|^2+|v_-|^2\le2+(2-\sqrt2)^2<4$ for $v\in M_n$. So Proposition 3.3, Theorem 2.2 and Lemma 3.1 give for every $G$-invariant body $K$ of constant width $2$
$$\operatorname{Vol}K\ge e^{-\Delta(G)}\prod_bn_b^{n_b}\,\Phi_G(K)\ge e^{-\Delta(G)}\prod_bn_b^{n_b}\,\Phi_G(M_n)\ge e^{-\Delta'(G)}\operatorname{Vol}M_n,\tag{4.1}$$
$\Delta(G)=Ck\log(n+1)+\sum_be(n_b)$ and $\Delta'(G)=\Delta(G)+k\log4+\frac k2\log n$.

Let $k=k_n$ with $k_n(\log n)/n\to0$. Then $\varepsilon_n:=\sup\Delta'(G)/n\to0$, where the supremum is over all $G$ with $k_n$ blocks. In fact, let $\delta>0$ and choose $m_0$ with $e(m)\le\delta m$ for $m\ge m_0$. Then $\sum_be(n_b)\le\delta n+k_n\max_{m<m_0}e(m)$, and $k_n/n\to0$. This proves the first part of (b).

**Lemma 4.1.** $\lim(\operatorname{Vol}M_n/\kappa_n)^{1/n}=r_0$.

*Proof.* The upper bound is a black box. Let $\alpha,\beta>0$ with $\alpha^2+(\beta+\sqrt2)^2\le4$. $M_n$ contains all $v$ with $|v_+|\le\alpha$, $|v_-|\le\beta$. For $0<j<n$ the part of this set where a given set of $j$ coordinates is positive and the others are negative has the volume $2^{-j}\kappa_j\alpha^j\cdot2^{-(n-j)}\kappa_{n-j}\beta^{n-j}$. So $\operatorname{Vol}M_n\ge\binom nj2^{-n}\kappa_j\kappa_{n-j}\alpha^j\beta^{n-j}$. Let $j=\lfloor tn\rfloor$, $0<t<1$, and $\mathsf H(t)=-t\log t-(1-t)\log(1-t)$. By Stirling's formula $\frac1n\log\binom nj\to\mathsf H(t)$ and $\frac1n\log\frac{\kappa_j\kappa_{n-j}}{\kappa_n}\to\frac12\mathsf H(t)$, because $\kappa_m^{1/m}\sim(\frac{2\pi e}m)^{1/2}$. Hence
$$\liminf_n\frac1n\log\frac{\operatorname{Vol}M_n}{\kappa_n}\ge\tfrac32\,\mathsf H(t)-\log2+t\log\alpha+(1-t)\log\beta .$$
For $t=\alpha^{2/3}/(\alpha^{2/3}+\beta^{2/3})$ the right side is $\frac32\log(\alpha^{2/3}+\beta^{2/3})-\log2$. So $\liminf_n(\operatorname{Vol}M_n/\kappa_n)^{1/n}\ge\frac12(\alpha^{2/3}+\beta^{2/3})^{3/2}$ for all admissible $\alpha,\beta>0$, and by continuity also for all admissible $\alpha,\beta\ge0$. The maximum of the right side is $r_0$. $\square$

*The second part of (b).* Since $M_n$ is $G_n$-invariant, the smallest effective radius $\varrho_n$ of a $G_n$-invariant body of constant width $2$ is at most $(\operatorname{Vol}M_n/\kappa_n)^{1/n}$, and by the first part it is at least $e^{-\varepsilon_n}(\operatorname{Vol}M_n/\kappa_n)^{1/n}$. By Lemma 4.1 $\varrho_n\to r_0$. $\square$

---

## 5. Proof of (c)

Let $m=n+1$, $H=\{x\in\mathbb R^m:\sum x_i=0\}$, and let $G$ be the group of all permutations of the $m$ coordinates ($k=1$). The regular $n$-simplex with the vertices $e_i-\frac1m(1,\dots,1)$ in $H$ has $G$ as its isometry group: an isometry of $H$ that maps the simplex to itself permutes the $m$ vertices and is determined by this permutation, and every permutation occurs. Let $K$ be a body of constant width $2$ in $\mathbb R^n$ with the symmetries of a regular $n$-simplex $\Delta$. After a similarity of $\Delta$ and an isometry $\mathbb R^n\to H$ which maps the centre of $\Delta$ to $0$ we may assume that $K\subset H$ is $G$-invariant and has constant width $2$ in $H$. (The group of a simplex does not change if the simplex is dilated about its centre.)

By Theorem 2.2 with the subspace $H$, $\Phi_G(K)\ge\Phi_G(M_m)$. Let $x\in K\cap\mathcal W$ be as in Lemma 1.1. $K$ contains $P(x)$, so by Lemma 3.2 and Lemma 3.1 for $M_m$
$$\operatorname{Vol}_nK\ge\operatorname{Vol}_{m-1}P(x)\ge m^me^{-e(m)}\Phi_G(K)\ge m^me^{-e(m)}\Phi_G(M_m)\ge\frac{e^{-e(m)}}{4\sqrt m}\operatorname{Vol}_mM_m .$$
$\kappa_{n+1}/\kappa_n$ is between two powers of $n$, so by Lemma 4.1 $\liminf_n\inf_K(\operatorname{Vol}_nK/\kappa_n)^{1/n}\ge r_0$. The bodies $U_n$ show that the limit superior is at most $r_0$. $\square$

---

## 6. Checks

Script `code_blind_A/symmetric_checks.py`, output in `symmetric_checks.txt`. No proof depends on it.

1. *Proposition 2.1.* 20000 random concave families $\lambda$ with one to three blocks of sizes $2,\dots,11$, and random $q$: (i), (ii) and the monotonicity of $\theta''$ hold up to rounding errors ($10^{-14}$). The quotient of $-\langle q,\theta\rangle$ and its bound $\sqrt2\,|\theta''_-|\cdot\frac12|q-\sigma q|$ is at most $1$, and the value $1.000000$ occurs. So (iii) cannot be improved with this information.
2. *Claim (a), random bodies.* $h(x)=|x|+g(x)$ with random odd invariant $g$ (combinations of products of power sums) in $\mathbb R^3$, $\mathbb R^4$, $\mathbb R^5$; the coefficients are chosen such that $h$ is just convex (tested at 6000 points). Smallest value of $\Phi_G(K)$ against $\Phi_G(M_n)$: $0.457$ and $0.430$ for the blocks $\{3\}$; $0.0779$ and $0.0688$ for $\{4\}$; $1.00000$ and $1.00000$ for $\{2,2\}$; $0.0086$ and $0.0072$ for $\{5\}$; $0.267$ and $0.232$ for $\{3,2\}$.
3. *Claim (a), bodies near $M_n$.* $K=c_1M_n+c_2(-M_n)+c_3B^n$, $c_i\ge0$, $c_1+c_2+c_3=1$, has constant width $2$ and is invariant. For $n=3,5,8,12$ (one block) and seven choices of the $c_i$: $\log(\Phi_G(K)/\Phi_G(M_n))$ is $0$ for $K=\pm M_n$ and positive in all other cases, for instance $0.005,0.017,0.031,0.050$ for $c=(0.99,0.01,0)$.
4. *Volumes.* $(m^m\Phi_G(M_m)/\kappa_m)^{1/m}$ (one block) is $0.942,0.911,0.898,0.893$ for $m=100,300,1000,4000$; $(\operatorname{Vol}M_m/\kappa_m)^{1/m}$, computed exactly, is $0.8934,0.8916,0.8910$ for $m=100,300,1000$. Both tend to $r_0=0.890712$. The inequality of Lemma 3.1 holds in all cases.
5. *Lemma 3.2.* For $m=2000$ and $m=20000$, 40 random concave $p$ each, the points $y$ of the proof satisfy all inequalities (3.2).
6. *Special cases.* $n_b=1$ for all $b$: $\Phi_G\equiv1$. One block, $n=2$: $\theta$ and $-\theta$ belong to the same orbit, so $h_K(\theta)=|\theta|$ and $\Phi_G(K)=\sqrt2$ for all $K$. In the same way $\Phi_G(K)$ does not depend on $K$ if all $n_b\le2$. So for such groups (a) says nothing about the volume; they have $k\ge\frac n2$ blocks and are excluded in (b).

## 7. Remarks

1. *The rate in (b).* $z\mapsto z^{2/3}\log(z+e^2)$ is concave on $(0,\infty)$, so $\sum_bn_b^{2/3}\log(n_b+1)\le k\,(\frac nk)^{2/3}\log(\frac nk+e^2)$. Hence one can take
$$\varepsilon_n=C\Big(\frac{k_n\log(n+1)}n+\Big(\frac{k_n}n\Big)^{1/3}\log\Big(\frac n{k_n}+e^2\Big)\Big)$$
with an absolute constant $C$. For one block, and in (c), this is $O(n^{-1/3}\log n)$.
2. *(a) is sharp* for $M_n$ and $-M_n$, and Theorem 2.2 in the hyperplane $H\subset\mathbb R^{n+1}$ is sharp for $U_n$: the projection along $(1,\dots,1)$ does not change differences of coordinates, so $\Phi_G(U_n)=\Phi_G(M_{n+1})$.
3. *What (a) uses about $K$:* the invariance, $h_K(\theta)+h_K(-\theta)=2|\theta|$, and $|q-\sigma q|\le2$ for the one permutation $\sigma$ that reverses the order in all blocks. Jung's theorem is not used in (a).
4. *Consequence.* A body of constant width $2$ whose effective radius is smaller than $r_0$ by a fixed amount in high dimension cannot be invariant under a group $G$ with $o(n/\log n)$ blocks.

## 8. Literature

Search on 22 December 2026, 04:18–04:19 PT, after the first version with all proofs was on file (04:14 PT): web searches and the texts of the papers below. No result came from a copy of this repository.

* A. Arman, A. Bondarenko, A. Prymak, D. Radchenko, *Small volume bodies of constant width with tetrahedral symmetries*, SIGMA 21 (2025), 109 (arXiv:2406.18428): construction of $U_n$, $\operatorname{Vol}U_n<\operatorname{Vol}(0.891B^n)$ for large $n$. Question 1.3: "Is $U_n$ the minimizer of the volume among all bodies of constant width in $\mathbb E^n$ having symmetries of a regular simplex?"
* A. Prymak, *The minimum volume of a body of constant width with tetrahedral symmetry*, Hexagon preprint 2612.02994 (16 December 2026): the answer is yes for $n=3$ (for $n=2$ it is the theorem of Blaschke and Lebesgue).
* H. Wang, *Symmetric volume descent from $U_4$ and a four-dimensional lower bound*, Hexagon preprint 2610.00650 (version 2 of 30 November 2026), with an appendix due to A. Prymak: for every fixed $n\ge4$ the body $U_n$ is not even a local minimizer among the bodies with its symmetries.
* These papers contain no lower bound for the symmetric class in high dimension. The volume of permutohedra as a polynomial in the gaps (A. Postnikov, *Permutohedra, associahedra, and beyond*, arXiv:math/0507163) is known; it is not used here.

**Verdict.** As far as I can tell Theorem 5 is new. Part (c) complements the negative answer for fixed $n\ge4$: $U_n$ is not the minimizer in its symmetry class, but its volume is minimal up to a factor $e^{o(n)}$. This is consistent with the section "Not claimed" of the statements file. (I read the preprints of 2026 only as far as the quoted statements.)
