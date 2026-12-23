Curated by Paata Ivanisvili

# Blind reconstruction (level 1): Burkholder's functional along the heat flow

21 December 2026 (PT). Input: only `blind_statements_A.md`. Code: `code_blind_A/`.

| Statement | Verdict |
|---|---|
| Claim (all $1<p<\infty$, $p\ne2$) | **VALID**, own complete proof. Stronger conclusion: one explicit $f$, the same for all $p$, with $I(0)=0$, $I(t)>0$ for **every** $t>0$, and $I(t)\to0$. The black box is not used. |

**Idea.** Radial stretchings are extremal, but they stay radial, so $I(t)\equiv0$ for them. Inside the unit disc, where the extremal $z\mapsto z$, $1/\bar z$ is the identity, we insert two radial bubbles centred at $\pm\frac12$. This keeps $I(0)=0$ and destroys the radial symmetry. For gradient fields $f=\nabla U$ with $\Delta U\ge0$ the functional counts the superfluous local minima of $\frac s2|z-w|^2-U(z)$ (Lemma 3), and at every time $t>0$ there are some.

Notation: $z=x+iy$, $\mathbb C=\mathbb R^2$; $D(a,\rho)$ is an open disc, $D=D(0,1)$; for a matrix $A$, $|A|=|a_+|+|a_-|$. Clearly $|B_p(A)|\le C_p|A|^p$.

## 1. The function and $I(0)=0$
Let $k(s)=\min(4s,\frac1{16s})$ for $0<s\le\frac14$ (so $k(\frac14)=\frac14$, $k(\frac18)=\frac12$) and
$$f(z)=\begin{cases}1/\bar z,&|z|\ge1,\\ \pm\frac12+k(|\zeta|)\frac{\zeta}{|\zeta|},\ \ \zeta=z\mp\frac12,& z\in D_\pm:=D(\pm\frac12,\frac14),\\ z,&\text{elsewhere in }D.\end{cases}$$
The pieces agree on $|z|=1$ and on $|\zeta|=\frac14$. So $f$ is bounded and Lipschitz, and $f(-z)=-f(z)$. Almost everywhere
$$\partial f=u:=\begin{cases}1&\text{in }D\setminus(D_+\cup D_-)\\4&|\zeta|<\frac18\\0&\frac18<|\zeta|<\frac14\text{ or }|z|>1\end{cases},\qquad \bar\partial f=\begin{cases}0&\text{where }u>0\\-\frac1{16}\bar\zeta^{-2}&\frac18<|\zeta|<\frac14\\-\bar z^{-2}&|z|>1\end{cases}.$$
Hence $|Df(z)|\le C(1+|z|)^{-2}$ and $Df\in L^q(\mathbb C)$ for all $1<q\le\infty$.

*$I(0)=0$.* Let $p>2$. Where $u>0$, $B_p(Df)=-u^p$; elsewhere $B_p(Df)=(p-1)|\bar\partial f|^p$. First, $(p-1)\int_{|z|>1}|z|^{-2p}dA=\pi$. Secondly, the integral over $D_+$ (or $D_-$) is
$$-4^p\,\tfrac\pi{64}+(p-1)16^{-p}\int_{1/8}^{1/4}s^{-2p}\,2\pi s\,ds=-\tfrac{4^p\pi}{64}+\pi\bigl(\tfrac{4^p}{64}-\tfrac1{16}\bigr)=-|D_\pm| .$$
So $I(0)=-|D|+\pi=0$. For $1<p<2$ the integrand is $-\frac1{p-1}$ times the previous one ($\frac{u^p}{p-1}$ and $-|\bar\partial f|^p$), so again $I(0)=0$.

## 2. The structure of $f_t$, $t>0$
$f_t=e^{t\Delta}f$ and $Df_t=e^{t\Delta}(Df)$. For fixed $t>0$:

(a) $f_t$ is real-analytic on $\mathbb R^2$ (the Gauss kernel is entire and $f$ is bounded), odd, and $|f_t(z)|\le C_t(1+|z|)^{-1}$, $|Df_t(z)|\le C_t(1+|z|)^{-2}$: these bounds hold for $f$, $Df$ and survive convolution with a Gaussian, since $1+|z-w|\ge\frac{1+|z|}{1+|w|}$.
(b) $u_t:=\partial f_t=e^{t\Delta}u$ is real and positive. As $\operatorname{Im}\partial f_t=\frac12\operatorname{curl}f_t=0$, there is a real-analytic even function $U_t$ with $f_t=\nabla U_t$, i.e. $Df_t=D^2U_t$ and $\frac12\Delta U_t=u_t$. The eigenvalues of $D^2U_t$ are
$$\lambda_1=u_t+|\bar\partial f_t|=|Df_t|,\qquad\lambda_2=u_t-|\bar\partial f_t| .$$
(c) $U_t$ is not radial. Otherwise $u_t$ would be radial; $e^{t\Delta}$ commutes with rotations and is injective on $L^2$, so $u$ would be radial. But on $|z|=\frac12$, $u=4$ near $\frac12$ and $u=1$ near $\frac i2$.

## 3. A counting formula
**Lemma 1.** Let $\tilde L(A)=L(A)-(|a_+|^2-|a_-|^2)=\bigl[|a_-|^2-(1-|a_+|)^2\bigr]\mathbf 1_{|A|>1}$. Then
$$B_p(A)=\tfrac{p(p-1)(p-2)}2\int_0^\infty s^{p-1}\tilde L(A/s)\,ds\ \ (p>2),\qquad B_p(A)=\tfrac{p(2-p)}2\int_0^\infty s^{p-1}L(A/s)\,ds\ \ (1<p<2),$$
and the same integrals with absolute values are at most $C_p|A|^p$.
*Proof.* Let $x=|a_+|$, $y=|a_-|$, $S=x+y$. For $p>2$ the integral is $\int_0^S(2xs^{p-2}-s^{p-1}-(x^2-y^2)s^{p-3})ds=S^{p-1}\bigl[\frac{2x}{p-1}-\frac{x+y}p-\frac{x-y}{p-2}\bigr]=\frac{2}{p(p-1)(p-2)}[(p-1)y-x]S^{p-1}$. For $p<2$ it is $\int_S^\infty(x^2-y^2)s^{p-3}ds+\int_0^S(2xs^{p-2}-s^{p-1})ds=S^{p-1}\bigl[\frac{x-y}{2-p}+\frac{2x}{p-1}-\frac{x+y}p\bigr]=\frac2{p(2-p)}[\frac x{p-1}-y]S^{p-1}$. The absolute bounds are clear. ∎

**Lemma 2.** For $t>0$, $I(t)=c_p\int_0^\infty s^{p-1}E_t(s)ds$ with $c_p>0$ and $E_t(s):=\int_{\mathbb C}\tilde L(Df_t/s)\,dA$.
*Proof.* $Df_t\in L^p$, so Fubini and Lemma 1 give this for $p>2$, and for $p<2$ with $L$ in place of $\tilde L$. Now $\int L(Df_t/s)-\int\tilde L(Df_t/s)=s^{-2}\int\det Df_t\,dA$, where $\det Df_t\in L^1$ by (a), and $\int_{|z|<R}\det Df_t\,dA=\frac12\oint_{|z|=R}(f^1_tdf^2_t-f^2_tdf^1_t)=O(R\cdot R^{-1}\cdot R^{-2})\to0$. ∎

For $s>0$, $w\in\mathbb C$ let $\Psi_{s,w}(z)=\frac s2|z-w|^2-U_t(z)$. Since $\nabla U_t$ is bounded, $\Psi_{s,w}(z)\to\infty$ as $|z|\to\infty$, uniformly for $|w|\le1$.

**Lemma 3.** Let $N_s(w)$ be the number of critical points of $\Psi_{s,w}$ at which its Hessian is positive definite. Then
$$E_t(s)=\int_{\mathbb C}(N_s(w)-1)\,dw,\qquad N_s(w)\ge1\ \text{ for a.e. }w .$$
In particular $E_t(s)\ge0$ for every $s>0$.
*Proof.* Let $T(z)=z-\frac1sf_t(z)$. Then $\nabla\Psi_{s,w}=s(T(z)-w)$, $D^2\Psi_{s,w}=s\,DT$, and $DT=I-\frac1sD^2U_t$ has the eigenvalues $1-\frac{\lambda_i}s$. As $\partial f_t=u_t>0$, on $\{\lambda_1>s\}$ we have $\tilde L(Df_t/s)=\frac{|\bar\partial f_t|^2}{s^2}-(1-\frac{u_t}s)^2=-(1-\frac{\lambda_1}s)(1-\frac{\lambda_2}s)=-\det DT$. So $E_t(s)=-\int_{\{\lambda_1>s\}}\det DT\,dA$, over a bounded set by (a). $T$ is smooth and $T-\mathrm{id}$ is bounded; so $T$ is proper and, through the proper maps $z-\frac\tau sf_t$, $0\le\tau\le1$, homotopic to the identity: it has degree 1. By Sard's theorem a.e. $w$ is a regular value; for such $w$ the set $T^{-1}(w)$ is finite and $\sum_{T(z)=w}\operatorname{sign}\det DT(z)=1$. The points of $T^{-1}(w)$ with $\lambda_1<s$ have sign $+1$ and are exactly those counted by $N_s(w)$; points with $\lambda_1=s$ do not occur. By the area formula
$$-\int_{\{\lambda_1>s\}}\det DT\,dA=-\int_{\mathbb C}\ \sum_{T(z)=w,\ \lambda_1(z)>s}\operatorname{sign}\det DT(z)\,dw=\int_{\mathbb C}(N_s(w)-1)\,dw .$$
$\Psi_{s,w}$ has a global minimum. For a regular value $w$ its Hessian there is non-degenerate and $\ge0$, hence positive definite; so $N_s(w)\ge1$. ∎

## 4. $I(t)>0$ for every $t>0$
Fix $t>0$ and let $s_0=\lambda_1(0)\ge u_t(0)>0$. For $0<s<s_0$ let $\Psi_s=\Psi_{s,0}$, $M(s)=\min\Psi_s$ and $Z_s=\{\Psi_s=M(s)\}$. $Z_s$ is compact and non-empty, $Z_s=-Z_s$ because $U_t$ is even, and $0\notin Z_s$ because $D^2\Psi_s(0)$ has the eigenvalue $s-s_0<0$.

**Step 1. If $E_t(s)=0$, then $Z_s$ is connected.** Suppose $Z_s=K_1\cup K_2$ with disjoint non-empty compact sets. Choose a bounded open $O\supset K_1$ with $\overline O\cap K_2=\emptyset$, and $R$ with $\overline O\cup K_2\subset D(0,R)$ and $\Psi_{s,w}\ge M(s)+1$ on $\{|z|\ge R\}$ for $|w|\le1$. There is $\eta\in(0,\frac13)$ with $\Psi_s\ge M(s)+3\eta$ on $\partial O$. For $|w|\le w_0$ small, $|\Psi_{s,w}-\Psi_s|\le\eta$ on $D(0,R)$. Then the minima of $\Psi_{s,w}$ over $\overline O$ and over $\overline{D(0,R)}\setminus O$ are $\le M(s)+\eta$, while $\Psi_{s,w}\ge M(s)+2\eta$ on $\partial O$ and $\ge M(s)+1$ on $|z|=R$. So both are attained at interior points, which are two different local minima of $\Psi_{s,w}$. If $w$ is a regular value of $T$, both Hessians are positive definite. So $N_s(w)\ge2$ for a.e. $|w|<w_0$, and $E_t(s)\ge\pi w_0^2>0$ by Lemma 3.

**Step 2. $E_t(s)>0$ on a subset of $(0,s_0)$ of positive measure.** Suppose $E_t(s)=0$ for a.e. $s\in(0,s_0)$. On $Z_s$ we have $\nabla\Psi_s=0$, that is $f_t(z)=sz$. So on $Z:=\bigcup_{0<s<s_0}Z_s\subset\mathbb C\setminus\{0\}$
$$W(z):=\operatorname{Re}\bigl(\overline{iz}\,f_t(z)\bigr)=\partial_\theta U_t(z)=0,\qquad\text{and}\qquad\Lambda(z):=|z|^{-2}\operatorname{Re}(\bar zf_t(z))=s\ \text{ on }Z_s .$$
$M$ is concave (an infimum of affine functions of $s$), hence continuous; so $Z=\{z\ne0:0<\Lambda(z)<s_0,\ \Psi_{\Lambda(z)}(z)=M(\Lambda(z))\}$ is a Borel set. Let $P\subset(0,s_0)\times S^1$ be its image under the smooth map $z\mapsto(\Lambda(z),z/|z|)$ of $\mathbb C\setminus\{0\}$. The slice of $P$ at $s$ is the image of $Z_s$. For a.e. $s$, by Step 1, it is a connected subset of the circle, and it contains two antipodal points since $Z_s=-Z_s$; so its length is at least $\pi$. By Fubini $|P|\ge\pi s_0>0$. A locally Lipschitz map sends null sets to null sets, so $|Z|>0$. The function $W$ is real-analytic on $\mathbb R^2$ and vanishes on a set of positive measure, so $W\equiv0$ and $U_t$ is radial. This contradicts 2(c).

By Lemma 2, $E_t\ge0$ (Lemma 3) and Step 2, $I(t)>0$ for every $t>0$.

## 5. Decay and conclusion
For $g\in L^p$, $1<p<\infty$, $\|e^{t\Delta}g\|_p\to0$ as $t\to\infty$: $e^{t\Delta}$ is a contraction on $L^p$, $\|e^{t\Delta}g\|_p\le Ct^{-(1-1/p)}\|g\|_1$ for $g\in L^1\cap L^p$, and these $g$ are dense. So $|I(t)|\le C_p\|Df_t\|_p^p\to0$. Together: $I(0)=0$, $I(t)>0$ for all $t>0$, $I(t)\to0$, and $t\mapsto I(t)$ is not monotone. ∎

For $p>2$ and $\varphi=\bar\partial f$ we have $\mathcal B\varphi=\partial f$, $\mathcal B$ commutes with $e^{t\Delta}$, and $\int b(\mathcal B\varphi_t,\varphi_t)\,dA=-I(t)$: it starts at $0$, is negative for all $t>0$ and returns to $0$, as stated.

## 6. Remarks and special cases
1. *The bubbles are needed.* For $f_0=z$ in $D$, $1/\bar z$ outside, $e^{t\Delta}f_0=g(r)e^{i\theta}$ with $|g'|\le g/r$, and $B_p$ becomes the exact derivative $\mp\frac{c}{r}(g^pr^{2-p})'$; so $I(t)=0$ for all $t$. In Section 4 the sets $Z_s$ are then circles.
2. *No use of the black box.* Lemma 3 proves $\int L(Df/s)\,dA\ge0$ and $\int B_p(Df)\,dA\ge0$ directly for smooth decaying gradient fields $f=\nabla U$ with $\Delta U>0$.
3. *$p=2$.* $B_2=-\det$, so $I\equiv0$; the exclusion of $p=2$ is necessary.
4. *Large times (heuristic, confirmed numerically, not used).* The first non-radial term of $f_t$ is a quadrupole coming from $\int u\,w^3\bar w\,dA\ne0$; the second variation of the functional gives $I(t)\sim C_pt^{-p-3}$, $C_p>0$.

## 7. Numerical checks (own code, double precision; outputs in `code_blind_A/results.txt`)
* `check_heat_flow.py`: $I(t)$ for $p=1.2,1.5,3,4,6$ and ten times $0.003\le t\le4$: always positive. For example $p=3$: $1.1\cdot10^{-7}$ ($t=0.003$), $1.2\cdot10^{-4}$ ($t=0.03$), $8.5\cdot10^{-6}$ ($t=0.1$), $9.9\cdot10^{-11}$ ($t=1$). For $t\le0.001$ the value is below the quadrature error. The ratio to the prediction of Remark 4 tends to $1$ (for $p=1.2$: $0.51,0.77,0.88,0.94,0.98$ at $t=0.2,0.5,1,2,4$). The radial control $f_0$ gives $0$ up to $10^{-11}$.
* `check_degree.py`, $t=0.06$: $E_t(s)$ computed from $\tilde L$ and as the area enclosed by the caustic $T(\{\lambda_1=s\})$ agree (7 digits for $s\ge0.6$); $c_p\int s^{p-1}E_t(s)ds$ and $I(t)$ agree to 7 digits ($5.954668\cdot10^{-6}$, $3.935034\cdot10^{-5}$, $1.401417\cdot10^{-4}$ for $p=1.5,3,4$); for $s=0.8$ the minimisers of $\Psi_s$ are the two points $\pm0.8735\,i$, with positive definite Hessians.

## 8. Literature verdict
Searched on arXiv only, 22:44–22:46 PT on 21 December 2026, after Sections 1–7 were written (22:43 PT). No text from a copy of this repository appeared.
* I found **no source for the claim** (non-monotonicity of $\int B_p(Df_t)$ along the heat flow). The search was short and not exhaustive.
* The question is natural: arXiv:2608.06367 (August 2026) proves quasiconvexity of the planar Dacorogna–Marcellini energy by monotonicity of the energy along the heat flow. The present example shows that this method cannot work for $B_p$ in the same form.
* Lemma 3 is **not new in substance**. Quasiconvexity of $L$ and $B_p$ on symmetric matrices, by counting local minima with the area formula, is arXiv:2608.23388 (Guerra, August 2026, Theorem 1.1, Corollary 1.3, Lemma 4.3), following Šverák. New here, as far as I can see, is only its use for strict positivity along the flow (Section 4).
* Black box, checked at the source although it is not used: arXiv:2609.28311v2 states Theorem 1 and Corollary 2 on the torus, $\int_Q[L(A+D\phi)-L(A)]\ge0$ and the same for $B_p$, for all $A$ and all smooth periodic $\phi$. The version of the sheet on $\mathbb C$ is the case $A=0$, after rescaling and density of compactly supported smooth functions.

## 9. Status
The claim is proved completely. Imported facts are only textbook ones: Sard's theorem, degree of proper maps, the area formula, null sets of zeros of real-analytic functions, $L^p$ properties of the heat semigroup. No correction of the statement is needed; "for all sufficiently large $t$" can be replaced by "for all $t>0$", with one $f$ for all $p$.
