# Blind statements E — projection-body-fixed-points (N108), fifth pass (type (𝒫₄))

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_E.md`, `code_E/`
(except the DATA file `code_E/cert_P4.json`, see R3), `audit_hostile_E.md` or `code_hostile_E/`. You may read `NOTE.md`, `AUDIT.md` (sections
before "Fifth pass"), the verified files of the earlier passes (`constructor_C.md`, `constructor_D.md`, `audit_hostile_CD.md`,
`blind_reconstruction_CD.md` and their code), the paper `paper/projection-body-fixed-points/main.tex` (Paper 94 version 2: zonoids, decomposition of
generating measures into atoms / line parts / diffuse part, the rules for the generating measure of ΠZ(μ), Theorem A with types (𝒞_n) and (𝒫_n)), and
published literature.

**Setting.** Type $(\mathcal P_4)$, normalized: $K=Z+C_0+\sum_{l=1}^3D_l+s_qI_{e_3}+\sum_{l=1}^3s_lI_{p_l}$, $I_v=[-v,v]$, where $p_1,p_2,p_3\in E_3=e_3^\perp$
are pairwise independent unit vectors, $Z\neq\{0\}$ is a zonoid whose generating measure charges no great circle, $C_0\subset E_3$ and
$D_l\subset m_l=\mathrm{span}(e_3,p_l)$ are 2-dimensional origin-symmetric planar zonoids, $s_q,s_l>0$. $J$ = rotation by $90^\circ$ in $E_3$,
$\theta_{lm}=|p_l\times p_m|$. Unknowns: $a_0=|C_0|$, $x_l=h_{C_0}(Jp_l)$, $y_l=h_Z(Jp_l)$, $z_3=h_Z(e_3)$, $a_l=|D_l|$, $w_l=h_{D_l}(p_l)$,
$v_l=h_{D_l}(e_3)$, $d_0=|(Z+C_0)|E_3|-a_0$, $e_l=|N_l|-\sum_{m\neq l}\theta_{lm}a_m$ with $N_l=(Z+\sum_{m\neq l}D_m)|p_l^\perp$ (orthogonal projection),
and for $c>0$: $\sigma_0=c/(4A_0)$, $\sigma_l=c/(4A_l)$, $\kappa_0=\sigma_0-4H_0$, $\kappa_l=\sigma_l-4H_l$, where
$A_0=a_0+4\sum_ls_lx_l+4\sum_{l<m}\theta_{lm}s_ls_m$, $A_l=a_l+4s_qw_l+4s_lv_l+4s_qs_l$, $H_0=z_3+\sum_lv_l+s_q$, $H_l=y_l+x_l+\sum_{m\neq l}\theta_{lm}(w_m+s_m)$.

**R1 (structure of $\Pi K$).** $\Pi K=W+G_0+\sum_lG_l+A_0I_{e_3}+\sum_lA_lI_{Jp_l}$, where $G_0=4s_qJN_0$ with $N_0=(Z+C_0)|E_3$,
$G_l=4s_lR_{p_l}N_l\subset p_l^\perp$ ($R_{p_l}$ the rotation by $90^\circ$ in $p_l^\perp$), and $W$ charges no great circle. So $\Pi K$ is again of type
$(\mathcal P_4)$. Check every pair in $\mu\wedge\mu$, in particular that $G_l$ is non-atomic and that $|D_m|p_l^\perp|=\theta_{lm}a_m$.

**R2 (the system).** If $\Pi^2K=cK$, then (with $\zeta_0=a_0+d_0$, $\zeta_l=\sum_{m\neq l}\theta_{lm}a_m+e_l$, $\eta_l=z_3+\sum_{m\neq l}v_m$,
$\xi_l=y_l+\sum_{m\neq l}\theta_{lm}w_m$, $\alpha_l=s_q+v_l$, $\beta_l=x_l+\sum_{m\neq l}\theta_{lm}s_m$, $S_l=\zeta_l+4\alpha_l\xi_l+4\beta_l\eta_l+4\alpha_l\beta_l$):
- $(\mathrm{At}_0)$ $cs_q=16s_q^2\zeta_0+16s_q\sum_lA_l(y_l+x_l)+4\sum_{l<m}\theta_{lm}A_lA_m$;
- $(\mathrm{At}_l)$ $cs_l=16s_l^2\zeta_l+16s_l(A_0\eta_l+A_l\xi_l)+4A_0A_l$;
- $(\mathrm L^0_l)$ $\sigma_0x_l=S_l-\sum_{m\neq l}\theta_{lm}(A_m+4s_m\eta_m)$;
- $(\mathrm L^p_l)$ $\sigma_lw_l=d_0+4\sum_mw_m(y_m+x_m)+4\sum_{m<m'}\theta_{mm'}w_mw_{m'}+4\sum_{m\neq l}s_m\xi_m$;
- $(\mathrm L^e_l)$ $\sigma_lv_l=S_l-\sum_{m\neq l}\theta_{lm}A_m-4s_q(y_l+x_l)$;
- $(\mathrm D_0)$ $cz_3=\sigma_0^2a_0+16\sigma_0\sum_ms_m\eta_mx_m+64\sum_{m<m'}\theta_{mm'}s_ms_{m'}\eta_m\eta_{m'}-16s_q^2\zeta_0$;
- $(\mathrm D_l)$ $cy_l=\sigma_l^2a_l+4\sigma_l(\gamma_lw_l+\delta_lv_l)+4\gamma_l\delta_l-16\sum_{m\neq l}\theta_{lm}s_m^2\zeta_m$, $\gamma_l=4s_q(y_l+x_l)$, $\delta_l=4s_l\xi_l$.
Derive each equation independently (atoms of $\Pi^2K$; line parts on $E_3$ and on $m_l$ read in coordinate directions; support of the diffuse part); report any
discrepancy precisely. Show that all unknowns are strictly positive on a $(\mathcal P_4)$ body (in particular $d_0,e_l>0$ and $\kappa_0,\kappa_l>0$).

**R3 (no positive solution).** The system of R2 has no solution with all unknowns and masses positive. Prove it by any method. You may use the certificate file
`code_E/cert_P4.json` as DATA only (inspect its format; it is claimed to give multipliers $\lambda_r$ with $\sum_r\lambda_rP_r=Q$, $Q$ with nonnegative integer
coefficients, for the system written with $\kappa_0,\kappa_l$ as unknowns, $c$ replaced by $4A_0\sigma_0$ resp. $4A_l\sigma_l$, extra equations $A_0\sigma_0=A_l\sigma_l$,
and a normal form of the $\theta$'s): if you use it, rebuild the polynomials $P_r$ YOURSELF from R2 (and derive the normal form/rescaling of $\theta$ yourself), expand
in exact integer arithmetic and check the identity and the signs. Alternatively find your own certificate.

**R4 (conclusion).** No convex body of type $(\mathcal P_4)$ satisfies $\Pi^2K=cK$. Hence (with Paper 94's Theorem A, proved for $\Pi K=TK$, and the verified
exclusions of $(\mathcal C_n)$ and $(\mathcal P_3)$): every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has at most four atoms is strictly
convex or a linear image of a prism $C\times[-1,1]$. State exactly what follows.

**R5 (optional).** For $(\mathcal P_5)$ with the configuration of four lines in $E_3$ of cross-ratio parameter $u$ and all masses equal, check the claim that the
analogous system has no positive solution for $u=1$ (a certificate file `code_E/cert_P5_slice_u1.json` exists; same rules as in R3).

For each Ri report: proved, false (counterexample), or not reconstructed; extra hypotheses; constants. Priority: R2, R1, R3, R4, R5. Write
`blind_reconstruction_E.md` incrementally; code in `code_blind_E/`.
