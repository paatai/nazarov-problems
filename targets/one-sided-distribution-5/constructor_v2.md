Curated by Paata Ivanisvili

*(Version 2, 30 December 2026: `constructor.md`, md5 49da902e8e3bb47773749b08714eca10, with the corrections of the hostile audit (audit_hostile_1.md, I1-I6). The audited version is kept unchanged. State of the checks: `AUDIT.md`.)*

# N130: critical dense chains with separated pieces do not exist

Problem: N130 (`problems/N130-one-sided-uncertainty-principle-for-decay-in-dis/problem.tex`), folder `targets/one-sided-distribution-5/`. Third constructor, 30 December 2026.

**Status: Theorem A (removal of separated far pieces) PROVED, complete proof in Sections 2-7, not audited. Theorem B (uniqueness) PROVED from Theorem A and Theorem 1 of `targets/one-sided-distribution-3` (audited there: valid).**
**Not claimed:** questions (a), (b), (c) of the sheet for arbitrary exceptional sets. What is missing is described in Section 9.

## 1. Claims

f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0), ||.|| = norm of L^2(R), |S| = Lebesgue measure.

**Hypothesis H(M, lambda, R)** for f in L^2(R) and measurable E, Sigma in R_-:
* ||f|| <= 1, int_{R_- \ E} |f|^2 dx <= e^{-2M}, int_{R_- \ Sigma} |f^|^2 dxi <= e^{-2M};
* E cap (-infinity,-R/64) is covered by disjoint intervals J_n in R_- (n in a countable set) with |J_n| <= delta M/|x| for all x in J_n, and any two of them have a distance >= lambda;
* Sigma cap (-infinity,-R/64) is covered by intervals J'_n with the same two properties.

Nothing is assumed about the number of the intervals, about |E| and |Sigma| (they may be infinite), about a lattice or any other relation between the J_n and the J'_n, or about E and Sigma in (-R/64,0).

Let alpha be a fixed smooth function, 0 <= alpha <= 1, alpha = 1 on (-infinity,-2], alpha = 0 on [-1,infinity) (Section 2). alpha(D/R) is the Fourier multiplier with the symbol alpha(xi/R).

> **Theorem A.** There are absolute constants delta > 0, C_1 and M_0 with the following property. Let M >= M_0, 0 < lambda <= 1, R >= C_1 M^2/lambda, and let H(M,lambda,R) hold. Then F := (1 - alpha(D/R)) [(1 - alpha(x/R)) f] satisfies ||F|| <= 1,
>
>   int_{R_- \ E_0} |F|^2 dx <= e^{-M/20},   int_{R_- \ Sigma_0} |F^|^2 dxi <= e^{-M/20},   E_0 = E cap (-2R,0), Sigma_0 = Sigma cap (-2R,0),   (1.1)
>
>   ||f - F|| <= 2 ||f 1_{(-infinity,-R)}|| + ||f^ 1_{(-infinity,-R)}||.   (1.2)

So all pieces of E and Sigma beyond 2R can be deleted. The level drops from M to M/40 *once*, for any number of dyadic scales. The gaps may be lambda_1 (for E) and lambda_2 (for Sigma): Theorem A holds with lambda = min(lambda_1,lambda_2,1). By dilation there is also a version with lambda = (lambda_1 lambda_2)^{1/2} <= 1, if the lengths satisfy |J_n| |x| <= delta M lambda_1/lambda_2 and |J'_n| |xi| <= delta M lambda_2/lambda_1, for x < -(lambda_1/lambda_2)^{1/2} R/64 and xi < -(lambda_2/lambda_1)^{1/2} R/64.

> **Theorem B.** Let f in L^2(R), ||f|| <= 1, kappa >= 1, and suppose that for a sequence M_j -> infinity there are E_j, Sigma_j, lambda_j, R_j such that H(M_j,lambda_j,R_j) holds, C_1 M_j^2/lambda_j <= R_j <= M_j^kappa, and
>
>   (1 + |E_j cap (-2R_j,0)|) (1 + |Sigma_j cap (-2R_j,0)|) <= M_j / log^5 M_j.   (1.3)
>
> Then f = 0.

*What this says about the model problem.* The bound (1+A(M))(1+B(M)) >= c log^2 M of `one-sided-distribution-4B` can be sharp only if there are "critical dense chains": all dyadic columns and rows occupied, with masses about 1/m, critical number of pieces, and an amplification by a constant at every stage. Theorem B excludes them,
if the far pieces are short (<= delta M/|x|; in a critical chain they have the length about 1/(M|x|)) and if their mutual distances are at least M^{-C}. For such sets the bound is M/log^5 M, i.e. question (a) up to logarithms, although only the parts of E and Sigma in (-2R,0) are counted. Clusters whose convex hull is shorter than delta M/|x| may be replaced by their hull. So in every chain
that is left there is, at some scale beyond M^kappa, a piece longer than delta M/|x|, or a cluster with a longer hull whose gaps are smaller than M^{-C}.

*Example.* Let T, S in (-infinity,-1] have gaps >= 1, E = the part in R_- of the union of (t - q/|t|, t + q/|t|), t in T, and Sigma the same with S, q = M^{1/2}/log^4 M (lambda = 1/2, R = 2 C_1 M^2, kappa = 3; then |E cap (-2R,0)| <= C q log M, and (1.3) holds). Then |E cap (-X,0)| may be as large as c q log X, and nevertheless f = 0 if the hypothesis holds for a sequence M -> infinity.

*Idea.* Let chi, psi be windows and B(r,s) = <chi(x/r) f, psi(D/s) f>, the content of f near x = -r, xi = -s. Computed in x, B is a sum over the pieces J_n, and for fixed real r it is an *entire function of s*. Computed in xi, it is a sum over the J'_n, and for fixed real s it is an *entire function of r*. So B is analytic in both variables together, and the maximum principle
on the bidisc |r|,|s| <= R bounds the content inside by the content at the scale R. All error terms are absolute and add up over the scales; for R -> infinity the content tends to 0, because f is in L^2.

## 2. Conventions

$e(t)=e^{2\pi it}$. $C,c>0$ denote absolute constants that may change from line to line. For $\psi\in L^1$ let $\check\psi(u)=\int\psi(\xi)e(u\xi)\,d\xi=\hat\psi(-u)$; for bounded $\psi$ let $\psi(D/s)g=(\psi(\cdot/s)\hat g)^\vee$. "$M$ is large" means $M\ge M_0$ with an absolute constant $M_0$.

**Smooth functions.** Let $G^2_c$ be the set of all $\varphi\in C_c^\infty(\mathbb R)$ with $|\varphi^{(j)}|\le K^{j+1}(j!)^2$ for all $j\ge0$ and some $K$. This set is closed under products, and $1/\varphi$, $\sqrt\varphi$ are of the same class where $\varphi>0$; it contains nonnegative functions with any given support $[a,b]$ that are positive in $(a,b)$, and functions that are $1$ on
a given smaller interval. Integration by parts gives $|\hat\varphi(u)|\le Ce^{-c|u|^{1/2}}$ for real $u$, with $C,c$ depending on $\varphi$. We fix (all with values in $[0,1]$)

* $\theta\in G^2_c$, $\operatorname{supp}\theta=[-2,-\frac12]$, $\sum_{i\in\mathbb Z}\theta(2^{-i}x)^2=1$ for all $x<0$;
* $\alpha$ with $\alpha'\in G_c^2$, $\alpha=1$ on $(-\infty,-2]$, $\alpha=0$ on $[-1,\infty)$;
* $\zeta,\omega\in G^2_c$ with support in $[-4,-\frac14]$, $\zeta=1$ on $[-3,-\frac13]$, $\omega=1$ on $[-3,-\frac12]$;
* the finite set $\mathcal X=\{\theta^2,\ \theta^2\alpha,\ \theta^2\alpha(2\,\cdot),\ \zeta,\ (1-\alpha)\omega\}\subset G^2_c$; all these functions vanish outside of $[-4,-\frac14]$.

So there are absolute constants with $|\hat\chi(u)|\le C_3e^{-c_3|u|^{1/2}}$ ($\chi\in\mathcal X$) and $|(\alpha')^\vee(u)|\le C_3e^{-c_3|u|^{1/2}}$, $u\in\mathbb R$.

**Windows.** Let $Q=C_QM^2$ with a large absolute constant $C_Q$. $\mathcal W$ is the set of all measurable $\chi:\mathbb R\to\mathbb C$ with $|\chi|\le1$, $\chi=0$ outside of $[-4,-\frac14]$ and $|\hat\chi(u)|\le e^{-4M}u^{-2}$ for all real $|u|\ge Q$. If $C_Q$ is large enough, then
$$\chi\in\mathcal X,\ v\in\mathbb R,\ |v|\le Q/2\quad\Longrightarrow\quad\chi\cdot e(v\,\cdot)\in\mathcal W ,\tag{2.1}$$
because $|\hat\chi(u-v)|\le C_3e^{-c_3(|u|/2)^{1/2}}$ for $|u|\ge Q$. For $\chi\in\mathcal W$ the functions $\hat\chi,\check\chi$ are entire, and $|\hat\chi(z)|,|\check\chi(z)|\le4e^{8\pi|\operatorname{Im}z|}$, $z\in\mathbb C$.

**Constants.** $A=100e^{200}$, $\delta=\frac1{1200A}$. $C_1$ is chosen after $C_Q$, and $M_0$ after all other constants. In Sections 3-7 $H(M,\lambda,R)$ holds with $M\ge M_0$, $0<\lambda\le1$, $R\ge C_1M^2/\lambda$; in particular $R\lambda\ge Q$ and $R^2/6\ge R/6\cdot Q\ge Q$.

**Symmetry.** Let $f^\sharp=\overline{\hat f}$. Then $(f^\sharp)^\wedge=\overline f$, so $H(M,\lambda,R)$ holds for $(f^\sharp,\Sigma,E)$, with the intervals $J_n'$ and $J_n$ exchanged.

## 3. The form $B$ and its two diagonal parts

For $\chi,\psi\in\mathcal W$ and $r,s>0$ let
$$B(r,s)=B_{\chi,\psi}(r,s)=\int\chi(\tfrac xr)f(x)\int\overline{f(y)}\,s\check\psi(s(y-x))\,dy\,dx .$$
Since $\int\overline{f(y)}s\check\psi(s(y-x))dy=\int\psi(\frac\xi s)\overline{\hat f(\xi)}e(-x\xi)d\xi$, Parseval's formula gives
$$B(r,s)=\int\psi(\tfrac\xi s)\overline{\hat f(\xi)}\,(\chi(\tfrac\cdot r)f)^\wedge(\xi)\,d\xi=\int\psi(\tfrac\xi s)\overline{\hat f(\xi)}\int r\hat\chi(r(\xi-\eta))\hat f(\eta)\,d\eta\,d\xi,\tag{3.1}$$
$$|B(r,s)|\le\|f\mathbf 1_{[-4r,-r/4]}\|\,\|\hat f\mathbf 1_{[-4s,-s/4]}\| .\tag{3.2}$$
By (3.1) and $\hat\chi(u)=\check\chi(-u)$ we have $B^{f}_{\chi,\psi}(r,s)=B^{f^\sharp}_{\psi,\chi}(s,r)$.

**Lemma 1.** *Let $\varrho\ge R$ and $r,s\in[\varrho,4\varrho]$. Let*
$$g_r(s)=\sum_n\iint_{J_n\times J_n}\chi(\tfrac xr)f(x)\overline{f(y)}\,s\check\psi(s(y-x))\,dx\,dy,\qquad h_s(r)=\sum_n\iint_{J'_n\times J'_n}\psi(\tfrac\xi s)\overline{\hat f(\xi)}\hat f(\eta)\,r\hat\chi(r(\xi-\eta))\,d\eta\,d\xi .$$
*Then $|B(r,s)-g_r(s)|\le4e^{-M}$ and $|B(r,s)-h_s(r)|\le4e^{-M}$. For fixed real $r$ the function $g_r$ is entire, for fixed real $s$ the function $h_s$ is entire, and both are bounded by $e^{M/10}$ in the disc of radius $A\varrho$.*

*Proof.* By symmetry it is enough to consider $g_r$. The operator $g\mapsto\int\overline{g(y)}s\check\psi(s(y-x))dy$ has the norm $\le\sup|\psi|\le1$ in $L^2$; if its kernel is restricted to a subset of $\{|x-y|\ge d\}$, $sd\ge Q$, the norm is at most $\int_{|u|\ge sd}|\check\psi|\le2e^{-4M}$ (Schur's test). In $B$ we have $x\in[-4r,-\frac r4]\subset[-16\varrho,-\frac\varrho4]$.
Let $\mathcal A=(-32\varrho,-\frac\varrho{32})$; since $\varrho\ge R$, $E\cap\mathcal A\subset\bigcup J_n$. The difference $B-g_r(s)$ consists of the parts of the double integral with (i) $x\notin\bigcup J_n$: at most $e^{-M}$; (ii) $x\in\bigcup J_n$, $y\in\mathcal A\setminus\bigcup J_n$: at most $e^{-M}$; (iii) $x\in\bigcup J_n$, $y\notin\mathcal A$ and $y$ not in the interval $J_n$ of $x$:
then $|x-y|\ge\frac{7\varrho}{32}$, and $s\cdot\frac{7\varrho}{32}\ge\frac{R^2}6\ge Q$, so at most $2e^{-4M}$; (iv) $x\in J_n$, $y\in J_{n'}$, $n\ne n'$: $|x-y|\ge\lambda$, $s\lambda\ge R\lambda\ge Q$, at most $2e^{-4M}$. (Intervals $J_n$ that meet $[-16\varrho,-\frac\varrho4]$ have lengths $\le4\delta M/\varrho$ and are contained in $\mathcal A$.) This proves the first claim.
For $|s|\le A\varrho$ and $x,y\in J_n$ we have $|s\check\psi(s(y-x))|\le4A\varrho\,e^{8\pi A\varrho\cdot4\delta M/\varrho}$, and $\iint_{J_n^2}|f(x)f(y)|\le|J_n|\int_{J_n}|f|^2$. So the series converges absolutely and uniformly, $g_r$ is analytic, and $|g_r(s)|\le16A\delta M\,e^{32\pi A\delta M}\le e^{120A\delta M}=e^{M/10}$. ∎

## 4. Interpolation

**Lemma 2.** *Let $k\ge2$, $\varrho>0$, $t_i=\varrho\bigl(1+\frac{3(i-1)}{k-1}\bigr)\in[\varrho,4\varrho]$, $1\le i\le k$, and let $\ell_i$ be the polynomials of degree $k-1$ with $\ell_i(t_j)=\delta_{ij}$.*
(a) *For $|z|\le4\varrho$ we have $\sum_i|\ell_i(z)|\le16^k$, and for $|z|\le80\varrho$ we have $\sum_i|\ell_i(z)|\le160^k$.*
(b) *Let $L\in\{4,80\}$, let $g$ be entire and $|g|\le G$ in $|z|\le A\varrho$. Then $\bigl|g(z)-\sum_i\ell_i(z)g(t_i)\bigr|\le2\bigl(\frac{L+4}{A-4}\bigr)^kG$ for $|z|\le L\varrho$.*
(c) *Let $p(r,s)$ be a polynomial of degree at most $k-1$ in $r$ and in $s$, and $|p|\le\eta$ on $[2\varrho,4\varrho]^2$. Then $|p|\le16^{2k}\eta$ on $[0,4\varrho]^2$.*

*Proof.* (a) For $|z|\le L\varrho$ we have $|z-t_j|\le(L+4)\varrho$, and $\prod_{j\ne i}|t_i-t_j|=\bigl(\frac{3\varrho}{k-1}\bigr)^{k-1}(i-1)!\,(k-i)!\ge\bigl(\frac{3\varrho}{k-1}\bigr)^{k-1}\frac{(k-1)!}{2^{k-1}}\ge\bigl(\frac{3\varrho}{2e}\bigr)^{k-1}$. So $\sum_i|\ell_i(z)|\le k\bigl(\frac{2e(L+4)}3\bigr)^{k-1}$, that is $k(14.5)^{k-1}\le16^k$ for $L=4$ and
$k(152.3)^{k-1}\le160^k$ for $L=80$. (b) With $\Omega(z)=\prod(z-t_i)$ the difference is $\frac{\Omega(z)}{2\pi i}\oint_{|w|=A\varrho}\frac{g(w)\,dw}{\Omega(w)(w-z)}$, and $|\Omega(z)|\le((L+4)\varrho)^k$, $|\Omega(w)|\ge((A-4)\varrho)^k$, $\frac{A}{A-L}\le2$. (c) Interpolate in $r$ and in $s$ at the $k$ equidistant nodes
$2\varrho(1+\frac{i-1}{k-1})$ of $[2\varrho,4\varrho]$; as in (a), the sum of the moduli of the basis polynomials on $[0,4\varrho]$ is at most $k(4e)^{k-1}\le16^k$. ∎

## 5. The content is small at all scales

**Proposition 3.** *Let $\chi,\psi\in\mathcal W$, $\varrho_0\ge R$ and $r,s\in[\varrho_0,4\varrho_0]$. Then $|B_{\chi,\psi}(r,s)|\le e^{-M/8}$.*

*Proof.* Let $k=\lfloor M/100\rfloor$; then $16^{2k}\le e^{M/16}$. For $\varrho\ge R$ let $t_1,\dots,t_k\in[\varrho,4\varrho]$ be the nodes of Lemma 2 and
$$P_\varrho(r,s)=\sum_{i,j=1}^k\ell_j(r)\ell_i(s)B(t_j,t_i),$$
a polynomial of degree at most $k-1$ in each variable.

*Step 1 ($B\approx P_\varrho$ on $[\varrho,4\varrho]^2$).* Let $E_1=2(\frac8{A-4})^ke^{M/10}$. As $k\ge M/200$ and $\frac{A-4}8\ge e^{200}$, $E_1\le2e^{-0.9M}$. Let $r,s\in[\varrho,4\varrho]$. By Lemma 1 and Lemma 2(b), up to the errors in brackets,
$$B(r,s)=h_s(r)\,[4e^{-M}],\quad h_s(r)=\sum_j\ell_j(r)h_s(t_j)\,[E_1],\quad h_s(t_j)=B(t_j,s)=g_{t_j}(s)\,[8e^{-M}],$$
$$g_{t_j}(s)=\sum_i\ell_i(s)g_{t_j}(t_i)\,[E_1],\qquad g_{t_j}(t_i)=B(t_j,t_i)\,[4e^{-M}].$$
With Lemma 2(a) we obtain $|B(r,s)-P_\varrho(r,s)|\le16^{2k}(16e^{-M}+2E_1)\le20\,e^{M/16-0.9M}=:\eta$.

*Step 2 (telescoping).* Let $\varrho_i=2^i\varrho_0$. On $[2\varrho_i,4\varrho_i]^2=[\varrho_{i+1},2\varrho_{i+1}]^2$ both $P_{\varrho_i}$ and $P_{\varrho_{i+1}}$ approximate $B$. So $|P_{\varrho_i}-P_{\varrho_{i+1}}|\le2\eta$ there, and by Lemma 2(c) $|P_{\varrho_i}-P_{\varrho_{i+1}}|\le2\cdot16^{2k}\eta$ on $[0,4\varrho_i]^2$, which contains
$[\varrho_0,4\varrho_0]^2$. Hence for every $K\ge1$ and $r,s\in[\varrho_0,4\varrho_0]$
$$|B(r,s)|\le\eta+2K\,16^{2k}\eta+|P_{\varrho_K}(r,s)| .$$

*Step 3 (choice of $K$).* By (3.2), $|B|\le N_i:=\|f\mathbf 1_{(-16\varrho_i,-\varrho_i/4)}\|\,\|\hat f\mathbf 1_{(-16\varrho_i,-\varrho_i/4)}\|$ at the nodes of the scale $\varrho_i$, so $|P_{\varrho_i}|\le16^{2k}N_i$ on $[0,4\varrho_i]^2$. Every point of $\mathbb R_-$ lies in at most $6$ of the intervals $(-16\varrho_i,-\varrho_i/4)$, so $\sum_iN_i\le\frac12(6\|f\|^2+6\|\hat f\|^2)\le6$. Let $K_0=\lceil e^{M/4}\rceil$. There is
$K\in\{1,\dots,K_0\}$ with $N_K\le6/K_0\le6e^{-M/4}$. With this $K$
$$|B(r,s)|\le(1+4e^{M/4}e^{M/16})\cdot20\,e^{M/16-0.9M}+6\,e^{M/16-M/4}\le e^{-M/8},$$
if $M$ is large, because $\frac14+\frac18-0.9<-\frac18$ and $\frac1{16}-\frac14<-\frac18$. ∎

*Remark.* The number of scales between $\varrho_0$ and $\varrho_K$ plays no role: the loss $16^{2k}$ is paid once, because all $P_{\varrho_i}$ are nearly the same polynomial.

## 6. The pieces have no low frequencies

For $r\ge R$, $\chi\in\mathcal W$ and $\zeta\in\mathbb C$ let
$$m_r^\chi(\zeta)=\sum_n\iint_{J_n\times J_n}\chi(\tfrac xr)f(x)\overline{f(y)}\,e(\zeta(y-x))\,dx\,dy .$$
Only intervals $J_n$ that meet $[-4r,-\frac r4]$ contribute; they have $|J_n|\le4\delta M/r$. So $m_r^\chi$ is entire and
$$|m_r^\chi(\zeta)|\le\frac{4\delta M}r\,e^{8\pi\delta M|\operatorname{Im}\zeta|/r},\qquad\zeta\in\mathbb C .\tag{6.1}$$

**Lemma 4.** *$|m_r^\chi(\zeta)|\le\frac{C}r\,e^{-M/10}$ for all $r\ge R$, $\chi\in\mathcal W$ and $|\zeta|\le20r$.*

*Proof.* Let $\psi=\theta^2$, $\mu_l=\int\psi(u)u^l\,du$ and $q(s)=\int\psi(u)m_r^\chi(su)\,du$, an entire function. For real $s>0$ we have $s\,q(s)=\int\psi(\frac\xi s)m_r^\chi(\xi)\,d\xi=g_r(s)$ with $g_r$ from Lemma 1 for the pair $(\chi,\psi)$. For $s\in[r,4r]$, Proposition 3 and Lemma 1 with $\varrho=r$ give $|q(s)|\le\frac1r(e^{-M/8}+4e^{-M})\le\frac2re^{-M/8}$.
For $|s|\le Ar$, (6.1) gives $|q(s)|\le2\cdot\frac{4\delta M}re^{16\pi A\delta M}\le\frac1re^{60A\delta M}=\frac1re^{M/20}$. We apply Lemma 2 with $\varrho=r$, $L=80$ and $k'=\lfloor M/400\rfloor$; here $160^{k'}\le e^{0.013M}$ and $(\frac{84}{A-4})^{k'}\le e^{-M/4}$, since $k'\ge M/800$ and $\frac{A-4}{84}\ge e^{200}$. So for $|s|\le80r$
$$|q(s)|\le160^{k'}\,\frac2re^{-M/8}+2e^{-M/4}\,\frac1re^{M/20}\le\frac4re^{-M/10}.$$
Let $m_r^\chi(\zeta)=\sum_lm_l\zeta^l$. Then $q(s)=\sum_lm_l\mu_ls^l$, and $|\mu_l|\ge2^{-l}\mu_0$, because $\psi\ge0$ has its support in $[-2,-\frac12]$. By Cauchy's estimates $|m_l|\le\mu_0^{-1}2^l(80r)^{-l}\frac4re^{-M/10}$, and for $|\zeta|\le20r$ the sum $\sum_l|m_l||\zeta|^l$ is at most $\frac8{\mu_0r}e^{-M/10}$. ∎

**Lemma 5.** *Let $\chi\in\mathcal X$. Then*
$$\sum_n\bigl|(\chi(\tfrac\cdot r)f\mathbf 1_{J_n})^\wedge(\xi)\bigr|^2\le\frac1r\,e^{-M/12}\quad(r\ge R,\ |\xi|\le16r),\qquad
\sum_n\bigl|(\chi(\tfrac\cdot s)\hat f\mathbf 1_{J'_n})^\vee(x)\bigr|^2\le\frac1s\,e^{-M/12}\quad(s\ge R,\ |x|\le16s).$$

*Proof.* The second claim is the first one for $f^\sharp$. For the first one insert $\chi(\frac yr)=\int\hat\chi(v)e(\frac{vy}r)dv$ into $\iint_{J_n^2}\chi(\frac xr)\chi(\frac yr)f(x)\overline{f(y)}e(\xi(y-x))dxdy$ and write $e(\frac{vy}r)=e(\frac{vx}r)e(\frac{v(y-x)}r)$ ($\chi$ is real):
$$\sum_n\bigl|(\chi(\tfrac\cdot r)f\mathbf 1_{J_n})^\wedge(\xi)\bigr|^2=\int_{\mathbb R}\hat\chi(v)\,m_r^{\chi e(v\cdot)}\bigl(\xi+\tfrac vr\bigr)\,dv .$$
For $|v|\le\frac Q2$ we have $\chi e(v\,\cdot)\in\mathcal W$ by (2.1) and $|\xi+\frac vr|\le16r+\frac Q{2r}\le20r$, so Lemma 4 applies. For $|v|>\frac Q2$ the bound (6.1) (which needs only $|\chi|\le1$) gives $|m_r^{\chi e(v\cdot)}|\le4\delta M/r$ at real points, and $\int_{|v|>Q/2}|\hat\chi|\le e^{-M}$ if $C_Q$ is large. Hence the sum is at most
$\frac1r(C\|\hat\chi\|_{1}e^{-M/10}+4\delta Me^{-M})\le\frac1re^{-M/12}$. ∎

**Lemma 6 (no cross terms).** *Let $u=\sum_nu_n$ (convergent in $L^2$), where $u_n$ vanishes outside of $J_n$. Let $L>0$ and $b\ge R$. Then*
$$\int_{-L}^{L}|\hat u|^2d\xi\le2\int_{-L-b}^{L+b}\sum_n|\hat u_n|^2d\xi+e^{-2M}\|u\|^2 .$$
*The same holds with $J'_n$ and with $\vee$ in place of $\wedge$.*

*Proof.* Let $\kappa\in G_c^2$ have its support in $(-\frac12,\frac12)$, $\int|\kappa|^2=1$, and $k(\xi)=\lambda|\hat\kappa(\lambda\xi)|^2$. Then $k\ge0$, $\int k=1$, $\check k$ vanishes outside of $(-\lambda,\lambda)$, and $\int_{|t|\ge b/2}k\le Ce^{-c(\lambda b)^{1/2}}\le\frac14e^{-2M}$ for $b\ge R\ge C_1M^2/\lambda$. Let $\phi=2\cdot\mathbf 1_{[-L-b/2,L+b/2]}*k$. So $0\le\phi\le2$,
$\phi\ge1$ on $[-L,L]$, $\phi\le e^{-2M}$ outside of $[-L-b,L+b]$, and $\check\phi$ vanishes outside of $(-\lambda,\lambda)$. For $n\ne n'$ we get $\int\phi\,\hat u_n\overline{\hat u_{n'}}d\xi=\iint u_n(x)\overline{u_{n'}(y)}\check\phi(y-x)dxdy=0$, because $|x-y|\ge\lambda$. So $\int\phi|\hat u|^2=\sum_n\int\phi|\hat u_n|^2$, and the claim follows. ∎

## 7. Proof of Theorem A

Let $a(x)=\alpha(\frac xR)$, $\beta=\alpha(D/R)$ and $F=(1-\beta)(1-a)f$.

**Step 1.** $$\|(af)^\wedge\mathbf 1_{(-2R,2R)}\|\le e^{-M/30}\qquad\text{and}\qquad\|(\beta f)\mathbf 1_{(-2R,2R)}\|\le e^{-M/30}.\tag{7.1}$$
The second claim is the first one for $f^\sharp$. For $x<0$ we have $a(x)=\sum_{i\in\mathbb Z}\theta(\frac x{r_i})^2\alpha(2^i\frac x{r_i})$, $r_i=2^iR$. For $x/r_i\in[-2,-\frac12]$ the factor $\alpha(2^ix/r_i)$ is $0$ if $i\le-1$ and $1$ if $i\ge2$. So $a=\sum_{i\ge0}\chi_i(\cdot/r_i)$ with
$\chi_0=\theta^2\alpha$, $\chi_1=\theta^2\alpha(2\,\cdot)$, $\chi_i=\theta^2$ ($i\ge2$), all in $\mathcal X$. Let $u=\sum_naf\mathbf 1_{J_n}$. Since $E\cap(-\infty,-R)\subset\bigcup J_n$, $\|af-u\|\le e^{-M}$. Every $J_n$ with $u_n:=af\mathbf 1_{J_n}\ne0$ is so short that it meets at most $3$ of the intervals
$[-2r_i,-\frac{r_i}2]$; so by Lemma 5 for $|\xi|\le16R$
$$\sum_n|\hat u_n(\xi)|^2\le3\sum_{i\ge0}\sum_n\bigl|(\chi_i(\tfrac\cdot{r_i})f\mathbf 1_{J_n})^\wedge(\xi)\bigr|^2\le3\sum_{i\ge0}\frac1{r_i}e^{-M/12}\le\frac6Re^{-M/12} .$$
Lemma 6 with $L=2R$, $b=R$ gives $\int_{-2R}^{2R}|\hat u|^2\le2\cdot6R\cdot\frac6Re^{-M/12}+e^{-2M}\le73e^{-M/12}$. This proves (7.1). (The factor $\frac1{r_i}$ makes the sum over all scales converge.)

**Step 2.** *For $\chi\in\mathcal X$ we have*
$$\|\beta(\chi(\tfrac\cdot R)f)\|\le e^{-M/30}.\tag{7.2}$$
Let $g=\chi(\frac\cdot R)f$ and $s_i=2^iR$. For $\xi<0$, $\alpha(\frac\xi R)^2\le\sum_{i\ge0}\theta(\frac\xi{s_i})^2$, because $\alpha(\frac\xi R)=0$ for $\xi\ge-R$, and $\theta(\frac\xi{s_i})=0$ for $i\le-1$, $\xi<-R$. So $\|\beta g\|^2\le\sum_{i\ge0}\|\theta(D/s_i)g\|^2$. For $s=s_i$ we write
$\theta(D/s)g=\theta(D/s)\chi(\frac\cdot R)\zeta(D/s)f+\theta(D/s)\chi(\frac\cdot R)(1-\zeta(D/s))f$. In the second term the frequencies $\eta\notin[-3s,-\frac s3]$ of $f$ are moved to $\xi\in[-2s,-\frac s2]$, so $|\xi-\eta|\ge\frac s6$, and its norm is at most $\int_{|u|\ge Rs/6}|\hat\chi|\le\frac{12}{Rs}e^{-4M}$ (note $\frac{Rs}6\ge Q$).
The first term has at most the norm of $\zeta(D/s)f$ on $[-4R,4R]$. Here $\zeta(D/s)f=\sum_nw_n+w'$ with $w_n=(\zeta(\frac\cdot s)\hat f\mathbf 1_{J_n'})^\vee$ and $\|w'\|^2\le\nu_s^2:=\int_{[-4s,-s/4]\setminus\Sigma}|\hat f|^2$. By Lemma 6 ($L=4R$, $b=R$) and Lemma 5 ($5R\le16s$)
$$\int_{-4R}^{4R}\Bigl|\sum_nw_n\Bigr|^2dx\le2\cdot10R\cdot\frac1se^{-M/12}+e^{-2M}\|\hat f\mathbf 1_{[-4s,-s/4]}\|^2 .$$
Every $\xi<0$ lies in at most $5$ of the intervals $[-4s_i,-\frac{s_i}4]$, and $\sum_{i\ge0}\frac R{s_i}=2$. So $\|\beta g\|^2\le3\bigl(40e^{-M/12}+5e^{-2M}+5e^{-2M}+Ce^{-8M}\bigr)\le e^{-M/15}$.

**Step 3 (locality of $\beta$).** *If $S\subset\mathbb R$ has distance $\ge\frac R4$ from the support of $g\in L^2$, then $\|(\beta g)\mathbf 1_S\|\le e^{-M}\|g\|$.* Indeed $\alpha(\frac\xi R)=\int(-\alpha'(t))\mathbf 1_{\{\xi<Rt\}}dt$, and the projection onto the frequencies $\xi<c$ has the kernel $\frac{e(c(x-y))}{2\pi i(x-y)}$ for $x\ne y$.
So for $x\in S$, $\beta g(x)=\int K(x-y)g(y)dy$ with $K(t)=-\frac{(\alpha')^\vee(Rt)}{2\pi it}$, and $\int_{|t|\ge R/4}|K|dt\le Ce^{-cR}\le e^{-M}$.

**Step 4.** $$\|\beta(1-a)f\,\mathbf 1_{\mathbb R_-}\|\le5e^{-M/30}.\tag{7.3}$$
We have $(1-a)\omega(\frac\cdot R)=\chi_*(\frac\cdot R)$ with $\chi_*=(1-\alpha)\omega\in\mathcal X$. Let $z=(1-a)(1-\omega(\frac\cdot R))f$. It vanishes for $x<-\frac R2$: on $[-3R,-\frac R2]$ we have $\omega(\frac xR)=1$, and $1-a=0$ on $(-\infty,-2R]$. By (7.2) it is enough to estimate $\beta z$ on $\mathbb R_-$. On $(-\infty,-\frac{3R}4)$ use Step 3. On
$(-\frac{3R}4,0)$ we write $\beta z=\beta f-\beta(af)-\beta(\chi_*(\frac\cdot R)f)$; the three terms are at most $e^{-M/30}$ by (7.1), $e^{-M}$ by Step 3 ($af$ vanishes on $(-R,\infty)$), and $e^{-M/30}$ by (7.2). Altogether at most $3e^{-M/30}+2e^{-M}$.

**Step 5 (end).** $\|F\|\le1$ is clear. On $\mathbb R_-$ we have $F=(1-a)f-\beta(1-a)f$. As $1-a=0$ on $(-\infty,-2R]$ and $0\le1-a\le1$, (7.3) gives $\|F\mathbf 1_{\mathbb R_-\setminus E_0}\|\le e^{-M}+5e^{-M/30}\le e^{-M/40}$. Moreover $\hat F(\xi)=(1-\alpha(\frac\xi R))(\hat f-(af)^\wedge)(\xi)$ vanishes for $\xi\le-2R$, and on
$(-2R,0)$ we use (7.1): $\|\hat F\mathbf 1_{\mathbb R_-\setminus\Sigma_0}\|\le e^{-M}+e^{-M/30}\le e^{-M/40}$. This is (1.1). Finally $f-F=af+\beta f-\beta(af)$, and $\|af\|\le\|f\mathbf 1_{(-\infty,-R)}\|$, $\|\beta f\|\le\|\hat f\mathbf 1_{(-\infty,-R)}\|$; this is (1.2). ∎

## 8. Proof of Theorem B

*Quoted theorem* (Theorem 1 of `targets/one-sided-distribution-3/constructor_A.md`, condition (T1)). There are absolute $c_0,c_1\in(0,1)$ such that the following holds. Let $M'\ge1$, $a,b>0$, $\|F\|\le1$, $|E_0|\le a$, $|\Sigma_0|\le b$, $\int_{\mathbb R_-\setminus E_0}|F|^2\le e^{-2M'}$, $\int_{\mathbb R_-\setminus\Sigma_0}|\hat F|^2\le e^{-2M'}$, and let $J$ be at least
$1$ plus the number of the intervals $[-2^{i+1}a,-2^ia)$, $i\ge0$, that $E_0$ meets in positive measure. If $J\log(2+M')\le c_0M'$ and $J\,ab\log^2(2+M')\le c_0M'$, then there is $w:\mathbb R\to[0,1]$ with $w\ge1-e^{-c_1M'}$ on $\{|x|\le c_1M'/b\}$ and $\int_{-b}^b|(wF)^\wedge|^2d\xi\le e^{-2c_1M'}$.

*Proof of Theorem B.* Let $j$ be large, $M=M_j$, $R=R_j$, $M'=M/40$. Theorem A gives $F_j$, $E_0$, $\Sigma_0$ with (1.1), (1.2). Let $a=1+|E_0|$ and $b=|\Sigma_0|+\log M$. Since $E_0\subset(-2R,0)$, $a\ge1$ and $R\le M^\kappa$, we can take $J=4+2\kappa\log M$. By (1.3)
$$ab\le(1+|E_0|)(1+|\Sigma_0|)(1+\log M)\le\frac{2M}{\log^4M},\qquad J\,ab\,\log^2(2+M')\le\frac{C\kappa M}{\log M}\le c_0M' ,$$
and $J\log(2+M')\le c_0M'$. The quoted theorem gives $w_j$ with $w_j\ge1-e^{-c_1M'}$ on $\{|x|\le c_1M'/b\}$ and $\int_{-b}^b|(w_jF_j)^\wedge|^2\le e^{-2c_1M'}$. For $j\to\infty$ we have $b\ge\log M\to\infty$, and $M'/b\to\infty$, since $b\le M/\log^5M+\log M$. By (1.2) and $R_j\ge C_1M_j^2\to\infty$, $F_j\to f$ in $L^2$. So
$\|w_jF_j-f\|\le\|F_j-f\|+\|(1-w_j)f\|\to0$, and for every $B>0$
$$\int_{-B}^B|\hat f|^2=\lim_{j\to\infty}\int_{-B}^B|(w_jF_j)^\wedge|^2=0 .$$
Hence $f=0$. ∎

*Remark (other tools for the inner part).* If one uses Theorem C of `one-sided-distribution-4B` in place of the quoted theorem, one gets $f=0$ under the condition $(1+|E_0|)(1+|\Sigma_0|)\le c\log^2M_j$ in place of (1.3), without any condition $R_j\le M_j^\kappa$ [sketch: apply Theorem C to $F_j$ and repeat the end of the proof in Section 7 there with $F_j$ in place of $f$]. This version does not depend on N134.

## 9. What is decided and what is not

* **The model problem.** In all previous one-step estimates the content may be amplified by a constant factor at every dyadic scale if the masses are about 1/m; this gives the loss exp(C(ab)^{1/2}). Proposition 3 shows that these losses do *not* add up when the pieces are short and separated: all scales see the same polynomial P. No lattice structure and no coherence between the scales
  is needed. The reason is that the *energy density* B(r,s) itself (not only its logarithm) is separately analytic: computed by the pieces of E it is entire in s, computed by the pieces of Sigma it is entire in r. Example: V(r,s) = -c log max(r,s), the profile of a critical chain, is for fixed r the trace of a subharmonic function of s with the right growth, and vice versa; so no argument with
  subharmonicity in each variable separately can exclude it, but exp V is not the trace of an entire function of two variables with this growth.
* **Where the two conditions on the pieces are used.** Length <= delta M/|x|: the growth e^{C A delta M} of g_r(s) in the disc |s| <= A r must be smaller than the gain of the interpolation. Gap >= lambda: the cross terms between two pieces are not analytic with this growth; they must be negligible at real points (Lemma 1), and orthogonal at the frequencies |xi| <= 2R (Lemma 6).
* **Not covered [open].** (i) *Wide pieces*: |J| > delta M/|x| far away. If |E| <= M^{kappa'}, only a proportion about |E|/M of the pieces can be so wide, but they carry a proportion of the energy that is only a power of 1/M, while the interpolation loses e^{cM}. (ii) *Clusters*: pieces with mutual distances between delta M/|x| and Q/|x|.
  A counterexample to a lower bound M^theta must have (i) or (ii) (or gaps that tend to 0) at some scale beyond M^kappa; more is not proved. (The same proof works for R_j <= exp(M_j^t), 0 < t < 1, if the right side of (1.3) is M^{1-t}/log^5 M.) (iii) Questions (a)-(c) for general sets.
* **Remark [sketch, not used].** For |x| <= e^{cM} the condition on the gaps can be weakened to gap >= Q/|x|, because B(r,s) is needed only for r ~ s, and the number of the pieces at the scale r is then at most r^2.

## 10. Claim ledger, credit, points for an auditor

| claim | tag |
|---|---|
| Theorem A | [proved], Sections 2-7; tools: Fourier transform, Schur's test, Lagrange interpolation, Cauchy's estimates |
| Theorem B | [proved] from Theorem A and Theorem 1 of `one-sided-distribution-3` (hostile audit: valid; a blind proof covers J(1+log J)^3 <= log^2(2+M), which is enough here; see `AUDIT.md` in both folders; it uses N134) |
| Remark at the end of Section 8, remark at the end of Section 9 | [sketch], not used |
| Section 9, "not covered" | [heuristic] description |

Neither the corona theorem nor N134 is used in the proof of Theorem A. No numerical test was made, except for the constants in Lemma 2, Proposition 3 and Lemma 4. No literature search was made for Theorems A and B, so nothing is said about novelty.
The question of the critical dense chains, and the conjecture that the loss does not add up over the scales, are due to constructor B (`one-sided-distribution-4B`, Sections 9 and log, Steps 39, 40); there the special case of neighbourhoods of the negative integers with a symbol a(x,xi) that is analytic in both variables was suggested as a test case.

Steps that an auditor should attack hardest:
1. Lemma 1: is B(r,s) really the same function in (3.1), and is g_r(s) entire in s for fixed r, h_s(r) entire in r for fixed s, with the windows chi(x/r), psi(xi/s) inside? (No analyticity of chi and psi is used.) Are all cross terms covered, for infinitely many pieces?
2. Proposition 3, Steps 1 and 2: the order of the interpolations; errors at different scales are added, not multiplied. Step 3: the choice of K by the pigeonhole principle (K <= e^{M/4}+1, no information on the decay of f is used).
3. Lemma 4: from the averages of m_r over [-2s,-s/2] to pointwise bounds (moments mu_l of a positive window).
4. Lemma 5: the windows chi e(v .) with |v| <= Q/2 and the factor 1/r. Lemma 6: exact orthogonality.
5. Theorem A, Step 1: the sum over all scales r_i >= R (this is where 1/r is needed), and Step 4: F is changed on R_- only by a tiny function, although alpha(D/R) is not local.
6. Is the theorem compatible with examples? Regularized Dirac comb f = sum_n exp(-pi eps^2 n^2 - pi (x-n)^2/eps^2) (times a constant): at the level e^{-M} the pieces near x = -n have the length about M/n, i.e. delta is violated by a constant factor; with delta M/|x| the content would have to vanish. This shows that the condition on the length is sharp up to the constant delta. (Stronger, found by the auditor: one fixed function f_b, `audit_hostile_1.md`, Section 2, violates the condition only by a constant factor for all large M; so some bound delta <= 1/pi is necessary.)
