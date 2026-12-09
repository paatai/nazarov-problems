STATUS (2026-12-09): constructor A, first pass. Literature status of N109: STILL OPEN. Nothing here is audited yet.

# Constructor A — bonnesen-klee-uniqueness (N109), first pass

Curated by Paata Ivanisvili

Tags: [proved] = complete proof written here (unaudited); [conditional on X]; [numerical] = evidence only; [failed]; [open].
"N110 X" refers to `targets/bonnesen-constant-sections/constructor_A.md` (results VERIFIED in that target's `AUDIT.md`); we use only:
Thm 1 Steps 1–6, Thm 2, Lemma 4.1, Prop. 4.4, Lemma 4.6, (B1)–(B5), Thm 5.1 and Thm 6.1 step (2). Everything else is re-proved here.

## 0. Results at a glance (ledger numbers as in `NOTE.md` §6)

| # | Statement | Tag | Novelty |
|---|---|---|---|
| B1 | $\beta_{k,l}$ for odd $k,l$: closed form, $\ne0$ iff $k,l\ge3$, sign $(-1)^{(k+l-2)/2}$ (§2) | [proved], exact check | elementary; new as stated |
| B2 | Binary-form (Majorana) model of $\bigoplus_LH_L$ with the Cartan product, exact normalization (§3.3) | [proved] | KNOWN (classical) |
| B3 | **Theorem A**: odd spherical polynomials with $V_\varphi\equiv V_\psi$ satisfy $\psi=\pm\varphi$ mod $H_1$ (§3) | [proved] | NEW AS FAR AS WE CAN TELL |
| B4 | Second-order system for pairs: first-order even parts equal, $V$ of odd parts equal (§3.1) | [proved] | routine from N110 |
| B5 | **Theorem B**: bodies with $h-1\in\mathcal P_L$, $L^2$-close to the ball, equal $M,P$ ⟹ $K_2=\pm K_1+x$ (§4) | [proved] | NEW AS FAR AS WE CAN TELL |
| B6 | Corollary C: analytic families in $\mathcal P_L$ ⟹ one fixed sign (§4) | [proved] | NEW AS FAR AS WE CAN TELL |
| B7 | Theorem D: formal (all-order jet) uniqueness for smooth families (§5) | [conditional on Lemma R] (polynomial Taylor coefficients); [conditional on Lemmas R, U] in general | NEW AS FAR AS WE CAN TELL |
| B8 | Mirror hyperplane of $K_1$ ⟹ every partner $K_2$ has a planar "equator" (§6.1) | [proved] | new (immediate from N110) |
| B9 | $K_1$ symmetric ⟹ at second order $K_2$ symmetric; identity $\int V_\varphi=\sum\lambda_k\|\varphi_k\|^2$ (§6.5) | [proved] | NEW AS FAR AS WE CAN TELL |
| B10 | $K_1$ of revolution: $K_2$ of revolution if $d\ge4$; in $d=3$, $h_{K_2}$ = zonal + odd horizontal decoration, constant-width top/bottom faces (§6.2) | [proved] | NEW AS FAR AS WE CAN TELL |
| B11 | Zonal $K_1$ at second order: $C^1$ partner is zonal mod $H_1$; uniqueness if analytic near the equator (§6.4) | [proved] | NEW AS FAR AS WE CAN TELL |
| B12 | **Lemma U** (no zero divisors of $B$ on smooth odd functions mod $H_1$): the smallest missing lemma (§5, §7) | [open] | — |
| B13 | Near zero divisors: $\|B(a,b)\|\le2.9\cdot10^{-6}$ with $\|\nabla a\|=\|\nabla b\|=1$, $\|V_a\|,\|V_b\|\approx1$, degree $\le17$ (§7.1) | [numerical] | — |
| B14 | Failed routes: coercive bounds for $B$; zonal "disjoint support" zero divisors; ellipticity of $B(a,\cdot)$ (§7.2–7.3) | [failed] / [proved] negative | — |
| B15 | Remark 6.3: $K_Z+D_0$ and $K_Z+D$ ($D$ horizontal, constant width) agree in $M,P$ on all horizontal $u$; a $d=3$-only route (§6.2) | [proved] / [open] | NEW AS FAR AS WE CAN TELL |

**Smallest missing lemma: Lemma U** (equivalently, second-order uniqueness $V_\varphi\equiv V_\psi\Rightarrow\psi=\pm\varphi$ mod $H_1$ for smooth
odd $\varphi,\psi$). With Lemma U and the routine-looking smoothness Lemma R, Theorem D gives all-order formal uniqueness near the ball. The numerics
of §7 show that Theorem A, although exact, is quantitatively very weak, so Lemma U cannot come from compactness plus polynomial approximation; they are
also compatible with Lemma U being false, which would be a seed for a counterexample.

## 1. Setting and parity facts

$K\subset\mathbb R^3$ with $h_K=1+f$ on $S^2$, $f=f_e+f_o$. $C_u=S^2\cap u^\perp$; $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for
$\theta\in C_u$; $\tau(\theta)=u\times\theta$; $Rf(u)=\int_{C_u}f$; $T(f)(u)=\int_{C_u}(\partial_\tau f)^2$; $D\varphi(u):=\int_{C_u}\partial_u\varphi$;
$B(\varphi,\chi)=\int_{C_u}\partial_u\varphi\,\partial_u\chi-\frac1{2\pi}D\varphi\,D\chi=2\pi\,\mathrm{Cov}_{\theta\in C_u}(\partial_u\varphi,\partial_u\chi)$
($\theta$ uniform on $C_u$); $V_\varphi=B(\varphi,\varphi)\ge0$. $\mathcal P_L=\bigoplus_{k\le L}H_k$, $\mathcal E_L=\bigoplus_{k\le L\text{ even}}H_k$
(contains $H_0$), $\mathcal O_L=\bigoplus_{3\le k\le L\text{ odd}}H_k$.

Exact projection formula (N110 Lemma 4.1): $P_K=\pi+Rf+Q_P(f)$, $Q_P(f)=\frac12R(f^2)-\frac12T(f)$, valid for every $C^2$ support function.
Defect (N110 Prop. 4.4): $D_K:=P_K-M_K=\frac12V_f+E(f)$, $|E(f)|\le C\|f\|^3_{C^2}$ uniformly in $u$ when $\|f\|_{C^3}$ is small.

**Lemma 1.1 (parity).** [proved] (i) $R$ kills odd functions and is injective on even ones (Funk); $D$ kills even functions; on $H_k$,
$D=\mu_k\,\mathrm{id}$ with $\mu_k=2\pi P_k'(0)=2\pi kP_{k-1}(0)$. (ii) $Q_P(f_e+f_o)=Q_P(f_e)+Q_P(f_o)$. (iii) $B(\text{even},\text{odd})\equiv0$, so
$V_f=V_{f_e}+V_{f_o}$. (iv) $B(c,\cdot)=0$ for constants $c$ and $B(\ell,\cdot)=0$ for $\ell\in H_1$ (N110 (B1)). (v) $h_{-K}(u)=h_K(-u)$,
$M_{-K}=M_K$, $P_{-K}=P_K$; translations add an element of $H_1$ to $h_K$ and leave $M_K,P_K$ unchanged.

*Proof.* Extend functions 0-homogeneously. If $\varphi$ is even then $\nabla\varphi(-\theta)=-\nabla\varphi(\theta)$; if odd, $\nabla\varphi(-\theta)=\nabla\varphi(\theta)$.
Since $-\theta\in C_u$ when $\theta\in C_u$ and $\tau(-\theta)=-\tau(\theta)$: $\partial_u(\text{even})$ and $\partial_\tau(\text{odd})$ are odd on $C_u$,
$\partial_u(\text{odd})$ and $\partial_\tau(\text{even})$ are even on $C_u$. Hence $\int_{C_u}\partial_u f_e=0$, $\int_{C_u}\partial_uf_e\partial_uf_o=0$,
$\int_{C_u}\partial_\tau f_e\partial_\tau f_o=0$, and $R(f_ef_o)=0$; this gives (ii), (iii) and the first half of (i). $D$ commutes with rotations, so it
acts on $H_k$ by a scalar, read off at the zonal $P_k(\langle\cdot,e\rangle)$ and $u=e$: $\nabla P_k(\langle\theta,e\rangle)=P_k'(0)e$ on $C_e$, so
$\mu_k=2\pi P_k'(0)$, and $P_k'(0)=kP_{k-1}(0)$ from $(x^2-1)P_k'=k(xP_k-P_{k-1})$. (v) is standard. ∎

## 2. The coefficients $\beta_{k,l}$ (B1)

N110 (B3): for $\varphi\in H_k$, $\chi\in H_l$, $\mathrm{proj}_{k+l}B(\varphi,\chi)=\beta_{k,l}\,\mathrm{proj}_{k+l}(\varphi\chi)$ with
$\beta_{k,l}=2\pi kl[P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0)]$, and (B2): $B(\varphi,\chi)\in\mathcal P_{k+l}$.

**Lemma 2.1.** [proved] For odd $k=2a+1$, $l=2b+1$:
$$\beta_{k,l}=2\pi kl\,(-1)^{a+b}\,4^{-(a+b)}\Big[\tbinom{2a+2b}{a+b}-\tbinom{2a}{a}\tbinom{2b}{b}\Big].$$
Hence $\beta_{1,l}=\beta_{k,1}=0$, and for $k,l\ge3$: $\beta_{k,l}\ne0$ with sign $(-1)^{(k+l-2)/2}$. (For mixed parity $\beta_{k,l}=0$, consistent
with Lemma 1.1(iii); for even $k,l$, $\beta_{k,l}=2\pi klP_{k+l-2}(0)\ne0$.)

*Proof.* $P_{2m}(0)=(-1)^m\binom{2m}m4^{-m}$ and $P_{\rm odd}(0)=0$. Vandermonde: $\binom{2a+2b}{a+b}=\sum_i\binom{2a}i\binom{2b}{a+b-i}$ contains the
term $i=a$, equal to $\binom{2a}a\binom{2b}b$, and the term $i=a-1$, $\binom{2a}{a-1}\binom{2b}{b+1}$, which is positive iff $a,b\ge1$; all terms are
$\ge0$. ∎

Values: $\beta_{3,3}=\frac{9\pi}4$, $\beta_{3,5}=-\frac{15\pi}4$, $\beta_{3,7}=\frac{315\pi}{64}$, $\beta_{5,5}=\frac{425\pi}{64}$,
$\beta_{5,7}=-\frac{1155\pi}{128}$, $\beta_{7,7}=\frac{6419\pi}{512}$. [numerical, exact arithmetic] `code_A/beta_majorana.py` checks the closed form,
the zero set and the sign for all odd $k,l\le41$ in exact arithmetic (`beta_majorana.out`); `code_A/bilinear_checks.py top` checks (B2)–(B3) for
mixed top degrees $(k,l)=(7,5),(9,7),(3,9),(7,7)$ by quadrature: components above $k+l$ are $\le6\cdot10^{-13}$, and the top component agrees
with $\beta_{k,l}\mathrm{proj}_{k+l}(a_kb_l)$ to relative error $\le3\cdot10^{-14}$ (`bilinear_top.out`).

The bracket is the same one that appears in §6.4: $4^{-(i+j)}[\binom{2i+2j}{i+j}-\binom{2i}i\binom{2j}j]=c_{i+j}-c_ic_j$ with $c_n=\mathbb E X^{2n}$ for
the arcsine law ($X=\cos\alpha$); so $|\beta_{k,l}|$ is $2\pi kl$ times a covariance of even powers.

## 3. Second-order uniqueness (B3, B4, B2)

### 3.1 The second-order system for a pair

**Proposition 3.1.** [proved] Let $f_i(\varepsilon)=\varepsilon\varphi_i+\varepsilon^2\psi_i+O(\varepsilon^3)$ in $C^3(S^2)$ ($i=1,2$) and
$h_{K_i(\varepsilon)}=1+f_i(\varepsilon)$. If $M_{K_1(\varepsilon)}-M_{K_2(\varepsilon)}=O(\varepsilon^3)$ and $P_{K_1(\varepsilon)}-P_{K_2(\varepsilon)}=O(\varepsilon^3)$
uniformly on $S^2$, then (i) $\varphi_{1,e}=\varphi_{2,e}$; (ii) $V_{\varphi_{1,o}}\equiv V_{\varphi_{2,o}}$ (exactly, not modulo constants);
(iii) $R(\psi_{1,e}-\psi_{2,e})=Q_P(\varphi_{2,o})-Q_P(\varphi_{1,o})$, which for smooth $\varphi_i$ is always solvable in $C^\infty_{\rm even}$; $\psi_{i,o}$ are
free at this order.

*Proof.* Order $\varepsilon$ of $P$: $R\varphi_1=R\varphi_2$, so (i) by Lemma 1.1(i). Order $\varepsilon^2$ of $P$, using (i) and Lemma 1.1(ii), gives (iii); the
right side is a smooth even function ($Q_P(g)(u)$ depends on $u$ only through $C_u=C_{-u}$) and $R$ is a bijection of $C^\infty_{\rm even}$ (N110 Thm 4.5).
Order $\varepsilon^2$ of $P-M=\frac12V_f+O(\varepsilon^3)$: $V_{\varphi_1}=V_{\varphi_2}$, and Lemma 1.1(iii) with (i) gives (ii). ∎

So, at second order, uniqueness near the ball asks exactly: **does $V_\varphi$ determine an odd $\varphi$ up to $\varphi\mapsto-\varphi$ and $H_1$?**
($-\varphi$ corresponds to $-K$, $H_1$ to translations; both are unavoidable.)

### 3.2 Theorem A

**Lemma 3.2 (product lemma).** [proved] If $0\ne\Phi\in H_k^{\mathbb C}$, $0\ne\Psi\in H_l^{\mathbb C}$ (harmonic homogeneous polynomials on $\mathbb C^3$),
then $\mathrm{proj}_{k+l}(\Phi\Psi)\ne0$, where $\Phi\Psi=\mathrm{proj}_{k+l}(\Phi\Psi)+|x|^2Q$ is the Fischer decomposition.
*Proof.* As N110 (B4): if the harmonic part vanishes, $|x|^2=x_1^2+x_2^2+x_3^2$ (irreducible, hence prime in $\mathbb C[x]$) divides $\Phi\Psi$, so it
divides $\Phi$ or $\Psi$; a harmonic polynomial divisible by $|x|^2$ is Fischer-orthogonal to itself, hence $0$. ∎

**Theorem A (second-order uniqueness for spherical polynomials).** [proved] Let $\varphi,\psi$ be odd functions on $S^2$ with finite
spherical-harmonic expansions. If $V_\varphi\equiv V_\psi$, then $\psi-\varphi\in H_1$ or $\psi+\varphi\in H_1$.
Equivalently: if $a,b$ are odd spherical polynomials and $B(a,b)\equiv0$, then $a\in H_1$ or $b\in H_1$. Quantitatively, if $a,b$ have top degrees
$k,l\ge3$ modulo $H_1$, with top components $a_k,b_l$, then $\mathrm{proj}_{k+l}B(a,b)=\beta_{k,l}\mathrm{proj}_{k+l}(a_kb_l)\ne0$.

*Proof.* $B$ is symmetric bilinear, so $V_\varphi-V_\psi=B(\varphi-\psi,\varphi+\psi)$ (polarization); this gives the equivalence with
$a=\varphi-\psi$, $b=\varphi+\psi$. By Lemma 1.1(iv) we may delete the $H_1$ components of $a,b$. If both are non-zero, write $a=\sum_{j\le k}a_j$,
$b=\sum_{j\le l}b_j$ (odd $j\ge3$, $a_k,b_l\ne0$). By (B2), $B(a_i,b_j)\in\mathcal P_{i+j}$, so only $(a_k,b_l)$ reaches degree $k+l$, and by (B3),
Lemma 2.1 ($k,l\ge3$ odd) and Lemma 3.2, $\mathrm{proj}_{k+l}B(a,b)=\beta_{k,l}\mathrm{proj}_{k+l}(a_kb_l)\ne0$. ∎

In words: the graded ring $\bigoplus_LH_L$ with the Cartan product $\varphi\cdot\chi=\mathrm{proj}_{k+l}(\varphi\chi)$ is an integral domain (it is
$\mathbb C[x_1,x_2,x_3]/(|x|^2)$), and the top-degree part of $B$ is a non-zero multiple of the Cartan product on odd degrees $\ge3$.
*Symmetries.* For a spherical polynomial $\varphi$, Theorem A shows that $g\in O(3)$ preserves $V_\varphi$ iff $\varphi\circ g^{-1}=\pm\varphi$ mod $H_1$, i.e.
the symmetry group of $V_\varphi$ is $\{\pm I\}\cdot\mathrm{Sym}(\varphi\bmod H_1)$, as used in the remark of `NOTE.md` §4.

### 3.3 The binary-form (Majorana) model, exact normalization (B2)

**Proposition 3.3.** [proved; classical] For a polynomial $\Phi$ on $\mathbb C^3$ put $\iota(\Phi)(s,t)=\Phi(s^2-t^2,\ i(s^2+t^2),\ 2st)$.
(a) $n(s,t)=(s^2-t^2,i(s^2+t^2),2st)$ is a null vector: $\iota(|x|^2)=0$.
(b) $\iota:H_L^{\mathbb C}\to\mathrm{Bin}_{2L}$ (binary forms of degree $2L$) is a linear bijection.
(c) $\iota(\mathrm{proj}_{k+l}(\Phi\Psi))=\iota(\Phi)\,\iota(\Psi)$ for $\Phi\in H_k$, $\Psi\in H_l$ (no constant).
(d) $\Phi$ has real coefficients iff $F=\iota(\Phi)$ satisfies $F(-\bar t,\bar s)=(-1)^L\overline{F(s,t)}$ (roots come in antipodal pairs
$z\mapsto-1/\bar z$ of $\mathbb CP^1$: the Majorana stars of a real spin-$L$ state).
(e) Normalization: with $w=x_1+ix_2$: $\iota(w^L)=(-2)^Lt^{2L}$, $\iota(\bar w^L)=2^Ls^{2L}$, $\iota(Z_L)=2^L\frac{(2L-1)!!}{L!}(st)^L$ for the zonal
harmonic $Z_L=r^LP_L(x_3/r)$ (since $\mathrm{proj}_L(x_3^L)=\frac{L!}{(2L-1)!!}Z_L$).

*Proof.* (a) $(s^2-t^2)^2-(s^2+t^2)^2+4s^2t^2=0$. (b) Every non-zero null vector of $\mathbb C^3$ is some $n(s,t)$ (the classical spinor
parametrization of the cone $\{x\cdot x=0\}$), so $\iota(\Phi)=0$ means $\Phi$ vanishes on the irreducible cone, hence $|x|^2\mid\Phi$
(Nullstellensatz), hence $\Phi=0$ for harmonic $\Phi$ (Lemma 3.2's argument); $\dim H_L=2L+1=\dim\mathrm{Bin}_{2L}$. (c) $\Phi\Psi-\mathrm{proj}_{k+l}(\Phi\Psi)
\in|x|^2\mathbb C[x]$ and (a). (d) $n(-\bar t,\bar s)=-\overline{n(s,t)}$, so for real $\Phi$ of degree $L$, $F(-\bar t,\bar s)=\Phi(-\bar n)=(-1)^L\overline{\Phi(n)}$;
conversely this identity gives $\iota(\bar\Phi)=\iota(\Phi)$, so $\bar\Phi=\Phi$ by (b). (e) $w\circ n=-2t^2$, $\bar w\circ n=2s^2$, $x_3\circ n=2st$, and (c). ∎
[numerical, exact arithmetic] `code_A/beta_majorana.py`: rank $2L+1$ for $L\le6$; (c) for 63 random complex pairs with $k+l\le7$; (d) for $L\le5$.

**Corollary 3.4 (the descending induction, made exact).** [proved] Let $\varphi=\sum_{k\le L}\varphi_k$, $\psi=\sum_{k\le L'}\psi_k$ be odd, with
$\varphi_L,\psi_{L'}\ne0$, $L,L'\ge3$, and $F_k=\iota(\varphi_k)$, $G_k=\iota(\psi_k)$. If $V_\varphi\equiv V_\psi$ then: the top component of $V_\varphi$ is
$\beta_L\,\mathrm{proj}_{2L}(\varphi_L^2)$, i.e. $\beta_LF_L^2$ in the model ($\beta_L=\beta_{L,L}>0$), so $L=L'$ and $G_L^2=F_L^2$; since $\mathbb C[s,t]$ is a
UFD (indeed $(G_L-F_L)(G_L+F_L)=0$ in a domain), $G_L=\pm F_L$. Replacing $\psi$ by $-\psi$ we may take $\psi_L=\varphi_L$. If $m\ge3$ is the top degree of
$\varphi-\psi$ mod $H_1$, the degree-$(L+m)$ component of $0=B(\varphi-\psi,\varphi+\psi)$ is, in the model, $2\beta_{L,m}F_L(F_m-G_m)$; since
$\beta_{L,m}\ne0$ (Lemma 2.1) and $F_L\ne0$, $F_m=G_m$, a contradiction. Hence $\psi-\varphi\in H_1$. The induction needs exactly
$\beta_{L,k}\ne0$ for odd $L,k\ge3$, which holds **without exception**; the only zeros $\beta_{L,1}=0$ concern $H_1$, which $V$ does not see. ∎

## 4. Finite-dimensional local uniqueness (B5, B6)

**Theorem B.** [proved] For every $L\in\mathbb N$ there is $\varepsilon_L>0$ such that: if $K_1,K_2\subset\mathbb R^3$ are convex bodies whose support
functions with respect to some origins satisfy $h_{K_i}-1\in\mathcal P_L$ and $\|h_{K_i}-1\|_{L^2(S^2)}<\varepsilon_L$, and if $M_{K_1}\equiv M_{K_2}$ and
$P_{K_1}\equiv P_{K_2}$, then $K_2=K_1+x$ or $K_2=-K_1+x$ for some $x\in\mathbb R^3$.

*Proof.* $\|\cdot\|$ is the $L^2$ norm on $\mathcal P_L$ (all norms are equivalent there), $\|F\|_\infty$ the sup norm on $S^2$; $C_j$ depend only on $L$.

(0) *Normalization.* Translating $K_i$ deletes the $H_1$ component of $h_{K_i}-1$ (Lemma 1.1(v)) and does not increase the norm. So
$f_i:=h_{K_i}-1=e_i+o_i$ with $e_i\in\mathcal E_L$, $o_i\in\mathcal O_L$, and $\eta:=\max_i\|f_i\|<\varepsilon_L$.

(1) *Regularity* (N110 Thm 6.1 step (2)). For $\|f\|<\delta_0(L)$, $1+f$ is the support function of a $C^\infty$ body $K_f$ with positive curvature;
$f\mapsto P_{K_f}$ is the quadratic polynomial of §1, and $f\mapsto D(f):=P_{K_f}-M_{K_f}\in C(S^2)$ is $C^\infty$ on $\{\|f\|<\delta_0\}$ with second-order
Taylor polynomial $\frac12V_f$. Put $E(f)=D(f)-\frac12V_f$. Then $E(0)=0$, $DE(0)=0$, $D^2E(0)=0$, and by compactness, for $\|f\|\le\delta_0/2$:
$\|DE(f)\|\le C_0\|f\|^2$, $\|D^2E(f)\|\le C_0\|f\|$ (operator norms into $(C(S^2),\|\cdot\|_\infty)$).

(2) *Evenness of the remainder in the odd part.* $f\mapsto f(-\,\cdot)$ maps $e+o\mapsto e-o$ and corresponds to $K\mapsto-K$, so $D(e-o)=D(e+o)$
(Lemma 1.1(v)); $V_{e\pm o}=V_e+V_o$ (Lemma 1.1(iii)). Hence $E(e,o):=E(e+o)$ satisfies $E(e,-o)=E(e,o)$; in particular $D_oE(e,0)=0$.

(3) *Even parts, from $P$.* Let $\tilde Q_P$ be the symmetric bilinear form of $Q_P$, $a:=o_1-o_2$, $b:=o_1+o_2$. By §1 and Lemma 1.1(i),(ii),
$P_{K_1}=P_{K_2}$ reads $R(e_1-e_2)=-\tilde Q_P(e_1-e_2,e_1+e_2)-\tilde Q_P(a,b)$. $R$ maps $\mathcal E_L$ to itself with multipliers $2\pi P_k(0)\ne0$
($k$ even); projecting onto $\mathcal E_L$: $\|e_1-e_2\|\le C_1(2\eta\|e_1-e_2\|+\|a\|\|b\|)$, so for $\eta\le1/(4C_1)$
$$\|e_1-e_2\|\le2C_1\|a\|\,\|b\|.\tag{$\star$}$$

(4) *Choice of sign.* Replacing $K_2$ by $-K_2$ keeps all hypotheses and the norms, replaces $o_2$ by $-o_2$ and swaps $a,b$. So we may assume
$\|a\|\le\|b\|$. Then every $o$ on the segment $[o_2,o_1]$ has $\|o\|\le\frac12(\|a\|+\|b\|)\le\|b\|$.

(5) *Odd parts, from $M$.* $D(f_1)=D(f_2)$ and Lemma 1.1(iii) give
$$\tfrac12B(a,b)=\tfrac12(V_{o_1}-V_{o_2})=\tfrac12(V_{e_2}-V_{e_1})+[E(e_2,o_2)-E(e_1,o_2)]+[E(e_1,o_2)-E(e_1,o_1)].$$
First term: $|V_{e_2}-V_{e_1}|=|B(e_2-e_1,e_2+e_1)|\le C_2\eta\|e_1-e_2\|\le2C_1C_2\eta\|a\|\|b\|$ by $(\star)$. Second: $\le C_0\eta^2\|e_1-e_2\|$.
Third: $F(o):=E(e_1,o)$ is even, so $DF(0)=0$ and $|DF(o)[a]|\le\sup\|D^2F\|\,\|o\|\,\|a\|\le2C_0\eta\|o\|\|a\|$ (all points $e_1+o$ used have norm
$\le\sqrt2\eta\le\delta_0/2$); by the mean value theorem on $[o_2,o_1]$ and step (4), $|F(o_2)-F(o_1)|\le2C_0\eta\|b\|\|a\|$. Altogether
$\|B(a,b)\|_\infty\le C_4\eta\|a\|\|b\|$.

(6) *No zero divisors, quantitatively.* $\kappa_L:=\min\{\|B(a,b)\|_\infty:a,b\in\mathcal O_L,\ \|a\|=\|b\|=1\}$ is the minimum of a continuous function on
a compact set and is positive by Theorem A ($\kappa_L:=\infty$ if $L\le2$). By bilinearity $\kappa_L\|a\|\|b\|\le C_4\eta\|a\|\|b\|$. With
$\varepsilon_L:=\min\{\delta_0/4,\ 1/(4C_1),\ \kappa_L/(2C_4)\}$ we get $\|a\|\|b\|=0$, hence $a=0$ (as $\|a\|\le\|b\|$). So $o_1=o_2$, and $(\star)$ gives
$e_1=e_2$. Undoing (0) and (4): $K_2=K_1+x$ or $-K_2=K_1+x$. ∎

*Remarks.* (i) The sign is chosen per pair, by comparing $\|o_1-o_2\|$ and $\|o_1+o_2\|$; a compactness argument on the normalized difference
$(f_2-f_1)/\|f_2-f_1\|$ alone breaks down near $K_2\approx-K_1$. (ii) An absolute bound $|E(f)|\le C\|f\|^3$ would only give $\|B(a,b)\|\le C\eta^3$, which is
useless when the odd parts are much smaller than the even parts (a regime that nothing excludes; e.g. $\|o_i\|\sim\eta^2$). The proof uses the
structure of $E$: evenness in $o$ (from $M_{-K}=M_K$, $P_{-K}=P_K$) and $C^2$ bounds. In infinite dimensions this is Lemma R (§5).
(iii) $\varepsilon_L\lesssim\kappa_L/C_4(L)$, and $\kappa_L$ decays fast (§7.1), so $\varepsilon_L$ is far from uniform in $L$.

**Corollary C (analytic families).** [proved] Let $f_i:(-\varepsilon_0,\varepsilon_0)\to\mathcal P_L$ be real-analytic with $f_i(0)=0$ and $M,P$ of
$K_i(\varepsilon)$ ($h=1+f_i(\varepsilon)$) equal for every $\varepsilon$. Then there are one sign $\sigma\in\{\pm1\}$ and $x(\varepsilon)$ with
$K_2(\varepsilon)=\sigma K_1(\varepsilon)+x(\varepsilon)$ for all small $\varepsilon$.
*Proof.* Let $g_\sigma(\varepsilon)$ be the component orthogonal to $H_1$ of $u\mapsto f_2(\varepsilon)(u)-f_1(\varepsilon)(\sigma u)$, $\sigma=\pm1$
($h_{-K}(u)=h_K(-u)$). By Theorem B, for each small $\varepsilon$ one of $g_+(\varepsilon),g_-(\varepsilon)$ vanishes. Both are analytic in $\varepsilon$; if neither
vanishes identically, their zero sets are discrete and cannot cover an interval. ∎

## 5. Beyond finite dimensions: Lemmas R and U, Theorem D (B7, B12)

**Lemma R (remainder structure).** [open; expected to be routine] There is $m$ such that $f\mapsto D(f)=P_{K_f}-M_{K_f}$ is $C^\infty$ (Fréchet) from a
neighborhood of $0$ in $C^m(S^2)$ to $C(S^2)$. (Then $E=D-\frac12V$ has vanishing 2-jet at $0$ and is even in $f_o$, as in Theorem B step (2).)
*Why plausible.* Boundary points are $x(v)=h(v)v+\nabla h(v)$; the section function $A_K(u,t)$ is obtained from them by implicit-function arguments that
are smooth in $(h,u,t)$ in $C^m$ topologies; the maximum in $t$ is non-degenerate ($\partial_t^2A\le-\pi$, N110 Lemma 4.3). We have not written this out.

**Lemma U (no zero divisors for smooth functions).** [open] If $a,b\in C^\infty(S^2)$ are odd and $B(a,b)\equiv0$, then $a\in H_1$ or $b\in H_1$.
Equivalently (polarization): $V_\varphi\equiv V_\psi$ for smooth odd $\varphi,\psi$ implies $\psi=\pm\varphi$ mod $H_1$.
**Lemma U′ (one polynomial factor).** [open] Same with $a$ a spherical polynomial. (Lemma U′ suffices for Theorem D whenever the leading odd
difference in the induction has a polynomial partner, e.g. if one of the two families has polynomial Taylor coefficients.)

**Theorem D (formal uniqueness).** [conditional on Lemma R] Let $f_i\in C^\infty((-\varepsilon_0,\varepsilon_0);C^m(S^2))$, $f_i(0)=0$, and suppose
$M_{K_1(\varepsilon)}\equiv M_{K_2(\varepsilon)}$, $P_{K_1(\varepsilon)}\equiv P_{K_2(\varepsilon)}$ for all $\varepsilon$. If all Taylor coefficients of $f_1,f_2$ are
spherical polynomials (degrees may grow with the order), then for one sign $\sigma$ the Taylor series of $f_2(\varepsilon)(u)$ and of $f_1(\varepsilon)(\sigma u)$
agree modulo $H_1[[\varepsilon]]$: $K_2(\varepsilon)=\sigma K_1(\varepsilon)+x(\varepsilon)$ to infinite order. [conditional on Lemmas R and U] The same for
arbitrary smooth families. If the families are real-analytic in $\varepsilon$ (as $C^m$-valued maps), the identity holds exactly.

*Proof.* Work with formal power series in $\varepsilon$ ("order" = order of vanishing); remove $H_1$ parts by $\varepsilon$-dependent translations. Write
$a=o_1-o_2$, $b=o_1+o_2$ and choose the sign (once for the whole family, by replacing $K_2(\varepsilon)$ by $-K_2(\varepsilon)$) so that
$\alpha:=\mathrm{ord}\,a\ge\beta:=\mathrm{ord}\,b$. Suppose $\alpha<\infty$ (so also $\beta<\infty$) and let $a^*,b^*$ be the leading coefficients (odd, not in
$H_1$). The $P$-equation of step (3) gives $\mathrm{ord}(e_1-e_2)\ge\min(\mathrm{ord}(e_1-e_2)+1,\alpha+\beta)$, hence $\ge\alpha+\beta$ ($R^{-1}$ exists on
$C^\infty_{\rm even}$). In the $M$-equation of step (5), with $\|f_i\|=O(\varepsilon)$ and Lemma R: $V_{e_2}-V_{e_1}$ has order $\ge\alpha+\beta+1$,
$E(e_2,o_2)-E(e_1,o_2)$ order $\ge\alpha+\beta+2$, and $E(e_1,o_2)-E(e_1,o_1)$ order $\ge1+\beta+\alpha$ (evenness of $E$ in $o$, $D^2E=O(\varepsilon)$, every
$o\in[o_2,o_1]$ has order $\ge\beta$). The left side $\frac12B(a,b)$ has order exactly $\alpha+\beta$ with coefficient $\frac12B(a^*,b^*)\ne0$ by Theorem A
(polynomial case) or Lemma U (general case): contradiction. So $a=0$ formally, and then $e_1=e_2$ formally from the $P$-equation. ∎

## 6. Global statements via symmetry (B8–B11)

### 6.1 Mirror hyperplanes

**Proposition 6.1.** [proved] Let $d\ge3$ and let $K_1\subset\mathbb R^d$ be symmetric in a hyperplane with unit normal $u_0$. If $M_{K_2}\equiv M_{K_1}$ and
$P_{K_2}\equiv P_{K_1}$, then $M_{K_2}(u_0)=P_{K_2}(u_0)$, and consequently: for every maximizer $t$ of $A_{K_2}(u_0,\cdot)$, the section
$S=K_2\cap(u_0^\perp+tu_0)$ satisfies $S|u_0^\perp=K_2|u_0^\perp$, and every face $F_{K_2}(v)$, $v\perp u_0$, meets the plane $u_0^\perp+tu_0$ (a planar
"equator": for strictly convex $K_2$ the shadow boundary in direction $u_0$ is the planar curve $\partial S$).
*Proof.* N110 Thm 2 gives $M_{K_1}(u_0)=P_{K_1}(u_0)$; the conclusion is N110 Thm 1 Steps 1–2, which are pointwise in $u$. ∎
This is a necessary condition only: bodies with a planar equator need not have a mirror. With several mirror normals of $K_1$ one gets several equators;
for a body of revolution this is §6.2.

### 6.2 Bodies of revolution

**Theorem 6.2.** [proved] Let $K_1\subset\mathbb R^d$ be a convex body of revolution about $\ell=\mathbb Re$, and $K_2$ a convex body with
$M_{K_2}\equiv M_{K_1}$, $P_{K_2}\equiv P_{K_1}$.
(a) If $d\ge4$, a translate of $K_2$ is a body of revolution about $\ell$.
(b) If $d=3$, after a translation $h_{K_2}(x)=z(x)+q(x_h)$, where $x_h=x-\langle x,e\rangle e$, $z$ is 1-homogeneous and invariant under rotations
about $\ell$, and $q:e^\perp\to\mathbb R$ is 1-homogeneous and **odd**. The faces $F_{K_2}(\pm e)$ are planar convex sets of constant width $2r_\pm\ge0$
with $h_{F_{K_2}(\pm e)}(y)=r_\pm|y|+q(y)$ ($y\in e^\perp$); thus $F(e)$ and $F(-e)$ are parallel bodies of one another. $K_2$ is a body of revolution
(about a line parallel to $\ell$) iff $q$ is linear iff $F_{K_2}(e)$ (or $F_{K_2}(-e)$) is a point or a disc. In particular a strictly convex $K_2$ is a body
of revolution, and the problem reduces to the one-dimensional problem within coaxial bodies of revolution (open in odd $d$; false in even $d\ge4$, NRZ13).

*Proof.* Every hyperplane through $\ell$ is a mirror of $K_1$; their normals are the unit $u\perp e$. By Prop. 6.1, for each such $u$ there is $t(u)$ with
$F_{K_2}(v)\cap(u^\perp+t(u)u)\ne\emptyset$ for all $v\perp u$. Let $G$ be the full-measure set of $v$ where $h=h_{K_2}$ is differentiable,
$x(v)=\nabla h(v)$ (N110 Thm 1 Step 3). Then $\langle x(v),u\rangle=t(u)$ whenever $v\in G$, $u\perp v$, $u\perp e$.

(a) For independent $v,w\in G$ and unit $u\in\{v,w,e\}^\perp$ (a sphere of dimension $\ge d-4\ge0$), $\langle x(v)-x(w),u\rangle=0$, so
$x(v)-x(w)\in\mathrm{span}\{v,w,e\}$. With $\pi$ the orthogonal projection onto $E=e^\perp$ ($\dim E\ge3$): $\pi x(v)-\pi x(w)\in\mathrm{span}\{\pi v,\pi w\}$.
The algebra of N110 Thm 1 Step 5, run in $E$, gives $a'\in E$ with $\pi x(v)=a'+\lambda(v)\pi v$ for all $v\in G$ off $\mathrm{span}\{\pi v_1,\pi v_2,e\}$
(a null set as $d\ge4$). So $\nabla h'(v)\in\mathrm{span}\{v,e\}$ a.e., $h'=h-\langle a',\cdot\rangle$. For a skew $A$ with $Ae=0$, the rotation field
$Av$ is $\perp v$ and $\perp e$, so $\frac{d}{ds}h'(e^{sA}v)=0$ for a.e. $v$; $h'$ is Lipschitz, hence (Fubini along orbits, continuity) invariant
under all rotations fixing $e$: $K_2-a'$ is a body of revolution about $\ell$.

(b) Coordinates $v=(\sin\phi\cos\chi,\sin\phi\sin\chi,\cos\phi)$, $e=e_3$. The unit $u\perp v$, $u\perp e$ are $\pm e_\chi$,
$e_\chi=(-\sin\chi,\cos\chi,0)$, and $\partial_\chi v=\sin\phi\,e_\chi$. So for $v\in G$: $\partial_\chi h(\phi,\chi)=\sin\phi\,\tau(\chi)$ with
$\tau(\chi)=t(e_\chi)$ (measurable, bounded: $\tau=\partial_\chi h/\sin\phi$ a.e.). By Fubini and Lipschitz continuity in $\chi$, for a.e. $\phi$ and then
by continuity for all $\phi$: $h(\phi,\chi)=h(\phi,0)+\sin\phi\,T(\chi)$, $T(\chi)=\int_0^\chi\tau$, and $T(2\pi)=0$. Hence $h=z+q(x_h)$ with
$z(x)=|x|\,h(\phi(x),0)$ zonal and $q(y)=|y|T(\arg y)$.
*$q$ is odd up to a zonal term.* Fix a horizontal unit $u$ and $w=e\times u$. On the meridian circle $C_u=\{\cos\phi'e+\sin\phi'w\}$,
$h|_{C_u}(\phi')=p_0(\phi')+c\,|\sin\phi'|+c'\sin\phi'$ with $p_0(\phi')=h(|\phi'|,0)$, $c=\frac12(T(\arg w)+T(\arg(-w)))$,
$c'=\frac12(T(\arg w)-T(\arg(-w)))$. The area of $K_2|u^\perp$ is $\mathcal A(p)=\frac12\int_0^{2\pi}(p^2-p'^2)$ (valid for every planar convex body),
and $\mathcal A$ is a quadratic form with $\mathcal A(p+\ell)=\mathcal A(p)$ for linear $\ell=c'\sin$, $\mathcal A(|\sin|)=0$, and polar form
$\int(p_0|\sin|-p_0'|\sin|')=\int p_0(|\sin|+|\sin|'')=2(p_0(0)+p_0(\pi))$ ($|\sin|''=-|\sin|+2\delta_0+2\delta_\pi$). Hence
$P_{K_2}(u)=\mathcal A(p_0)+2c\,(h(e)+h(-e))$, where $\mathcal A(p_0)$ and the width $h(e)+h(-e)>0$ do not depend on $u$. $P_{K_1}(u)$ is the same for
all horizontal $u$, so $c$ is constant: $q(y)+q(-y)=2c_0|y|$. Move $c_0|x_h|$ into $z$; then $q$ is odd.
*Faces.* $h_{F(e)}(y)=\lim_{s\downarrow0}(h(e+sy)-h(e))/s$ (Schneider, *Convex Bodies*, Thm 1.7.2). For horizontal $y$, $q(\pi_h(e+sy))=sq(y)$, and the
corresponding limit for the zonal $z$ exists (as a difference) and equals $r_+|y|$ by rotation invariance and homogeneity. So
$h_{F(e)}(y)=r_+|y|+q(y)$ and, $q$ being odd, the width of $F(e)$ in every horizontal direction is $2r_+$. Same at $-e$.
*Revolution.* If $q=\langle c,\cdot\rangle$ then $h-\langle c,\cdot\rangle=z$ is zonal. Conversely, if $K_2-c$ is of revolution about a line parallel to $\ell$,
then $q-\langle c_h,\cdot\rangle$ is an odd, rotation-invariant, 1-homogeneous function on $e^\perp$, i.e. $0$. (A partner of revolution about a non-parallel
axis would make $M_{K_1},P_{K_1}$ invariant under $SO(3)$, hence constant, and then $K_1$ is a ball by N110 Cor. 2.1.) If $F(e)$ is a disc of radius $r$ and
centre $c$ then $r_+|y|+q(y)=r|y|+\langle c,y\rangle$, and comparing even and odd parts gives $r=r_+$, $q=\langle c,\cdot\rangle$; a point is the case $r=0$. ∎

*Remark 6.3 (the decoration is real on horizontal directions; a $d=3$ route).* [proved] Let $K_Z$ be a body of revolution about $\ell$, $D_0$ a horizontal
disc and $D$ a horizontal planar body of the same constant width $w$ (e.g. a Reuleaux triangle). Then $K_1=K_Z+D_0$ and $K_2=K_Z+D$ have
$M_{K_1}(u)=M_{K_2}(u)$ and $P_{K_1}(u)=P_{K_2}(u)$ for **every horizontal** $u$. *Proof.* $K_i|u^\perp=K_Z|u^\perp+$ (a segment of length $w$ along
$e\times u$), so $P$ agrees. $K_Z\cap u^\perp=K_Z|u^\perp$ (mirror), and the chord of $D$ joining the contact points of its two support lines
perpendicular to $e\times u$ is a double normal of length $w$ in direction $e\times u$, lying in a plane $u^\perp+tu$; that plane meets $K_2$ in a set
containing $(K_Z\cap u^\perp)+$chord, whose projection is all of $K_2|u^\perp$; so $M_{K_2}(u)=P_{K_2}(u)$, and likewise for $K_1$. ∎ For non-horizontal
$u$ they differ: e.g. if $K_Z$ is also centrally symmetric, the mixed areas $V(K_Z|u^\perp,D|u^\perp)$ and $V(K_Z|u^\perp,D_0|u^\perp)$ coincide
($S_{K_Z|u^\perp}$ is even and $h_D$, $h_{D_0}$ have the same even part $\frac w2|y_h|$), so
$P_{K_2}(u)-P_{K_1}(u)=|\langle u,e\rangle|(\mathrm{area}(D)-\mathrm{area}(D_0))<0$ (all bodies of constant width $w$ have perimeter $\pi w$ by Barbier's
theorem, and the disc has the largest area by the isoperimetric inequality). Whether a different zonal part repairs this, i.e. whether $M,P$ of
$K'_Z+D$ can equal those of $K_Z+D_0$, is a one-variable problem in $d=3$ with no analogue in $d\ge4$ (Theorem 6.2(a)). [open]

### 6.4 Zonal first-order data

**Proposition 6.4.** [proved] Let $\varphi$ be odd and zonal about $e$, and $\psi\in C^1(S^2)$ odd with $V_\psi\equiv V_\varphi$.
(a) $\psi$ is zonal about $e$ modulo $H_1$.
(b) If moreover $\varphi=g(\langle\cdot,e\rangle)$, $\psi=\tilde g(\langle\cdot,e\rangle)+\ell$ ($\ell\in H_1$), and $g,\tilde g$ are real-analytic near $0$
(i.e. $\varphi,\psi$ are analytic near the equator $C_e$), then $\psi=\pm\varphi$ mod $H_1$. More generally the conclusion holds whenever $g,\tilde g$ are
$C^\infty$ near $0$ and $g'-\tilde g'$, $g'+\tilde g'$ are each either constant or have a non-zero Taylor coefficient of positive order at $0$.

*Proof.* (a) For horizontal $u$, $\varphi$ is invariant under the reflection in $u^\perp$, so $\partial_u\varphi=0$ on $C_u$ and $V_\varphi(u)=0$; hence
$V_\psi(u)=\int_{C_u}(\partial_u\psi-m_u)^2=0$, so $\partial_u\psi$ is constant on $C_u$. As in Theorem 6.2(b) (now with $\psi\in C^1$),
$\psi(\phi,\chi)=Z(\phi)+\sin\phi\,T(\chi)$; taking $T$ with mean zero, $Z$ is the average of $\psi$ over rotations about $e$, hence $C^1$, so
$Q(y)=|y|T(\arg y)$ is $C^1$ near $y=0$ (it equals $\psi-Z$ near the pole); a 1-homogeneous function differentiable at $0$ is linear. So
$\psi=Z+\langle c,\cdot\rangle$.
(b) For $u$ with $\langle u,e\rangle=s$, $\rho=\sqrt{1-s^2}$, and $\theta_\alpha\in C_u$ with $\langle\theta_\alpha,e\rangle=\rho\cos\alpha$:
$\partial_u\varphi(\theta_\alpha)=g'(\rho\cos\alpha)\langle e,u\rangle$, so $V_\varphi(u)=2\pi s^2\,\mathrm{Var}(G(\rho X))$, $G=g'$, $X=\cos\alpha$ (arcsine
law). With $A=g'-\tilde g'$, $B'=g'+\tilde g'$ (even), $V_\varphi=V_\psi$ gives $\mathrm{Cov}(A(\rho X),B'(\rho X))=0$ for $0<\rho<1$. If $A,B'$ are $C^\infty$
near $0$ with Taylor series $\sum a_ix^{2i}$, $\sum b_jx^{2j}$ and lowest non-constant terms $a_p,b_q$ ($p,q\ge1$), the expansion as $\rho\to0$ starts with
$a_pb_q(c_{p+q}-c_pc_q)\rho^{2(p+q)}$, $c_n=\binom{2n}n4^{-n}$, and $c_{p+q}>c_pc_q$ (Lemma 2.1's Vandermonde bracket): contradiction. So $A$ or $B'$
is constant, i.e. $\tilde g=\pm g+cx$. ∎ [numerical] `beta_majorana.py` checks $c_{i+j}>c_ic_j$ for $1\le i,j\le60$.
The smooth zonal case (flat $A$ or $B'$ at $0$) is open; disjoint-support attempts fail (§7.3).

### 6.5 Centrally symmetric $K_1$

**Proposition 6.5.** [proved] (a) For $\varphi\in C^1(S^2)$ with expansion $\sum\varphi_k$:
$$\int_{S^2}V_\varphi=\sum_k\lambda_k\|\varphi_k\|_{L^2}^2,\qquad\lambda_k=\pi k(k+1)-2\pi k^2P_{k-1}(0)^2,$$
$\lambda_0=\lambda_1=0$, $\lambda_k=\pi k(k+1)$ for even $k$, $\lambda_3=7.5\pi$, $\lambda_5=\frac{735}{32}\pi$, and $\lambda_k\ge\frac58\pi k(k+1)$ for $k\ge2$; so
$\|V_\varphi\|_{L^1}\ge\frac58\pi\|\nabla(\varphi-\mathrm{proj}_{H_0\oplus H_1}\varphi)\|_{L^2}^2$.
(b) (second order, symmetric $K_1$) If $\varphi_1$ is odd with $\varphi_1\in H_1$ (e.g. $K_1(\varepsilon)$ origin-symmetric) and $V_{\varphi_2}\equiv V_{\varphi_1}$
with $\varphi_2\in C^1$ odd, then $\varphi_2\in H_1$. In general $\sum_k\lambda_k\|\varphi_{2,k}\|^2=\sum_k\lambda_k\|\varphi_{1,k}\|^2$: at second order the
odd part of a partner has the same "energy" as that of $K_1$.
*Proof.* (a) $\int_{S^2}\int_{C_u}(\partial_u\varphi)^2\,du=\int_{S^2}\int_{u\perp\theta}\langle\nabla\varphi(\theta),u\rangle^2du\,d\theta=\pi\|\nabla\varphi\|^2$
(the Liouville measure on the unit tangent bundle is symmetric in $(\theta,u)$), and $\frac1{2\pi}\int(D\varphi)^2=\frac1{2\pi}\sum\mu_k^2\|\varphi_k\|^2$ with
$\mu_k=2\pi kP_{k-1}(0)$ (Lemma 1.1); cross terms between degrees vanish by Schur. For odd $k=2j+1\ge3$, $P_{2j}(0)^2=(\binom{2j}j4^{-j})^2\le\frac1{\pi j}$,
so $\lambda_k/(\pi k(k+1))=1-\frac{2kP_{k-1}(0)^2}{k+1}\ge1-\frac{4k}{\pi(k^2-1)}\ge1-\frac{20}{24\pi}>0.73$ for $k\ge5$, while the exact value at $k=3$ is
$\frac{7.5}{12}=\frac58$; for even $k\ge2$ the ratio is $1$. (b) $V_{\varphi_1}=0$, then N110 Lemma 4.6. ∎
[numerical] `bilinear_checks.py top`: $\int V_p$ equals $\sum\lambda_k\|p_k\|^2$ to 13 digits for a random $p$ with degrees $1,2,3,4,5,7$.
*Caveat.* Turning (a) into a local theorem for symmetric $K_1$ in infinite dimensions fails at the remainder: $E$ and the even-part correction $(\star)$
lose derivatives relative to the $H^1$-norm on the left. In finite dimensions Theorem B already covers it.

## 7. Lemma U: evidence and failed routes (B12–B14)

### 7.1 Near zero divisors [numerical]

`code_A/bilinear_checks.py` (real orthonormal spherical harmonics from scipy with an exact derivative formula, checked by finite differences;
exact product quadratures on $S^2$ and on the circles $C_u$; single thread, nice 10). $\kappa_L$ = min of $\|B(a,b)\|_{L^2(S^2)}$ over $a,b\in\mathcal O_L$ by
alternating minimization (for fixed $a$ the minimum over $b$ is a smallest singular value). Local search: the values are **upper bounds**
(e.g. the L²-normalized value found at $L=11$ exceeds the one at $L=9$, impossible for the true minimum). $\kappa_L>0$ for each $L$ is proved (Theorem A).

| $L$ | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
|---|---|---|---|---|---|---|---|---|
| $\|a\|=\|b\|=1$ | 1.283 | 0.253 | 0.050 | 0.0133 | (0.0160) | 0.0115 | (0.0117) | — |
| $\|\nabla a\|=\|\nabla b\|=1$ | 0.107 | 0.0192 | 0.0037 | 0.0020 | 0.0014 | $3.8\cdot10^{-5}$ | $9.4\cdot10^{-6}$ | $2.9\cdot10^{-6}$ |

(`bilinear_kappa.out`; the last three gradient-normalized entries are from 12 starts each, `bilinear_pair.out`, pairs saved in `pair_L13.txt`,
`pair_L15.txt`, `pair_L17.txt`.) For the $L=17$ pair: $\|B(a,b)\|_{L^2}=2.9\cdot10^{-6}$ (max over 300 random $u$ with a finer circle rule:
$2.8\cdot10^{-6}$), while $\|V_a\|=1.33$, $\|V_b\|=1.10$, $\|a\|_{L^2}=0.155$, $\|b\|_{L^2}=0.170$. The two terms of $B$,
$T_1=\int_{C_u}\partial_ua\,\partial_ub$ and $T_2=\frac1{2\pi}Da\,Db$, are each of size $0.05$ and cancel: along every great circle the normal
derivatives of $a$ and $b$ are almost exactly uncorrelated. The degree profiles of the minimizers move to higher degrees as $L$ grows (no visible
convergence to a fixed pair).

Interpretation. Theorem A is exact but quantitatively very weak, and no estimate $\|B(a,b)\|\ge c\|\nabla a\|\|\nabla b\|$ (or with $L^2$ norms) holds
uniformly in $L$; so Lemma U cannot be proved by compactness plus polynomial approximation. The data fit either fast power decay of $\kappa_L$
(localization) or the existence of exact smooth zero divisors. The latter would make second-order uniqueness **false** in $C^\infty$
($\varphi_{1,2}=\frac12(b\pm a)$ would have $V_{\varphi_1}=V_{\varphi_2}$, $\varphi_2\ne\pm\varphi_1$ mod $H_1$) and would be the natural seed for a counterexample
to (U-loc): the odd second-order terms $\psi_{i,o}$ are free at that order (Prop. 3.1(iii)). Deciding which is the most useful next computation:
align the minimizers for increasing $L$ by rotations and test for convergence.

### 7.2 One fixed factor; why $B(a,\cdot)$ is never elliptic

For $a=a_3\in H_3$ (21 choices including a zonal one), the smallest singular value of $b\mapsto B(a_3,b)$ on $\mathcal O_L$ (`bilinear_fixed.out`):
$H^{1/2}$-normalized $0.389,0.254,0.190,0.177,0.138,0.114,0.084,0.072,0.059,0.035$ for $L=5,7,\dots,21,25$ [numerical]; it decays roughly like a power of $L$.
Heuristic explanation [heuristic, not a proof]: for a wave packet $b$ at $(\theta,\xi)$, stationary phase on the circles $C_u$ shows that only
$u=\pm\xi/|\xi|$ contributes, and both terms of $B$ carry the same oscillatory factor, so the principal symbol of $b\mapsto B(a,b)$ is
$\asymp|\xi|^{1/2}\big(\partial_ua(\theta)-m_u\big)$, $u=\xi/|\xi|$, $m_u=\frac1{2\pi}Da(u)$ the mean of $\partial_ua$ on $C_u$. Since
$\partial_ua-m_u$ has mean zero on $C_u$, it vanishes somewhere on every circle: the operator is of real principal type with non-empty characteristic set
for every $a\notin H_1$, never elliptic. Lemma U′ is therefore a global injectivity question for a non-elliptic operator (like the injectivity of a
weighted Radon transform with sign-changing weight), not a Fredholm statement.

### 7.3 Failed routes

- [failed] Coercive or compactness proofs of Lemma U: ruled out by §7.1.
- [failed] Top-degree arguments for smooth or even real-analytic functions: there is no top degree. Even the real-analytic case of Lemma U is open.
- [proved, negative] *Disjoint supports with zonal $a$.* If $\mathrm{supp}\,a\cap\mathrm{supp}\,b=\emptyset$ then $B(a,b)=-\frac1{2\pi}Da\,Db$. With $b$ supported
  in caps of radius $\rho$ about $\pm q$, $Db$ lives in the band $|\langle u,q\rangle|<\sin\rho$, so $Da=0$ on that band would give $B(a,b)=0$. This
  cannot happen for $a=g(\langle\cdot,q\rangle)$ odd zonal vanishing on caps of radius $\rho'>\rho$: here $Da(u)=x\int_0^{2\pi}g'(\sqrt{1-x^2}\cos\alpha)\,d\alpha$,
  $x=\langle u,q\rangle$, and $J(r)=\int_0^rg'(y)(r^2-y^2)^{-1/2}dy=\sum_nc_nm_{2n}r^{-2n-1}$ ($m_{2n}=\int_0^{\cos\rho'}y^{2n}g'$) is real-analytic for
  $r>\cos\rho'$; vanishing for $r\in(\cos\rho,1]$ forces all $m_{2n}=0$, so $g'=0$ and $a=0$. (The general disjoint-support case, with $Da\,Db=0$
  through partial vanishing of both factors, is not settled.)
- [failed] Pair swapping (GV/GSW/RY, `NOTE.md` K4) controls $A$ and $P$ but not $M$; NRZ13 moment matching needs an integer exponent (K4).

## 8. Novelty check

Searched (2026-12-09): OpenAlex works citing NRZ13 (8), ANRY23 (2), GRYZ12 (14); arXiv listings and search for "maximal section(s)" / "inner
section function" with "projection(s)" / "brightness" and "uniqueness" / "determine", 2012–2026; Gardner's *Corrections and Update* v3.0 (Sept 2026),
entry for Problem 8.9. Nothing on Bonnesen's question (U) in odd dimensions, on the second-order pair problem, or on the bilinear form $B$ beyond N110.
Closest: arXiv:2608.29505 (simultaneous section/projection comparison problems), arXiv:2605.00299 (constant non-central sections).
arXiv API queries on 2026-12-09 (newest first): "maximal section", "maximal sections" AND projections, "inner section function", Bonnesen AND convex,
"brightness function" AND section. The only new hits since 2023 are slicing results (arXiv:2611.30144, maximal sections of the cube;
arXiv:2611.07619, maximal sections of $\ell_p$ balls), which concern extremal central sections, not determination of $K$.
- KNOWN: B2 (Majorana 1932 stellar representation; the Cartan product on harmonic polynomials; $\mathbb C[x]/(|x|^2)$ is a domain); Vandermonde's identity;
  N110 inputs (verified there); the planar area formula, Funk injectivity, Aleksandrov/Minkowski background.
- NEW AS FAR AS WE CAN TELL: B1 (as stated for $k\ne l$), B3, B5, B6, B7 (conditional), B8 (a one-line consequence of N110), B9, B10, B11, B13.

## 9. Code index (`code_A/`, all runs `nice -n 10`, single-threaded)

- `beta_majorana.py` → `beta_majorana.out`: exact sympy checks of Lemma 2.1 (odd $k,l\le41$), Prop. 3.3 (rank, product identity, reality),
  and $c_{i+j}>c_ic_j$ ($i,j\le60$). Runtime about 1 min.
- `bilinear_checks.py` (modes `top`, `kappa L…`, `fixed L…`, `pair L…`) → `bilinear_top.out` ((B2)–(B3) for mixed degrees, polarization, the
  integrated identity of Prop. 6.5), `bilinear_kappa.out` ($\kappa_L$ upper bounds, $L\le15$), `bilinear_fixed.out` (§7.2), `bilinear_pair.out`
  and `pair_L{13,15,17}.txt` (§7.1; coefficients in the basis `real_sh`, frame `_ROT`). A first version built harmonic bases from monomials and
  orthonormalized them; that basis is numerically singular beyond degree 13 (condition number $\sim10^{16}$), and it was replaced. The $L\le13$ values
  of both versions agree.
