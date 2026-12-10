# Hostile audit CD — third and fourth passes (type $(\mathcal P_n)$; Lemma F3), target `projection-body-fixed-points` (N108)

Curated by Paata Ivanisvili

**Status: final for this pass.**

**Date:** 2026-12-10. **Role:** hostile auditor (`targets/ROLES.md`). No git write was run; I edited only this file and `code_hostile_CD/`.
I did not read `blind_reconstruction_CD.md` or `code_blind_CD/` (both appeared during the audit).

**Files audited (md5, unchanged at the end of the audit):**

| file | md5 |
|---|---|
| `constructor_C.md` (275 lines) | `855d1daf4553dc80b6e9960a83374937` |
| `constructor_D.md` (265 lines) | `38955da893dcdf8c2c106d4345573aaa` |
| `code_D/cert_F3.json` | `291011f55fe7a56b0a444e006b5546a7` |
| `code_D/check_forms.py` | `f67b0dea842781b0fa2ff9a71775457e` |
| `code_D/verify_F3.py` | `b9be2ea4e836ebb1d48eef843c7e222c` |
| `code_D/pn_system.py` | `420c90690cb4bda72c7573ebb81ec551` |
| `code_D/pn_check.py` | `9348382e86256b24566c940a342ef99d` |
| `code_C/p3_symbolic.py` | `a9ea5a4d6c555a520d0156e24ef0c462` |
| `code_C/p3_symmetric_exact.py` | `e6309ccebb40b5d24afccc567e6444de` |
| `NOTE.md` | `3d418da22fd583a31179e8cb45596e45` |
| `AUDIT.md` (at start; it was changed during the audit, not by me; at the end `65065d3b35bb23d582d8e068a5d89fc0`) | `4fa18699c3eb73d0a153b04869f7372c` |
| `paper/projection-body-fixed-points/main.tex` (read at 05:35 UTC) | `bc6f42de47097d7a4aa83b31e541c8c9` |

**My code (`code_hostile_CD/`):**

| file | md5 | what it does |
|---|---|---|
| `cert_verify_hostile.py` | `14886a41bc1b4224ae538dede0f9f620` | independent exact verifier of D's certificate (own polynomial arithmetic and parser; imports nothing from `code_C/`, `code_D/`) |
| `cert_verify_hostile.out` | `c0e0dcc50cceb136332685991a2e452d` | its output (0.4 s) |
| `forms_hostile.py` / `.out` | `520c6f70f19e04632de8d389be0747ae` / `b34d08bf3ee589a02a7869b2d6d20caf` | computer-algebra checks of C §2 and D §1 identities, second path for the certificate |
| `zono_exact.py` / `.out` | `b51ee6075f64b5e886b5ac3d7ae7fb3d` / `8358bba0c0b87cd14076d15f84abbf6f` | exact square-free discrete model of $\Pi K$, $\Pi^2K$; 243 checks of C Lemma 2.1, C Prop. 2.2, C Lemma 4.1, D §6 (n = 3, 4, 5) |
| `zono_degeneracy_diag.py` / `.out` | `d35d500e54760ab9d517b6939e0c42ff` / `9033434bf3b388972bfb445127797cce` | why small random data fail (accidental coplanarities); second seed, 224 checks |
| `numerics_remark_check.py` / `.out` | `a8f3268b05c7fd2418ae4048db4623ad` / `0dd4d9016079ad166a08c7912ed37bb5` | D's §1 remark on C's numerics, recomputed |
| `lp_n4_rerun_default.out`, `lp_n4_rerun_ipm.out` | `00a3709f518505247eb707518d10e0e1`, `89a855bf33562b1300baaf871482c7b1` | reruns of D's n = 4 LP probe from a `/tmp` copy |

**Context read:** `ROLES.md`, `AUDIT.md`, `NOTE.md`, `blind_statements_CD.md` (statements only), `constructor_B.md` §9, and Paper 94
(`paper/projection-body-fixed-points/main.tex`). Numbering below is that of the **current draft** (checked against its compiled PDF):
Proposition 3.1 = (FP) $\Rightarrow$ (P2); Lemma 2.6 = rules (a)–(c) for $\mu\wedge\mu'$ (`lem:rules`); Definition 4.1 = decomposition
$\mu_a+\mu_\ell+\mu_d$, rich circles; Lemma 4.2 = atoms and line parts of $\mu\wedge\mu$ (`lem:nu`); Theorem 4.4 = structure theorem
(`thm:structure`, proved for (FP) only); Theorem 4.10 / Corollary 4.11 = face criterion and exclusion of $(\mathcal C_n)$ and of the case $n=1$
for (P2) (`thm:face`, `cor:Cn`); Proposition 4.13 = necessary area conditions for $(\mathcal P_n)$ under (P2) (`prop:Pn`). Theorem A is
stated for (FP) only. Constructors C and D cite version-1 numbers ("Lemma 2.3" for the rules, "Lemma 3.2" for atoms and line parts).

---

## 0. Overall verdict

**VALID WITH FIXES. No fatal or serious error.** Every mathematical claim that the exclusion of type $(\mathcal P_3)$ rests on is correct:
- C's structure lemma for $\Pi K$ (Lemma 2.1);
- C's derivation of the twelve conditions from $\Pi^2K=cK$ (Prop. 2.2): each condition re-derived by hand and confirmed exactly in a
  discrete model;
- D's cancellation-free reformulation (§1);
- D's certificate (§4): verified by my own verifier written from scratch.

Hence **D's Theorem 5.1 is proved: no convex body of type $(\mathcal P_3)$ satisfies $\Pi^2K=cK$, so none satisfies $\Pi K=TK$.** This
needs no further hypothesis once C's Lemma 2.1 and Prop. 2.2 are accepted as audited here.

There is **one moderate finding**: D §5 states the combined classification for solutions of $\Pi^2K=cK$, but Paper 94's Theorem A
(Theorem 4.4) is proved only for $\Pi K=TK$. Stated for (FP), the combination is correct: a solution of $\Pi K=TK$ whose generating
measure has finitely many atoms is strictly convex, a linear image of a prism $C\times[-1,1]$, or of type $(\mathcal P_n)$ with $n\ge4$. In
particular, with at most three atoms it is strictly convex or a linear image of a prism.

Further findings, all minor:
- C §4's claim that the finite system "no longer closes" for $n\ge4$ is wrong; D §6 closes it, and I confirmed D's $5n-3$ equations
  exactly for $n=3,4,5$.
- D's $n=4$ slice result is numerical only and correctly labelled so; it reproduces with the interior-point method.
- Small inaccuracies in D's remarks, scripts and numbering, listed in §11.

| # | claim | verdict | severity | fix |
|---|---|---|---|---|
| 1 | C Lemma 2.1: structure of $\Pi K$ for normalized $(\mathcal P_3)$ | **VALID** | minor | cite Paper 94 Lemmas 4.2 and 2.6 (current numbering) |
| 2 | C Prop. 2.2: the twelve conditions $(A_i),(L_{ij}),(D_i)$; uniqueness of the decomposition; necessity | **VALID** | — | — |
| 2′ | C: $\kappa_i>0$, $d_k>0$, (R1)–(R4), symmetric form, Remark (a) | **VALID** | — | — |
| 3a | C Prop. 2.3 (no $(\mathcal P_3)$ fixed point near the cube) | **VALID** | — | mark as superseded by Lemma F3 |
| 3b | C Prop. 2.4 ($S_3$-symmetric data) | **VALID** | — | superseded |
| 3c | C Cor. 2.5 (cyclic data) | **VALID** | — | superseded |
| 3d | C §3 numerics ([numerical]) | **VALID WITH FIXES** (as evidence; superseded) | minor | its second "degenerate direction" is an artifact of the residual normalization (D's remark, recomputed in §4); drop or mark superseded |
| 3e | C §4: normalization, Lemma 4.1, matching equations $(\star)$, $(\star\star)$, diffuse matching | **VALID** | — | — |
| 3f | C Lemma 4.2 (prisms over zonogons satisfy $\Pi^2P=16A_0s_qP$) | **VALID** | — | label known in substance (Weil bodies, product formula) |
| 3g | C §4 "What does not carry over": "the finite system no longer closes" for $n\ge4$ | **INVALID** | minor (tagged [open], not used) | replace by a reference to D §6 |
| 4 | D §1: $\kappa$-form, $(\mathrm D''_i)$, equivalence with C's system, $(\mathrm{Ev}_i)$, $a_i<4$ | **VALID** | — | — |
| 4′ | D §1 numerical remark on C's normalization | **VALID WITH FIXES** | minor | the printed pair $2.6\cdot10^8$ / $3.4\cdot10^8$ is for an equivalent arrangement, not for $(\mathrm D''_i)/\sigma_i$ (which gives $1.29\cdot10^8$ / $2.14\cdot10^8$) |
| 5 | D §4: Theorem 4.1 (identity) and Cor. 4.2 = Lemma F3, including the stronger form | **VALID** | minor | the identity uses 15 residuals (all three $\mathcal C_{ij}$), not "14 equations"; Remark (b) holds only to leading order near the cube |
| 6a | D Theorem 5.1: no $(\mathcal P_3)$ body satisfies (P2), hence none satisfies (FP) | **VALID** | — | remove "[conditional … (unaudited)]" once this audit is accepted |
| 6b | D §5: combined classification stated for $\Pi^2K=cK$ | **VALID WITH FIXES** | **moderate** | restrict to $\Pi K=TK$ (§6.2) |
| 7a | D §6: closed system for $(\mathcal P_n)$, $n\ge4$ ($5n-3$ equations, $6n-2$ unknowns), $\kappa>0$, reduction to C for $n=3$, prisms for $n=4$ | **VALID** | — | — |
| 7b | D §6: $n=4$ slice LP ([numerical], correctly labelled "not proved") | **VALID WITH FIXES** (as evidence only) | minor | `lp_n4.py` as saved uses the default method, which did not finish in 15 min; the reported run is the interior-point method |
| 8 | Novelty | see §10 | — | — |

---

## 1. Claim 1 — constructor C, Lemma 2.1 (structure of $\Pi K$ for a normalized $(\mathcal P_3)$ body)

**Setting checked.** For type $(\mathcal P_3)$ (Paper 94, Theorem 4.4(iii) with $n=3$) the three atoms are not collinear, so a linear map sends
them to $\pm e_1,\pm e_2,\pm e_3$; the rich circles are then the coordinate circles $E_i=e_i^\perp$ (each through two atoms), each carries a
nonzero non-atomic part $\lambda_i$, and $\mu_d\ne0$ charges no great circle. Hence $\mu=\mu_d+\sum_i\lambda_i+\sum_is_i\delta_{\pm e_i}$ and
$K=Z+\sum_iC_i+\sum_is_iI_i$ with $Z=Z(\mu_d)$ full-dimensional and strictly convex, $C_i=Z(\lambda_i)$ planar, 2-dimensional and strictly
convex. Diagonal maps normalize $s_i=1$, and (P2) is preserved ($\Pi^2(SK)=|\det S|\,S\,\Pi^2K$). A solution of (P2) is a zonoid
($K=c^{-1}\Pi(\Pi K)$), so "type $(\mathcal P_3)$" is meaningful for it. Correct.

**Re-derivation (by hand, from Paper 94 Lemma 2.6 = rules (a)–(c) and Lemma 4.2).** Expand $\mu\wedge\mu$ bilinearly.
- $s_i\delta_{\pm e_i}\wedge s_i\delta_{\pm e_i}=0$; $2\,s_i\delta_{\pm e_i}\wedge s_j\delta_{\pm e_j}=4s_is_j\delta_{\pm e_k}$ (rule (b), $\pi_{e_i}(e_j)=\pm e_k$).
- $\lambda_k\wedge\lambda_k=a_k\delta_{\pm e_k}$ (rule (a)); $2\,s_i\delta_{\pm e_i}\wedge\lambda_k$ for $i\ne k$: $\lambda_k$ lives on $E_k\ni e_i$, and
  $\pi_{e_i}$ maps $E_k\setminus\{\pm e_i\}$ to $\pm e_k$, so this is the atom $4s_i h_{C_k}(e_j)\,\delta_{\pm e_k}=4s_iw^k_j\delta_{\pm e_k}$ ($j$ the third index).
  Total atom at $e_k$: $a_k+4s_iw^k_j+4s_jw^k_i+4s_is_j=A_k=|C_k+s_iI_i+s_jI_j|$, as in Lemma 4.2(1).
- $2\,s_i\delta_{\pm e_i}\wedge(\mu_d+\lambda_i)=4s_i(\pi_{e_i})_\#(|e_i\times w|(\mu_d+\lambda_i))$: carried by $E_i$, non-atomic ($\mu_d$ charges no great
  circle; $\pi_{e_i}|_{E_i}$ is a rotation and $\lambda_i$ is non-atomic), generating $4s_iR_{e_i}((Z+C_i)|E_i)=4s_iJ_iN_i=G_i$. This agrees with
  Lemma 4.2(2): the rich circles through $e_i$ are $E_j,E_k$, and $\mu$ off $E_j\cup E_k\cup\{\pm e_i\}$ is exactly $\mu_d+\lambda_i$ (the atoms
  $e_j\in E_k$, $e_k\in E_j$ and $\lambda_j,\lambda_k$ are removed; $\lambda_i(E_j\cup E_k)=0$). **So the line part on $E_i$ comes exactly from
  the atom $e_i$ paired with $\mu_d+\mu_c|_{E_i}$.**
- $\mu_d\wedge\mu_d$, $2\mu_d\wedge\lambda_l$, $2\lambda_l\wedge\lambda_m$ ($l\neq m$) charge no great circle (rule (c); for $\lambda_l\wedge\lambda_m$ by
  Fubini, since for $\lambda_m$-a.e. $w$ the set $\{v\in E_l:\det(v,w,n)=0\}$ is one antipodal pair). Their sum generates
  $W=\Pi Z+2\sum_l\Pi(Z,C_l)+2\sum_{l<m}\Pi(C_l,C_m)$, and $W\ne\{0\}$ because $\mu_d\wedge\mu_d\ne0$.
- **Nothing else is atomic or charges a great circle**: by Lemma 4.2(2) non-atomic mass on a great circle can only sit on the polar circle of
  an atom of $\mu$, i.e. on $E_1,E_2,E_3$, and the only atoms are at the poles $e_i$ of the rich circles (Lemma 4.2(1)). The rich circles of
  $\Pi K$ are exactly $E_1,E_2,E_3$ (a rich circle carries line mass or contains two atoms). So $\Pi K$ is again of type $(\mathcal P_3)$ with
  data $(W,G_i,A_i)$ in place of $(Z,C_i,s_i)$.
- $h_{G_i}(e_k)=4s_ih_{N_i}(J_i^{-1}e_k)=4s_ih_{N_i}(\pm e_j)=4s_i\nu_{ij}$, $|G_i|=16s_i^2\zeta_i$. Correct.

**Independent exact test** (`zono_exact.py`, §8): the atoms of $\Pi K$ at $e_i$ equal $A_i$, $|G_i|=16s_i^2\zeta_i$,
$h_{G_i}(e_k)=4s_i\nu_{ij}$, $G_i=4s_iJ_iN_i$ (support functions at 5 random directions), and C's formula
$h_W(e_k)=d_k+4w^i_j\nu_{ki}+4w^j_i\nu_{kj}+4w^i_jw^j_i$ hold exactly in 3 random trials with general $s$, and in 3 more with a second
seed.

**Verdict: VALID.** (Minor: the proof cites "Paper 94 Lemma 3.2 and Lemma 2.3" in version-1 numbering; in the current draft these are
Lemma 4.2 and Lemma 2.6.)

## 2. Claim 2 — constructor C, Prop. 2.2 (the twelve conditions), the decomposition argument, $\kappa_i>0$, $d_k>0$, (R1)–(R4)

**Uniqueness of the decomposition.** Applying Lemma 2.1 to $L=\Pi K$ (legitimate: $L$ is of type $(\mathcal P_3)$ with $W\ne0$, $G_i$ planar
strictly convex, $A_i>0$) gives $\Pi^2K=W'+\sum G'_i+\sum A'_iI_i$ with atoms only at $e_i$, line parts only on $E_i$, $W'$ charging no great
circle. $cK$ has the same form with $(cZ,cC_i,cs_i)$. The generating measure is unique, and its splitting into atoms / non-atomic mass on
great circles / the rest is canonical (Paper 94 Definition 4.1). So $\Pi^2K=cK$ **is equivalent** to $A'_i=cs_i$, $G'_i=cC_i$, $W'=cZ$
($i=1,2,3$). Only the implication "$\Rightarrow$" is needed for the exclusion. The twelve conditions are evaluations of these three
statements, hence **necessary**. Correct.

**Re-derivation of each condition (by hand; general $s$).**
- $(A_i)$: $F(\Pi K,e_i)$ is a translate of $Z(\nu|_{E_i})=G_i+A_jI_j+A_kI_k$ (the parts $G_j,G_k,W$ do not charge $E_i$). Adding $A_jI_j$ adds
  $4A_jh_{G_i}(e_k)=16s_iA_j\nu_{ij}$; adding $A_kI_k$ adds $4A_k(h_{G_i}(e_j)+A_j)=16s_iA_k\nu_{ik}+4A_jA_k$. So
  $A'_i=16s_i^2\zeta_i+16s_i(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k$. Matches $(A_i)$.
- $(L_{ij})$: by Lemma 2.1 for $L$, $G'_i=4A_iJ_iN^L_i$ with $N^L_i=(W+G_i)|E_i$, the non-atomic part of $\Pi K|E_i$ ($W|E_i$ is non-atomic
  because $W$ charges no great circle; $G_j|E_i$, $G_k|E_i$ are segments along $e_k$, $e_j$ of half-lengths $4s_j\nu_{ji}$, $4s_k\nu_{ki}$).
  (Lines) gives $N^L_i=\sigma_iJ_iC_i$, so $h_{N^L_i}(e_k)=\sigma_iw^i_j$. On the other hand $h_{N^L_i}(e_k)=S_k-A_k-4s_j\nu_{ji}$ (atomic
  part of $\Pi K|E_i$ along $e_k$ = atom $A_k$ plus $G_j|E_i$), and I expanded by hand
  $S_k-A_k-4s_j\nu_{ji}=d_k+4w^j_i\nu_{kj}+4s_iz_j+4H_iw^i_j$ (also checked by computer algebra). Matches $(L_{ij})$.
- $(D_i)$: $\Pi^2K$ has generating measure $\nu_M\wedge\nu_M+2\nu_M\wedge\sum A_l\delta_{\pm e_l}+(\text{atoms})$ with $\nu_M$ that of
  $M=W+\sum G_l$. The middle term gives only line parts and atoms. In $\nu_M\wedge\nu_M$ only $\nu_{G_l}\wedge\nu_{G_l}=|G_l|\delta_{\pm e_l}$
  is not diffuse. So $h_{W'}(e_i)=|M|E_i|-|G_i|$, and $M|E_i=\sigma_iJ_iC_i+4s_k\nu_{ki}I_j+4s_j\nu_{ji}I_k$ by (lines), whose area is
  $\sigma_i^2a_i+16\sigma_i(s_k\nu_{ki}w^i_j+s_j\nu_{ji}w^i_k)+64s_js_k\nu_{ki}\nu_{ji}$. Matches $(D_i)$.
- $d_k=|Y_k|+2V(Y_k,C_k)>0$ ($Y_k$ 2-dimensional); $(L_{ij})$ then gives $\kappa_iw^i_j\ge d_k>0$, so $\kappa_i>0$. Correct.
- (R1) $0<a_i<4w^i_jw^i_k$, (R2) $a_i<\zeta_i<4\nu_{ij}\nu_{ik}$, (R3) $\sigma_i^2a_i>16s_i^2\zeta_i$ ($|X+Y|\ge|X|+|Y|$, $W|E_i$ 2-dimensional),
  (R4) $d_i\le4z_jz_k+4(z_jw^i_k+z_kw^i_j)$ (box bounds and monotonicity of mixed area, $V(X,[-v,v])=2|v|h_X(Jv/|v|)$). All correct; none
  is used by the final certificate.

**Independent exact test of the bookkeeping** (`zono_exact.py`, §8). The model computes $\Pi K$ and $\Pi^2K$ exactly. It checks the three
"pre-matching" identities from which $(A_i),(L_{ij}),(D_i)$ follow by substituting $A'_i=cs_i$, $G'_i=cC_i$, $W'=cZ$:
- the atom of $\Pi^2K$ at $e_i$ equals $16s_i^2\zeta_i+16s_i(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k$;
- $h_{G'_i}(e_j)=4A_i(d_k+4w^j_i\nu_{kj}+4s_iz_j+4H_iw^i_j)$;
- $16A_i^2h_{W'}(e_i)=|G'_i|+64s_kA_i\nu_{ki}h_{G'_i}(e_j)+64s_jA_i\nu_{ji}h_{G'_i}(e_k)+16A_i^2(64s_js_k\nu_{ki}\nu_{ji}-16s_i^2\zeta_i)$.

All three hold exactly in 3 random trials with general $s$, and in 3 more with a second seed and more pieces.

**Remark (a)**, the symmetric form and $\Lambda_k$ were re-verified by computer algebra (`forms_hostile.py`, general $s$):
- $\mathrm{Ev}_i=(D_i)+(A_i)+4A_j[(L_{ji})-(L_{ij})]+4A_k[(L_{ki})-(L_{ik})]$;
- $\tau_iw^i_j-4s_iz_j=h_W(e_k)$;
- $\Lambda_k=4s_i\nu_{ij}+4s_j\nu_{ji}+h_k$.

The formula for $h_W(e_k)$ is also confirmed exactly against $\Pi K$ in the discrete model.

**Verdict: VALID.** The twelve conditions are exactly the consequences of $\Pi^2K=cK$ stated, with correct constants and indices.

## 3. Claim 3 — constructor C, Props. 2.3, 2.4, Cor. 2.5 and §4

- **Prop. 2.3 (near the cube).** (i)–(iii) are immediate from (R1), (R2) and $(L_{ij})$ ($4z_j\le\kappa_iw^i_j$). I checked by series expansion
  (scaling $w\to\varepsilon w$, $z,a\to\varepsilon^2$, $d\to\varepsilon^3$) that $\kappa_i=4(w^j_k+w^k_j)+O(\varepsilon^2)$ and
  $E_{ij}=128\,w^j_iw^k_j\varepsilon^2+O(\varepsilon^3)$ (`forms_hostile.py`). The remainder constant depends only on the a priori bounds
  $z/\varepsilon^2,\ a/\varepsilon^2,\ d/\varepsilon^3=O(1)$ and $w\le\varepsilon$ (by (iii), (R1), (R2), (R4)), so $E_{ij}\ge128\varepsilon^2/M^2-C\varepsilon^3>0$
  for small $\varepsilon$. **VALID.**
- **Prop. 2.4 ($S_3$-symmetric data).** I recomputed $d$ from $(L)$, the $(D)$-residual $-(a+4w)Q/(a+4w+4)^2$ with the printed $Q$, and the
  sign argument: with $z=t(w^2+aw/2)$, $t\in[0,1]$, every coefficient of $Q$ in $(a,w)$ is $\ge0$. C's `p3_symmetric_exact.py`, rerun, prints
  the same factorization. **VALID.**
- **Cor. 2.5 (cyclic data).** The subtraction identity forcing $w_+=w_-$ re-verified symbolically. **VALID.**
- All three are **superseded** by Lemma F3 and need not appear in the paper except as remarks.
- **C §3** is [numerical] and inconclusive by its own account. D's remark (§1) that the "Z collapses to a segment" direction is an artifact
  of the residual normalization is correct; I recomputed it (§4 below).
- **C §4, normalization, Lemma 4.1, matching equations.** Re-derived by hand:
  - the rich circles through $p_i$ are $E_3$ and $m_i$, and those through $e_3$ are the $m_l$;
  - off $E_3\cup m_i\cup\{\pm p_i\}$ the measure is $\mu_d+\sum_{l\ne i}\lambda_{D_l}$, giving $G_i=4s_iR_{p_i}((Z+\sum_{l\ne i}D_l)|p_i^\perp)$,
    which is non-atomic because $m_l\not\ni p_i$;
  - off $\bigcup_lm_l\cup\{\pm e_3\}$ the measure is $\mu_d+\lambda_{C_0}$, giving $G_0=4s_qJ_3N_0$;
  - the atom masses are the face areas $A_0$, $A_i$;
  - $(\star)$ holds because $G'_0=4A_0J_3\big((W+G_0)|E_3\big)=4A_0J_3(W|E_3)+16A_0s_qJ_3^2N_0$ and $J_3^2N_0=-N_0=N_0$;
  - in $(\star\star)$, $G_0|m_i$ and $G_i|m_i$ are segments (along $p_i$ and $e_3$), while $G_l|m_i$ ($l\ne i$) and $W|m_i$ are non-atomic.

  The exact discrete test (§8) confirms Lemma 4.1 for $n=3,4,5$. **VALID.**
- **C Lemma 4.2 (prisms).** By the product formula, $\Pi(Q\times[-h,h])=4hJQ\times[-|Q|,|Q|]$ and
  $\Pi^2(Q\times[-h,h])=16h|Q|\,(Q\times[-h,h])$. With $h=s_q$ and $|Q|=A_0=4\sum_{i<l}s_is_l|p_i\times p_l|$ this is the claim. **VALID**;
  known in substance (Weil bodies; Paper 94 Corollary 3.3).
- **C §4, "What does not carry over" [open].** The assertion "The finite system no longer closes on a fixed finite set of numbers" is
  **incorrect**: D §6 closes it (§7 below). The reason given, that non-coordinate support values of $D_m$ and $Z$ enter, fails because those
  values reduce to coordinate ones ($h_{D_m}(Jp_l)=\theta_{lm}w_m$, since $Jp_l|m_m=\langle Jp_l,p_m\rangle p_m$). The one genuinely new
  quantity, $h_W(p_l)$, is eliminated through $S_l=|K|p_l^\perp|$, at the cost of one new unknown $d_l$. **Minor**, since it is tagged [open]
  and nothing depends on it. The near-prism heuristic that follows is [open] and unaffected.

## 4. Claim 4 — constructor D, §1 (cancellation-free form, $\kappa$ as variables, $(\mathrm C_{ij}),(\mathrm K_i),(\mathrm L_{ij}),(\mathrm D''_i)$, $(\mathrm{Ev}_i)$)

Checked by my own computer-algebra script `forms_hostile.py` (output "ALL CHECKS PASSED") and by rerunning `code_D/check_forms.py` from
a copy in `/tmp` ("ALL IDENTITIES HOLD"):
- $(\mathrm D''_i)$ equals C's $(D_i)$ with $c=4A_i\sigma_i$, $\sigma_i=\kappa_i+4H_i$, **identically as polynomials**. The cancelled terms are
  $16\sigma_iz_i(w^i_j+w^i_k)$, and the identity uses $\sigma_i-\kappa_i=4H_i$. Also confirmed by hand.
- The $(\mathrm L_{ij})$ rewriting $4w^j_i\nu_{kj}+4z_j=4z_j(1+w^j_i)+4w^j_iw^k_j$ is an identity.
- Equivalence with C's system holds:
  - a positive solution $(c,a,w,z,d)$ gives $\kappa_i:=c/(4A_i)-4H_i>0$ (by $(L_{ij})$) and $\sigma_i=c/(4A_i)$;
  - so $(\mathrm C_{ij})$ holds, and $(\mathrm K_i),(\mathrm L_{ij}),(\mathrm D''_i)$ are $(A_i),(L_{ij}),(D_i)$;
  - conversely, put $c:=4A_1\sigma_1$.

  Only the first direction is needed.
- $(\mathrm{Ev}_i)$: with $c=4A_i\sigma_i$, $\mathrm{Ev}_i=\kappa_iX_i-\big[16H_i(p_i+q_i)+4p_iq_i+16H_i(w^i_kq_i+w^i_jp_i)\big]$ **exactly**
  (factor 1), and it contains no $d$. Since the bracket is $>0$ and $\kappa_i>0$, we get $X_i>0$. Hence $\sigma_ia_i<16H_i$ and
  $a_i<16H_i/(\kappa_i+4H_i)<4$. Correct.
- **Numerical remark (minor fix).** `numerics_remark_check.py` evaluates C's best point (`p3_penalty_seed11_tau0.02.json`, $W\approx2587$,
  $c\approx1.07\cdot10^{13}$).
  - C's normalized $(D_i)$-residual there is $3.2\cdot10^{-5}$.
  - The two sides of $(\mathrm D''_i)/\sigma_i$ are $1.29\cdot10^8$ and $2.14\cdot10^8$.
  - D prints $2.6\cdot10^8$ and $3.4\cdot10^8$. These are the sides of the same equation after moving $64H_iz_i/\sigma_i=1.29\cdot10^8$ across,
    i.e. writing $16\kappa_iz_i=16\sigma_iz_i-64H_iz_i$. The difference, $0.85\cdot10^8$, agrees.

  D's conclusion (an $O(1)$ relative error hidden by C's normalization) is therefore confirmed. Fix: say which arrangement the numbers
  refer to.

**Verdict: VALID** (the numerical remark: VALID WITH FIXES, minor).

## 5. Claim 5 — the certificate for Lemma F3 (independent exact verification)

### 5.1 My verifier
`code_hostile_CD/cert_verify_hostile.py` is written from scratch. It has its own sparse polynomial arithmetic over exact rationals and its
own recursive-descent parser for the multiplier strings of `code_D/cert_F3.json`; nothing from `code_C/` or `code_D/` is imported.

The equations are rebuilt from **constructor C's Prop. 2.2 in their original form**, not D's cancellation-free form. I use $s_i=1$,
$\zeta_i=a_i+d_i$, $\sigma_i=\kappa_i+4H_i$, and $c\mapsto4A_i\sigma_i$ in the $i$-th equation:
- $P^A_i=16\zeta_i+16(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k-4A_i\sigma_i$;
- $P^L_{ij}=\kappa_iw^i_j-d_k-4w^j_i\nu_{kj}-4z_j$;
- $P^D_i=\sigma_i^2a_i-16\zeta_i+16\sigma_i(\nu_{ki}w^i_j+\nu_{ji}w^i_k)+64\nu_{ki}\nu_{ji}-4A_i\sigma_iz_i$;
- $P^C_{ij}=A_i\sigma_i-A_j\sigma_j$.

That gives 15 polynomials; the three $P^C$ are linearly dependent, which is harmless.

Each $P_r$ vanishes at every positive solution of C's system, with $\kappa_i:=c/(4A_i)-4H_i$. By §2 these are exactly consequences of
$\Pi^2K=cK$. So **no equation that is not implied is used, and there is no sign slip or dropped term**: the identity below would fail
otherwise. The multipliers are (a) typed in from the closed formulas of `constructor_D.md` §4 and (b) parsed from the JSON; the two agree
for all 15.

### 5.2 Output (`code_hostile_CD/cert_verify_hostile.out`, 0.4 s)
```
multiplier D0..D2, L01..L21, K0..K2, C01, C02, C12: closed formula == JSON: True (all 15)
expanded sum lambda_r P_r == stored Q_terms: True
number of monomials of Q: 677
all coefficients > 0: True; min 2, max 1536; all integers: True
monomials by total degree: {2: 45, 3: 266, 4: 366}
Q(1,...,1) = 171612
coefficient of w01*w12, w12*w20, w20*w01, w10*w21, w21*w02, w02*w10 in Q: 1024 each
degree-2 part of Q equals the printed Q_2 formula: True
monomials of Q containing no w-variable: 84
random exact point checks (100 points, signed rationals): failures = 0
prism family m=0,1,2: all 15 residuals zero: True; Q there = 0
Q is invariant under all 6 permutations of the indices: True
VERDICT: CERTIFICATE VERIFIED (independent)
```
A second path gives the same 677 terms: a computer-algebra expansion with the JSON multipliers and my residuals, in `forms_hostile.py`.
D's own `verify_F3.py`, rerun from `/tmp`, prints `VERIFIED`, and `q_structure.py` prints the same degree profile and $Q_2$.

### 5.3 What the certificate proves
- The variables of $Q$ are exactly the 18 unknowns $\kappa_i,a_i,w^i_j,z_i,d_i$, and all are positive at a solution:
  - $a_i=|C_i|>0$;
  - $w^i_j>0$ because $C_i$ is 2-dimensional;
  - $z_i=h_Z(e_i)>0$ and $d_i>0$;
  - $\kappa_i>0$ by $(L_{ij})$.

  At a solution the left side of (4.1) is $0$, while $Q\ge1024\,w^1_2w^2_3>0$. So C's system has no positive solution: **Lemma F3 is
  proved.**
- **Stronger form** ($c>0$, all six $w^i_j>0$, $a,z,d\ge0$): $(L_{ij})$ still gives $\kappa_iw^i_j\ge4w^j_iw^k_j>0$. So all 18 arguments are
  $\ge0$ and $Q\ge1024\,w^1_2w^2_3>0$. **Valid.** It genuinely needs every $w^i_j>0$: if $w^i_j=w^i_k=0$, the sign of $\kappa_i$ is not
  controlled.
- Consistency: $Q$ vanishes on the prism families (one planar part, $z=d=0$), which do solve the system.
- Minor wording points:
  - D says "this 14-equation system", but the identity uses 15 residuals (all three $\mathcal C_{ij}$, one of them redundant).
  - Remark (b) is a leading-order heuristic, not an identity. Grouping $\lambda_{D_j}\mathcal D_j$ with the $-2c$ parts of $\lambda_{L_{ij}},\lambda_{L_{kj}}$
    differs from $8(E_{ij}+E_{kj})$ by $(4A_j-16)\mathcal D_j$, and the $d$-terms of $\sum E_{ij}$ add up to $2(c/4-16)\sum_id_i$, which is
    small only near the cube.
  - Neither point is used in the proof.

**Verdict: VALID** (Theorem 4.1 identity and Corollary 4.2 = Lemma F3, including the stronger form).

## 6. Claim 6 — D §5: completeness of the chain, and what follows

### 6.1 Theorem 5.1 (no body of type $(\mathcal P_3)$ satisfies $\Pi^2K=cK$)
Chain:
1. A (P2) solution is a zonoid.
2. A linear map, then a diagonal map, normalizes to $p_i=e_i$, $s_i=1$ (C §2; type $(\mathcal P_3)$ and (P2) are preserved).
3. The finite data are positive (§5.3).
4. C's Prop. 2.2 gives the twelve conditions (§2, verified).
5. $\kappa_i>0$.
6. D's Corollary 4.2 (§5, verified) gives a contradiction.
7. For (FP), Paper 94 Proposition 3.1 gives (FP) $\Rightarrow$ (P2).

Every link is checked, and nothing else is used. **The chain is complete. Theorem 5.1 is VALID**, and its "[conditional on … (unaudited)]"
tag can be removed once this audit is accepted.

### 6.2 What follows together with Paper 94 (moderate fix to D §5)
D writes: "a solution of $\Pi^2K=cK$ in $\mathbb R^3$ whose generating measure has finitely many atoms is strictly convex, a linear image of
a prism, or of type $(\mathcal P_n)$ with $n\ge4$". This uses Paper 94 Theorem A / Theorem 4.4, which are **stated and proved for
$\Pi K=TK$ only**: the proof of Theorem 4.4 uses $\nu=T\star\mu$. So the sentence is an **overclaim** for (P2). The correct consequences are
the following.

- **(FP), finitely many atoms.** If $\Pi K=TK$ for some $T\in GL(3)$ and the generating measure of $K$ has finitely many atoms, then $K$ is
  strictly convex, or a linear image of a prism $C\times[-1,1]$ ($C$ a centrally symmetric planar convex body), or of type $(\mathcal P_n)$
  with $n\ge4$. (Theorem 4.4 with Corollary 4.11, i.e. Theorem A, and Theorem 5.1 for $n=3$.)
- **(FP), at most three atoms.** If $\Pi K=TK$ and the generating measure has at most three atoms, then $K$ is strictly convex or a linear
  image of a prism $C\times[-1,1]$.
- **(P2) alone.** Only exclusions of configurations are available. No convex body whose generating measure is of type $(\mathcal P_3)$
  (Theorem 5.1), of type $(\mathcal C_n)$ with $n\ge2$, or as in Theorem 4.4(iii) with $n=1$ (Corollary 4.11; Theorem B) satisfies
  $\Pi^2K=cK$.

A (P2) version of the structure theorem would be needed to classify (P2) solutions. With $\nu=\mu\wedge\mu$ and $\tilde\nu=\nu\wedge\nu=c\mu$,
the counting gives $|\mathcal R(\nu)|=n$ and $\mathcal L_c(\nu)=\{z^\perp:z\in\mathcal A(\mu)\}$ when $\mu_d\ne0$. It does not by itself exclude
infinitely many rich circles of $\mu$ through one point. This is not in Paper 94, C or D.

**Verdict:** Theorem 5.1 VALID; the combined sentence VALID WITH FIXES (**moderate**). Fix: replace it by the three items above.

## 7. Claim 7 — D §6 ($n\ge4$): does the system close?

**Yes, it closes. D is right and C §4 is wrong.** Only coordinate-type support values enter:
- $h_{D_m}(Jp_l)=\theta_{lm}w_m$, because $D_m\subset\operatorname{span}(e_3,p_m)$ and $Jp_l|m_m=\langle Jp_l,p_m\rangle p_m$;
- $h_{N_l}(e_3)=\eta_l$ and $h_{N_l}(Jp_l)=\xi_l$;
- $h_{G_m}(e_3)=4s_m\xi_m$ and $h_{G_m}(p_l)=4s_m\theta_{lm}\eta_m$;
- $h_{G_0}(p_l)=4s_q(y_l+x_l)$.

The only non-coordinate value, $h_W(p_l)$, is eliminated through $S_l=h_{\Pi K}(p_l)=|K|p_l^\perp|$. That adds the unknown $d_l$ (the
area excess of the shadow $N_l$) and nothing else. $h_W(e_3)$ has the closed form $d_0+4\sum_mw_m(y_m+x_m)+4\sum_{m<m'}\theta_{mm'}w_mw_{m'}$. The
diffuse conditions need only areas of planar bodies plus segments.

I re-derived all seven families by hand, $(\mathrm{At}_0),(\mathrm{At}_l),(\mathrm L^0_l),(\mathrm L^p_l),(\mathrm L^e_l),(\mathrm D_0),(\mathrm D_l)$:
- "$(\star)$ read at $Jp_l$" means $G'_0=cC_0$ evaluated at $Jp_l$, i.e. $h_{N^L_0}(p_l)=\sigma_0x_l$;
- "$(\star\star)$ read at $p_l$, at $e_3$" means $G'_l=cD_l$ evaluated there.

The exact discrete model (§8) confirms each family in pre-matching form, with general $s$:
- $n=3$, through the general-$n$ code;
- $n=4$ ($p_3=(3/5,4/5,0)$), 4 trials, plus 4 more with a second seed;
- $n=5$ ($p_l=e_1,(3/5,4/5,0),(-5/13,12/13,0),(8/17,-15/17,0)$), 1 trial, plus one $n=5$ trial with a second seed.

The checks cover the shadow-area formula for $S_l$, $d_l>0$, Lemma 4.1 and the formula for $h_W(e_3)$.

**The $\kappa$-forms**, derived by hand, have nonnegative coefficients and contain a $d$:
- $\kappa_0x_l=d_l+4(s_q+v_l)y_l+4v_l\sum_{m\ne l}\theta_{lm}w_m$;
- $\kappa_lw_l=d_0+4\sum_{m\ne l}w_m(y_m+x_m)+4\sum_{m<m';\,m,m'\ne l}\theta_{mm'}w_mw_{m'}+4\sum_{m\ne l}s_my_m+4\sum_{m\ne l}s_m\sum_{m'\ne m,l}\theta_{mm'}w_{m'}$;
- $\kappa_lv_l=d_l+4x_lz_3+4x_l\sum_{m\ne l}v_m+4z_3\sum_m\theta_{lm}s_m+4\sum_m\theta_{lm}s_m\sum_{m'\ne l,m}v_{m'}$.

For $n=4$ these have 5, 10 and 8 terms, matching D's `pn_check.py`, which I reran: n = 3 reduction equals C's residuals; prisms solve the
$n=4$ system identically; "ALL PASS". So $\kappa_0,\kappa_l>0$ on positive solutions.

The counts are right: there are $5n-3$ equations and $6n-2$ unknowns. For $n=4$ the normalization leaves two of the four masses free. The
maps preserving the lines $\mathbb Re_3,\mathbb Re_1,\mathbb Re_2,\mathbb Rp_3$ are $\operatorname{diag}(\alpha,\alpha,t)$, because $PGL(2)$ is
sharply 3-transitive on $\mathbb RP^1$.

**The $n=4$ slice result** ($s\equiv1$) is **[numerical] only** and correctly labelled "not proved". My rerun of `lp_n4.py` from `/tmp`
as saved did not finish within 15 minutes (`lp_n4_rerun_default.out`). With the interior-point method it finishes in 20.0 s and reproduces
D's numbers exactly: optimal, smallest coefficient of $Q$ $-3.62\cdot10^{-11}$, 2978 coefficients $>10^{-9}$ (`lp_n4_rerun_ipm.out`). A
floating solution with negative coefficients of size $10^{-11}$ is not a certificate; rationalization failed (D's own report). The result
also concerns only the slice $s_q=s_1=s_2=s_3=1$, not the full $n=4$ case.

**Verdict: VALID** as a derivation of necessary conditions. Lemma $F_n$ would exclude $(\mathcal P_n)$ and is [open] for every $n\ge4$; on
the $n=4$ slice it is [numerical].

## 8. The exact discrete model (`zono_exact.py`) and its results

**Model.** $Z$, $C_0$ (or $C_i$) and $D_l$ are replaced by finitely many random pieces:
- generic vectors for $Z$;
- planar vectors in the right plane for the planar parts;
- exact rationals with numerators up to $10^6$.

Atoms stay atoms. $\Pi K$ and $\Pi^2K$ are computed as zonotopes, with each generator tagged by the set of continuous pieces it was built
from. Products of two generators are kept only if their tag sets are disjoint. True atoms may repeat. This square-free expansion is the
exact analogue of the fact that diagonals are null for non-atomic measures: the model is the multilinear part of the true $\Pi^2K$ in the
pieces. Generators are classified by direction into atoms, line parts in rich planes, and diffuse part. Support values and areas of the
classified parts are compared with the constructors' formulas in exact arithmetic.

Two pitfalls had to be removed:
- **Naive model.** If pieces may repeat, the naive zonotope test fails (85 of 264 checks): two $\Pi K$ generators sharing a planar piece $g$
  give a $\Pi^2K$ generator along $g$, which lies in a rich plane.
- **Small random rationals.** Numerators up to 9 create accidental coplanarities, which produced failures in one $n=4$ trial.
  `zono_degeneracy_diag.py` compares, for every pair, the class predicted by the types with the class read off from the direction. In 40
  small-range draws it finds 10 mismatches, all accidental: for example, a piece of $Z$ and a piece of $D_2$ whose span contains $e_1$, so
  their product lies in $E_1$. With large numerators none occur.

**Results.**
- `zono_exact.out` (seed 97531): **243 checks, 0 failures**.
  - $n=3$: C Lemma 2.1 and Prop. 2.2 pre-matching identities, 3 trials with general $s$.
  - D §6 system: $n=3$ (1 trial), $n=4$ (4 trials), $n=5$ (1 trial).
- `zono_degeneracy_diag.out` (seed 424242, more pieces): **224 checks, 0 failures**.

## 9. Reruns of the constructors' scripts (from copies in `/tmp`)

| script | result |
|---|---|
| `code_D/check_forms.py` | ALL IDENTITIES HOLD (1.4 s) |
| `code_D/verify_F3.py` | (2) κ-form = C's conditions: True; (3) multipliers agree with JSON: True; (4) 677 terms, min coefficient 2, equals stored $Q$: True; (5) 200 random points: True; VERIFIED |
| `code_D/pn_check.py` | n = 3 residuals equal C's; n = 4 prisms solve all 20 equations; κ-forms nonnegative with a $d$; ALL PASS |
| `code_D/crosscheck.py` | agreement with `code_C/p3_system.py` at 20 points: True; prism families: True |
| `code_D/q_structure.py` | degrees 2/3/4 with 45/266/366 terms; $Q_2$ as printed |
| `code_D/lp_n4.py` | default method: unfinished after 15 min; interior-point method: 20.0 s, min $-3.62\cdot10^{-11}$, 2978 positive (as reported) |
| `code_C/p3_symbolic.py` | `identity_L` all 0, `ev_minus_combination` all 0; near-cube expansions as in C's text |
| `code_C/p3_symmetric_exact.py` | the factorization of Prop. 2.4 ($-(a+4w)Q/(a+4w+4)^2$) |

## 10. Novelty

Searches (web and arXiv listings): "projection body fixed point(s)", "$\Pi^2K=cK$", "second projection body homothetic", "zonoid
generating measure atoms projection body", "Weil 1971 Projektionenkörper", Saroglou, Saroglou–Zvavitch, Ivaki, Ortega-Moreno–Schuster,
Milman–Shabelman–Yehudayoff, 2025–2026 preprints on Petty's conjecture. Findings and labels:

| item | label |
|---|---|
| Weil (Arch. Math. 1971): a polytope $P$ has $\Pi^2P$ homothetic to $P$ iff it is a linear image of a product of symmetric planar polygons and segments | **KNOWN** (as stated in Saroglou–Zvavitch 2017 §1 and Milman–Shabelman–Yehudayoff 2025 §9.2). Covers zonotopes only, not zonoids with non-atomic parts. |
| Schneider's class reduction $P(K)\ge P(\Pi K)$, equality iff $\Pi^2K$ is homothetic to $K$; (FP) $\Rightarrow$ (P2) | **KNOWN** (Schneider's book, pp. 570–571) |
| Saroglou (Adv. Appl. Math. 2015): for zonoids in $\mathbb R^3$, $\Pi^2K\subseteq8V(K)K$ with equality iff $K$ is a symmetric cylinder; $\Pi^2K\supseteq6V(K)K$ for symmetric bodies | **KNOWN.** Gives $6<c/V(K)\le8$ for zonoid solutions of (P2), with equality only for cylinders. Does not classify fixed points. (One search summary misread it as "only cylinders solve $\Pi^2K=cK$"; that is false, the ball solves it with $c/V=3\pi^2/4$.) |
| Saroglou–Zvavitch (J. Funct. Anal. 2017), Ivaki (2017/2018), Ortega-Moreno–Schuster (2021), later work on iterations of Minkowski valuations and mean section operators | **KNOWN**, all local near the ball or for other operators. Saroglou–Zvavitch: "no other description of fixed points … is known". A 2023 paper on mean section operators states that the global classification of fixed points of $\Pi^2$ is settled only for polytopes (Weil). |
| Milman–Shabelman–Yehudayoff (Invent. Math. 2025), §9.2 "Inaccessible results" | Lists the classification of $\Pi^2K=cK$ as open and inaccessible to their method; polytopes by Weil; partial results by Ivaki and Saroglou–Zvavitch. |
| Open problems: Gardner, *Geometric Tomography*, Problems 4.5, 4.6; Schneider's book, Problem 12.7 (as cited by Ivaki) | **OPEN** in the literature found |
| 2026 unrefereed preprints on Petty's conjecture ($d=3$; $d\ge4$, dated 24 September 2026; bodies of revolution) | Concern **minimizers**, not fixed points; no classification of (FP)/(P2) solutions; nothing here depends on them |
| C Lemma 4.2: prisms over zonogons satisfy $\Pi^2P=16A_0s_qP$ | **KNOWN** (special case of Weil's theorem / product formula) |
| C Lemma 2.1, C Lemma 4.1 (structure of $\Pi K$ for $(\mathcal P_n)$), C Prop. 2.2 and D §6 (finite systems) | **NEW AS FAR AS WE CAN TELL**; built from the known zonoid calculus (Paper 94 §2, §4) |
| D Lemma F3 and Theorem 5.1 (no $(\mathcal P_3)$ body satisfies $\Pi^2K=cK$) | **NEW AS FAR AS WE CAN TELL**; the certificate method (Pólya/Positivstellensatz-type certificates found by linear programming) is KNOWN as a technique |
| Consequence: (FP) with at most three atoms $\Rightarrow$ strictly convex or prism; Theorem A sharpened to $n\ge4$ | **NEW AS FAR AS WE CAN TELL** |
| C Props. 2.3, 2.4, Cor. 2.5 | **NEW AS FAR AS WE CAN TELL**, superseded |

I found no result excluding $(\mathcal P_n)$-type configurations or classifying projection-body fixed points with finitely many segment
summands.

## 11. List of fixes

1. **(moderate) D §5, combined statement.** Replace "a solution of $\Pi^2K=cK$ … finitely many atoms is strictly convex, a linear image of a
   prism, or of type $(\mathcal P_n)$ with $n\ge4$" by the three statements of §6.2: (FP) with finitely many atoms; (FP) with at most three
   atoms; for (P2), exclusions of $(\mathcal P_3)$, $(\mathcal C_n)$ and $n=1$ only.
2. (minor) C §4, "What does not carry over": delete "The finite system no longer closes on a fixed finite set of numbers" and the reason
   given; refer to D §6.
3. (minor) C §3 and the C ledger line "general finite $(\mathcal P_3)$ system has no positive solution [numerical]": now [proved] by Lemma F3;
   mark the numerics superseded. Its "Z collapses to a segment" direction is an artifact of the normalization.
4. (minor) D §1 numerical remark: the printed sides $2.6\cdot10^8$ / $3.4\cdot10^8$ are those of $16z_i+\dots=\dots+64H_iz_i/\sigma_i$. For
   $(\mathrm D''_i)/\sigma_i$ as written they are $1.29\cdot10^8$ / $2.14\cdot10^8$. The conclusion is unchanged.
5. (minor) D §1 / §4: "14-equation system" — the identity (4.1) uses 15 residuals (all three $\mathcal C_{ij}$, one redundant). Say so.
6. (minor) D §4 Remark (b): add "to leading order near the cube". The grouping differs from $8(E_{ij}+E_{kj})$ by $(4A_j-16)\mathcal D_j$,
   and the $d$-terms cancel only up to $2(c/4-16)\sum d_i$.
7. (minor) D `lp_n4.py`: set the interior-point method used for the reported run. The saved default method did not finish in 15 minutes.
8. (minor) Numbering. C and D cite version-1 numbers of Paper 94: Lemma 2.3 → Lemma 2.6, Lemma 3.2 → Lemma 4.2, Theorem 3.4 →
   Theorem 4.4. D cites "constructor B Theorem 9.1" for $(\mathcal C_n)$; in the paper this is Corollary 4.11.
9. (minor) D ledger: Theorem 5.1 "[conditional on C's Lemma 2.1 and Prop. 2.2 (unaudited)]" → [proved], with C's Lemma 2.1 and Prop. 2.2
   verified here.
10. (minor) Novelty labels for C Lemma 4.2: known in substance.

## 12. For the coordinator

1. **Accept Theorem 5.1 as proved?** In my audit, yes: C's derivation was checked by hand and by an exact discrete model, and the
   certificate was checked by an independent verifier. I did not read the blind reconstruction; compare it before upgrading.
2. **Scope.** Adopt the (FP) consequences of §6.2. A classification of (P2) solutions with finitely many atoms needs a (P2) structure
   theorem, which does not exist (§6.2 notes where the counting stops). Decide whether to attempt it or to state (P2) results only as
   exclusions.
3. **Paper 94 update.** These are proposals only; I edited nothing outside my folder.
   - Theorem A(iii) can be sharpened to $n\ge4$, and the corollary "(FP) with at most three atoms ⇒ strictly convex or prism" can be added.
   - Proposition 4.13 for $n=3$ is superseded.
   - Decide how to present the 677-term certificate (stored file plus stand-alone verifier, as in `code_D/`), and credit it with the usual
     "new as far as we can tell" label.
4. **Lemma M** now reduces to $(\mathcal P_n)$, $n\ge4$, i.e. Lemma $F_n$ for D's closed system. On the $n=4$ slice $s\equiv1$ there is
   only a floating LP solution [numerical].
5. `AUDIT.md` changed while I worked (md5 at start and end in the header); not by me.
