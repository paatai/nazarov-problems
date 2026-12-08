STATUS: v4 (2026-12-08 04:13 PT) — second pass VERIFIED (hostile audit B + blind reconstruction B): (b_c) YES for EVERY c > 0 (C = 8.1k(c), k(c) = least k with $j_{k,1}>c$); radii $c_n/n$, $c_n\to\infty$, with ratio → 0 (log log loss); star obstructions sharp. First pass (v3): Theorem A, (b) YES for every $c<j_{0,1}$. Open: (a) with a fixed C beyond the wavelength scale. N083 PARTIAL. Claim tags: [proved], [conditional on X], [numerical], [failed], [open].

# Target quasisymmetry-scale — N083 (catalog P034-Q3): at which scale does local quasisymmetry break?

## 1. Source
F. Nazarov, L. Polterovich, M. Sodin, *Sign and area in nodal geometry of Laplace eigenfunctions*, Amer. J. Math. **127**
(2005), no. 4, 879–910; arXiv:math/0402412 (v2). Section 7.2 "At which scale does quasisymmetry break?", p. 31 of the arXiv v2
PDF (TeX `data/src/P034/main.tex`, lines 1602–1624). Theorem numbers follow arXiv v2 (below: NPS).

Verbatim:
> Recall that Theorem 1.5 establishes the existence of a sequence of spherical harmonics $\{f_i\}$ on the 2-sphere
> corresponding to eigenvalues $\lambda_i \to \infty$ and a sequence of discs $D_i \subset \mathbb{S}^2$ such that each $f_i$
> vanishes at the center of $D_i$ and
> $$\frac{\mathrm{Area}(S_+(\lambda_i) \cap D_i)}{\mathrm{Area}(D_i)} \leq \frac{C}{\log \lambda_i}\,.$$
> In our proof, the radii $r_i$ of the discs $D_i$ decay very rapidly as the eigenvalues $\lambda_i$ tend to infinity. It would
> be interesting to explore what is the optimal (that is, the slowest) possible rate of decay of the $r_i$'s for which the
> inequality above is still valid. For instance, can this happen on the wave-length scale $r_i \sim 1/\sqrt{\lambda_i}\;$? Let us
> emphasize that the sequence $r_i$ must converge to zero in view of the fact that spherical harmonics enjoy quasisymmetry
> $$\frac{\mathrm{Area}(S_+(\lambda_i) \cap D)}{\mathrm{Area}(D)} \geq \text{const}(r)$$
> for any disc $D$ of radius $\geq r$ (this follows from [DF1] and [N] since the spherical metric is real analytic).

Here $S_+(\lambda)=\{f_\lambda>0\}$. Catalog: `catalog/papers/P034.md` (P034-Q3); openness: `catalog/openness/C2_nodal.md`
("### P034-Q3", STILL OPEN as of Dec 6, 2026); problem sheet `problems/N083-*/problem.tex`.

## 2. Precise restatement
Conventions. $\mathbb S^2\subset\mathbb R^3$ round unit sphere, $\Delta$ its Laplace–Beltrami operator, $\lambda_n=n(n+1)$, $\mathcal H_n$ =
real spherical harmonics of degree $n$. $B(x,r)$ = closed geodesic disc, $\mathrm{Area}$ = spherical area. For $f\in\mathcal H_n$ and a
disc $D$ put $\mathrm{ratio}(f,D)=\mathrm{Area}(\{f>0\}\cap D)/\mathrm{Area}(D)$. Wavelength: $\lambda_n^{-1/2}\sim 1/n$.

**Question (b) (yes/no, precise).** Do there exist $K\ge1$, $C<\infty$, degrees $n_i\to\infty$, $f_i\in\mathcal H_{n_i}$ and points
$x_i$ with $f_i(x_i)=0$ such that, with $D_i=B(x_i,r_i)$, $K^{-1}\lambda_{n_i}^{-1/2}\le r_i\le K\lambda_{n_i}^{-1/2}$ and
$\mathrm{ratio}(f_i,D_i)\le C/\log\lambda_{n_i}$?

**Refined form (b$_c$).** For which constants $c>0$ is this possible with $r_i\sqrt{\lambda_{n_i}}\to c$?

**Question (a) (open-ended).** Let $\mathcal R$ be the set of sequences $(r_i)$ for which such $f_i,D_i$ exist with a fixed $C$.
Determine the slowest admissible decay; in particular, is $r_i\sqrt{\lambda_{n_i}}\to\infty$ possible? Is $r_i=\lambda_i^{-\gamma}$,
$\gamma<1/2$, possible?

**Local (rescaled) form.** Put $F(y)=f(\exp_x(y/n))$, $|y|\le cn r$. Then $F$ solves $\Delta_{g_n}F+\frac{\lambda_n}{n^2}F=0$ with
$g_n\to$ Euclidean; at radius $r=c/n$ this is (up to $O(n^{-2})$ metric errors) the Helmholtz equation $\Delta F+F=0$ on $B(0,c)$,
i.e. the Schrödinger equation $\Delta F+qF=0$ on $\mathbb D$ with $q\approx c^2$ (NPS §3). Question (b$_c$) asks whether such
local solutions, coming from degree-$n$ harmonics (so their doubling exponent is $\lesssim n$), can have positive area fraction
$\le C/\log n$ on $B(0,c)$.

**What holds at larger scales.** Fixed radius: $\mathrm{ratio}\ge\mathrm{const}(r)>0$ (DF + Nadirashvili, real-analytic metrics), so
$r_i\to0$ is forced. Every scale: $\mathrm{ratio}\ge a/(\log\lambda\sqrt{\log\log\lambda})$ (NPS Thm 1.4). So for every admissible
sequence the ratio is between $a/(\log\lambda\sqrt{\log\log\lambda})$ and $C/\log\lambda$; the question is only about the scale.

## 3. Known results (exact statements)
- **(K1) NPS Thm 1.4** (compact connected surface, $C^\infty$ metric $g$, $\Delta_gf+\lambda f=0$, $\lambda\ge3$): if $\{f>0\}$
  meets $\frac12D$ (metric disc, radius below injectivity radius) then $\mathrm{ratio}\ge a/(\log\lambda\sqrt{\log\log\lambda})$,
  $a=a(g)>0$. Footnote 2 (p. 3): for radii $<(\lambda\log\log\lambda)^{-1/2}$ the bound is $a/\log\lambda$.
- **(K2) NPS Thm 1.5** (sharpness, $\mathbb S^2$): there are $f_i\in\mathcal H_{N_i}$ and discs $D_i$ centred at zeros of $f_i$ with
  $\mathrm{ratio}\le C/\log\lambda_i$. Scale in the proof (§6.2): $D_N=\{|x_1+ix_2|<\delta_N\}$ with $\delta_NM_N<\kappa_N$, where
  $M_N\ge\sum_j|\alpha_{jN}|$ and $\alpha_{jN}$ are the coefficients of the polynomial $P_N$ of Thm 6.1; since $\max_{\mathbb D}|P_N|\approx
  \exp(N^{c})$, the proof gives $r_i\lesssim\exp(-\lambda_i^{c})$ (my reading; NPS only say "very rapidly").
- **(K3) NPS Thm 2.2 / Thm 1.8 / Thm 6.1** (harmonic functions in $\mathbb D$): $u$ harmonic, $u(0)=0$ $\Rightarrow$
  $\mathrm{Area}(\{u>0\})\ge c_0/\log\beta^*(\mathbb D,u)$, $\beta^*=\max(\beta,3)$, $\beta(D,u)=\log(\max_D|u|/\max_{\frac12D}|u|)$.
  Nadirashvili constant $\mathcal N_d\asymp1/\log d$. Sharpness: polynomials $P_N$, $\deg P_N=N$, $P_N(0)=0$,
  $\mathrm{Area}(\{\mathrm{Re}P_N>-\frac12\}\cap\mathbb D)\le c/\log N$, built from an entire $E$ with $|E|\le c_4$ off the
  half-strip $\Pi_+=\{x\ge0,|y|\le\pi/2\}$ and $|E-e^{e^z}|\le c_4$ on $\Pi_+$ (NPS (6.2)–(6.3)).
- **(K4) NPS Thm 3.2, Lemma 3.3** (Schrödinger, $\Delta F+qF=0$ in $\mathbb D$, $q$ smooth, $\|q\|_\infty<\varepsilon_0$, $F(0)=0$,
  $\beta(F)=\sup_{D\subset\mathbb D}\beta(D,F)$): $\mathrm{Area}\{F>0\}\ge c/(\log\beta^*\sqrt{\log\log\beta^*})$ and
  $\mathrm{Area}\{F>0\}\ge c_4(\log\beta^*)^{-1-c_2\|q\|}$. At radius $c\lambda^{-1/2}$ ($c$ small) this gives
  $\mathrm{ratio}\ge a(\log\lambda)^{-1-Cc^2}$: **no obstruction** to $C/\log\lambda$ at wavelength scale. Conversely, a ratio
  $\le C/\log\lambda$ forces $\beta^*\ge\exp(c(\log\lambda)^{1-o(1)})$ in the rescaled disc.
- **(K5) Donnelly–Fefferman doubling** (Invent. Math. 93 (1988); NPS Thm 4.1 for surfaces): $\beta(D,f_\lambda)\le a\sqrt\lambda$
  for every metric disc $D$ (smooth metric). On $\mathbb S^2$, $f\in\mathcal H_n$ has $\beta(D,f)\le Cn$.
- **(K6) Fixed-scale quasisymmetry**: real-analytic $g$, fixed ball $D$: $\mathrm{ratio}\ge a$ for $\lambda>\Lambda(D,g)$ (DF 1988,
  p. 182; with Nadirashvili, Ann. Inst. Fourier 41 (1991)). Smooth surfaces: announced by Logunov–Nazarov (cited "to appear" by
  Muirhead–Wigman 2026; not checked).
- **(K7) Nodal density / inradius.** Every nodal domain has inradius $\le\rho_1\lambda^{-1/2}$ (Brüning; used in NPS §5). Explicit
  form on $\mathbb S^2$ (Green's identity / domain monotonicity): if $f\in\mathcal H_n$ and $f<0$ on a closed cap $B(x,r)$ then
  $\lambda_1^{\rm Dir}(B(x,r))\ge\lambda_n$; since $\lambda_1^{\rm Dir}(B(x,r))=j_{0,1}^2r^{-2}(1+O(r^2))$, $j_{0,1}=2.4048\ldots$,
  this forces $r\le j_{0,1}\lambda_n^{-1/2}(1+o(1))$. Lower bound on inradius on surfaces $\ge c\lambda^{-1/2}$ (Mangoubi,
  Canad. Math. Bull. 51 (2008), as recalled; not needed here).
- **(K8) Higher dimensions** (context only): Mangoubi, Comm. PDE 33 (2008): ratio $\ge C\lambda^{-(n-1)/2}$ on balls centred on the
  nodal set, $n\ge3$. Chanillo–Logunov–Malinnikova–Mangoubi, J. Differential Geom. 126 (2024): every component $\Omega$ of
  $B_{2r}\setminus Z$ meeting $B_r$ has $|\Omega|\ge c\min(\lambda^{-n/2},r^n/(\sqrt\lambda\log\lambda)^{n-1})$ (single components, much
  weaker than (K1) for the whole positivity set).
- **(K9) Random case** (context): Muirhead–Wigman, arXiv:2604.22567 (2026): random spherical harmonics are sign-balanced at small
  scales (typical, not extremal behaviour).
- **(K10) Classical tools.** Mehler–Heine: $P_n(\cos(x/n))\to J_0(x)$ uniformly on compact subsets of $\mathbb C$ (Szegő, Orthogonal
  Polynomials, Thm 8.1.1). Ferrers functions: $P_n^{-j}(\cos\vartheta)=\tan^j(\vartheta/2)\,{}_2F_1(-n,n+1;1+j;\sin^2\frac\vartheta2)/j!$
  (DLMF 14.3.1), and $P_n^{-j}(\cos\vartheta)e^{\pm ij\varphi}\in\mathcal H_n\otimes\mathbb C$ for $0\le j\le n$ (DLMF 14.9.3).
  Vekua/Riemann representation of solutions of $\partial_z\partial_{\bar z}u+qu=0$ with analytic $q$ (Vekua, *New methods for
  solving elliptic equations*, 1967); for the sphere in stereographic coordinates the Riemann function is the complexified
  zonal harmonic $P_n(\cos d)$.

## 4. Case split (radius $r=c\lambda^{-1/2}$ unless stated)
- **(S1) $c\le(\log\log\lambda)^{-1/2}$** ("microscopic"): lower bound $a/\log\lambda$ known (K1 footnote). Upper bound needed.
- **(S2) $0<c<j_{0,1}$ fixed**: lower bound $a(\log\lambda)^{-1-Cc^2}$ / $a/(\log\lambda\sqrt{\log\log\lambda})$. Upper bound needed.
  A "single positive vein" picture (NPS half-strip) is not excluded by (K7) as long as the zonal background stays negative.
- **(S3) $j_{0,1}\le c\le2j_{0,1}$**: a negative zonal-type background is impossible on the whole disc (K7); a single vein of
  vanishing width is still not excluded by (K7) (the two half-discs beside it have radius $\approx c/2<j_{0,1}$).
- **(S4) $c>2j_{0,1}$ fixed**: by (K7) the positive set must be $j_{0,1}\lambda^{-1/2}(1+o(1))$-dense in the disc, so any example needs
  $\gtrsim c^2$ asymmetric cells at once ("multi-cell").
- **(S5) $c=c_i\to\infty$** (question (a) beyond the wavelength): same as (S4) with a growing number of cells.

## 5. Forbidden / false routes
- **(F1) Naive transplantation fails** [failed, by inspection]: replacing $z^j$ in the NPS polynomial by the degree-$n$ harmonic
  $\approx z^j(1+O(n^2|z|^2))$ and estimating the error termwise gives an error $\gtrsim c^2\sum_j|\alpha_j|/j\approx\exp(N^{c})$ at
  radius $c/n$, versus a sign margin $O(1)$. This is the "Bessel modes differ by $O(1)$" difficulty of the catalog; any
  argument must exploit cancellation (it does exist: see C2 below).
- **(F2) The straight-segment transmutation estimate fails**: $u(z)-2\mathrm{Re}f(z)$ is an integral of $f$ along $[0,z]$ against
  a bounded kernel, but $[0,z]$ enters the region where $|f|\approx\exp(c\,e^R)$; one must deform the contour (C1–C2).
- **(F3) Lower bounds of NPS type cannot decide (b)**: (K4) at wavelength scale is $\ge a(\log\lambda)^{-1-Cc^2}$, below
  $C/\log\lambda$.
- **(F4) No sign-definite background beyond $j_{0,1}$**: an eigenfunction cannot be $<0$ on a closed cap of radius
  $>j_{0,1}\lambda^{-1/2}(1+o(1))$ (K7); a construction "$-(\text{background})+(\text{thin vein})$" with background negative on the
  whole disc is limited to $c<j_{0,1}$, and any single-vein construction to $c\le2j_{0,1}(1+o(1))$.
- **(F5) Superposing rotated copies** of a one-cell example does not give multi-cell examples: a one-cell example of degree $n$
  is of size $\exp(n\log n)$-times larger at distance $\gg1/n$ from its centre.
- **(F6) Numerics** at accessible $n$ cannot see $1/\log\lambda$ asymptotics; they can only test the sign mechanism.
- **(F7) Smooth background $+$ thin veins is capped at $j_{0,1}$**: if the wavelength-rescaled harmonics converge off the veins to a
  function extending to a solution of $\Delta b+b=0$ across them, then $b\le0$ on the whole disc and $c\le j_{0,1}$ (constructor_A §6,
  constraint (ii)). Beyond $j_{0,1}$ the off-vein limit must jump or kink across the veins.
- **(F8) The centre condition is not the difficulty** beyond $j_{0,1}\lambda^{-1/2}$: an uncentred example at radius $2r$ gives a centred
  one at radius $r$ with $4C$ (constructor_A Lemma 6.1).

## 6. Claim ledger
| id | claim | tag | where |
|---|---|---|---|
| C1 | Transmutation identity: for a complex polynomial $p$, $\deg p\le n$, $p(0)\in\mathbb R$, the function $T_n[p]=p(0)P_n(\cos\vartheta)+2\mathrm{Re}\sum_{j\ge1}p_jz^j{}_2F_1(-n,n+1;1+j;\frac{|z|^2}{1+|z|^2})$ ($z$ stereographic) is in $\mathcal H_n$ and $T_n[p](z)=2\mathrm{Re}\,p(z)-p(0)P_n(\cos\vartheta)-2\mathrm{Re}\int_\gamma\partial_tR_z(t)\,p(t)\,dt$ for every path $\gamma$ from $0$ to $z$, $R_z(t)=P_n\big(\frac{1-|z|^2+2t\bar z}{1+|z|^2}\big)$ | [proved], audit pending; [numerical] check | constructor_A §2 |
| C2 | **Answer to (b): YES.** For every $c\in(0,j_{0,1})$ and $n\ge n_0(c)$ there is $u_n\in\mathcal H_n$ vanishing at the north pole $\mathbf n$ with $\mathrm{ratio}(u_n,B(\mathbf n,r))\le17/\log n\le35/\log\lambda_n$ for every $r\le c/n$ ($u_n$ depending on $r$). $u_n$ is NPS's own transplanted example at $\delta\approx c/n$; the new content is the contour-deformation estimate | [proved], audit pending | constructor_A §3–4 |
| C3 | Proposition B ($f\not\equiv0$ is not $\le0$ on a closed cap of radius $>\vartheta_{n,1}$, $\vartheta_{n,1}\le j_{0,1}\lambda_n^{-1/2}$) and the single-vein obstruction (F4) | [proved], audit pending | constructor_A §5 |
| C3' | Lemma 6.1 (centring is free beyond $j_{0,1}\lambda^{-1/2}$), (F7) | [proved], audit pending | constructor_A §6 |
| C4 | (S3)–(S5): is $c\ge j_{0,1}$, or $c_i\to\infty$, possible? Missing lemma (L$_K$); concrete sub-lemma V (NPS-type entire approximants of slit-disc data; would give every $c<\pi$, and $c<j_{m/2,1}$ with $m$ veins) | [open] | constructor_A §6 |
| N1 | Sign mechanism of C2 at $n=480$: $u\approx-P_n(\cos\vartheta)$ off the vein despite $10^{21}$-fold cancellation; threshold at $c=j_{0,1}$ | [numerical] | constructor_A §7, `code_A/` |
| B1 | Jump function: $S=\chi s+(1-\chi)\mathrm{sgn}\,\mathrm{Im}\zeta-v$, $s=\mathrm{erf}(-2iA\sinh\frac\zeta2)$, $\bar\partial$-glued (NPS-style) entire, $S(\bar\zeta)=-\overline{S(\zeta)}$; $\lvert\zeta\rvert\lvert S-\mathrm{sgn}\,\mathrm{Im}\zeta\rvert\le(2.2e^{-2A^2}+4.9e^{-3A^2})/A$ for $\lvert\mathrm{Im}\zeta\rvert\ge\frac\pi2$; bounded crossing at the pinch; Taylor bound for products $S_k$ | [proved], audit pending | constructor_B §2 |
| B2 | **(b$_c$) beyond $j_{0,1}$: every $c<j_{1,1}=3.8317$.** For $n\ge n_0(c)$, $r\le c/n$: $u=T_n[f_n]$, $f=i\zeta S(\zeta)$, $\zeta=\frac12\log n\cdot t/\tan\frac r2$, has $u(\mathbf n)=0$ and $\mathrm{ratio}(u,B(\mathbf n,r))\le4.04/\log n\le8.1/\log\lambda_n$. Kinked background $\approx-2\lvert\mathrm{Im}\zeta\rvert F_{n,1}$, rescaled $\propto-\lvert J_1(\lvert Y\rvert)\sin\varphi\rvert$ (consistent with constraint (ii)/(F7)) | [proved], audit pending | constructor_B §3 |
| B3 | **(b$_c$) for every $c>0$.** $k$ diameters ($f=i\zeta^kS_k$, $S_k=(-1)^{k-1}\prod_lS(e^{-i\pi l/k}\zeta)$): every $c<j_{k,1}$ with $\mathrm{ratio}\le4.04k/\log n$; hence $C=8.1k(c)$, $k(c)=\min\{k:j_{k,1}>c\}\le\max(1,\lceil c\rceil)$. Realizes C4's "$c<j_{m/2,1}$ with $m$ veins" for even $m$ without sub-lemma V | [proved], audit pending | constructor_B §4 |
| B4 | Radii beyond the wavelength: there are $c_n\to\infty$ (iterated-log growth) with $\mathrm{ratio}(u_n,B(\mathbf n,c_n/n))\le4.04\log\log n/\log n\to0$, $u_n(\mathbf n)=0$. Not with a fixed $C$ (our $C\asymp c_n$) | [proved], audit pending | constructor_B §4 |
| B5 | Obstructions: Barta-type lemma ($f\le0$ on connected open $\Omega$ ⇒ $\lambda_1^D(\Omega)\ge\lambda_n$); star obstruction $c\le w/\sin\frac\alpha2+j_{\pi/\alpha,1}(1-\frac{c^2}{6n^2})^{-1}$ for positive sets in $w$-neighbourhoods of rays with largest gap $\alpha\le\pi$ ⇒ thresholds $j_{k,1}$ of B3 sharp for their sign patterns | [proved], audit pending | constructor_B §5 |
| B6 | Fixed ($n$-independent $L^1$-limit) backgrounds: $\lvert\{b>0\}\rvert>0$ ⇒ ratio $\not\to0$; smooth $b$ with $\Delta b+b=0$ ⇒ $c\le j_{0,1}$ or $b\equiv0$. Route "non-sign-definite fixed background" | [failed] (proved obstruction) | constructor_B §5 |
| B7 | Question (a) with fixed $C$ at $c_n\to\infty$ (needs veins of rescaled width $O(1/\log n)$ on a $j_{0,1}$-dense network; missing lemma L$_{\rm grid}$); $K$-dependent lower bound at radius $K/n$; Conjecture B.1 (min ratio $\asymp\min(1,K/\log n)$, weak evidence) | [open] | constructor_B §6 |
| NB1 | Sign mechanism of B2/B3, certified ball arithmetic ($k=1$: $n=600$, $2000$; $k=2$: $n=600$): $u<0$ off the strips and $\approx$ kinked background for $c$ up to $j_{1,1}$ resp. $j_{2,1}$, positive values off the strips just beyond | [numerical] | constructor_B §7, `code_B/` |
