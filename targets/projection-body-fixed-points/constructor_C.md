# Constructor C (third pass) — Lemma M for type $(\mathcal P_n)$ (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

**Status: final for this pass.** Lemma M is **not** complete. For $(\mathcal P_3)$: exact finite system [proved]; exclusion near the cube
[proved], and for symmetric/cyclic data [proved]; general finite system infeasible [numerical]. For $n\ge4$: structure and base family
[proved], exclusion [open]. Smallest missing lemma: Lemma F3 (§5). Tags: [proved] (full proof below), [conditional on X],
[numerical] (evidence only), [failed], [open].

**What I read.** `targets/ROLES.md`; `NOTE.md`; `AUDIT.md`; Paper 94 (`paper/projection-body-fixed-points/main.tex`, version 1);
`constructor_A.md` §3; `constructor_B.md` §9; `audit_hostile_B.md` §4.3 and §5; `blind_reconstruction_B.md` R7;
`code_hostile_B/lemma_m_independent.py`; `code_B/lemma_m_algebra.py`. No git write; I edit only this file and `code_C/`.

---

## 0. Conventions (Paper 94)

- $Z(\mu)$ zonoid with even generating measure $\mu$; $t\delta_{\pm p}=\frac t2(\delta_p+\delta_{-p})$, $Z(t\delta_{\pm p})=[-tp,tp]$.
- $\mu\wedge\mu'$ as in Paper 94 (2.3); $\Pi Z(\mu)=Z(\mu\wedge\mu)$ (Prop. 2.2). Rules (Lemma 2.3):
  (a) $\mu$ on a great circle $n^\perp$ $\Rightarrow$ $\mu\wedge\mu=|Z(\mu)|\delta_{\pm n}$;
  (b) $2(a\delta_{\pm p})\wedge\mu'$ is carried by $p^\perp$ and generates $4aR_p(Z(\mu')|p^\perp)$, non-atomic if $\mu'$ charges no
  great circle through $p$;
  (c) products of non-atomic measures on different circles, or with a measure charging no great circle, charge no great circle.
- Mixed projection body: for zonoids $X,Y$, $h_{\Pi(X,Y)}(u)=V(X|u^\perp,Y|u^\perp)$ (mixed area), so
  $\Pi(X+Y)=\Pi X+2\Pi(X,Y)+\Pi Y$. For a segment $aI_v$, $I_v=[-v,v]$, and a planar body $Q$ in a plane containing $v$:
  $|Q+aI_v|=|Q|+4a\,h_Q(Jv)$, $J$ the rotation by $90^\circ$ in that plane; $|aI_u+bI_v|=4ab|u\times v|$.
- Projection lemma (Paper 94, Lemma 3.7): $K_1$ origin-symmetric convex body, $C'\subset n^\perp$ planar:
  $\Pi(K_1+C')|n^\perp=\Pi K_1|n^\perp+4h_{K_1}(n)R_nC'$.
- (P2) is $GL(3)$-invariant: $\Pi^2(SK)=|\det S|\,S\,\Pi^2K$.
- Type $(\mathcal P_n)$ (Paper 94, Thm A(iii)): $\mu_d\neq0$; atoms $p_1,\dots,p_{n-1}$ on a great circle $L_0$, one atom $q\notin L_0$;
  $\mathcal R(\mu)=\mathcal L_c(\mu)=\{L_0\}\cup\{m_i=q\vee p_i\}$, each carrying a non-zero non-atomic part.
  So $K=Z+C_0+\sum_iD_i+s_qI_q+\sum_is_iI_{p_i}$ with $Z=Z(\mu_d)$ strictly convex, $C_0\subset\operatorname{span}L_0$,
  $D_i\subset\operatorname{span}m_i$ strictly convex planar bodies with $|C_0|,|D_i|>0$.

## 1. Plan

1. $n=3$ (triangle), normalized $p_i=e_i$: write the complete list of matching conditions of $\Pi^2K=cK$ that involve
   finitely many numbers (atoms; line parts evaluated at the coordinate directions; diffuse part evaluated at the poles).
2. Decide consistency (symbolically near the cube, numerically globally); look for an exact combination that is contradictory.
3. General $n\ge3$ (near-pencil).

## 2. Type $(\mathcal P_3)$: structure and the finite matching system

**Normalization.** By $GL(3)$-invariance take $p_i=e_i$ ($i=1,2,3$). Then the rich circles are $E_i=e_i^\perp$ and
$$K=Z+C_1+C_2+C_3+\textstyle\sum_i s_iI_i,\qquad I_i=[-e_i,e_i],\quad C_i\subset E_i,$$
with $Z=Z(\mu_d)$ strictly convex and $C_i$ strictly convex, $|C_i|>0$. Throughout $\{i,j,k\}=\{1,2,3\}$ and $J_i$ is the rotation by
$90^\circ$ in $E_i$ (for symmetric sets $J_iX=J_i^{-1}X$). Diagonal maps still act; they rescale $s_i$, so one may take $s_i=1$.

**Finite data of $K$.** $a_i=|C_i|$; $w^i_j=h_{C_i}(e_j)$ ($i\ne j$, six numbers, all $>0$ since $C_i$ is 2-dimensional);
$z_i=h_Z(e_i)$; $Y_i=Z|E_i$, $N_i=Y_i+C_i$ (the non-atomic part of the shadow $K|E_i$), $\zeta_i=|N_i|$;
$\nu_{ij}=h_{N_i}(e_j)=z_j+w^i_j$. Derived:
- face $P_i=F(K,e_i)-x=C_i+s_jI_j+s_kI_k$, area $A_i=a_i+4s_jw^i_k+4s_kw^i_j+4s_js_k$;
- $H_i=h_K(e_i)=z_i+w^j_i+w^k_i+s_i$;
- shadow $K|E_i=N_i+t_{ij}I_j+t_{ik}I_k$ with $t_{ij}=s_j+w^k_j$; $S_i=|K|E_i|=\zeta_i+4t_{ij}\nu_{ik}+4t_{ik}\nu_{ij}+4t_{ij}t_{ik}$.

**Lemma 2.1 (structure of $\Pi K$) [proved].** $\Pi K=W+G_1+G_2+G_3+\sum_iA_iI_i$, where
- $G_i=4s_iJ_iN_i\subset E_i$ (line part on $E_i$, non-atomic), so $|G_i|=16s_i^2\zeta_i$ and $h_{G_i}(e_k)=4s_i\nu_{ij}$;
- $W=\Pi Z+2\sum_l\Pi(Z,C_l)+2\sum_{l<m}\Pi(C_l,C_m)$ (diffuse part, charges no great circle).
So $\Pi K$ is again of type $(\mathcal P_3)$ with the same atoms $e_i$ and circles $E_i$.

*Proof.* Paper 94 Lemma 3.2 and Lemma 2.3. Atoms of $\Pi K$: at the poles $e_i$ of the rich circles $E_i$, mass
$|Z(\mu|_{E_i})|=|P_i|=A_i$. Line parts: by Lemma 3.2(2), on $e_i^\perp=E_i$ from the atom $e_i$ (mass $s_i$) paired with the part of $\mu$
off the rich circles through $e_i$, i.e. off $E_j\cup E_k$: this is $\mu_d+\mu_c|_{E_i}$ (the atoms $e_j,e_k$ lie on $E_k,E_j$), so by
Lemma 2.3(b) the line part generates $4s_iR_{e_i}((Z+C_i)|E_i)=4s_iJ_iN_i$. Everything else is diffuse by Lemma 2.3(c):
$\mu_d\wedge\mu_d$, $\mu_d\wedge\lambda_l$, $\lambda_l\wedge\lambda_m$ ($l\ne m$), where $\lambda_l$ generates $C_l$. $h_{G_i}(e_k)=4s_ih_{N_i}(J_i^{-1}e_k)=4s_ih_{N_i}(e_j)$. $\square$

**The matching conditions.** Write $\sigma_i=c/(4A_i)$, $\kappa_i=\sigma_i-4H_i$, $d_k=\zeta_k-a_k>0$, and let $N^L_i$ be the non-atomic part of
$\Pi K|E_i$. Applying Lemma 2.1 to $\Pi K$: $\Pi^2K$ has atoms $|F(\Pi K,e_i)|$ at $e_i$, line part $4A_iJ_iN^L_i$ on $E_i$, and a diffuse
part. By uniqueness of the generating measure and of its decomposition, $\Pi^2K=cK$ is equivalent to the three statements
(atoms) $|F(\Pi K,e_i)|=cs_i$; (lines) $4A_iJ_iN^L_i=cC_i$, i.e. $N^L_i=\sigma_iJ_iC_i$; (diffuse) $\mathrm{diff}(\Pi^2K)=cZ$.

**Proposition 2.2 (the finite system) [proved].** If $K$ is of type $(\mathcal P_3)$ (normalized) and $\Pi^2K=cK$, then for all
$\{i,j,k\}=\{1,2,3\}$:
$$\begin{aligned}
&(A_i)\quad cs_i=16s_i^2\zeta_i+16s_i(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k,\\
&(L_{ij})\quad \kappa_iw^i_j=d_k+4w^j_i\nu_{kj}+4s_iz_j,\\
&(D_i)\quad cz_i=\sigma_i^2a_i-16s_i^2\zeta_i+16\sigma_i\big(s_k\nu_{ki}w^i_j+s_j\nu_{ji}w^i_k\big)+64s_js_k\nu_{ki}\nu_{ji}.
\end{aligned}$$
(12 conditions: three $(A_i)$, six $(L_{ij})$ — one for each ordered pair —, three $(D_i)$.) Moreover $\kappa_i>0$, $d_k>0$.

*Proof.* $(A_i)$: $F(\Pi K,e_i)$ is a translate of $G_i+A_jI_j+A_kI_k$; $|G_i+A_jI_j|=|G_i|+4A_jh_{G_i}(J_ie_j)=|G_i|+16A_js_i\nu_{ij}$, and the
parallelogram term is $4A_jA_k$.
$(L_{ij})$: $h_{N^L_i}(e_k)=h_{\Pi K}(e_k)-(\text{atomic part of }\Pi K|E_i\text{ in direction }e_k)$. The atomic part of $\Pi K|E_i$ along $e_k$
consists of the atom $A_k$ and of $G_j|E_i$ ($G_j\subset E_j$ projects to a segment along $e_k$ of half-length $h_{G_j}(e_k)=4s_j\nu_{ji}$);
$W|E_i$ and $G_i$ are non-atomic. Hence $h_{N^L_i}(e_k)=S_k-A_k-4s_j\nu_{ji}$, and a direct expansion (code_C/`p3_symbolic.py`) gives
$S_k-A_k-4s_j\nu_{ji}=d_k+4w^j_i\nu_{kj}+4s_iz_j+4H_iw^i_j$. (Lines) gives $h_{N^L_i}(e_k)=\sigma_ih_{J_iC_i}(e_k)=\sigma_iw^i_j$.
$(D_i)$: $\mathrm{diff}(\Pi^2K)=\Pi(W+\sum G_l)-\sum_l|G_l|I_l$ (Lemma 2.1 applied to $\Pi K$), so its support at $e_i$ is
$|(W+\sum_lG_l)|E_i|-|G_i|$. Now $(W+G_i)|E_i=N^L_i=\sigma_iJ_iC_i$ by (lines), and $G_k|E_i$, $G_j|E_i$ are segments along $e_j$, $e_k$ of
half-lengths $4s_k\nu_{ki}$, $4s_j\nu_{ji}$. The area of $\sigma_iJ_iC_i+4s_k\nu_{ki}I_j+4s_j\nu_{ji}I_k$ is
$\sigma_i^2a_i+16\sigma_i(s_k\nu_{ki}w^i_j+s_j\nu_{ji}w^i_k)+64s_js_k\nu_{ki}\nu_{ji}$; (diffuse) gives the value $cz_i$.
Positivity: $d_k=|Y_k|+2V(Y_k,C_k)>0$, and $(L_{ij})$ then gives $\kappa_i>0$. $\square$

Remarks. (a) The support evaluation $h_{\Pi^2K}(e_i)=ch_K(e_i)$ used in Prop. 9.3 of constructor B is a linear combination of the
12 conditions: with $\mathrm{Ev}_i:=cH_i-|\Pi K|E_i|$ and the conditions written as "LHS $-$ RHS",
$\mathrm{Ev}_i=(D_i)+(A_i)+4A_j\big[(L_{ji})-(L_{ij})\big]+4A_k\big[(L_{ki})-(L_{ik})\big]$. Verified symbolically in `code_C/p3_symbolic.py` (output `p3_symbolic.json`). So Prop. 9.3 is
not an extra condition. (b) Counting: unknowns $c,s,a,w,z,\zeta$ (19), minus the 3-dimensional diagonal group, against 12 conditions
$(A),(L),(D)$ — the finite system alone is underdetermined by 4, so any contradiction must use positivity / realizability.

**Equivalent symmetric form of the line conditions [proved].** Put $\tau_i:=\sigma_i-4s_i$ and
$h_k:=h_W(e_k)=d_k+4w^i_j\nu_{ki}+4w^j_i\nu_{kj}+4w^i_jw^j_i$ (support of the diffuse part of $\Pi K$; symmetric in $i,j$). Then
$$(L_{ij})\iff \tau_iw^i_j-4s_iz_j=h_k,\qquad\text{so for each }k:\quad \tau_iw^i_j-4s_iz_j=\tau_jw^j_i-4s_jz_i=h_W(e_k).$$
(Geometrically: $N^L_i=W|E_i+G_i=\sigma_iJ_iC_i$ read in direction $e_k$, using $h_{G_i}(e_k)=4s_i\nu_{ij}$.) Substituting this into
$(D_i)$: $cz_i=\sigma_i^2a_i-16s_i^2\zeta_i+64s_i(s_k\nu_{ki}\nu_{ij}+s_j\nu_{ji}\nu_{ik})+16(s_k\nu_{ki}h_k+s_j\nu_{ji}h_j)+64s_js_k\nu_{ki}\nu_{ji}$.
Also $\Lambda_k:=S_k-A_k=4s_i\nu_{ij}+4s_j\nu_{ji}+h_k$ identically.

*Why the symmetric proof does not transfer verbatim.* In Prop. 2.4, $d$ enters $(L)$ twice (through $h$ and through
$\tau\ni4s\zeta/A$) and the two contributions combine to $-d(1-4w/A)<0$, which yields $(\dagger)$. In general $(L_{ij})$ contains
$-d_k$ (via $h_k$) and $+\frac{4s_iw^i_j}{A_i}d_i$ (via $\tau_i$, after eliminating $c$ by $(A_i)$): different indices. Summing all six
$(L_{ij})$ with weight 1 ($s=1$) makes every $d_k$-coefficient $2-\frac{4}{A_k}(w^k_i+w^k_j)\ge1>0$, so it yields one weighted upper
bound for $z$; but the coefficient of $z_m$ in that bound is $-2a_m+A_m\sum_{i\ne m}(4+a_i)/A_i$, which is not sign-definite. So
the general case needs a genuinely 9-variable argument (see §3).

**Realizability constraints on the finite data [proved].** For a (normalized) $(\mathcal P_3)$ body:
(R1) $0<a_i<4w^i_jw^i_k$ ($C_i$ is strictly convex inside the box $[-w^i_j,w^i_j]\times[-w^i_k,w^i_k]$);
(R2) $a_i<\zeta_i<4\nu_{ij}\nu_{ik}$ (same for $N_i$; $d_i=|Y_i|+2V(Y_i,C_i)>0$);
(R3) if $\Pi^2K=cK$: $\sigma_i^2a_i=|N^L_i|>|G_i|=16s_i^2\zeta_i$, because $N^L_i=W|E_i+G_i$ and $W|E_i$ is 2-dimensional
($W\supseteq\Pi Z$ and $Z$ is full-dimensional);
(R4) $\kappa_i>0$ and $d_i\le 4z_jz_k+4(z_jw^i_k+z_kw^i_j)$ (box bounds for $|Y_i|$ and $2V(Y_i,C_i)$).

**Proposition 2.3 (no $(\mathcal P_3)$ fixed point near the cube) [proved].** Normalize $s_i=1$. For every $M\ge1$ there is
$\varepsilon_0(M)>0$ such that no $(\mathcal P_3)$ body with $\Pi^2K=cK$ satisfies
$$\max(w^i_j,z_i)\le\varepsilon,\qquad \min_{i\neq j}w^i_j\ge\varepsilon/M,\qquad \varepsilon<\varepsilon_0(M).$$
*Proof.* All $O(\cdot)$ constants below are absolute (no dependence on $M$ until the last line).
(i) By (R1),(R2): $a_i\le4\varepsilon^2$, $\zeta_i\le16\varepsilon^2$; $A_i=4+O(\varepsilon)$, $H_i=1+O(\varepsilon)$.
(ii) $(A_i)$ gives $c=16\zeta_i+16(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k=64+O(\varepsilon)$; hence $\sigma_i=c/(4A_i)=4+O(\varepsilon)$ and
$\kappa_i=\sigma_i-4H_i=O(\varepsilon)$.
(iii) $(L_{ij})$: $4z_j=\kappa_iw^i_j-d_k-4w^j_i\nu_{kj}\le\kappa_iw^i_j=O(\varepsilon^2)$. Then (R4) gives $d_i=O(\varepsilon^3)$.
(iv) Expanding $\kappa_i=c/(4A_i)-4H_i$ with $c$ from $(A_i)$ and $z,\zeta,a=O(\varepsilon^2)$:
$\kappa_i=4(w^j_k+w^k_j)+O(\varepsilon^2)$ (symbolic: `p3_symbolic.json`, key `kappa_first_order`).
(v) Consider $E_{ij}:=\big[\mathrm{RHS}(D_j)-cz_j\big]-\tfrac c4\big[\kappa_iw^i_j-d_k-4w^j_i\nu_{kj}-4z_j\big]$, which vanishes; the
explicit $cz_j$ terms cancel. Term by term, using (i)–(iv) ($\sigma_j=4+O(\varepsilon)$, $\nu-w=O(\varepsilon^2)$,
$\sigma_j^2a_j-16\zeta_j=(\sigma_j^2-16)a_j-16d_j=O(\varepsilon^3)$, $\tfrac c4d_k=O(\varepsilon^3)$):
$$0=E_{ij}=64(w^i_jw^j_k+w^k_jw^j_i)+64w^i_jw^k_j-64(w^k_j+w^j_k)w^i_j+64w^j_iw^k_j+O(\varepsilon^3)=128\,w^j_iw^k_j+O(\varepsilon^3).$$
(symbolic: key `D_minus_L`, which is $E_{ij}/c$ at order $\varepsilon^2$: $2w^j_iw^k_j/s_i$.) Since $w^j_iw^k_j\ge\varepsilon^2/M^2$, this is
impossible for $\varepsilon<\varepsilon_0(M)$. $\square$

**Proposition 2.4 (no $S_3$-symmetric $(\mathcal P_3)$ fixed point) [proved].** There is no $(\mathcal P_3)$ body with
$\Pi^2K=cK$ whose normalized finite data are $S_3$-symmetric: $s_i=1$, $w^i_j=w$, $z_i=z$, $a_i=a$, $\zeta_i=\zeta$ for all $i\ne j$.
(This holds e.g. if $K$ is invariant under all permutations of the coordinates; only the twelve numbers need to be symmetric, not
the body. See Cor. 2.5 for the cyclic group.) No smallness is assumed.

*Proof.* Put $A=a+8w+4$, $H=z+2w+1$, $\nu=z+w$, $d=\zeta-a>0$. The twelve conditions collapse to three.
$(A)$: $c=16\zeta+32A\nu+4A^2$, hence $\sigma=c/(4A)=4\zeta/A+8\nu+A$ and $\kappa=\sigma-4H=4\zeta/A+4z+8w+a$.
$(L)$: $\kappa w=d+4w\nu+4z$ $\iff$ $4z=4w^2+aw+\frac{4aw}{A}-d\big(1-\frac{4w}{A}\big)$.
$(D)$: $4A\sigma z=\sigma^2a-16\zeta+32\sigma\nu w+64\nu^2$.
Since $A>8w$ and $A\ge4$, $1-4w/A>\tfrac12$ and $(L)$ with $d>0$ gives
$$z<w^2+\tfrac{aw}{4}+\tfrac{aw}{A}\le w^2+\tfrac{aw}{2}.\qquad(\dagger)$$
Solve $(L)$ for $d=\dfrac{a^2w+12aw^2+8aw-4az+32w^3+16w^2-32wz-16z}{a+4w+4}$ and substitute into $(D)$ (with $\sigma$ from $(A)$). Exactly
(`code_C/p3_symmetric_exact.py`):
$$4A\sigma z-\big(\sigma^2a-16\zeta+32\sigma\nu w+64\nu^2\big)=-\frac{(a+4w)\,Q(w,a,z)}{(a+4w+4)^2},$$
$$\begin{aligned}Q={}&a^4+44a^3w+12a^3z+24a^3+592a^2w^2+288a^2wz+624a^2w+32a^2z^2+144a^2z+160a^2+2368aw^3+1216aw^2z\\
&+3584aw^2+128awz^2+1024awz+1728aw+192az+256a+2560w^4+1024w^3z+4864w^3+768w^2z+2816w^2+512w\\
&-256wz^2-512wz-256z^2-256z.\end{aligned}$$
By $(\dagger)$ and $z>0$, each negative monomial is strictly dominated by positive ones:
$256z<256w^2+128aw\le2816w^2+1728aw$; $512wz<512w^3+256aw^2\le4864w^3+3584aw^2$; $256z^2<256w^2z+128awz\le768w^2z+1024awz$;
$256wz^2<256w^3z+128aw^2z\le1024w^3z+1216aw^2z$. So $Q>0$, the left side is $<0$, and $(D)$ fails. $\square$

Numerically (`p3_symmetric.py`, 819 238 realizable grid points with $w\in[10^{-3},10^3]$): the scaled $(D)$-residual lies in
$[-10.1,-0.118]$, never near $0$ — consistent with the proof. Note that only $d>0$, $z>0$ were used, not (R1)–(R3).

**Corollary 2.5 (cyclic symmetry) [proved].** There is no $(\mathcal P_3)$ fixed point whose normalized data are invariant under the
cyclic permutation $1\to2\to3\to1$ of indices (e.g. $K$ invariant under the coordinate cycle $e_1\to e_2\to e_3\to e_1$; then
$s_1=s_2=s_3$ and the normalization is a homothety).
*Proof.* Cyclic invariance gives $z_i=z$, $a_i=a$, $\zeta_i=\zeta$, $\kappa_i=\kappa$, but only $w^1_2=w^2_3=w^3_1=:w_+$ and
$w^1_3=w^2_1=w^3_2=:w_-$. Then $(L_{12})$: $\kappa w_+=d+4w_-(z+w_-)+4z$ and $(L_{21})$: $\kappa w_-=d+4w_+(z+w_+)+4z$. Subtracting,
$(w_+-w_-)(\kappa+4z+4w_++4w_-)=0$, and $\kappa>0$ forces $w_+=w_-$. The data are then $S_3$-symmetric, and Prop. 2.4 applies. $\square$

*Meaning.* The two ways the mixed term $w^j_iw^k_j$ (the mixed area $V(C_j|E_k,C_k)$ in the $e_k$-direction) enters — through the
diffuse part of $\Pi K$ it lowers the line equation's prediction for $z_j$, through the projections of the line parts $G_k$ it raises
the diffuse prediction — have opposite signs. Near the cube nothing else is large enough to compensate. Away from the cube the
compensating terms are $d_k$ and the deviations of $\sigma_j,\kappa_i$ from their cube values; the question is whether they can.

## 3. Numerics for the general (asymmetric) finite $(\mathcal P_3)$ system [numerical]

**How the diffuse part enters.** No functional form of $Z$ (or $W$) is assumed. $Z$ enters only through the six numbers
$z_i=h_Z(e_i)$ and $d_i=|Y_i|+2V(Y_i,C_i)$ ($Y_i=Z|E_i$), which are treated as free positive unknowns, optionally subject to the box
bound (R4). $W$ enters only through $h_W(e_k)$, which is an explicit expression in the finite data, and through $|N^L_i|$, which is
replaced by $\sigma_i^2a_i$ (line matching). The planar parts enter only through $a_i,w^i_j$ (and (R1)). So the numerics test a
*relaxation*: infeasibility of the finite system implies non-existence of $(\mathcal P_3)$ fixed points; feasibility would prove nothing.

**Setup.** $s_i=1$; unknowns $(c,a,w,z,d)\in\mathbb R^{16}_{>0}$, log-parametrized; residuals = the 12 conditions of Prop. 2.2, each
divided by the sum of absolute values of its terms (dimensionless). Scripts in `code_C/`; all runs `nice -n 10`, one thread each,
timeouts; data files < 4 KB.

| run | constraints | box for log-variables | starts | result |
|---|---|---|---|---|
| `p3_search.py` (16 unknowns, raw) | none | free | 200 | 21 converged, 0 realizable; best realizability margin $-6.9\cdot10^{-5}$ at a degenerate point ($c\approx2.4\cdot10^4$, several data $\sim10^{-7}$) |
| `p3_reduced_search.py` ($\kappa,d$ eliminated linearly) | margins maximized by SLSQP | free | 120 | 5 converged, all with some margin $\le-0.068$ |
| `p3_penalty.py`, $\tau=0.02$ | (R1)–(R3), $\kappa>0$ hinge | free | 80 | objective $\to9.4\cdot10^{-9}$ only with $c$ at the clip ($e^{30}$) and $d_i\ll z_jz_k$: $Z$ degenerating to a segment along $(1,1,1)$ — not a solution |
| `p3_penalty.py`, $\tau=0$ | same | free | 80 | objective $2.2\cdot10^{-9}$ at a multi-scale near-cube point ($w^1_3\approx1.5\cdot10^{-2}$, $w^2_3\approx7\cdot10^{-3}$, $w^3_\cdot\sim10^{-5}$, $w^1_2,w^2_1\sim10^{-7}$; $c\approx65.4$): $C_1,C_2$ degenerating to segments along $e_3$ — not a solution |
| `p3_bounded.py`, $B=3,6,9$ | (R1)–(R4) hinge | $[-B,B]$ ($\log c\in[0,3B]$) | 40, 40, 60 | min objective $7.9\cdot10^{-3}$, $3.2\cdot10^{-4}$, $1.8\cdot10^{-5}$; minimizers on the box boundary: 40/40, 40/40, 58/60 |
| `p3_bounded_nopen.py`, $B=6$ | **none** (only positivity) | $[-6,6]$ | 40 | min objective $1.7\cdot10^{-4}$, 40/40 on the boundary |
| `p3_bounded_all.py`, $B=4,9$ | (R1)–(R4) | $[-B,B]$ | 60, 60 | $B=4$: 60/60 on boundary (min $1.9\cdot10^{-3}$); $B=9$: one interior local min, objective $1.6\cdot10^{-4}$ (9× worse than the boundary min $1.8\cdot10^{-5}$), and even it has coordinates within $0.02$ of the box |

**Reading.** In every box the residual is bounded away from $0$ and is minimized on the boundary; the bound decays as the box grows,
i.e. the system is approximately solvable only along degenerate directions (the parallelepiped family with planar parts collapsing
to segments, or the diffuse part collapsing to a segment with $c\to\infty$). This is what one expects if the finite system has
**no** positive solution at all, even without (R1)–(R4). It is evidence, not proof: solutions with ratios beyond $e^{\pm9}$ are not
excluded. A random-sampling test of a stronger pointwise statement ("each $(D_i)$ fails once $(A),(L)$ are imposed", `p3_linear_elim.py`)
is inconclusive: of 85 admissible samples (out of 600 000), $\min_i$ of the scaled $(D_i)$-residual was always $\le-0.22$, but single
$(D_i)$ residuals can be positive, and the three values of $c$ from $(A_i)$ disagree on those samples.

## 4. General $n\ge3$ (near-pencil)

**Normalization [proved].** A linear map fixing $\operatorname{span}L_0$ pointwise and sending $q$ to a normal of it preserves type
$(\mathcal P_n)$ (push-forward of the generating measure preserves atoms, great circles and non-atomic parts) and (P2). So take
$\operatorname{span}L_0=E_3$, $q=e_3$, unit $p_i\in E_3$ ($1\le i\le n-1$), $m_i=\operatorname{span}(e_3,p_i)$, and
$K=Z+C_0+\sum_iD_i+s_qI_{e_3}+\sum_is_iI_{p_i}$, $C_0\subset E_3$, $D_i\subset m_i$. For $n=3$ one may further take $p_1\perp p_2$
(§2); for $n=4$, $p_3=(e_1+e_2)/\sqrt2$; for $n\ge5$ the cross-ratios of the lines $\mathbb Rp_i$ are invariants.

**Lemma 4.1 (structure of $\Pi K$) [proved].** With $N_0=(Z+C_0)|E_3$:
$$\Pi K=W+G_0+\sum_iG_i+A_0I_{e_3}+\sum_iA_iI_{J_3p_i},\qquad
\begin{cases}A_0=|C_0+\sum_is_iI_{p_i}|,\quad A_i=|D_i+s_qI_{e_3}+s_iI_{p_i}|,\\
G_0=4s_qJ_3N_0\subset E_3,\qquad G_i=4s_iR_{p_i}\big((Z+\textstyle\sum_{l\ne i}D_l)|p_i^\perp\big)\subset p_i^\perp,\\
W=\Pi Z+2\Pi(Z,C_0+\sum_lD_l)+2\sum_l\Pi(C_0,D_l)+2\sum_{l<m}\Pi(D_l,D_m)\ \text{(diffuse)}.\end{cases}$$
So $\Pi K$ is of type $(\mathcal P_n)$ with atoms $J_3p_i$ on $E_3$ and $e_3$ off it; rich circles $E_3$ and $p_i^\perp=\operatorname{span}(e_3,J_3p_i)$.
*Proof.* Paper 94 Lemmas 3.2, 2.3. Rich circles of $K$ through $p_i$: exactly $E_3$ and $m_i$; through $e_3$: the $m_l$. Off
$E_3\cup m_i$ the measure is $\mu_d+\sum_{l\ne i}\lambda_{D_l}$ (no atoms), giving $G_i$; off $\bigcup_lm_l$ it is $\mu_d+\lambda_{C_0}$, giving $G_0$.
$G_i$ is non-atomic because $\mu_d$ charges no great circle and $m_l\not\ni p_i$ for $l\ne i$ (Lemma 2.3(b)). Atoms at the poles $e_3$ (of
$E_3$) and $J_3p_i$ (of $m_i$) with the face areas as masses. The rest is diffuse by Lemma 2.3(c). $\square$

**Matching equations [proved].** Applying Lemma 4.1 to $\Pi K$ (atoms of $\Pi^2K$ at the poles $e_3$ of $E_3$ and $p_i$ of $p_i^\perp$ — the atom
directions of $K$ are reproduced automatically), $\Pi^2K=cK$ is equivalent to: atoms $|F(\Pi K,e_3)|=cs_q$, $|F(\Pi K,p_i)|=cs_i$; lines
$$(\star)\ \ cC_0=4A_0J_3(W|E_3)+16A_0s_q\,N_0,\qquad(\star\star)\ \ cD_i=4A_iR_{J_3p_i}\Big(\big(W+\textstyle\sum_{l\ne i}G_l\big)\Big|m_i\Big);$$
diffuse $cZ=\Pi W+2\Pi(W,G_0+\sum_lG_l)+2\sum_l\Pi(G_0,G_l)+2\sum_{l<m}\Pi(G_l,G_m)$. For $n=3$ these are exactly §2 ($E_3$, $m_1=E_2$, $m_2=E_1$).

**Lemma 4.2 (the base family) [proved].** Every prism $P=s_qI_{e_3}+\sum_is_iI_{p_i}$ over a zonogon satisfies $\Pi^2P=16A_0s_q\,P$ with
$A_0=4\sum_{i<l}s_is_l|p_i\times p_l|$. *Proof.* $\Pi P=A_0I_{e_3}+\sum_i4s_qs_iI_{J_3p_i}$ (generators $4s_as_b\,v_a\times v_b$); then
$\Pi^2P=4\sum_{i<l}(4s_qs_i)(4s_qs_l)|p_i\times p_l|\,I_{e_3}+\sum_i4A_0(4s_qs_i)I_{p_i}=16A_0s_q(s_qI_{e_3}+\sum_is_iI_{p_i})$. $\square$
So type $(\mathcal P_n)$ = base prism + planar decorations $C_0,D_i$ + diffuse $Z$, exactly as $(\mathcal P_3)$ = box + decorations.

**What does not carry over [open].** For $n\ge4$ the planes $m_l$ are not mutually orthogonal, so $G_l|m_i$ ($l\ne i$) is a
2-dimensional linear image of $(Z+\sum_{m\ne l}D_m)|p_l^\perp$, and evaluating $(\star\star)$ at $e_3$ or $p_i$ brings in support values
of $D_m$ and $Z$ at non-coordinate directions ($h_{D_m}$ at $v|m_m$ for $v\in p_l^\perp$). The finite system no longer closes on a fixed
finite set of numbers. The second-order near-prism analysis (analogue of Prop. 2.3) should still go through: the term that gives the
obstruction for $n=3$, $128\,w^j_iw^k_j$, is the $e_3$-height of one vertical decoration times the horizontal width of another. For
$n\ge4$ its analogue is a positive sum over pairs $l\ne i$ with angle factors $|p_i\times p_l|$, and the remaining second-order terms
would have to cancel as they do for $n=3$. I did not carry out this computation; it is **[open]**.

## 5. Ledger and the smallest missing lemma

| claim | status |
|---|---|
| Lemma 2.1 (structure of $\Pi K$, $n=3$) | [proved] |
| Prop. 2.2 (finite system: 3 atom, 6 line, 3 diffuse conditions) | [proved]; identities checked symbolically (`p3_symbolic.py`) |
| Remark (a): constructor B's Prop. 9.3 evaluation = $(D_i)+(A_i)+4A_j[(L_{ji})-(L_{ij})]+4A_k[(L_{ki})-(L_{ik})]$ | [proved] (symbolic) |
| Symmetric form $\tau_iw^i_j-4s_iz_j=h_W(e_k)=\tau_jw^j_i-4s_jz_i$ | [proved] |
| Realizability (R1)–(R4) | [proved] |
| Prop. 2.3: no $(\mathcal P_3)$ fixed point near the cube with comparable widths ($w^i_j\in[\varepsilon/M,\varepsilon]$, $z\le\varepsilon$, $\varepsilon<\varepsilon_0(M)$) | [proved] |
| Prop. 2.4: no $(\mathcal P_3)$ fixed point with $S_3$-symmetric normalized data, any size | [proved] (exact factorization, `p3_symmetric_exact.py`) |
| Cor. 2.5: same with only cyclic symmetry ($(L)$ forces $w_+=w_-$) | [proved] |
| The general finite $(\mathcal P_3)$ system has no positive solution | [numerical] (§3); not proved |
| Lemma 4.1, matching equations, Lemma 4.2 for general $n$ | [proved] |
| Near-prism exclusion for $n\ge4$; finite closure for $n\ge4$ | [open] |
| **Lemma M** | **not complete**: open for $(\mathcal P_3)$ outside the symmetric and near-cube cases, and for $(\mathcal P_n)$, $n\ge4$ |

**Smallest missing lemma (for $n=3$).**
> **Lemma F3.** The 12 polynomial equations $(A_i),(L_{ij}),(D_i)$ of Prop. 2.2 (with $s_i=1$, $\zeta_i=a_i+d_i$, $\sigma_i=c/(4A_i)$,
> $\kappa_i=\sigma_i-4H_i$) have no solution with $c,a_i,w^i_j,z_i,d_i>0$.

Lemma F3 ⇒ no $(\mathcal P_3)$ fixed point (by Prop. 2.2), hence Lemma M for $n=3$. It is a purely semi-algebraic statement in 16
positive variables (12 equations; the complex solution set has dimension 4). Proved: the $S_3$-symmetric and cyclic slices
(Prop. 2.4, Cor. 2.5) and a neighbourhood of the cube with comparable widths (Prop. 2.3). Evidence: §3 — no interior approximate solutions in boxes of ratio up to
$e^{\pm9}$, with or without (R1)–(R4). The two places where approximate solutions accumulate (planar parts collapsing to segments
near the box; $Z$ collapsing to a segment with $c\to\infty$) are where a proof must be most careful. The positivity-only form of
Lemma F3 is presumably stronger than needed: (R1)–(R4) and the shape equations $(\ast)$, $(\ast\ast)$ give more.
A natural route, modelled on Prop. 2.4: use $(L)$ and $d>0$ to bound $z$ from above and show that $(D)$ then fails. In the
asymmetric case the six $(L_{ij})$ mix $d_i$ and $d_k$ (§2, "Why the symmetric proof does not transfer"), so one needs a weighted
combination with variable-dependent weights, i.e. a Positivstellensatz-type certificate.

**For $n\ge4$** the smallest missing piece comes first: a closed finite reduction of $(\star),(\star\star)$ at the atom directions, or a
proof of the near-prism exclusion (§4, [open]).

The secondary target (Lemma S*) was not attempted in this pass. No counterexample was found: nothing suggests a genuine
$(\mathcal P_n)$ fixed point.
