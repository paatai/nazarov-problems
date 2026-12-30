Curated by Paata Ivanisvili

# N130, the doubly one-sided problem: exceptional sets that occupy few dyadic scales, or have few pieces

Problem: N130 (`problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`). Third attack on the doubly distributional problem, constructor A.
Started Tuesday 29 December 2026, 16:15 PT; route fixed 18:25 PT; first complete version 18:46 PT; final version 19:05 PT.

**Status: PARTIAL (new theorem, completely proved below; questions (a), (b), (c) in full generality stay open).** Proved: a quantitative uniqueness theorem with both conditions in
distribution on the half-line R_- (Theorem 1). The only additional hypothesis concerns *one* of the two functions: the exceptional set of f at the level e^{-M} meets at most J of the dyadic
intervals [-2^{i+1}a, -2^i a), or the exceptional set of f^ consists of at most 2^J intervals; J enters only through a factor J log^2 M. Hence question (c) has a positive answer (f = 0) whenever,
for a sequence M -> infinity, the exceptional set of f or that of f^ at the level e^{-M} meets at most M^kappa dyadic intervals, or consists of at most exp(M^kappa) intervals, for some
kappa < 1 - 1/p - 1/q (Theorem 2). For example, it is enough that int_{x<-R}|f|^2 = O(exp(-(log R)^A)) for some A > 1/(1-1/p-1/q). Question (a) holds up to a factor log^3(ab) in the exponent
if the left tail of f or of f^ is O(exp(-R^kappa)) for some kappa > 0 (Corollary 3). Before, only exceptional sets within distance K t of finitely many fixed points were known (sheet, item (iii)).
**Not claimed:** (a), (b) or (c) without the additional hypothesis. What is missing is described in Section 9: the exceptional sets of *both* functions occupy more than M^kappa dyadic scales and
have more than exp(M^kappa) pieces. The proof uses the positive answer to N134 (`targets/semi-one-sided-7/constructor_A.md`, Corollary B), found today and under audit; so all results below depend on it.

## 1. Claims

Notation. f^(xi) = int f(x) e^{-2 pi i x xi} dx on L^2(R), R_- = (-infinity,0), |S| = Lebesgue measure, ||.|| = L^2 norm, log = natural logarithm. For measurable E in R_-, a > 0 and
0 <= T <= infinity let

  J_E(a,T) = 1 + #{ i in {0,1,2,...} : 2^i a <= T and |E cap [-2^{i+1}a, -2^i a)| > 0 },

one plus the number of dyadic scales between a and T that E occupies. If E is contained in [-T,0], T >= a, then J_E(a,infinity) <= 2 + log_2(T/a).

> **Theorem 1.** There are absolute constants c_0, c_1 in (0,1) and C_0 >= 1 with the following property. Let M >= 1, a, b > 0, f in L^2(R), ||f|| <= 1, and let E, Sigma be measurable
> subsets of R_- with |E| <= a, |Sigma| <= b and
>
>   int_{R_- \ E} |f|^2 dx <= e^{-2M},   int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M}.        (1.1)
>
> Let J >= 1 be a number for which at least one of the following two conditions holds:
>
>   (T1) J >= J_E(a, infinity);
>   (T2) Sigma is contained in a union of at most N intervals (N >= 1) of total length at most b, and J >= J_E(a,T) with T = C_0 N M log(2+M)/b.
>
> If
>
>   J log(2+M) <= c_0 M   and   J ab log^2(2+M) <= c_0 M,        (1.2)
>
> then there is a function w: R -> [0,1], which depends only on M and b, with w >= 1 - e^{-c_1 M} on {|x| <= c_1 M/b}, w <= e^{-c_1 M} on {|x| >= M/b}, and
>
>   int_{-b}^{b} |(wf)^(xi)|^2 dxi <= e^{-2 c_1 M}.        (1.3)
>
> So f has practically no mass in the box {|x| <= c_1 M/b, |xi| <= b}, whose area is a constant times M.

*Symmetry.* If g(xi) is the complex conjugate of f^(xi), then g^(x) is the complex conjugate of f(x). So Theorem 1 also holds with (f,E,a) and (f^,Sigma,b) exchanged.

> **Theorem 2 (question (c), if one exceptional set has few scales or few pieces).** Let p, q > 1, delta := 1 - 1/p - 1/q > 0, eps > 0, 0 < kappa < delta, K >= 1. Let f in L^2(R), and let
> |f| and |f^| be majorized in distribution on R_- by functions Phi, Psi with Phi(t) = O(e^{-eps t^p}), Psi(t) = O(e^{-eps t^q}). Suppose that for a sequence M_k -> infinity at least one of these
> conditions holds:
>
>   (i) there is E_k in R_-, |E_k| <= K M_k^{1/p}, int_{R_- \ E_k} |f|^2 <= e^{-2M_k}, which has positive measure in at most M_k^kappa of the intervals [-2^{i+1},-2^i), i = 0,1,2,...;
>   (ii) there is Sigma_k in R_-, |Sigma_k| <= K M_k^{1/q}, int_{R_- \ Sigma_k} |f^|^2 <= e^{-2M_k}, which has positive measure in at most M_k^kappa of these intervals;
>   (iii) there is Sigma_k in R_-, |Sigma_k| <= K M_k^{1/q}, int_{R_- \ Sigma_k} |f^|^2 <= e^{-2M_k}, which is a union of at most exp(M_k^kappa) intervals;
>   (iv) there is E_k in R_-, |E_k| <= K M_k^{1/p}, int_{R_- \ E_k} |f|^2 <= e^{-2M_k}, which is a union of at most exp(M_k^kappa) intervals.
>
> Then f = 0.

"Majorized in distribution on R_-": Phi is decreasing on (0,infinity) and |{x<0: |f(x)|>y}| <= |{t>0: Phi(t)>y}| for all y > 0. Such majorants give for every large M sets E, Sigma with the first
two properties (Section 8); the hypothesis is only that *one* of the four sets can be chosen with few scales or few pieces. Condition (i) holds for all large M with some admissible kappa if
int_{-infinity}^{-R} |f|^2 dx = O(exp(-(log R)^A)) with some A > 1/delta: a decay of the left tail that is a little faster than every power of R, on one side only, is enough.

> **Corollary 3 (question (a) up to logarithms).** Let alpha_f(a) = inf{int_{R_- \ E}|f|^2 : E in R_-, |E| <= a}, beta_f(b) = alpha_{f^}(b). Let kappa > 0, let f in L^2(R), f not 0, and
> int_{-infinity}^{-R} |f|^2 = O(exp(-R^kappa)) as R -> infinity. Then there is C = C(kappa) such that
>
>   liminf_{a,b -> infinity} e^{C ab log^3(ab)} (alpha_f(a) + beta_f(b)) > 0.
>
> The same holds if the hypothesis on the tail is made for f^ instead of f.

(alpha_f(a) is the smallest possible value of int_a^infinity Phi^2 in question (a).)

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem 1 | [proved], Sections 4-7; uses Corollary B of `targets/semi-one-sided-7/constructor_A.md` (N134, proved there, under audit) |
| Theorem 2, Corollary 3 | [proved] from Theorem 1, Section 8 |
| description of the remaining obstacle (Section 9) | partly [heuristic], marked there |
| numerical check of the elementary inequalities | [numerical], `code_A/check_tools.py` |

## 3. The idea

Decompose x < 0 into dyadic columns |x| ~ X_i = 2^i X_*, X_* ~ a log M, with smooth cut-offs, and remove them from f one after the other, beginning with the farthest one. Since f is small on R_-
outside of E, the piece P_i = chi_i f is small outside of E on the *whole* line; so no gaps of E are needed, and columns that E does not meet cost nothing. After the outer columns have been removed,
the rest g_i of f lives on x >= -2X_i, so its Fourier transform is analytic in the lower half-plane and grows there at most like e^{4 pi X_i eta} at the depth eta. At most points
xi <= -C M log M/X_i the bad set Sigma and the free half-line xi > 0 have small harmonic measure, seen from all points of a cone below xi. So P_i^(xi) = (g_i^ * chi_i^)(xi) can be estimated by
shifting the contour of integration into this cone: P_i^ is small at all these xi outside a set of measure B, with a loss e^{Cu}. *Now P_i is small outside of E on R, and P_i^ is small at most
points of a left half-line; this is the situation of N134.* So P_i^ is small at **all** points of this half-line. No information about the inner columns or about x > 0 is needed. After each step one
passes to a line farther below the real axis. There the influence of Sigma is smoothed out, and what has been paid once is not paid again: the sum of the losses u over all columns is at most
C(J log M + (log M)^2 M b/B). The losses in the N134 step are C(|E cap column| B M)^{1/2}, and the best B is of the order b log^2 M; the total loss is a small multiple of M exactly under (1.2).
Finally, a function that is small outside of a sparse set and has no frequencies below -S has no frequencies between -S and 2S either. So the outer part of f has practically no negative frequencies
and can be removed completely; the remaining part lives on x >= -X_*, one tail condition is satisfied, and the harmonic measure of a half-line finishes the proof.

## 4. Tools

$C$ denotes absolute constants $\ge1$ that may change from line to line. $C_A\ge1$ is the constant of `targets/semi-one-sided-7/constructor_A.md`, where the following is proved:

**(N)** (Corollary B there.) *Let $h\in H^2(\mathbb D)$, $\|h\|_2\le1$, let $N\ge0$ be an integer such that at most $n$ of the coefficients $\hat h(k)$, $0\le k<N$, are nonzero, let $F\subset\mathbb T$ be measurable,
$|F|\ge1-\beta$ (normalized measure), and $\int_F|h|^2\le\rho^2$, $0<\rho\le1$. Then $|\hat h(N)|\le e^{C_A(n+1)}\rho^{1-C_A\beta}$.*

For $\eta>0$ let $P_\eta(t)=\frac1\pi\frac\eta{\eta^2+t^2}$, and $P_\eta D(\xi)=\int_{\mathbb R}P_\eta(\xi-t)D(t)\,dt$ for measurable $D\ge0$. If $g\in L^2(\mathbb R)$ vanishes on $(-\infty,-A)$, then
$\hat g(\zeta)=\int g(x)e^{-2\pi ix\zeta}dx$ is analytic in $\{\operatorname{Im}\zeta<0\}$. The function $\hat g(\cdot-i\eta)$ is the Fourier transform of $e^{-2\pi\eta x}g(x)$, so $\|\hat g(\cdot-i\eta)\|\le e^{2\pi A\eta}\|g\|$. The function
$G(\zeta)=e^{-2\pi iA\zeta}\hat g(\zeta)$ belongs to the Hardy space $H^2$ of this half-plane, and $|\hat g(\xi-i\eta)|=e^{2\pi A\eta}|G(\xi-i\eta)|$.

**Lemma 1 (Jensen's inequality with an exceptional exponent).** *Let $g\in L^2(\mathbb R)$ vanish on $(-\infty,-A)$, let $h\ge0$, and let $q,D\ge0$ be measurable functions on $\mathbb R$, $q\in L^1$, $D\in L^1+L^\infty$, such that
$|\hat g(t-ih)|^2\le q(t)e^{2D(t)}$ for almost every $t\in\mathbb R$. Then for all $\xi\in\mathbb R$ and $\eta>0$*
$$|\hat g(\xi-i(h+\eta))|^2\le e^{4\pi A\eta}\,P_\eta q(\xi)\,e^{2P_\eta D(\xi)} .\tag{4.1}$$
*If $W$ belongs to $H^2$ of the upper half-plane and $|W|^2\le qe^{2D}$ almost everywhere on $\mathbb R$, then $|W(x+iy)|^2\le P_yq(x)e^{2P_yD(x)}$.*

*Proof.* Let $g\not\equiv0$. For $G$ as above, $|G(t-ih)|^2=e^{-4\pi Ah}|\hat g(t-ih)|^2$. By Jensen's inequality for $H^2$ of the half-plane $\{\operatorname{Im}\zeta<-h\}$ and by the concavity of the logarithm,
$$\log|G(\xi-i(h+\eta))|^2\le\int P_\eta(\xi-t)\log|G(t-ih)|^2dt\le-4\pi Ah+\int P_\eta(\xi-t)\log q(t)\,dt+2P_\eta D(\xi)\le-4\pi Ah+\log P_\eta q(\xi)+2P_\eta D(\xi),$$
and $|\hat g(\xi-i(h+\eta))|^2=e^{4\pi A(h+\eta)}|G(\xi-i(h+\eta))|^2$. The second statement is proved in the same way. ∎

*Example.* If $\int_{\mathcal G}|\hat g|^2\le\tau^2$ and $m\ge0$, one can take $h=0$, $q=(\mathbf 1_{\mathcal G}+e^{-2m}\mathbf 1_{\mathbb R\setminus\mathcal G})|\hat g|^2$ and $D=m\mathbf 1_{\mathbb R\setminus\mathcal G}$; then $\int q\le\tau^2+e^{-2m}\|g\|^2$.

**Lemma 2 (cut-offs).** *Let $M\ge1$, $N_0=\lceil8M\rceil$, $\varkappa=1+\log N_0$ and $\lambda=\frac\pi{2e\varkappa}$. There is a nonincreasing $\theta\in C^1(\mathbb R)$ with $\theta=1$ on $(-\infty,-1]$, $\theta=0$ on $[-\frac12,\infty)$ such that for
$\theta_X(x)=\theta(x/X)$, $X>0$, and $\chi_X=\theta_X-\theta_{4X}$*
$$|\hat\chi_X(\zeta)|\le4X\,\Omega(X|\zeta|)\quad(\operatorname{Im}\zeta\ge0),\qquad \Omega(t)\le\begin{cases}e^{1-\lambda t},&0\le t\le N_0/\lambda,\\ e^{-N_0}(N_0/\lambda t)^{N_0},&t\ge N_0/\lambda,\end{cases}\tag{4.2}$$
*where $\Omega$ is nonincreasing. For real $t\ne0$ the Fourier transform of $\theta_X$ is outside of $0$ the function $\Theta_X$ with $|\Theta_X(t)|\le\frac1{2\pi|t|}\Omega(X|t|)$.*

*Proof.* Let $l_k=\frac1{2\varkappa k}$, $1\le k\le N_0$; then $\sum l_k\le\frac12$. Let $h$ be the convolution of $\delta_{-1/2}$ and of the uniform probability densities on $[-l_k,0]$. It is a continuous probability density with support in
$[-1,-\frac12]$. Put $\theta(x)=\int_x^\infty h$. For $\operatorname{Im}\zeta\ge0$ the transform of the uniform density on $[-l,0]$ is $\frac{e^{2\pi il\zeta}-1}{2\pi il\zeta}$, which is bounded by $\min(1,\frac1{\pi l|\zeta|})$. Hence
$|\hat h(\zeta)|\le\Omega(|\zeta|)$ with $\Omega(t)=\prod_k\min(1,\frac1{\pi l_kt})$. Let $r=\lambda t$; then $\frac1{\pi l_kt}=\frac{2\varkappa k}{\pi t}=\frac k{er}$. If $r\le N_0$, we keep the factors with $k\le r$, each at most $e^{-1}$: $\Omega(t)\le e^{-\lfloor r\rfloor}\le e^{1-r}$.
If $r\ge N_0$, $\Omega(t)\le\prod_{k\le N_0}\frac k{er}\le(\frac{N_0}{er})^{N_0}$. Since $\chi_X'=-\frac1Xh(\frac xX)+\frac1{4X}h(\frac x{4X})$, we have
$|\hat\chi_X(\zeta)|=\bigl|\frac{\hat h(4X\zeta)-\hat h(X\zeta)}{2\pi i\zeta}\bigr|\le\frac1{\pi|\zeta|}\Omega(X|\zeta|)\le4X\Omega(X|\zeta|)$ if $X|\zeta|\ge1$. If $X|\zeta|<1$, then $\Omega(X|\zeta|)=1$, because $\pi l_1=\frac\pi{2\varkappa}<1$ ($\varkappa\ge1+\log8$), and
$|\hat\chi_X(\zeta)|\le\int\chi_X\le4X$, because $\chi_X$ is supported in $[-4X,-X/2]$ and $|e^{-2\pi ix\zeta}|\le1$ for $x\le0$, $\operatorname{Im}\zeta\ge0$. The last claim follows in the same way from $\theta_X'=-\frac1Xh(\frac xX)$. ∎

**Lemma 3.** *Let $D\in L^1(\mathbb R)$, $D\ge0$, $0<\gamma\le1$, $\eta>0$.* (a) *If $|\xi'-\xi|\le\eta/\gamma$, then $P_\eta D(\xi')\le\frac3\gamma P_{\eta/\gamma}D(\xi)$.* (b) *$y\mapsto\frac1yP_yD(\xi)$ is nonincreasing and continuous on
$(0,\infty)$.* (c) *$\int_{\mathbb R}P_yD=\int_{\mathbb R}D$.*
*Proof.* (a) Let $y=\eta/\gamma\ge\eta$. For every $t$, $(\xi-t)^2\le2(\xi'-t)^2+2y^2$, so $y^2+(\xi-t)^2\le3y^2+2(\xi'-t)^2\le\frac3{\gamma^2}(\eta^2+(\xi'-t)^2)$. Hence
$P_\eta(\xi'-t)=\frac1\pi\frac\eta{\eta^2+(\xi'-t)^2}\le\frac1\pi\frac{3\gamma y}{\gamma^2(y^2+(\xi-t)^2)}=\frac3\gamma P_y(\xi-t)$. (b) $\frac1yP_y(t)=\frac1{\pi(y^2+t^2)}$. (c) Fubini. ∎

**Lemma 4 (small at most points implies small at all points).** *There is an absolute constant $C$ such that the following holds. Let $0<\beta\le\frac1{2C_A}$, $s\ge0$, $a',B>0$; let $P\in L^2(\mathbb R)$, $\|P\|\le1$, let $E'\subset\mathbb R$ and
$\Xi\subset(-\infty,-s)$ be measurable, $|E'|\le a'$, $|\Xi|\le B$, and*
$$\int_{\mathbb R\setminus E'}|P|^2+\int_{(-\infty,-s)\setminus\Xi}|\hat P|^2\le\delta,\qquad0<\delta\le\tfrac12 .$$
*Then $\|\hat P\|_{L^2(-\infty,-s)}\le\exp\bigl(C(1+\frac{a'B}\beta)\bigr)\,\delta^{(1-C_A\beta)/2}$.*

*Proof.* Let $P_1=P\mathbf 1_{E'}$. We show that for every $\xi_0\le-s$
$$|\hat P_1(\xi_0)|\le7\Bigl(\frac{a'}\beta\Bigr)^{1/2}\exp\Bigl(C_A\Bigl(\frac{16a'B}\beta+1\Bigr)\Bigr)\delta^{(1-C_A\beta)/2}.\tag{4.3}$$
This is Nazarov's random periodization, as in Section 10 of the N134 report, with a free parameter $\beta$. Replacing $P(x)$ by $e^{-2\pi i\xi_0x}P(x)$ and $\Xi$ by $\Xi-\xi_0$ we may assume that $\xi_0=0$, $|\Xi\cap\mathbb R_-|\le B$ and
$\int_{\mathbb R_-\setminus\Xi}|\hat P|^2+\int_{\mathbb R\setminus E'}|P|^2\le\delta$. Let $\varepsilon=\frac\beta{2a'}$, let $v$ be uniformly distributed on $(1,2)$, $\omega=\varepsilon v$, and $G(t)=\omega^{-1/2}\sum_{k\in\mathbb Z}P_1((t+k)/\omega)$ on $\mathbb R/\mathbb Z$. Since
$P_1\in L^1(\mathbb R)$, $\hat G(q)=\omega^{1/2}\hat P_1(q\omega)$ for $q\in\mathbb Z$, and $G=0$ outside of the image of $\omega E'$, whose measure is at most $\omega a'\le\beta$. For measurable $S\subset\mathbb R$
$$\mathbb E\sum_{q\ne0,\,q\omega\in S}|\hat G(q)|^2\le3\int_S|\hat P_1|^2,\qquad\mathbb E\,\#\{q\ne0:q\omega\in S\}\le\frac2\varepsilon|S| .\tag{4.4}$$
Indeed, for $q\ge1$ we substitute $\xi=q\varepsilon v$. The weights of $\xi$ in the two sums are $X\sum_{X/2<q<X}q^{-2}$ and $\frac1\varepsilon\sum_{X/2<q<X}q^{-1}$ with $X=\xi/\varepsilon$. Both sums are empty for $X\le1$. For $1<X<2$ the weights are
at most $X<2$ and $\frac1\varepsilon$. For $X\ge2$ the first is at most $X(\frac4{X^2}+\frac1X)\le3$ and the second at most $\frac1\varepsilon(\frac2X+\log2)\le\frac2\varepsilon$. Negative $q$ are treated in the same way.
By (4.4), $\mathbb E\|G\|_2^2\le3\|P_1\|^2+\omega|\int P_1|^2\le3+\omega a'\le4$. With $\hat P_1=\hat P-(P-P_1)^\wedge$ we get $\mathbb E\sum_{q\le-1,\,q\omega\notin\Xi}|\hat G(q)|^2\le3\cdot2\delta$, and
$\mathbb E\,\#\{q\le-1:q\omega\in\Xi\}\le\frac{4a'B}\beta$. By Markov's inequality we can fix $\omega\in(\frac\beta{2a'},\frac\beta{a'})$ such that
$$\|G\|_2^2\le16,\qquad X_0:=\sum_{q\le-1,\,q\omega\notin\Xi}|\hat G(q)|^2\le24\delta,\qquad n:=\#\mathcal M\le\frac{16a'B}\beta,\quad\mathcal M=\{q\le-1:q\omega\in\Xi\} .$$
Let $N=\max(\{0\}\cup\{|q|:q\in\mathcal M\})$ and $h=\frac14\sum_{q\in\mathcal M\cup\{0,1,\dots\}}\hat G(q)z^{N+q}$. Then $h\in H^2(\mathbb D)$, $\|h\|_2\le1$, $\hat h(N)=\frac14\hat G(0)$, at most $n$ coefficients below $N$ are
nonzero, and on $F=\{G=0\}$, $|F|\ge1-\beta$, we have $4|h|=|4\bar z^Nh-G|$, so $\int_F|h|^2\le\frac{X_0}{16}\le\frac32\delta=:\rho^2\le1$. By (N),
$|\hat P_1(0)|=\omega^{-1/2}|\hat G(0)|\le4\bigl(\frac{2a'}\beta\bigr)^{1/2}e^{C_A(n+1)}\bigl(\frac32\delta\bigr)^{(1-C_A\beta)/2}$. As $4\sqrt2\,(\frac32)^{1/2}<7$, this is (4.3).

Now $\|\hat P\|_{L^2(-\infty,-s)}\le\bigl(\int_{(-\infty,-s)\setminus\Xi}|\hat P|^2\bigr)^{1/2}+\|\hat P_1\|_{L^2(\Xi)}+\|P-P_1\|\le2\delta^{1/2}+B^{1/2}\sup_{\xi_0\le-s}|\hat P_1(\xi_0)|$, and
$(a'B/\beta)^{1/2}\le e^{a'B/\beta}$. ∎

## 5. One column

Fix $M\ge1$ and the objects $N_0,\varkappa,\lambda,\theta,\theta_X,\chi_X$ of Lemma 2. We put
$$S_X=\frac{400\varkappa M}X\quad(X>0),\qquad\gamma=\frac\lambda{30}=\frac\pi{60e\varkappa},\qquad R_X=\frac{N_0}{\lambda X} .$$
As $N_0\le9M$, $R_X\le\frac{18e\varkappa M}{\pi X}\le\frac{15.6\,\varkappa M}X\le\frac1{24}S_X$. For $P\in L^2$ with support in $[-2X,-\frac X2]$ and $H\ge0$ let
$$P^H(x)=e^{-4\pi XH}e^{-2\pi Hx}P(x),\qquad\text{so}\quad|P^H|\le|P|,\qquad\widehat{P^H}(\xi)=e^{-4\pi XH}\hat P(\xi-iH).\tag{5.1}$$

**Proposition 5 (small at most points).** *Let $X>0$, $H\ge0$, $4\pi XH\le\frac M{10}$, $e^{-M}\le\tau\le1$, $1\le u\le\frac M5$. Let $g\in L^2(\mathbb R)$, $\|g\|\le1$, $g=0$ on $(-\infty,-2X)$, and $P=\theta_Xg$. Let $q,D\in L^1(\mathbb R)$, $q,D\ge0$,
$\int q\le\tau^2$, and*
$$|\hat g(\xi-iH)|^2\le q(\xi)e^{2D(\xi)}\quad\text{for almost every }\xi<-\tfrac14S_X .\tag{5.2}$$
*Put $\Xi=\{\xi<-\frac13S_X:3P_{u/(\gamma X)}D(\xi)>\gamma u\}$. Then $\int_{(-\infty,-\frac13S_X)\setminus\Xi}|\hat P(\xi-iH)|^2d\xi\le(180\varkappa e^{15u}\tau)^2$.*

*Proof.* *Representation.* $\theta_{4X}=0$ on $[-2X,\infty)$, so $\theta_{4X}g=0$ and $P=\chi_Xg$. For $\epsilon>0$, $e^{-2\pi Hx}P=(e^{2\pi\epsilon x}\chi_X)(e^{-2\pi(H+\epsilon)x}g)$ is a product of two functions of $L^2$. So for every $\xi\in\mathbb R$
$$\hat P(\xi-iH)=\int_{\operatorname{Im}\zeta=-H-\epsilon}\hat g(\zeta)\,\hat\chi_X(\xi-iH-\zeta)\,d\zeta .$$
The integrand is analytic in $\operatorname{Im}\zeta<0$. In every strip $-H-\eta_1\le\operatorname{Im}\zeta\le-H-\epsilon$ the function $\hat g$ is bounded (since $e^{-2\pi(H+\epsilon)x}g\in L^1$) and $\hat\chi_X(\xi-iH-\zeta)=O(1/|\zeta|)$. So we may replace the line by
$$\Gamma_\xi=\{\xi+s-i(H+\eta(s)):s\in\mathbb R\},\qquad\eta(s)=\frac uX+\gamma\min(|s|,R_X).$$
On $\Gamma_\xi$ the second factor is $\hat\chi_X(-s+i\eta(s))$.

*The exponent on the whole line.* Let $q_1=q\mathbf 1_{(-\infty,-S_X/4)}+e^{-2.2M}|\hat g(\cdot-iH)|^2\mathbf 1_{[-S_X/4,\infty)}$ and $D_1=D+1.1M\,\mathbf 1_{[-S_X/4,\infty)}$. Then $|\hat g(t-iH)|^2\le q_1(t)e^{2D_1(t)}$ for almost every $t\in\mathbb R$, and
$\int q_1\le\tau^2+e^{-2.2M}e^{8\pi XH}\le2\tau^2$.

*Typical points.* Let $y_0=\frac u{\gamma X}$, $\xi<-\frac13S_X$, $\xi\notin\Xi$, $|s|\le R_X$ and $\eta=\eta(s)$. Then $\eta/\gamma\ge y_0$ and $|s|\le\eta/\gamma$. By Lemma 3(a), (b)
$$P_\eta D(\xi+s)\le\frac3\gamma P_{\eta/\gamma}D(\xi)\le\frac3\gamma\cdot\frac\eta{\gamma y_0}P_{y_0}D(\xi)\le\frac\eta{\gamma^2y_0}\,\gamma u=X\eta .$$
Moreover $\xi+s\le-(\frac13-\frac1{24})S_X$ has distance at least $\frac1{24}S_X$ from $[-\frac14S_X,\infty)$; so $1.1M\,P_\eta\mathbf 1_{[-S_X/4,\infty)}(\xi+s)\le1.1M\frac{24\eta}{\pi S_X}\le\frac12X\eta$. Hence $P_\eta D_1(\xi+s)\le\frac32X\eta$, and Lemma 1 with $A=2X$, $h=H$ gives
$$|\hat g(\xi+s-i(H+\eta))|\le e^{4\pi X\eta+\frac32X\eta}Q_s(\xi)^{1/2}\le e^{15X\eta}Q_s(\xi)^{1/2},\qquad Q_s(\xi)=P_{\eta(s)}q_1(\xi+s).\tag{5.3}$$
Here $\int_{\mathbb R}Q_s(\xi)\,d\xi=\int q_1\le2\tau^2$ for every $s$, because $\eta(s)$ does not depend on $\xi$.

*The part $|s|\le R_X$ of the integral.* There $15X\eta(s)=15u+\frac12\lambda X|s|$, and $|\hat\chi_X(-s+i\eta(s))|\le4Xe^{1-\lambda X|s|}$ by (4.2). As $|d\zeta|\le1.01\,ds$, Minkowski's inequality shows that the $L^2$-norm of this part over
$\xi\in(-\infty,-\frac13S_X)\setminus\Xi$ is at most
$$1.01\int_{\mathbb R}e^{15u+\frac12\lambda X|s|}\,4Xe^{1-\lambda X|s|}\,(2\tau^2)^{1/2}ds=1.01\cdot4\sqrt2\,e\cdot\frac4\lambda\,e^{15u}\tau\le\frac{63}\lambda e^{15u}\tau\le110\,\varkappa\,e^{15u}\tau .$$

*The part $|s|>R_X$.* There $\eta=\eta_1$ is constant, $X\eta_1=u+\gamma XR_X=u+\frac{N_0}{30}$, and $\|\hat g(\cdot-i(H+\eta_1))\|\le e^{4\pi X(H+\eta_1)}$. By (4.2),
$$\int_{|s|>R_X}|\hat\chi_X(-s+i\eta_1)|\,ds\le8X\int_{R_X}^\infty e^{-N_0}\Bigl(\frac{R_X}s\Bigr)^{N_0}ds=\frac{8N_0}{(N_0-1)\lambda}e^{-N_0}\le16\varkappa e^{-N_0}.$$
By Young's inequality the $L^2(\mathbb R)$-norm of this part is at most $16\varkappa\exp(\frac M{10}+4\pi u+\frac{4\pi}{30}N_0-N_0)\le16\varkappa e^{-M}\le16\varkappa\tau$, because $4\pi u\le2.6M$ and $(1-\frac{4\pi}{30})N_0\ge4.6M$. The sum of both parts is at most
$180\varkappa e^{15u}\tau$. ∎

**Proposition 6 (small at all points).** *Let the hypotheses of Proposition 5 hold, and let $\tau\ge e^{4\pi XH-M}$. Let $E'\subset\mathbb R$, $|E'|\le a'$, $\int_{\mathbb R\setminus E'}|P|^2\le e^{-2M}$, $|\Xi|\le B$, $0<\beta\le\frac1{2C_A}$. There is an absolute constant $C_2$ such
that, if*
$$\Lambda:=C_2\Bigl(1+\log\varkappa+u+\beta M+\frac{a'B}\beta\Bigr)\quad\text{and}\quad e^\Lambda\tau\le1,\qquad\text{then}\qquad\|\hat P(\cdot-iH)\|_{L^2(-\infty,-\frac13S_X)}\le e^\Lambda\tau .$$

*Proof.* $P=\theta_Xg$ is supported in $[-2X,-\frac X2]$, and (5.1) applies: $\|P^H\|\le1$ and $\int_{\mathbb R\setminus E'}|P^H|^2\le e^{-2M}\le(e^{-4\pi XH}\tau)^2$. By Proposition 5 the function $P^H$ satisfies the hypothesis of Lemma 4 with $s=\frac13S_X$ and
$\delta=(181\varkappa e^{15u}e^{-4\pi XH}\tau)^2$; if $C_2$ is large, then $\delta\le\frac12$ because $e^\Lambda\tau\le1$. (If $a'=0$ or $B=0$, we replace it by a small positive number.) Since $\delta\ge e^{-2M}$, we have $\delta^{-C_A\beta/2}\le e^{C_A\beta M}$, and Lemma 4 gives
$\|\widehat{P^H}\|_{L^2(-\infty,-\frac13S_X)}\le\exp\bigl(C(1+\frac{a'B}\beta)+C_A\beta M\bigr)\,181\varkappa e^{15u}e^{-4\pi XH}\tau$. Multiply by $e^{4\pi XH}$. ∎

**Proposition 7 (no frequencies near $0$).** *Let $M\ge1$, $a>0$ and $X\ge X_*:=2.4\cdot10^7\varkappa a$. Let $Q\in L^2(\mathbb R)$, $\|Q\|\le1$, $e^{-M}\le\tau\le1$, let $E'\subset\mathbb R$, $|E'|\le a$, $\int_{\mathbb R\setminus E'}|Q|^2\le\tau^2$ and
$\|\hat Q\|_{L^2(-\infty,-S_X)}\le\tau$. Then $\|\hat Q\|_{L^2(-\infty,2S_X)}\le5e^{M/50}\tau$.*

*Proof.* Let $Q_+$ be the part of $Q$ with the frequencies in $[-S_X,\infty)$ and $W(x)=e^{2\pi iS_Xx}Q_+(x)$. $W$ has frequencies in $[0,\infty)$ only; so it belongs to $H^2$ of the upper half-plane, and the Fourier transform of $W(\cdot+iy)$
is $\hat W(\xi)e^{-2\pi\xi y}$. We have $\|Q-Q_+\|\le\tau$, so $\int_{\mathbb R\setminus E'}|W|^2\le4\tau^2$. We use Lemma 1 with $q=(\mathbf 1_{\mathbb R\setminus E'}+\tau^2\mathbf 1_{E'})|W|^2$, $\int q\le5\tau^2$, and $D=\log\frac1\tau\,\mathbf 1_{E'}\le M\mathbf 1_{E'}$. As
$P_y\mathbf 1_{E'}\le\frac a{\pi y}$,
$$\|W(\cdot+iy)\|\le\bigl(5\tau^2e^{2Ma/\pi y}\bigr)^{1/2}\le2.3\,e^{Ma/\pi y}\tau ,\qquad\|\hat W\|_{L^2(0,3S_X)}\le e^{6\pi S_Xy}\|W(\cdot+iy)\| .$$
Let $y=\frac X{240000\,\pi\varkappa}$. Then $6\pi S_Xy=\frac M{100}$, and $\frac{Ma}{\pi y}=\frac{240000\,\varkappa Ma}X\le\frac M{100}$. As $\hat Q_+(\xi)=\hat W(\xi+S_X)$, we get
$\|\hat Q\|_{L^2(-\infty,2S_X)}\le\tau+2.3e^{M/50}\tau$. ∎

**Proposition 8 (return to the real axis).** *Let $P\in L^2$ be supported in $[-2X,-\frac X2]$, $\|P\|\le1$, $H\ge0$, and $\|\widehat{P^H}\|_{L^2(-\infty,2S_X)}\le\rho$. Then $\|\hat P\|_{L^2(-\infty,S_X)}\le80\varkappa\,e^{4\pi XH}(\rho+e^{-8M})$.*

*Proof.* Let $\chi^\circ=\theta_{X/2}-\theta_{4X}$, so $\chi^\circ=1$ on $[-2X,-\frac X2]$. As in the proof of Lemma 2, $|\hat\chi^\circ(\zeta)|\le4X\,\Omega(\frac12X|\zeta|)$ for $\operatorname{Im}\zeta\ge0$. Since
$P=e^{4\pi XH}\,(e^{2\pi Hx}\chi^\circ)\,P^H$, we have $\hat P(\xi)=e^{4\pi XH}\int\widehat{P^H}(\xi')\hat\chi^\circ(\xi-\xi'+iH)\,d\xi'$. By (4.2),
$$\int_{\mathbb R}|\hat\chi^\circ(t+iH)|dt\le\frac{16e}\lambda+32\varkappa e^{-N_0}\le80\varkappa,\qquad\int_{|t|\ge S_X}|\hat\chi^\circ(t+iH)|dt\le8X\int_{2R_X}^\infty e^{-N_0}\Bigl(\frac{2R_X}t\Bigr)^{N_0}dt\le32\varkappa e^{-N_0},$$
because $S_X\ge2R_X$. For $\xi<S_X$ we split the integral at $\xi'=2S_X$ and use Young's inequality for both parts. ∎

## 6. Removal of the outer columns

Let the hypotheses of Theorem 1 hold. "If $c_0$ is small enough" refers to (1.2). Since $J\ge1$, (1.2) implies $\log(2+M)\le c_0M$; so $M$ is large if $c_0$ is small. We have $\varkappa\le C\log(2+M)$. Let
$$X_*=2.4\cdot10^7\varkappa a,\qquad X_i=2^iX_*,\qquad\text{column }i:\ [-2X_i,-\tfrac12X_i]\qquad(i=0,1,2,\dots).$$
*The number $I$.* In case (T1) $E$ is bounded up to a null set, because $J_E(a,\infty)<\infty$; let $I\ge0$ be an integer with $|E\cap(-\infty,-X_I)|=0$. In case (T2) let $I\ge0$ be the smallest integer with $X_I\ge T$. Put
$$P_i=(\theta_{X_i}-\theta_{X_{i+1}})f\quad(0\le i\le I),\qquad F=\theta_{X_{I+1}}f,\qquad\text{so}\quad\theta_{X_j}f=F+\sum_{j\le i\le I}P_i\quad(0\le j\le I+1).$$
$P_i$ is supported in column $i$, and $F$ in $(-\infty,-X_I]$. Let $\mathcal I$ be the set of the $i\in\{0,\dots,I\}$ for which $E$ has positive measure in column $i$, and $a_i'=|E\cap[-2X_i,-\frac12X_i]|$. We use three facts.

(6.a) *$\#\mathcal I\le6J$.* Let $D_j=[-2^{j+1}a,-2^ja)$. If $i\in\mathcal I$, then column $i$ meets some $D_j$ with $|E\cap D_j|>0$, and $j\ge0$ because $\frac12X_*\ge a$. If $D_j$ meets column $i$, then $2^{j-1}a<X_i<2^{j+2}a$;
so each $D_j$ meets at most three columns. In case (T1) this gives $\#\mathcal I\le3(J-1)$. In case (T2) let $I\ge1$ (otherwise $\#\mathcal I\le1$). Then $X_I<2T$, and a $D_j$ that meets a column $i\le I$ has $2^ja<2X_I<4T$. So all these $j$,
except at most two of them, are counted in $J_E(a,T)$, and $\#\mathcal I\le3(J-1+2)\le6J$.

(6.b) *For every $A\subset\{0,\dots,I\}\setminus\mathcal I$ we have $\|\sum_{i\in A}P_i\|\le e^{-M}$.* Indeed, the sum is $\varphi f$, where $\varphi=\sum_{i\in A}(\theta_{X_i}-\theta_{X_{i+1}})$ has values in $[0,1]$ and is supported in the
columns $i\in A$, in which $E$ has measure $0$. So (1.1) applies.

(6.c) *$\sum_{i\in\mathcal I}a_i'\le2a$,* because almost every point lies in at most two columns.

**Lemma 9 (the far part).** *If $c_0$ is small enough and $C_0$ is large enough, then $\|\hat F\|_{L^2(\mathbb R_-)}\le e^{-M+M/400}$.*

*Proof.* In case (T1), $|E\cap(-\infty,-X_I]|=0$, so $\|F\|\le e^{-M}$ by (1.1). In case (T2) let $\tilde\Sigma\supset\Sigma$ be the union of the $N$ intervals, $Y=X_{I+1}\ge2T$, and $R=\frac{N_0}{\lambda Y}$.
Write $f=f_1+f_2$, where $\hat f_1=\hat f\mathbf 1_{\mathbb R_-\setminus\tilde\Sigma}$. Then $\|\theta_Yf_1\|\le\|f_1\|\le e^{-M}$. Let $\Xi$ be the set of the $\xi<0$ whose distance to $\tilde\Sigma\cup[0,\infty)$ is less than $R$. For $\xi<0$, $\xi\notin\Xi$, Lemma 2 gives
$(\theta_Yf_2)^\wedge(\xi)=\int_{|t|\ge R}\hat f_2(\xi-t)\Theta_Y(t)dt$, and by Young's inequality and (4.2) the norm of this function in $L^2(\mathbb R_-\setminus\Xi)$ is at most
$\int_{|t|\ge R}\frac{\Omega(Y|t|)}{2\pi|t|}dt\le\frac{e^{-N_0}}\pi\int_R^\infty\bigl(\frac Rt\bigr)^{N_0}\frac{dt}t\le e^{-8M}$. So $\int_{\mathbb R_-\setminus\Xi}|\hat F|^2\le4e^{-2M}$. Moreover $|\Xi|\le b+2NR+R\le b+3NR\le2b$, since
$3NR=\frac{3NN_0}{\lambda Y}\le\frac{3N\cdot9M\cdot2e\varkappa}{2\pi T}\le b$ by the definition of $T$, if $C_0$ is large. Finally $\int_{\mathbb R\setminus E}|F|^2\le e^{-2M}$. We apply Lemma 4 with $P=F$, $E'=E$, $a'=a$, $s=0$, $B=2b$, $\delta=5e^{-2M}$ and
$\beta=(ab/M)^{1/2}$; $\beta\le\frac1{2C_A}$ by (1.2). The result is $\|\hat F\|_{L^2(\mathbb R_-)}\le\exp\bigl(C+C\frac{ab}\beta+C_A\beta M\bigr)3e^{-M}\le\exp(C+C\sqrt{abM}-M)$, and $C+C\sqrt{abM}\le(\frac CM+C\sqrt{c_0})M\le\frac M{400}$ by (1.2). ∎

**The process.** Let $i_1>i_2>\dots>i_r$ be the elements of $\mathcal I$, $r\le6J$ (possibly $r=0$). For $1\le k\le r$ put
$$X_{(k)}=X_{i_k},\quad a_k'=a_{i_k}',\quad g_{(k)}=(1-\theta_{2X_{(k)}})f,\quad P_{(k)}=\theta_{X_{(k)}}g_{(k)}=(\theta_{X_{(k)}}-\theta_{2X_{(k)}})f=P_{i_k} .$$
Let $\varepsilon_1\in(0,1)$ be an absolute constant that will be chosen below, and $B=\varkappa^2b/\varepsilon_1$. We start with
$$H_0=0,\qquad D_0=M\mathbf 1_\Sigma,\qquad\tau_0=4e^{-M+M/400},$$
and define for $k=1,\dots,r$ successively
$$u_k=\min\bigl\{u\ge1:\ \bigl|\{\xi\in\mathbb R:3P_{u/(\gamma X_{(k)})}D_{k-1}(\xi)>\gamma u\}\bigr|\le B\bigr\},\qquad y_k=\frac{u_k}{\gamma X_{(k)}},\qquad H_k=H_{k-1}+y_k,$$
$$D_k=(P_{y_k}D_{k-1}-u_k)_+,\qquad\beta_k=\Bigl(\frac{a_k'B}M\Bigr)^{1/2},\qquad\Lambda_k=C_2\bigl(1+\log\varkappa+u_k+2(a_k'BM)^{1/2}\bigr),\qquad\tau_k=4e^{\Lambda_k+7u_k/\gamma}\,\tau_{k-1} .$$

**Lemma 10 (bookkeeping).** (a) *The minimum in the definition of $u_k$ exists, and $\sum_{k\le r}u_k\le r+\frac{3Mb}{\gamma B}$.* (b) *If $\varepsilon_1$ is a suitable absolute constant and $c_0$ is small enough, then for $1\le k\le r$: $u_k\le\frac M5$,
$\beta_k\le\frac1{2C_A}$, $\tau_r\le4e^{-M+M/200}$, $4\pi X_{(k)}H_{k-1}\le\frac M{400}$ and $\tau_{k-1}\ge e^{4\pi X_{(k)}H_{k-1}-M}$.*

*Proof.* (a) With $y=u/(\gamma X_{(k)})$ the set in the definition is $A_u=\{\frac3yP_yD_{k-1}>\gamma^2X_{(k)}\}$. By Lemma 3(b) the sets $A_u$ decrease when $u$ increases, and $\bigcup_{u>u'}A_u=A_{u'}$; by Lemma 3(c) and Chebyshev's inequality
$|A_u|\le\frac3{\gamma u}\int D_{k-1}\to0$ as $u\to\infty$. So the minimum exists. If $u_k>1$, then $|A_u|>B$ for $1\le u<u_k$, and $\bigcap_{u<u_k}A_u\subset\{3P_{y_k}D_{k-1}\ge\gamma u_k\}$; so the last set has measure at least $B$, and as $\frac\gamma3\le1$,
$$\int D_{k-1}-\int D_k=\int\bigl(P_{y_k}D_{k-1}-D_k\bigr)=\int\min(P_{y_k}D_{k-1},u_k)\ge\tfrac13\gamma u_kB .$$
In every case $\int D_k\le\int D_{k-1}$. Hence $\sum_{u_k>1}\frac13\gamma u_kB\le\int D_0\le Mb$.

(b) By (a), $\sum u_k\le6J+\frac{3\varepsilon_1M}{\gamma\varkappa^2}$, and $\frac1\gamma=C\varkappa$. So $\frac1\gamma\sum u_k\le C(\varkappa J+\varepsilon_1M)$. By (6.c) and the Cauchy-Schwarz inequality
$\sum(a_k'BM)^{1/2}\le(BM)^{1/2}(12Ja)^{1/2}=(12\varkappa^2JabM/\varepsilon_1)^{1/2}\le C(c_0/\varepsilon_1)^{1/2}M$, by (1.2). Therefore
$$\log\frac{\tau_r}{\tau_0}\le C\Bigl(J\varkappa+\frac1\gamma\sum_ku_k+\sum_k(a_k'BM)^{1/2}\Bigr)\le C\bigl(c_0+\varepsilon_1+(c_0/\varepsilon_1)^{1/2}\bigr)M .$$
We choose first $\varepsilon_1$ and then $c_0$ so small that this is at most $\frac M{400}$ and that $u_k\le\sum u_j\le\frac M5$ and $\beta_k\le(2aB/M)^{1/2}\le C(c_0/\varepsilon_1)^{1/2}\le\frac1{2C_A}$. Since $X_{(k)}\le2^{-(k-j)}X_{(j)}$ for $j\le k$,
$4\pi X_{(k)}H_{k-1}=\sum_{j<k}\frac{4\pi X_{(k)}}{\gamma X_{(j)}}u_j\le\frac{2\pi}\gamma\sum_{j<k}u_j\le\log\frac{\tau_{k-1}}{\tau_0}$. This gives the last two claims, because $\tau_0\ge e^{-M}$. ∎

**Proposition 11.** *Let $\varepsilon_1$, $c_0$ be as in Lemma 10. For $k=1,\dots,r$, with $X=X_{(k)}$, $H=H_{k-1}$,*
(6.d) *there is $q_{k-1}\in L^1(\mathbb R)$, $q_{k-1}\ge0$, $\int q_{k-1}\le\tau_{k-1}^2$, such that $|\hat g_{(k)}(\xi-iH)|^2\le q_{k-1}(\xi)e^{2D_{k-1}(\xi)}$ for almost every $\xi<-\frac14S_X$;*
(6.e) *$\|\hat P_{(k)}(\cdot-iH)\|_{L^2(-\infty,-\frac13S_X)}\le e^{\Lambda_k}\tau_{k-1}\le\tau_r$.*

*Proof.* *(6.d) for $k=1$.* The function $g_{(1)}=f-\theta_{2X_{(1)}}f$ is $f-F$ minus a sum of functions $P_i$ with $i\notin\mathcal I$. By (1.1), Lemma 9 and (6.b), $\|\hat g_{(1)}\|_{L^2(\mathbb R_-\setminus\Sigma)}\le3e^{-M+M/400}$. So
$q_0=(\mathbf 1_{\mathbb R_-\setminus\Sigma}+e^{-2M}\mathbf 1_\Sigma)|\hat g_{(1)}|^2$ has $\int q_0\le\tau_0^2$, and $|\hat g_{(1)}|^2=q_0e^{2D_0}$ on $\mathbb R_-$.

*(6.d) implies (6.e).* By Lemma 10(b) the hypotheses of Proposition 5 hold for $g=g_{(k)}$, $P=P_{(k)}$, $u=u_k$, $D=D_{k-1}$, $\tau=\tau_{k-1}$, and $|\Xi|\le B$ by the definition of $u_k$. We apply Proposition 6 with $\beta=\beta_k$ and $E'=E\cap[-2X,-\frac X2]$; then
$\beta M=\frac{a_k'B}\beta=(a_k'BM)^{1/2}$ and $\Lambda=\Lambda_k$. (Recall that $|P_{(k)}|\le|f|$ and $P_{(k)}=0$ on $[0,\infty)$.)

*(6.d) for $k<r$ implies (6.d) for $k+1$.* Let $X,H$ be as above (for $k$), $X^+=X_{(k+1)}\le\frac X2$, $g^+=g_{(k+1)}$. The function $R=(\theta_{2X^+}-\theta_X)f=\sum_{i_{k+1}<i<i_k}P_i$ satisfies $\|R\|\le e^{-M}$ by (6.b), it vanishes on $(-\infty,-X)$, and
$g^+=g_{(k)}-P_{(k)}-R$. So $\|\hat R(\cdot-iH)\|\le e^{2\pi XH-M}\le\tau_{k-1}$ by Lemma 10(b). Hence for almost every $\xi<-\frac13S_X$
$$|\hat g^+(\xi-iH)|^2\le q'(\xi)e^{2D_{k-1}(\xi)},\qquad q'=3\bigl(q_{k-1}+|\hat P_{(k)}(\cdot-iH)|^2+|\hat R(\cdot-iH)|^2\bigr)\mathbf 1_{(-\infty,-S_X/3)},\qquad\int q'\le3(1+e^{2\Lambda_k}+1)\tau_{k-1}^2\le9e^{2\Lambda_k}\tau_{k-1}^2 .$$
Put $q''=q'+e^{-2.2M}|\hat g^+(\cdot-iH)|^2\mathbf 1_{[-S_X/3,\infty)}$. As $g^+=0$ on $(-\infty,-2X^+)$ and $4\pi X^+H\le\frac M{10}$, $\int q''\le9e^{2\Lambda_k}\tau_{k-1}^2+e^{-2M}\le10e^{2\Lambda_k}\tau_{k-1}^2$. Lemma 1 with $A=2X^+$, $h=H$, $\eta=y_k$ gives for all $\xi$
$$|\hat g^+(\xi-iH_k)|^2\le e^{8\pi X^+y_k}\,P_{y_k}q''(\xi)\,\exp\bigl(2P_{y_k}D_{k-1}(\xi)+2.2M\,P_{y_k}\mathbf 1_{[-S_X/3,\infty)}(\xi)\bigr).$$
Here $8\pi X^+y_k\le4\pi Xy_k=\frac{4\pi u_k}\gamma$, and $P_{y_k}D_{k-1}\le u_k+D_k$. If $\xi<-\frac12S_X$, then $P_{y_k}\mathbf 1_{[-S_X/3,\infty)}(\xi)\le\frac{6y_k}{\pi S_X}$, and
$2.2M\cdot\frac{6y_k}{\pi S_X}=\frac{13.2\,u_k}{400\pi\varkappa\gamma}\le u_k$, because $\varkappa\gamma=\frac\pi{60e}>0.019$. So for $\xi<-\frac12S_X$
$$|\hat g^+(\xi-iH_k)|^2\le q_k(\xi)e^{2D_k(\xi)},\qquad q_k=e^{4\pi u_k/\gamma+3u_k}P_{y_k}q'',\qquad\int q_k\le10e^{2\Lambda_k+4\pi u_k/\gamma+3u_k}\tau_{k-1}^2\le\tau_k^2,$$
since $4\pi+3\gamma\le14$. As $\frac14S_{X^+}\ge\frac12S_X$, this is (6.d) for $k+1$. ∎

**Proposition 12.** *If $c_0$ is small enough and $C_0$ is large enough, then for $(Q,X)=(P_i,X_i)$, $i\in\mathcal I$, and for $(Q,X)=(F,X_{I+1})$*
$$\|\hat Q\|_{L^2(-\infty,S_X)}\le e^{-0.96M} .\tag{6.1}$$
*Consequently $\|(\theta_{X_*}f)^\wedge\|_{L^2(\mathbb R_-)}\le e^{-0.95M}$.*

*Proof.* Let $Q=P_{(k)}$, $X=X_{(k)}$, $H=H_{k-1}$. By (5.1) and (6.e), $\|\widehat{Q^H}\|_{L^2(-\infty,-S_X)}\le e^{-4\pi XH}\tau_r\le\tau_r$, and $\int_{\mathbb R\setminus E}|Q^H|^2\le\int_{\mathbb R_-\setminus E}|f|^2\le\tau_r^2$. Since $X\ge X_*$, Proposition 7 gives
$\|\widehat{Q^H}\|_{L^2(-\infty,2S_X)}\le5e^{M/50}\tau_r\le20e^{-0.975M}$, and by Proposition 8 and Lemma 10(b)
$\|\hat Q\|_{L^2(-\infty,S_X)}\le80\varkappa e^{M/400}(20e^{-0.975M}+e^{-8M})\le e^{-0.96M}$ for large $M$. For $Q=F$ we apply Proposition 7 directly, with $\tau=e^{-M+M/400}$; its hypotheses hold by Lemma 9 and because $|F|\le|f|$, $F=0$ on $[0,\infty)$. The last claim
follows from $\theta_{X_*}f=F+\sum_{i\le I}P_i$, (6.b), and $\#\mathcal I+1\le6J+1\le7c_0M$. ∎

## 7. The inner part, and the end of the proof of Theorem 1

Let $f_{\rm in}=(1-\theta_{X_*})f$. It vanishes on $(-\infty,-X_*)$, and by (1.1) and Proposition 12
$$\int_{\mathbb R_-\setminus\Sigma}|\hat f_{\rm in}|^2\le(e^{-M}+e^{-0.95M})^2\le e^{-2m},\qquad m:=0.94M .\tag{7.1}$$
*Constants and the function $w$.* Let $\sigma=\frac1{2\pi}\arctan\frac16=0.0262\ldots$, $\eta=\frac b{\pi\sigma}$ (so $12b<\eta<12.2b$), $\epsilon=\frac1{250}$,
$$X'=\frac{\epsilon M}{2\pi\eta},\qquad l=\frac1\eta\Bigl(\frac{\epsilon M}\pi\Bigr)^{1/2},\qquad w(x)=\int_{-X'}^{X'}\frac1le^{-\pi(x-t)^2/l^2}dt .$$
So $2\pi X'\eta=\pi l^2\eta^2=\epsilon M$, $\frac{\pi X'^2}{l^2}=\frac{\epsilon M}4$, $0\le w\le1$, and since $\int_{|t|\ge R}\frac1le^{-\pi t^2/l^2}dt\le e^{-\pi R^2/l^2}$,
$$w\ge1-e^{-\epsilon M/16}\ \text{ on }|x|\le\tfrac12X',\qquad w\le e^{-\epsilon M/4}\ \text{ on }|x|\ge2X' .\tag{7.2}$$
As $X'=\frac{\epsilon\sigma M}{2b}$, we have $5\cdot10^{-5}\frac Mb<X'<6\cdot10^{-5}\frac Mb$. The Fourier transform of $w$ is the entire function
$\hat w(\zeta)=e^{-\pi l^2\zeta^2}\int_{-X'}^{X'}e^{-2\pi ix\zeta}dx$, and
$$|\hat w(t-i\eta')|,\,|\hat w(t+i\eta')|\le2X'e^{2\pi X'\eta'+\pi l^2\eta'^2}e^{-\pi l^2t^2}\quad(\eta'\ge0),\qquad|\hat w(t)|\le\frac{e^{-\pi l^2t^2}}{\pi|t|}\quad(t\ne0).\tag{7.3}$$

*The inner part.* Let $p(x)=e^{-2\pi\eta x}f_{\rm in}(x)$. Then $\hat p(\xi)=\hat f_{\rm in}(\xi-i\eta)$, $\|p\|\le e^{2\pi\eta X_*}$, and $2\pi\eta X_*=\frac{2bX_*}\sigma=C\varkappa ab\le\epsilon M$ by (1.2), if $c_0$ is small. We apply Lemma 1 to
$g=f_{\rm in}$ with $A=X_*$, $h=0$, $q=(\mathbf 1_{\mathcal G}+e^{-2m}\mathbf 1_{\mathbb R\setminus\mathcal G})|\hat f_{\rm in}|^2$, $D=m\mathbf 1_{\mathbb R\setminus\mathcal G}$, where $\mathcal G=\mathbb R_-\setminus\Sigma$; so $\int q\le2e^{-2m}$. For $\xi\le6\eta$
$$P_\eta\mathbf 1_{\mathbb R_-}(\xi)=\tfrac12-\tfrac1\pi\arctan\tfrac\xi\eta\ge\tfrac1\pi\arctan\tfrac16=2\sigma,\qquad P_\eta\mathbf 1_\Sigma(\xi)\le\frac b{\pi\eta}=\sigma ;$$
so $P_\eta D(\xi)\le(1-\sigma)m$, and by (4.1) $\|\hat p\|_{L^2(-\infty,6\eta)}\le e^{2\pi\eta X_*}\bigl(2e^{-2m}e^{2m(1-\sigma)}\bigr)^{1/2}\le2e^{\epsilon M-\sigma m}$. The Fourier transform of $w(x)e^{2\pi\eta x}$ is $\hat w(\cdot+i\eta)$. Hence
$(wf_{\rm in})^\wedge(\xi)=\int\hat p(\xi')\hat w(\xi-\xi'+i\eta)d\xi'$. If $|\xi|\le3\eta$ and $\xi'>6\eta$, then $|\xi-\xi'|\ge3\eta$. So by Young's inequality and (7.3) with $\eta'=\eta$
$$\|(wf_{\rm in})^\wedge\|_{L^2(-3\eta,3\eta)}\le\frac{2X'}le^{2\epsilon M}\Bigl(2e^{\epsilon M-\sigma m}+e^{\epsilon M}e^{-9\pi l^2\eta^2}\Bigr)\le\sqrt M\bigl(2e^{(3\epsilon-0.0246)M}+e^{-6\epsilon M}\bigr)\le e^{-M/100}$$
for large $M$, because $\frac{2X'}l=(\frac{\epsilon M}\pi)^{1/2}$, $\sigma m\ge0.0246M$ and $3\epsilon=0.012$.

*The outer part.* Let $i^*$ be the smallest $i\in\{0,\dots,I+1\}$ with $X_i\ge4X'$, if there is one. Then $\theta_{X_*}f=\theta_{X_{i^*}}f+\sum_{i<i^*}P_i$, and $\theta_{X_{i^*}}f$ vanishes for $x\ge-2X'$; so $\|w\,\theta_{X_{i^*}}f\|\le e^{-\epsilon M/4}$ by (7.2).
If there is no such $i$, then $\theta_{X_*}f=F+\sum_{i\le I}P_i$. In both cases the $P_i$ with $i\notin\mathcal I$ have together the norm at most $e^{-M}$, by (6.b). It remains to estimate $wQ$ for $(Q,X)$ as in Proposition 12 with $X<4X'$. For these
$S_X\ge\frac{400\varkappa M}{4X'}=\frac{200\pi\varkappa}\epsilon\eta\ge10^4\eta$. Let $Q_1$ be the part of $Q$ with frequencies $\le S_X$ and $Q_2=Q-Q_1$. By (6.1), $\|wQ_1\|\le e^{-0.96M}$. If $|\xi|\le3\eta$, then $(wQ_2)^\wedge(\xi)$ involves only $\hat w(t)$ with
$|t|\ge S_X-3\eta\ge t_0:=5000\eta$; so by (7.3) $\|(wQ_2)^\wedge\|_{L^2(-3\eta,3\eta)}\le\int_{|t|\ge t_0}\frac{e^{-\pi l^2t^2}}{\pi|t|}dt\le\frac1{\pi lt_0}e^{-\pi l^2t_0^2}\le e^{-M}$, because $\pi l^2t_0^2=2.5\cdot10^7\pi l^2\eta^2=10^5M$.

*Conclusion.* There are at most $6J+1\le7c_0M$ functions $Q$. Since $3\eta\ge b$,
$$\|(wf)^\wedge\|_{L^2(-b,b)}\le e^{-M/100}+e^{-M/1000}+e^{-M}+7c_0M(e^{-0.96M}+e^{-M})\le e^{-M/2000}$$
for large $M$. With $c_1=10^{-5}$ this is (1.3), and the claims about $w$ follow from (7.2), because $\frac12X'\ge c_1\frac Mb$ and $2X'\le\frac Mb$. As noted at the beginning of Section 6, $M$ is as large as we need if $c_0$ is
small. This proves Theorem 1. ∎

## 8. Proofs of Theorem 2 and Corollary 3

**Lemma 13.** *Let $f\in L^2(\mathbb R)$, $\|f\|\le1$, and suppose that (1.3) holds for a sequence $M_k\to\infty$ and numbers $b_k$ with $b_k\to\infty$, $M_k/b_k\to\infty$, with functions $w_k$ as in Theorem 1. Then $f=0$.*
*Proof.* $0\le w_k\le1$ and $w_k\to1$ pointwise, because $c_1M_k/b_k\to\infty$. So $w_kf\to f$ in $L^2$, and $(w_kf)^\wedge\to\hat f$ in $L^2$. For every $R$, $\int_{-R}^R|\hat f|^2=\lim_k\int_{-R}^R|(w_kf)^\wedge|^2=0$. ∎

*Majorants.* Let $\Phi$ be decreasing and let it majorize $|f|$ in distribution on $\mathbb R_-$. The decreasing rearrangement $f^*$ of $f|_{\mathbb R_-}$ satisfies $f^*\le\Phi$ almost everywhere on $(0,\infty)$. For $a>0$ there is
$E\subset\mathbb R_-$ with $|E|\le a$ and $\int_{\mathbb R_-\setminus E}|f|^2=\int_a^\infty(f^*)^2\le\int_a^\infty\Phi^2$ (a set of measure $a$ between $\{|f|>f^*(a)\}$ and $\{|f|\ge f^*(a)\}$, or $E=\{f\ne0\}$ if $f^*(a)=0$).

**Proof of Theorem 2.** We may assume $\|f\|=1$ (this changes the constants in $\Phi=O(\cdot)$, $\Psi=O(\cdot)$ and replaces $M_k$ by $M_k-O(1)$, $K$ by $2K$ and $\kappa$ by a slightly larger number, still below $\delta$). We pass to a subsequence for
which the same one of the conditions (i)-(iv) holds for all $k$. By the symmetry $f\mapsto\overline{\hat f}$, which exchanges (i) with (ii), (iii) with (iv), and $p$ with $q$, it is enough to consider (i) and (iii). We omit the index $k$. For
$a\ge(2M/\varepsilon)^{1/p}$ and large $M$, $\int_a^\infty\Phi^2\le C\int_a^\infty e^{-2\varepsilon t^p}dt\le e^{-2M}$, because $2\varepsilon t^p\ge4M+2\varepsilon pa^{p-1}(t-a)$ for $t\ge a$. The same holds for $\Psi$ and $q$. Let
$a=K'M^{1/p}$, $b=K'M^{1/q}$ with a large constant $K'\ge K$. By the remark on majorants there are $E,\Sigma\subset\mathbb R_-$ with $|E|\le a$, $|\Sigma|\le b$ and (1.1).

*Case (i).* We take $E=E_k$. Let $M$ be so large that $a\ge1$. Every interval $[-2^{j+1}a,-2^ja)$, $j\ge0$, in which $E$ has positive measure meets one of the at most $M^\kappa$ intervals $[-2^{i+1},-2^i)$ in which $E$ has positive measure, and each of the
latter meets at most two of the former. So (T1) holds with $J=1+2M^\kappa$.
*Case (iii).* We take $\Sigma=\Sigma_k$. Then (T2) holds with $N=\lfloor e^{M^\kappa}\rfloor$ and $J=C'M^\kappa$, because $J_E(a,T)\le2+\log_2^+\frac Ta\le C'M^\kappa$ for $T=C_0NM\log(2+M)/b$ and large $M$.

In both cases $J\le C'M^\kappa$ with $C'$ independent of $k$. Since $\kappa<\delta<1$,
$$\frac{J\log(2+M)}M\to0,\qquad\frac{J\,ab\log^2(2+M)}M\le C'K'^2M^{\kappa+\frac1p+\frac1q-1}\log^2(2+M)=C'K'^2M^{\kappa-\delta}\log^2(2+M)\to0 .$$
So (1.2) holds for large $k$, and Theorem 1 gives (1.3). Here $b\to\infty$, and $M/b\to\infty$ because $q>1$. By Lemma 13, $f=0$. ∎

*The example after Theorem 2.* Let $\int_{-\infty}^{-R}|f|^2\le C\exp(-(\log R)^A)$ for large $R$, $A>\frac1\delta$. Choose $\kappa'<\kappa$ in $(\frac1A,\delta)$ and $T=\exp(M^{\kappa'})$. Then $\int_{-\infty}^{-T}|f|^2\le C\exp(-M^{\kappa'A})\le\frac12e^{-2M}$ for
large $M$. Take $E$ with $|E|\le KM^{1/p}$ and $\int_{\mathbb R_-\setminus E}|f|^2\le\frac12e^{-2M}$. The set $E\cap(-T,0)$ has the properties required in (i): it meets at most $1+\log_2T\le M^\kappa$ of the intervals $[-2^{i+1},-2^i)$.

**Proof of Corollary 3.** Let $\|f\|=1$; we may assume $\kappa\le1$. Let $C\ge1$, and suppose that $e^{Cab\log^3(ab)}(\alpha_f(a)+\beta_f(b))\to0$ along a sequence of pairs with $a,b\to\infty$. Let $M=\frac C2ab\log^3(ab)$. For
large $a,b$ in the sequence there are $E_1,\Sigma\subset\mathbb R_-$ with $|E_1|\le a$, $|\Sigma|\le b$ and $\int_{\mathbb R_-\setminus E_1}|f|^2\le\frac12e^{-2M}$, $\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2\le e^{-2M}$ (the infimum in the definition of
$\alpha_f$ is attained, as we saw). Let $T=\max(a,(3M)^{1/\kappa})$ and $E=E_1\cap(-T,0)$. The hypothesis on the tail gives $\int_{-\infty}^{-T}|f|^2\le C'e^{-3M}\le\frac12e^{-2M}$ for large $M$. So (1.1) holds, and (T1) holds with
$J=2+\log_2(T/a)$. As $a,b\to\infty$ with $C$ fixed, $\log(3M)\le2\log(ab)$ and $\log(2+M)\le2\log(ab)$ for large $a,b$; so $J\le2+\frac1{\kappa\log2}\log(3M)\le\frac4\kappa\log(ab)$, and
$$J\,ab\log^2(2+M)\le\frac{16}\kappa ab\log^3(ab)=\frac{32}{\kappa C}M\le c_0M\qquad\text{if }C\ge\frac{32}{c_0\kappa} ,$$
while $J\log(2+M)/M\to0$. So Theorem 1 applies. Since $b\to\infty$ and $M/b\ge\frac C2a\to\infty$, Lemma 13 gives $f=0$, a contradiction. The case of a tail condition for $\hat f$ follows by symmetry. ∎

**Remark 14 (two refinements).** (a) In Lemma 10(b) the numbers $a_k'$ enter only through $\sum_k(a_k'BM)^{1/2}$. So Theorem 1 remains true if the second condition in (1.2) is replaced by
$b\,\bigl(\sum_{i\ge0}|E\cap[-2^{i+1}a,-2^ia)|^{1/2}\bigr)^2\log^2(2+M)\le c_0M$ together with $ab\log^2(2+M)\le c_0M$ (in case (T2) the sum is over $2^ia\le4T$). By the Cauchy-Schwarz inequality this is weaker than (1.2). So many scales are harmful only if
the measure of $E$ is spread evenly over them.
(b) If $f\ne0$ and if for all large $a$ the infimum $\alpha_f(a)$ is attained by a set that occupies at most $m$ dyadic scales, $m$ fixed (for example, a set that lies within distance $ma$ of $m$ points, which may depend on $a$), then
$\liminf_{a,b\to\infty}e^{Cab\log^2(ab)}(\alpha_f(a)+\beta_f(b))>0$ with $C=C(m)$; the proof is that of Corollary 3 with $J\le C(m)$ and $M=\frac C2ab\log^2(ab)$.

## 9. What this means for the question of the sheet, and what stays open

* **Question (c)** ("weakest form") has the answer yes if one of the two exceptional sets has few dyadic scales or few pieces, for one sequence of levels $M_k\to\infty$ (Theorem 2). Equivalently, a counterexample $f\ne0$ to (c) with
exponents $p,q$ must have the following property for every $\kappa<1-\frac1p-\frac1q$, every $K$ and all large $M$: every set $E\subset\mathbb R_-$ with $|E|\le KM^{1/p}$ and $\int_{\mathbb R_-\setminus E}|f|^2\le e^{-2M}$ occupies more than $M^\kappa$
dyadic scales and is not a union of $e^{M^\kappa}$ intervals, and the same is true for $\hat f$ (with $M^{1/q}$). So both functions must have very many small pieces that escape to $-\infty$ through very many scales, and neither of the two left tails is
$O(\exp(-(\log R)^A))$ for any $A>1/(1-\frac1p-\frac1q)$. For (c) this contains and extends the earlier localized results (sheet, items (iii)), in which the exceptional sets stay within $Kt$ of finitely many fixed points; here the points may move, and
their number may grow.
* **Question (a)** holds up to $\log^3(ab)$ in the exponent if the left tail of $f$ or of $\hat f$ is $O(\exp(-R^\kappa))$ for some $\kappa>0$ (Corollary 3).
* **Question (b)** is not touched (our theorem loses powers of $\log M$).
* **Open:** (a), (b), (c) in general. The following statement, for every $\delta\in(0,1)$, would settle (c): *(S) there is $M(\delta)$ such that (1.1), $\|f\|\le1$, $M\ge M(\delta)$, $|E||\Sigma|\le M^{1-\delta}$ imply (1.3).* By Theorem 1 it is proved
if $E$ or $\Sigma$ occupies at most $M^{\delta}/\log^3M$ dyadic scales, or is a union of at most $\exp(M^{\delta}/\log^3M)$ intervals. What is missing is the case of more scales and more pieces, for both sets.

*Why the method stops there.* In the bookkeeping of Section 6 the influence of $\Sigma$ is paid only once for all columns, and so is the influence of $E$ in the N134 step (if $\beta_k$ is distributed over the columns). But every occupied column needs its own exceptional
set $\Xi$ of measure $B\ge b$, and Lemma 4 costs $a_k'B/\beta_k$ for each column. This gives the total $(JabM)^{1/2}$ up to logarithms, which must be a small multiple of $M$. So Theorem 1 gives the lower bound $|E||\Sigma|\ge c\,M/(J\log^2M)$ for
"hidden" functions.

*Heuristics about the general case* [heuristic, not used anywhere]. (H1) For a comb with cells $X_0\times Y_0$ and amplitudes at the points $(-mX_0,-kY_0)$ that decrease very slowly in $\max(m,k)$, an outer-function computation at each tooth gives
$|E||\Sigma|\approx cM^2/(X_0Y_0)$, whatever the rate of decrease is; so a slow decay through many scales does not make combs cheaper, and the best examples that I know have $|E||\Sigma|\approx cM$. (H2) On the other hand, the necessary conditions that I can prove for one
box (column $i$, row $j$) of the phase plane allow the level $\log|\cdot|$ to rise by $u$ as soon as $M^2a_ib_j\ge cu^3$. A chain of $n\approx M/u$ such boxes at different scales would need only $|E||\Sigma|\approx M/n$; this is the order of magnitude at which
Theorem 1 stops. I could neither exclude such chains nor construct one. So (S) is not merely a technical matter, and its failure for some $\delta$ is conceivable.

## 10. Literature

*Read:* the sheet N130 with items (i)-(iv); `targets/one-sided-distribution/NOTE.md`, `targets/distributional-uncertainty-3/NOTE.md`, `targets/distributional-uncertainty-4/NOTE.md`, `SKETCH.md`; `targets/semi-one-sided-7/constructor_A.md` (own report);
Nazarov's 1993 paper in the author's file: Section 2.1-2.5 (periodization; Theorem 2.4; the one-sided theorem on sets of finite measure, Section 2.5).
*Searches (29 December 2026, web):* quantitative one-sided Amrein-Berthier theorem; one-sided decay in distribution; functions small on a half-line outside a set of finite measure together with their Fourier transform; Toeplitz kernels
and one-sided uncertainty. Nothing that contains Theorem 1, Theorem 2 or Corollary 3 was found. Nearest: B. Malman, arXiv:2310.20188 (one-sided decay forces clumps of the spectrum; another conclusion); A. Kulikov, F. Nazarov, M. Sodin, arXiv:2306.14013 (quote only the
qualitative one-sided theorem); N. Makarov, A. Poltoratski (2005) (Toeplitz kernels; no sets of finite measure). *Verdict:* Theorem 1, Theorem 2, Corollary 3: NEW AS FAR AS WE CAN TELL.

*Credit for the method.* Periodization with a random scale and the removal of frequencies at a cost per term: Nazarov (1993), via N134. Jensen's inequality in a half-plane (Lemma 1) and the last step (a function with a left tail condition) are
classical and were used in items (i), (ii) of the sheet. The idea to pass to lower lines and to replace the exponent $D$ by $(P_yD-u)_+$ is from the N134 report. New here, as far as we can tell: the order of the reductions (whole columns from the far end, so that no
gaps and no information on the inner part are needed), the use of the semi-one-sided theorem as a statement "small at most points of a half-line implies small at all points" for each column, the cone contour, whose exceptional set depends only on one height (this
makes the bookkeeping of Lemma 10 very short), and Proposition 7.

## 11. Numerical checks (evidence only, not used)

`code_A/check_tools.py`: Lemma 2 (bounds for $\Omega$ and for $\hat h$ at complex points, $M=1,\dots,2000$), Lemma 3(a) at random points, the numerical constants of Sections 5-7, a simulation of the bookkeeping of Lemma 10 on a grid, and (7.2), (7.3): all inequalities
hold. `code_A/greedy.py`, `greedy2.py`: a small exploratory experiment on $\mathbb Z_N$ ($N\le512$, $M\le16$; greedy choice of $E$ and $\Sigma$ that keeps a Gaussian near the corner hidden): the sets found lie mostly near the corner and need $|E||\Sigma|\approx0.1M$ to
$0.2M$; no advantage of many scales was seen, but these sizes are too small to be conclusive.

## 12. The steps an auditor should attack hardest

1. Proposition 5: the shift of the contour (where $\hat g$ is analytic, and the growth $e^{4\pi X\eta}$); the claim that one height $y_0$ controls $P_\eta D$ at all points of the cone (Lemma 3); the $L^2$ average over $\xi$, in which the shape of the
contour must not depend on $\xi$; the part $|s|>R_X$; the unknown half-line $\xi\ge-\frac14S_X$.
2. Lemma 4: Corollary B of the N134 report is applied with a free parameter $\beta$; the factor $\delta^{-C_A\beta/2}\le e^{C_A\beta M}$; only points to the left of $-s$ are used.
3. Lemma 10 and Proposition 11: the lines $-iH_k$ and the half-lines $(-\infty,-\frac14S_X)$, $(-\infty,-\frac13S_X)$, $(-\infty,-\frac12S_X)$; the leak of the unknown half-line when one passes from $H_{k-1}$ to $H_k$; the gain $\frac13\gamma u_kB$ of the integral of $D$;
the condition $\tau_{k-1}\ge e^{4\pi X_{(k)}H_{k-1}-M}$; the order in which $\varepsilon_1$ and $c_0$ are chosen.
4. (6.a) in case (T2), and (6.b).
5. Proposition 7: a function that is small off $E'$ and has no frequencies below $-S_X$ is small at all frequencies up to $+2S_X$, for $X\ge2.4\cdot10^7\varkappa a$; it is applied to $P^H$, and Proposition 8 returns to the real axis.
6. Lemma 9 in case (T2): the far part is not small, only its negative frequencies are.
7. Section 7: the choice of $\eta,X',l$; the harmonic measure of $\mathbb R_-$ from $\xi-i\eta$ for all $\xi\le6\eta$; the use of positive frequencies up to $S_X$ in the outer part.
8. Theorem 2: $\kappa<\delta$, and $M/b\to\infty$ in Lemma 13.

## 13. Proposed sheet text (LaTeX)

```latex
\item[(v)] \emph{Both conditions in distribution; exceptional sets with few scales or few pieces} (29~December 2026). For measurable $E\subset\R_-$, $a>0$, $0<T\le\infty$ let $J_E(a,T)$ be one plus
the number of the integers $i\ge0$ with $2^ia\le T$ for which $E$ has positive measure in $[-2^{i+1}a,-2^ia)$.

\textbf{Theorem.} \emph{There are absolute constants $c_0,c_1\in(0,1)$, $C_0\ge1$ such that the following holds. Let $M\ge1$, $a,b>0$, $\|f\|_2\le1$, $E,\Sigma\subset\R_-$, $|E|\le a$, $|\Sigma|\le b$,
$\int_{\R_-\setminus E}|f|^2\le e^{-2M}$, $\int_{\R_-\setminus\Sigma}|\hat f|^2\le e^{-2M}$. Let $J\ge J_E(a,\infty)$; or let $\Sigma$ be contained in a union of $N$ intervals of total length at most $b$ and
$J\ge J_E(a,C_0NMb^{-1}\log(2+M))$. If $J\log(2+M)\le c_0M$ and $J\,ab\log^2(2+M)\le c_0M$, then $\int_{-b}^b|(wf)^\wedge|^2\le e^{-2c_1M}$ for a function $0\le w\le1$ that depends only on $M,b$ and satisfies
$w\ge1-e^{-c_1M}$ for $|x|\le c_1M/b$ and $w\le e^{-c_1M}$ for $|x|\ge M/b$.} The same holds with $f$ and $\hat f$ exchanged.

\emph{Consequences.} (1) Question (c) has the answer yes if, for a sequence $M\to\infty$, the exceptional set of $f$ or the exceptional set of $\hat f$ at the level $e^{-M}$ can be chosen such that it meets at most
$M^\kappa$ of the intervals $[-2^{i+1},-2^i)$, or such that it is a union of at most $e^{M^\kappa}$ intervals, with some $\kappa<1-\frac1p-\frac1q$. It is enough, for example, that
$\int_{-\infty}^{-R}|f|^2=O(\exp(-(\log R)^A))$ or $\int_{-\infty}^{-R}|\hat f|^2=O(\exp(-(\log R)^A))$ for some $A>1/(1-\frac1p-\frac1q)$. (2) If $f\not\equiv0$ and one of these tails is $O(\exp(-R^\kappa))$, $\kappa>0$,
then $\varliminf_{a,b\to\infty}e^{Cab\log^3(ab)}(\alpha_f(a)+\beta_f(b))>0$ with $C=C(\kappa)$. So a counterexample to (c) must have exceptional sets, for both functions, with very many pieces that escape to
$-\infty$ through very many dyadic scales.

\emph{Proof in brief.} Let $X_i=2^iX_*$, $X_*\approx a\log M$, and let $P_i=\chi_if$ be a smooth dyadic decomposition of $f$ on $x<-X_*$. We remove the $P_i$ one after the other, beginning with the largest $i$. When the
outer pieces have been removed, the rest $g_i$ lives on $x\ge-2X_i$; so $\hat g_i$ is analytic in the lower half-plane and grows there at most like $e^{4\pi X_i\eta}$ at the depth $\eta$. Suppose that on some line below the real axis
$|\hat g_i|^2\le qe^{2D}$ on a left half-line $\xi\le-cMX_i^{-1}\log M$, with $q,D\ge0$ in $L^1$; at the beginning $D=M\mathbf 1_\Sigma$. We write $\hat P_i=\hat g_i*\hat\chi_i$ and shift the contour to the graph
$\eta=\frac u{X_i}+\gamma|\xi'-\xi|$, $\gamma\approx1/\log M$. By Jensen's inequality this gives a good bound for $\hat P_i(\xi)$, with a loss $e^{Cu}$, if the Poisson extensions $P_\eta D$ are at most $X_i\eta$ on this graph, and this is true as soon as
$P_{u/(\gamma X_i)}D(\xi)\le c\gamma u$, that is, for all $\xi$ outside a set of measure $B$, if $u=u_i$ is chosen suitably. So $\hat P_i$ is small at most points of a left half-line, while $P_i$ is small outside of $E$ on the whole
line. By the theorem on the semi-one-sided problem (N134), applied with a free parameter $\beta_i$, $\hat P_i$ is small on the whole half-line; the additional loss is $C(\log\log M+\beta_iM+|E\cap\operatorname{supp}\chi_i|B/\beta_i)$. Pieces with
$|E\cap\operatorname{supp}\chi_i|=0$ cost nothing. Now we subtract $P_i$, pass to the line that is lower by $y=u_i/(\gamma X_i)$, and replace $D$ by $(P_yD-u_i)_+$. By the choice of $u_i$ the integral of $D$ decreases by at least $c\gamma u_iB$ if $u_i>1$; hence
$\sum u_i\le CJ+CMb(\log M)/B$. With $B\approx b\log^2M$ and $\beta_i=(|E\cap\operatorname{supp}\chi_i|B/M)^{1/2}$ the total loss is a small multiple of $M$. A function that is small outside of a set of density $\ll1/\log M$ and has no
frequencies below $-S$ has no frequencies in $[-S,2S]$ either; so $\sum P_i$ has practically no negative frequencies. The remaining part $f_{\rm in}$ of $f$ lives on $x\ge-X_*$, and $\hat f_{\rm in}$ is small on $\R_-\setminus\Sigma$; the
harmonic measure of $\R_-$ at the depth $\eta\approx12b$ shows that $\hat f_{\rm in}(\xi-i\eta)$ is exponentially small for $\xi\le6\eta$, and this gives the claim, since $\eta X_*\ll M$. If $\Sigma$ consists of few intervals, the part of $f$
beyond $T\approx NMb^{-1}\log M$ is treated in one step in the same way.

\emph{Novelty and credit.} New as far as we can tell (searches up to 29~December 2026). The proof uses the answer to N134; the periodization behind it is due to Nazarov \cite{N93}.

\noindent\emph{Still open:} (a)--(c) in general; what is missing for (c) is the case in which both exceptional sets have more than $M^\kappa$ dyadic scales and more than $e^{M^\kappa}$ pieces.
```

Bibliography entry needed: none new.

## Appendix. History of the attack (not part of the proof)

Ideas tested between 16:15 and 18:25 PT on 29 December, and what became of them. (Times in the original log were estimates.)

* *One cut.* Compare the growth rates of far and near positions below the real axis. A single cut at |x| ~ X makes the inner part small only for |xi| >= CM/X, and X*(CM/X) = CM is critical; so one cut does not suffice, and a real gap of E is needed. Replaced by whole columns.
* *Quantitative form of Nazarov's Section 2.5* (multiply f^ by a one-sided periodic outer function that is small on E modulo the period): works for ab << 1; for larger ab the losses multiply.
* *Sum rule over the position of the corner* (telescoping determinants, as in Lemma 2.2(d) of `paper/semi-one-sided-extremal`): it bounds the number of hidden states, but one hidden state may be smeared over the whole box near the corner, and this is not excluded.
* *Growth comparison with inner information* (the method of N134, Lemma 2 there): for a continuum of positions there is no analogue of the operators that kill the outer blocks exactly, and without them the losses accumulate. The smooth cut-offs together with the cone contour
  (Proposition 5) avoid this comparison completely.
* *Box by box* (columns and rows, Nazarov's two-sided theorem for each box): gives the same kind of result (loss (n M^2 ab)^{1/3} for n boxes on a monotone path in the phase plane) and needs tail bounds for both functions, but not N134.
* *Slowly decreasing combs*: each tooth of E of mass mu = M*(width) supports a level L at frequencies up to Y with L^2 = 8 pi mu Y; raising the level by dL at the frequency scale Y costs 2L dL/(8 pi Y). Summing over all teeth gives |E||Sigma| ~ M^2/(X_0 Y_0) for every rate of decrease.
* *Not proved, although it was used in the notes for orientation:* that only O(M) dyadic scales can matter. This is not needed above.
* *First version of the theorem (18:46 PT):* every column was treated on the real axis; the loss per column was (log M * M^2 a_i' b)^{1/3}, and the condition was J^2 ab log M <= c M. Passing to lower lines as in N134 improved J^2 to J (18:55 PT).
