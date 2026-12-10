# Blind reconstruction CD — projection-body-fixed-points (N108), third and fourth passes: type (𝒫₃), Lemma F3, type (𝒫ₙ)

Curated by Paata Ivanisvili.

- Date: 2026-12-10. Role: blind reconstructor, **level 1** (statements only: `blind_statements_CD.md`, R1–R5).
- Read: `targets/ROLES.md`; `blind_statements_CD.md`; `NOTE.md`; `AUDIT.md` up to (not including) the section "Third pass";
  `paper/projection-body-fixed-points/main.tex` (Paper 94: generating measures and their decomposition, Proposition `prop:wedge`,
  Lemma `lem:rules`, Lemma `lem:nu`, Lemma `lem:linear`, Theorem `thm:structure`, Theorem A, Proposition `prop:FPP2`, Theorem `thm:face`
  and its corollary, Proposition `prop:Pn`, Lemma M); `constructor_B.md` §9; standard facts on mixed areas and projection bodies
  (Schneider's book).
- Independence: I did **not** open `constructor_C.md`, `constructor_D.md`, `code_C/`, `code_D/`, `audit_hostile_CD.md`, `code_hostile_CD/`,
  or the sections "Third pass", "Fourth pass", "Coordinator's note after the Paper 94 v2 audits" and "Launched … third and fourth passes"
  of `AUDIT.md`. All derivations, equations, certificates and code below are my own.
- No git writes. Files written: this report and `code_blind_CD/` only.

## Summary

| | Verdict | Extra hypotheses | Constants checked |
|---|---|---|---|
| **R1** structure of $\Pi K$ | **Proved.** $W=\Pi Z+2\sum_l\Pi(Z,C_l)+2\sum_{l<m}\Pi(C_l,C_m)$, i.e. $h_W(u)=\lvert(Z+C_1+C_2+C_3)\vert u^\perp\rvert-\sum_l a_l\lvert u_l\rvert$ | none; also proved for arbitrary $s_i$ (needed in R2) | $A_i$, $G_i=4J_iN_i$; general $s$: $G_i=4s_iJ_iN_i$, $A_k=a_k+4s_iw^k_j+4s_jw^k_i+4s_is_j$; numerically to $4\cdot10^{-16}$ |
| **R2** finite system | **Proved. All twelve displayed formulas agree with my independent derivation**; $d_k>0$, $\kappa_i>0$ | none | every coefficient; a thirteenth reading (total support of $\Pi^2K$ at $e_i$) is an exact consequence of the twelve; numerics |
| **R3** Lemma F3 | **Proved** by an exact positivity certificate; three different certificates, all verified in exact rational arithmetic (two of them also by a second, independent verifier) | none ($\kappa_i>0$ follows from $(L_{ij})$) | exact |
| **R4** conclusion | **Proved** (R2 + R3 + linear invariance + Proposition `prop:FPP2` + Theorem A). Every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has at most three atoms is strictly convex (no atoms) or a linear image of a prism $C\times[-1,1]$ (one to three atoms) | none | — |
| **R5** near-pencil (optional) | **Derived.** Reading the matching conditions at the atoms gives a closed system of $5n-3$ polynomial equations in $6n-2$ unknowns (claim confirmed), with $s_0,s_i,\delta_{il}$ as parameters; for $n=3$ it is exactly the system of R2; prisms solve it. Support values in non-coordinate directions **do** enter: $h_Z,h_{C_0}$ at the poles $n_i=e_3\times p_i$, and the areas $\mu_i$ of projections onto the oblique planes $p_i^\perp$ | — | structure of $\Pi K$ and all line readings numerically for $n=4,5,6$ (to $\le2\cdot10^{-9}$); for $n=4$ (one configuration) no exact certificate obtained, no interior positive solution found (§5.6) |

**Discrepancies with the statement: none.**

**Verdict (level 1, on the statements; the written proofs were not available to me): VALID** — R1–R4 independently reconstructed with
complete proofs, every displayed formula of R2 confirmed, Lemma F3 proved by exactly verified certificates; the counting claim of R5 confirmed.

**Certificate for F3:** main certificate in a $c$-free basis, invariant under permutations of $\{1,2,3\}$, multipliers of degree $\le2$
given by four closed formulas (177 multiplier terms, 31 orbits), $Q$ with **677 terms, all coefficients positive integers in $[4,3072]$**;
second certificate in the original equations with $\kappa_i$ as variables (190 multiplier terms, $Q$ with 619 terms in $[4,3072]$); third
certificate from the general $(\mathcal P_n)$ code at $n=3$ (161 multiplier terms, $Q$ with 663 terms, minimum coefficient 4).

---

## 0. Conventions and standard facts

Notation as in the statement; all bodies are origin-symmetric. $I_v:=[-v,v]$, $I_i:=I_{e_i}$. For $u\neq0$,
$h_{\Pi L}(u)=|u|\,|L|u^\perp|$ ($|\cdot|$ = area). The mixed projection body $\Pi(X,Y)$ has $h_{\Pi(X,Y)}(u)=|u|\,V(X|u^\perp,Y|u^\perp)$
($V$ = planar mixed area), so $\Pi(X_1+\dots+X_m)=\sum_l\Pi X_l+2\sum_{l<m}\Pi(X_l,X_m)$.

- **(F1) Planar mixed areas.** For a symmetric planar convex $Q$ and $y\neq0$ in its plane, $V(Q,I_y)=2|y|\,h_Q(n_y)$ with $n_y$ the unit
  vector of the plane orthogonal to $y$, and $V(I_y,I_{y'})=2|\det(y,y')|$. Hence, for unit $y_l$ and $\alpha_l\ge0$,
  $$|Q+\textstyle\sum_l\alpha_lI_{y_l}|=|Q|+4\sum_l\alpha_lh_Q(n_{y_l})+4\sum_{l<m}\alpha_l\alpha_m|\det(y_l,y_m)|.$$
- **(F2)** For symmetric $X$ and $v\in\mathbb R^3$: $h_{\Pi(X,I_v)}(u)=2h_X(v\times u)$ (for $|u|=1$, $|v|u^\perp|\,n=\pm u\times v$ where $n\perp v|u^\perp$
  in $u^\perp$; then (F1)). In particular $2\Pi(X,I_i)=4J_i(X|E_i)\subset E_i$; for symmetric bodies the orientation of $J_i$ is irrelevant.
- **(F3)** For planar $Q$ with unit normal $n$: $\Pi Q=|Q|\,I_n$. For a zonotope: $\Pi\sum_lI_{y_l}=4\sum_{l<m}I_{y_l\times y_m}$.
- **(F4)** If $C\subset E_j$ and $i\neq j$, then $C|E_i=h_C(e_k)\,I_k$ ($\{i,j,k\}=\{1,2,3\}$). For $x$ in a plane $E$, $h_{X|E}(x)=h_X(x)$.
- **(F5) Generating measures** (Paper 94 §2). $\mu$ is uniquely determined by $Z(\mu)$, and so is the decomposition into atoms, non-atomic
  parts on great circles, and the part charging no great circle. $\Pi(Z(\mu),Z(\mu'))=Z(\mu\wedge\mu')$, where $\mu\wedge\mu'$ is (a constant
  times) the image of $|u\times v|\,d\mu(u)\,d\mu'(v)$ under $(u,v)\mapsto\pm(u\times v)/|u\times v|$ (Proposition `prop:wedge`). By Fubini,
  $(\mu\wedge\mu')(n^\perp)=c\iint\mathbf 1\{n\in\mathrm{span}(u,v)\}|u\times v|\,d\mu\,d\mu'$, hence:
  **(a)** if $\mu$ charges no great circle and $\mu'$ has no atoms, $\mu\wedge\mu'$ charges no great circle (for fixed $v\neq\pm n$ the set of
  admissible $u$ is a great circle; $v=\pm n$ is $\mu'$-null);
  **(b)** if $\mu,\mu'$ are non-atomic and carried by two different great circles $E\neq E'$, $\mu\wedge\mu'$ charges no great circle (for fixed
  $u\in E$ the admissible $v\in E'$ form at most one antipodal pair, unless $\mathrm{span}(n,u)=E'$, which forces $u\in E\cap E'$, a $\mu$-null set).
  A planar zonoid is strictly convex iff its generating measure has no atoms; $Z(\mu)$ is full-dimensional iff $\mu$ is not carried by a great circle.
- **(F6) Linear maps.** $\Pi(AL)=|\det A|\,A^{-T}\Pi L$, hence $\Pi^2(AL)=|\det A|\,A\,\Pi^2L$: the relation $\Pi^2L=cL$ is $GL(3)$-invariant
  ($c\mapsto|\det A|c$), and linear maps preserve atoms, great circles, non-atomic line parts and diffuse parts (Lemma `lem:linear`).

## 1. R1 — structure of $\Pi K$

**Proposition (general $s_i$).** Let $K=Z+C_1+C_2+C_3+\sum_is_iI_i$ be as in the setting with arbitrary $s_i>0$, $N_i=Z|E_i+C_i$. Then
$$\Pi K=W+\sum_iG_i+\sum_kA_kI_k,\qquad G_i=4s_iJ_iN_i,\qquad A_k=a_k+4s_iw^k_j+4s_jw^k_i+4s_is_j,$$
$$W=\Pi Z+2\sum_l\Pi(Z,C_l)+2\sum_{l<m}\Pi(C_l,C_m),\qquad h_W(u)=|u|\,\big|(Z+C_1+C_2+C_3)|u^\perp\big|-\sum_la_l|u_l| .$$
$W$ is a full-dimensional zonoid whose generating measure charges no great circle; $G_i\subset E_i$ is a strictly convex 2-dimensional
planar zonoid with non-atomic generating measure on $E_i$; $A_k>0$. For $s_i=1$: $A_i=a_i+4w^i_j+4w^i_k+4$ and $G_i=4J_iN_i$, as stated.

*Proof.* Put $X=Z+C_1+C_2+C_3$, $S=\sum_is_iI_i$; then $\Pi K=\Pi X+2\sum_is_i\Pi(X,I_i)+\Pi S$.
1. $\Pi S=\sum_k4s_is_jI_k$ by (F3), since $e_i\times e_j=\pm e_k$.
2. By (F2), $2s_i\Pi(X,I_i)=4s_iJ_i(X|E_i)$, and by (F4) $X|E_i=N_i+w^j_kI_k+w^k_jI_j$. As $J_iI_k=I_j$, $J_iI_j=I_k$:
   $2s_i\Pi(X,I_i)=G_i+4s_iw^j_kI_j+4s_iw^k_jI_k$. So the term with index $i$ adds $4s_i\,h_{C_m}(e_l)$ to the atom at $e_m$ ($m\ne i$, $l$ the third index).
3. $\Pi X=\Pi Z+\sum_l\Pi C_l+2\sum_l\Pi(Z,C_l)+2\sum_{l<m}\Pi(C_l,C_m)=W+\sum_la_lI_l$ by (F3).

Collecting the atoms at $e_k$: $a_k$ (step 3) $+4s_iw^k_j$ (step 2, index $i$) $+4s_jw^k_i$ (index $j$) $+4s_is_j$ (step 1) $=A_k$. The formula
for $h_W$ is $h_{\Pi X}-\sum_lh_{\Pi C_l}$. Measures: $W=Z(\mu_Z\wedge\mu_Z+2\sum_l\mu_Z\wedge\mu_{C_l}+2\sum_{l<m}\mu_{C_l}\wedge\mu_{C_m})$ charges no
great circle by (F5a) and (F5b), and $W\supseteq\Pi Z$ is full-dimensional. The generating measure of $Z|E_i$ is the image of $\mu_Z$ under the
radial projection to $E_i$ (weighted by $|v|E_i|$); its fibres over points of $E_i$ are half great circles through $\pm e_i$, which are
$\mu_Z$-null, so it has no atoms; nor has $\mu_{C_i}$. So $G_i$ is strictly convex, generated by continuous mass on $E_i$, and 2-dimensional
($N_i\supseteq C_i$). By uniqueness of the decomposition (F5), the atoms of $\Pi K$ are $\pm e_k$ with weights $A_k$, its line parts are the
$G_i$ on $E_i$ and $W$ is its diffuse part: $\Pi K$ is of type $(\mathcal P_3)$ with the same atoms and circles (normalize $A_k$ to 1 by a
diagonal map). $\square$

*Constants.* The factor 4 in $G_i$ is $2$ (expansion of $\Pi(X+S)$) times $2$ (from (F2)); the atom formula is the statement's $A_i$.
Numerically (§6): decomposition with $s=1$ to $3.9\cdot10^{-16}$ and $5.9\cdot10^{-16}$, with random $s$ to $4.3\cdot10^{-16}$.

## 2. R2 — the finite system

Assume $\Pi^2K=cK$ ($s_i=1$). Note $\nu_{ij}=z_j+w^i_j=h_{N_i}(e_j)$ ($e_j\in E_i$, so $h_{Z|E_i}(e_j)=z_j$). Apply R1 with general $s$ to
$K'=\Pi K$: $Z'=W$, $C'_i=G_i$, $s'_i=A_i$, and
$$a'_i=|G_i|=16\zeta_i,\qquad w'^i_j=h_{G_i}(e_j)=4h_{N_i}(J_i^{-1}e_j)=4h_{N_i}(e_k)=4\nu_{ik}\quad(J_i^{-1}e_j=\pm e_k).$$
So $\Pi^2K=W'+\sum_iG'_i+\sum_kA'_kI_k$ with $G'_i=4A_iJ_i(W|E_i+G_i)$,
$A'_k=16\zeta_k+4A_iw'^k_j+4A_jw'^k_i+4A_iA_j=16\zeta_k+16A_i\nu_{ki}+16A_j\nu_{kj}+4A_iA_j$, and $W'=\Pi W+2\sum\Pi(W,G_l)+2\sum_{l<m}\Pi(G_l,G_m)$
with $h_{W'}(u)=|u|\,|(W+G_1+G_2+G_3)|u^\perp|-\sum_l16\zeta_l|u_l|$. Since R1 applies to $\Pi K$, these are the atoms, line parts and diffuse
part of $\Pi^2K$; comparing with $cK=cZ+\sum cC_i+\sum cI_i$ (uniqueness, F5):
$$\text{atoms: }A'_i=c;\qquad\text{lines: }P_i:=W|E_i+G_i=\sigma_iJ_iC_i;\qquad\text{diffuse: }W'=cZ .$$

**$(A_i)$.** $A'_i=c$ with indices renamed: $c=16\zeta_i+16(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k$. *Agrees with the statement.* (Geometrically
$c=|F(\Pi K,e_i)|$: the face of $\Pi K$ with normal $e_i$ is $G_i+A_jI_j+A_kI_k$, and (F1) with $h_{G_i}(e_k)=4\nu_{ij}$, $h_{G_i}(e_j)=4\nu_{ik}$.)

**$(L_{ij})$.** Support of $P_i=\sigma_iJ_iC_i$ at $e_k\in E_i$. Right: $\sigma_ih_{C_i}(J_i^{-1}e_k)=\sigma_iw^i_j$. Left: $h_W(e_k)+h_{G_i}(e_k)=h_W(e_k)+4\nu_{ij}$,
and $h_W(e_k)=|X|E_k|-a_k$ with $X|E_k=N_k+w^i_jI_j+w^j_iI_i$ (F4), so by (F1) (in $E_k$ the normal of $I_j$ is $e_i$ and vice versa)
$$h_W(e_k)=d_k+4w^i_j\nu_{ki}+4w^j_i\nu_{kj}+4w^i_jw^j_i .$$
Hence $\sigma_iw^i_j=d_k+4w^i_j(\nu_{ki}+w^j_i+1)+4w^j_i\nu_{kj}+4z_j$, and $\nu_{ki}+w^j_i+1=H_i$, so with $\kappa_i=\sigma_i-4H_i$:
$\kappa_iw^i_j=d_k+4w^j_i\nu_{kj}+4z_j$. *Agrees with the statement.*

**$(D_i)$.** $h_{W'}(e_i)=cz_i$, and $h_{W'}(e_i)=|(W+\sum_lG_l)|E_i|-16\zeta_i$ with
$(W+\sum_lG_l)|E_i=P_i+G_j|E_i+G_k|E_i=\sigma_iJ_iC_i+4\nu_{ji}I_k+4\nu_{ki}I_j$ (F4: $h_{G_j}(e_k)=w'^j_k=4\nu_{ji}$). With
$h_{J_iC_i}(e_j)=w^i_k$, $h_{J_iC_i}(e_k)=w^i_j$ and (F1): $|\cdot|=\sigma_i^2a_i+16\sigma_i(\nu_{ki}w^i_j+\nu_{ji}w^i_k)+64\nu_{ki}\nu_{ji}$, so
$cz_i=\sigma_i^2a_i-16\zeta_i+16\sigma_i(\nu_{ki}w^i_j+\nu_{ji}w^i_k)+64\nu_{ki}\nu_{ji}$. *Agrees with the statement.*

**Positivity.** $a_i>0$, $w^i_j>0$ ($C_i$ is 2-dimensional in $E_i\ni e_j$), $z_i>0$ ($Z$ full-dimensional), $c>0$, and
$d_k=|Y_k+C_k|-|C_k|=|Y_k|+2V(Y_k,C_k)>0$ since $Y_k=Z|E_k$ is 2-dimensional. Then $(L_{ij})$ gives $\kappa_iw^i_j>0$, so $\kappa_i>0$.

**Cross-check by a thirteenth reading.** $h_{\Pi^2K}(e_i)=|\Pi K|E_i|=cH_i$, with $\Pi K|E_i=P_i+(A_j+4\nu_{ki})I_j+(A_k+4\nu_{ji})I_k$, i.e.
$$T_i:\ \sigma_i^2a_i+4(A_j+4\nu_{ki})\sigma_iw^i_j+4(A_k+4\nu_{ji})\sigma_iw^i_k+4(A_j+4\nu_{ki})(A_k+4\nu_{ji})=4A_i\sigma_iH_i .$$
With $\kappa_i$ as variables and $E_i:=c-4A_i\sigma_i$, exactly (`check_identities.py`, "ALL OK"):
$T_i=E_i-A_i-D_i+(z_i+w^j_i+w^k_i)E_i-w^j_iE_j-w^k_iE_k+4A_j(L_{ij}-L_{ji})+4A_k(L_{ik}-L_{ki})$ (equations written as left minus right side).
So an independently derived reading is implied by the twelve displayed equations: a consistency check of all constants.

Numerically (§6): the left side of $(L_{ij})$ before imposing (P2), $h_{P_i}(e_k)=d_k+4w^j_i\nu_{kj}+4z_j+4H_iw^i_j$, to machine precision;
$|\Pi K|E_i|$ direct vs structure to $2$–$7\cdot10^{-9}$; the face of $\Pi K$ at $e_i$ and its area (= right side of $(A_i)$) as predicted.

## 3. R3 — Lemma F3

**Theorem.** The twelve equations of R2 have no solution with $c,a_i,w^i_j,z_i,d_i>0$.

*Proof.* Suppose there is one; set $\sigma_i=c/(4A_i)$, $\kappa_i=\sigma_i-4H_i$; by $(L_{ij})$, $\kappa_i>0$. Consider the polynomials in the 18
variables $a_i,w^i_j,z_i,d_i,\kappa_i$, with $\sigma_i:=\kappa_i+4H_i$ (and $A_i,H_i,\nu_{ij},\zeta_i=a_i+d_i$ as in the statement):
$$\begin{aligned}
D^*_i&:=\sigma_ia_i(\kappa_i+4w^j_i+4w^k_i+4)+16\sigma_i(w^k_iw^i_j+w^j_iw^i_k)+64w^k_iw^j_i-16a_i-16d_i-16\kappa_iz_i-64z_i,\\
K_i&:=4A_i\sigma_i-16\zeta_i-16(A_j\nu_{ij}+A_k\nu_{ik})-4A_jA_k,\\
L_{ij}&:=\kappa_iw^i_j-d_k-4w^j_i\nu_{kj}-4z_j,\\
C_{ij}&:=A_i\sigma_i-A_j\sigma_j\quad(\text{all six ordered pairs; }C_{ji}=-C_{ij}).
\end{aligned}$$
All vanish at the putative solution: $L_{ij}$ is $(L_{ij})$; $K_i$ is $(A_i)$ with $c=4A_i\sigma_i$; $C_{ij}=(c-c)/4$; and
$D^*_i=-\big[(D_i)-z_i\,(c-4A_i\sigma_i)\big]$ (exact identity, `check_identities.py` part (1)). With the multipliers
$$\begin{aligned}
\lambda[D^*_i]&=8A_i,\\
\lambda[K_i]&=-4a_i(w^j_i+w^k_i)-a_j(\sigma_j+4)-a_k(\sigma_k+4)-8d_i+4(\kappa_j+4)w^j_k+4(\kappa_k+4)w^k_j,\\
\lambda[L_{ij}]&=-16\kappa_jA_j+64d_k-256\,(1+w^i_j+w^j_k+w^k_i),\\
\lambda[C_{ij}]&=4a_j\sigma_j+16a_j(1+w^i_k)+16d_i+16\kappa_kw^k_i+64w^i_jw^j_k+64w^i_k\qquad(k\text{ the third index}),
\end{aligned}$$
one has the polynomial identity
$$\sum_i\lambda[D^*_i]D^*_i+\sum_i\lambda[K_i]K_i+\sum_{i\neq j}\lambda[L_{ij}]L_{ij}+\sum_{i\neq j}\lambda[C_{ij}]C_{ij}=Q,$$
where $Q$ has **677 monomials, all with positive integer coefficients between 4 and 3072**. At the positive point the left side is $0$ and
$Q>0$: contradiction. $\square$

*Size.* Multipliers of degree $\le2$, 177 multiplier terms in total (31 orbits under permutations of $\{1,2,3\}$); $Q$ of degree $\le5$.
Full multipliers and $Q$: `code_blind_CD/cert_red_sym.txt`.

**Exact verification** (three independent checks):
1. `exact_basis_cert.py` (computer algebra in rational arithmetic, basis polynomials built in `lp_basis.py` from `system.py`):
   ```
   Q terms: 677  negative coefficients: 0  min coeff: 4  Q==0: False
   EXACTLY VERIFIED
   ```
2. `verify_independent.py`: the twelve equations **re-typed directly from the displayed formulas of the statement**, polynomials as
   dictionaries of exact fractions (no computer algebra system), $D^*_i,K_i,C_{ij}$ formed from them, multipliers parsed from the files;
   checks (1) $Q=\sum\lambda_rP_r$ has only nonnegative coefficients and is nonzero, (2) it equals the $Q$ printed in the file, (3) the
   identity at random rational points:
   ```
   cert_kappa_2.txt: multipliers for ['A1', 'A2', 'A3', 'D1', 'D2', 'D3', 'E1', 'E2', 'E3', 'L12', 'L13', 'L21', 'L23', 'L31', 'L32']
      Q has 619 terms; min coefficient 4; max 3072; (1) nonnegative & nonzero: True; (2) equals printed Q: True; (3) random-point identity: True
   cert_red_sym.txt: multipliers for ['C12', 'C13', 'C21', 'C23', 'C31', 'C32', 'Dst1', 'Dst2', 'Dst3', 'K1', 'K2', 'K3', 'L12', 'L13', 'L21', 'L23', 'L31', 'L32']
      Q has 677 terms; min coefficient 4; max 3072; (1) nonnegative & nonzero: True; (2) equals printed Q: True; (3) random-point identity: True
   INDEPENDENT EXACT VERIFICATION: PASSED
   ```
3. `closed_form_multipliers.py`: the four closed formulas displayed above reproduce the file's multipliers exactly:
   ```
   (1) closed-form multipliers coincide with the file: True
   (2) Q: 677 terms, min coefficient 4, max 3072, all positive: True, equals file Q: True
   total number of multiplier terms: 177
   ```

**Second certificate (original equations, $\kappa_i$ as variables).** Variables $c,a,w,z,d,\kappa$ (19); polynomials
$E_i:=c-4A_i(\kappa_i+4H_i)$ (definition of $\kappa_i$), $(A_i)$, $(L_{ij})$, $(D_i)$ with $\sigma_i=\kappa_i+4H_i$ (15 in all); multipliers of
degree $\le2$, 190 multiplier terms; $Q$ with 619 terms, coefficients integers in $[4,3072]$ (`cert_kappa_2.txt`, from `lp_search.py kappa 2`
and `rationalize_verify.py kappa 2`; verified exactly by both verifiers, output above). Its variables include $c$, so it proves R3 directly
in the form stated.

**Third certificate.** The general $(\mathcal P_n)$ equations of §5, specialized to $n=3$ and built from my general-$n$ formulas (a separate
code path), with the analogous $c$-free basis: 161 multiplier terms, $Q$ with 663 terms, minimum coefficient 4, exactly verified
(`pn_lp.py 3 2` → `pn_cert_n3_deg2_std.txt`).

**Remarks.**
- *Minimality (linear-programming evidence; not needed for the proof).* With multipliers of degree $\le1$ the LP is infeasible. At degree 2
  it is infeasible as soon as any one of the four families $D^*,K,L,C$ is removed (for the removal of $L$ the solver reports primal
  infeasibility without a final status); in particular the certificate uses that the three atom equations share one value of $c$.
- *Negative control.* An LP in the original cleared rational form returned a floating-point "solution" using only the atom and diffuse
  equations; exact rationalization gave a $Q$ with 1398 terms and two coefficients $-4$, so it is **not** a certificate
  (`negative_control_FAILED_orig_lp_output.txt`). This had to fail: the six equations $(A_i),(D_i)$ alone have positive solutions —
  `subsystem_AD.py` finds $c=238.114$, $a=(0.0815,0.0288,0.2458)$, $w^1_2=0.1238$, $w^1_3=0.2156$, $w^2_1=0.1164$, $w^2_3=0.6753$,
  $w^3_1=0.2132$, $w^3_2=0.1063$, $z=(0.1242,0.0978,0.3709)$, $d=(0.0295,0.2544,1.5481)$ with relative residuals $\le1.2\cdot10^{-16}$ for
  $(A_i),(D_i)$, while the $(L_{ij})$ are violated (relative residuals from $-0.49$ to $0.02$). So the line equations are essential, and
  floating-point output was never accepted without exact verification.
- *Mechanism near the cube.* The cube ($c=64$, all other variables $0$) is a boundary solution with $\kappa=0$. Give $a,w,\kappa$ weight 1 and
  $z,d$ weight 2. The lowest-weight parts are $K_i^0$: $\kappa_i=a_j+a_k+4w^j_k+4w^k_j$; $L_{ij}^0$: $\kappa_iw^i_j=d_k+4w^j_iw^k_j+4z_j$;
  $D^{*0}_i$: $8a_i\kappa_i+32a_i(w^j_i+w^k_i)+64(w^k_iw^i_j+w^j_iw^i_k+w^k_iw^j_i)=16d_i+64z_i$. Then $\sum_iD^{*0}_i-8\sum_{i\neq j}L^0_{ij}$,
  after substituting $K^0_i$, equals
  $$16\sum_{i<j}a_ia_j+24\sum_ia_i\sum_{p\neq i,\,q\neq p}w^p_q+64\sum_{(p,q,r)\text{ distinct}}w^p_qw^q_r$$
  ($d$ and $z$ cancel; 21 terms, `leading_order.py`), which is positive. So there are no positive solutions near the cube; the exact
  certificate is a global version of this (at the cube, $\lambda[D^*_i]\to32$ and $\lambda[L_{ij}]\to-256=-8\cdot32$).

## 4. R4 — conclusion

**Theorem.** (a) No convex body of type $(\mathcal P_3)$ satisfies $\Pi^2K=cK$ for any $c>0$. (b) None satisfies $\Pi K=TK$ for any
$T\in GL(3)$. (c) Let $K\subset\mathbb R^3$ be a convex body with $\Pi K=TK$ for some $T\in GL(3)$ whose generating measure has at most three
atoms. Then $K$ is strictly convex (exactly when there are no atoms) or a linear image of a prism $C\times[-1,1]$ with $C$ a centrally
symmetric planar convex body (exactly when there are one, two or three atoms).

*Proof.* (a) Type $(\mathcal P_3)$ and the relation $\Pi^2K=cK$ are $GL(3)$-invariant (F6), so we may assume the normalized form of the
setting with $s_i=1$ (diagonal maps). R2 then produces a solution of the twelve equations with all variables positive, contradicting R3.
(b) If $\Pi K=TK$, then $\Pi^2K=cK$ with $c=|\Pi K|/|K|$ (Proposition `prop:FPP2`: Petty's functional $P(L)=|\Pi L|\,|L|^{-2}$ is
$GL(3)$-invariant, so $P(\Pi K)=P(TK)=P(K)$ is the equality case of Schneider's inequality $P(\Pi K)\le P(K)$; hence $\Pi^2K$ is homothetic to
$K$, and both are origin-symmetric). Apply (a).
(c) $K=T^{-1}\Pi K$ is a zonoid with finitely many atoms, so Theorem A applies: exactly one of (i) $K$ strictly convex, (ii) $K$ a linear image
of a prism, (iii) $\mu_d\neq0$, $n\ge3$ atoms, $\mu_\ell$ charging exactly the $n$ great circles through pairs of atoms (each with non-atomic
mass), near-pencil configuration $(\mathcal P_n)$. With at most three atoms, (iii) forces $n=3$ with three non-collinear atoms; after a linear
map sending them to $\pm e_1,\pm e_2,\pm e_3$ this is exactly the setting of the statement ($Z=Z(\mu_d)\neq\{0\}$ charging no great circle,
$C_i=Z(\mu_\ell|_{E_i})$ 2-dimensional and strictly convex since $\mu_\ell|_{E_i}\neq0$ has no atoms), which (b) excludes. Case (i) means
$\mu=\mu_d$ (no atoms); a prism has at least one atom. $\square$

*Scope.* (c) is a statement about (FP); for (P2) only (a) is proved here, since Theorem A is formulated for (FP). Nothing is claimed about
which strictly convex bodies solve (FP).

## 5. R5 — the general near-pencil $(\mathcal P_n)$

### 5.1 Setting
Atoms $\pm e_3$ and $\pm p_1,\dots,\pm p_{n-1}\in E_3=e_3^\perp$; rich circles $E_3$ and $m_i=\mathrm{span}(e_3,p_i)$. After a linear map,
$e_3\perp E_3$ and $|p_i|=1$. $K=Z+C_0+\sum_iD_i+s_0I_{e_3}+\sum_is_iI_{p_i}$ with $Z$ diffuse, $C_0\subset E_3$ and
$D_i\subset\mathrm{span}(e_3,p_i)$ strictly convex 2-dimensional planar zonoids. Poles $n_i:=e_3\times p_i\in E_3$;
$\delta_{il}:=|\det(p_i,p_l)|=|\langle n_i,p_l\rangle|$.

Unknowns: $c$; $a_0=|C_0|$, $z_3=h_Z(e_3)$, $\zeta_0=|Z|E_3+C_0|$; for each $i$: $b_i=|D_i|$, $g_i=h_{C_0}(n_i)$, $t_i=h_{D_i}(e_3)$,
$r_i=h_{D_i}(p_i)$, $y_i=h_Z(n_i)$, $\mu_i=|M_i|$ with $M_i:=(Z+\sum_{l\neq i}D_l)|p_i^\perp$.
Derived: $A_0=|C_0+\sum s_iI_{p_i}|=a_0+4\sum_is_ig_i+4\sum_{i<l}s_is_l\delta_{il}$; $A_i=|D_i+s_0I_{e_3}+s_iI_{p_i}|=b_i+4s_0r_i+4s_it_i+4s_0s_i$;
$H_0=h_K(e_3)=z_3+\sum_lt_l+s_0$; $H_i=h_K(n_i)=y_i+g_i+\sum_{l\neq i}\delta_{il}(r_l+s_l)$; $h_{M_i}(e_3)=z_3+\sum_{l\neq i}t_l$;
$h_{M_i}(n_i)=y_i+\sum_{l\neq i}\delta_{il}r_l$ (since $h_{D_l}(n_i)=|\langle n_i,p_l\rangle|\,r_l$); $\sigma_0=c/(4A_0)$, $\sigma_i=c/(4A_i)$,
$\kappa_0=\sigma_0-4H_0$, $\kappa_i=\sigma_i-4H_i$, $d_0=\zeta_0-a_0$.

### 5.2 Structure of $\Pi K$
As in R1, using $2s_0\Pi(X,I_{e_3})=4s_0J_3(X|E_3)$ with $D_i|E_3=r_iI_{p_i}$, $J_3I_{p_i}=I_{n_i}$; $2s_i\Pi(X,I_{p_i})=4s_iJ_{p_i}(X|p_i^\perp)$ with
$C_0|p_i^\perp=g_iI_{n_i}$, $D_i|p_i^\perp=t_iI_{e_3}$, $J_{p_i}I_{e_3}=I_{n_i}$, while $D_l|p_i^\perp$ ($l\neq i$) is 2-dimensional; and
$\Pi S=4s_0\sum_is_iI_{n_i}+4\sum_{i<l}s_is_l\delta_{il}I_{e_3}$:
$$\Pi K=W+G_0+\sum_iG_i+A_0I_{e_3}+\sum_iA_iI_{n_i},\qquad G_0=4s_0J_3(Z|E_3+C_0),\qquad G_i=4s_iJ_{p_i}M_i\subset p_i^\perp=\mathrm{span}(e_3,n_i),$$
$W=\Pi Z+2\Pi(Z,C_0)+2\sum\Pi(Z,D_i)+2\sum\Pi(C_0,D_i)+2\sum_{i<l}\Pi(D_i,D_l)$ (diffuse by F5). **The other $D_l$ ($l\ne i$) enter $G_i$
through their oblique projections.** $\Pi K$ is again of type $(\mathcal P_n)$ (off-circle atom $e_3$, atoms $n_i\in E_3$), and $\Pi^2K$ has atoms
at $\pm e_3$ and $\pm e_3\times n_i=\mp p_i$ and line parts on $E_3$ and on $n_i^\perp=\mathrm{span}(e_3,p_i)$.

### 5.3 Matching conditions of $\Pi^2K=cK$
By the structure formula for $\Pi K$ and uniqueness:
- atoms: $|G_0+\sum_iA_iI_{n_i}|=cs_0$, $\ |G_i+A_0I_{e_3}+A_iI_{n_i}|=cs_i$;
- line parts: $W|E_3+G_0=\sigma_0J_3C_0$ on $E_3$; $\ (W+\sum_{l\neq i}G_l)|n_i^\perp=\sigma_iJ_{n_i}D_i$ on $\mathrm{span}(e_3,p_i)$;
- diffuse part: $\Pi W+2\Pi(W,G_0)+2\sum\Pi(W,G_i)+2\sum\Pi(G_0,G_i)+2\sum_{i<l}\Pi(G_i,G_l)=cZ$.

The line conditions are identities between planar bodies, hence infinitely many scalar conditions.

### 5.4 The finite system
Reading each line condition at the atoms lying on its circle ($E_3$ at $p_m$; $\mathrm{span}(e_3,p_i)$ at $e_3$ and at $p_i$), and the diffuse
condition at the poles $e_3$ and $n_m$, with (F1):
$$\begin{aligned}
(A_0)\quad& cs_0=16s_0^2\zeta_0+16s_0\textstyle\sum_iA_i(y_i+g_i)+4\sum_{i<l}\delta_{il}A_iA_l\\
(A_i)\quad& cs_i=16s_i^2\mu_i+16s_iA_0h_{M_i}(e_3)+16s_iA_ih_{M_i}(n_i)+4A_0A_i\\
(L_{0,m})\quad& \kappa_0g_m=\mu_m-\textstyle\sum_{i\neq m}\delta_{im}b_i+4t_mh_{M_m}(n_m)+4s_0y_m\\
(L_{i,e_3})\quad& \kappa_ir_i=d_0+4\textstyle\sum_{l\neq i}r_l(y_l+g_l)+4\sum_{l<m;\,l,m\neq i}\delta_{lm}r_lr_m+4\sum_{l\neq i}s_l\big(y_l+\sum_{m\neq l,i}\delta_{lm}r_m\big)\\
(L_{i,p_i})\quad& \kappa_it_i=\mu_i-\textstyle\sum_{l\neq i}\delta_{il}b_l+4g_ih_{M_i}(e_3)+4\sum_{l\neq i}s_l\delta_{il}\big(z_3+\sum_{m\neq l,i}t_m\big)\\
(D_0)\quad& cz_3=\sigma_0^2a_0-16s_0^2\zeta_0+16\sigma_0\textstyle\sum_is_ih_{M_i}(e_3)\,g_i+64\sum_{i<l}\delta_{il}s_is_lh_{M_i}(e_3)h_{M_l}(e_3)\\
(D_m)\quad& cy_m=\sigma_m^2b_m+16\sigma_ms_0(y_m+g_m)r_m+16\sigma_ms_mh_{M_m}(n_m)t_m+64s_0s_m(y_m+g_m)h_{M_m}(n_m)-16\textstyle\sum_{i\neq m}\delta_{im}s_i^2\mu_i
\end{aligned}$$
Count: $1+(n-1)+3(n-1)+1+(n-1)=5n-3$ equations; unknowns $c,a_0,z_3,\zeta_0$ and six per $i$: $6n-2$. **The claim is confirmed.**

Derivation of the non-obvious terms. $h_W(u)=|X|u^\perp|-a_0|u_3|-\sum_ib_i|\langle u,n_i\rangle|$.
- At $p_m$: $X|p_m^\perp=M_m+g_mI_{n_m}+t_mI_{e_3}$, so $h_W(p_m)=\mu_m+4g_mh_{M_m}(e_3)+4t_mh_{M_m}(n_m)+4g_mt_m-\sum_{i\neq m}\delta_{im}b_i$; with
  $h_{G_0}(p_m)=4s_0(y_m+g_m)$, right side $\sigma_0h_{C_0}(J_3^{-1}p_m)=\sigma_0g_m$ and $4H_0g_m=4g_m(h_{M_m}(e_3)+t_m+s_0)$ this gives $(L_{0,m})$.
- At $e_3$: $X|E_3=Z|E_3+C_0+\sum_lr_lI_{p_l}$, so $h_W(e_3)=d_0+4\sum_lr_l(y_l+g_l)+4\sum_{l<m}\delta_{lm}r_lr_m$; $h_{G_l}(e_3)=4s_lh_{M_l}(n_l)$; right side
  $\sigma_ih_{D_i}(J_{n_i}^{-1}e_3)=\sigma_ir_i$; subtracting $4H_ir_i$ gives $(L_{i,e_3})$.
- At $p_i$: for $l\neq i$, $h_{G_l}(p_i)=\delta_{il}h_{G_l}(n_l)=4s_l\delta_{il}h_{M_l}(e_3)$; right side $\sigma_it_i$; subtracting $4H_it_i$ gives $(L_{i,p_i})$.
- $(A_i)$: $|G_i|=16s_i^2\mu_i$, $h_{G_i}(n_i)=4s_ih_{M_i}(e_3)$, $h_{G_i}(e_3)=4s_ih_{M_i}(n_i)$. $(A_0)$: $|G_0|=16s_0^2\zeta_0$, $h_{G_0}(p_i)=4s_0(y_i+g_i)$.
- $(D_0)$: $h_{W''}(e_3)=|(W+G_0+\sum G_i)|E_3|-|G_0|$ with $(W+G_0)|E_3=\sigma_0J_3C_0$ and $G_i|E_3=4s_ih_{M_i}(e_3)I_{n_i}$.
  $(D_m)$: $h_{W''}(n_m)=|(W+G_0+\sum G_i)|n_m^\perp|-\sum_{i\neq m}\delta_{im}|G_i|$ with $(W+\sum_{i\neq m}G_i)|n_m^\perp=\sigma_mJ_{n_m}D_m$,
  $G_0|n_m^\perp=4s_0(y_m+g_m)I_{p_m}$, $G_m|n_m^\perp=4s_mh_{M_m}(n_m)I_{e_3}$.

### 5.5 Answers to the questions of R5
1. **Finite?** Yes: these readings form a closed system; no other unknowns appear. Other readings bring new unknowns (e.g. $E_3$ read at
   $n_m$ involves $h_{C_0}(p_m)$, $h_Z(p_m)$ and $|X|n_m^\perp|$), so the finite system is a set of necessary conditions only.
2. **Non-coordinate directions: yes, they enter**, in two ways. (a) The support values $y_i=h_Z(n_i)$, $g_i=h_{C_0}(n_i)$ at the poles
   $n_i=e_3\times p_i$. After normalizing $p_1=e_1$, $p_2=e_2$ (a linear map fixing $e_3$), $n_1=e_2$ and $n_2=-e_1$ are coordinate directions,
   but for $n\ge4$ the poles $n_3,\dots,n_{n-1}$ are not (at most two of $n-1\ge3$ directions in a plane are coordinate directions). They are,
   however, natural: the $n_i$ are the atoms of $\Pi K$. (b) The areas $\mu_i$ of projections onto the oblique planes $p_i^\perp$. They contain
   mixed areas of the 2-dimensional oblique projections $D_l|p_i^\perp$ ($l\neq i$), which are not determined by finitely many support values;
   in the system these mixed areas occur only through the $n-1$ unknowns $\mu_i$. For $n=3$, $D_l|p_i^\perp=D_l$ ($D_l$ lies in $p_i^\perp$), $\mu_i$
   is a coordinate area $\zeta$, and no non-coordinate quantity is left.
3. **Parameters.** $\delta_{il}$ and $s_0,s_i$ enter as parameters. After normalizing $p_1=e_1$, $p_2=e_2$, $s_0=s_1=s_2=1$, there remain
   $2n-6$ of them (directions of $p_3,\dots,p_{n-1}$ and $s_3,\dots,s_{n-1}$); in a non-existence proof they are further unknowns.
4. **Prisms solve the system.** $Z=0$, $D_i=0$ ($b_i=t_i=r_i=y_i=\mu_i=z_3=0$, $\zeta_0=a_0$), $C_0$ arbitrary, $c=16s_0A_0$: then $A_i=4s_0s_i$,
   $\sigma_0=4s_0=4H_0$ so $\kappa_0=0$, and $(A_0)$ reads $16s_0^2A_0=16s_0^2(a_0+4\sum s_ig_i+4\sum_{i<l}\delta_{il}s_is_l)$, $(A_i)$ reads
   $16s_0A_0s_i=4A_0\cdot4s_0s_i$, $(D_0)$ reads $0=16s_0^2a_0-16s_0^2a_0$, and all other equations reduce to $0=0$. These are the prisms over the
   planar zonoid $C_0+\sum s_iI_{p_i}$ (over a zonogon when $C_0=0$). Checked exactly with random rational parameters for $n=4,5$
   (`pn_system.py`).
5. **Reduction for $n=3$.** With $p_1=e_1$, $p_2=e_2$, $s=1$, $C_0=C_3$, $D_1=C_2$, $D_2=C_1$, the twelve equations coincide exactly with those
   of R2 (`pn_system.py`: "n=3 reduction: ALL 12 IDENTICAL"; $(A_0,A_1,A_2)\leftrightarrow(A_3,A_1,A_2)$, $(L_{0,1},L_{0,2})\leftrightarrow(L_{32},L_{31})$,
   $(L_{1,e_3},L_{1,p_1})\leftrightarrow(L_{21},L_{23})$, $(L_{2,e_3},L_{2,p_2})\leftrightarrow(L_{12},L_{13})$, $(D_0,D_1,D_2)\leftrightarrow(D_3,D_2,D_1)$).
   This is an independent check of R2 through a different parametrization.
6. **Numerics.** For random bodies with $n=4,5,6$ (ellipsoid $Z$, ellipses $C_0,D_i$, random angles and lengths): the structure formula of
   $\Pi K$ holds to $\le4.2\cdot10^{-15}$, and the three line readings, as identities before imposing (P2), to $\le2\cdot10^{-9}$ (`numerics_Pn.py`).

### 5.6 Certificate test and solution search for $n=4$ (extra, beyond the statement)
Configuration $p_1=e_1$, $p_2=e_2$, $p_3=(3/5,4/5,0)$ ($\delta_{12}=1$, $\delta_{13}=4/5$, $\delta_{23}=3/5$), all $s=1$. Positive variables:
$a_0,z_3$, $d_0=\zeta_0-a_0$, $b_i,g_i,t_i,r_i,y_i$, $e_i:=\mu_i-\sum_{l\neq i}\delta_{il}b_l$ (positive because
$\mu_i\ge|Z|p_i^\perp|+\sum_{l\neq i}|D_l|p_i^\perp|$ and $|D_l|p_i^\perp|=\delta_{il}b_l$), and $\kappa_0,\dots,\kappa_3$ (positive by the line
equations): 25 variables. Basis as in R3 ($D^*$, $K$, $C$, $L$; 20 polynomials), multipliers of degree $\le2$ (`pn_lp.py`).
- *Calibration ($n=3$, same code):* exact certificate found in seconds (161 multiplier terms, $Q$ with 663 terms; §3).
- *$n=4$:* the LP (7020 unknown coefficients, 48266 monomial rows) reports a floating-point solution with both a simplex and an
  interior-point method (about 17–18 minutes each), but the solutions are dense (4892 and 4943 multiplier terms) and naive rationalization
  fails ($Q$ with 30969 resp. 30213 terms, 13873 resp. 13466 of them negative; the failed output, about 1 MB, is not kept). So **no exact
  certificate for $n=4$ was obtained**; after the negative control of §3, floating-point feasibility alone is not taken as evidence.
- *Search for interior solutions* (`pn_search2.py`): all unknowns confined to $[0.01,10^3]$ ($c\in[0.01,10^6]$), 60 random starts,
  scale-free residuals (each cleared equation divided by the same polynomial with absolute coefficients). Best maximal residual
  $2.0\cdot10^{-2}$ for $n=4$, against $1.2\cdot10^{-2}$ for $n=3$, where Lemma F3 proves that there is no positive solution; in both cases the
  minimizer runs to the boundary of the box. This is numerical evidence, not a proof, that the $n=4$ system has no positive solution for
  this configuration either. (An earlier unconstrained search, `pn_search.py`, is uninformative because it is drawn to the boundary
  solutions — for $n=3$ it converges to the cube.)
- A proof of Lemma M along these lines would need a certificate valid for all configurations (with $\delta_{il}$, $s_i$ as further variables,
  subject to the relations among the $\delta_{il}$), or a structural argument; not attempted.

## 6. Numerical checks — details

Bodies $K=Z+\sum_lC_l+\sum_is_iI_i$ with $Z=\mathrm{diag}(r)B^3$ and ellipses $C_l$. $h_{\Pi L}(u)=|L|u^\perp|$ is computed from the projected
summands (ellipses and segments) with exact planar mixed areas (ellipse–ellipse via complete elliptic integrals, ellipse–segment and
segment–segment by (F1)), independently of the structure formulas. Areas of planar bodies given by support functions: Gauss quadrature of
$\frac12\int(h^2-h'^2)$ with grading at the kinks, or circumscribed polygons with Richardson extrapolation.

- Sanity (cube): $h_{\Pi K}(e_1)=4.00000002$, $|\Pi K|E_1|=64.0000008$ (expected 4 and 64).
- (N1) R1 with $s=1$: maximal relative error $3.9\cdot10^{-16}$ and $5.9\cdot10^{-16}$ (two random bodies, 24 directions each); (N1′) arbitrary
  $s$: $4.3\cdot10^{-16}$ (four bodies, 100 directions).
- (N2) $h_{P_i}(e_k)$ vs $d_k+4w^j_i\nu_{kj}+4z_j+4H_iw^i_j$: relative error $\le4.5\cdot10^{-16}$; $|\Pi K|E_i|$ computed directly vs from
  $P_i+X_{ij}I_j+X_{ik}I_k$: $2.2\cdot10^{-9}$ to $6.6\cdot10^{-9}$.
- (N3) Face of $\Pi K$ with normal $e_i$: one-sided finite differences of $h_{\Pi K}$ at $e_i$ reproduce the predicted face support
  $h_{G_i}+A_j|x_j|+A_k|x_k|$ to $\le2.5\cdot10^{-5}$; the area of the predicted face equals $16s_i^2\zeta_i+16s_i(A_j\nu_{ij}+A_k\nu_{ik})+4A_jA_k$
  to $\le5\cdot10^{-10}$ (polygon method, 12 cases with random $s$). (The area of the finite-difference support itself is noisy, up to $10^{-2}$,
  and is not used.)
- $(\mathcal P_n)$: §5.5(6).

## 7. Files (`code_blind_CD/`)

| File | Content |
|---|---|
| `system.py` | the twelve equations of R2 as rebuilt in §2 (rational form, cleared form, $\kappa$-form) |
| `check_identities.py` | exact checks: $D^*_i=-[(D_i)-z_iE_i]$; $T_i$ and its expression through the twelve equations |
| `lp_search.py`, `rationalize_verify.py` | LP search and exact rationalization/verification ($\kappa$-form certificate `cert_kappa_2.txt`) |
| `lp_sym.py`, `lp_basis.py`, `exact_basis_cert.py` | symmetric LP in the $c$-free basis; main certificate `cert_red_sym.txt` |
| `verify_independent.py` | independent exact verifier (equations re-typed from the statement, exact-fraction polynomials) |
| `closed_form_multipliers.py` | the four closed multiplier formulas of §3, checked against the certificate |
| `leading_order.py` | the near-cube mechanism of §3 |
| `subsystem_AD.py` | positive solution of the subsystem $(A_i),(D_i)$ (negative control) |
| `negative_control_FAILED_orig_lp_output.txt` | the rejected floating-point LP output (not a certificate) |
| `numerics_P3.py`, `numerics_general_s.py`, `numerics_face_diag.py` | numerical checks of R1–R2 (§6) |
| `pn_system.py`, `numerics_Pn.py`, `pn_lp.py`, `pn_search.py`, `pn_search2.py` | R5: the $(\mathcal P_n)$ system, its numerics, certificate tests (`pn_cert_n3_deg2_std.txt`), solution searches |
