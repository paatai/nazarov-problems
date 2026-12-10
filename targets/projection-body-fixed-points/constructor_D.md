# Constructor D (fourth pass) — Lemma F3 for type $(\mathcal P_3)$ (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

**Status: final for this pass.**
- Lemma F3 is **proved**, in the positivity-only form, by an exact degree-4 certificate (§4; `code_D/verify_F3.py` prints `VERIFIED`).
- Hence no type-$(\mathcal P_3)$ body satisfies $\Pi^2K=cK$, conditional on constructor C's Lemma 2.1 / Prop. 2.2 (§5).
- For $n\ge4$ the matching system closes (§6); on one $n=4$ slice an LP certificate exists in floating point only.
- Ledger and smallest remaining gap: §7.

Tags: [proved] (full proof or exact certificate here), [conditional on X], [numerical] (evidence only), [failed], [open].

**What I read.** `targets/ROLES.md`; `NOTE.md`; `AUDIT.md`; `constructor_C.md` (all); `constructor_B.md` §9; `code_C/`
(`p3_system.py`, `p3_symbolic.py`, `p3_symmetric_exact.py`, `p3_reduced.py`, search outputs). No git write; I edit only this
file and `code_D/`.

---

## 0. The statement

Notation of `constructor_C.md` §2 with $s_i=1$; indices $\{i,j,k\}=\{1,2,3\}$ (code: $0,1,2$). Variables
$c,a_i,w^i_j,z_i,d_i$ (16), $\zeta_i=a_i+d_i$,
$$A_i=a_i+4w^i_j+4w^i_k+4,\quad H_i=z_i+w^j_i+w^k_i+1,\quad \nu_{ij}=z_j+w^i_j,\quad \sigma_i=\frac{c}{4A_i},\quad
\kappa_i=\sigma_i-4H_i .$$
> **Lemma F3.** The twelve equations $(A_i)$, $(L_{ij})$, $(D_i)$ of C's Prop. 2.2 have no solution with all 16 variables $>0$.

## 1. Reduced, cancellation-free form of the system [proved]

All identities in this section are checked exactly in `code_D/check_forms.py` (sympy; output "ALL IDENTITIES HOLD").

**$\kappa$ as variable.** Put $\sigma_i:=\kappa_i+4H_i$ (a polynomial) and $c:=4A_i\sigma_i$. With $p_i:=a_j+4w^j_k$,
$q_i:=a_k+4w^k_j$ the twelve conditions become the following polynomial system in the 18 variables
$\kappa_i,a_i,w^i_j,z_i,d_i$:

- $(\mathrm C_{ij})$ $A_i\sigma_i=A_j\sigma_j$ (the three values of $c$ agree; two equations);
- $(\mathrm K_i)$ $4A_i\sigma_i=16\zeta_i+16(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k$ (this is $(A_i)$);
- $(\mathrm L_{ij})$ $\kappa_iw^i_j=d_k+4z_j(1+w^j_i)+4w^j_iw^k_j$ (this is C's $(L_{ij})$, since $4w^j_i\nu_{kj}+4z_j=4z_j(1+w^j_i)+4w^j_iw^k_j$);
- $(\mathrm D''_i)$ $z_i\,(16\kappa_i+64+4a_i\sigma_i)=a_i(\sigma_i^2-16)+16\sigma_i(w^k_iw^i_j+w^j_iw^i_k)+64w^k_iw^j_i-16d_i$.

$(\mathrm D''_i)$ is C's $(D_i)$ after cancelling the terms $16\sigma_iz_i(w^i_j+w^i_k)$ that occur on both sides (C's $cz_i=4A_i\sigma_iz_i$
and $16\sigma_i\nu_{ki}w^i_j+\dots$) and using $\sigma_i-\kappa_i=4H_i$. Since $\kappa_i>0$ on every positive solution of the
original system (C, Prop. 2.2: $(L_{ij})$ with $d_k>0$), **F3 is equivalent to: this 14-equation system has no solution with all 18
variables $>0$.**

*Remark (numerics).* In C's $(D_i)$ the two sides contain the large terms $4A_i\sigma_iz_i$ and $16\sigma_i z_i(w^i_j+w^i_k)$, which cancel
identically. C's residuals were normalized by the sum of the absolute values of all terms, so in the regime $w\sim W$, $z\sim W^2$,
$c\sim W^3$ ($W\to\infty$) a relative residual $\sim10^{-5}$ hides an $O(1)$ relative error in $(\mathrm D''_i)$. Example: at the best point of
`code_C/p3_penalty_seed11_tau0.02.json` ($W\approx2587$) the two sides of $(\mathrm D'_i)$ (= $(\mathrm D''_i)/\sigma_i$) are
$\approx2.6\cdot10^8$ and $\approx3.4\cdot10^8$. So C's second "degenerate direction" ($Z$ collapsing to a segment, $c\to\infty$) is not an
approximate solution in the cancellation-free form. (After §4 no numerics are needed for F3.)

**The support evaluation in $d$-free form.** C's Remark (a): $\mathrm{Ev}_i:=cH_i-|\Pi K|E_i|$ is a combination of the twelve
conditions. Exactly (`check_forms.py`):
$$\mathrm{Ev}_i=0\iff \kappa_iX_i=16H_i(p_i+q_i)+4p_iq_i+16H_i(w^i_kq_i+w^i_jp_i),\qquad
X_i:=16H_i-\sigma_ia_i-4(w^i_kq_i+w^i_jp_i).\qquad(\mathrm{Ev}_i)$$
The right side is $>0$, so on a positive solution $X_i>0$; in particular $\sigma_ia_i<16H_i$ and $a_i<4$ (this is constructor B's
Prop. 9.3 area condition $|C_i|<4s_js_k$). $(\mathrm{Ev}_i)$ contains no $d$.

## 2. Plan
1. Use $(\mathrm{Ev}_i)$, $(\mathrm C_{ij})$, $(\mathrm K_i)$, $(\mathrm L_{ij})$ and $d_k>0$; look for an exact sign contradiction (generalizing
   C's Prop. 2.4) or a Positivstellensatz/LP certificate.
2. Numerics in the cancellation-free form, to locate the true near-solutions (evidence only).

## 3. Lemma F3 holds: an exact Pólya-type certificate [proved]

**First certificate (found 2026-12-10, ~40 min into the pass).** Linear programming over the coefficients of multipliers of degree
$\le2$ (degree $\le1$ for the cubic $(\mathrm D''_i)$) in the 18 variables of §1 (`code_D/lp_cert.py`, `code_D/lp_sparse.py`; HiGHS,
2 s) found multipliers $\lambda_r$ with $\sum_r\lambda_rP_r=Q$, $Q$ with nonnegative coefficients. The floating multipliers are
exact small rationals; after rationalization the identity is verified exactly (`code_D/verify_from_lp.py`): $Q$ has 671 monomials,
**all coefficients $\ge0$**, total degree 4, $Q(1,\dots,1)=85806$. Since $Q>0$ on the open orthant and $Q=0$ at every solution,
the system has no positive solution. A cleaned, symmetric version with a stand-alone exact verifier is in §4.

Cross-checks (`code_D/crosscheck.py`, exact rationals): (1) the residuals used here agree with constructor C's
`code_C/p3_system.py` formulas at 20 random rational points; (2) the prism families (only one planar part $C_m\ne0$; $z=d=0$;
$\kappa_m=0$, $\kappa_i=a_m+4w^m_j$) solve the $\kappa$-form system exactly, as they must (prisms are fixed points). So the system is
not trivially inconsistent; the certificate's $Q$ vanishes on these boundary families.

## 4. The certificate (symmetric version) and the proof of Lemma F3 [proved]

Indices $\{i,j,k\}=\{1,2,3\}$; $\sigma_i:=\kappa_i+4H_i$. Residuals (each vanishes on solutions):
$$\begin{aligned}
\mathcal C_{ij}&:=A_i\sigma_i-A_j\sigma_j,\qquad
\mathcal K_i:=16\zeta_i+16(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k-4A_i\sigma_i,\\
\mathcal L_{ij}&:=\kappa_iw^i_j-d_k-4z_j(1+w^j_i)-4w^j_iw^k_j,\\
\mathcal D_i&:=a_i(\sigma_i^2-16)+16\sigma_i(w^k_iw^i_j+w^j_iw^i_k)+64w^k_iw^j_i-16d_i-z_i(16\kappa_i+64+4a_i\sigma_i).
\end{aligned}$$
Put $S_+:=w^1_2+w^2_3+w^3_1$, $S_-:=w^2_1+w^3_2+w^1_3$, and $S_{ij}:=S_+$ if $j\equiv i+1\pmod 3$, $S_{ij}:=S_-$ otherwise.
Multipliers:
$$\begin{aligned}
\lambda_{D_i}&=4A_i,\qquad \lambda_{L_{ij}}=8\big(4d_k-A_j\kappa_j-16(1+S_{ij})\big),\\
\lambda_{K_i}&=4d_i+2a_i(w^j_i+w^k_i)+\textstyle\sum_{(p,q)\in\{(j,k),(k,j)\}}\Big[a_p\big(\tfrac12\kappa_p+2H_p+2\big)-2(\kappa_p+4)w^p_q\Big],\\
\lambda_{C_{ij}}&=2\Big[a_j(\sigma_j+4+4w^i_k)-a_i(\sigma_i+4+4w^j_k)+4(d_i-d_j)+4\kappa_k(w^k_i-w^k_j)\\
&\qquad\ +16(w^i_jw^j_k-w^j_iw^i_k)+16(w^i_k-w^j_k)\Big]\qquad(i<j;\ \lambda_{C_{ij}}\text{ is antisymmetric in }i,j).
\end{aligned}$$

**Theorem 4.1 (polynomial identity) [proved].** As polynomials in the 18 independent variables $\kappa_i,a_i,w^i_j,z_i,d_i$,
$$\sum_i\lambda_{D_i}\mathcal D_i+\sum_{i\ne j}\lambda_{L_{ij}}\mathcal L_{ij}+\sum_i\lambda_{K_i}\mathcal K_i+\sum_{i<j}\lambda_{C_{ij}}\mathcal C_{ij}=Q,
\tag{4.1}$$
where $Q$ is an $S_3$-invariant polynomial of total degree 4 with **677 monomials, all with positive integer coefficients**
(between 2 and 1536; $Q(1,\dots,1)=171612$; 45 terms of degree 2, 266 of degree 3, 366 of degree 4). Its lowest-degree part is
$$\begin{aligned}Q_2={}&1024\big(w^1_2w^2_3+w^2_3w^3_1+w^3_1w^1_2+w^2_1w^3_2+w^3_2w^1_3+w^1_3w^2_1\big)+512\textstyle\sum w^i_jz_k
+256\sum_{i\ne j}d_iw^j_i\\&+256\textstyle\sum_{i<j}a_ia_j+256\sum_{i\ne j}a_iz_j+96\sum_{i\ne j}a_id_j+384\sum_ia_i\sum_{l\ne i}(w^l_i+w^l_m)\end{aligned}$$
($\{i,j,k\}$ distinct in the second sum, $m$ the third index in the last; the full list of $Q$ is stored in `code_D/cert_F3.json`;
$Q_2$ is printed by `code_D/q_structure.py`).

*Verification.* `code_D/verify_F3.py` (stand-alone, sympy + fractions; 2 s) builds C's twelve conditions in the original variables,
checks that under $\kappa_i:=c/(4A_i)-4H_i$ one has $\mathcal K_i=-(A_i)$, $\mathcal L_{ij}=(L_{ij})$, $\mathcal D_i=-(D_i)$ (C's conditions written
"left side minus right side") and $\mathcal C_{ij}\equiv0$; builds the multipliers from the closed formulas above and checks them
against `cert_F3.json`; expands (4.1) and checks that all coefficients of $Q$ are $\ge0$ and that $Q$ equals the stored list; and
re-checks (4.1) at 200 random rational points in exact arithmetic. Output: `VERIFIED`. (The certificate was found by an
$S_3$-symmetric LP, `code_D/lp_sym.py`, and assembled by orbit sums in `code_D/build_cert.py`.)

**Corollary 4.2 (Lemma F3) [proved].** The twelve conditions $(A_i),(L_{ij}),(D_i)$ of C's Prop. 2.2 ($s_i=1$) have no solution
with $c,a_i,w^i_j,z_i,d_i>0$. More strongly: there is no solution with $c>0$, all six $w^i_j>0$, and $a_i,z_i,d_i\ge0$.

*Proof.* Let $(c,a,w,z,d)$ be such a solution and put $\kappa_i:=c/(4A_i)-4H_i$ (note $A_i\ge4$). By $(L_{ij})$,
$\kappa_iw^i_j=d_k+4w^j_i\nu_{kj}+4z_j\ge4w^j_iw^k_j>0$, so $\kappa_i>0$. With these values $\sigma_i=c/(4A_i)$, hence $\mathcal C_{ij}=0$, and
$\mathcal K_i=\mathcal L_{ij}=\mathcal D_i=0$ by the conditions themselves. So the left side of (4.1) vanishes. But all 18 arguments of $Q$ are
$\ge0$, and the monomial $1024\,w^1_2w^2_3$ of $Q$ is $>0$; since all coefficients of $Q$ are positive, $Q>0$. Contradiction. $\square$

*Remarks.* (a) No realizability constraint (R1)–(R4) is used: the positivity-only form of F3 holds. (b) The certificate is a global
version of C's near-cube argument: grouping $\lambda_{D_j}\mathcal D_j$ with the $-c$ parts of $\lambda_{L_{ij}}$, $\lambda_{L_{kj}}$
($-8A_j\kappa_j=-2c+32A_jH_j$ when $c=4A_j\sigma_j$) gives $8(E_{ij}+E_{kj})$ with C's $E_{ij}=\mathcal D_j-\frac c4\mathcal L_{ij}$, whose leading term
near the cube is $128\,w^j_iw^k_j$; summed over the six ordered pairs this is the $1024(\dots)$ part of $Q_2$. In the sum over all ordered pairs the
$d$-terms of the $E_{ij}$ telescope (C's Prop. 2.3 needed (R4) to make $d=O(\varepsilon^3)$; the summed form does not), and the remaining
multipliers absorb every term of higher order.

## 5. Consequence for type $(\mathcal P_3)$

**Theorem 5.1 [conditional on constructor C's Lemma 2.1 and Prop. 2.2 (unaudited)].** No convex body $K\subset\mathbb R^3$ of type
$(\mathcal P_3)$ satisfies $\Pi^2K=cK$ for any $c>0$; in particular none satisfies $\Pi K=TK$, $T\in GL(3)$.

*Proof.* By $GL(3)$-invariance and diagonal rescaling (C §2) normalize $p_i=e_i$, $s_i=1$. By C's Prop. 2.2 the finite data
$c,a_i,w^i_j,z_i,d_i$ are positive ($a_i=|C_i|>0$, $w^i_j>0$ since $C_i$ is 2-dimensional, $z_i=h_Z(e_i)>0$, $d_i=|Y_i|+2V(Y_i,C_i)>0$) and satisfy
$(A_i),(L_{ij}),(D_i)$. This contradicts Corollary 4.2. For (FP): $\Pi K=TK$ implies $\Pi^2K=cK$ (NOTE.md, F2'). $\square$

Together with the verified results (Paper 94 Theorem A; constructor B Theorem 9.1 excluding $(\mathcal C_n)$): a solution of $\Pi^2K=cK$ in
$\mathbb R^3$ whose generating measure has finitely many atoms is strictly convex, a linear image of a prism, or of type $(\mathcal P_n)$ with
$n\ge4$ [conditional on C's Lemma 2.1 / Prop. 2.2]. What the theorem depends on: C's Lemma 2.1 (structure of $\Pi K$, from Paper 94
Lemmas 2.3, 3.2) and C's Prop. 2.2 (the derivation of the twelve conditions). I re-derived the four ingredients of Prop. 2.2 (face of $\Pi K$
at $e_i$; line matching and its evaluation at $e_k$; diffuse matching and its value at $e_i$; area formulas for symmetric planar bodies plus
segments) and found no discrepancy; this is not an audit.

**Numerical test of Lemma 2.1 [numerical].** `code_D/face_test.py` takes a generic type-$(\mathcal P_3)$ body that is *not* a fixed point:
$K=\mathrm{diag}(0.7,1.1,0.9)B^3+\sum_lC_l+\sum_ls_lI_l$, $C_l\subset E_l$ ellipses with six distinct semi-axes $w^l_m$, $s=(1,1.3,0.8)$.
It computes $h_{\Pi K}(u)=|K|u^\perp|$ by adaptive quadrature of $\frac12\oint(p^2-p'^2)$ and takes one-sided directional derivatives by finite
differences extrapolated in $\varepsilon$ (model $D+\alpha\varepsilon\log\varepsilon+\beta\varepsilon+\gamma\varepsilon^2$). It compares them with the
support function of the predicted face $F(\Pi K,e_i)=G_i+A_jI_j+A_kI_k$, $G_i=4s_iJ_iN_i$:
- 18 directions $v\in E_i$ ($i=1,2,3$) give relative error $\le1.4\cdot10^{-8}$ (raw differences are off by $\sim10^{-3}$, so the
  extrapolation matters);
- at $u\in E_i$ generic the face is $A_iI_i$ (relative error $\le8\cdot10^{-8}$; transversal half-width $\le6\cdot10^{-10}$);
- at three generic $u$ the face is a point (half-width $\le3\cdot10^{-7}$, the largest one for $u$ at distance $0.01$ from $E_3$).

This confirms the constants and indices of Lemma 2.1 that enter $(A_i)$ and $(L_{ij})$: the atoms $A_l$, the line part $4s_iJ_iN_i$, and
the atomic part $A_k+4s_j\nu_{ji}$ of $\Pi K|E_i$ along $e_k$, which is the face of $\Pi K$ at $e_j$ read in direction $e_k$. The remaining steps of
Prop. 2.2 apply Lemma 2.1 to $\Pi K$ and use planar area formulas. For those steps one needs:
- $\Pi K$ is again of type $(\mathcal P_3)$;
- the parts $\Pi W$, $\Pi(W,G_l)$ and $\Pi(G_l,G_m)$ of $\Pi^2K$ charge no great circle. If $\mu$ charges no great circle (or $\lambda_l,\lambda_m$ are
  non-atomic on different circles), the set $\{(u,v):\det(u,v,n)=0\}$ is null for $\mu\otimes\mu$ ($\mu\otimes\lambda_l$, $\lambda_l\otimes\lambda_m$) by Fubini.

I checked these by hand.

## 6. Type $(\mathcal P_n)$, $n\ge4$: the matching system closes

Constructor C (§4, "What does not carry over") says the finite system for $n\ge4$ "no longer closes on a fixed finite set of numbers".
It does close if the areas of the shadows $N_l$ below are taken as unknowns and the conditions are read at $e_3$, $p_l$ and $J_3p_l$.
The derivation below uses only C's Lemma 4.1 and C's matching equations $(\star)$, $(\star\star)$ and the diffuse condition. It is the same
derivation as Prop. 2.2: faces of $\Pi K$ at atom directions; non-atomic part of a shadow read at the pole direction; areas of planar
body plus segments.

**Notation.** $N:=n-1$; $K=Z+C_0+\sum_lD_l+s_qI_{e_3}+\sum_ls_lI_{p_l}$ with unit $p_l\in E_3$, $D_l\subset m_l=\mathrm{span}(e_3,p_l)$, $J=J_3$,
$\theta_{lm}:=|p_l\times p_m|$. The finite data are:
- $a_0=|C_0|$, $x_l=h_{C_0}(Jp_l)$, $y_l=h_Z(Jp_l)$, $z_3=h_Z(e_3)$, and $\zeta_0=|(Z+C_0)|E_3|=a_0+d_0$;
- $a_l=|D_l|$, $w_l=h_{D_l}(p_l)$, $v_l=h_{D_l}(e_3)$;
- $\zeta_l=|N_l|$ with $N_l:=(Z+\sum_{m\ne l}D_m)|p_l^\perp$. We write $\zeta_l=\sum_{m\ne l}\theta_{lm}a_m+d_l$.

Here $d_0=|Y_0|+2V(Y_0,C_0)>0$ and $d_l>0$: $D_m|p_l^\perp$ is a linear image of $D_m$ with area $\theta_{lm}a_m$, and $|X+Y|\ge|X|+|Y|$.

Only coordinate-type support values occur, because $h_{D_m}(Jp_l)=\theta_{lm}w_m$, $h_{N_l}(e_3)=\eta_l:=z_3+\sum_{m\ne l}v_m$ and
$h_{N_l}(Jp_l)=\xi_l:=y_l+\sum_{m\ne l}\theta_{lm}w_m$. Put
$$A_0=a_0+4\textstyle\sum_ls_lx_l+4\sum_{l<m}\theta_{lm}s_ls_m,\qquad A_l=a_l+4s_qw_l+4s_lv_l+4s_qs_l,$$
$$H_0=h_K(e_3),\qquad H_l=h_K(Jp_l),\qquad \sigma_0=c/(4A_0),\qquad \sigma_l=c/(4A_l),$$
$$S_l:=|K|p_l^\perp|=\zeta_l+4\alpha_l\xi_l+4\beta_l\eta_l+4\alpha_l\beta_l\quad\text{with}\quad \alpha_l=s_q+v_l,\ \beta_l=x_l+\textstyle\sum_m\theta_{lm}s_m .$$
The faces of $\Pi K$ are $F(\Pi K,e_3)=G_0+\sum A_lI_{Jp_l}$ and $F(\Pi K,p_l)=G_l+A_0I_{e_3}+A_lI_{Jp_l}$. The support of $W$ at $e_3$ is
$h_W(e_3)=d_0+4\sum_mw_m(y_m+x_m)+4\sum_{m<m'}\theta_{mm'}w_mw_{m'}$.

**The system.** $\Pi^2K=cK$ implies the following $5n-3$ equations in $6n-2$ positive unknowns (plus $s$):
$$\begin{aligned}
&(\mathrm{At}_0)\ cs_q=16s_q^2\zeta_0+16s_q\textstyle\sum_lA_l(y_l+x_l)+4\sum_{l<m}\theta_{lm}A_lA_m,\\
&(\mathrm{At}_l)\ cs_l=16s_l^2\zeta_l+16s_l(A_0\eta_l+A_l\xi_l)+4A_0A_l,\\
&(\mathrm L^0_l)\ \sigma_0x_l=S_l-\textstyle\sum_m\theta_{lm}(A_m+4s_m\eta_m)\qquad(\text{$(\star)$ read at }Jp_l),\\
&(\mathrm L^p_l)\ \sigma_lw_l=h_W(e_3)+4\textstyle\sum_{m\ne l}s_m\xi_m\qquad(\text{$(\star\star)$ read at }p_l),\\
&(\mathrm L^e_l)\ \sigma_lv_l=S_l-\textstyle\sum_m\theta_{lm}A_m-4s_q(y_l+x_l)\qquad(\text{$(\star\star)$ read at }e_3),\\
&(\mathrm D_0)\ cz_3=\sigma_0^2a_0+16\sigma_0\textstyle\sum_ms_m\eta_mx_m+64\sum_{m<m'}\theta_{mm'}s_ms_{m'}\eta_m\eta_{m'}-16s_q^2\zeta_0,\\
&(\mathrm D_l)\ cy_l=\sigma_l^2a_l+4\sigma_l(\gamma_lw_l+\delta_lv_l)+4\gamma_l\delta_l-16\textstyle\sum_m\theta_{ml}s_m^2\zeta_m,\quad
\gamma_l=4s_q(y_l+x_l),\ \delta_l=4s_l\xi_l .
\end{aligned}$$
($(\mathrm D_0)$ uses $W|E_3+G_0=\sigma_0JC_0$ by $(\star)$; $(\mathrm D_l)$ uses $(W+\sum_{m\ne l}G_m)|m_l=\sigma_lR\,D_l$ by $(\star\star)$, and $G_0|m_l$, $G_l|m_l$
are segments along $p_l$, $e_3$ of half-lengths $\gamma_l$, $\delta_l$.)

**Checks [proved, exact; `code_D/pn_system.py`, `code_D/pn_check.py`, output `ALL PASS`].**
1. For $n=3$ ($p_1=e_1$, $p_2=e_2$, $s=1$) all 14 residuals coincide with constructor C's $(A_i),(L_{ij}),(D_i)$ under the obvious
   identification ($C_0=C_3$, $D_1=C_2$, $D_2=C_1$, $\kappa$ eliminated).
2. For $n=4$ with $p_3=(3/5,4/5)$, every prism over $C_0+\sum_ls_lI_{p_l}$ solves all 20 equations identically in $a_0,x_l,s$.
3. In each line condition $\kappa\cdot(\text{variable})=P$, where $\kappa_0=\sigma_0-4H_0$, $\kappa_l=\sigma_l-4H_l$ and $P$ has nonnegative
   coefficients and contains a $d$. So $\kappa_0,\kappa_l>0$ on positive solutions, exactly as for $n=3$.

So **Lemma $F_n$**: "this system has no solution with all unknowns $>0$" would exclude $(\mathcal P_n)$, conditional on C's Lemma 4.1 and
matching equations. For $n\ge5$ the $\theta_{lm}$ carry the cross-ratio moduli. For $n=4$ every configuration of three lines is
$GL(2)$-equivalent to $\{e_1,e_2,(3/5,4/5)\}$, which has rational $\theta$; two of the four $s$ remain free.

**LP probe for $n=4$ [numerical].** The slice is $s_q=s_1=s_2=s_3=1$, $p_3=(3/5,4/5)$: 25 positive unknowns $\kappa_0,\dots,\kappa_3$, $a_0$,
$d_0$, $x$, $y$, $z_3$, $a$, $w$, $v$, $d$ and 20 equations (quadratic except the four cubic $(\mathrm D)$). On it I ran the same LP as for $n=3$
(`code_D/lp_n4.py`: multipliers of degree $\le2$, resp. $\le1$ for the cubic equations; $Q$ of degree $\le4$ with nonnegative
coefficients; 5720 unknown coefficients and 17406 sign constraints). It is **feasible in floating point**:
- the interior-point solver finishes in 20 s;
- the smallest coefficient of $Q$ is $-3.6\cdot10^{-11}$, i.e. zero to solver accuracy, and 2978 coefficients are $>10^{-9}$.

The exact step failed in two ways:
- naive rounding to rationals fails (`lp_n4_verify.py`): about 1000 coefficients of $Q$ that are zero in the floating solution become
  slightly negative;
- a margin LP (`lp_n4_margin.py`, which maximizes the smallest coefficient) did not finish within the time box.

So Lemma $F_4$ on this slice is supported by a floating certificate and is **not proved**. Next steps:
1. Make the certificate exact. Options: project the multipliers onto the affine space where the vanishing coefficients of $Q$ vanish
   exactly (exact sparse linear algebra); or take a vertex solution with an exact simplex.
2. Repeat with $s_2,s_3$ free. The degrees then rise (e.g. $A_0A_l$ becomes quartic), so a lower-degree ansatz modelled on §4 is advisable.

## 7. Ledger

| claim | status |
|---|---|
| §1: $\kappa$-form of C's twelve conditions, cancellation-free $(\mathrm D''_i)$, $d$-free $(\mathrm{Ev}_i)$, $a_i<4$ | [proved] (exact identities, `check_forms.py`, `crosscheck.py`) |
| C's "$Z$ collapses to a segment, $c\to\infty$" near-solutions are an artifact of the residual normalization | [numerical] (remark in §1) |
| Theorem 4.1: identity (4.1), $Q$ with 677 positive integer coefficients | [proved] (exact; `verify_F3.py`, `cert_F3.json`) |
| Corollary 4.2 = **Lemma F3**, positivity only (even with $c>0$, $w>0$, $a,z,d\ge0$); (R1)–(R4) not needed | [proved] |
| Theorem 5.1: no body of type $(\mathcal P_3)$ satisfies $\Pi^2K=cK$ (hence none satisfies $\Pi K=TK$) | [conditional on C's Lemma 2.1 and Prop. 2.2] |
| Face structure of $\Pi K$ in C's Lemma 2.1 (atoms $A_l$, line parts $4s_iJ_iN_i$, no other faces) | [numerical] (`face_test.py`, relative error $\le10^{-7}$) |
| §6: closed finite system for $(\mathcal P_n)$, $5n-3$ equations in $6n-2$ unknowns | [proved] as a derivation from C's Lemma 4.1 and matching equations (checks: reproduces C's system for $n=3$; prism family for $n=4$; $\kappa>0$) |
| Lemma $F_4$ on the slice $s\equiv1$, $p_3=(3/5,4/5)$ | [numerical] (floating degree-2 certificate, `lp_n4.py`; exact rationalization not done) |
| Lemma $F_n$ in general ($n\ge4$, all $s$, all configurations) | [open] |

**Smallest remaining gap.**
1. *Type $(\mathcal P_3)$.* The algebra (Lemma F3) is closed. What remains is an independent audit of C's Lemma 2.1 and Prop. 2.2, which turn
   $\Pi^2K=cK$ into the twelve conditions. I re-derived them and tested Lemma 2.1 numerically; neither is an audit.
2. *Lemma M.* The remaining case is type $(\mathcal P_n)$, $n\ge4$. By §6 this is now a semi-algebraic statement of the same kind as F3
   (Lemma $F_n$). The parameters are: two free masses $s$ for $n=4$, and in addition the $n-4$ cross-ratio moduli for $n\ge5$.

## 8. Files in `code_D/` (all exact unless marked)

- `sysd.py`: C's $(\mathcal P_3)$ system, in C-form and in $\kappa$-form.
- `check_forms.py`: the identities of §1.
- `crosscheck.py`: agreement with `code_C/p3_system.py`; prism families.
- `polyd.py`: polynomial helpers.
- First certificate (§3): `lp_cert.py`, `lp_sparse.py` (floating LPs), `verify_from_lp.py` (exact), `cert_raw.json`.
- Symmetrization: `symmetrize.py` writes `cert_F3_sym.json` (intermediate).
- Final certificate: `lp_sym.py` (floating) and `build_cert.py` produce **`cert_F3.json`** (multipliers and the 677 terms of $Q$).
- **`verify_F3.py`**: stand-alone verifier of Theorem 4.1 (sympy + fractions). Run `python3 verify_F3.py` in `code_D/`; it prints
  `VERIFIED` in about 2 s.
- `q_structure.py`: $Q$ by degree.
- `explore_cyclic.py` [numerical]: cyclic sums of C's $E_{ij}$ (evidence only).
- `face_test.py` [numerical]: test of Lemma 2.1.
- `pn_system.py`, `pn_check.py`: the general-$n$ system of §6 and its exact checks.
- `lp_n4.py` (floating LP), `lp_n4_verify.py` (exact rationalization; fails so far) and `lp_n4_margin.py` (margin LP; unfinished): the
  $n=4$ probe.
