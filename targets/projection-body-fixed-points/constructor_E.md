# Constructor E (fifth pass) — type $(\mathcal P_4)$ (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

**Status (final, 08:15 UTC; main result found 06:19 UTC).**
- **Type $(\mathcal P_4)$ is excluded** by an exact certificate for D's closed system with **all four masses free**
  (`code_E/cert_P4.json`; `code_E/verify_cert.py cert_P4.json` prints `VERIFIED`) — Theorem 3.1, [proved] modulo the derivation of
  the system (C's Lemma 4.1 / D §6, verified by the hostile audit CD; re-derived in §1). Not yet audited (ROLES.md).
- Consequence: a solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has **at most four atoms** is strictly convex or a
  linear image of a prism $C\times[-1,1]$ (Corollary 3.2).
- Normal form (§1.3): every configuration of three lines is equivalent, by an explicit monomial rescaling, to the symmetric system with
  all $\theta_{lm}=1$; in it the indices $1,2,3$ can be permuted, and all coefficients are integers.
- $n=5$ (§5): Klein-symmetric normal form with one parameter $u>0$ (the cross-ratio); exact certificates on five slices
  $u\in\{\frac1{10},\frac14,\frac12,1,\frac43\}$, all masses 1 (Proposition 5.2). The general $(\mathcal P_5)$ case (free masses, free $u$) remains open.
- All seven certificates: `cd code_E && python3 verify_all.py` prints `VERIFIED` for each and `ALL VERIFIED` (about 1 s).

Tags: [proved] (full proof or exact certificate here), [conditional on X], [numerical] (evidence only), [failed], [open].

**What I read.** `targets/ROLES.md`; `NOTE.md`; `AUDIT.md`; `constructor_C.md`; `constructor_D.md`; `audit_hostile_CD.md`;
Paper 94 (`paper/projection-body-fixed-points/main.tex`: Theorem A, Theorem 4.4); `code_D/pn_system.py`, `pn_check.py`, `lp_n4*.py`,
`polyd.py`. No git write; I write only this file and `code_E/`.

---

## 1. The $(\mathcal P_4)$ system

### 1.1 Setting and unknowns
Type $(\mathcal P_n)$ (Paper 94, Theorem 4.4(iii)): $\mu_d\ne0$; atoms $q_1,\dots,q_{n-1}$ on a great circle $L_0$ and one atom $p\notin L_0$;
the rich circles are $L_0$ and $m_k=\mathrm{span}(p,q_k)$, each carrying a non-zero non-atomic part. A linear map
sends $\mathrm{span}\,L_0$ to $E_3=e_3^\perp$ and $p$ to $e_3$; type $(\mathcal P_n)$ and $\Pi^2K=cK$ are preserved
($\Pi^2(SK)=|\det S|\,S\,\Pi^2K$; linear maps preserve atoms, great circles, non-atomic parts). So (C §4)
$$K=Z+C_0+\sum_{l=1}^{N}D_l+s_qI_{e_3}+\sum_{l=1}^Ns_lI_{p_l},\qquad N=n-1,\quad I_v=[-v,v],$$
with $p_l\in E_3$ unit, pairwise independent; $Z=Z(\mu_d)$ full-dimensional, charging no great circle; $C_0\subset E_3$, $D_l\subset m_l=\mathrm{span}(e_3,p_l)$
2-dimensional origin-symmetric strictly convex; $s_q,s_l>0$. $J$ = rotation by $90^\circ$ in $E_3$, $\theta_{lm}=|p_l\times p_m|>0$ ($l\ne m$).

**For $n=4$ the configuration is unique up to $GL(3)$:** $PGL(2)$ is sharply 3-transitive on lines of $E_3$, so we may take
$p_1=e_1$, $p_2=e_2$, and $p_3$ any fixed third direction (D: $(3/5,4/5)$; §1.3: the normal form). The maps preserving the four lines
are $\mathrm{diag}(\alpha,\alpha,t)$; they rescale $s_l\mapsto\alpha s_l$, $s_q\mapsto|t|s_q$, so two of the four masses can be normalized and
**two genuine parameters remain**. The certificate below keeps all four masses as variables, so no normalization of masses is used.

**Unknowns** (D §6; the names are those of `code_E/sysn.py`):

| unknown | meaning | sign on a $(\mathcal P_n)$ body |
|---|---|---|
| $a_0$, $x_l$ | $\lvert C_0\rvert$, $h_{C_0}(Jp_l)$ | $>0$ ($C_0$ 2-dimensional, origin-symmetric) |
| $y_l$, $z_3$ | $h_Z(Jp_l)$, $h_Z(e_3)$ | $>0$ ($Z$ full-dimensional) |
| $a_l$, $w_l$, $v_l$ | $\lvert D_l\rvert$, $h_{D_l}(p_l)$, $h_{D_l}(e_3)$ | $>0$ ($D_l$ 2-dimensional in $m_l\ni p_l,e_3$) |
| $d_0$ | $\lvert(Z+C_0)\vert E_3\rvert-\lvert C_0\rvert$ | $\ge\lvert Z\vert E_3\rvert>0$ (Brunn–Minkowski: $\lvert X+Y\rvert\ge\lvert X\rvert+\lvert Y\rvert$) |
| $e_l$ | $\lvert N_l\rvert-\sum_{m\ne l}\theta_{lm}a_m$, $N_l=(Z+\sum_{m\ne l}D_m)\vert p_l^\perp$ | $\ge\lvert Z\vert p_l^\perp\rvert>0$ (as $\lvert D_m\vert p_l^\perp\rvert=\theta_{lm}a_m$) |
| $\kappa_0$, $\kappa_l$ | $\sigma_0-4H_0$, $\sigma_l-4H_l$, $\sigma_0=c/(4A_0)$, $\sigma_l=c/(4A_l)$ | $>0$ (Lemma 1.1(c)) |
| $s_q$, $s_l$ | masses of the atoms | $>0$ |

So **all $6n-2$ unknowns and all $n$ masses are strictly positive**; nothing is merely nonnegative. (The certificate in fact needs much
less: every unknown $\ge0$ and $a_l\kappa_l>0$ for one $l$, or $a_0\kappa_0>0$, already gives $Q>0$; see §2.3.)

### 1.2 Derivation (re-derived independently of `pn_system.py`)
Derived quantities: $\zeta_0=a_0+d_0$, $\zeta_l=\sum_{m\ne l}\theta_{lm}a_m+e_l$, $\eta_l=h_{N_l}(e_3)=z_3+\sum_{m\ne l}v_m$,
$\xi_l=h_{N_l}(Jp_l)=y_l+\sum_{m\ne l}\theta_{lm}w_m$ (because $h_{D_m}(Jp_l)=\lvert\langle Jp_l,p_m\rangle\rvert w_m=\theta_{lm}w_m$),
$$A_0=a_0+4\sum_ls_lx_l+4\sum_{l<m}\theta_{lm}s_ls_m,\quad A_l=a_l+4s_qw_l+4s_lv_l+4s_qs_l,\quad
H_0=z_3+\sum_lv_l+s_q,\quad H_l=y_l+x_l+\sum_{m\ne l}\theta_{lm}(w_m+s_m).$$
$A_0=\lvert F(K,e_3)\rvert$ ($F(K,e_3)$ is a translate of $C_0+\sum s_lI_{p_l}$), $A_l=\lvert F(K,Jp_l)\rvert$ (translate of $D_l+s_qI_{e_3}+s_lI_{p_l}$),
$H_0=h_K(e_3)$, $H_l=h_K(Jp_l)$. Area rule used throughout: for planar $Q$ and unit $u_l$ in its plane,
$\lvert Q+\sum t_lI_{u_l}\rvert=\lvert Q\rvert+4\sum t_lh_Q(J'u_l)+4\sum_{l<m}t_lt_m\lvert u_l\times u_m\rvert$ ($J'$ the rotation by $90^\circ$ in that plane).

*Structure (C's Lemma 4.1).* $\Pi K=W+G_0+\sum G_l+A_0I_{e_3}+\sum A_lI_{Jp_l}$ with $G_0=4s_qJN_0$, $N_0=(Z+C_0)\vert E_3$,
$G_l=4s_lR_{p_l}N_l\subset p_l^\perp=\mathrm{span}(e_3,Jp_l)$, and $W$ charging no great circle. I re-checked the bookkeeping of every pair in
$\mu\wedge\mu$: atom–atom pairs give $4s_ls_m\theta_{lm}\to e_3$, $4s_qs_l\to Jp_l$; $s_l$ with $C_0$ gives the atom $4s_lx_l$ at $e_3$, $s_l$ with $D_l$ the atom
$4s_lv_l$ at $Jp_l$, $s_q$ with $D_l$ the atom $4s_qw_l$ at $Jp_l$; $s_q$ with $\mu_d+\lambda_{C_0}$ gives $G_0$; $s_l$ with $\mu_d+\sum_{m\ne l}\lambda_{D_m}$ gives
$G_l$, non-atomic because $m_m\not\ni p_l$ for $m\ne l$; $\lambda\wedge\lambda$ on one circle gives the atoms $a_0$, $a_l$; all other products charge no great
circle. Supports used below: $h_{G_0}(p_l)=4s_q(y_l+x_l)$, $h_{G_l}(e_3)=4s_l\xi_l$, $h_{G_l}(Jp_l)=4s_l\eta_l$, $h_{G_m}(p_l)=4s_m\theta_{lm}\eta_m$, $\lvert G_0\rvert=16s_q^2\zeta_0$,
$\lvert G_l\rvert=16s_l^2\zeta_l$.

*Matching.* $\Pi K$ is again of type $(\mathcal P_4)$ (atoms $Jp_l$ on $E_3$, $e_3$ off it; planar parts $G_0$, $G_l$; masses $A_0$, $A_l$; diffuse $W$),
so the same lemma describes $\Pi^2K$, and by uniqueness of the generating measure and of its decomposition $\Pi^2K=cK$ is equivalent to
(atoms) $A'_0=cs_q$, $A'_l=cs_l$; (lines) $4A_0J((W+G_0)\vert E_3)=cC_0$ and $4A_lR((W+\sum_{m\ne l}G_m)\vert m_l)=cD_l$; (diffuse) $W'=cZ$. Reading
these at the coordinate directions:
- $(\mathrm{At}_0)$ $cs_q=\lvert G_0+\sum A_lI_{Jp_l}\rvert=16s_q^2\zeta_0+16s_q\sum_lA_l(y_l+x_l)+4\sum_{l<m}\theta_{lm}A_lA_m$;
- $(\mathrm{At}_l)$ $cs_l=\lvert G_l+A_0I_{e_3}+A_lI_{Jp_l}\rvert=16s_l^2\zeta_l+16s_l(A_0\eta_l+A_l\xi_l)+4A_0A_l$;
- $(\mathrm L^0_l)$ line part on $E_3$ at $p_l$: $\sigma_0x_l=h_W(p_l)+h_{G_0}(p_l)=S_l-\sum_{m\ne l}\theta_{lm}(A_m+4s_m\eta_m)$, where
  $S_l=h_{\Pi K}(p_l)=\lvert K\vert p_l^\perp\rvert=\zeta_l+4\alpha_l\xi_l+4\beta_l\eta_l+4\alpha_l\beta_l$, $\alpha_l=s_q+v_l$, $\beta_l=x_l+\sum_{m\ne l}\theta_{lm}s_m$
  ($K\vert p_l^\perp=N_l+\alpha_lI_{e_3}+\beta_lI_{Jp_l}$); the unknown $h_W(p_l)$ is eliminated through $S_l$;
- $(\mathrm L^p_l)$ line part on $m_l$ at $e_3$: $\sigma_lw_l=h_W(e_3)+4\sum_{m\ne l}s_m\xi_m$, with
  $h_W(e_3)=\lvert K\vert E_3\rvert-A_0-4\sum s_m\xi_m=d_0+4\sum_mw_m(y_m+x_m)+4\sum_{m<m'}\theta_{mm'}w_mw_{m'}$;
- $(\mathrm L^e_l)$ line part on $m_l$ at $p_l$: $\sigma_lv_l=S_l-\sum_{m\ne l}\theta_{lm}A_m-4s_q(y_l+x_l)$;
- $(\mathrm D_0)$ $cz_3=h_{W'}(e_3)=\lvert M\vert E_3\rvert-\lvert G_0\rvert$ with $M=W+G_0+\sum G_m$, $M\vert E_3=\sigma_0JC_0+\sum_m4s_m\eta_mI_{Jp_m}$:
  $cz_3=\sigma_0^2a_0+16\sigma_0\sum_ms_m\eta_mx_m+64\sum_{m<m'}\theta_{mm'}s_ms_{m'}\eta_m\eta_{m'}-16s_q^2\zeta_0$;
- $(\mathrm D_l)$ $cy_l=h_{W'}(Jp_l)=\lvert M\vert m_l\rvert-\sum_m\theta_{lm}\lvert G_m\rvert$, $M\vert m_l=\sigma_lR D_l+\gamma_lI_{p_l}+\delta_lI_{e_3}$, $\gamma_l=4s_q(y_l+x_l)$,
  $\delta_l=4s_l\xi_l$: $cy_l=\sigma_l^2a_l+4\sigma_l(\gamma_lw_l+\delta_lv_l)+4\gamma_l\delta_l-16\sum_{m\ne l}\theta_{lm}s_m^2\zeta_m$.

(Here $W'=\Pi M-\lvert G_0\rvert I_{e_3}-\sum\lvert G_m\rvert I_{p_m}$: in $\Pi M$ only $\lambda_G\wedge\lambda_G$ is atomic and nothing charges a great circle.) These are
exactly D's seven families. With $\kappa_0,\kappa_l$ as unknowns, $\sigma_0:=\kappa_0+4H_0$, $\sigma_l:=\kappa_l+4H_l$, and $c$ replaced by
$4A_0\sigma_0$ in $(\mathrm{At}_0)$, $(\mathrm D_0)$ and by $4A_l\sigma_l$ in $(\mathrm{At}_l)$, $(\mathrm D_l)$, one adds $(\mathrm C_l)$: $A_0\sigma_0=A_l\sigma_l$. For $n=4$:
**20 polynomial equations in the 25 unknowns $\kappa_0,\kappa_l,a_0,d_0,x_l,y_l,z_3,a_l,w_l,v_l,e_l$ and the 4 masses.**

**Lemma 1.1 [proved].** (a) If $\Pi^2K=cK$ for a normalized $(\mathcal P_n)$ body, its data satisfy the 20 equations (for general $n$:
D's $5n-3$ equations in $6n-2$ unknowns including $c$; in the $\kappa$-form $6n-4$ equations in $7n-3$ unknowns, plus the $n$ masses). (b) Conversely every positive solution of the original system gives one of the $\kappa$-system and vice versa
($c:=4A_0\sigma_0$). (c) Each line equation reads $\kappa\cdot(\text{unknown})=P$ with $P$ a polynomial with nonnegative coefficients containing
$d_0$ or $e_l$; hence $\kappa_0,\kappa_l>0$ on positive data.
*Proof.* (a) is the derivation above; (b) is algebra; (c) is checked exactly (`code_E/check_sys.py`, item (4): $P$ has 5, 10, 8 terms for
$\mathrm L^0,\mathrm L^p,\mathrm L^e$). $\square$

**Checks [proved, exact; `code_E/check_sys.py`, output `ALL CHECKS PASS`].** My builder `sysn.py` (written from the formulas above)
coincides, residual by residual up to sign, with D's `code_D/pn_system.py` for $N=2,3,4$ with random rational $\theta$ and symbolic masses.
D's builder was checked by the hostile audit CD against an exact discrete model of $\Pi K$, $\Pi^2K$ for $n=4$ (and $5$) with general masses;
for $N=2$ D checked it against C's twelve conditions. Prisms over $C_0+\sum s_lI_{p_l}$ ($Z=D_l=0$) solve all 20 equations identically
in $a_0,x_l$ and the masses, with $\kappa_0=0$.

### 1.3 Normal form: all configurations are equivalent to $\theta\equiv1$

**Lemma 1.2 (rescaling) [proved].** Let $\rho_1,\rho_2,\rho_3>0$ and $\theta_{lm}=1/(\rho_l\rho_m)$. Substitute
$$s_l=\rho_lS_l,\quad x_l=X_l/\rho_l,\quad y_l=Y_l/\rho_l,\quad w_l=\rho_lW_l,\quad a_l=\rho_l\tilde a_l,\quad e_l=\tilde e_l/\rho_l,\quad\kappa_l=\tilde\kappa_l/\rho_l$$
(all other unknowns and $s_q$ unchanged). Then every residual of the $\theta$-system equals a monomial in $\rho$ times the corresponding
residual of the system with **all $\theta_{lm}=1$** in the new variables. (Exact: `check_sys.py`, item (2), also for $N=4$ with four $\rho$'s.)

Geometrically: put $f_l=\rho_lp_l$; then $\lvert f_l\times f_m\rvert=1$, $S_lI_{f_l}=s_lI_{p_l}$, $X_l=h_{C_0}(Jf_l)$, $Y_l=h_Z(Jf_l)$,
$W_l=h_{D_l}(p_l/\rho_l)$, $\tilde a_l=\lvert D_l\rvert/\lvert e_3\times f_l\rvert$: the new variables are the affine-invariant versions.

For three distinct lines the $\rho$'s exist: $\rho_1^2=\theta_{23}/(\theta_{12}\theta_{13})$ and cyclically. Hence a positive solution of D's system for **any**
configuration $p_1,p_2,p_3$ and any masses gives a positive solution of the $\theta\equiv1$ system with masses $S_q=s_q$, $S_l=s_l/\rho_l$. (D's slice
$p_3=(3/5,4/5)$, $s\equiv1$ corresponds to $\rho=(\sqrt3/2,\,2/\sqrt3,\,5/(2\sqrt3))$, i.e. irrational $S_l$.)

**Symmetries of the normal form.** (i) Permuting the indices $1,2,3$ (simultaneously in all unknowns and the masses) permutes the 20
equations (`lpsym.check_equivariance`). (ii) Bigrading from $\mathrm{diag}(\alpha,\alpha,t)$: bidegree $(1,0)$ for $s_l,x_l,y_l,w_l,\kappa_l$;
$(0,1)$ for $s_q,z_3,v_l,\kappa_0$; $(2,0)$ for $a_0,d_0$; $(1,1)$ for $a_l,e_l$. Every equation is bihomogeneous: $(\mathrm C_l)$ $(2,1)$;
$(\mathrm{At}_0)$, $(\mathrm D_0)$ $(2,2)$; $(\mathrm{At}_l)$, $(\mathrm D_l)$ $(3,1)$; $(\mathrm L^0_l)$, $(\mathrm L^e_l)$ $(1,1)$; $(\mathrm L^p_l)$ $(2,0)$ (`bideg.py`).

## 2. Exact certificates

### 2.1 Method
Unknown polynomial multipliers $\lambda_r$, $\sum_r\lambda_rP_r=Q$, all coefficients of $Q\ge0$, $Q\ne0$: a linear program in the coefficients.
- $S_3$-equivariant multipliers (one LP column per orbit of pairs (equation, monomial)), so $Q$ is $S_3$-invariant (one LP row per orbit of
  monomials) — about $6\times$ smaller (`lpsym.py`).
- For free masses, $Q$ is sought **bihomogeneous of bidegree $B$**: column $(r,m,\mu)$ with body monomial $m$ of degree $\le2$ ($\le1$ for the
  cubic $(\mathrm D)$) and mass monomial $\mu=s_q^j\cdot(\text{degree } i\text{ in }s_1,s_2,s_3)$, $(i,j)=B-\mathrm{bideg}(mP_r)$ (`lp_general.py`).
- **Exactness.** D's interior-point solution lies in the relative interior of the feasible cone, its coordinates are not rational, and rounding
  breaks the ~2/3 of the coefficients of $Q$ that must vanish (they vanish on the prism family, and on other boundary solutions). Instead I solve
  the LP ($Q\ge0$, sum of coefficients $=1$) with the **dual simplex** (HiGHS, tolerances $10^{-9}$), take the **optimal basis**, and recompute the
  basic solution **exactly** (python-flint, rational solve of the square basis system: the nonbasic rows are exact zeros of $Q$, the normalization
  row equals 1). Then $Q$ is expanded exactly and its signs are checked. In every case tried the exact vertex had no negative coefficient.
- Finally the multipliers are written per equation with integer coefficients (`save_cert.py`) and checked by the stand-alone verifier
  `verify_cert.py`, which rebuilds the 20 residuals from the formulas of §1.2 (own sparse integer polynomials; it imports nothing) and
  expands the identity. `crosscheck_verifier.py` confirms that the residuals typed into the verifier coincide with D's `pn_system.py` and
  with `sysn.py` (output `ALL IDENTICAL`). Negative controls (one coefficient changed by 1; one multiplier dropped) are rejected.

### 2.2 The symmetric slice $\theta\equiv1$, $s_q=s_1=s_2=s_3=1$ [proved]
LP with multipliers of degree $\le2$ ($\le1$ for $(\mathrm D)$) in the 25 unknowns: 1227 orbit columns, 3608 orbit rows (degree $\le1$:
infeasible). Exact vertex: 3002 orbit rows of $Q$ zero, 606 positive, none negative (`exact_vertex.py`). Certificate `code_E/cert_P4_slice.json`
(145 KB): 1731 multiplier terms; $Q$ has 2829 monomials (degrees 1–4), all coefficients positive integers. `verify_cert.py cert_P4_slice.json`
prints `VERIFIED` (0.1 s). The integers are large (up to $\sim10^{29}$), because this vertex has large denominators. This settles D's question for a
slice (the symmetric one; D's slice is a different, irrational slice and is covered by §2.3).

Restricting the slice LP to columns of bidegree $\le B$ (`lp_general.py BA BT 2 1 slice`): infeasible for $B=(2,2),(3,1),(3,2),(3,3),(4,1)$,
exact certificates for $B=(4,2),(4,3),(5,2),(5,3),(6,2),(6,3)$. So $(4,2)$ is the smallest admissible bidegree for this ansatz.

### 2.3 All masses free [proved]
`lp_general.py 4 2 2 1 full`: 29 variables (25 unknowns, 4 masses), 1863 orbit columns, 6043 orbit rows; dual simplex 0.3 s; exact basis
solve $1787\times1787$ in 3.6 s; exact $Q$: 5601 orbit rows zero, 442 positive, **none negative**.

**Theorem 2.1 (identity) [proved].** With the residuals $P_r$ ($r\in\{\mathrm C_l,\mathrm{At}_0,\mathrm{At}_l,\mathrm L^0_l,\mathrm L^p_l,\mathrm L^e_l,\mathrm D_0,\mathrm D_l\}$) of the
$\theta\equiv1$ system as polynomials in the 29 independent variables $\kappa_0,\kappa_l,a_0,d_0,x_l,y_l,z_3,a_l,w_l,v_l,e_l,s_q,s_l$, and the integer
multipliers $\lambda_r$ of `code_E/cert_P4.json` (167 KB; 2463 terms; $\lvert\text{coefficients}\rvert\le46656$; per equation 140 terms for each
$\mathrm C_l$, 26 for $\mathrm{At}_0$, 17 for each $\mathrm{At}_l$, 269/166/214 for each $\mathrm L^0_l/\mathrm L^p_l/\mathrm L^e_l$, 7 for $\mathrm D_0$, 4 for each $\mathrm D_l$):
$$\sum_r\lambda_rP_r=Q,$$
where $Q$ has **2229 monomials, all coefficients positive integers** (between 64 and 420864), total degrees 3–6, $Q$ is $S_3$-invariant and
bihomogeneous of bidegree $(4,2)$, and vanishes on the prism family. Its lowest-degree part is
$$Q_3=16\Big(568\,a_0(a_1a_2+a_1a_3+a_2a_3)+291\,a_0(a_1e_1+a_2e_2+a_3e_3)+244\,d_0(a_1a_2+a_1a_3+a_2a_3)\Big)$$
(`q_info.py`). Among the monomials of $Q$ are multiples of $a_l^2\kappa_l^2$ and of $a_0^2\kappa_0^2$.

*Verification:* `python3 verify_cert.py cert_P4.json` (in `code_E/`): "Q: 2229 monomials, all coefficients integers >= 0: True; min 64,
max 420864; … identity re-checked at 3 random integer points: True; VERIFIED" (0.2 s).

## 3. Consequences

**Theorem 3.1 [proved; uses C's Lemma 4.1 and the matching equations, verified in the hostile audit CD, and re-derived in §1.2].**
No convex body $K\subset\mathbb R^3$ of type $(\mathcal P_4)$ satisfies $\Pi^2K=cK$ for any $c>0$. In particular none satisfies $\Pi K=TK$, $T\in GL(3)$.

*Proof.* Let $K$ be of type $(\mathcal P_4)$ with $\Pi^2K=cK$. A solution of $\Pi^2K=cK$ is a zonoid, so the type is defined. Normalize by a linear map
(§1.1; $c$ changes to $\lvert\det S\rvert c$). By Lemma 1.1 the data (the 21 unknowns $a_0,d_0,x_l,y_l,z_3,a_l,w_l,v_l,e_l$, the four
$\kappa$'s and the four masses) are strictly positive (§1.1 table, Lemma 1.1(c)) and satisfy the 20 equations with the geometric
$\theta_{lm}=\lvert p_l\times p_m\rvert$. By Lemma 1.2 the
rescaled data are strictly positive and satisfy the $\theta\equiv1$ system. At this point all $P_r$ vanish, so $Q=0$ by Theorem 2.1. But all 29
arguments are $>0$ and $Q$ is a nonzero polynomial with nonnegative coefficients, so $Q>0$. Contradiction. For $\Pi K=TK$: Paper 94,
Proposition 3.1 ((FP) $\Rightarrow$ (P2)). $\square$

**Corollary 3.2 [proved, same dependencies + Paper 94 Theorem A, D's Theorem 5.1].** Let $K\subset\mathbb R^3$ satisfy $\Pi K=TK$ for some
$T\in GL(3)$, and suppose its generating measure has **at most four atoms**. Then $K$ is strictly convex or a linear image of a prism
$C\times[-1,1]$, $C$ a centrally symmetric planar convex body. More generally, if the generating measure has finitely many atoms, then $K$ is
strictly convex, a linear image of a prism, or of type $(\mathcal P_n)$ with $n\ge5$.

*Proof.* Theorem A (for $\Pi K=TK$, finitely many atoms): strictly convex, prism, or type $(\mathcal P_n)$ with $n\ge3$ atoms. $(\mathcal P_3)$ is excluded
by D's Theorem 5.1 (verified), $(\mathcal P_4)$ by Theorem 3.1. $\square$

For $\Pi^2K=cK$ alone (no structure theorem available, hostile audit CD §6.2) the statement is an exclusion: no body of type $(\mathcal P_3)$,
$(\mathcal P_4)$, $(\mathcal C_n)$ ($n\ge2$), or of the one-atom type, satisfies $\Pi^2K=cK$.

## 4. Remarks
- The certificate uses only the 20 equations and positivity; no realizability constraint (box bounds, areas vs. widths) is needed.
- Stronger form: since $Q$ contains multiples of $a_l^2\kappa_l^2$ and $a_0^2\kappa_0^2$, the system has no solution with all 29 variables $\ge0$ and
  $a_l\kappa_l>0$ for some $l$ (or $a_0\kappa_0>0$).

## 5. $n\ge5$

### 5.1 The general rescaling and the normal form for $n=5$
**Lemma 5.0 (general rescaling) [proved, exact].** For any $N$, positive $\rho_l$ and any $\Theta_{lm}$: if $\theta_{lm}=\Theta_{lm}/(\rho_l\rho_m)$, the substitution
of Lemma 1.2 turns every residual of the $\theta$-system into a $\rho$-monomial times the corresponding residual of the $\Theta$-system.
(Checked with symbolic $\Theta$ for $N=4$, i.e. $n=5$: `code_E/check_rescale_general.py`, output `True`; for $N=3$ it is Lemma 1.2.)

So only the orbit of $(\theta_{lm})$ under $\theta_{lm}\mapsto\theta_{lm}\rho_l\rho_m$ matters. For $n=5$ ($N=4$ lines on $E_3$) the invariants are
the ratios of the three products $\theta_{12}\theta_{34}$, $\theta_{13}\theta_{24}$, $\theta_{14}\theta_{23}$ (the map $r\mapsto(r_l+r_m)_{l<m}$, $\mathbb R^4\to\mathbb R^6$,
has rank 4 and its image is cut out by $\tau_{12}+\tau_{34}=\tau_{13}+\tau_{24}=\tau_{14}+\tau_{23}$), i.e. the cross-ratio of the four lines.

**Lemma 5.1 (Klein-symmetric normal form) [proved].** Label the four lines $p_1,\dots,p_4$ in angular order and put
$$A(u)=u^2+2u,\qquad B(u)=u^2+2u+2,\qquad C(u)=2u+2\qquad(B^2=A^2+C^2).$$
There are a unique $u>0$ and $\rho_l>0$ with $\theta_{lm}\rho_l\rho_m=\Theta_{lm}(u)$, where $\Theta_{12}=\Theta_{34}=A$, $\Theta_{13}=\Theta_{24}=B$, $\Theta_{14}=\Theta_{23}=C$.
The $\Theta(u)$-system is invariant under the Klein group $V_4=\{\mathrm{id},(12)(34),(13)(24),(14)(23)\}$ acting on the indices.

*Proof.* By the remark above, $\rho$ exists iff $(A:B:C)=(\sqrt{\theta_{12}\theta_{34}}:\sqrt{\theta_{13}\theta_{24}}:\sqrt{\theta_{14}\theta_{23}})=:(\alpha:\beta:\gamma)$. With $\theta_{lm}=
\lvert\sin(\varphi_l-\varphi_m)\rvert$ and $\varphi_1<\dots<\varphi_4$, Ptolemy's theorem for the chords of the cyclic quadrilateral with vertices
$e^{2i\varphi_l}$ gives $\beta^2=\alpha^2+\gamma^2$. As $u$ runs over $(0,\infty)$, $A/B=1-2/(u^2+2u+2)$ increases from 0 to 1 and $(A/B)^2+(C/B)^2=1$,
so there is exactly one $u$ with $(A/B,C/B)=(\alpha/\beta,\gamma/\beta)$; the overall factor is absorbed by $\rho\mapsto\mu\rho$ ($\Theta\mapsto\mu^2\Theta$).
$V_4$ preserves the three pairs of opposite edges $\{12,34\},\{13,24\},\{14,23\}$ of $K_4$, hence $\Theta(u)$; the residuals are permuted
accordingly (`lp_n5sym.py` asserts this with `check_equivariance`). $\square$

So, by Lemma 5.0, a $(\mathcal P_5)$ body with $\Pi^2K=cK$ gives a strictly positive solution (26 equations; 32 unknowns $\kappa_0,\kappa_l,a_0,d_0,
x_l,y_l,z_3,a_l,w_l,v_l,e_l$, five masses) of the $\Theta(u)$-system for one $u>0$; the cross-ratio is $\theta_{12}\theta_{34}/(\theta_{13}\theta_{24})=(A/B)^2$.
As for $n=4$, $\mathrm{diag}(\alpha,\alpha,t)$ preserves the configuration, so the slice "all five masses $=1$" covers all mass vectors with
$S_1=S_2=S_3=S_4$ (rescaled masses $S_l=s_l/\rho_l$), $s_q$ arbitrary.

### 5.2 Slices: fixed $u$, all masses $1$ [proved for $u=\frac1{10},\frac14,\frac12,1,\frac43$]
For $u=p/q$ the matrix $q^2\Theta(u)$ is integral and gives an equivalent system (Lemma 5.0 with constant $\rho$). Relabelling by a rotation of
the cyclic order swaps $A$ and $C$, so $u\in(0,\sqrt2\,]$ ($A\le C$) already covers all configurations.

| $u$ | $(\Theta_{12},\Theta_{13},\Theta_{14})$ | cross-ratio $(A/B)^2$ | LP ($V_4$ orbits: 2033 columns, 7193 rows) | certificate (VERIFIED) |
|---|---|---|---|---|
| $1$ | $(3,5,4)$ | $9/25$ | IPM+crossover 0.6 s (simplex 1.4 s); exact $Q$: 6078 orbit rows 0, 1115 $>0$, none $<0$ | `cert_P5_slice_u1.json` (295 KB, 2295 terms, $Q$: 4350 monomials) |
| $1/2$ | $(5,13,12)$ | $25/169$ | simplex; exact $Q$: 6264 rows 0, 929 $>0$, none $<0$ | `cert_P5_slice_u1o2.json` (291 KB, 2227 terms, $Q$: 3608 monomials) |
| $1/4$ | $(9,41,40)$ | $81/1681$ | simplex; exact $Q$: 6937 rows 0, 256 $>0$, none $<0$ | `cert_P5_slice_u1o4.json` (198 KB, 2244 terms, $Q$: 976 monomials) |
| $4/3$ | $(40,58,42)$ | $400/841$ | simplex, seed 0: vertex slightly infeasible (1.5e-10), exact $Q$ has 1 negative orbit row; seeds 1, 2, 3 (`LPSEED`): exact certificates; seed 1: 6373 rows 0, 820 $>0$, none $<0$ | `cert_P5_slice_u4o3.json` (275 KB, 2335 terms, $Q$: 3197 monomials) |
| $1/10$ | $(21,221,220)$ | $441/48841$ | simplex seed 0: time limit 300 s; seed 1: 5.9 s, exact $Q$: 6955 rows 0, 238 $>0$, none $<0$ | `cert_P5_slice_u1o10.json` (176 KB, 1982 terms, $Q$: 914 monomials) |

`python3 verify_cert.py cert_P5_slice_u1.json` (etc.) prints "Q: … all coefficients integers >= 0: True; … identity re-checked at 3 random
integer points: True; VERIFIED". The verifier (generalized to read $N$ and $\Theta$ from the file; the $n=4$ certificates still verify) is
cross-checked against `sysn.py` by `crosscheck_n5.py` for $\Theta=(3,5,4)$ and for a generic integer $\Theta$ with six distinct entries (all 26
residuals identical, `ALL IDENTICAL`).

**Proposition 5.2 [proved, same dependencies as Theorem 3.1].** No $(\mathcal P_5)$ body whose four lines on $E_3$ have cross-ratio
$\theta_{12}\theta_{34}/(\theta_{13}\theta_{24})\in\{441/48841,\,81/1681,\,25/169,\,9/25,\,400/841\}$ (angular labelling; $u=\frac1{10},\frac14,\frac12,1,\frac43$) and whose rescaled masses satisfy
$S_1=S_2=S_3=S_4$ satisfies $\Pi^2K=cK$.

These are necessary-condition tests (like D's $n=4$ slice), not an exclusion of $(\mathcal P_5)$; together with the $n=4$ experience (slice
feasible at bidegree $(4,2)$ $\Rightarrow$ free-mass certificate at $(4,2)$) they are [numerical] evidence that $(\mathcal P_5)$ is excluded too.

### 5.3 Free masses and free $u$ (status)
- Asymmetric normal form $f=(1,0),(0,1),(1,1),(1,1+u)$ (`lp_n5.py`): the slice LP (8090 columns, 28226 rows) did not finish in 34 min of
  dual simplex; abandoned in favour of Lemma 5.1, which makes the LP four times smaller.
- Masses free at fixed $u$, bidegree $(4,2)$ (`lp_n5sym.py 4 2 2 1 masses U`): 7378 orbit columns, 28274 orbit rows (the $n=4$ analogue had
  1863 × 6043 and took 0.3 s). At $u=1$: interior point + crossover gave no answer in 17 min, dual simplex (seed 0) none in 10 min.
  Restricting the multipliers to the body monomials of the slice certificate (all mass monomials of the right bidegree): **infeasible**
  (2841 columns, 1.6 s), so a free-mass certificate needs other monomials; adding the body monomials of `cert_P4.json` transplanted by
  all 24 injective index maps (3149 columns, 11250 rows): no answer in 16 min. Full LP at $u=1$ and $u=\frac14$ with simplex seed 1: no answer
  in 8 and 30 min. [failed] within the time box.
- Necessary condition with **unequal masses**: the slice $u=\frac14$, $(s_q;s_1,s_2,s_3,s_4)=(1;1,2,1,2)$ (invariant only under $(13)(24)$;
  `MASSVAL=1,1,2,1,2 GROUP=c2`), 4052 orbit columns, 14204 rows: the LP is **feasible in floating point** (simplex 169 s, primal infeasibility
  $4.7\cdot10^{-10}$, seed 1), but the basis is ill-conditioned: its exact recomputation has 1807 negative orbit rows; seed 2 (600 s) and
  interior point + crossover (300 s) hit their time limits. [numerical] evidence that bidegree $(4,2)$ also suffices off the equal-mass slice
  (as it does for $n=4$); an exact vertex there needs a better-conditioned basis (e.g. exact pivoting from the floating-point basis).
- Free $u$: residuals have $u$-degree $\le4$ ($\mathrm D_l$), so the LP is roughly $(D_U+1)$ times larger in columns and $(D_U+5)$ times in
  rows than the free-mass LP; not attempted.
- Negative controls for an $n=5$ certificate (`cert_P5_slice_u1o4.json` with the $\mathrm L^0_1$ multiplier dropped, one $\mathrm C_1$ coefficient
  changed by 1, or a wrong $\Theta$): all rejected (`NOT VERIFIED`). `python3 verify_all.py` verifies all seven certificates (`ALL VERIFIED`, 1 s).

## 6. Final ledger

All "[proved]" items below are exact (rational arithmetic, stand-alone verifier) but **not yet audited** by a hostile or blind auditor
(ROLES.md); they depend on the derivation of the matching system (C's Lemma 4.1, D §6), which the hostile audit CD verified and §1.2
re-derives.

| claim | status |
|---|---|
| §1.2 derivation of the 20 equations; agreement with D's builder ($N=2,3,4$, random rational $\theta$, symbolic masses) | [proved] (exact, `check_sys.py`) |
| Lemma 1.1: positivity of all unknowns, $\kappa_0,\kappa_l>0$ | [proved] |
| Lemma 1.2: every 3-line configuration $\equiv$ normal form $\theta\equiv1$ (monomial rescaling) | [proved] (exact, `check_sys.py`) |
| Slice certificate $\theta\equiv1$, all masses 1 (answers D's question in exact form) | [proved] (`cert_P4_slice.json`, VERIFIED) |
| **Theorem 2.1**: certificate with all four masses free | **[proved]** (`cert_P4.json`, VERIFIED) |
| **Theorem 3.1**: no $(\mathcal P_4)$ body satisfies $\Pi^2K=cK$ | **[proved]** (dependencies as stated) |
| **Corollary 3.2**: (FP) with $\le4$ atoms ⇒ strictly convex or linear image of a prism | **[proved]** (+ Theorem A, D's Thm 5.1) |
| Lemma 5.0 (general rescaling, $n=5$), Lemma 5.1 (Klein-symmetric normal form, one parameter $u>0$) | [proved] (exact check + Ptolemy) |
| Proposition 5.2: $(\mathcal P_5)$ slices $u=\frac1{10},\frac14,\frac12,1,\frac43$, rescaled masses equal | [proved] (`cert_P5_slice_u*.json`, VERIFIED) |
| $(\mathcal P_5)$ in general | [open]; [numerical] evidence that it is excluded (five exact equal-mass slices; one unequal-mass slice feasible in floating point) |
| Free-mass $n=5$ LP at fixed $u$ (bidegree $(4,2)$) | [failed] within the time box (§5.3) |
| $(\mathcal P_n)$, $n\ge6$ | [open] |
| Asymmetric $n=5$ LP (`lp_n5.py`) | [failed] (too slow; superseded by Lemma 5.1) |

## 7. Smallest remaining gap
1. **$(\mathcal P_5)$.** By Lemmas 5.0–5.1 it is one explicit system: 26 equations in 32 positive unknowns, 5 positive masses and one
   parameter $u>0$, with integer coefficients polynomial in $u$ and a $V_4$ symmetry. An exact certificate with the masses free at fixed $u$,
   then with $u$ as a variable (multipliers polynomial in $u$; $Q$ with nonnegative coefficients in $u$ as well), would exclude
   $(\mathcal P_5)$; by Theorem A this would leave $(\mathcal P_n)$, $n\ge6$, as the only finitely-atomic case of (FP) besides
   strictly convex bodies and prisms. `lp_n5sym.py ... masses U` and `... full U DU` set these LPs up.
2. For $(\mathcal P_n)$ with general $n$ a certificate uniform in $n$ (or an argument) is needed; the $n=4$ certificate is not human-readable
   (2463 terms), but its $\mathrm D$-multipliers are close to negative multiples of the face areas $A_0$, $A_l$, as in D's $n=3$ certificate.
3. Independent of this pass: audits of Theorem 2.1/3.1 (hostile: re-derive the 20 equations; blind: re-run `verify_cert.py`); infinitely many
   atoms; a structure theorem for $\Pi^2K=cK$ without (FP) (hostile audit CD §6.2).

## 8. Files in `code_E/`
- `sysn.py`: the $(\mathcal P_n)$ system for general $N$, $\theta$, masses (from §1.2). `check_sys.py`: checks of §1 (`ALL CHECKS PASS`).
  `check_rescale_general.py`: Lemma 5.0 for $N=4$ with symbolic $\Theta$ (`True`).
- `polyE.py`, `lpsym.py`: polynomial helpers; symmetric LP construction (orbits), HiGHS interface.
- `lp_slice.py`, `explore_slice.py`, `exact_vertex.py`: slice LP; exact vertex recomputation. `lp_general.py`: bihomogeneous LP with
  masses (modes `slice` and `full`), exact vertex. `bideg.py`: bigrading.
- `lp_n5sym.py`: $n=5$, Klein-symmetric normal form (modes `slice`, `masses`, `full`). `lp_n5.py`: $n=5$, asymmetric normal form (superseded).
- `save_cert.py`: integer per-equation multipliers. **`verify_cert.py`**: stand-alone exact verifier
  (`python3 verify_cert.py cert_P4.json`; reads $N$ and $\Theta$ from the file). **`verify_all.py`**: runs it on every `cert_*.json`.
  `crosscheck_verifier.py` ($n=4$) and `crosscheck_n5.py` ($n=5$, two $\Theta$'s): verifier residuals = D's = `sysn.py`. `q_info.py`: structure of $Q$.
- **`cert_P4.json`** (all masses free; the main certificate), `cert_P4_slice.json` ($n=4$ slice), `cert_P5_slice_u1o10.json`,
  `cert_P5_slice_u1o4.json`, `cert_P5_slice_u1o2.json`, `cert_P5_slice_u1.json`, `cert_P5_slice_u4o3.json` ($n=5$ slices). Each < 300 KB.
