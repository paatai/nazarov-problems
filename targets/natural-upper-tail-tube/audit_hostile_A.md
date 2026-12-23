Curated by Paata Ivanisvili

# Hostile audit A — `natural-upper-tail-tube/constructor_A.md` (529 lines, md5 c71ebba5300e75de06215c4a565ad891, checked)

Auditor: fresh to this target. Read: `targets/ROLES.md`; the report (all 529 lines) and its numerics; the plan `targets/NATURAL_SPEED_BRIEF.md`; the quoted statements in
`rm-upper-tail/constructor_A.md` (§§1–5), `kostlan-lower-tail/constructor_A.md` §9, `nodal-concentration-bf/constructor_B.md` §§7, 8, 10, `analytic-upper-tail/constructor_A.md` §7,
`rm-lower-tail/constructor_A.md` §§0, 1, their `AUDIT.md` files, and items (1)–(24) of the N095 sheet. Not read: any `blind_*` file of this folder and the three sibling folders.

## 0. Overall verdict: **VALID WITH FIXES** (one missing half-sentence in the proof of Theorem 4; the rest is credit and wording)

I found no gap and no false step. All constants are chosen in a consistent order, every bound is uniform in the number of points, cells and boxes, and no use of a cited theorem goes beyond its real
statement. The chain Lemma 3.1, Lemmas 4.5–5.2 → Theorem 1 → Theorems 2, 3, 4 is complete and essentially self-contained. For $m=2$ it settles part (a) of the sheet, at the speed $R^2$ and at every level, for the fields $q*W$ with $q$
holomorphic in a tube and $\int e^{-b|\xi|}|\hat q|^{-2}<\infty$. A second reader, who had not seen this file, recomputed every inequality of §§0–6, 8, 9 and 11 of the report on request and reached the same verdict (no gap, no fix).

| item | verdict |
|---|---|
| §1: (E1), (E2), (E3), the non-example | VALID |
| §2: (F1)–(F3), (BTIS), (Sep), Lemma 2.1 | VALID |
| **Lemma 3.1** (density of $(F,\nabla F)$ at all finite point sets) and its remarks | VALID; the exponent is sharp for $m=1$ (§3.2) |
| Lemmas 4.1 (collar), 4.2 (stability), 4.3 (peaks), 4.4 (smallest face), (4.1) | VALID |
| **Lemma 4.5** (half of the peaks are low) | VALID |
| **Lemmas 5.1, 5.2** (averaging; choice of $k\asymp\kappa^{1/d}$ points) | VALID |
| **Lemma 6.1** (Kac–Rice as an inequality), Lemma 6.2 (joint suprema) | VALID |
| **Theorem 1**, $2\le d\le m$ and $d=1$ | VALID |
| **Theorem 2** ((OBT) for $m=2$); Remark 7.1 (not used) | VALID; the remark is correct |
| Lemmas 8.1, 8.2, 8.3; Lemma 8.4 (cited) | VALID |
| **Theorem 3** (§9, all steps), Remarks 9.1, 9.2 | VALID |
| **Theorem 4** | VALID WITH FIX F1 |
| **Corollary 5** | VALID |
| **Proposition 6** | VALID; its hypothesis can be weakened to $\hat q\ne0$ a.e. (S1 in §6) |
| **Theorem 7** (algebraic zeros) | VALID |
| §§12–14 (comments on the plan, open problems, numerics) | correct; nothing there is used in the proofs |
| §15 (literature) | novelty claims stand; credit must be corrected (F2, F3) |
| §16 (sheet text) | statements correct; replaced by `code_audit_A/n095_text.tex` |

## 1. Fixes

- **F1 (proof of Theorem 4, one half-sentence).** Lemmas 4.3 and 4.4 are applied there to cubes and faces of side $h_1=h_0/n_1$, but the almost sure regularity was recorded in §9 Step 2 only for $h_0\mathbb Z^m$. Add: "By
  Lemma 2.1, almost surely $f\ne0$ on $h_1\mathbb Z^m$ and $\nabla(f|_\Pi)\ne0$ on $Z(f|_\Pi)$ for each of the countably many coordinate planes $\Pi$ through points of $h_1\mathbb Z^m$; note $h_1\mathbb Z^m\supset h_0\mathbb Z^m$."
- **F2 (literature, §15).** McAuley's Corollary 2.5 has, for $m\ge3$, an arm-decay hypothesis (his Theorem 2.4(3), (4)), which fails for $|\ell|\le\ell_c$, in particular at $\ell=0$ when $\ell_c>0$. As written ("gives
  $O(R^{-N})$ for every $N$, for covariances decaying faster than every power") the sentence is correct only for $m=2$. The sheet's item (12) already has the right wording.
- **F3 (credit, §15).** Four sources are missing. (a) Basu–Dembo–Feldheim–Zeitouni [BDFZ20], Theorem 1.1: for $m=1$, two-sided exponential concentration at the speed of the volume under analyticity in a strip; their example
  $r(t)=1/(1+t^2)$ is the case $m=1$ of the covariance $(1+|x|^2)^{-(m+1)/2}$ of (E1). Theorem 3 is the analogue for $m=2$. Their introduction names the natural route (tail or moments of the count through lower bounds for determinants of nearly singular covariance
  matrices), says that the accuracy needed "seems out of reach", and bypasses it by complex analysis. Lemma 3.1 is a determinant bound of that kind, so this must be quoted. (b) $\tanh(\alpha\zeta)$ is the Blaschke factor of a strip, and products of such factors times a window are the classical extremal functions of
  interpolation in a strip (dimension one; Sugihara 2003). In several variables compare the products of Gleason distances in Berndtsson–Chang–Lin, Trans. AMS 302 (1987), Theorem 1. (c) In dimension one the bound is an identity for the kernel $\operatorname{sech}$: $\det[\operatorname{sech}(u_i-u_j)]=\prod_{i<j}\tanh^2(u_i-u_j)$ (Cauchy's determinant). (d) For $m\ge2$ the nearest tail bound for a count in a fixed cube is that of Tonelli-Cueto–Tsigaridas (2024) for zeros of random polynomial systems, $e^{-ck^{1/m}}$. See §7.
- **F4 (wording, optional).** Theorem 4 says that $R^3$ is "the natural speed" for $m=3$, but Proposition 6 gives the lower bound $e^{-CR^m}$ only for $N_S$, not for $N^{\ge\delta}$. Either say "the speed of the volume", or add S2 (§6), which
  proves the lower bound for $N^{\ge\delta}$ too.

No fix changes a statement or a constant.

## 2. What the proof does, in the auditor's words

One cell $\sigma$ of side $\le h_0\ll R_0$ with $\kappa$ peaks (critical points in different nodal domains), on the event that the complex supremum $M_\sigma$ is at most $e^{c_3\kappa^{1/d}}$. (i) Taylor polynomials + Milnor: at every
scale $\rho$ half of the $n$ peaks in a $\rho$-ball have $\log(M/|F|)\ge\frac1{20}n^{1/d}\log(R_0/\rho)$. (ii) Double counting over dyadic scales: the average of $G=\log(M/|F|)$ is $\gtrsim\kappa^{1/d}$ and dominates $\kappa^{1/d}$ times the average pair energy
$\log(1/|x-y|)$. (iii) So $k=\lceil\theta\kappa^{1/d}\rceil$ random peaks have $\sum G-B\sum\mathsf L\ge c_Sk\kappa^{1/d}$. (iv) The expected number of such $k$-tuples is computed with the density bound of Lemma 3.1, whose pair terms cancel exactly
against the constraint. (v) $k\cdot\kappa^{1/d}\asymp\kappa^{2/d}$. Nothing here uses independence, so the same computation runs for all cells of a $D_1$-separated family at once; $D_1$ is chosen after $c_S$.
This is why the exponent is $2/d$: the pair energy costs $k^2$, the gain is $k\kappa^{1/d}$.

## 3. Line-by-line check

### 3.1 §§1, 2
(E1): $\operatorname{Re}(1+z\cdot z)=1+|x|^2-|y|^2\ge(1-\tau^2)(1+|x|^2)$; $|w^{-\gamma}|=|w|^{-\gamma}$ on the principal branch; $(1+|x|)^2\le2(1+|x|^2)$. The formula for $\hat q$ is right, Fubini needs exactly $\gamma>m/2$. On $t\in[\frac s2,\frac s2+1]$ ($s=|\xi|\ge1$) the convex
function $t+\frac{s^2}{4t}$ is $\le\max(s,\,\frac s2+1+\frac{s^2}{2s+4})\le s+1$. ✓. (E2), (E3), non-example ✓. (H) and (L) are compatible only if $b\ge2\tau$, which plays no role.
Special case worth quoting: $q=c(\frac14+|x|^2)^{-(m+1)/2}$ has $\hat q=c'e^{-|\xi|/2}$ and covariance const$\cdot(1+|x|^2)^{-(m+1)/2}$; so the planar field with covariance $(1+|x-y|^2)^{-3/2}$ is covered.

(F1)–(F3) are [RU] Lemmas 2.1, 2.3 with (B2$^\tau$)$_m$, 2.4, quoted exactly. (Sep): $((D2^{n+1}+\frac D2)/(\frac D2))^m=(2^{n+2}+1)^m\le5^m2^{nm}$ ✓.
Lemma 2.1: (ii) volume $\ge c\epsilon^d$ against expected volume $C(K\epsilon)^{d+1}$; (iii) the set $\{|r|\le\epsilon^{1/2},|z|\le\epsilon\}$ has volume $\asymp\epsilon^{d-1/2}$, and on it $|\nabla u|\le|D^2u(x_0)z|+CK|x-x_0|^2\le CK\epsilon$ since $|x-x_0|^2\le2\epsilon$; expected volume
$C(K\epsilon)^d$; quotient $CK^d\epsilon^{1/2}$ ✓ (also for $d=1$, where $z$ is absent). First $\epsilon\to0$, then $K\to\infty$ ✓.

### 3.2 Lemma 3.1 — VALID
*Step 1.* $\frac{d}{dr}H(x+iry)=\sum_kiy_k\partial_{x_k}H(x+iry)$ for holomorphic $H$; the integral of a derivative of a function that is $O((1+|x|)^{-m-1})$ with its gradient vanishes. So $\hat h(\xi)=\int h(x+iy)e^{-i\xi\cdot x+\xi\cdot y}dx$, and
$y=-\frac b2\frac\xi{|\xi|}$ gives $|\hat h|^2\le e^{-b|\xi|}\mathcal N(h)^2$: exactly the weight in (L). $\hat g=\hat h/\hat q$ is Hermitian, so $g$ is real; $q*g=h$ in $L^2$ and both sides are continuous ✓. The decay constant $C_h$ depends on the points but does not enter the bound ✓.
*Step 2.* $|\sinh\zeta|^2=\sinh^2u+\sin^2v$, $|\cosh\zeta|^2=\sinh^2u+\cos^2v$, so $|\tanh\zeta|\le1$ iff $|v|\le\frac\pi4\pmod\pi$; $\alpha\cdot\frac b2=\frac\pi4$ and $\alpha b=\frac\pi2$ ✓. $\psi_{ij}$ has a double zero at $x_i$ (indeed on a hyperplane), $\psi_{ij}(x_j)>0$ ✓.
$\mathcal N(h_{j,l})\le\Pi_j^{-1}e^{b^2/4}\int(1+|x|+b)e^{-|x|^2}dx$ uniformly in $n$ ✓ — this is where $|\psi_{ij}|\le1$ on the *closed* strip of half-width $b/2$ is needed.
*Step 3.* Rows = functionals, columns = test functions; the entry with row point $x_i$ and column index $j>i$ vanishes; the diagonal block $j=i$ is $\begin{pmatrix}1&0\\ *&I\end{pmatrix}$, because $\partial_{l'}[(z-x_j)_lh_{j,0}](x_j)=\delta_{ll'}h_{j,0}(x_j)$. Determinant $1$ ✓.
$\det(\langle v_a,g_b\rangle)=\langle\bigwedge v_a,\bigwedge g_b\rangle$, Cauchy–Schwarz in $\Lambda^NL^2$, Hadamard ✓. In the exponent: $\det\operatorname{Cov}\ge\prod_j(C_g\Pi_j^{-1})^{-2(1+|I_j|)}$, density $\le(\det\operatorname{Cov})^{-1/2}\le\prod_j(C_g\Pi_j^{-1})^{m+1}$ because each
factor is $\ge1$ ✓, and $\Pi_j^{-(m+1)}=\exp(2(m+1)\sum_{i<j}\mathsf L)$ ✓. $C_D$ depends on $m,b,I_b$ only: no dependence on $n$, on the positions, or on $\tau$.
*Remark (iii).* $\tanh r=\frac{(1-e^{-r})(1+e^{-r})}{1+e^{-2r}}\ge1-e^{-r}\ge\frac r{1+r}$ ✓.
*Sharpness test.* For $n$ collinear points at scale $\epsilon$ the exact order of $\det\operatorname{Cov}(F,\nabla F)$ is $\epsilon^{(m+3)n(n-1)}$ (count: degrees $0,\dots,2n-1$ along the line, $0,\dots,n-1$ shifted by one in each transversal direction, minus one per derivative; confirmed
numerically, §8). The lemma gives $\epsilon^{2(m+1)n(n-1)}$: consistent for every $m$, and equal for $m=1$. So the lemma cannot be improved in dimension one and has no hidden violation for clusters.

### 3.3 §4 — VALID
*4.1.* While $|s|<\mu$ the solution stays in the compact set $\{|x-p|\le r|s|/\mu,\ |u|\le|s|\}$, on which $|\nabla u|\ge\mu/r$; flows of a $C^1$ field are injective; invariance of domain ✓. *4.2.* $\partial\Phi(\Gamma\times[-s_0,s_0])\subset\Phi(\Gamma\times\{\pm s_0\})$ because $\Phi$ of the open cylinder is open ✓.
*4.3.* $D_\Gamma\subset\operatorname{conv}\Gamma$; $\Omega_\Gamma$ is the nodal domain touching $\Gamma$ from inside; $|u|$ has an interior maximum on it, a critical point in $Q$. Injectivity: if $\Omega_\Gamma=\Omega_{\Gamma'}$ then $\Gamma'\subset D_\Gamma$ and $\Gamma\subset D_{\Gamma'}$, while $E_\Gamma\cup\Gamma$ is connected, unbounded and misses $\Gamma'$ ✓.
$\Omega_\Gamma$ may have holes; this is harmless.
*4.4.* I checked the three ways this could fail: a component that touches only the boundary of the union (it still meets some $\partial Q$); a component through a vertex (excluded a.s.); two components charged to the same pair $(\tau,\Lambda)$ (impossible, $\Lambda\subset\Gamma$). A face
shared by several cubes is one element $\tau$ ✓. So components that meet walls through faces of any dimension $1,\dots,m-1$ are all covered, each exactly once, and no recursion over faces is needed.
*(4.1).* The disc of radius $R_0$ about $x\in\sigma_+$ in a real direction lies in $\mathcal U(\sigma)\subset T_{\tau/2}$ ✓.
*4.5.* (a) The remainder is $\le\frac{16}{15}M_*(\rho/R_0)^{D+1}<\tau'$. $X$ is defined by two inequalities of total degree $\le D+2$; Milnor's Theorem 3 ($f_i\ge0$, $d=\sum\deg f_i$, rank $H^*\le\frac12(2+d)(1+d)^{m-1}$, Čech cohomology, so it bounds the number of components; statement compared with its verbatim quotation in Goodman–Pollack, Discrete Comput. Geom. 1 (1986), p. 220)
gives $\frac12(4+D)(3+D)^{d-1}$ per sign, together $\le(4+D)^d\le(5D)^d$ iff $D\ge1$ ✓. Only "different nodal domains" is used here, only "critical point" in (b). (b) $\frac12\cdot\frac{2M_*}{R_0^2}(2\rho)^2=4M_*\rho^2/R_0^2$ ✓. (c) $D\ge1$: $(5D)^d\le\frac n2$;
$\log4=\frac12\log16\le\frac12(D+1)\log\frac{R_0}\rho$; $D+1>\frac15(\frac n2)^{1/d}\ge\frac1{10}n^{1/d}$ ✓. $D=0$: $n<2\cdot5^d$, $n^{1/d}<10$ ✓. The constant $\frac1{20}$ is right for all $d\ge2$, $n\ge2$. The statement is for the *given* finite set $Y$, which is what §5 needs.

### 3.4 §5 — VALID
*5.1, Step 1.* The dependence on $x$ of the weight $1/n_t(x)$ is handled by the covering argument ($\lceil2\sqrt d\rceil^d$ cubes of diameter $\le\rho$) ✓. (5.2) at $t=0$ gives $1\le\mathsf s/\log16$ ✓. *Step 2.* $\frac{n'}\kappa\ge\frac{n'-1}{\kappa-1}$ iff $n'\le\kappa$ ✓. *Step 3.* $p=\frac1{1-\vartheta}=\frac{2d}{d+1}$, $1+p\vartheta=p$;
the induction constant: $C_p^\vartheta2^{p\vartheta}\le C_p$ iff $2^{p\vartheta}\le2^{p^2(1-\vartheta)}=2^p$ ✓; $w_T\ge\frac12$ also when $T=0$ (then $w_0=1$) ✓; $T\le1+\mathsf s/\log2$; $\mathsf s^p\lambda_T^{1-p}\le\mathsf s$ because $\lambda_T\ge\mathsf s$ and $p>1$ ✓. With explicit constants
$\sum_tg(t)\le1+\frac{\mathsf s}{\log2}+C_p\big(1+\frac{\mathsf s}{(p-1)\log2}\big)$. $d\ge2$ is used only through $p>1$. *Step 4.* ✓.
The lemma is robust against the configurations that break naive choices: pairs or clusters at distance $e^{-K}$, $K\to\infty$ (then $\operatorname{avg}G\ge cK$ by $n=2$ at scale $e^{-K}$, while the pair average is $K/\kappa$); one dense cluster in a sparse cloud; geometric sequences.
*5.2.* $\mathsf L\le\log\frac{\rho_0}{|x-y|}+\log(1+\frac1{\alpha\rho_0})$ ✓; the constant is absorbed because $1\le C_A\kappa^{-1/d}\operatorname{avg}G$ ✓; $k-1<\theta\kappa^{1/d}$ ✓; $k\le\kappa$ ✓. $c_S=1/(2C_A)$ depends on $d,c_H$ only, $\theta$ also on $B,\alpha,R_0$: this is the order needed in §6 ✓.

### 3.5 §6 — VALID
*6.1.* $\mathcal E$ is defined with open conditions, so a nondegenerate zero of $\mathsf f$ with $(\mathbf x^0,\mathsf V(\mathbf x^0))\in O$ gives $\mathcal Z_\epsilon\ge1$ for small $\epsilon$; Fatou; Fubini; then for fixed $\mathbf x$ the probability is $\le|B_\epsilon|\operatorname{vol}(O_{\mathbf x})\sup(\text{density})$ *for every* $\epsilon$, so no limit has to be
interchanged with the $\mathbf x$-integral ✓. Only values and first derivatives enter the density; the Hessian is bounded deterministically by $2M_*/R_0^2$ on the event ✓. This avoids conditioning and the nondegeneracy of $2$-jets. $\mathcal E$ need not be measurable: it is contained in the measurable event $\{\liminf_\epsilon\mathbf 1\mathcal Z_\epsilon\ge1\}$ ✓.
*6.2.* $a'_\sigma\ge\frac12a_\sigma\ge2\bar m$, $\mathbb E\Upsilon\le\sum a'_\sigma\bar m/|a'|\le\frac12|a'|$, (BTIS) with $u\ge\frac12|a'|$: $e^{-|a'|^2/(8\sigma_*^2)}\le\prod e^{-a_\sigma^2/(32\sigma_*^2)}$ ✓. The variance proxy is a row sum over a $1$-separated family, finite because $\beta>m$ ✓. $\mathcal U(\sigma)$ depends on $(c_\sigma,I_\sigma)$ only, not on $h_\sigma$ ✓.
*(6.1).* For $D\ge2$: $|x-y|\ge\frac12|c_\sigma-c_{\sigma'}|\ge1$, so Remark (iii) applies and $\mathsf L\le C_\alpha e^{-\alpha|c_\sigma-c_{\sigma'}|}$ ✓.
*Theorem 1, $d\ge2$.* Bookkeeping per cell in units of $\mathsf Y=c_Sk\kappa^{1/d}$: volume of $O_{\mathbf x}$: $-\frac12\mathsf Y-2(m+1)\sum_{\rm inside}\mathsf L$ ($B/2=2(m+1)$, exact cancellation with Lemma 3.1); between cells: $2(m+1)\sum_{\{\sigma,\sigma'\}}k_\sigma k_{\sigma'}\sup\mathsf L\le(m+1)\varepsilon(D_1)\sum k_\sigma^2\le\frac18\sum\mathsf Y_\sigma$ (uses $k\le2\kappa^{1/d}$
and $2(m+1)\varepsilon(D_1)\le\frac{c_S}8$); Hessians and values: $M_*^{(d+1)k}\le e^{\mathsf Y/8}$; constants: $C_4^k\le e^{\mathsf Y/8}$ for $\kappa\ge\kappa_0$. Total $-\frac12+\frac38=-\frac18$ ✓. The event inclusion is strict ($\sum\log\frac{2M_*}{|v|}\ge\sum\log\frac{M_*}{|v|}+k\log2$) ✓. $\{v:\sum\log(T/|v_i|)>Y'\}$: exponential Markov with exponent $\frac12$ gives $(4T)^ke^{-Y'/2}$ ✓.
Combination: $\mathbb P(E'\cap E'')\le\mathbb P(E')^{1/2}\mathbb P(E'')^{1/2}$ and the sum over $2^{|\mathcal T|}$ partitions is the product of sums ✓. Order: $c_S\to(B)\to\theta$, $c_3$, $D_1\to\kappa_0\to C_1,c_1$; $c_3$ and $D_1$ use $c_S$ only ✓. The level enters only through $\kappa_0$.
*$d=1$.* $\prod|\zeta_i|/R_0\le(h_0/(2R_0))^\kappa\le32^{-\kappa}$; Lemma 3.1 with all $I_j=\varnothing$ at the midpoints; $\frac12\sum_\sigma\sum_{\sigma'\ne\sigma}$ gives the exponent $(m+1)\varepsilon(D_1)$ per cell ✓.

### 3.6 §§7, 8 — VALID
Theorem 2: the centres of the chosen cells are $\ge D_{\rm O}-2\cdot\frac{\sqrt m}2(L+1)=D_1$ apart ✓; $(k_c/\mathsf n^m)^{2/m}=\mathsf n^{-2}k_c^{2/m}$ ✓. For $m=2$, $\ell=0$ this is (OBT) of [CB] §10 for the present $F$, word for word. Remark 7.1: in [AU] §7 the only event not at speed $|J^+|$ is (b), which uses Proposition J$^\tau$ through [CB] Lemma H; with
Theorem 2 ($L=s+4$) and Lemma H$'$ it gets speed $|J^+|$ ✓ (not needed).
8.1 ✓ (superadditivity gives the limit and the supremum). 8.2 ✓: $\operatorname{Cov}(Z_0,Z_j)\to0$ by approximation in $L^2$ by bounded continuous functions of finitely many values and $K(x)\to0$; the resulting $\omega(|J|)$ does not depend on the shape of $J$ ✓. No rate is needed.
8.3 ✓: $\omega_i\le\vartheta e^{\vartheta\min(i,x)}$, $\vartheta\min(i,x)\le\frac c4i^a$ since $x^{a-1}\le\min(i,x)^{a-1}$; $(M_1+i)^a\ge\frac12(M_1^a+i^a)$; with outer expectation the expansion uses countable subadditivity only ✓.
8.4 ✓: the statement of Bogachev, Theorem 4.3.3 (any $\gamma$-measurable $\mathcal A$, inner measure on the left) was compared with the book; it is Borell's theorem. The closed unit ball of the Cameron–Martin space lies in $\mathcal B$ ✓.

### 3.7 §9 — VALID
*(9.1)* ✓ ($RS+tRS=(1+t)RS$ for convex $S$). *(9.2)* ✓: $\sum_{d<m}\binom md2^{m-d}(s/h_0)^d\le3^m(s/h_0)^{m-1}$. The classes: a cell is determined by direction set and lowest vertex; same class $\Rightarrow$ centres differ by a non-zero vector of $h_0\lceil D_1/h_0\rceil\mathbb Z^m$ ✓. This is the passage from separated cells to all cells, and it costs only the factor $P$.
*(9.3)* ✓: components in an open tile are counted by the truncated count plus $(\sum_\sigma N^*(\sigma)-M)_+\le\sum_\sigma(N^*(\sigma)-M_1)_+$ (number of cells in a tile $=M/M_1$); all others by Lemma 4.4 and, on faces of dimension $\ge2$, by Lemma 4.3 *inside* $\operatorname{aff}\tau$, where peaks are critical points of the restriction; edges by definition of $N^*$ for $d=1$ ✓.
$M_1$ depends on $\eta h_0^m$ and $P$ but not on $s$; $M_2$ is fixed before $s$; so (s1) is not circular ✓.
*Step 3* ✓ ($\eta h_0^m|\mathcal S_m|=\eta s^m|J|$).
*Step 4* ✓. (A1): mean $\le\nu(\ell)(s+2)^m\le(\nu(\ell)+\eta)s^m$, margin $\eta s^m$, Lemma 8.2; (A2): Markov, $\frac{\bar\delta/4}{\bar\delta}$. So $\mathbb P(\mathcal A)\ge\frac12$. $\mathcal A$ differs from a Borel set by a null set: $\{N\ge i\}\cap\{\text{regular}\}$ is covered by an open set contained in $\{N\ge i\}$ ([KL] 9.2(c)) ✓. (9.5): $1+|sj-y|\le(1+|sj-x|)(1+|x-y|)$ and Cauchy–Schwarz with the weight
$(1+|sj-y|)^{-\beta}$, $\beta>m$ used twice ✓. Bad indices: $A_H\varrho^2\mu^{-2}|J|+\bar\delta|J|\le\frac{\eta s^m}M|J|$ ✓. For a good index $f$ is $\mu$-regular on $Q_j^{+2}$ because $u-\ell$ is $2\mu$-regular and $|h|+|\nabla h|<\mu$; Lemma 4.2 with $(f,h)$ maps the components of $Z(f)$ in $\operatorname{int}Q_j$ injectively to components of $Z(f-h)=Z(u-\ell)$ in $Q_j^{+1}$ ✓ (the direction is
the right one for an *upper* bound of $f$ by $u$). $\mu,\varrho$ depend on $s,M$ but not on $R$, so the speed is $|J|$ ✓. Truncation at $M$ is essential here and is available because of Step 3.
*Step 5* ✓: $5\eta=\varepsilon/2$, $p_d\ge2/m$.

### 3.8 §10 — Theorem 4 VALID WITH F1; Corollary 5, Proposition 6 VALID
Theorem 4: $\mathsf n'\le3^m(s/h_1)^m$ since $s/h_1+1\le2s/h_1$; $\sum_J(S_j-M)_+\le2^m\sum(N^*(\sigma)-M_1')_+$; $2^m\eta''3^m(s/h_1)^m=\eta s^m$ for $\eta''=6^{-m}h_1^m\eta$ ✓; the case distinction $N\le M$ / $N>M$ ✓; $M_1'$ does not depend on $s$ ✓; cells of side $h_1\le h_0$ are allowed in Theorem 1 ✓. Speeds: $|J|^{p_d}$, $d\le m-1$, and $|J|$; minimum $|J|^{\min(1,2/(m-1))}$ ✓.
The point of the argument is that a component of diameter $\ge\delta$ inside a tile must meet a face of the $h_1$-grid, so the slow $m$-dimensional cells never enter ✓.
Corollary 5: (W1$_m$)–(W3) follow from (H) and (F1); $\nu(\ell)$ is the same constant by stationarity ✓.
Proposition 6: $w(0)=\frac12$, $w\le-\frac12$ on $\partial\mathsf P'$ ✓; $q*g_\infty=w$ ✓; on at least half of $\ge2\Lambda_0\operatorname{vol}(RS)$ cubes the perturbation is $<\frac14+o(1)<\frac12$ ✓; under $dQ=e^{-W(g)-\|g\|^2/2}d\mathbb P$, $W=W'-\langle g,\cdot\rangle$ with $W'$ white noise under $Q$, so $F+q*g$ has under $Q$ the law of $F$ ✓; $\frac12+\frac34-1=\frac14$ ✓.

### 3.9 §11, Theorem 7 — VALID
Reduction: $\overline{Q_1(\xi)}=Q_1(-\xi)$ forces the coefficient of $\xi^\alpha$ to be $i^{|\alpha|}$ times a real number ✓. Step 2′: the pairing $(T,P)\mapsto T(\partial)P(0)$ between real polynomials of degree $\le\mathsf g+1$ is non-degenerate, and $(c_0+\sum c_l\eta_l)\mathsf R(\eta)\equiv0$ forces $c=0$ ✓. $\psi_{ij}$ now vanishes to order $\mathsf g+2$, so $\mathsf R(\partial)k_{j,l}$ and its gradient
vanish at $x_i$ ✓. The coefficient of order $r$ of $1/\mathcal W_j$ is a polynomial of degree $\le r\le\mathsf g+1$ in those of $\mathcal W_j$ (as $\mathcal W_j(x_j)=1$), hence $\le C\Pi_j^{-(\mathsf g+1)}$; one more factor $\Pi_j^{-1}$ from $\mathcal W_j$ ✓. Jets: $k_{j,l}-P_l(\cdot-x_j)=O(|x-x_j|^{\mathsf g+2})$ ✓. $E=(m+1)(\mathsf g+2)^2$ ✓.
In §6: $B=2E$, $E\varepsilon(D_1)\le\frac{c_S}8$: between cells $\frac E2\varepsilon(D_1)k^2\le E\varepsilon(D_1)k\kappa^{1/d}\le\frac18\mathsf Y$ ✓; $d=1$ ✓. No other place uses (L) ✓ ((F3) comes from (H)). The examples $\partial_1F$, $\Delta F$ are correct.

## 4. Attempts to break the theorem

1. *Cheap events for $m=2$.* Suppose a set of $r^2$ unit cells carries $\kappa$ extra components each, $r^2\kappa=\varepsilon R^2$. Theorem 1 bounds the probability by $e^{-cr^2\kappa}=e^{-c\varepsilon R^2}$ for every $r\in[1,R]$: no choice of $r$ is cheap. The true cost is even larger. To see $\kappa$ components in a unit cell the field must look like an oscillation of frequency
   $N\asymp\kappa^{1/m}$; the coefficients of the degrees $j\le CN$ (there are $\asymp j^{m-1}$ of degree $j$, of natural size $e^{-aj}$ relative to the cell) must be suppressed to $e^{-aCN}$, which costs $\sum_{j\le CN}j^{m-1}(CN-j)\asymp N^{m+1}=\kappa^{1+1/m}$ [heuristic]. So one expects $-\log\mathbb P\{N(\text{cell})\ge\kappa\}\asymp\kappa^{1+1/m}\ge\kappa^{2/m}$, equality of the two exponents
   only for $m=1$, where $\kappa^2$ (times $\log\kappa$) is the known order for zeros in an interval when the spectral measure is compactly supported or Gaussian (Lakshmi Priya, arXiv:2012.10857, Theorem 1.1; her lower bound $e^{-\kappa^2\log(c\kappa)}$ holds whenever all spectral moments are finite). Theorem 1 is therefore consistent, and exactly strong enough for $m=2$.
2. *$m=3$.* Here $r^3\kappa=\varepsilon R^3$ and the bound is $r^3\kappa^{2/3}=\varepsilon R^3\kappa^{-1/3}$, smallest for one cell with $\kappa\asymp R^3$: this is the $R^2$ of Theorem 3. The heuristic cost of that event is $R^4$, so $R^2$ is a limit of the method, not evidence for a slower truth. Theorem 4 does not see this event, because a tiny component meets no face of the
   $h_1$-grid. On $2$-faces the tail $e^{-c\kappa}$ gives the speed $|J|\asymp R^3$ ✓.
3. *Walls.* Many zeros on one edge or one $2$-face: exponential tails, volume speed. Components crossing many tiles are charged once (Lemma 4.4) ✓.
4. *Low frequencies.* Shifting $F$ by a constant $t$ on $RS$ changes the density of components to $\nu(\ell-t)$, which can be larger, also at $\ell=0$ (numerically, for the covariance $(1+|x|^2)^{-3/2}$, the density is $0.074$, $0.096$, $0.111$, $0.088$, $0.049$ at the levels $0,\frac12,1,\frac32,2$ standard deviations: $\nu(\cdot)$ is not maximal at $0$; `nu_levels.py`). This is the most dangerous scenario I found: it needs no small scales at all. The cost is $t^2$ times a capacity, $\asymp R^m$ because $\hat q$ is bounded ($\beta>m$). For $\beta\le m$ it would be $R^{2\beta-m}$ (sheet item (20)), so (H) with $\beta>m$ is used in earnest. ✓
5. *High-frequency spectral mass.* A bounded spectral density excludes the scenario of sheet item (23) ✓ ((9.5) is the quantitative form).
6. *Level far from $0$.* $\nu(\ell)$ is small but positive; $\ell$ enters through $\kappa_0$, (s2), $\mu$ and $R_*$. Constants are not uniform in $\ell$, and uniformity is not claimed ✓.
7. *Zeros of $\hat q$.* $\partial_1F$ in the plane: $\hat q=0$ on a line, sums of $\partial_1F$ along $e_1$ telescope, so the values at $n$ points of a line are strongly dependent. The determinant is still $\ge c^n$ for separated points and has the generic order for clusters (§8), as Theorem 7 says ✓.
8. *Slow decay of $q$.* $q=(1+|x|^2)^{-\gamma}$, $2\gamma$ slightly above $m$: the correlations decay like $|x|^{-2\gamma}$; Step 4 needs only $K\to0$ and (9.5), Lemma 6.2 needs only a finite row sum ✓.
9. *Degenerate configurations.* Coincident or collinear chosen points, points of different cells at distance $\ge1$, $\kappa=1$, $k=1$, empty subfamilies $\mathcal T'$ or $\mathcal T''$: all covered. The points $S_\sigma$ depend on $F$, but Lemma 6.1 bounds the existence of *any* tuple in $O$ ✓.
10. *Consistency with the sheet.* Item (3) (necessity of an exponential one-square tail for finite-range fields) is compatible: Theorem 2 gives it for $m=2$. Finite-range fields are not in the class: under (H) the covariance $q*\tilde q$ is real-analytic, so it cannot have compact support.

None of these produces a contradiction.

## 5. Quoted repository results: statements and hypotheses

| quoted | real statement | use | ok |
|---|---|---|---|
| [RU] 2.1, 2.3 + (B2$^\tau$)$_m$, 2.4 | derivative bounds on $T_{\tau/2}$; $\Psi$ holomorphic on $T_{\tau/2}$, covariances $\le K_0(1+\lvert\cdot\rvert)^{-\beta}$; point laws, $\Sigma_{m+1}>0$ | (F1)–(F3), all $m\ge2$ | yes |
| [RU] 2.10(a) | $\nu>0$, $t^{-m}\mathbb EN(F;\Lambda^\circ(0,t))\to\nu$ | $\nu(0)=\nu$ | yes |
| [KL] 9.1 | stability lemma, thresholds $(\mu,\lambda)$, tube radius $\mu/\lambda$ | reproved as 4.1, 4.2 with $\lambda=\mu$ | yes |
| [KL] 9.2(c), (d) | lower semicontinuity for regular $u\in C^2$ in the sup norm on $\bar U$; measurability of $N(\Phi;U)$ | 8.1, 8.2, measurability of $\mathcal A$ | yes; regularity from Lemma 2.1(ii) |
| [CB] §10 (OBT), Lemmas H, H$'$; [AU] §7, H$_\gamma$ | as quoted | only in Remark 7.1 and as "cf." | yes |
| sheet item (11) | (W1$_m$)–(W3), every $\ell$, $S$ bounded open convex $\ni0$, $0<\nu(\ell)<\infty$, $\nu(\ell)=\sup_t$ | Corollary 5, Proposition 6 | yes |

All five sources passed their audits; none of the recorded fixes touches the statements used here.

## 6. Optional strengthenings, proved during the audit (not needed for the main theorems)

Each of S1–S3 was re-checked line by line by a second reader who had not taken part in writing them (verdict: correct, no fix; the clarifications suggested are included below).

**S1. Proposition 6 holds whenever (H) holds and $\hat q\ne0$ almost everywhere, in particular for every field of Theorems 3 and 7.** So for $m=2$ the order $R^2$ of $-\log\mathbb P\{N_S(R;F-\ell)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}$ is exact for the whole class.
*Proof.* $U=\{\hat q\ne0\}$ is open and dense. Let $\theta_m>0$ be the density in $\mathbb R$ of $\{t:\cos t>1-\frac1{16m}\}$, $\Lambda_0=\nu(\ell)+2\varepsilon$, and $\omega$ with $\theta_m(\omega/2\pi)^m\ge16\Lambda_0$. Choose $\xi_i\in U$ ($1\le i\le m$) so close to $\omega e_i$ that the matrix $\Xi$ with rows $\xi_i$ has $|\det\Xi|\ge\frac12\omega^m$, and then $\xi_0\in U$ so small that $\cos(\xi_0\cdot x)$
oscillates by at most $\frac1{16m}$ on each cell $\mathsf P_k^+=\Xi^{-1}(2\pi k+[-\pi,\pi]^m)$, $k\in\mathbb Z^m$. Put $\mathsf P_k=\Xi^{-1}(2\pi k+[-\frac\pi2,\frac\pi2]^m)$, $x_k=2\pi\Xi^{-1}k$, $w(x)=\sum_{i=1}^m\cos(\xi_i\cdot x)-(m-\frac12)\cos(\xi_0\cdot x)$. Call $k$ *good* if $\cos(\xi_0\cdot x)\ge1-\frac1{8m}$ on $\mathsf P_k^+$. For good $k$: $w(x_k)\ge\frac12$, and on $\partial\mathsf P_k$ some
$\cos(\xi_i\cdot x)=0$, so $w\le(m-1)-(m-\frac12)(1-\frac1{8m})\le-\frac38$. So if $\tilde w$ is continuous and $|\tilde w-w|<\frac38$ on $\mathsf P_k$, then $Z(\tilde w)$ has a component in $\operatorname{int}\mathsf P_k$. Every cell that contains a point with $\cos(\xi_0\cdot x)>1-\frac1{16m}$ is good; these points have density $\theta_m$ in $RS$ (or $1$ if $\xi_0=0$), so for large $R$ at least
$\frac{\theta_m}2\operatorname{vol}(RS)\frac{|\det\Xi|}{(2\pi)^m}\ge4\Lambda_0\operatorname{vol}(RS)$ good cells lie in $RS$. Now $w=q*g_\infty$ with $g_\infty=\sum_i\operatorname{Re}(\hat q(\xi_i)^{-1}e^{i\xi_i\cdot x})-(m-\frac12)\operatorname{Re}(\hat q(\xi_0)^{-1}e^{i\xi_0\cdot x})$ bounded, and the rest of the proof of Proposition 6 applies with $T/8$ in place of $T/4$ ($\frac18+o(1)<\frac38$). $\square$

**S2. The same lower bound for large components.** Under the hypotheses of S1, for every $\delta\in(0,1]$ (indeed for every $\delta<\infty$, with $|\xi_1|\le\pi/(2\delta)$ below and a larger $\omega$): $\mathbb P\{N^{\ge\delta}(F-\ell;RS)>(\nu(\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge e^{-CR^m}$, $R\ge R_*$. So the speed $R^3$ of Theorem 4 for $m=3$ is exact, and "natural" is justified (F4).
*Proof.* As S1, with $\xi_i$ close to $e_i$ for $i<m$ (so $|\xi_1|\le\frac\pi2$) and $\xi_m$ close to $\omega e_m$, $\omega$ large (now $|\det\Xi|\ge\frac12\omega$ and $\omega$ is chosen with $\theta_m\omega(2\pi)^{-m}\ge16\Lambda_0$). For good $k$ and $|t|\le\frac\pi4$, at $x=\Xi^{-1}(2\pi k+te_1)$: $w\ge\cos\frac\pi4-\frac12>\frac15$. If $|\tilde w-w|<\frac15$ on $\mathsf P_k$, the component $D$ of $\{\tilde w>0\}$ containing this segment has
$\overline D\subset\operatorname{int}\mathsf P_k$. Let $E$ be the unbounded component of $\mathbb R^m\setminus\overline D$. Then $\mathbb R^m\setminus E$ ($\overline D$ with its bounded complementary components) and $\overline E$ are closed, connected and cover $\mathbb R^m$, so their intersection $\partial E$ is connected ($\mathbb R^m$ is unicoherent); moreover $\partial E\subset\partial D\subset Z(\tilde w)$ and $\overline D\subset\operatorname{conv}\partial E$. So the component of $Z(\tilde w)$ containing $\partial E$ lies in $\operatorname{int}\mathsf P_k$ and has diameter $\ge\operatorname{diam}D\ge1$,
because the end points $x_\pm$ of the segment satisfy $\xi_1\cdot(x_+-x_-)=\frac\pi2$. Conclude as in S1 with $T/20$ in place of $T/8$. $\square$

**S3. The analogue of Lemma U (sheet item (4)) holds for these planar fields.** Let $m=2$, (H), (L) (or (L$_Q$)), $\ell\in\mathbb R$, and let $T_i$ be the number of components of $\{F=\ell\}$ in the interior of $U_i=i+[0,1]^2$ plus $\#(\{F=\ell\}\cap\partial U_i)$. Then there are $\theta_0>0$, $C_U<\infty$ with $\mathbb E\exp(\theta_0\sum_{i\in I}T_i)\le C_U^{|I|}$ for all finite $I\subset\mathbb Z^2$.
*Proof.* As $1/h_0\in\mathbb N$, Lemma 4.3 gives a.s. $T_i\le\sum N^*(\sigma)$ over the $h_0^{-2}$ $2$-cells of side $h_0$ of the grid in $U_i$ and the $4h_0^{-1}$ $1$-cells in $\partial U_i$; a cell belongs to at most two $U_i$. The cells split into $P$ classes that are $D_1$-separated and of one dimension. By Hölder's inequality (for outer expectations) it suffices to bound $\mathbb E\exp(t\sum_{\sigma\in\mathcal T}N^*(\sigma))$, $t=2P\theta_0<c_1$, for one class:
expand $e^{tN}=1+\sum_{\kappa\ge1}(e^{t\kappa}-e^{t(\kappa-1)})\mathbf 1[N\ge\kappa]$ and use Theorem 1 with $p_1=p_2=1$: the bound is $(1+C_1\sum_\kappa e^{(t-c_1)\kappa})^{|\mathcal T|}$, and there are at most $(h_0^{-2}+4h_0^{-1})|I|$ cells. $\square$

## 7. Literature and credit

*Checked at the source (PDF read at the cited place):* Basu–Dembo–Feldheim–Zeitouni arXiv:1709.06760 (Theorem 1.1, Remark 1.2, pp. 3–4); McAuley arXiv:2601.04002v2 (Theorem 2.4, Corollary 2.5); Rivera–Vanneuville arXiv:1711.05009 (§5); Lakshmi Priya arXiv:2012.10857
(Theorems 1.1, 1.2, tables); Gass–Stecconi arXiv:2305.17586 (Theorem 1.2); Ancona–Letendre arXiv:2307.10659 (Theorem 1.10); Matsumoto–Shirai arXiv:1212.6108 ((3.1) and the proof after it); Tanaka–Okayama–Sugihara arXiv:1511.04530 ((1.5), (3.1)–(3.3), which state Sugihara's result); Karvonen–Suzuki arXiv:2209.12473 (Theorems 1.1, 4.1); Muirhead–Wigman arXiv:2406.09659 (Theorem 1.2); Bogachev, Theorem 4.3.3 (text of the book); Milnor 1964, Theorem 3, through its quotation in Goodman–Pollack 1986; Berndtsson–Chang–Lin 1987, Theorem 1, through the text shown by a web search; Tonelli-Cueto–Tsigaridas 2024, through the text of the repository page, in which roots and exponents are damaged (that the $m$-th root of the number of zeros is subexponential follows from their Theorem 1.5 with Corollary 5.5, and agrees with Corollary 1.3; the PDF was not accessible).
*Searches* (mostly by a helper, 21 December 2026): 75 arXiv API, 22 Crossref, 30 OpenAlex and 8 Semantic Scholar queries and about 25 web searches. Citing works were listed for [NS16] (164), [NS09] (200 of 201), [GW11] (43), [RV19] (34), Gass–Stecconi (28), [BMR20] (23), [DL22] (21), [BDFZ20] (15), [Anc20] (10), [Pri26] (5), [LP23] (4), [McA26] (2) and [FFP26] (2);
for the two Nazarov–Sodin papers only the titles that matched a keyword filter or were dated 2025–26 were read. "Not found" means not found by these searches.

| claim | verdict |
|---|---|
| Theorem 3 (upper tail at speed $R^2$; $m=2$: volume speed, every level), Corollary 5 | **NEW AS FAR AS WE CAN TELL.** For non-eigenfunction fields in $m\ge2$ only lower tails [RV19, BMR20], super-polynomial two-sided bounds [McA26, Cor. 2.5; $m\ge3$ only under arm decay] and this repository's items (5)–(24) were found. The question is recorded as open in [NS16, §1.6.3], [Sod16, Question 7] and [RV19, §5]. For $m=1$: KNOWN [BDFZ20, Theorem 1.1]. Volume-speed upper deviations are known for a different functional, the area of the giant excursion component of Kostlan's ensemble on $\mathbb S^2$ [MW26, Theorem 1.2]; that proof uses monotonicity and boundedness of the area, which the component count does not have |
| Theorem 1, Theorem 2 (joint tails $\prod Ce^{-ck_i^{2/m}}$) | **NEW AS FAR AS WE CAN TELL** for $m\ge2$. Known: $m=1$, one interval, order $e^{-k^2\log k}$ [LP23], and joint exponential moments over separated intervals [BDFZ20]; nodal length in a planar box [LP23, Theorem 1.2]; finiteness of all moments of the number of critical points, without rate [GS24, AL25]. Nearest result for $m\ge2$ in a fixed cube: the number of zeros in $[-1,1]^m$ of $m$ random polynomials in $m$ variables with independent coefficients has tail $\le e^{-ck^{1/m}}$, $c$ depending on $m$ and the degree (Tonelli-Cueto–Tsigaridas, hal-04902434, Theorem 1.1, by condition-based low-degree approximation); it does not cover gradient systems, components, stationary fields or joint tails, and the exponent is $1/m$, not $2/m$. For Kostlan polynomials the *global* rarefaction bounds [GW11, DL22, Anc20] use low-degree approximation; they concern counts of the order of the maximum |
| Lemma 3.1 (density of values and gradients at all finite point sets) | **NEW AS FAR AS WE CAN TELL** in $\mathbb R^m$, $m\ge2$, and in this uniform form. The one-dimensional model is classical: $\det[\operatorname{sech}(u_i-u_j)]=\prod_{i<j}\tanh^2(u_i-u_j)$ (Cauchy), and $\prod\tanh$ are the Blaschke products of the strip [Sug03]. The duality with test functions "window times $\prod(x-x_i)$" at arbitrary points is in Karvonen–Suzuki, arXiv:2209.12473, Theorems 1.1, 4.1 ($m=1$, values only, bounded interval); in several variables see also the products of Gleason distances in [BCL87]. New: values and gradients, $\mathbb R^m$, unbounded configurations, constant $C^n$ |
| Lemmas 5.1, 5.2 (averaging over scales, choice of $k\asymp\kappa^{1/d}$ points) | no source found; elementary |
| Theorem 4 (diameter $\ge\delta$) | **NEW AS FAR AS WE CAN TELL**; for $m=2$, $\ell=0$ it is item (9) of the sheet, without (L) |
| Proposition 6 | not found in print for component counts; routine (Cameron–Martin shift; compare [FFP26] for $m=1$ and [MW26, Proposition 7.1]): no novelty should be claimed |
| Theorem 7 | **NEW AS FAR AS WE CAN TELL**, together with Theorem 3 |

*Credit that the final text must contain:* [BDFZ20] ($m=1$, and the remark on determinants); [RV19, §5] (one-box tails are needed for the upper tail; this is also item (3) of the sheet); [GW11, DL22, Anc20] and Milnor (low-degree approximation, counting); [NS09] (isoperimetry for nodal counts); Blaschke products of the
strip and Cauchy's determinant ($m=1$). All of this is in `code_audit_A/n095_text.tex`, piece (iii).

## 8. Numerics (evidence only; `code_audit_A/`, own code, at most 2 cores)

1. `check_density.py` (200 digits; $m=1,2,3$; $\hat q=e^{-|\xi|}$; random index sets $I_j$; 72 configurations: random clusters at scales $3$ to $10^{-5}$, collinear, geometric, three far clusters; bound minimised over $b\in[2.1,6]$, a sharper test than a fixed $b$): Lemma 3.1 holds in every case, smallest slack $6.4$ per point (in the logarithm).
   For $n=2,3,4$ collinear points the measured exponent of the scale in $\det\operatorname{Cov}$ is $(m+3)n(n-1)$ to four digits, against $2(m+1)n(n-1)$ in the lemma: equality for $m=1$.
   `check_density_large_n.py`: $n=8,16,32$ points (random in a unit cube, random at density one, lattice): the slack per point is at least $6.5$ in all $27$ cases, with no decay in $n$; for $m=1$ it lies between $6.5$ and $9.5$, so the form $C^n$ of the constant is right and nearly sharp there.
2. `check_derivative_field.py`: for $\partial_1F$ in the plane ($\hat q=0$ on a line) the exponents for clusters are $5n(n-1)$, as for $F$ (Theorem 7 allows $27n(n-1)$), and $\frac1n\log\det\operatorname{Cov}$ converges for up to $24$ points on a line in the direction $e_1$.
3. `averaging_lp.py`: the smallest average of $G$ compatible with the hypothesis of Lemma 5.1 (in the summed form that the proof uses) is a linear programme. For $d=2,3$, $\kappa=40,160,480$ and eight families of sets (clusters down to scale $10^{-12}$, close pairs, log-uniform and critical power profiles, Cantor dust, geometric sequences) the two ratios in (5.1) stay below
   $0.72$ and $2.6$, with no growth in $\kappa$; (5.3) holds in all cases.
   `recursion.py`: for the extremal sequences of the recursion (5.3) the induction claim $g(t)\le C_pw_t^p$ and the explicit bound for $\sum g(t)$ in §3.4 hold ($d=2,3,4,6$), the latter with a factor $\le0.53$ to spare.
4. `chebyshev_peaks.py`: for the adversarial functions $T_D(x/s)T_D(y/s)$ ($D\le24$, scales $s$ from $2\cdot10^{-2}$ to $10^{-8}$) the ratio $G/(n^{1/2}\log(R_0/\rho))$ of Lemma 4.5 is at least $2.1$ at every scale and stays of order one as $D$ and $1/s$ grow: the order $n^{1/d}\log(R_0/\rho)$ is the true one, and $\frac1{20}$ is safe.
5. `one_box_tail.py` (planar field with covariance $(1+|x|^2)^{-3/2}$, box of side $3.2$, $5.6\cdot10^6$ boxes, grid step $0.05$; summary in `one_box_tail_output.txt`): $-\log\mathbb P\{N\ge k\}/k=1.05,1.37,1.62,1.81,1.96,2.09$ for $k=1,\dots,6$: the tail is lighter than exponential, as Theorem 2 requires for $m=2$, and
   $-\log\mathbb P\{N\ge k\}/k^{3/2}$ varies only between $1.05$ and $0.85$, in line with the heuristic order $k^{1+1/m}$ of §4. The events $\{N\ge k\}$ in two boxes at centre distance $6.4$ or more are independent up to the sampling error.
   `one_box_tail_variants.py` ($9\cdot10^5$ boxes each): the same for $F$ at level one standard deviation ($-\log\mathbb P/k^{3/2}$ between $0.78$ and $0.81$ for $k\le6$, mean count $0.587$ against $0.422$ at level $0$) and for $\partial_1F$ at level $0$ ($0.58$ to $0.62$ for $k\le8$). So the one-box tail looks like $e^{-ck^{3/2}}$ in all three cases, lighter than the $e^{-ck}$ of Theorem 2.

## 9. For the coordinator

1. The blind reconstruction required by `ROLES.md` is still needed. Good level-2 hints, if level 1 fails: Lemma 3.1 and Lemma 5.1.
2. F1–F4 go to the constructor (or into a version 2); none changes a statement.
3. Decide whether to use S1–S3. S1 removes the hypothesis "$\hat q$ has no zeros" from the lower bound and makes the order $R^2$ exact for the whole class when $m=2$; S2 does the same for $R^3$ and $N^{\ge\delta}$ when $m=3$; S3 is the analogue of Lemma U (Problem 1.4 of the paper) for this class. They are proved in §6 and were checked by one second reader; they are not part of the constructor's claims, so the blind reconstruction will not cover them unless it is asked to.
   In `n095_text.tex` they are marked OPTIONAL, and the main text does not use them. I recommend using all three.
4. The sheet must be changed in the places listed at the end of piece (iv) of `n095_text.tex` ("remains open", "Still open").

## 10. Log (PT)

14:19 start, checksum verified. 14:27 first save (verdict table). 14:28–14:41 numerics. 14:35 full text of §§0–6. 14:43 literature search finished, `n095_text.tex` complete (test-compiled with the preamble and bibliography of the sheet, outside the repository). 14:49 second reader's check of S1–S3 (correct). 14:56 second reader's report on §§0–6, 8, 9, 11 (all valid). 14:57 final version. 14:59 addendum after the literature helper's final report: Tonelli-Cueto–Tsigaridas added (F3(d), §7, `n095_text.tex` (iii) and (v)); description of the searches corrected; no verdict changed. No git write commands were used; nothing outside this folder was changed.
