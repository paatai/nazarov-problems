# Hostile audit E — fifth pass (type $(\mathcal P_4)$; $n=5$ slices), target `projection-body-fixed-points` (N108)

Curated by Paata Ivanisvili

**Status: FINAL (08:50 UTC).**

**Date:** 2026-12-10 (started 08:26 UTC). **Role:** hostile auditor (`targets/ROLES.md`): try to break every claim of
`constructor_E.md`. **No git write was run**; I edited only this file and `code_hostile_E/`. `blind_reconstruction_E.md` and
`code_blind_E/` did not exist when I started; they appeared during the audit and **were not opened** (every search of mine was
restricted to named files). No third-party source is saved in the repository.

**Files audited (md5 at the start; all unchanged at the end, re-checked 08:49 UTC):**

| file | md5 |
|---|---|
| `constructor_E.md` (316 lines) | `3cafa066c8850cffbb364732030b1316` |
| `code_E/cert_P4.json` | `816ea36ba6e4049adf6d74fab1de23a0` |
| `code_E/cert_P4_slice.json` | `b334b73f0f2909c7cb625fee0988ad5e` |
| `code_E/cert_P5_slice_u1.json` | `d8e452d7f99f33813976aec988718025` |
| `code_E/cert_P5_slice_u1o2.json` | `eeae6c9176b48b63e22c0be696fd7f1e` |
| `code_E/cert_P5_slice_u1o4.json` | `24d54d85f8cc43862a257e659286e3e3` |
| `code_E/cert_P5_slice_u1o10.json` | `aa4635e2cd9facd5462b4ad9be480f15` |
| `code_E/cert_P5_slice_u4o3.json` | `173f49863f20fa35187cf7ee7a791005` |
| `code_E/verify_cert.py` / `verify_all.py` | `fac6e9776a23b5534dd44e08e7beb752` / `49a0c2703120eae4dfaa1af0e449d64d` |
| `code_E/sysn.py` / `check_sys.py` | `14e418b00cb4c850e7df624bb589e426` / `b201faeac802e127541d0bfae50bb919` |
| `AUDIT.md` (start and end) | `3eb659afd07dea11d7ad5d5cf35ffdc9` |
| `NOTE.md` | `163ddcea34070e93d1319a4f8d8d30a4` |
| `constructor_C.md` / `constructor_D.md` | `855d1daf4553dc80b6e9960a83374937` / `38955da893dcdf8c2c106d4345573aaa` |
| `audit_hostile_CD.md` / `blind_reconstruction_CD.md` | `0a63b46f12dd1e9854a6086a396ebdaf` / `0e943c15ca90f6315f8b4c61250be186` |
| `code_D/pn_system.py` | `420c90690cb4bda72c7573ebb81ec551` |
| `paper/projection-body-fixed-points/main.tex` (Paper 94 v2) | `bc6f42de47097d7a4aa83b31e541c8c9` |

---

## 0. Overall verdict

**VALID WITH MINOR FIXES. No fatal, serious or moderate error.**

- **Theorem 3.1** (no body of type $(\mathcal P_4)$ satisfies $\Pi^2K=cK$) **is correct.** Both of its ingredients were checked independently:
  1. **The 20 equations are necessary consequences of $\Pi^2K=cK$.**
     - I re-derived them by hand (§3).
     - My own residual polynomials coincide exactly with E's verifier, with D's builder and with the system transcribed from the blind CD text (R5) (§2.2).
     - Every pre-matching identity holds exactly in an explicit discrete model of $(\mathcal P_n)$ bodies, $n=3,\dots,6$ (§5).
  2. **The certificate `cert_P4.json` is valid.** My own verifier, which uses my own residuals and imports nothing from `code_E/` or `code_D/`, expands $\sum_r\lambda_rP_r$ exactly in two independent ways. Both expansions give the same $Q$, with 2229 monomials and all coefficients positive integers, and a third check confirms the identity at 25 random rational points (§2.1).
- **Corollary 3.2** is correct for $\Pi K=TK$. The paragraph on $\Pi^2K=cK$ alone is correctly stated as a list of exclusions, not a classification (§7).
- **Lemmas 1.1, 1.2, 5.0, 5.1** are correct (§3, §6). In particular the normal form $\theta\equiv1$ and the Klein normal form for $n=5$ were checked symbolically.
- **Proposition 5.2:** I verified all five $n=5$ slice certificates independently (§2.1). They are correctly labelled as slice results and necessary-condition tests, not as an exclusion of $(\mathcal P_5)$.
- **Novelty:** new as far as we can tell (§8).
- **Fixes:** all minor, wording or labelling only (§9).

## 1. Per-claim verdicts

| # | claim of `constructor_E.md` | verdict | severity | fix |
|---|---|---|---|---|
| 1 | §1.1 setting and normalization: unique up to $GL(3)$; configuration-preserving maps $\mathrm{diag}(\alpha,\alpha,t)$; two genuine mass parameters | **VALID** | — | — |
| 2 | §1.1 table: all unknowns strictly positive ($d_0\ge\lvert Z\vert E_3\rvert$, $e_l\ge\lvert Z\vert p_l^\perp\rvert$ via $\lvert D_m\vert p_l^\perp\rvert=\theta_{lm}a_m$; $\kappa>0$) | **VALID WITH FIXES** | minor | "all $6n-2$ unknowns" should read "all $7n-3$ unknowns of the $\kappa$-form (and $c$)" (F8) |
| 3 | §1.2 structure of $\Pi K$ (bookkeeping of every pair in $\mu\wedge\mu$; $G_0,G_l$ non-atomic; $\Pi K$ again of type $(\mathcal P_4)$) | **VALID** | — | — |
| 4 | §1.2 the 20 equations $(\mathrm C_l),(\mathrm{At}_0),(\mathrm{At}_l),(\mathrm L^0_l),(\mathrm L^p_l),(\mathrm L^e_l),(\mathrm D_0),(\mathrm D_l)$ as necessary consequences | **VALID** | — | — |
| 5 | §1.2 "reading these at the coordinate directions" | **VALID WITH FIXES** | minor | the reading directions $e_3,p_l,Jp_l$ are not all coordinate directions for $n\ge4$; reword and add the reconciliation with blind CD (F1, §4) |
| 6 | Lemma 1.1 (a) counts, (b) equivalence with D's form, (c) $\kappa$-forms with positive right sides | **VALID** | — | — |
| 7 | Lemma 1.2 (rescaling to $\theta\equiv1$), explicit $\rho$, geometric meaning, D's slice $\leftrightarrow$ irrational $S_l$ | **VALID** | — | — |
| 8 | §1.3 symmetries ($S_3$; bigrading and the bidegrees of all 20 residuals) | **VALID** | — | — |
| 9 | §2.2 slice certificate `cert_P4_slice.json` | **VALID** | minor | LP infeasibility statements (§2.2, §5.3) are floating-point solver outcomes: tag [numerical] (F3) |
| 10 | Theorem 2.1 (identity; $Q$: 2229 monomials, coefficients 64–420864, degrees 3–6, $S_3$-invariant, bidegree $(4,2)$, vanishes on prisms, $Q_3$ formula, $a_l^2\kappa_l^2$, $a_0^2\kappa_0^2$) | **VALID** | — | optional precision (F4) |
| 11 | §2.3 / §4: weaker positivity already gives $Q>0$ | **VALID** | — | — |
| 12 | **Theorem 3.1** | **VALID** | — | — |
| 13 | **Corollary 3.2** ($\Pi K=TK$, at most four atoms) and the paragraph on $\Pi^2K=cK$ alone | **VALID** | — | — |
| 14 | Lemma 5.0 (general rescaling), Lemma 5.1 (Klein normal form, Ptolemy, $V_4$, $u\le\sqrt2$) | **VALID** | — | — |
| 15 | §5.1: the slice "all masses 1" covers all mass vectors with $S_1=\dots=S_4$, $s_q$ arbitrary | **VALID** | — | — |
| 16 | Proposition 5.2 (five slices) | **VALID WITH FIXES** | minor | "cross-ratio $\in\{\dots\}$ (angular labelling)": the value depends on the starting line ($x\leftrightarrow1-x$); say "for a suitable angular labelling" (F2) |
| 17 | §5.3, §6, §7 statements tagged [numerical], [failed], [open] | **VALID** (as labelled) | — | update "not yet audited" once accepted (F6) |
| 18 | Novelty (implicit) | new as far as we can tell | — | — |

## 2. Independent certificate check

### 2.1 My verifier and its output
`code_hostile_E/hv_cert.py`, written from scratch:
- **Residuals.** It builds the residuals from my own derivation (§3), using the quantities $A_0$, $A_l$, $\lvert K\vert E_3\rvert$, $S_l=\lvert K\vert p_l^\perp\rvert$, the supports of $G_0$ and $G_l$, and the area rule for planar zonoids. It implements its own sparse integer polynomials (exponent tuple $\to$ integer).
- **Inputs.** It reads only the certificate file.
- **Variable check.** It asserts that the variables of the file are exactly the positive unknowns and masses. On a slice, the masses are set to 1 and nothing else may be missing.
- **(A)** own expansion of $\sum_r\lambda_rP_r$ and a sign check of every coefficient of $Q$.
- **(B)** a second expansion, with the residuals rebuilt from scratch in a library implementation of sparse integer polynomials.
- **(C)** the identity evaluated at 25 random rational points, with the residuals evaluated directly from the geometric formulas, so no polynomial product is involved.

Output on the main certificate (`code_hostile_E/hv_cert_P4_output.txt`):
```
N = 3 lines on E3; theta = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]; variables (29): k0 k1 k2 k3 a0 d0 x1 x2 x3 y1 y2 y3 z3 a1 a2 a3 w1 w2 w3 v1 v2 v3 e1 e2 e3 sq s1 s2 s3
names fixed to 1 (masses on a slice): [] ; unexpected names: []
(A) own sparse arithmetic: multiplier terms 2463; Q has 2229 monomials; negative coefficients: 0; min 64, max 420864; by total degree {3: 9, 4: 303, 5: 1014, 6: 903}
(B) second expansion (library sparse integer polynomials, residuals rebuilt there) equals (A): True
(C) sum lambda_r(pt) P_r(pt) == Q(pt) at 25 random rational points (residuals evaluated directly): True
VERDICT: CERTIFICATE VERIFIED (independent)
```
The slice certificates (`hv_cert_slices_output.txt`) all give (B) True, (C) True and **VERIFIED**:

| file | $N$, $\Theta$ | multiplier terms | $Q$ monomials | negative | degrees of $Q$ |
|---|---|---|---|---|---|
| `cert_P4_slice.json` | 3, $\theta\equiv1$, masses 1 | 1731 | 2829 | 0 | 1–4 |
| `cert_P5_slice_u1.json` | 4, $(3,5,4)$ | 2295 | 4350 | 0 | 1–4 |
| `cert_P5_slice_u1o2.json` | 4, $(5,13,12)$ | 2227 | 3608 | 0 | 1–4 |
| `cert_P5_slice_u1o4.json` | 4, $(9,41,40)$ | 2244 | 976 | 0 | 1–4 |
| `cert_P5_slice_u1o10.json` | 4, $(21,221,220)$ | 1982 | 914 | 0 | 1–4 |
| `cert_P5_slice_u4o3.json` | 4, $(40,58,42)$ | 2335 | 3197 | 0 | 1–4 |

All numbers agree with E's table in §5.2. E's per-equation counts for `cert_P4.json` are exact (`cert_stats_output.txt`): 140 terms for each $\mathrm C_l$, 26 for $\mathrm{At}_0$, 17 for each $\mathrm{At}_l$, 269/166/214 for $\mathrm L^0_l/\mathrm L^p_l/\mathrm L^e_l$, 7 for $\mathrm D_0$ and 4 for each $\mathrm D_l$. That gives 2463 terms in total, with maximum $\lvert\text{coefficient}\rvert=46656$ and a file size of 167 kB. Every data file is below 300 kB.

### 2.2 My residuals are the system of E, D and the blind CD
- `residual_compare.py` compares my residuals with E's verifier (its `--dump` mode, run from a copy in `/tmp`) and with D's `pn_system.py` (also run from a copy).
  - Cases: $N=3$ with $\theta\equiv1$ and with a random integer $\theta$; $N=4$ with $\Theta(u{=}1)$ and with a random integer $\Theta$.
  - Result: **identical up to sign for every residual** (`ALL IDENTICAL UP TO SIGN`). E's verifier uses the same signs as mine. D's builder writes $(\mathrm{At})$ and $(\mathrm D)$ as right side minus left side, so those residuals have the opposite sign.
- `blind_cd_dictionary.py` transcribes by hand the seven families of `blind_reconstruction_CD.md` §5.4, in the blind CD's own notation. Under the dictionary of §4, they coincide with my residuals **exactly, with the same sign**, for $N=3$ (both $\theta\equiv1$ and symbolic $\theta$) and for $N=4$ (`BLIND CD R5 == E SYSTEM`).

### 2.3 Properties of $Q$ (`q_props.py`)
- $Q$ is bihomogeneous of the single bidegree $(4,2)$.
- Every residual is bihomogeneous, with the bidegrees E states (At$_0$, D$_0$: (2,2); At$_l$, D$_l$: (3,1); C$_l$: (2,1); L$^0$, L$^e$: (1,1); L$^p$: (2,0)).
- $Q$ is invariant under all permutations of the line indices.
- The lowest degree is 3, and $Q_3$ equals E's printed formula.
- $Q$ contains the monomials $288\,a_l^2\kappa_l^2$ ($l=1,2,3$) and $480\,a_0^2\kappa_0^2$. These are the only monomials of $Q$ in $\{a_l,\kappa_l\}$ or $\{a_0,\kappa_0\}$ alone. So the "weaker positivity" claim of §2.3/§4 holds: if all variables are $\ge0$ and $a_l\kappa_l>0$ for one $l$ (or $a_0\kappa_0>0$), then $Q>0$.
- All 29 variables occur in $Q$, and 137 of its monomials contain no mass.
- On prisms (10 random rational points; $\kappa_l$ from $c=16s_qA_0$) all residuals vanish and $Q=0$. Every monomial of $Q$ contains a variable that vanishes on prisms.

### 2.4 Controls, and a robustness observation
- Negative controls:
  - Changing one coefficient by $+1$, for each of the 20 multipliers in turn: rejected every time.
  - Dropping one multiplier, for each of the 20 in turn: rejected every time.
- Mutations of the system (perturbing one residual as a plausible slip would):
  - Detected: $16s_q^2\zeta_0\to17s_q^2\zeta_0$ in $\mathrm D_0$; dropping $4v_1y_1$ in $\mathrm L^0_1$; dropping $d_0$ in $\mathrm L^p_1$; $e_1\to2e_1$ in $\mathrm L^e_1$; adding $a_1\kappa_1$ in $\mathrm C_1$.
  - **Not detected:** $16\to15$ in $\mathrm D_0$; dropping $16s_2^2e_2$ in $\mathrm D_1$; $4A_0A_1\to3A_0A_1$ (its $a_0a_1$ part) in $\mathrm{At}_1$.
- Explanation (`cert_stats_output.txt`): **in all seven certificates every multiplier of a $(\mathrm D)$ equation has only nonpositive coefficients.**
  - The certificate therefore uses the diffuse equations only through the inequalities $P_{\mathrm D}\ge0$, i.e. $h_{W'}(e_3)\le c\,h_Z(e_3)$ and $h_{W'}(Jp_l)\le c\,h_Z(Jp_l)$.
  - So it is robust against undercounting $h_{W'}$, but not against overcounting it.
  - For $\mathrm{At}_1$, the 11 negative monomials of $\lambda_{\mathrm{At}_1}a_0a_1$ are all absorbed by positive monomials of $Q$.
- This is **not a defect**. It means a mutation test alone cannot certify every term of the residuals, which is why §2.2 compares the residuals directly and §5 checks their geometric content exactly. As a by-product, the exclusion holds even with the $(\mathrm D)$ equations weakened to these inequalities (optional remark, F5).

### 2.5 E's own scripts, rerun from copies in `/tmp`
| script | result |
|---|---|
| `verify_all.py` | all seven `VERIFIED`, `ALL VERIFIED` (1.1 s) |
| `check_sys.py` | `ALL CHECKS PASS` (agreement with D for $N=2,3,4$; rescaling; prisms; $\kappa$-forms with 5/10/8 terms) |
| `crosscheck_verifier.py`, `crosscheck_n5.py` | `ALL IDENTICAL` |
| `check_rescale_general.py` | `True` |
| `q_info.py cert_P4.json` | 2229 terms, bidegree $\{(4,2)\}$, $Q_3$ as printed, $S_3$-invariant |

## 3. Re-derivation of the system (claims 1–8)

**3.1 Normalization.**
- $\Pi(SK)=\lvert\det S\rvert S^{-T}\Pi K$ and $\Pi$ is 2-homogeneous in $\mathbb R^3$, so $\Pi^2(SK)=\lvert\det S\rvert\,S\,\Pi^2K$. A fixed point therefore maps to a fixed point, with $c\mapsto\lvert\det S\rvert c$.
- A map that preserves the configuration must fix the line $\mathbb Re_3$, since $e_3$ is the only atom off $E_3$, and it must fix three lines of $E_3$, so it is scalar on $E_3$. Hence it is $\mathrm{diag}(\alpha,\alpha,t)$.
- This rescales $s_l\mapsto\lvert\alpha\rvert s_l$ and $s_q\mapsto\lvert t\rvert s_q$. Of the four masses, two can be normalized and two genuine parameters remain.
- Three distinct lines of $E_3$ can be mapped to any other three, since $PGL(2)$ is sharply 3-transitive.

**3.2 Structure of $\Pi K$.** For each pair type in $\mu\wedge\mu$ (Paper 94, Lemma 2.6 rules (a)–(c) and Lemma 4.2):

| pair | result |
|---|---|
| $s_l$, $s_m$ | atom $4\theta_{lm}s_ls_m$ at $e_3$ |
| $s_q$, $s_l$ | atom $4s_qs_l$ at $Jp_l$ |
| $s_l$, $C_0$ | atom $4s_lx_l$ at $e_3$ |
| $C_0$, $C_0$ | atom $a_0$ at $e_3$ |
| $s_l$, $D_l$ | atom $4s_lv_l$ at $Jp_l$ |
| $s_q$, $D_l$ | atom $4s_qw_l$ at $Jp_l$ |
| $D_l$, $D_l$ | atom $a_l$ at $Jp_l$ |
| $s_q$, $\mu_d+\lambda_{C_0}$ | $G_0=4s_qJ((Z+C_0)\vert E_3)$ on $E_3$ |
| $s_l$, $\mu_d+\sum_{m\ne l}\lambda_{D_m}$ | $G_l=4s_lR_{p_l}N_l$ on $p_l^\perp$ |
| $Z\times Z$, $Z\times C_0$, $Z\times D_l$, $C_0\times D_l$, $D_l\times D_m$ ($l\ne m$) | $W$ |

Why the parts have the stated character:
- **$G_0$ is non-atomic.** The image of $\mu_d$ under projection to $E_3$ has no atoms, because an atom would need $\mu_d$ to charge a great circle through $e_3$.
- **$G_l$ is non-atomic.** Projection to $p_l^\perp$ maps the circle $m_m$ bijectively onto the great circle in $p_l^\perp$ ($\langle p_m,Jp_l\rangle\ne0$), and $\mu_d$ charges no circle through $p_l$.
- **$W$ charges no great circle.** This follows by Fubini for diffuse$\times$anything; for $C_0\times D_l$, a circle is charged only through single points of the non-atomic line measures.

The atoms of $\Pi K$ are exactly $e_3$ and $Jp_l$, since the only circles of $K$ through two atoms are $E_3$ and $m_l$. Hence $\Pi K$ is a near-pencil with the same incidences, and $\Pi^2K$ has atoms at $e_3$ and $p_l$ and line parts on $E_3$ and $m_l$. The mixed products in $\Pi M$, $M=W+G_0+\sum G_l$, charge no great circle:
- $G_0\times G_l$: the circle condition forces $g=\pm Jp_l$, a single point.
- $G_l\times G_m$: it forces $g=\pm e_3$.

So the only atomic products are $G_0\wedge G_0$ (at $e_3$) and $G_l\wedge G_l$ (at $p_l$), as E states. Uniqueness of the generating measure gives the matching of atoms, line parts and diffuse parts.

**3.3 Positivity.**
- **$d_0$ and $e_l$.** Mixed areas are nonnegative, so $d_0=\lvert(Z+C_0)\vert E_3\rvert-\lvert C_0\rvert\ge\lvert Z\vert E_3\rvert>0$. Likewise $e_l=\lvert N_l\rvert-\sum_{m\ne l}\lvert D_m\vert p_l^\perp\rvert\ge\lvert Z\vert p_l^\perp\rvert>0$, where $\lvert D_m\vert p_l^\perp\rvert=\theta_{lm}a_m$ because projecting $m_m$ to $p_l^\perp$ scales the $p_m$-direction by $\theta_{lm}$ and fixes $e_3$. Both facts are checked in the model (§5).
- **$\kappa$, algebraically.** Lemma 1.1(c) checks out: each line equation reads $\kappa\cdot u=P$ with $P$ free of $\kappa$ and with positive coefficients. $P$ has 5, 10 and 8 terms for $\mathrm L^0$, $\mathrm L^p$, $\mathrm L^e$ and contains $e_l$, $d_0$, $e_l$ respectively. This holds both for $\theta\equiv1$ and for symbolic $\theta$ (`lemma_checks.py`).
- **$\kappa$, geometrically (independent second argument).**
  - Step 1, matching. The line matching gives $(W+G_0)\vert E_3=\sigma_0JC_0$.
  - Step 2, the $JC_0$ summands. In $(W+G_0)\vert E_3$, the pairs ($Z$ or $D_l$)$\times C_0$ contribute $4(z_3+\sum v_l)JC_0$, and $G_0$ contains $4s_qJC_0$. Together this is $4H_0\,JC_0$.
  - Step 3, a nonzero remainder. $\Pi Z\vert E_3\ne\{0\}$ is a further summand.
  - Conclusion. By Minkowski cancellation, $\kappa_0JC_0=(\sigma_0-4H_0)JC_0$ is a nonzero summand, so $\kappa_0>0$. The same argument on $m_l$ gives $\kappa_l>0$, with $H_l=h_K(Jp_l)$.

**3.4 The readings.**
- **$(\mathrm{At}_0)$ and $(\mathrm{At}_l)$** are the areas of the faces $G_0+\sum A_lI_{Jp_l}$ and $G_l+A_0I_{e_3}+A_lI_{Jp_l}$ (area rule). They use:
  - $h_{G_0}(p_l)=4s_q(y_l+x_l)$;
  - $h_{G_l}(Jp_l)=4s_l\eta_l$ and $h_{G_l}(e_3)=4s_l\xi_l$;
  - $\lvert G_0\rvert=16s_q^2\zeta_0$ and $\lvert G_l\rvert=16s_l^2\zeta_l$.
- **$(\mathrm L^0_l)$** reads the $E_3$-line identity at $p_l$, using $h_{JC_0}(p_l)=x_l$. The unknown $h_W(p_l)$ is eliminated through $S_l=h_{\Pi K}(p_l)$.
- **$(\mathrm L^p_l)$ and $(\mathrm L^e_l)$** read the $m_l$-line identity at $e_3$ and at $p_l$; they give $\sigma_lw_l$ and $\sigma_lv_l$. (E names them after the unknown, not after the reading direction; this is harmless and E states the reading direction explicitly.)
- **$(\mathrm D_0)$** is $h_{W'}(e_3)=\lvert M\vert E_3\rvert-\lvert G_0\rvert$, with $M\vert E_3=\sigma_0JC_0+\sum4s_m\eta_mI_{Jp_m}$.
- **$(\mathrm D_l)$** is $h_{W'}(Jp_l)=\lvert M\vert m_l\rvert-\sum_{m\ne l}\theta_{lm}\lvert G_m\rvert$, with $M\vert m_l=\sigma_lR^{-1}D_l+\gamma_lI_{p_l}+\delta_lI_{e_3}$.
- **The substitution step.** Both $(\mathrm D)$ equations substitute the line identities into the area. This is exact algebra once the line identities hold, and it is legitimate because those identities are themselves matching conditions.
- **Conclusion.** All 20 equations are necessary consequences of $\Pi^2K=cK$. Sufficiency is neither claimed nor needed.
- **Counting** (Lemma 1.1(a)). D's form has $5n-3=17$ equations in $6n-2=22$ unknowns including $c$. The $\kappa$-form has $6n-4=20$ equations in $7n-3=25$ unknowns, plus 4 masses. The equivalence (b) holds with $c:=4A_0\sigma_0=4A_l\sigma_l$ (by $\mathrm C_l$).

## 4. Reconciliation with the non-coordinate quantities of the blind CD (R5)

The blind CD found that for $n\ge4$ two kinds of non-coordinate quantity enter: support values at the poles $n_i=e_3\times p_i$, and areas of projections onto the oblique planes $p_i^\perp$. In E's system they appear as follows (the dictionary used in §2.2):

| blind CD R5 | E | meaning |
|---|---|---|
| $s_0$, $s_i$, $\delta_{il}$, $n_i=e_3\times p_i$ | $s_q$, $s_l$, $\theta_{lm}$, $Jp_l$ | masses, $\lvert p_l\times p_m\rvert$, poles = atoms of $\Pi K$ |
| $g_i=h_{C_0}(n_i)$, $y_i=h_Z(n_i)$ | $x_l$, $y_l$ (**unknowns**) | **support values at the poles** |
| $b_i,t_i,r_i$ | $a_l,v_l,w_l$ | $\lvert D_l\rvert$, $h_{D_l}(e_3)$, $h_{D_l}(p_l)$ |
| $\zeta_0=\lvert Z\vert E_3+C_0\rvert$ | $a_0+d_0$ | coordinate area |
| $\mu_i=\lvert M_i\rvert$, $M_i=(Z+\sum_{l\ne i}D_l)\vert p_i^\perp$ | $\zeta_l=\sum_{m\ne l}\theta_{lm}a_m+e_l$ | **area of an oblique projection** |
| $h_{M_i}(e_3)$, $h_{M_i}(n_i)$ | $\eta_l$, $\xi_l$ (derived) | supports of the oblique projection |

- **Support values at the poles.** E keeps these as the unknowns $x_l$ and $y_l$.
- **Areas of oblique projections.** These enter only through $\zeta_l$. The part of $\mu_i$ that comes from the planar summands alone, $\sum_{m\ne l}\lvert D_m\vert p_l^\perp\rvert=\sum\theta_{lm}a_m$, is explicit. Everything that is not determined by finitely many support values goes into the single unknown $e_l\ge\lvert Z\vert p_l^\perp\rvert>0$: this is the area of $Z\vert p_l^\perp$ plus all mixed areas of the oblique projections $D_m\vert p_l^\perp$.
- **The normal form.** In E's normal form $\theta\equiv1$ these quantities become affine invariants, for example $X_l=h_{C_0}(Jf_l)$ with $f_l=\rho_lp_l$ (Lemma 1.2).
- **Conclusion.** The two systems are **identical**, as the computational check of §2.2 shows. E's phrase "coordinate directions" (§1.2) is only a misnomer (fix F1). For $n=4$ with $p_1=e_1$, $p_2=e_2$, the pole $Jp_3$ is oblique, and every $\mu_i$ involves an oblique projection of some $D_m$, exactly as the blind CD says.

## 5. Exact discrete model of $(\mathcal P_n)$ bodies (`model_Pn.py`, output `model_Pn_output.txt`)

**Construction.**
- $K=Z+C_0+\sum D_l+s_qI_{e_3}+\sum s_lI_{p_l}$, where:
  - $Z$ is a zonotope with generic integer generators;
  - $C_0$ and $D_l$ are zonogons in $E_3$ and in $m_l$;
  - the $p_l$ are rational unit vectors (Pythagorean).
- All generators are integer vectors, so $\Pi K$ (generators $4g\times h$) and $\Pi^2K$ (generators $4G\times H$) are computed **exactly**.

**Method.**
- The generators are grouped by **origin**, i.e. by the parts predicted by the structure lemma.
- My formulas (`hv_cert.geometry`, evaluated at the model's data) are compared with direct computations.
- The classification is then checked **by direction**.

**Checks in every run** (all exact equalities):
- **Positivity facts:** $\lvert D_m\vert p_l^\perp\rvert=\theta_{lm}a_m$; $e_l\ge\lvert Z\vert p_l^\perp\rvert>0$; $d_0\ge\lvert Z\vert E_3\rvert>0$; $H_0=h_K(e_3)$; $H_l=h_K(Jp_l)$.
- **Formula checks:**
  - the formulas for $\lvert K\vert E_3\rvert$ and $S_l=\lvert K\vert p_l^\perp\rvert$;
  - $A_0$ and $A_l$;
  - $\lvert G_0\rvert=16s_q^2\zeta_0$ and $\lvert G_l\rvert=16s_l^2\zeta_l$;
  - $G_0=4s_qJ((Z+C_0)\vert E_3)$ and $G_l=4s_lR_{p_l}N_l$ (support values at random directions);
  - all supports of $G_0$, $G_l$ used in §3.4;
  - $h_W(e_3)$ and $h_W(p_l)$ through E's elimination.
- **Classification of $\Pi K$:** for every generator, the class by origin equals the class by direction, and no generator of $W$ lies in a rich plane.
- **$\Pi^2K$:**
  - the atoms at $e_3$ and $p_l$ (by origin and by direction over all generators) equal the right sides of $(\mathrm{At}_0)$, $(\mathrm{At}_l)$;
  - $h_{G_0'}(Jp_l)=4A_0h_{(W+G_0)\vert E_3}(p_l)$, $h_{G_l'}(p_l)$ and $h_{G_l'}(e_3)$, i.e. the line readings before matching;
  - $G_0'=4A_0J((W+G_0)\vert E_3)$ as bodies;
  - $h_{W'}(e_3)=\lvert(W+G_0)\vert E_3\rvert+(\text{rest of }\mathrm D_0)$ and $h_{W'}(Jp_l)=\lvert(W+\sum_{m\ne l}G_m)\vert m_l\rvert+(\text{rest of }\mathrm D_l)$, the diffuse readings before matching, with the planar areas computed directly.

| $n$ | seed, $(n_Z,n_C,n_D)$ | exact checks | failures | $\Pi^2K$ generators | diffuse generators in a rich plane |
|---|---|---|---|---|---|
| 4 | 1, (5,4,3) | 91 | 0 | 26 220 | 1644, all from pairs sharing a piece |
| 4 | 2, (8,6,5) | 91 | 0 | 137 868 | 6531, all sharing a piece |
| 4 | 3, (7,5,4) | 91 | 0 | 70 560 | 3722, all sharing a piece |
| 4 | 4, (10,3,2) | 91 | 0 | 31 728 | 1434, all sharing a piece |
| 5 | 1, (5,4,3) | 122 | 0 | 52 092 | 3132, all sharing a piece |
| 5 | 2, (6,4,3) | 122 | 0 | 60 867 | 3456, all sharing a piece |
| 3 | 1, (5,4,3) | 64 | 0 | 11 433 | 732, all sharing a piece |
| 6 | 1, (4,3,2) | 157 | 0 | 31 425 | 2025, all sharing a piece |

The only generators that leave their predicted part come from pairs of $\Pi K$-generators that share a continuous piece of $K$. This is the diagonal, which is null for non-atomic measures, so it is exactly what the continuum lemma predicts.

## 6. Lemma 1.2, Lemma 5.0, Lemma 5.1 and the $n=5$ slices (`lemma_checks.py`, output `lemma_checks_output.txt`)

**Lemma 1.2 and Lemma 5.0** (computer algebra, my residuals).
- Lemma 1.2: with $\theta_{lm}=1/(\rho_l\rho_m)$ and E's substitution, every residual equals a $\rho$-monomial times the $\theta\equiv1$ residual. The factors are $\rho_l$ for $\mathrm{At}_l$, $1/\rho_l$ for $\mathrm L^0_l,\mathrm L^e_l,\mathrm D_l$, and $1$ otherwise.
- Lemma 5.0: the same holds for $N=4$ with symbolic $\Theta$.
- The choice $\rho_1^2=\theta_{23}/(\theta_{12}\theta_{13})$, with the other two by cyclic permutation, gives $\theta_{lm}\rho_l\rho_m=1$.
- D's slice corresponds to $\rho=(\sqrt3/2,\,2/\sqrt3,\,5/(2\sqrt3))$; I checked this by hand.

**Lemma 5.1** (the Klein normal form).
- **Existence of $\rho$.** The invariants are the ratios of the products $\theta_{12}\theta_{34}$, $\theta_{13}\theta_{24}$, $\theta_{14}\theta_{23}$. The map $r\mapsto(r_l+r_m)$ has rank 4 (the incidence matrix of $K_4$, which is not bipartite), and its image is cut out by the two equalities E states.
- **Ptolemy and the parametrization:**
  - $B^2=A^2+C^2$;
  - $A/B=1-2/(u^2+2u+2)$ is strictly increasing from 0 to 1;
  - Ptolemy for sorted line angles holds to $4.4\cdot10^{-16}$ in $10^4$ random samples;
  - a cyclic relabelling swaps $\theta_{12}\theta_{34}$ and $\theta_{14}\theta_{23}$, so $u\le\sqrt2$ suffices ($A\le C\iff u\le\sqrt2$).
- **$V_4$-equivariance.** Each of $(12)(34)$, $(13)(24)$, $(14)(23)$ maps every residual $P_r$ of the $\Theta(u)$-system (symbolic $u$) onto $P_{g(r)}$.
- **Slice data.** The integer matrices $q^2\Theta(u)$ are $(21,221,220)$, $(9,41,40)$, $(5,13,12)$, $(3,5,4)$, $(40,58,42)$, with cross-ratios $441/48841$, $81/1681$, $25/169$, $9/25$, $400/841$, as in E.

**Slice coverage** (§5.1). The maps $\mathrm{diag}(\alpha,\alpha,t)$ normalize all $S_l$ simultaneously, and $s_q$ independently. A constant rescaling $\rho$ (from $\Theta$ to $q^2\Theta$) multiplies all $S_l$ by one factor. So "all masses 1" covers exactly $S_1=\dots=S_4$ with $s_q$ arbitrary, as E says. Since $\rho$ is unique up to one global factor, the condition is well defined.

**Labelling.** E labels these results correctly as **slices** and necessary-condition tests ("not an exclusion of $(\mathcal P_5)$"), and the extrapolation is tagged [numerical]. The cross-ratio $\theta_{12}\theta_{34}/(\theta_{13}\theta_{24})$ depends on which line is labelled 1: a cyclic shift replaces $x$ by $1-x$, by Ptolemy. So Proposition 5.2 should say "for a suitable angular labelling" (F2).

## 7. Corollary 3.2 and scope (claim 13)

- **Theorem A as quoted.** Paper 94, Theorem A (`main.tex`, `thmA`): if $\Pi K=TK$ and $\mu$ has finitely many atoms, then $K$ is (i) strictly convex, (ii) a linear image of a prism, or (iii) of type $(\mathcal P_n)$ with $n\ge3$, $\mu_d\ne0$, and $\mu_\ell$ charging exactly the $n$ circles. E quotes this exactly. The cases $(\mathcal C_n)$ and the one-atom case are already excluded inside Theorem A, via Corollary `cor:Cn` and Theorem B.
- **Case (iii) is E's type.** It provides nonzero line parts on all four circles and $\mu_d\ne0$, i.e. exactly E's §1.1 type.
  - $(\mathcal P_3)$ is excluded by D's Theorem 5.1 (verified by the hostile audit CD; `AUDIT.md`).
  - $(\mathcal P_4)$ is excluded by Theorem 3.1, through Paper 94 Proposition 3.1 ((FP) $\Rightarrow$ (P2)).
- **"At most four atoms".** Case (iii) then has $n\in\{3,4\}$, and both are excluded. Hence $K$ is strictly convex or a linear image of a prism. **VALID.**
- **Finitely many atoms.** In general, $(\mathcal P_n)$ with $n\ge5$ remains. **VALID.**
- **$\Pi^2K=cK$ alone.** E lists the exclusions of $(\mathcal P_3)$ (D, stated for (P2)), $(\mathcal P_4)$ (Theorem 3.1), and $(\mathcal C_n)$ and the one-atom type (Paper 94 Corollary `cor:Cn`, whose hypothesis is (P2)). This is correctly an exclusion list, not a classification, and it agrees with the moderate fix of the hostile audit CD.
- **Scope of Theorem 3.1.** "Type $(\mathcal P_4)$" includes $\mu_d\ne0$ and nonzero line parts on all four circles (§1.1). Bodies with the $(\mathcal P_4)$ atom configuration but some line part zero are not covered. They are not needed for Corollary 3.2, and E does not claim them.

## 8. Novelty

**Searched** (web, 2026-12-10): classifications of the fixed points of $\Pi^2$; $\Pi^2K=cK$ and $\Pi K=TK$; zonoids with segment summands, finitely many atoms, or near-pencil configurations; exact LP certificates in convex geometry.

**Found:**
- Weil (1971): polytopal fixed points are linear images of products of planar polygons and segments.
- Schneider's class reduction.
- Saroglou–Zvavitch (iterations of $\Pi$): "no other description of fixed points of the projection body operator is known".
- Ivaki: local uniqueness near the ball.
- Ortega-Moreno–Schuster (2021): Minkowski valuations.
- Saroglou (2014/15): $\Pi^2K\subseteq8K$ for 3-dimensional zonoids, with equality for Weil bodies.
- Work on mean section operators (2023).
- Three 2026 preprints:
  - Petty's conjecture for bodies of revolution (arXiv:2609.13517);
  - Petty's polar projection problem, $\Pi K=\lambda K^*$ (arXiv:2611.17926);
  - an unrefereed preprint claiming Petty's projection inequality in dimension three (DOI 10.5281/zenodo.21828434).

  The last one concerns the minimizers, not the fixed points of $\Pi^2$: prisms are fixed points but not minimizers.

**None of these classifies the fixed points with finitely many atoms or treats the near-pencil configurations.** Theorem 3.1, Corollary 3.2, the normal forms (Lemmas 1.2, 5.1, which are elementary) and Proposition 5.2 are **new as far as we can tell**.

The method is not new in itself. Exact certificates $\sum\lambda_rP_r=Q$ with $Q$ having nonnegative coefficients are standard in real algebraic geometry (Pólya- and Handelman-type). Their use for a projection-body fixed-point problem is new as far as we can tell.

Caveat: the search was a limited web search, and the 2026 preprints are not refereed.

## 9. Fixes (complete list; none is fatal, serious or moderate)

- **F1 (minor, §1.2).** "Reading these at the coordinate directions" should read "reading these at the atom directions $e_3$, $p_l$ and the poles $Jp_l$". Add one sentence:

  > for $n\ge4$ these are not all coordinate directions; the non-coordinate quantities found by the blind CD (support values at the poles; areas of oblique projections) are the unknowns $x_l,y_l$ and enter through $\zeta_l=\sum\theta_{lm}a_m+e_l$; the systems coincide (hostile audit E §4).

- **F2 (minor, Prop. 5.2).** Replace "(angular labelling …)" by "for a suitable angular labelling (a cyclic shift replaces the cross-ratio $x$ by $1-x$)".
- **F3 (minor, §2.2, §5.3).** The statements "degree $\le1$: infeasible", "infeasible for $B=(2,2),(3,1),\dots$" and "infeasible (2841 columns)" are floating-point LP outcomes. Tag them [numerical]. No proof uses them.
- **F4 (optional, Theorem 2.1 / §4).** "Multiples of $a_l^2\kappa_l^2$ and $a_0^2\kappa_0^2$" should read "the monomials $288\,a_l^2\kappa_l^2$ ($l=1,2,3$) and $480\,a_0^2\kappa_0^2$".
- **F5 (optional remark).** In all seven certificates the multipliers of $(\mathrm D_0)$, $(\mathrm D_l)$ have only nonpositive coefficients. The exclusion therefore holds with the diffuse equations weakened to $h_{W'}(e_3)\le c\,h_Z(e_3)$ and $h_{W'}(Jp_l)\le c\,h_Z(Jp_l)$.
- **F6 (minor, status line and §6 ledger).** Replace "not yet audited" by a reference to this audit once the coordinator accepts it.
- **F7 (minor, §2.1).** "Its coordinates are not rational" (about D's interior-point solution) cannot be asserted. Write "its coordinates are floating-point, and rounding breaks …".
- **F8 (minor, §1.1).** "So all $6n-2$ unknowns … are strictly positive" should read "all $7n-3$ unknowns of the $\kappa$-form (25 for $n=4$), $c$ and the $n$ masses …". The table lists the $\kappa$-form unknowns, and $6n-2$ is D's count including $c$.

## 10. For the coordinator

1. **Theorem 3.1 and Corollary 3.2 can be recorded as proved** after the minor fixes. Two consequences:
   - (FP) with at most four atoms implies strictly convex or a linear image of a prism.
   - With finitely many atoms, only $(\mathcal P_n)$ with $n\ge5$ remains.

   Proposition 5.2 is evidence on five slices only and must not be presented as an exclusion of $(\mathcal P_5)$.
2. **Optional remarks.** Decide whether to record the "stronger forms": weaker positivity (§2.3) and the one-sided use of the $(\mathrm D)$ equations (F5).
3. **Blind reconstruction E.** It ran in parallel, and I did not read it. Its comparison with this audit is for the coordinator.
4. **Paper 94 related work.** The 2026 preprints in §8 do not affect E's results. Paper 94's related-work and novelty paragraphs may want to mention the bodies-of-revolution preprint (next to Theorem C) and the dimension-three Petty preprint (unrefereed).

## 11. Files in `code_hostile_E/` (md5 at 08:49 UTC)

The verifier `hv_cert.py`, the model and the lemma checks import nothing from `code_E/` or `code_D/`. Only `residual_compare.py` runs E's verifier and D's builder, from copies in `/tmp`, in order to compare them with my residuals.

| file | purpose | md5 |
|---|---|---|
| `hv_cert.py` | independent verifier (own residuals, two expansions, point evaluations) | `7cecb5c876ef03c368386af359ecb8a9` |
| `hv_cert_P4_output.txt`, `hv_cert_slices_output.txt` | its output on all seven certificates | `ee9e3870d1c0b84001fcdd4c3ec88ce9`, `f5d9cc4aad5f66cd8319d6fe403c675a` |
| `residual_compare.py` (+ `_output.txt`) | my residuals vs E's `--dump` and D's builder | `1e46b95e27f1a0cb130628ae3a1787ae` (`dfac0b4f1b91be9de9c9b85f75b0488e`) |
| `blind_cd_dictionary.py` (+ `_output.txt`) | blind CD R5 system (transcribed) vs my residuals | `ff5785d1727cd28daf99bda52041d871` (`018ec45293cf010c8fe1dc9542a639e4`) |
| `q_props.py` (+ `_output.txt`) | properties of $Q$; negative controls; mutations | `01201daf5d35fc306e827728a09ada90` (`6576ae950a241e37b0ef36d7c4e6a998`) |
| `cert_stats.py` (+ `_output.txt`) | per-equation term counts and signs of the multipliers | `084d5a91c4631a6236a50946c92124ad` (`14654d16e031d6417054aed678bdca29`) |
| `model_Pn.py` (+ `_output.txt`) | exact discrete model of $(\mathcal P_n)$, $\Pi K$, $\Pi^2K$ | `f76a8a9c6acd681a00d6c5472117f2e9` (`11c85a87e32edff1e56405cbbf02b5d2`) |
| `lemma_checks.py` (+ `_output.txt`) | Lemmas 1.1(c), 1.2, 5.0, 5.1 | `b6dd80d615017ab762de5e2d59972a3b` (`a76a15a02fafdea1b22122ea39ee044e`) |
| `verify_all_E_rerun_output.txt`, `aux_E_rerun_output.txt` | E's scripts rerun from `/tmp` | `befdc08badfeae4b41f2b3f40bc93740`, `d3b7a85a784949a87042d6da301f06a5` |

Reproduce with `cd code_hostile_E && python3 hv_cert.py ../code_E/cert_P4.json` (0.7 s). The other scripts take under 10 s each.
