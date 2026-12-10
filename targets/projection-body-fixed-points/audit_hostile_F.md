# Hostile audit F (sixth pass) — `constructor_F.md` (type $(\mathcal P_5)$ with free parameters; $(\mathcal P_n)$ for every $n$; Lemma M)

Curated by Paata Ivanisvili

**Audited version.** `constructor_F.md` md5 `e92d159f14aedabece7f7dca7cfbe405` (368 lines), `code_F/` as of 10:04 UTC,
in particular `verify_F.py` md5 `929028e58b7c707474589b2cc229c318`, `cert_P5_free_homog.json` md5 `85e709d40ef2ef1285f539cf8e352611`,
`cert_P5_free.json` md5 `8254032cbe340136e0c1e84e8b089a31`, `cert_uniform.json` md5 `cbe3401f000f05277b04b347486b3adb`,
`cert_P5_orbit.json` … `cert_P9_orbit.json` md5 `d1087eaf…`, `49eccd53…`, `a4c41410…`, `2de43f33…`, `012aeb09…`,
`check_uniform.py` md5 `251ad68065c151178d74319635f98c11`, `uniform_instance.py` md5 `733ceae0…`, `model_Pn_ext.py` md5 `7ad1d402…`.
All of them were unchanged when I re-checked the md5s at the end of the audit.

Context read: `ROLES.md` (md5 `29591905…`), `NOTE.md` (md5 `4d65cc2f…`), `AUDIT.md` (md5 `09a567d6…` at the start; the coordinator's
launch note, committed at 10:04:42 UTC, changed it to `24d3a2d5…`, and I read the sixth-pass section of that version), `constructor_C.md`,
`constructor_D.md`, `constructor_E.md` (md5 `3cafa066…`), `audit_hostile_CD.md`, `blind_reconstruction_CD.md`, `audit_hostile_E.md` (md5
`3112d485…`), `blind_reconstruction_E.md`, `code_hostile_E/model_Pn.py` (md5 `f76a8a9c…`), `code_hostile_E/hv_cert.py` (md5 `7cecb5c8…`),
Paper 94 (`paper/projection-body-fixed-points/main.tex`, md5 `f804f3f2…`). **Not read:** `blind_reconstruction_F.md`, `code_blind_F/`.

**Date.** 2026-12-10 (UTC). **No git write.** I wrote only this file and `code_hostile_F/`.
- My first runs left a bytecode cache inside `code_hostile_F/` only; I deleted it, and the final runs (`hf_run_all.sh`) disable caching.
- The existing cache in `code_hostile_E/` dates from 09:30 UTC, before this audit, and was not rewritten.
- The constructor's scripts ran only as separate processes started from `/tmp`, for comparison. My verifier imports nothing from
  `code_F/`, `code_E/`, `code_D/`.

---

## 0. Verdict

**VALID.** There are no fatal, serious or moderate findings. The seven minor findings (§9) concern wording and the consistency between
text and code; none affects a proof.

Lemma M holds. Every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has finitely many atoms is strictly convex or a
linear image of a prism $C\times[-1,1]$. The proof uses only:
- Paper 94 v3: Theorem A, Proposition prop:FPP2, Lemma lem:PiPn and Proposition prop:Pnsystem, the last two stated for every $n$;
- the uniform certificate `cert_uniform.json`.

What I checked:
1. **Certificates.** My own exact verifier confirms all seven certificate files, and the uniform certificate for $N=2,\dots,10$
   ($n=3,\dots,11$). Every count and coefficient range stated by F is reproduced.
2. **All-$N$ argument.** The argument for every $N$ (Lemmas 5.1, 5.2, Theorem 5.3) is correct line by line. Its finite inputs hold with
   my code, and the affine prediction $Q^{(N)}=Q^{(7)}+(N-7)(Q^{(8)}-Q^{(7)})$ holds on **every** monomial at $N=9$ and $N=10$.
3. **General-$n$ derivation.** No step of the derivation uses a bound on $N$ (§2). Three implementations of the residuals (mine, hostile
   E's, F's) coincide exactly as polynomials with symbolic $\theta_{lm}$ and masses. The exact discrete model passes for $n=8,10,12,16$
   with new seeds and generator counts.
4. **Scope.** Corollary 5.5 is a classification only for $\Pi K=TK$; for $\Pi^2K=cK$ the results are exclusions only. F states this
   correctly.

## 1. Per-claim table

| claim (`constructor_F.md`) | verdict | severity | exact fix |
|---|---|---|---|
| §1.2, Lemma 1.1: $\mathbb Z^{2+N}$ grading, $S_N$ symmetry, $\theta_{lm}$ as free variables, normalization $t_{lm}=s_ls_m\theta_{lm}$, $h$-grading | VALID | — | optional: replace "exact expansion" by the term-by-term weights of §3, which hold for every $N$ |
| §1.3 / F7: slice LPs at non-Ptolemy $(A,B,C)$ | not re-run (superseded by F1, used nowhere) | — | — |
| Theorem 2.1 (identity for $(\mathcal P_5)$, masses variables and masses 1) | VALID, independently verified | — | — |
| Theorem 3.1, Corollary 3.2 / F1, F2 | VALID | — | — |
| §4 / F3: certificates for $n=5,\dots,9$ | VALID, independently verified | — | — |
| Lemma 5.1 (locality; $\le4$ indices; $S_N$) | VALID | minor (m3) | — |
| Lemma 5.2 (affine dependence on $N$) | VALID | — | — |
| Theorem 5.3 / F4 ($Q^{(N)}\ge0$, $\ne0$ for all $N\ge2$) | VALID | minor (m1) | state the index bound once (6) in text and code |
| Theorem 5.4 / F5 (no $(\mathcal P_n)$ body, $n\ge3$, satisfies $\Pi^2K=cK$) | VALID | minor (m2, m6) | see §9 |
| Corollary 5.5 / F6 (Lemma M) | VALID | — | — |
| §5.5 / F8 (one-sided use; closed diffuse multipliers) | VALID | — | — |
| §6 (what general $n$ rests on) | VALID | minor (m5, m7) | wording |
| Status lines / §8–9 (file list, run instructions) | VALID | minor (m4) | note the $N\le9$ naming limit of `verify_F.py` |

## 2. Item 1: the general-$n$ system

**Hand re-derivation for general $N$.** The setting is
$$K=Z+C_0+\textstyle\sum_{l\le N}D_l+s_qI_{e_3}+\sum_ls_lI_{p_l},\qquad \mu=\mu_d+\lambda_0+\textstyle\sum_l\lambda_l+s_q\delta_{\pm e_3}+\sum_ls_l\delta_{\pm p_l},$$
with the $p_l\in E_3$ pairwise independent. Every step that could depend on $N$ is listed below; I checked each for arbitrary $N$.

- **(a) Rich circles.** Two atoms span exactly one great circle: $\{p_l,p_m\}$ spans $E_3$, and $\{e_3,p_l\}$ spans $m_l$. Since the
  $p_l$ are pairwise independent, $m_l\cap E_3=\{\pm p_l\}$ and $m_l\cap m_m=\{\pm e_3\}$ for $l\ne m$, so $p_m\notin m_l$. Hence $E_3$
  carries exactly the $N$ atoms $p_l$, each $m_l$ carries exactly $e_3$ and $p_l$, and every other great circle carries at most one atom.
- **(b) Pairs in $\mu\wedge\mu$.** These come from Paper 94 lem:rules and the proof of lem:PiPn, and there are five kinds for every $N$:
  - **Atom pairs.** $(p_l,p_m)$ gives $4\theta_{lm}s_ls_m$ at $\pm e_3$, and $(e_3,p_l)$ gives $4s_qs_l$ at $\pm Jp_l$.
  - **Squares.** $\lambda_0\wedge\lambda_0$ gives $a_0$ at $\pm e_3$, and $\lambda_l\wedge\lambda_l$ gives $a_l$ at $\pm Jp_l$.
  - **An atom with a circle through it.** $p_l$ with $\lambda_0$ gives $4s_lx_l$ at $\pm e_3$, since $C_0|p_l^\perp=x_lI_{Jp_l}$; $p_l$ with
    $\lambda_l$ gives $4s_lv_l$ at $\pm Jp_l$; $e_3$ with $\lambda_l$ gives $4s_qw_l$ at $\pm Jp_l$.
  - **An atom with the rest.** $e_3$ with $\mu_d+\lambda_0$ gives $G_0=4s_qJN_0$, and $p_l$ with $\mu_d+\sum_{m\ne l}\lambda_m$ gives
    $G_l=4s_lR_{p_l}N_l$.
  - **All other products** ($\mu_d\wedge\mu_d$, $\mu_d\wedge\lambda_i$, $\lambda_i\wedge\lambda_j$ for $i\ne j$) charge no great circle
    and give $W$.

  As $N$ grows, the number of terms grows, but no new kind of term appears.
- **(c) Atoms of $\Pi K$.** Atoms arise only at poles of rich circles, so the atoms of $\Pi K$ are exactly $\pm e_3$, with
  $A_0=a_0+4\sum s_lx_l+4\sum\theta s s$, and the $\pm Jp_l$, with $A_l=a_l+4s_qw_l+4s_lv_l+4s_qs_l$. The $Jp_l$ are pairwise
  independent and lie in $E_3$. So $\Pi K$ is again of type $(\mathcal P_n)$, with $p_l\mapsto Jp_l$ and the same $\theta_{lm}$.
- **(d) $G_l$ and $G_0$ have no atoms.** An atom of the measure generating $G_l$ would need a great circle through $p_l$ charged by
  $\mu_d+\sum_{m\ne l}\lambda_m$. A great circle through $p_l$ meets $m_m$ ($m\ne l$) in a single pair, because $p_l\notin m_m$, and
  $\lambda_m$ does not charge that pair; $\mu_d$ charges no circle at all. The argument for $G_0$ is the same, with $E_3$ in place of
  $m_m$. This is the only place where $p_l\notin m_m$ enters, and it holds for every pair $l\ne m$.
- **(e) $W$** charges no great circle (rule (c) with (H)), whatever the number of summands.
- **(f) Faces.** $F(K,e_3)$ is a translate of $C_0+\sum_ls_lI_{p_l}$, and $F(K,Jp_l)$ is a translate of $D_l+s_qI_{e_3}+s_lI_{p_l}$:
  for $m\ne l$ we have $\langle p_m,Jp_l\rangle=\pm\theta_{lm}\ne0$, so $I_{p_m}$ and $D_m$ contribute only points.
- **(g) Oblique projections**, the only non-coordinate quantities: $|D_m|p_l^\perp|=\theta_{lm}a_m$, $h_{D_m}(Jp_l)=\theta_{lm}w_m$,
  $h_{G_m}(p_l)=\theta_{lm}h_{G_m}(Jp_m)$ and $|Jp_l\times Jp_m|=\theta_{lm}$. Each concerns one pair $(l,m)$ and follows from central
  symmetry and a one-dimensional projection. All the mixed areas in $|N_l|$ are absorbed into $e_l=|N_l|-\sum_{m\ne l}\theta_{lm}a_m\ge|Z|p_l^\perp|>0$.
- **(h) Readings.** I re-derived $(\mathrm{At}_0)$, $(\mathrm{At}_l)$, $(\mathrm L^0_l)$, $(\mathrm L^p_l)$, $(\mathrm L^e_l)$, $(\mathrm D_0)$
  and $(\mathrm D_l)$ for general $N$, including:
  - $S_l$ from $K|p_l^\perp=N_l+\alpha_lI_{e_3}+\beta_lI_{Jp_l}$;
  - $h_W(e_3)=|K|E_3|-A_0-\sum_mh_{G_m}(e_3)=h_3$;
  - $M|E_3=\sigma_0JC_0+\sum_m4s_m\eta_mI_{Jp_m}$ and $M|m_l=\sigma_lRD_l+\gamma_lI_{p_l}+\delta_lI_{e_3}$;
  - $h_{W'}(u)=|M|u^\perp|-|G_0||\langle u,e_3\rangle|-\sum_m|G_m||\langle u,p_m\rangle|$, which at $u=Jp_l$ leaves $\sum_{m\ne l}\theta_{lm}|G_m|$.

  Each is a sum over $m$ of terms of a single shape.

**Conclusion.** No step of C's Lemma 4.1, D §6, E §1.2 or Paper 94's lem:PiPn and prop:Pnsystem uses $N\le4$ or any other bound on $N$.

**Exact discrete model, run by me for $n\ge7$.** I used F's `model_Pn_ext.py`. `diff` against the hostile-E original shows only the
import path and ten more directions; I checked by hand that each new direction is a rational unit vector and that all 16 are pairwise
non-parallel. I ran it from `/tmp`, with new seeds and generator counts and three new values of $N$:

| $N$ ($n$) | seed | $n_Z,n_C,n_D$ | exact checks | failures | time |
|---|---|---|---|---|---|
| 7 (8) | 3 | 5, 3, 2 | 239 | 0 | 1 s |
| 9 (10) | 4 | 4, 3, 2 | 337 | 0 | 1 s |
| 11 (12) | 5 | 3, 3, 2 | 451 | 0 | 4 s |
| 15 (16) | 6 | 3, 2, 2 | 727 | 0 | 11 s |

The checks cover:
- the data of $K$: $e_l\ge|Z|p_l^\perp|>0$, $d_0\ge|Z|E_3|>0$, $H_0$, $H_l$, $|K|E_3|$, $S_l$;
- the structure of $\Pi K$: the class by origin equals the class by direction for every generator;
- $A_0$, $A_l$, $G_0$, $G_l$, with their areas and support values;
- $h_W(e_3)$ and $h_W(p_l)$, and that no generator of $W$ lies in a plane $m_l$;
- every generator of a predicted part of $\Pi^2K$ lies at its predicted direction or plane;
- the right sides of the atom readings (by origin and by direction), the line readings, and the diffuse readings before matching;
- the total $h_{\Pi^2K}(e_3)$.

Output: `code_hostile_F/hf_model_runs_output.txt`.

**Same residuals, symbolically** (`hf_crosscheck.py`):
- **(A)** My residuals equal the hostile-E auditor's (`hv_cert.residuals`), which come from an independent derivation (shadows minus
  known parts) and are what the model confirms. The comparison is an exact polynomial identity with the $\theta_{lm}$ and all masses as
  symbols, for $N=2,\dots,11$.
- **(B)** My residuals equal the ones printed by F's `verify_F.py --dump N`, for $N=2,\dots,9$. The sign convention is the same.

All three implementations are local (Lemma 5.1(i); I checked this for mine for $N\le11$). So agreement up to $N=11$ covers every kind of
summand that occurs for larger $N$, and my verifier's residuals are tied to exact geometry.

## 3. Item 2: the $\theta_{lm}$ as independent variables; grading and normalization

**Free $\theta$ is legitimate.** The certificate is an identity in $\mathbb Z[\text{unknowns},t_{lm}]$. At a $(\mathcal P_n)$ body the
actual $\theta_{lm}=|p_l\times p_m|$ are positive numbers that satisfy further relations (Ptolemy for $N=4$, and in general the relations
among the angles of $N$ lines in a plane). Dropping these relations only enlarges the set of possible solutions, so nonexistence for the
larger set implies it for the geometric one. Every occurrence of $\theta$ in the formulas is an absolute value $|\langle Jp_l,p_m\rangle|$,
because all summands are centrally symmetric. No signed quantity is replaced by a positive variable, so nothing is lost.

**Homogeneity, checked by computation.** With masses variable, every residual is homogeneous for F's weights, for $N=2,\dots,8$
(`hf_uniform.py`). The residual weights agree with Lemma 1.1:

| residual | weight |
|---|---|
| $\mathrm C_l$ | $(2,1;0)$ |
| $\mathrm{At}_0$, $\mathrm D_0$ | $(2,2;0)$ |
| $\mathrm{At}_l$ | $(3,1;e_l)$ |
| $\mathrm L^0_l$, $\mathrm L^e_l$ | $(1,1;-e_l)$ |
| $\mathrm L^p_l$ | $(2,0;0)$ |
| $\mathrm D_l$ | $(3,1;-e_l)$ |

**Homogeneity for every $N$, by hand.** It is visible term by term: each abbreviation is homogeneous.

| abbreviations | weight |
|---|---|
| $\zeta_0$, $A_0$, $h_3$, $\delta_l$ | $(2,0;0)$ |
| $\zeta_l$, $S_l$, $\gamma_l$ | $(1,1;-e_l)$ |
| $\eta_l$, $H_0$, $\sigma_0$, $\alpha_l$ | $(0,1;0)$ |
| $\xi_l$, $H_l$, $\sigma_l$, $\beta_l$ | $(1,0;-e_l)$ |
| $A_l$ | $(1,1;e_l)$ |
| $c=4A_0\sigma_0=4A_l\sigma_l$ | $(2,1;0)$ |

For example, $\theta_{lm}a_m$ has weight $(0,0;-e_l-e_m)+(1,1;e_m)=(1,1;-e_l)$, the weight of $e_l$, and
$\theta_{lm}s_m^2\zeta_m$ has weight $(3,1;-e_l)$, the weight of $c\,y_l$. I checked every summand of the 8 residual types this way.
So Theorem 5.4 does not need the "for all $N$ by Lemma 5.1" reduction for homogeneity (m2).

**Normalization.** Take $\tau=1/s_q$, $\rho_l=1/s_l$ and $\alpha=1$. This sends every mass to 1 and $\theta_{lm}$ to
$\rho_l^{-1}\rho_m^{-1}\theta_{lm}=s_ls_m\theta_{lm}$. Each residual is multiplied by a positive monomial, so positive solutions go to
positive solutions. The remaining $h$-grading is $h=(w_1-\sum_iz_i)/2$, which equals 1 on $\kappa_l,a_0,d_0,x_l,y_l,e_l,t_{lm}$ and 0 on
$\kappa_0,z_3,a_l,w_l,v_l$. All residuals have $h=1$ except $\mathrm D_l$, which has $h=2$. This matches F.

**Verdict:** VALID.

## 4. Item 3: independent exact verification of the certificates

**My verifier** consists of `hf_poly.py`, `hf_system.py` and `hf_verify.py`, and imports nothing from `code_F/`, `code_E/` or `code_D/`.
- `hf_system.py` builds the residuals from the displayed equations of Paper 94 prop:Pnsystem, which are the same as E §1.2, with
  F's residual convention (left side minus right side; $c\to4A_0\sigma_0$ in $\mathrm{At}_0$ and $\mathrm D_0$, $c\to4A_l\sigma_l$ in
  $\mathrm{At}_l$ and $\mathrm D_l$). It is generic in the algebra and uses structured variable keys, so it has no limit on $N$.
- `hf_poly.py` provides sparse integer polynomials with packed exponents.
- `hf_verify.py` reads explicit or orbit-compressed certificates and does its own orbit expansion: every injective relabelling of the
  involved indices into $[N]$, keeping *distinct* images. It then checks:
  - (A) it expands $Q=\sum_r\lambda_rP_r$ with its own arithmetic;
  - (B) it expands $Q$ again with python-flint `fmpz_mpoly`, from residuals rebuilt in that ring, and compares;
  - (C) it checks $\sum_r\lambda_r(\mathrm{pt})P_r(\mathrm{pt})=Q(\mathrm{pt})$ at 6 random rational points, with the residuals evaluated
    directly as exact rationals.

  It accepts only if $Q\ne0$, all coefficients are $\ge0$, (B) agrees and (C) holds. For explicit certificates it also asserts that the
  variable list is exactly the expected unknowns.

| certificate | $N$ | masses | multiplier terms | $Q$: monomials | coefficients | degrees of $Q$ | (B) | (C) | verdict |
|---|---|---|---|---|---|---|---|---|---|
| `cert_P5_free_homog.json` | 4 | variables | 2701 | 2208 | 20 … 30720 | 8–12 | = | true | VERIFIED |
| `cert_P5_free.json` | 4 | 1 | 2701 | 2208 | 20 … 30720 | 2–6 | = | true | VERIFIED |
| `cert_P5_orbit.json` | 4 | 1 | 3728 | 7632 | 96 … 1548288 | 2–6 | = | true | VERIFIED |
| `cert_P6_orbit.json` | 5 | 1 | 7828 | 13992 | 384 … 1572864 | 2–6 | = | true | VERIFIED |
| `cert_P7_orbit.json` | 6 | 1 | 11806 | 13527 | 912 … 2334720 | 3–5 | = | true | VERIFIED |
| `cert_P8_orbit.json` | 7 | 1 | 16186 | 55093 | 720 … 6451200 | 2–6 | = | true | VERIFIED |
| `cert_P9_orbit.json` | 8 | 1 | 14345 | 63904 | 12 … 12288 | 3–5 | = | true | VERIFIED |

All numbers agree with F's §2.2 and §4. `hf_homog.py` adds the following, all confirmed:
- $Q$ of the homogeneous certificate has the single multidegree $(8,2;1,1,1,1)$, and every nonzero $\lambda_rP_r$ is homogeneous of that
  degree.
- The terms per equation are 126 for each $\mathrm C_l$, 45 for $\mathrm{At}_0$, 36 for each $\mathrm{At}_l$, 163, 212 and 123 for each
  $\mathrm L^0_l$, $\mathrm L^p_l$, $\mathrm L^e_l$, 0 for $\mathrm D_0$ and 4 for each $\mathrm D_l$; the maximum $|c|$ is 3072.
- `cert_P5_free.json` is exactly `cert_P5_free_homog.json` with the masses set to 1, multiplier by multiplier, in 38 variables.

**Negative controls** (`hf_controls.py`, uniform certificate at $N=5$):
- **Coefficient perturbations.** Of 60 certificates with one orbit coefficient changed by $\pm1$, 54 are rejected. The 6 accepted
  ones are genuinely valid certificates: python-flint re-expands each to $Q\ge0$ with minimum coefficient 1 to 8, which reflects slack in
  the LP vertex.
- **Dropped residual types.** Dropping all multipliers of one residual type is rejected for each of the 8 types (262 to 9805 negative
  coefficients).
- **Deliberate derivation slips** in the residuals, with the certificate unchanged:
  - $\mathrm{At}_0$ without $4\sum t_{lm}A_lA_m$: rejected.
  - $\mathrm L^0_l$ with $\kappa_0x_l$ in place of $\sigma_0x_l$: rejected.
  - $\mathrm D_l$ without $4\gamma_l\delta_l$: rejected.
  - $\mathrm D_l$ with the sign of $16\sum t_{lm}s_m^2\zeta_m$ flipped: **accepted**. This is correct, not a verifier hole. The slip
    subtracts a positive polynomial from $P_{\mathrm D_l}$, and $\lambda_{\mathrm D_l}=-12A_l-24\alpha_l\le0$, so $Q$ only gains positive
    terms. It is the one-sided use of the diffuse equations (F8): the exclusion holds even if that term had the other sign.

## 5. Item 4: the uniform certificate and the all-$N$ argument

**The file** `cert_uniform.json` has 143 entries, per residual type $\mathrm C$ 23, $\mathrm{At}_0$ 8, $\mathrm{At}$ 17, $\mathrm L^0$ 36,
$\mathrm L^p$ 25, $\mathrm L^e$ 27, $\mathrm D_0$ 3 and $\mathrm D$ 4. The multiplier degree is $\le3$ ($\le1$ for $\mathrm D_0$ and
$\mathrm D_l$), and $|c|\le1920$. All of this matches F. In addition, **every entry involves at most 3 indices** (its residual's own
index together with the indices of its monomial).

**Instances, checked by my code** (`hf_uniform.py`). For each $N$ the uniform certificate is expanded with my orbit expansion, and $Q^{(N)}$
is checked to be nonzero with all coefficients $\ge0$:

| $N$ ($n$) | multiplier terms | $Q^{(N)}$: monomials | coefficients | max indices in a monomial | cross-checks |
|---|---|---|---|---|---|
| 2 (3) | 257 | 481 | 8 … 10240 | 2 | flint =, points |
| 3 (4) | 623 | 2040 | 8 … 11264 | 3 | flint =, points |
| 4 (5) | 1204 | 6634 | 8 … 12288 | 4 | flint =, points |
| 5 (6) | 2042 | 17833 | 8 … 12288 | 5 | flint =, points |
| 6 (7) | 3179 | 41661 | 8 … 12288 | 6 | flint =, points |
| 7 (8) | 4657 | 87496 | 8 … 12288 | 6 | flint =, points |
| 8 (9) | 6518 | 169105 | 8 … 12288 | 6 | flint =, points |
| 9 (10) | 8804 | 305814 | 8 … 12288 | 6 | own expansion, points |
| 10 (11) | 11557 | 523813 | 8 … 12288 | 6 | python-flint expansion |

The counts for $N=2,\dots,9$ are F's. $N=10$ is new.

**(a) Every summand carries its summation index.** In the formulas with masses 1, every summand of every sum $\sum_m$ or $\sum_{m<m'}$
contains a variable carrying that index. Inside the sums, the constants that come from setting masses to 1 always multiply such a variable:
- the 4 of $A_m$ appears in $A_m(x_m+y_m)$, $\theta_{mm'}A_mA_{m'}$ and $\theta_{lm}A_m$;
- the 1 of $s_m$ appears in $\theta_{lm}(w_m+1)$, $\theta_{lm}s_m$, $s_m\eta_mx_m$, $\theta s_ms_{m'}\eta\eta$, $s_m\xi_m$ and $\theta_{lm}s_m^2\zeta_m$.

Locality (i) therefore holds for every $N$. Computationally (my residuals): residuals of $N$ lines with all index-$N$ variables set to 0
equal the residuals of $N-1$ lines, for $N=3,\dots,11$.

**(b) Index bounds.**
- **Residual monomials.** For $N=10$ and $N=11$ they have $\le4$ indices, also when the own index is counted. Four indices occur only in
  $\mathrm D_0$, through $64\sum\theta_{mm'}\eta_m\eta_{m'}$, for example $t_{ab}v_cv_d$.
- **Products before cancellation.** Each representative (relabelled into $\{1,2,3\}$) times each monomial of its residual for $N=10$
  involves at most **6** indices. This bound holds for every $N$: by equivariance and locality, the at most 4 indices of a residual
  monomial that lie outside the representative's indices can be moved to fresh labels $\le3+4=7\le10$.
- **Monomials of $Q^{(N)}$.** They have at most 6 indices for every $N$, and 6 is attained for $N=6,\dots,10$.

F's bound "at most 6" is right. `check_uniform.py` only asserts $\le7$ (m1), which would also suffice (see (d)).

**(c) Lemma 5.2.** I checked the proof line by line.
- A member $(r',\mu')$ contributes to $Q^{(N)}[M]$ iff $\mu'\mid M$ and $M/\mu'\in\operatorname{supp}P^{(N)}_{r'}$. Then
  $I(\mu')\cup I(M/\mu')=I(M)$, so only the own index of $r'$ can lie outside $I(M)$.
- **Members with all indices in $I(M)$** are the distinct images under injective maps into $I(M)$. That set does not depend on $N$, and
  by repeated use of Lemma 5.1(i) neither does any coefficient $P^{(N)}_{r'}[M/\mu']$, since its monomial and residual live on indices
  $\le\max I(M)$. This gives $A_M$.
- **Members whose own index $l$ lies outside $I(M)$.** For $l'\notin I(M)\cup\{l\}$, the transposition $(l\,l')$ fixes $M$ and $\mu'$.
  It maps the member $\sigma(r,\mu)$ to $(l\,l')\sigma(r,\mu)$, which is again a member because the family is closed under relabelling.
  Its contribution is the same by equivariance, and independent of $N$ by locality (move the own index to $\min([N]\setminus I(M))$).
- **Counting.** For each pattern there is exactly one member for each of the $N-k$ indices outside $I(M)$. Distinct images do not
  collapse, because they differ in the own index. This gives $(N-k)B_M$.
- **Symmetry.** $Q^{(N)}[\sigma M]=Q^{(N)}[M]$ follows because the member family and the residuals are permuted together. Computationally,
  $Q^{(9)}$ and $Q^{(10)}$ are invariant under $(12)$ and the $N$-cycle.

The proof never uses the value of $N$.

**(d) Theorem 5.3: the two-point check, and why it suffices for all $N\ge7$.**
- **The check, re-done with my code.** $Q^{(7)}\ge0$, with 87496 positive coefficients, and $Q^{(8)}[M]\ge Q^{(7)}[M]$ on all 87496
  monomials supported on $\{1,\dots,7\}$. The monomials of $Q^{(8)}$ supported on $\{1,\dots,7\}$ are exactly the support of $Q^{(7)}$.
- **Every monomial is reached.** Let $M$ be a monomial of $Q^{(N)}$ for some $N\ge7$. It has $k\le6$ indices by (b), and by symmetry
  $Q^{(N)}[M]=Q^{(N)}[M_0]$ with $M_0$ the order-preserving compression to $\{1,\dots,k\}\subseteq\{1,\dots,7\}$. By Lemma 5.2 at $N=7$
  and $N=8$, which needs $\max I(M_0)\le7$, we get $B_{M_0}=Q^{(8)}[M_0]-Q^{(7)}[M_0]\ge0$, hence
  $Q^{(N)}[M_0]=Q^{(7)}[M_0]+(N-7)B_{M_0}\ge0$.
- **No monomial appears only for larger $N$.** If $M_0$ is absent from both $Q^{(7)}$ and $Q^{(8)}$, then $A+(7-k)B=0=A+(8-k)B$, so
  $A=B=0$ and the coefficient is 0 for every $N$.
- **$Q^{(N)}\ne0$.** $Q^{(N)}[M]\ge Q^{(7)}[M]>0$ on the support of $Q^{(7)}$.
- **The bound 7 would suffice.** An index bound of 7 instead of 6 would still work, since $I(M_0)\subseteq\{1,\dots,7\}$.

**Affine prediction, beyond what F checked.** $Q^{(9)}$ and $Q^{(10)}$, computed directly, satisfy $Q^{(N)}[M]=Q^{(7)}[c(M)]+(N-7)
\big(Q^{(8)}[c(M)]-Q^{(7)}[c(M)]\big)$ on **every** monomial: 305814 at $N=9$ and 523813 at $N=10$, where $c(M)$ is the compression.
They also satisfy it on every monomial supported on $\{1,\dots,7\}$. F checked $N=9$ on the latter set only.

**Verdict:** Lemmas 5.1, 5.2 and Theorem 5.3 are VALID.

## 6. Item 5: Theorem 5.4 and Corollary 5.5

**The chain.** Let $K$ satisfy $\Pi K=TK$, with finitely many atoms.
1. **Theorem A** (Paper 94 v3) gives three cases: (i) strictly convex; (ii) a linear image of a prism; (iii) $\mu_d\ne0$, $n\ge5$ atoms
   forming a near-pencil, and $\mu_\ell$ charging exactly the $n$ circles they span. Case (iii) is exactly Definition def:Pn.
2. **Prop. prop:FPP2** gives (FP) $\Rightarrow$ (P2), with $c=|\Pi K|/|K|$.
3. **Normalization.** Type $(\mathcal P_n)$ and (P2) are invariant under linear maps.
4. **Positive unknowns.** By def:Pn and the Data paragraph of Paper 94, which hold for every $n$: $Z$ is full-dimensional, and $C_0$ and
   $D_l$ are 2-dimensional and strictly convex. So all of $a_0,d_0,z_3,x_l,y_l,a_l,w_l,v_l,e_l$, the masses and the $\theta_{lm}$ are
   positive.
5. **The κ-form** of prop:Pnsystem holds for every $n$, and $\kappa_0,\kappa_l>0$ follows from eq:kappaforms, whose closed forms are
   stated for every $N$. My residuals equal $\kappa u-R$ with exactly those closed forms $R$, masses variable, for $N=2,\dots,8$; both
   sides are local, so this holds for all $N$. Each $R$ has positive coefficients and contains $e_l$ or $d_0$.
6. **Normalize the masses** to 1 (§3).
7. **Contradiction.** All residuals vanish at a point with every coordinate positive, so $Q^{(N)}=\sum\lambda_rP_r=0$ there. This
   contradicts Theorem 5.3: a nonzero polynomial with nonnegative coefficients is positive at such a point.

Every step is uniform in $n$. **Theorem 5.4 is exactly Lemma M of Paper 94, extended from $n\ge5$ to $n\ge3$.**

**Scope** (F's wording is correct):
- The classification concerns $\Pi K=TK$ only, because Theorem A is proved for (FP).
- For $\Pi^2K=cK$ the results are exclusions only: $(\mathcal P_n)$ for $n\ge3$, $(\mathcal C_n)$, and the one-atom type.
- Lemma M does not classify the strictly convex solutions, and those without atoms are included in case (i). Conjecture (C3) stays open
  in that part, as does the case of infinitely many atoms.

**Verdict:** VALID.

## 7. Item 6: novelty and literature

**Weil's theorem.** Weil (Arch. Math. 22 (1971) 664–672) classified the *polytopes* $P$ with $\Pi^2P$ homothetic to $P$: they are the
linear images of products of segments and centrally symmetric polygons, in every dimension. In $\mathbb R^3$ these are the prisms. A
polytope solution is a zonotope, with a purely atomic generating measure with finitely many atoms and $\mu_\ell=\mu_d=0$.

**What is new here.** Lemma M with Theorem A treats in $\mathbb R^3$ all zonoids whose generating measure has finitely many atoms, with
arbitrary non-atomic parts $\mu_\ell,\mu_d$. For (FP) this is a genuine extension of Weil's theorem in $\mathbb R^3$ beyond polytopes.
For (P2) it gives only exclusions.

**Other work on fixed points.**
- Saroglou (Adv. Appl. Math. 2015): for 3D zonoids, $\Pi^2K\subseteq8|K|K$, with equality only for centrally symmetric cylinders. It
  introduces the term "Weil bodies".
- Saroglou–Zvavitch (J. Funct. Anal. 2017), Ivaki (2017–2018), and Ortega-Moreno (arXiv:2112.03729) and Ortega-Moreno–Schuster (Adv. Math.
  2021) for Minkowski valuations: these work near the ball, in the smooth or absolutely continuous regime, and are complementary.
- The 2026 three-dimensional Petty preprint cited in Paper 94 (CFLXX26) concerns the minimizers of $|\Pi K|/|K|^2$, not the set of all
  fixed points. Milman–Shabelman–Yehudayoff (2025) treat the intersection body operator.

**Search result.** My literature search (fixed points of $\Pi$, bodies homothetic to $\Pi^2K$, Weil bodies, zonoids with atoms or segment
summands, 2015–2026) found no classification of fixed points with atoms beyond polytopes. Paper 94 v3 states Lemma M as open. **As far as
I can tell, Theorem 5.4 and Corollary 5.5 are new.**

**Method.** Pólya-type certificates $\sum\lambda_rP_r=Q\ge0$ are classical (Pólya 1928, Handelman 1988, Stengle 1974; Paper 94 already
says so). Making them uniform in $N$ through $S_N$-equivariance plus locality is elementary and self-contained here; it is in the spirit
of stabilization arguments for symmetric families (for example flag-algebra computations, or finite generation of symmetric ideals).
As far as I can tell, its use for fixed points of $\Pi$ is new.

## 8. Verifier outputs (verbatim excerpts)

```
$ python3 hf_verify.py ../code_F/cert_P5_free_homog.json
N = 4 lines, masses var; residuals 26; multiplier terms 2701; Q: 2208 monomials, Q != 0: True, negative coefficients: 0, min 20, max 30720, by degree {8: 80, 9: 344, 10: 704, 11: 684, 12: 396}
(B) flint expansion equals own expansion: True; (C) identity at 6 random rational points (residuals evaluated as numbers): True
VERDICT: VERIFIED (independent) (0.4 s)
   [same for cert_P5_free, cert_P5_orbit ... cert_P9_orbit: VERIFIED (independent); full text in hf_verify_output.txt]

$ python3 hf_uniform.py 10
  [PASS] (i) locality: residuals of N lines with all index-N variables set to 0 = residuals of N-1 lines, N = 3..11
  [PASS] (ii) N = 11: max indices in a residual monomial = 4 (<= 4); with the own index: 4; residual types with 4-index monomials: ['D0']
  [PASS] (iii) S_9-equivariance (generators (12) and the 9-cycle): sigma(P_r) = P_sigma(r)
  [PASS] every residual is homogeneous for the Z^(2+N) grading, N = 2..8
  [PASS] kappa-forms with positive right sides, masses variables, N = 2..8
  [PASS] residuals = kappa*u - (closed forms of Paper 94 eq:kappaforms), masses variables, N = 2..8
  143 entries; ... max indices involved in an entry (residual + monomial): 3; |c| <= 1920
  coefficient signs per residual type: {'C': [-1, 1], 'At0': [-1, 1], 'At': [-1, 1], 'L0': [-1, 1], 'Lp': [-1], 'Le': [-1, 1], 'D0': [-1], 'D': [-1]}
  [PASS] N = 2 ... N = 10: Q^(N) != 0 and all coefficients >= 0
  [PASS] (b) max indices in (multiplier monomial) x (residual monomial) over the certificate, N = 10: 6 (<= 6 claimed)
  [PASS] Q^(7) >= 0 (87496 positive coefficients), and Q^(8)[M] >= Q^(7)[M] on all 87496 monomials supported on 1..7
  [PASS] N = 9: Q^(N) is S_N-invariant, and Q^(N) = Q^(7) + (N-7)(Q^(8) - Q^(7)) on every monomial (compressed to its index set); 305814 monomials
  [PASS] N = 10: Q^(N) is S_N-invariant, and Q^(N) = Q^(7) + (N-7)(Q^(8) - Q^(7)) on every monomial (compressed to its index set); 523813 monomials
ALL HOSTILE-F UNIFORM CHECKS PASS (58 s)

$ python3 hf_crosscheck.py 11 9
(A) N = 11: 68 residuals, 38156 terms; hostile-E derivation == mine: True      [and N = 2..10]
(B) N = 9: verify_F.py --dump == mine: True                                    [and N = 2..8]
CROSS-CHECKS PASS

$ python3 hf_remarks.py
N = 2 ... 10: lambda_D0 = -12 A0: True; lambda_Dl = -12 A_l - 24 alpha_l for all l: True; D0, D_l, Lp_l multipliers nonpositive: True
cert_P5_free.json: D_l multipliers nonpositive: True; D0 unused: True
REMARKS 5.5 CONFIRMED

$ python3 hf_homog.py
homog certificate: Q has 2208 monomials, coefficients 20..30720; multidegrees of Q: [(8, 2, (1, 1, 1, 1))]
every nonzero lambda_r P_r is homogeneous of the multidegree of Q: True
cert_P5_free.json = cert_P5_free_homog.json with masses 1 (multiplier by multiplier): True | masses-1 variables: 38
```
Full outputs: `code_hostile_F/hf_*_output.txt`. `hf_run_all.sh model` re-runs everything, in about 2 minutes.

## 9. Findings and fixes (all minor)

**m1. Index bound: text and code disagree.** §5.3 and Theorem 5.3 use "at most 6 indices", but `check_uniform.py` (b) only asserts
`maxidx <= 7` in its docstring and assertion, while it prints 6.
- Impact: none. Both 6 and 7 suffice, because $I(M_0)\subseteq\{1,\dots,7\}$ by symmetry.
- Fix: assert `<= 6` in `check_uniform.py`, or add to the proof "(a bound $\le7$ would suffice)". Optionally add that every entry of
  `cert_uniform.json` involves at most 3 indices.

**m2. Loose counts in Theorem 5.4's proof.** It says a monomial of a line residual "involves at most 5 indices together with its own",
and that "two monomials of one residual involve at most 9 indices together with its own". By Lemma 5.1(ii) the true values are 4 and 7.
- Impact: none. The reductions remain valid with the weaker bounds, given F's exact checks for $N\le9$.
- Fix: replace both reductions by the direct arguments, which need no finite check. Positivity of the κ's is Paper 94 eq:kappaforms,
  stated for every $N$; homogeneity is term by term, using the weights of the abbreviations listed in §3.

**m3. Equivariance checked at one $N$ only.** Lemma 5.1(iii) is confirmed exactly only for $N=4$ (`check_sysF.py`).
- Impact: none. The structural argument suffices.
- Fix: optional. My exact checks at $N=7$ and $N=9$ can be cited.

**m4. `verify_F.py` handles only $N\le9$.** Its variable names `t{l}{m}`, `nm[-1]` and the `len(nm)==3` tests restrict it to
single-digit indices. The status claim "exact verification for $n=3,\dots,10$" ($N\le9$) is consistent with this, and the all-$N$
argument does not need larger instances.
- Fix: note the limit in §9 of the file list. My verifier has no limit and ran $N=10$.

**m5. Wording of §6, item 3.** The three residual implementations coincide exactly, with the same sign convention, symbolically in
$\theta$ and masses.
- Fix: drop "(up to the sign convention)". Cite this audit's comparison: $N=2,\dots,11$ against hostile E, and $N=2,\dots,9$ against
  `verify_F.py`.

**m6. Dependency wording of Theorem 5.4.** "Modulo the matching system of E §1.2 for general $n$" should cite the proved statements,
Paper 94 v3 Lemma lem:PiPn and Proposition prop:Pnsystem, which are stated and proved for every $n$. Item 1 of this audit confirms that
no step uses the value of $n$.
- Fix: write "uses Paper 94, Lemma lem:PiPn and Proposition prop:Pnsystem (all $n$)" instead of "modulo …". In the ledger, the tags of
  F5 and F6 become [proved].

**m7. Wording of the model runs.** The status line lists $n=7,8,9,11,13,15,17$, but §6 says "for $n=7,\dots,17$".
- Fix: write "for seven values of $n$ between 7 and 17". This audit ran $n=8,10,12,16$ with new data; of these, $n=10$, 12 and 16 had
  not been run before.

No fatal, serious or moderate finding.

## 10. For the coordinator

1. **Paper 94.** With this audit, Lemma M and Corollary 5.5 can be stated as proved, provided the blind reconstruction F agrees (I have not
   read it). Case (iii) of Theorem A then disappears.
   - **Inputs:** Paper 94 v3 (Theorem A, prop:FPP2, lem:PiPn, prop:Pnsystem) and one 17 KB certificate, `cert_uniform.json`, with the
     two-point argument of §5.
   - **Suggested statement:** "every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has finitely many atoms is strictly
     convex or a linear image of a prism"; for $\Pi^2K=cK$, only the exclusions.
2. **Which certificates the paper should carry.** The uniform certificate suffices for every $n\ge3$; it also covers $(\mathcal P_3)$
   and $(\mathcal P_4)$ again. The per-$n$ certificates (`cert_P5…P9_orbit.json`) and the $(\mathcal P_5)$ explicit pair are redundant
   second evidence; keeping only the uniform one plus a stand-alone verifier would be simpler.
3. **Credits and ROLES.** The verifiers in the paper's code folder should handle $N\ge10$ (m4), or the paper should cite the all-$N$
   argument as the proof for $N\ge9$ and the direct instances as checks.
4. **Still open:** infinitely many atoms, Lemma S, and the strictly convex solutions in general. Lemma M does not touch these.

## 11. Files (`code_hostile_F/`, 92 KB in total; all my own)

| file | md5 | content |
|---|---|---|
| `hf_poly.py` | `e02d808c363ae6b29933d7daf3ebf499` | sparse integer polynomials (packed exponents) |
| `hf_system.py` | `df90e66ac0ff31033c68927b062ac9e5` | the $(\mathcal P_n)$ κ-system for any $N$, generic in the algebra |
| `hf_verify.py` | `bfc8071e4a8bd2f77f12d9090893743f` | stand-alone verifier: own expansion, python-flint re-expansion, rational point check |
| `hf_uniform.py` | `94abb5e99d487b40fb872481e967c115` | Lemma 5.1, grading, κ-forms, uniform certificate $N=2..10$, two-point check, affine prediction |
| `hf_crosscheck.py` | `b7c22bcbefefa96dc727b2499fdff8e7` | residuals vs. hostile E (symbolic, $N\le11$) and vs. `verify_F.py --dump` ($N\le9$) |
| `hf_controls.py` | `cda54cfe73abdbde6365e0e1300be0d8` | negative controls |
| `hf_homog.py` | `cbb1be2b3423f842ce994369155868a2` | facts about the $(\mathcal P_5)$ homogeneous certificate |
| `hf_remarks.py` | `d2a0597e26f11aa9b6d4c99b70dfdaef` | the exact facts of §5.5 |
| `hf_run_all.sh` | `47cbc6b9c0115bc6c0ba78e7ea2b8898` | re-runs everything (`model` also re-runs the exact discrete model) |
| `hf_verify_output.txt`, `hf_uniform_output.txt`, `hf_crosscheck_output.txt`, `hf_controls_output.txt`, `hf_homog_output.txt`, `hf_remarks_output.txt`, `hf_model_runs_output.txt` | `645b74b8…`, `a8e24b54…`, `1eb86d8f…`, `ce54dad8…`, `44cada55…`, `3d842569…`, `c52be836…` | outputs of the final run |

Requirements: Python 3 (3.12 used) and python-flint (0.9.0 used) for the second expansion. The exact model needs only the standard
library.
