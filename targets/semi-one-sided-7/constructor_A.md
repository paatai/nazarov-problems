Curated by Paata Ivanisvili

# N134: the logarithm in Nazarov's semi-one-sided uniqueness theorem is not needed

Problem: N134 (`problems/N134-semi-one-sided-uniqueness-without-the-logarithmi/problem.tex`). Seventh attack, constructor A.
Started Tuesday 29 December 2026, 07:56 PT; restarted 11:05 and 14:33 PT; proof found 14:45-15:20 PT; first complete version 15:49 PT; final version 16:01 PT.

**Status: PROVED (positive answer to the question of the sheet, in check).** Nazarov asked (1993, after Theorem 2.4) whether the factor log ab in
e^{97 ab log ab} is superfluous. It is: there is an absolute constant C such that f = 0 whenever Phi majorizes the distribution of |f| on R, Psi majorizes
the distribution of |f^| on R_-, and liminf_{a,b -> infinity} e^{Cab}(int_a^infty Phi^2 + int_b^infty Psi^2) = 0. The proof is complete and elementary; the
only cited result beyond textbook facts is Nazarov's Turan lemma for measurable subsets of the circle. The constant is explicit but huge (no attempt to
optimize). **Not claimed:** any reasonable value of C (it is known that C >= pi^2 is necessary); the lemma (L*) of the earlier passes for sets F of measure
1/2 (we prove it for |F| >= 1 - beta_0 with an absolute beta_0 > 0, which is enough for the question); the sharp conjecture cost <= D(M,n) of
`paper/semi-one-sided-extremal`.

## 1. Claims

T = R/2 pi Z with the normalized Lebesgue measure |.|, integrals over T are with respect to it, f^(k) = int f e^{-ikx}. log^+ t = max(log t, 0).

> **Theorem A.** There is an absolute constant C_A with the following property. Let K be a finite set of positive integers, n = #K, and let f in L^2(T)
> satisfy f^(-k) = 0 for all integers k >= 1, k not in K. Then
>
>   |f^(-k)| <= exp( C_A (n + int_T log^+|f|) )  for all integers k >= 0.
>
> **Corollary B (the head lemma).** Let h in H^2(D), ||h||_2 <= 1, let N >= 0 be an integer such that at most n of the coefficients h^(k), 0 <= k < N, are
> nonzero, let F be a measurable subset of T, |F| >= 1 - beta, and int_F |h|^2 <= rho^2, 0 < rho <= 1. Then |h^(N)| <= e^{C_A(n+1)} rho^{1 - C_A beta}.
>
> **Theorem C (answer to the question).** Let f in L^2(R), f^(xi) = int f(x) e^{-2 pi i xi x} dx, and for a, b > 0 let
> alpha_f(a) = inf{ int_{R \ E} |f|^2 : |E| <= a },  beta_f(b) = inf{ int_{R_- \ Sigma} |f^|^2 : Sigma in R_-, |Sigma| <= b }.
> If liminf_{a,b -> infinity} e^{C ab}(alpha_f(a) + beta_f(b)) = 0 for some C > 128 C_A^2, then f = 0.
> Consequently Theorem 2.4 of Nazarov (1993) holds with e^{C ab} in place of e^{97 ab log ab}.
>
> **Corollary D (the extremal problem of the fifth pass).** For a finite positive measure mu on T let delta_mu = exp(-2 sum_{q>=1} mu^(q) z^q), and for a finite set
> K of positive integers let cost_mu(K) = min{ ||v||_2 : v in H^2, v(0) = 1, (delta_mu v)^(k) = 0 for k in K }. Then
> cost_mu(K) <= exp( C_A (#K + mu(T) + 1) ) for all mu and K.
>
> **Corollary E (quasianalyticity in terms of the number of negative frequencies).** Let f in L^2(T) vanish on a set of measure at least 1 - beta, C_A beta < 1, let
> q_1 < q_2 < ... be the integers q >= 1 with f^(-q) != 0, and suppose that there are infinitely many of them. Let tau_l^2 = sum_{i>l} |f^(-q_i)|^2. Then
> liminf_{l -> infinity} e^{gamma l} tau_l > 0 for gamma = C_A/(1 - C_A beta).

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem A | [proved], Sections 4-8 |
| Corollaries B, D, E | [proved], Section 9 |
| Theorem C (positive answer to N134) | [proved], Section 10 |
| Nazarov's Turan lemma on the circle for measurable sets (fact (T) below) | cited (Nazarov 1993, Theorem 1.4; statement and proof read in the author's file) |
| numerical sanity checks | [numerical], Section 13, `code_A/` |

## 3. The idea

Write $z=e^{is}$, $s=x+iy$, $y\ge0$; the term $a_kz^{-k}$ has modulus $|a_k|e^{ky}$. Let $\log|f|\le-m+D$ on the circle $y=0$ with a number $m$ and a function $D\ge0$, the *deficiency*
(in Corollary B, $m=\log\frac1\rho$ and $D=\log^+(|h|/\rho)$, a function of mean $\le\beta m+O(1)$).

1. *One scale.* Let $P$ be the part of the head with frequencies in the highest dyadic block. If $P$ were much larger than $e^{-m}$, then by Turan's lemma it would be large at most points
of the line $\mathrm{Im}\,s=y$, while $f$ is small at most points of this line. So the rest $f-P$ would have to cancel $P$ there. But the rest has lower frequencies, so it grows more slowly in $y$.
This is a contradiction if $y$ is large enough. The only loss is (number of terms) + (typical value of the harmonic extension $P_yD$). The far points where $D$ is large do not matter.
2. *No gaps are needed.* If there is no gap between $P$ and the next block $P'$, one treats $P+P'$, and a possible large size of $P'$ enters. To bound $P'$ one kills $P$ by the
operator $\prod(1-\theta/k)$, $\theta=i\,d/ds$, at the height where this costs only $C^{\#P}$. This gives a chain of inequalities for the sizes of all lower blocks in which a deviation has to
grow geometrically from block to block, with a ratio $30/29$; so the influence of the $r$-th next block is damped by a factor $2^{-\epsilon_1r}$.
3. *Many scales.* $P$ is subtracted, and one passes to the next block and to a higher line. The loss $\ell$ of each step is paid by the decrease of the mean of $D$: after the step $D$ is replaced by
$(P_hD-\ell)_+$. If the mean does not decrease enough, then the large values of $D$ are seen only from higher lines, and a weighted potential, which counts them with a factor that increases
at each step, pays. So the sum of all losses is at most $C(n+\int D)$, for any number of scales. This removes the logarithm.

## 4. Notation and facts

$\mathbb T=\mathbb R/2\pi\mathbb Z$, $|\cdot|$ and $\int$ are normalized. For $D\in L^1(\mathbb T)$, $D\ge0$, let $\bar D=\int D$, $P_0D=D$, and for $y>0$ let
$P_yD(x)=\sum_{q\in\mathbb Z}\hat D(q)e^{-|q|y}e^{iqx}$, the Poisson extension to the circle $|z|=e^{-y}$. Then $P_yP_{y'}=P_{y+y'}$, $\int P_yD=\bar D$, and $(x,y)\mapsto P_yD(x)$ is a nonnegative harmonic
function in the half-plane $y>0$, $2\pi$-periodic in $x$.

*The class $\mathcal A$.* All functions below have the form $F(s)=\sum_{k\in\mathbb Z}c_ke^{-iks}$, where $c_k=0$ for all large $k$ and $\sum_{k<0}|c_k|e^{ky}<\infty$ for $y>0$; so $F$ is holomorphic in
$\mathrm{Im}\,s>0$. We say that $F$ *has frequencies $\le\kappa$* ($\kappa\ge0$ real) if $c_k=0$ for all $k>\kappa$. *The line $H$* is $\{s:\mathrm{Im}\,s=H\}$. On the line $0$ we use boundary
values; this is needed only for functions with $\sum|c_k|^2<\infty$.

**(H1)** *Let $F\in\mathcal A$ have frequencies $\le\kappa$, let $H\ge0$ (if $H=0$, let $\sum|c_k|^2<\infty$), $A\in\mathbb R$, $D\in L^1(\mathbb T)$, $D\ge0$, and $\log|F(x+iH)|\le A+D(x)$ for almost every $x$. Then
$\log|F(x+iH+iy)|\le A+\kappa y+P_yD(x)$ for all $x$ and all $y>0$.*
Proof. Let $k_1=\lfloor\kappa\rfloor$. With $\zeta=e^{i(s-iH)}$ the function $G(\zeta)=\zeta^{k_1}F(s)=\sum_{k\le k_1}c_ke^{kH}\zeta^{k_1-k}$ belongs to $H^2(\mathbb D)$. If $G\not\equiv0$, then $\log|G|$ is at most the Poisson
integral of its boundary values, so $\log|G(e^{-y}e^{ix})|\le A+P_yD(x)$, and $|F|=e^{k_1y}|G|$.

**(H2)** (Harnack) *If $s=x+iy$, $y>0$, $0<\delta<1$ and $|t-s|\le\delta y$, then $u(t)\le\frac{1+\delta}{1-\delta}u(s)$ for every nonnegative harmonic function $u$ in the upper half-plane.*

**(T)** (Nazarov 1993, Theorem 1.4.) *Let $Q(x)=\sum_{j=1}^Nc_je^{-ik_jx}$ with different integers $k_j$, and let $S\subset\mathbb T$ be measurable, $|S|>0$. Then
$\sum_j|c_j|\le\bigl(\frac{16e}{\pi|S|}\bigr)^{N-1}\sup_S|Q|$.*
Consequence: *$|Q(x)|\ge e^{-5N}\max_j|c_j|$ for all $x$ outside of a set of measure at most $\frac14$.* Indeed, let $c=\max|c_j|>0$, and suppose that $S=\{|Q|<e^{-5N}c\}$ has measure $>\frac14$. Then
$c\le(64e/\pi)^{N-1}e^{-5N}c<c$, because $\log(64e/\pi)<4.02$. This is a contradiction.

## 5. The cuts

Let $K$ be a finite nonempty set of positive integers, $n=\#K$, $\kappa_0=\max K$, $\lambda_i=4^{-i}\kappa_0$.

**Lemma 1.** *There are numbers $\kappa_i\in[\lambda_i,2\lambda_i]$, $i\ge1$, such that, with $K_i=K\cap(\kappa_{i+1},\kappa_i]$ and $w_i=\#K_i$ for $i\ge0$, the following holds.*

(a) $2\kappa_{i+1}\le\kappa_i\le8\kappa_{i+1}$ *for $i\ge0$. The sets $K_i$ are disjoint, their union is $K$, and $\sum_iw_i=n$.*

(b) *For $0\le j\le i$ let $\Pi_{j,i}(k)=\prod_{k'\in K_j\cup\dots\cup K_{i-1}}\bigl(1-\frac k{k'}\bigr)$ (so $\Pi_{i,i}=1$). Then $e^{-4(w_j+\dots+w_i)}\le\Pi_{j,i}(k)\le1$ for $0<k\le\kappa_i$.*

*Proof.* (a) $\kappa_{i+1}\le2\lambda_{i+1}=\frac12\lambda_i\le\frac12\kappa_i$, and $\kappa_i\le2\lambda_i=8\lambda_{i+1}\le8\kappa_{i+1}$ (for $i=0$, $\kappa_0=\lambda_0$). As $\kappa_i\to0$, the union is $K$.

(b) *Choice of $\kappa_i$, $i\ge1$.* For fixed $k$ with $\lambda_i<k\le4\lambda_i$, the mean value over $\kappa\in[\lambda_i,2\lambda_i]$ of $\chi_{\{\kappa<k\}}\log\frac1{1-\kappa/k}=\chi_{\{\kappa<k\}}\log\frac k{k-\kappa}$ is at most
$\frac1{\lambda_i}\int_0^k\log\frac kt\,dt=\frac k{\lambda_i}\le4$. So we can choose $\kappa_i\in[\lambda_i,2\lambda_i]$ with
$$\sum_{k\in K,\ \kappa_i<k\le4\lambda_i}\log\frac1{1-\kappa_i/k}\le4\,\#\bigl(K\cap(\lambda_i,4\lambda_i]\bigr)\le4(w_{i-1}+w_i).$$
The last inequality holds because $\kappa_{i+1}\le\frac12\lambda_i$ and $4\lambda_i=\lambda_{i-1}\le\kappa_{i-1}$.

*The estimate.* Let $j\le i-1$ (for $j=i$ there is nothing to prove) and $0<k\le\kappa_i$. Every $k'\in K_j\cup\dots\cup K_{i-1}$ is larger than $\kappa_i$. So all factors of $\Pi_{j,i}(k)$ lie in $(0,1)$, and each of them is at
least $1-\kappa_i/k'$. We estimate the sum of $\log\frac1{1-\kappa_i/k'}$ over these $k'$. The $k'\le4\lambda_i$ contribute at most $4\,\#(K\cap(\lambda_i,4\lambda_i])$ by the choice of $\kappa_i$, and
$K\cap(\lambda_i,4\lambda_i]\subset K_{i-1}\cup K_i$ as we saw. If $k'>4\lambda_i$, then $u=\kappa_i/k'<\frac12$ and $\log\frac1{1-u}\le2u\log2<1$ by convexity; so each of these $k'$, which are other elements of
$K_j\cup\dots\cup K_{i-1}$, contributes at most $1$. Altogether the sum is at most $4(w_j+\dots+w_i)$. ∎

## 6. The main estimate

Constants: $\epsilon_1=\frac1{125}$, $q=\frac{61}{60}$, $\varrho=\frac{30}{29}$, $c_1=9$, $B=14000$, $C_1=\frac{29}4B$. We use the following numerical facts:
$$2+\log(1+8\cdot121)<c_1,\qquad 2^{\epsilon_1}<\varrho,\qquad q\,(8\varrho)^{\epsilon_1}<\varrho,\qquad 2+18\cdot182+(8B)^{\epsilon_1}<\tfrac14B .\tag{6.0}$$
(The logarithms in the third one: $0.01653+0.008\cdot2.1134<0.03344<0.03390$. The last one: $2+3276+1.1<3500$.)

**Lemma 2.** *Let $K$, $\kappa_i$, $K_i$, $w_i$ be as in Lemma 1, let $j\ge0$ with $K_j\ne\emptyset$, and let*
$$f_j(s)=\sum_{k\in K_j\cup K_{j+1}\cup\cdots}a_ke^{-iks}+g(s)\in\mathcal A,\qquad g\text{ with frequencies}\le0 .$$
*Let $H\ge0$ (if $H=0$, let the coefficients of $g$ be square summable), $m\in\mathbb R$, $D\in L^1(\mathbb T)$, $D\ge0$, and $\log|f_j(x+iH)|\le-m+D(x)$ for almost every $x$. Let $\ell\ge1$ be a number such that*
$$w_i\le2^{\epsilon_1(i-j)}\ell\quad(i\ge j),\tag{6.1}$$
$$\bigl|\{x:P_yD(x)>\ell\max(1,\kappa_jy/\ell)^{\epsilon_1}\}\bigr|\le\tfrac14\quad(y>0).\tag{6.2}$$
*Then $|a_k|e^{kH}\le e^{-m+C_1\ell}$ for all $k\in K_j$.*

*Proof.* Replacing $f_j(s)$ by $f_j(s+iH)$, that is, $a_k$ by $a_ke^{kH}$, we may assume that $H=0$. We write $f=f_j$, and for $i\ge j$ we put $r=i-j$ and $W_i=w_j+\dots+w_i$; $W_{j-1}=0$. By (6.1),
$W_i\le\ell\,2^{\epsilon_1(r+1)}/(2^{\epsilon_1}-1)$, hence
$$W_{i+1}\le182\cdot2^{\epsilon_1r}\ell .\tag{6.3}$$

**Step A (killing the higher blocks).** Let $\theta=i\frac d{ds}$ (here $i$ is the imaginary unit), so $\theta e^{-iks}=ke^{-iks}$. For $i\ge j$ let
$$F_i=\prod_{k'\in K_j\cup\dots\cup K_{i-1}}\Bigl(1-\frac\theta{k'}\Bigr)f,\qquad Y_i=\sum_{j\le i'<i}\frac{w_{i'}}{\kappa_{i'}} ,$$
so $F_j=f$ and $Y_j=0$. The coefficient of $e^{-iks}$ in $F_i$ is that of $f$ times $\Pi_{j,i}(k)$. It is $0$ for $k\in K_j\cup\dots\cup K_{i-1}$, so $F_i$ has frequencies $\le\kappa_i$. We claim that
$$\log|F_i(x+iY_i)|\le-m+c_1W_{i-1}+q^rP_{Y_i}D(x)\qquad(\text{for all }x;\ \text{for a.e. }x\text{ if }i=j).\tag{6.4}$$
For $i=j$ this is the hypothesis. Suppose that (6.4) holds for $i$. If $w_i=0$, then $F_{i+1}=F_i$, $Y_{i+1}=Y_i$, and (6.4) holds for $i+1$. Let $w=w_i\ge1$, $h=w/\kappa_i$, $\delta=\frac1{121}$, $s=x+i(Y_i+h)$, and
$|t-s|\le\delta h$. By (H1) for $F_i$ on the line $Y_i$,
$$\log|F_i(t)|\le-m+c_1W_{i-1}+\kappa_i(1+\delta)h+q^ru(t),\qquad u(x'+iy')=P_{y'}D(x').$$
Here $\kappa_i(1+\delta)h\le2w$, and $u(t)\le q\,u(s)$ by (H2), since $\delta h\le\delta\,\mathrm{Im}\,s$ and $\frac{1+\delta}{1-\delta}=q$. By Cauchy's estimates $|\theta^lF_i(s)|\le l!\,(\delta h)^{-l}\max_{|t-s|\le\delta h}|F_i(t)|$. Let $e_l\ge0$ be the
elementary symmetric functions of the numbers $1/k'$, $k'\in K_i$. As $l!\le w^l$ for $l\le w$,
$$\sum_{l=0}^we_l\,l!\,(\delta h)^{-l}\le\prod_{k'\in K_i}\Bigl(1+\frac w{\delta hk'}\Bigr)=\prod_{k'\in K_i}\Bigl(1+\frac{\kappa_i}{\delta k'}\Bigr)\le\Bigl(1+\frac8\delta\Bigr)^w,$$
because $k'>\kappa_{i+1}\ge\kappa_i/8$. Since $F_{i+1}=\sum_l(-1)^le_l\theta^lF_i$, we get
$\log|F_{i+1}(s)|\le-m+c_1W_{i-1}+2w+w\log(1+8\cdot121)+q^{r+1}u(s)$, and (6.4) for $i+1$ follows from (6.0), because $Y_{i+1}=Y_i+h$.

**Step B (the growth inequality).** Let $b_i=\log\max_{k\in K_i}|a_k|$, with $b_i=-\infty$ if $K_i=\emptyset$ or all these $a_k$ are $0$. *Let $i\ge j$ with $b_i>-\infty$, let $y>Y_i$, let $\sigma\ge0$ with
$|\{x:P_yD(x)>\sigma\}|\le\frac14$, and put $E_i=2+18W_{i+1}+q^r\sigma$. Then*
$$b_i\le\max\Bigl\{-m+7\kappa_{i+1}y,\ \max(-m,b_i,b_{i+1})-\tfrac12\kappa_{i+1}y\Bigr\}+E_i .\tag{6.5}$$

*Proof.* We write $F_i=Q+R$, where
$$Q(s)=\sum_{k\in K_i\cup K_{i+1}}\Pi_{j,i}(k)a_ke^{-iks}$$
and $R$ has frequencies $\le\kappa_{i+2}$. Let $M=\max(-m,b_i,b_{i+1})$.

*Upper bounds.* By (6.4) and (H1) for $F_i$, for all $x$
$$\log|F_i(x+iy)|\le-m+c_1W_{i-1}+\kappa_iy+q^rP_yD(x).\tag{6.6}$$
On the line $Y_i$ we have $|Q|\le(w_i+w_{i+1})e^{\max(b_i,b_{i+1})+\kappa_iY_i}$ by Lemma 1(b), and $\kappa_iY_i=\sum_{j\le i'<i}w_{i'}\kappa_i/\kappa_{i'}\le W_{i-1}$ by Lemma 1(a). As $\log(w_i+w_{i+1})\le w_i+w_{i+1}$, this gives
$\log|Q(x+iY_i)|\le M+W_{i+1}$. With (6.4), $|R|\le|F_i|+|Q|$ and $D\ge0$ we obtain $\log|R(x+iY_i)|\le\log2+M+c_1W_{i+1}+q^rP_{Y_i}D(x)$. Now (H1) for $R$, which has only frequencies $\le\kappa_{i+2}$, gives
$$\log|R(x+iy)|\le\log2+M+c_1W_{i+1}+\kappa_{i+2}y+q^rP_yD(x)\qquad\text{for all }x.\tag{6.7}$$

*Lower bound.* Let $k_*\in K_i$ with $|a_{k_*}|=e^{b_i}$. On the line $y$ the coefficient of $e^{-ik_*x}$ in $Q$ has the modulus $\Pi_{j,i}(k_*)e^{b_i+k_*y}\ge e^{b_i-4W_i+\kappa_{i+1}y}$, by Lemma 1(b) and
$k_*>\kappa_{i+1}$. $Q$ has at most $w_i+w_{i+1}$ terms. By (T), for all $x$ outside of a set of measure at most $\frac14$,
$$\log|Q(x+iy)|\ge b_i+\kappa_{i+1}y-4W_i-5(w_i+w_{i+1})\ge b_i+\kappa_{i+1}y-9W_{i+1}.\tag{6.8}$$

*Conclusion.* The set of the $x$ for which (6.8) and $P_yD(x)\le\sigma$ hold has measure at least $\frac12$. Take one of them. Since $|Q|\le2\max(|F_i|,|R|)$, (6.6), (6.7) and (6.8) give
$$b_i+\kappa_{i+1}y-9W_{i+1}\le2\log2+c_1W_{i+1}+q^r\sigma+\max\{-m+\kappa_iy,\ M+\kappa_{i+2}y\}.$$
Now $c_1+9=18$, $2\log2<2$, $\kappa_i-\kappa_{i+1}\le7\kappa_{i+1}$ and $\kappa_{i+1}-\kappa_{i+2}\ge\frac12\kappa_{i+1}$. This is (6.5).

**Step C (choice of the heights).** For $i\ge j$ let
$$y_i=\frac{B\varrho^r\ell}{\kappa_{i+1}},\qquad\sigma_i=\ell\max\Bigl(1,\frac{\kappa_jy_i}\ell\Bigr)^{\epsilon_1},\qquad r=i-j .$$
*This is admissible in Step B.* We have $\kappa_{i+1}Y_i\le\kappa_iY_i\le W_{i-1}\le182\cdot2^{\epsilon_1r}\ell<B\varrho^r\ell$ by (6.3) and (6.0); so $y_i>Y_i$. By (6.2), $|\{P_{y_i}D>\sigma_i\}|\le\frac14$.

*The size of $E_i$.* By Lemma 1(a), $\kappa_j/\kappa_{i+1}\le8^{r+1}$. So $\kappa_jy_i/\ell\le8B(8\varrho)^r$ and $q^r\sigma_i\le\ell(8B)^{\epsilon_1}\bigl(q(8\varrho)^{\epsilon_1}\bigr)^r\le(8B)^{\epsilon_1}\varrho^r\ell$ by (6.0). With (6.3),
$2^{\epsilon_1}<\varrho$ and $\ell\ge1$,
$$E_i=2+18W_{i+1}+q^r\sigma_i\le\bigl(2+18\cdot182+(8B)^{\epsilon_1}\bigr)\varrho^r\ell\le\tfrac14B\varrho^r\ell .$$

*The chain.* Let $\ell_i=b_i+m\in[-\infty,\infty)$. As $\kappa_{i+1}y_i=B\varrho^r\ell$, (6.5) gives
$$\ell_i\le\max\bigl\{\tfrac{29}4B\varrho^r\ell,\ \max(0,\ell_i,\ell_{i+1})-\tfrac14B\varrho^r\ell\bigr\}$$
if $\ell_i>-\infty$. Here $\ell_i\le\ell_i-\frac14B\varrho^r\ell$ is impossible, and $0-\frac14B\varrho^r\ell$ is smaller than the first term. Hence, for all $i\ge j$ and $r=i-j$,
$$\ell_i\le\max\bigl\{\tfrac{29}4B\varrho^r\ell,\ \ell_{i+1}-\tfrac14B\varrho^r\ell\bigr\}.\tag{6.9}$$
This is trivial if $\ell_i=-\infty$, and $\ell_i=-\infty$ for all large $i$, because $K$ is finite. We insert (6.9) for $i=j,j+1,\dots$ into each other. The result is
$$\ell_j\le\max_{r\ge0}\Bigl\{\tfrac{29}4B\varrho^r\ell-\tfrac14B\ell\sum_{0\le r'<r}\varrho^{r'}\Bigr\} .$$
Since $\varrho-1=\frac1{29}$, the sum is $29(\varrho^r-1)$, and the number in braces is $\frac{29}4B\ell$ for every $r$. So $\ell_j\le\frac{29}4B\ell=C_1\ell$, which is the claim. ∎

*Remark.* The operators in Step A are used only to prove the bounds (6.4); $f$ itself is not changed. The losses are $2^{\epsilon_1r}$, $q^r$ and $(8\varrho)^{\epsilon_1r}$ for the $r$-th block after $K_j$, and all of them are
smaller than the growth $\varrho^r$ that (6.9) can absorb. Without Step A one would have the frequency $\kappa_j$ instead of $\kappa_i$ in (6.6), that is, a loss $8^r$, and the argument would fail.

## 7. Typical values and their weighted supremum

Let $\epsilon_2=\frac{\epsilon_1}{1-\epsilon_1}=\frac1{124}$ and $\omega(t)=\min(1,\max(0,8t-1))$ for $t\in\mathbb R$. So $\omega$ is nondecreasing, $\omega(t)=0$ for $t\le\frac18$, $\omega(t)=1$ for $t\ge\frac14$, and
$\omega(t-t')\ge\omega(t)-8t'$ for $t'\ge0$. For $D\in L^1(\mathbb T)$, $D\ge0$, and $y,a>0$ put
$$\psi_D(y,a)=\int_{\mathbb T}\min(P_yD,a),\qquad\hat S_D(y)=\sup_{a>0}a\,\omega\Bigl(\frac{\psi_D(y,a)}a\Bigr).$$

**Lemma 3.** (a) *$\psi_D(y,a)$ is nondecreasing in $y$ and in $a$, $\psi_D(y,a)/a$ is nonincreasing in $a$, and $\psi_D(y,a)\le\bar D$.*
(b) *$\hat S_D(y)$ is nondecreasing in $y$, and $\hat S_D(y)\le8\bar D$.*
(c) *$|\{x:P_yD(x)>\hat S_D(y)\}|\le\frac14$.*
(d) *If $h>0$, $\ell\ge0$, $D'=(P_hD-\ell)_+$ and $G=\bar D-\overline{D'}$, then $G=\psi_D(h,\ell)$, and $\psi_{D'}(y,a)\ge\psi_D(y+h,a)-G$ for all $y,a>0$.*

*Proof.* (a) For $y'>y$, $P_{y'}D=P_{y'-y}P_yD$ is an average of values of $P_yD$, and $t\mapsto\min(t,a)$ is concave. So $\min(P_{y'}D,a)\ge P_{y'-y}\min(P_yD,a)$ by Jensen's inequality, and integration gives the first
claim. The rest is clear, since $\min(t,a)/a$ is nonincreasing in $a$.
(b) The first claim follows from (a), because $\omega$ is nondecreasing. If $\omega(\psi_D(y,a)/a)>0$, then $a<8\psi_D(y,a)\le8\bar D$; and $\omega\le1$.
(c) Let $a_0$ be the supremum of the $a>0$ with $\psi_D(y,a)\ge\frac a4$ ($a_0=0$ if there are none). For such $a$, $\omega(\psi_D(y,a)/a)=1$. So $\hat S_D(y)\ge a_0$. For $a>a_0$, Chebyshev's inequality gives
$|\{P_yD\ge a\}|\le\psi_D(y,a)/a<\frac14$. We let $a\downarrow a_0$ and get $|\{P_yD>a_0\}|\le\frac14$.
(d) $P_hD-D'=\min(P_hD,\ell)$, and $\int P_hD=\bar D$; this gives $G$. Let $v=P_y\min(P_hD,\ell)$, so $v\ge0$ and $\int v=G$. Then $P_yD'=P_{y+h}D-v$, and $\min(P_{y+h}D-v,a)\ge\min(P_{y+h}D,a)-v$. Integrate. ∎

For $\kappa>0$ let
$$\Lambda_\kappa(D)=\sup_{y>0}\ \hat S_D(y)\,\min\Bigl(1,\frac{\hat S_D(y)}{\kappa y}\Bigr)^{\epsilon_2} .$$
By Lemma 3(b), $\Lambda_\kappa(D)\le8\bar D$. Clearly $\Lambda_\kappa(D)$ does not decrease if $\kappa$ decreases.

**Lemma 4.** *If $\ell>0$ and $\ell\ge\Lambda_\kappa(D)$, then $\hat S_D(y)\le\ell\max(1,\kappa y/\ell)^{\epsilon_1}$ for all $y>0$. So (6.2) holds with $\kappa=\kappa_j$.*

*Proof.* Let $S=\hat S_D(y)>\ell$. Then $S>\Lambda_\kappa(D)$, so the minimum in the definition is less than $1$ and $\ell\ge S\,(S/\kappa y)^{\epsilon_2}$. That is, $S\le\ell^{1-\epsilon_1}(\kappa y)^{\epsilon_1}$, because
$\frac1{1+\epsilon_2}=1-\epsilon_1$ and $\frac{\epsilon_2}{1+\epsilon_2}=\epsilon_1$. The last statement follows from Lemma 3(c). ∎

## 8. The process, and the proof of Theorem A

Let $f$, $K$, $n$ be as in Theorem A. If $n=0$, then $f\in H^2$, and $\log|\hat f(0)|\le\int\log|f|\le\int\log^+|f|$. Let $n\ge1$, and take $\kappa_i,K_i,w_i$ from Lemma 1. Write $a_k=\hat f(-k)$ and
$$f_j(s)=\sum_{k\in K_j\cup K_{j+1}\cup\cdots}a_ke^{-iks}+g(s),\qquad g(s)=\sum_{k\ge0}\hat f(k)e^{iks},$$
so $f_0=f$ on the line $0$. Let $J$ be the last index with $K_J\ne\emptyset$; so $f_{J+1}=g$.

**Definition of the process.** Put $H_0=0$, $m_0=0$, $D_0=\log^+|f|$. For $j=0,1,\dots,J$:

* if $K_j=\emptyset$, let $(H_{j+1},m_{j+1},D_{j+1})=(H_j,m_j,D_j)$;
* if $K_j\ne\emptyset$, let $\Lambda_j=\Lambda_{\kappa_j}(D_j)$ and
$$\ell_j=\max\Bigl(1,\ \max_{i\ge j}2^{-\epsilon_1(i-j)}w_i,\ \Lambda_j\Bigr),\quad h_j=\frac{4\ell_j}{\kappa_j},\quad H_{j+1}=H_j+h_j,\quad D_{j+1}=(P_{h_j}D_j-\ell_j)_+,\quad m_{j+1}=m_j-(C_1+4)\ell_j .$$

**Lemma 5.** *For $0\le j\le J+1$, $\log|f_j(x+iH_j)|\le-m_j+D_j(x)$ for almost every $x$. If $K_j\ne\emptyset$, then $|a_k|\le e^{-m_j+C_1\ell_j}$ for $k\in K_j$.*

*Proof.* Induction on $j$. For $j=0$ the first claim is $\log|f|\le\log^+|f|$. Let it hold for $j\le J$. If $K_j=\emptyset$, then $f_{j+1}=f_j$, and it holds for $j+1$. Let $K_j\ne\emptyset$. The hypotheses of Lemma 2 are satisfied with
$H=H_j$, $m=m_j$, $D=D_j$ and $\ell=\ell_j$: (6.1) by the definition of $\ell_j$, and (6.2) by Lemma 4. (As $\kappa_0=\max K\in K_0$, $H_j=0$ only for $j=0$, and $f_0=f\in L^2$.) So $|a_k|e^{kH_j}\le e^{-m_j+C_1\ell_j}$ for $k\in K_j$,
which contains the second claim. On the line $H_j$ we have $f_{j+1}=f_j-\sum_{k\in K_j}a_ke^{-iks}$; so
$$|f_{j+1}(x+iH_j)|\le e^{-m_j+D_j(x)}+w_je^{-m_j+C_1\ell_j}\le(1+w_j)e^{-m_j+C_1\ell_j+D_j(x)}\le e^{-m_j+(C_1+1)\ell_j+D_j(x)},$$
because $1+w_j\le2\ell_j\le e^{\ell_j}$. $f_{j+1}$ has frequencies $\le\kappa_{j+1}$, and $\kappa_{j+1}h_j\le\frac12\kappa_jh_j=2\ell_j$. By (H1),
$$\log|f_{j+1}(x+iH_{j+1})|\le-m_j+(C_1+3)\ell_j+P_{h_j}D_j(x)\le-m_j+(C_1+4)\ell_j+(P_{h_j}D_j(x)-\ell_j)_+ .\qquad∎$$

**Lemma 6 (the potential).** *Let $\eta_1=\frac{\epsilon_2}{64}$ and $V_j=\bar D_j-\frac{\eta_1}2\Lambda_{\kappa_j}(D_j)$, $0\le j\le J+1$. Then $0\le V_j\le\bar D_j$. If $K_j=\emptyset$, then $V_{j+1}\le V_j$. If $K_j\ne\emptyset$, then
$V_j-V_{j+1}\ge c_2\Lambda_j$ with $c_2=\frac{\eta_1\epsilon_2}8$. Hence $\sum_{j\le J,\,K_j\ne\emptyset}\Lambda_j\le\bar D_0/c_2$.*

*Proof.* $\frac{\eta_1}2\cdot8\le1$, so $V_j\ge0$ by $\Lambda_\kappa(D)\le8\bar D$. If $K_j=\emptyset$, then $D_{j+1}=D_j$ and $\kappa_{j+1}<\kappa_j$, so $\Lambda_{\kappa_{j+1}}(D_{j+1})\ge\Lambda_{\kappa_j}(D_j)$ and $V_{j+1}\le V_j$. Let
$K_j\ne\emptyset$, $\Lambda=\Lambda_j$, $\Lambda'=\Lambda_{\kappa_{j+1}}(D_{j+1})$, $h=h_j$, and $G=\bar D_j-\bar D_{j+1}$. By Lemma 3(d), $G=\psi_{D_j}(h,\ell_j)\ge0$. If $\Lambda=0$, then $V_{j+1}\le\bar D_{j+1}\le\bar D_j=V_j$. Let $\Lambda>0$.

*Case 1: $G\ge\eta_1\Lambda$.* Then $V_j-V_{j+1}\ge G-\frac{\eta_1}2\Lambda\ge\frac{\eta_1}2\Lambda\ge c_2\Lambda$.

*Case 2: $G<\eta_1\Lambda$.* We show that $\Lambda'\ge(1+\frac{\epsilon_2}4)\Lambda$. This gives $V_j-V_{j+1}\ge\frac{\eta_1}2(\Lambda'-\Lambda)\ge\frac{\eta_1\epsilon_2}8\Lambda=c_2\Lambda$. We write $\hat S=\hat S_{D_j}$, $\psi=\psi_{D_j}$. Let $\frac12<\tau<1$.
By the definitions there are $y^*>0$ and $a>0$ with
$$S\min\Bigl(1,\frac S{\kappa_jy^*}\Bigr)^{\epsilon_2}\ge\tau\Lambda,\qquad S:=\hat S(y^*),\qquad a\,\omega\Bigl(\frac{\psi(y^*,a)}a\Bigr)\ge\tau S .$$
In particular $S\ge\tau\Lambda$, $a\ge\tau S\ge\frac14\Lambda$ and $\psi(y^*,a)>\frac a8$.

*(i) $y^*>h$.* Suppose that $y^*\le h$. Put $b=\min(a,\ell_j)$. By Lemma 3(a), $G=\psi(h,\ell_j)\ge\psi(y^*,b)\ge\frac ba\psi(y^*,a)\ge\frac b8$. As $\ell_j\ge\Lambda$, $b\ge\frac14\Lambda$, and so $G\ge\frac1{32}\Lambda>\eta_1\Lambda$, a contradiction.

*(ii) $S\le\frac12\kappa_jy^*$.* Otherwise (i) gives $S>\frac12\kappa_jh=2\ell_j\ge2\Lambda$, and the definition of $\Lambda$ gives $\Lambda\ge S\min(1,\frac S{\kappa_jy^*})^{\epsilon_2}\ge2^{-\epsilon_2}S>2^{1-\epsilon_2}\Lambda>\Lambda$, a contradiction.

*(iii) The function $D_{j+1}$.* Let $y'=y^*-h>0$. By Lemma 3(d), $\psi_{D_{j+1}}(y',a)\ge\psi(y^*,a)-G$. Hence
$$\hat S_{D_{j+1}}(y')\ge a\,\omega\Bigl(\frac{\psi(y^*,a)-G}a\Bigr)\ge a\,\omega\Bigl(\frac{\psi(y^*,a)}a\Bigr)-8G\ge\tau S-8\eta_1\Lambda\ge\tau_1S,\qquad\tau_1:=\tau-\frac{8\eta_1}\tau .$$
As $\kappa_{j+1}y'\le\frac12\kappa_jy^*$ and $\tau_1\le1$, (ii) gives $\min\bigl(1,\frac{\tau_1S}{\kappa_{j+1}y'}\bigr)\ge\min\bigl(1,\frac{2\tau_1S}{\kappa_jy^*}\bigr)=\frac{2\tau_1S}{\kappa_jy^*}$. So
$$\Lambda'\ge\tau_1S\Bigl(\frac{2\tau_1S}{\kappa_jy^*}\Bigr)^{\epsilon_2}=\tau_1^{1+\epsilon_2}2^{\epsilon_2}\,S\Bigl(\frac S{\kappa_jy^*}\Bigr)^{\epsilon_2}\ge\tau_1^{1+\epsilon_2}2^{\epsilon_2}\tau\Lambda .$$
Let $\tau\to1$. Then $\Lambda'\ge(1-8\eta_1)^{1+\epsilon_2}2^{\epsilon_2}\Lambda\ge(1-\frac{\epsilon_2}8)^2(1+\epsilon_2\log2)\Lambda\ge(1-\frac{\epsilon_2}4)(1+0.69\,\epsilon_2)\Lambda\ge(1+\frac{\epsilon_2}4)\Lambda$, because $\epsilon_2=\frac1{124}$.

*The sum.* The numbers $V_j$ do not increase, $V_0\le\bar D_0$ and $V_{J+1}\ge0$. ∎

**End of the proof of Theorem A.** By Lemma 6 and the definition of $\ell_j$, with $\bar D_0=\int\log^+|f|$ and $\#\{j:K_j\ne\emptyset\}\le n$,
$$\mathcal L:=\sum_{j\le J,\,K_j\ne\emptyset}\ell_j\le n+\sum_{i}w_i\sum_{j\le i}2^{-\epsilon_1(i-j)}+\frac{\bar D_0}{c_2}\le\Bigl(1+\frac1{1-2^{-\epsilon_1}}\Bigr)n+\frac{\bar D_0}{c_2} .$$
By Lemma 5, $|\hat f(-k)|\le e^{(C_1+4)\mathcal L}$ for all $k\in K$, since $-m_j+C_1\ell_j\le(C_1+4)\sum_{j'\le j}\ell_{j'}$. For $k\ge1$, $k\notin K$, $\hat f(-k)=0$. Finally $f_{J+1}=g$ has only frequencies $\le0$. By
Lemma 5 and Jensen's inequality on the line $H_{J+1}$,
$$\log|\hat f(0)|\le\int_{\mathbb T}\log|g(x+iH_{J+1})|\,dx\le-m_{J+1}+\bar D_{J+1}\le(C_1+4)\mathcal L+\bar D_0 .$$
So Theorem A holds with $C_A=1+(C_1+4)\max\bigl(1+\frac1{1-2^{-\epsilon_1}},\frac1{c_2}\bigr)$. ∎

## 9. Proofs of Corollaries B, D and E

We use $\log^+t\le t^2/(2e)$ for $t\ge0$ and $\log^+(tt')\le\log^+t+\log^+t'$.

**Corollary B.** Let $f=\rho^{-1}e^{-iNx}h(e^{ix})$. Then $\hat f(-k)=\rho^{-1}\hat h(N-k)$, which for $k\ge1$ is nonzero for at most $n$ values of $k$, and $\hat f(0)=\rho^{-1}\hat h(N)$. Moreover
$$\int_{\mathbb T}\log^+|f|\le\int_F\frac{|h|^2}{2e\rho^2}+\int_{\mathbb T\setminus F}\Bigl(\log\frac1\rho+\frac{|h|^2}{2e}\Bigr)\le\frac1{2e}+\beta\log\frac1\rho+\frac1{2e} .$$
Theorem A gives $\log(|\hat h(N)|/\rho)\le C_A(n+1+\beta\log\frac1\rho)$. ∎

**Corollary D.** *Bounded densities.* Let $\mu=\varphi\,dx$ with a bounded function $\varphi\ge0$, and $M=\mu(\mathbb T)$. Then $|\delta_\mu|=e^{M-\varphi}$ almost everywhere on $\mathbb T$, and $\delta_\mu,1/\delta_\mu\in H^\infty$. Let
$v$ be the minimizer, so $\|v\|=\mathrm{cost}_\mu(K)$, and let $C_k=\sum_{0\le i\le k}\overline{\hat\delta_\mu(k-i)}z^i$; then $\langle v,C_k\rangle=(\delta_\mu v)^\wedge(k)$ for $k\ge0$. The minimizer belongs to the span of the $C_k$,
$k\in K\cup\{0\}$: it is the element of least norm with $\langle v,C_0\rangle=1$, $\langle v,C_k\rangle=0$ $(k\in K)$. So $v=\sum_{k\in K\cup\{0\}}t_kC_k$, and $\|v\|^2=\langle v,v\rangle=\bar t_0$. $C_k$ is the
projection of $\overline{\delta_\mu}z^k$ to $H^2$. So $\bar v-\delta_\mu\sum_k\bar t_k\bar z^k\in zH^2$, that is, $\bar v=\delta_\mu f$ with
$$f=\sum_{k\in K\cup\{0\}}\bar t_k\bar z^k+G,\qquad G\in zH^2$$
(we used $1/\delta_\mu\in H^\infty$). So $f\in L^2(\mathbb T)$, $\hat f(-k)=0$ for $k\ge1$, $k\notin K$, and $\hat f(0)=\bar t_0=\|v\|^2$. As $|f|=|v|e^{\varphi-M}$, we get for $f_1=e^Mf/\|v\|$
$$\int\log^+|f_1|\le\int\log^+\frac{|v|}{\|v\|}+\int\varphi\le\frac1{2e}+M .$$
Theorem A for $f_1$ gives $e^M\|v\|=|\hat f_1(0)|\le\exp(C_A(\#K+M+1))$, and $M\ge0$.

*General $\mu$.* $\mathrm{cost}_\mu(K)$ depends only on $\hat\mu(q)$, $1\le q\le\max K$, and it is a continuous function of these numbers (`paper/semi-one-sided-extremal`, Lemma 2.3(a)). The convolutions of $\mu$ with the
Poisson kernels have bounded densities and the same mass, and their Fourier coefficients converge to those of $\mu$. ∎

**Corollary E.** *Let $f\in L^2(\mathbb T)$ vanish on a set of measure at least $1-\beta$, $C_A\beta<1$. Let $q_1<q_2<\dots$ be the integers $q\ge1$ with $\hat f(-q)\ne0$, and suppose that there are infinitely many of them. Let
$\tau_l^2=\sum_{i>l}|\hat f(-q_i)|^2$. Then $\liminf_{l\to\infty}e^{\gamma l}\tau_l>0$ for $\gamma=C_A/(1-C_A\beta)$.*
So a nonzero function that vanishes on a large set cannot have negative coefficients that are small compared with $e^{-\gamma\cdot(\text{number of the coefficient})}$, wherever the negative frequencies lie.
*Proof.* We may assume $\|f\|_2=1$. Let $T_l=\sum_{i>l}\hat f(-q_i)e^{-iq_ix}$, $f_l=(f-T_l)/\tau_l$. On the zero set of $f$, $|f_l|=|T_l|/\tau_l$. As in the proof of Corollary B, $\int\log^+|f_l|\le1+\beta\log\frac1{\tau_l}$. $f_l$ has $l$ negative
frequencies. So Theorem A gives $|\hat f(-q_1)|\le\tau_l\exp(C_A(l+1+\beta\log\frac1{\tau_l}))=e^{C_A}(e^{\gamma l}\tau_l)^{1-C_A\beta}$ for $l\ge1$. If the lower limit were $0$, then $\hat f(-q_1)=0$, a contradiction. ∎

So the inequality (1.2) of `paper/semi-one-sided-extremal` (item (9)(a) of the sheet) holds for all $\beta<1/(C_A+1)$, with $B=A=C_A$, $c_0=e^{C_A}$.

## 10. From the circle to the line: proof of Theorem C

This is Nazarov's reduction (random periodization, \S2.1 and \S2.4 of his paper), with a random scale that is chosen so that the periodized function vanishes outside of a small set. A version of it is
Proposition 8.1(c) of `paper/semi-one-sided`. We give a complete proof. Here $\hat f(\xi)=\int_{\mathbb R}f(x)e^{-2\pi i\xi x}dx$, and $|\cdot|$ on $\mathbb R$ is the Lebesgue measure. Let $\beta_0=\frac1{2C_A}<1$.

**Proposition 7.** *Let $f\in L^2(\mathbb R)$, $\|f\|_2=1$, let $E\subset\mathbb R$, $|E|\le a$, $\Sigma\subset\mathbb R_-$, $|\Sigma|\le b$ $(a,b>0)$, $f_E=f\chi_E$, and let
$\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2\le\delta$ with $0<\delta\le\frac12$. Then*
$$\Bigl|\int_Ef\Bigr|\le C'\sqrt a\;e^{32C_A^2ab}\,\delta^{1/4},\qquad C'=9C_A^{1/2}e^{C_A} .$$

*Proof.* *Periodization.* Let $\varepsilon=\frac{\beta_0}{2a}$, let $v$ be uniformly distributed on $(1,2)$, $\omega=\varepsilon v$, and $G(t)=\omega^{-1/2}\sum_{k\in\mathbb Z}f_E((t+k)/\omega)$ for $t\in\mathbb R/\mathbb Z$. As $f_E\in L^1(\mathbb R)$, the series converges in
$L^1$, and $\hat G(q)=\int_0^1G(t)e^{-2\pi iqt}dt=\omega^{1/2}\hat f_E(q\omega)$ for $q\in\mathbb Z$. The set $\{G\ne0\}$ is contained in the image of $\omega E$ in $\mathbb R/\mathbb Z$; so its measure is at most $\omega a\le\beta_0$. We need three mean values.

(i) *For measurable $S\subset\mathbb R$, $\mathbb E\sum_{q\ne0,\,q\omega\in S}|\hat G(q)|^2\le3\int_S|\hat f_E|^2$.* For $q\ge1$ the substitution $\xi=q\varepsilon v$ gives
$\mathbb E\bigl[\omega|\hat f_E(q\omega)|^2\chi_S(q\omega)\bigr]=\int_{q\varepsilon}^{2q\varepsilon}\frac\xi{q^2\varepsilon}|\hat f_E(\xi)|^2\chi_S(\xi)\,d\xi$. We sum over $q$; the weight at $\xi$, with $X=\xi/\varepsilon$, is
$X\sum_{X/2<q<X}q^{-2}$. This is $0$ for $X\le1$, and $X<2$ for $1<X<2$. For $X\ge2$ let $q_0>X/2$ be the first term. Then the weight is at most $X(q_0^{-2}+\int_{q_0}^Xt^{-2}dt)\le X(\frac4{X^2}+\frac2X-\frac1X)\le3$. Negative $q$ are
treated in the same way.

(ii) *$\mathbb E\,\#\{q\ne0:q\omega\in S\}\le\frac2\varepsilon|S|$.* In the same way, the weight is $\frac1\varepsilon\sum_{X/2<q<X}\frac1q$. The sum is at most $1$ for $1<X<2$, and at most $\frac1{q_0}+\log\frac X{q_0}\le\frac2X+\log2<2$ for $X\ge2$.

(iii) *$\mathbb E\|G\|_2^2\le4$,* where $\|G\|_2^2=\sum_q|\hat G(q)|^2$. By (i) with $S=\mathbb R$ the terms with $q\ne0$ contribute at most $3\|f_E\|_2^2\le3$, and $|\hat G(0)|^2=\omega|\int_Ef|^2\le\omega a\le1$.

*Choice of $\omega$.* Let $\mathcal M=\{q\le-1:q\omega\in\Sigma\}$, and let $X_0$ be the sum of $|\hat G(q)|^2$ over the integers $q\le-1$ with $q\omega\notin\Sigma$. As $\hat f_E=\hat f-(f-f_E)^\wedge$, (i) with $S=\mathbb R_-\setminus\Sigma$ gives
$\mathbb EX_0\le3\cdot2\delta=6\delta$. By (ii), $\mathbb E\#\mathcal M\le\frac{2b}\varepsilon=\frac{4ab}{\beta_0}$. By Markov's inequality each of the events
$\|G\|_2^2>16$, $X_0>24\delta$, $\#\mathcal M>\frac{16ab}{\beta_0}$ has probability at most $\frac14$. So we can fix $\omega\in(\frac{\beta_0}{2a},\frac{\beta_0}a)$ such that none of them occurs.

*The function on the circle.* Let $N=\max(\{0\}\cup\{|q|:q\in\mathcal M\})$ and
$$h=\tfrac14\sum_{q\in\mathcal M\cup\{0,1,2,\dots\}}\hat G(q)z^{N+q},\qquad z=e^{2\pi it}.$$
Then $h\in H^2$, $\|h\|_2\le\frac14\|G\|_2\le1$, $\hat h(N)=\frac14\hat G(0)$, and at most $\#\mathcal M$ of the coefficients of $h$ below $N$ are nonzero. Let $F=\{G=0\}$, so $|F|\ge1-\beta_0$. On $F$,
$4|h|=|4\bar z^Nh-G|$, and $\|4\bar z^Nh-G\|_2^2=X_0$. So $\int_F|h|^2\le\frac1{16}X_0\le\rho^2:=\frac32\delta\le1$. Corollary B with $\beta=\beta_0$ and $C_A\beta_0=\frac12$ gives
$$|\hat h(N)|\le e^{C_A(\#\mathcal M+1)}\rho^{1/2},\qquad\#\mathcal M\le\frac{16ab}{\beta_0}=32C_Aab .$$
Finally $\int_Ef=\hat f_E(0)=\omega^{-1/2}\hat G(0)=4\omega^{-1/2}\hat h(N)$, $\omega^{-1/2}\le(2a/\beta_0)^{1/2}=2(C_Aa)^{1/2}$, and $8\,(\frac32)^{1/4}<9$. ∎

**Proof of Theorem C.** Suppose that $f\ne0$; we may assume $\|f\|_2=1$. Let $C>128C_A^2$ and $a_k,b_k\to\infty$ with $e^{Ca_kb_k}(\alpha_f(a_k)+\beta_f(b_k))\to0$. Choose $E_k\subset\mathbb R$, $|E_k|\le a_k$, and
$\Sigma_k\subset\mathbb R_-$, $|\Sigma_k|\le b_k$, with
$$\delta_k:=\int_{\mathbb R\setminus E_k}|f|^2+\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2+e^{-Ca_kb_k}\le\alpha_f(a_k)+\beta_f(b_k)+2e^{-Ca_kb_k} .$$
So $0<\delta_k\le3e^{-Ca_kb_k}\le\frac12$ for large $k$. Let $\lambda\in\mathbb R$ and $f^{(\lambda)}(x)=e^{-2\pi i\lambda x}f(x)$. Then $|f^{(\lambda)}|=|f|$, $(f^{(\lambda)})^\wedge(\xi)=\hat f(\xi+\lambda)$, and
$\int_{E_k}f^{(\lambda)}=(f\chi_{E_k})^\wedge(\lambda)$. Let $\Sigma_k^\lambda=\bigl((\Sigma_k-\lambda)\cap\mathbb R_-\bigr)\cup[-\max(\lambda,0),0)$. Then $|\Sigma_k^\lambda|\le b_k+|\lambda|$. If $\xi<0$ and $\xi\notin\Sigma_k^\lambda$, then
$\xi+\lambda<0$ and $\xi+\lambda\notin\Sigma_k$. So $\int_{\mathbb R_-\setminus\Sigma_k^\lambda}|(f^{(\lambda)})^\wedge|^2\le\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2$, and Proposition 7 for $f^{(\lambda)}$, $E_k$, $\Sigma_k^\lambda$ gives
$$|(f\chi_{E_k})^\wedge(\lambda)|\le C'\sqrt{a_k}\,\exp\bigl(32C_A^2a_k(b_k+|\lambda|)\bigr)(3e^{-Ca_kb_k})^{1/4}\longrightarrow0,$$
because $\frac C4>32C_A^2$ and $\log a_k+a_k|\lambda|=o(a_kb_k)$. On the other hand $\|f-f\chi_{E_k}\|_2^2\le\delta_k\to0$, so $(f\chi_{E_k})^\wedge\to\hat f$ in $L^2(\mathbb R)$, and a subsequence converges almost everywhere. Hence
$\hat f=0$, a contradiction. ∎

*Majorants.* Let $\Phi$ be decreasing and let it majorize the distribution of $|f|$ on $\mathbb R$: $|\{|f|>y\}|\le|\{t>0:\Phi(t)>y\}|$ for all $y>0$. Then the decreasing rearrangement $f^*$ satisfies $f^*\le\Phi$ on $(0,\infty)$, and
$\alpha_f(a)=\int_a^\infty(f^*)^2\le\int_a^\infty\Phi^2$ (take for $E$ a set of measure $a$ between $\{|f|>f^*(a)\}$ and $\{|f|\ge f^*(a)\}$ if $f^*(a)>0$, and $E=\{f\ne0\}$ if $f^*(a)=0$). In the same way
$\beta_f(b)\le\int_b^\infty\Psi^2$ if $\Psi$ majorizes the distribution of $|\hat f|$ on $\mathbb R_-$. So the condition $\varliminf_{a,b\to\infty}e^{Cab}\bigl(\int_a^\infty\Phi^2+\int_b^\infty\Psi^2\bigr)=0$ implies the hypothesis of
Theorem C, and the logarithmic factor in Nazarov's Theorem 2.4 can be omitted. ∎

## 11. What this means for the question of the sheet, and what stays open

* The question of the sheet ("even the logarithmic factor might have been superfluous"; precise form: is there an absolute constant $C$ such that $\varliminf e^{Cab}(\int_a^\infty\Phi^2+\int_b^\infty\Psi^2)=0$ implies
$f\equiv0$?) has the answer **yes** (Theorem C). The "more modest" question of the sheet ($e^{\omega(a,b)}$ with $\omega=o(ab\log ab)$) is contained in this.
* As on the sheet ("What the logarithm costs"), one gets a Morgan type statement for conjugate exponents: if $\Phi(x)=O(e^{-Ax^p})$, $\Psi(x)=O(e^{-A'x^{p'}})$, $\frac1p+\frac1{p'}=1$, and $A^{1/p}A'^{1/p'}$ is larger than an absolute constant, then $f=0$
($\Phi$ on $\mathbb R$, $\Psi$ on $\mathbb R_-$).
* The missing lemma (item (4) of the sheet) is proved for $|F|\ge1-\beta_0$; by item (7)(c) this is what the question needs. The inequality in item (9)(a) is true for all measures and all $K$, with an exponent that is linear in
$\#K+\mu(\mathbb T)$ (Corollary D).
* *Not settled:* the lemma for sets $F$ of measure close to $\frac12$ and general heads (not needed); the best constant $C$ (it is at least $\pi^2$, by `paper/distributional-uncertainty-tail`; our value is astronomically large);
Nazarov's claim that Theorem 2.4 holds with $1+\varepsilon$ in place of $97$ is now irrelevant, as he says himself, since the logarithm is not needed; the sharp conjecture $\mathrm{cost}_\mu(K)\le D(\mu(\mathbb T),\#K)$; the case in which $\Phi$ is
only assumed on a half-line (problem N130).

## 12. Literature

*Read:* the sheet N134; `paper/semi-one-sided` (version 4) and `paper/semi-one-sided-extremal` in full; Nazarov's paper in the author's file `paper.tex` (dated 28 December 1992, web archive copy of 22 March 2023): Theorem 1.4 with its
proof (lines 1114-1230; $\mu$ is normalized on $\mathbb T$, lines 516-517), the definition of majorants (lines 2100-2115), Theorem 2.4 and the remark on the logarithm (lines 2339-2365); `catalog/recheck/reverse_audit_2.md`, `sweep2_E1.md`
(block N134, lead L2); `targets/turan-sharp-constant/constructor_A.md`, `targets/turan-exact-l2/constructor_A.md`.

*Cited result.* F. L. Nazarov, *Local estimates of exponential polynomials and their applications to inequalities of the uncertainty principle type*, Algebra i Analiz 5 (1993), no. 4, 3-66; St. Petersburg Math. J. 5 (1994),
no. 4, 663-717, Theorem 1.4 (Turan's lemma on the circle for measurable sets, constant $16e/\pi$). The proof uses only its consequence in Section 4, and any absolute constant in place of $5$ would do. Independent proofs of the
measurable Turan-Nazarov inequality exist (O. Friedland, arXiv:2606.24823, unrefereed; seen in abstract and statement only).

*Searches (29 December 2026, web):* removal of the logarithm in Nazarov's semi-one-sided theorem; one-sided uncertainty in distribution; Turan lemma for $H^2$ functions with finitely many negative frequencies and log-integral
bounds; prediction error with missing past observations, uniform bounds; gap series, pseudocontinuation and Privalov spectra. Nothing that contains Theorem A, Corollaries B, D, E or Theorem C was found. Nearest results: the work
quoted on the sheet; B. Malman, arXiv:2310.20188 (one-sided decay, another conclusion); A. Olevskii, A. Ulanovskii, Israel J. Math. 246 (2021) (which observations can be missing without affecting exact prediction, for one deep zero);
P. Bondon (2002, 2005) (formulas and bounds for the prediction error with missing values, not uniform in the pattern). The sweeps of 21-23 December (`sweep2_E1.md`, `sweep3_F.md`, `sweep4_D.md`, `sweep5_A.md`) found nothing either.

*Verdict:* Theorem A, Corollaries B, D, E, Theorem C: NEW AS FAR AS WE CAN TELL.

*Credit for the method.* The reduction (Section 10) and the idea to remove low coefficients at a cost $C$ per term are Nazarov's. That a polynomial in the Euler operator kills a whole block at a cost $C$ per term is from the first pass
(`paper/semi-one-sided`, Section 6); there it is applied to $f$ itself and conjugated by an outer function, which costs a logarithm of the number of scales. The bookkeeping of the exponents for scales that are extremely far apart is
sketched in `sweep2_E1.md`, lead L2(b), (d). New here: Turan's lemma is used on lines inside the disc, only at typical points; the comparison of growth rates (6.5) and the chain (6.9), which make gaps between the blocks unnecessary;
the killing operators as an auxiliary device that does not change $f$; the random cuts; the potential of Lemma 6.

## 13. Numerical checks (evidence only, not used)

* `code_A/constants.py`: the numerical facts (6.0), (6.3) and those in the proof of Lemma 6, in interval arithmetic. $C_1=101500$, $1/c_2=7872512$, $C_A\approx8\cdot10^{11}$. (No attempt was made to make the constants small.)
* `code_A/check_theoremA.py`: $\log\mathrm{cost}_\mu(K)$ for $\mu=l\chi_E\,dx$, random sets $E$ with structure at up to $10$ scales, $|E|\in\{0.02,0.05,0.1,0.25\}$, and random sets $K$ with $1$ to $6$ elements in each of up to $8$ scales
(ratios $2,3,4$; full blocks and random subsets), $M=\mu(\mathbb T)$ between $0.2n$ and $4n$. In $200$ trials the largest value of $\log\mathrm{cost}/(n+M)$ was $0.87$, while the trivial bound $\log\mathrm{cost}\le l-M$ is
much larger. This agrees with Theorem A (Corollary D), with a constant of moderate size.
* `code_A/check_potential.py`: simulation of the process for the functions $D_j$ of Section 8 (without the functions $f_j$, on a grid of $2048$ points), for $\epsilon_2=\frac1{124},0.05,0.3$: in $123$ steps the dichotomy in Lemma 6 never
failed, and $\sum_j\Lambda_j/\bar D_0$ was at most $10.1$ (the proof gives a much larger bound).

## 14. The steps an auditor should attack hardest

1. Section 6, Step A: the induction (6.4), in particular that the loss is $c_1$ per killed term and one factor $q$ per block in front of $P_yD$, and that (H1) is applied to $F_i$, which has only frequencies $\le\kappa_i$. This is where
an earlier version of the argument was wrong (see the appendix, Step 4).
2. Section 6, Step B: the two uses of (H1), for $F_i$ and for $R$ with the smaller frequency $\kappa_{i+2}$; the bound of $R$ on the line $Y_i$ contains $b_i$ and $b_{i+1}$ but no higher block; the measure count
$\frac34+\frac34-1$.
3. Section 6, Step C: (6.9) holds for every $i\ge j$ with the *same* $m$, $D$, $\ell$ and the same base line; unrolling the chain.
4. Lemma 1(b): the choice of the cuts does not depend on $j$, and the bound contains only the blocks $K_j,\dots,K_i$.
5. Lemma 6, Case 2: the supremum over $y$ and $a$ is only approximated; $\tau\to1$; the use of $\kappa_{j+1}\le\frac12\kappa_j$; the inequality $a\,\omega((\psi-G)/a)\ge a\,\omega(\psi/a)-8G$.
6. Lemma 5: the line $H_j$ rises by $h_j=4\ell_j/\kappa_j$ only after $P_j$ has been subtracted, so the cost is $\kappa_{j+1}h_j\le2\ell_j$.
7. Section 10: the constant $\beta_0=\frac1{2C_A}$ is fixed first, then the scale $\omega\approx\beta_0/a$; the number of head terms is $O(ab/\beta_0)$.

## 15. Proposed sheet text (LaTeX)

```latex
\begin{quote}
\textbf{Answer: yes.} There is an absolute constant $C$ such that Theorem~2.4 of \cite{N93} holds with $e^{Cab}$ in place of $e^{97ab\log ab}$: if $f\in L^2(\R)$, $\Phi$ majorizes the
distribution of $|f|$ on $\R$, $\Psi$ majorizes the distribution of $|\hat f|$ on $\R_-$, and $\varliminf_{a,b\to+\infty}e^{Cab}\bigl(\int_a^\infty\Phi^2+\int_b^\infty\Psi^2\bigr)=0$, then
$f\equiv0$. So the logarithmic factor is superfluous. (The constant in the proof is very large; $C\ge\pi^2$ is necessary.)

It follows from the following theorem on the circle, where $\int$ is the normalized integral over $\mathbb T$.

\smallskip
\textbf{Theorem.} \emph{There is an absolute constant $C_A$ such that for every finite set $K$ of positive integers with $n$ elements and every $f\in L^2(\mathbb T)$ with $\hat f(-k)=0$ for all
integers $k\ge1$, $k\notin K$,}
\[
|\hat f(-k)|\le\exp\Bigl(C_A\Bigl(n+\int_{\mathbb T}\log^+|f|\Bigr)\Bigr)\qquad(k\ge0).
\]

\smallskip
\emph{Consequences.} (i) If $h\in H^2(\mathbb D)$, $\|h\|_2\le1$, at most $n$ of the coefficients $\hat h(k)$, $k<N$, are nonzero, and $\int_F|h|^2\le\rho^2\le1$ on a set $F$ with
$|F|\ge1-\beta$, then $|\hat h(N)|\le e^{C_A(n+1)}\rho^{1-C_A\beta}$. This is the missing lemma of item (4) for sets of measure close to $1$, and by (7)(c) it gives the answer.
(ii) In item (9), $\mathrm{cost}_\mu(K)\le\exp(C_A(\#K+\mu(\mathbb T)+1))$ for all $\mu$ and $K$. (iii) If $f\in L^2(\mathbb T)$ vanishes on a set of measure at least $1-\beta$, $C_A\beta<1$, and
$q_1<q_2<\dots$ are infinitely many integers that contain all $q\ge1$ with $\hat f(-q)\ne0$, and if $\liminf_le^{\gamma l}\bigl(\sum_{i>l}|\hat f(-q_i)|^2\bigr)^{1/2}=0$ for $\gamma=C_A/(1-C_A\beta)$, then $f=0$.
\end{quote}
```

```latex
\emph{Proof of the theorem in brief.} Write $z=e^{is}$, $s=x+iy$, $y\ge0$; so $z^{-k}$ has the modulus $e^{ky}$. For $D\ge0$ in $L^1(\mathbb T)$ let $P_yD$ be its Poisson extension to the
line $\mathrm{Im}\,s=y$. If $\log|F|\le A+D$ on a line and $F$ has no terms $z^{-k}$ with $k>\kappa$, then $\log|F|\le A+\kappa y+P_yD$ at the height $y$ above this line. Let $\kappa_0=\max K$, and
let $\kappa_i\in[4^{-i}\kappa_0,2\cdot4^{-i}\kappa_0]$, $i\ge1$, be cuts that are chosen by averaging such that the product of the numbers $1-\kappa_i/k$ over all $k\in K_j\cup\dots\cup K_{i-1}$ is at least
$e^{-4(w_j+\dots+w_i)}$ for all $j<i$; here $K_i=K\cap(\kappa_{i+1},\kappa_i]$ and $w_i=\#K_i$. Let $P_i$ be the part of $f$ with the frequencies $-k$, $k\in K_i$.

\emph{(1) One step.} Let $f_j=P_j+P_{j+1}+\dots+g$, $g\in H^2$, and $\log|f_j|\le-m+D$ on some line, which we take as the line $y=0$. Let $\ell\ge1$ be such that $w_i\le2^{\epsilon_1(i-j)}\ell$ for $i\ge j$, and
such that for every $y>0$ the inequality $P_yD(x)\le\ell\max(1,\kappa_jy/\ell)^{\epsilon_1}$ holds for all $x$ outside of a set of measure at most $\frac14$; $\epsilon_1=\frac1{125}$. \emph{Then the coefficients of $P_j$ on
this line are at most $e^{-m+C_1\ell}$.} For the proof let $e^{b_i}$ be the largest modulus of a coefficient of $P_i$ on the line, $W_i=w_j+\dots+w_i$ and
$F_i=\prod(1-\theta/k)f_j$, where $\theta=i\frac d{ds}$ and the product is over $k\in K_j\cup\dots\cup K_{i-1}$. Then $F_i$ contains no terms of $P_j,\dots,P_{i-1}$. We apply the operators of the block $K_{i'}$ at a height
$w_{i'}/\kappa_{i'}$ above the preceding line; by Cauchy's estimates and Harnack's inequality for $P_yD$ they cost a factor $e^{9w_{i'}}$ and replace $P_yD$ by $\frac{61}{60}P_yD$. So
\[
\log|F_i|\le-m+9W_{i-1}+\kappa_iy+(\tfrac{61}{60})^{i-j}P_yD
\]
at all heights $y$ above the last of these lines. Let $Q$ be the part of $F_i$ that comes from $P_i+P_{i+1}$, and $R=F_i-Q$; $R$ has no terms $z^{-k}$ with $k>\kappa_{i+2}$. By Tur\'an's lemma for measurable sets
\cite[Theorem~1.4]{N93}, at the height $y$ we have $\log|Q|\ge b_i+\kappa_{i+1}y-9W_{i+1}$ outside of a set of measure at most $\frac14$. On the other hand $Q=F_i-R$, and $R=F_i-Q$ is bounded on the lowest of these lines in terms of
$-m$, $b_i$ and $b_{i+1}$, and grows at most like $e^{\kappa_{i+2}y}$. If $\sigma$ is a number with $P_yD\le\sigma$ outside of a set of measure at most $\frac14$, we compare both at one point and get
\[
b_i\le\max\bigl\{-m+7\kappa_{i+1}y,\ \max(-m,b_i,b_{i+1})-\tfrac12\kappa_{i+1}y\bigr\}+2+18W_{i+1}+(\tfrac{61}{60})^{i-j}\sigma .
\]
Let $\varrho=\frac{30}{29}$ and choose $y$ with $\kappa_{i+1}y=B\varrho^{i-j}\ell$, with a large constant $B$. By the choice of $\ell$ the last three terms are at most $\frac14B\varrho^{i-j}\ell$. Hence
$\ell_i=b_i+m$ satisfies $\ell_i\le\max\{\frac{29}4B\varrho^{i-j}\ell,\ \ell_{i+1}-\frac14B\varrho^{i-j}\ell\}$ for all $i\ge j$, and since $\sum_{r'<r}\varrho^{r'}=29(\varrho^r-1)$ this gives
$\ell_j\le\frac{29}4B\ell$.
```

```latex
\emph{(2) All steps.} Start with $m=0$, $D=\log^+|f|$ on the line $y=0$. In step $j$ (only if $K_j\ne\emptyset$) let $\ell_j$ be a suitable $\ell$ for (1), subtract $P_j$, and pass to the line that is higher by
$h_j=4\ell_j/\kappa_j$. On this line $\log|f_{j+1}|\le-m_{j+1}+D_{j+1}$ with $m_{j+1}=m_j-(C_1+4)\ell_j$ and $D_{j+1}=(P_{h_j}D_j-\ell_j)_+$. At the end only $g$ is left, and Jensen's inequality gives
$\log|\hat f(0)|\le(C_1+4)\sum\ell_j+\int\log^+|f|$. It remains to show $\sum\ell_j\le C(n+\int\log^+|f|)$. For $D\ge0$ and $a,y>0$ let $\psi_D(y,a)=\int\min(P_yD,a)$,
\[
\hat S_D(y)=\sup_{a>0}a\,\omega\Bigl(\frac{\psi_D(y,a)}a\Bigr),\quad\omega(t)=\min(1,(8t-1)_+),\qquad
\Lambda_\kappa(D)=\sup_{y>0}\hat S_D(y)\min\Bigl(1,\frac{\hat S_D(y)}{\kappa y}\Bigr)^{\epsilon_2},\quad\epsilon_2=\tfrac{\epsilon_1}{1-\epsilon_1}.
\]
By Jensen's inequality $\psi_D$ and $\hat S_D$ are nondecreasing in $y$; $P_yD\le\hat S_D(y)$ outside of a set of measure at most $\frac14$, and $\Lambda_\kappa(D)\le8\int D$. So
$\ell_j=\max(1,\max_{i\ge j}2^{-\epsilon_1(i-j)}w_i,\Lambda_{\kappa_j}(D_j))$ is suitable. The first two terms have the sum $O(n)$. For the third one let $V_j=\int D_j-\eta\Lambda_{\kappa_j}(D_j)$ with a small
$\eta>0$, so $0\le V_j\le\int D_j$. We claim $V_j-V_{j+1}\ge c\,\Lambda_{\kappa_j}(D_j)$. Let $G=\int D_j-\int D_{j+1}=\psi_{D_j}(h_j,\ell_j)$, $\Lambda=\Lambda_{\kappa_j}(D_j)$, and let $\Lambda$ be (almost) attained at $y^*$. If
$y^*\le h_j$, then $G\ge\frac1{32}\Lambda$ by the monotonicity in $y$. If $y^*>h_j$, then $\hat S_{D_j}(y^*)\le\frac12\kappa_jy^*$ by the choice of $h_j$, and $\hat S_{D_{j+1}}(y^*-h_j)\ge\hat S_{D_j}(y^*)-8G$, because
$P_{y^*-h_j}D_{j+1}=P_{y^*}D_j-v$ with $v\ge0$, $\int v=G$. As $\kappa_{j+1}\le\frac12\kappa_j$, this gives $\Lambda_{\kappa_{j+1}}(D_{j+1})\ge(1+\frac{\epsilon_2}4)\Lambda$ unless $G\ge\eta_1\Lambda$ with a small $\eta_1$. In all
cases the claim follows, and $\sum_j\Lambda_{\kappa_j}(D_j)\le\frac1c\int D_0$.

\emph{From the circle to the line.} (i) follows from the theorem for $\rho^{-1}\bar z^Nh$, since $\int\log^+(|h|/\rho)\le\beta\log\frac1\rho+1$. Let $\beta_0=\frac1{2C_A}$. In Nazarov's reduction, $f\chi_E$ is periodized at a
random scale $\omega\in(\frac{\beta_0}{2a},\frac{\beta_0}a)$, as in (7)(c). This gives a function $h$ as in (i) with $\beta=\beta_0$, $n\le16ab/\beta_0$, $\rho^2\le\frac32\delta$, where $\delta$ is the quantity in the hypothesis,
and $\hat h(N)=\frac14\omega^{1/2}\int_Ef$. So $|\int_Ef|\le C'\sqrt a\,e^{32C_A^2ab}\delta^{1/4}$, and the same for all modulations of $f$ with $b+|\lambda|$ in place of $b$. This tends to $0$ if $C>128C_A^2$; so $f=0$.

\emph{Novelty and credit.} The theorem and its consequences are new as far as we can tell (searches up to 29 December 2026). The reduction to the circle and the removal of low coefficients at a cost of a constant factor for
each of them are due to Nazarov \cite{N93}. New are the use of Tur\'an's lemma on lines inside the disc at typical points together with the comparison of growth rates, which needs no gaps in $K$, and the potential $V_j$.

\noindent\emph{Still open} (not part of the question): the best constant (it is at least $\pi^2$); the lemma of item (4) for all sets $F$ with $|F|\ge\frac12$; the sharp conjecture of item (9)(b).
```

Bibliography entry needed: none new (Theorem 1.4 of \cite{N93}).

## Appendix. History of the attack (not part of the proof)

Ideas tested before the proof was found, and what became of them.

* *Averaging trick of `targets/turan-exact-l2`* (compose the extremal function with maps of the half-plane that send all frequencies to one point, and average over the simplex). It needs a time set that is an interval: the composition acts
on the frequency side, and only the support in an interval survives. Here the small set F is arbitrary, and the unknown H^2 part has infinitely many frequencies. For the extremal problem with a point mass the
analogous statement is item (12) of the sheet. Not pursued further.
* *dbar-method with weights* (`targets/turan-sharp-constant`). A kernel with prescribed values at the head frequencies and exponential tails was constructed on paper (contour integral with a good cut); it led to the chain of
inequalities (6.9), and was then replaced by the direct comparison of growth rates, which needs no kernel.
* *Counterexample with structure at many scales.* The model with infinitely separated scales (Step 1) shows that the lemma is true there for clusters of any size, with a loss O(beta) in the exponent. So a counterexample would have to
use neighbouring scales with bounded ratios; the proof excludes this too.

The following notes were written while the proof was being found (steps 1 to 5, 14:45 to 15:20 PT; times in the headings are estimates made in advance). Step 3 contains an error that is corrected in Step 4; the text above is
authoritative.

### Step 1 (14:45 PT): infinitely separated scales. The head lemma is true there for clusters of any size.

Notation. f = z^{-N}h on T, so f has the negative frequencies -k, k in K, #K <= n, and an arbitrary part in H^2; f^(0) = h^(N) is to be estimated.
E = T \ F, |E| = beta small, |f| <= rho^{e}, e = 1_F (in L^2 sense). L = log(1/rho).

Model: T replaced by T^q with the lexicographic order of Z^q (limit of frequencies k = sum k_j m_j with m_{j+1}/m_j -> infinity). The head has a cluster
in each variable: terms  P_j(z_1..z_{j-1}) * conj(z_j),  P_j a trigonometric polynomial with w_j terms (any positions).
Remove the clusters from the last variable on. Let e^{(q)} = 1_F. In step j, Jensen in z_j gives |P_j| <= rho^{E(e^{(j)}|F_{j-1})}; let m_j be the median
of E(e^{(j)}|F_{j-1}); Nazarov's Turan lemma for measurable sets gives |P_j| <= C^{w_j} rho^{m_j} EVERYWHERE. Subtract P_j conj(z_j): the exponent becomes
min(e^{(j)}, m_j), and Jensen in z_j gives e^{(j-1)} = E(min(e^{(j)},m_j)|F_{j-1}).

Lemma M (loss of the exponent). Let d_q = 1_E, s_j = a median of E(d_j|F_{j-1}), d_{j-1} = E((d_j - s_j)_+ | F_{j-1}). Then sum_j s_j <= 8 beta.
Proof. psi_j(a) = E min(d_j, a). (i) E d_{j-1} = E d_j - psi_j(s_j), so sum_j psi_j(s_j) <= beta. (ii) d_{j-1} = E(d_j|.) - E(min(d_j,s_j)|.) >= s_j - E(min(d_j,s_j)|.)
on a set of probability >= 1/2, so psi_{j-1}(s_j) >= s_j/2 - psi_j(s_j). (iii) psi_{j-1}(a) >= psi_j(a+s_j) - psi_j(s_j) (conditional Jensen for the concave min).
Let i(j) < j be the largest i with s_{j-1}+...+s_i >= s_j (or 1). By (ii), (iii): s_j <= 2 sum_{i(j) <= i <= j} psi_i(s_i). Choose j_1 = q, j_{m+1} = i(j_m);
sum_j s_j <= 2 sum_m s_{j_m} <= 4 * 2 * sum_i psi_i(s_i) <= 8 beta.  QED
So in the model |f^(0)| <= C^n rho^{1 - C beta}: no logarithm, for any number of scales and any clusters. A counterexample must use neighbouring scales with
bounded (or at most polynomial in L) ratios. For the circle the same scheme should work if consecutive clusters are separated by factors >= L^C.

### Step 2 (15:15 PT): bounded ratios. Main mechanism (to be written out): "deficiency" bookkeeping + truncation. Looks like a full proof.

Half-plane notation: s = x+iy, y >= 0, functions 1-periodic (or 2 pi periodic) in x; e^{-iks} has size e^{ky}. f = sum_{k in K} a_k e^{-iks} + g, g in H^2.
Always write  log|f_j| <= -m_j + d_j  on a horizontal line, m_j a number, d_j >= 0 a function (deficiency), dbar_j its mean over the circle.
Start: m = L = log(1/rho), d = L*1_E, dbar = beta L.

Lemma A (cluster with a gap below it). f = P + f_1, P has w frequencies in [X,2X] (terms e^{-iks}), f_1 only frequencies k <= X/2. log|f| <= -m+d on y=0.
Let s be the 3/4-quantile of d(.+i D) (harmonic extension) with X D ~ C(w+s). Then |P(.+iD)| <= exp(-(m - C'(w+s))) EVERYWHERE.
Proof. Otherwise, by Turan-Nazarov, |P| >= e^{-Cw}max|P| on a set of measure 3/4 of the line y=D, and |f| << |P| on 3/4 of it, so |f_1| ~ |P| on half of it.
But on y=0 |f_1| <= e^{-m+d}+|P|, |P| <= e^{-XD} max_{y=D}|P|, and f_1 grows at most like e^{(X/2)y}: contradiction if XD/2 > s + Cw.
So P can be subtracted on the line y=D: m' = m - C'(w+s), d' = (d(.+iD) - s)_+ . Loss C'(w+s), gain dbar - dbar' = E min(d(.+iD), s) >= s/4.
=> total loss <= C' n + 4 C' beta L. So for clusters separated by gaps of a fixed ratio (any number of clusters, any number of terms in each):
|f^(0)| <= C^n rho^{1 - C beta}.  This is already much more than sheet item (10).

No gaps: choose the cut kappa in [x/2,x] at random; then sum_{k in K} log^+ 1/|1 - kappa/k| <= C #(K cap [x/4,2x]) for a good kappa. Kill the cluster
P (k > kappa) by T = prod(1 - theta/k), theta = i d/ds; T f = T f_1. T is inverted on functions with frequencies <= kappa by an explicit average:
T^{-1}u(s) = E u(s + iY), Y = sum of independent exponential variables with rates k; E e^{kappa Y} = prod (1-kappa/k)^{-1} <= C^w.
This bounds f_1, hence P, at typical points; then Turan-Nazarov bounds P everywhere, and P is subtracted from the ORIGINAL f (no accumulation of the
loss of T). The derivative loss of T at height ~w/x is w log(1 + d/w) <= d because d is a positive harmonic function (Harnack), i.e. comparable to s.
To check: tails of Y (need room between kappa and the next k), bookkeeping of the heights, sum of the s_j (as in Lemma M).

### Step 3 (15:50 PT): no gaps needed. Recursion with a contraction. (The random cut and the operators T of Step 2 are NOT needed.)

Cut the head into dyadic pieces: P_j = sum of a_k e^{-iks} over k in K, 2^{-j}X < k <= 2^{1-j}X (j = 1 is the farthest piece), w_j = number of terms, no gaps assumed.
f = P_j + P_{j+1} + f_{(j+2)}, f_{(j+2)} has only frequencies k <= x_j/4 (x_j = 2^{1-j}X); log|f| <= -m + d on the line y=0. Let e^{B_j} = max over y=0 of |P_j|.
At height y, Pt := P_j + P_{j+1}: Parseval on the CIRCLE gives ||P_j(.+iy)||_2 <= ||Pt(.+iy)||_2 (trivial, no gap needed!), Turan-Nazarov for Pt (w_j+w_{j+1} terms)
gives |Pt(s+iy)| >= C^{-w_j-w_{j+1}} e^{(x_j/2) y} e^{B_j} at most points s of the circle. At most points |f(s+iy)| <= e^{x_j y - m + s_j},
|f_{(j+2)}(s+iy)| <= 2 e^{(x_j/4) y + s_j} max(e^{-m}, e^{B_j}, e^{B_{j+1}}), s_j = quantile of P_y d. Hence for every Theta >= 0, with
(x_j/4) y = C(w_j+w_{j+1}) + s_j + Theta + C:
      B_j <= max( -m + C'(w_j + w_{j+1} + s_j + Theta + 1),  B_{j+1} - Theta ).
Write B_j = -m + l_j. Optimising Theta:  l_j <= a_j + gamma*l_{j+1},  a_j = C'(w_j+w_{j+1}+s_j+1), gamma = C'/(C'+1) < 1.  (contraction)
So l_j <= sum_i gamma^i a_{j+i}: the pieces do not have to be separated from each other. Then subtract P_1 from f (loss l_1), pass to P_2, and so on;
the losses caused by the quantiles s_{j+i} are paid by the decrease of the mean deficiency (as in Lemma M). Expected result:
      |h^(N)| <= C^n rho^{1 - C beta},  beta = |T \ F|, for ALL heads. This would settle N134 (positive answer).
Next: write the bookkeeping precisely (heights depend on Theta; empty dyadic pieces cost the constant C' each unless treated).

### Step 4 (16:35 PT): CORRECTION of Step 3 and the repaired argument.

Error in Step 3: for j > 1 the bound |f(s+iy)| <= e^{x_j y - m + s_j} is false, f still contains the higher frequencies x_1 > x_j; so the recursion
l_j <= a_j + gamma*l_{j+1} was not justified. (With f - P_1 - ... - P_{j-1} instead of f one gets a recursion with factor > 1, exponential growth.)

Repair: use the killing operators of Step 2 for the higher pieces, but only inside the estimate, never as a permanent change of f.
Cuts kappa_0 > kappa_1 > ... , kappa_j ~ 2^{-j} X chosen at random (good cuts): sum_{k in K} log^+ 1/|1-kappa_j/k| <= C #(K cap [kappa_j/4, 4 kappa_j]).
P_j = part of the head with kappa_{j+1} < k <= kappa_j, w_j terms, B_j = log max|P_j| on y=0, l_j = B_j + m.
F_j := T_0 ... T_{j-1} f, T_i = prod_{k in K_i}(1 - theta/k): kills P_0..P_{j-1}; F_j has only frequencies <= kappa_j. At height y >= y_{j-1} ~ (w_0+..+w_{j-1})/kappa_{j-1}
   log|F_j(s+iy)| <= -m + C(w_0+...+w_{j-1}) + (1+eps)^j P_y d(s) + kappa_j y      (Cauchy estimates + Harnack; no factor e^{kappa_0 y}!).
F_j = P~_j + P~_{j+1} + f~_{j+2} (multipliers prod(1-k/k') in [C^{-w..},1] on P_j because of the good cut). Growth argument (Lemma A / Step 3) for F_j between
the heights y_{j-1} and y ~ (a_j + Theta)/kappa_j, Turan-Nazarov for P~_j + P~_{j+1}, Parseval on the circle:
   l_j <= max( a_j + C Theta, l_{j+1} - Theta ) for all Theta >= 0,   a_j = C(w_0+...+w_{j+1}) + C(1+eps)^j sigma_j,
sigma_j = quantile of P_y d at the height for scale j. So l_j <= a_j + gamma l_{j+1} with gamma = C/(C+1) < 1, and
   l_0 <= sum_j gamma^j a_j <= C' sum_j gamma_1^j (w_j + sigma_j),  gamma_1 < 1 absolute.                                  (*)
Now subtract P_0 from f (loss l_0; d -> (d - l_0)_+), and repeat with P_1 as top piece, etc.
Remaining: sum over the steps of the right side of (*) <= C(n + mean d) by the potential argument of Lemma M. Then
      |h^(N)| <= C^n rho^{1 - C beta}   for all heads => N134 positive.

### Step 5 (17:20 PT): potential argument found; the outline is complete. (Full proof to be written and checked line by line.)

State before step j: line H_j, number m_j, function D_j >= 0 on the circle, log|f^{(j)}| <= -m_j + D_j on the line, f^{(j)} = f - P_0 - ... - P_{j-1}.
psi(y,a) = int min(P_y D, a) (nondecreasing in y; concave in a). w(t) = 0 (t <= 1/8), = 8t-1 (1/8 <= t <= 1/4), = 1 (t >= 1/4).
S^(y) = sup_a a*w(psi(y,a)/a): nondecreasing in y; |{P_y D > S^(y)}| <= 1/4.
Lambda_kappa(D) = sup_y S^(y) min(1, S^(y)/(kappa y))^{e2}.   l_j = max(1, max_{i>=j} 2^{-e1(i-j)} w_i, Lambda_{kappa_j}(D_j)), e2 = e1/(1-e1).
(ME) With l = l_j:  max_{k in K_j} |a_k| e^{k H_j} <= exp(-m_j + C l_j).  Proof by the growth inequality for each i >= j with heights y_i = C4 l R^{i-j}/kappa_{i+1},
     R = 1+1/32: l_i <= max(8 C4 l R^{i-j}, l_{i+1} - (1/4) C4 l R^{i-j}), hence l_j <= 8 C4 l (geometric series).
Step: subtract P_j on H_j, go up by h_j = 4 l_j/kappa_j, D_{j+1} = (P_{h_j}D_j - l_j)_+, m_{j+1} = m_j - C l_j. Empty pieces: do nothing.
Potential V_j = mean(D_j) - eta*Lambda_{kappa_j}(D_j) >= 0. Claim V_j - V_{j+1} >= c*Lambda_{kappa_j}(D_j):
  either the gain int min(P_{h_j}D_j, l_j) >= eta1*Lambda (pays), or the maximal y is > h_j and S^(y)/(kappa_j y) <= 1/2; then Lambda grows by a factor
  2^{e2/2}, because kappa_{j+1} <= kappa_j/2 and S^ loses at most 8*(gain).
So sum l_j <= C(n + mean(D_0)), mean(D_0) <= beta L + 1/e, and |h^(N)| <= e^{C(n+1)} rho^{1-C beta}.
