# Constructor F (sixth pass) — type $(\mathcal P_5)$ with masses and cross-ratio free, and $(\mathcal P_n)$ for every $n$ (target `projection-body-fixed-points`, N108)

Curated by Paata Ivanisvili

**Status (final, 10:00 UTC; (𝒫₅) settled 09:13, all $n$ settled 09:30).**
- **Type $(\mathcal P_5)$ is excluded completely** (all masses, every configuration of the four lines on $E_3$, so every $u$), by an exact
  Pólya-type certificate for D's/E's closed system in which **the six parameters $\theta_{lm}=|p_l\times p_m|$ are independent variables**
  and the masses are variables (`code_F/cert_P5_free_homog.json`, 256 KB; `python3 verify_F.py cert_P5_free_homog.json` prints
  `VERIFIED`). Theorems 2.1, 3.1. The Ptolemy relation, E's Klein normal form and the parameter $u$ are **not used**: with the
  $\theta_{lm}$ as variables the system is homogeneous for a $\mathbb Z^6$ grading and has the full $S_4$ symmetry, and the LP is smaller
  than E's fixed-$u$ slices (1020 orbit columns, 0.3 s).
- **One certificate excludes $(\mathcal P_n)$ for every $n\ge3$** (`code_F/cert_uniform.json`, 17 KB: 143 orbit multipliers, the same
  for all $n$; Theorems 5.3, 5.4). Exact verification for $n=3,\dots,10$, and for all larger $n$ an elementary argument (locality of the
  equations + affine dependence of the coefficients of $Q$ on $n$), whose finite inputs are checked exactly (`check_uniform.py`). This
  also re-proves D's $(\mathcal P_3)$ and E's $(\mathcal P_4)$ exclusions independently. Separate exact certificates for each
  $n=5,\dots,9$ (§4).
- **Consequence (Corollary 5.5): Lemma M (NOTE F4'') holds — every solution of $\Pi K=TK$ in $\mathbb R^3$ whose generating measure has
  finitely many atoms is strictly convex or a linear image of a prism $C\times[-1,1]$.**
- Dependencies: the matching system of E §1.2 for general $n$ (derived uniformly in $n$ by C Lemma 4.1, D §6, E §1.2; hostile audit E
  checked it against an exact discrete model of $K,\Pi K,\Pi^2K$ for $n\le6$; I ran the auditor's model for
  $n=7,8,9,11,13,15,17$: all exact checks pass, §6). Nothing in this file is audited yet (ROLES.md).
- `python3 code_F/verify_all_F.py` re-runs every certificate and check (about 1 min): `ALL F VERIFICATIONS PASS` (§9).

Tags: [proved] (full proof or exact certificate here), [conditional on X], [numerical] (evidence only), [failed], [open].

**What I read.** `targets/ROLES.md`; `NOTE.md`; `AUDIT.md` (verdicts of the third, fourth and fifth passes); `constructor_E.md`;
the relevant parts of `audit_hostile_E.md` (observation F5: the diffuse equations enter all certificates only as inequalities) and
`blind_reconstruction_CD.md` (closed form of the $n=3$ multipliers); `code_E/sysn.py`, `lp_n5sym.py`, `lp_general.py`, `lpsym.py`,
`polyE.py`, `save_cert.py`, `verify_cert.py`; `code_hostile_E/model_Pn.py`, `hv_cert.py`, `residual_compare.py` (used read-only, §6).
No git write; I write only this file and `code_F/`.

---

## 1. The system with free parameters

### 1.1 Setting (from E §1.1–1.2, unchanged)
Type $(\mathcal P_n)$, $N=n-1$: after a linear normalization,
$K=Z+C_0+\sum_{l=1}^N D_l+s_qI_{e_3}+\sum_l s_lI_{p_l}$ with $p_l\in E_3=e_3^\perp$ unit and pairwise independent, $Z$ full-dimensional
charging no great circle, $C_0\subset E_3$ and $D_l\subset\mathrm{span}(e_3,p_l)$ two-dimensional, origin-symmetric, strictly convex,
$s_q,s_l>0$, $\theta_{lm}=|p_l\times p_m|>0$. The $\kappa$-form unknowns
$\kappa_0,\kappa_l,a_0,d_0,x_l,y_l,z_3,a_l,w_l,v_l,e_l$ ($7N+4$ of them; 32 for $n=5$) are all strictly positive on a $(\mathcal P_n)$ body
(E's table in §1.1 and Lemma 1.1; hostile audit E: VALID), and $\Pi^2K=cK$ implies the $6N+2$ polynomial equations
$(\mathrm C_l),(\mathrm{At}_0),(\mathrm{At}_l),(\mathrm L^0_l),(\mathrm L^p_l),(\mathrm L^e_l),(\mathrm D_0),(\mathrm D_l)$ of E §1.2 (26 for $n=5$),
whose coefficients are polynomials with integer coefficients in the $\theta_{lm}$ and the masses.

### 1.2 Gradings and symmetry with the $\theta_{lm}$ as variables [proved, exact]
Regard the $N(N-1)/2$ numbers $\theta_{lm}$ ($l<m$) as **independent variables** $t_{lm}$ (no relation among them is imposed). Give
the variables the following weights in $\mathbb Z^{2+N}$ (bidegree of E §1.3 for $\mathrm{diag}(\alpha,\alpha,t)$; then the
weights $\rho_1,\dots,\rho_N$ of E's rescaling Lemma 5.0):

| variable | weight | variable | weight |
|---|---|---|---|
| $s_q,\ \kappa_0,\ z_3,\ v_l$ | $(0,1;0)$ | $s_l,\ w_l$ | $(1,0;e_l)$ |
| $a_0,\ d_0$ | $(2,0;0)$ | $\kappa_l,\ x_l,\ y_l$ | $(1,0;-e_l)$ |
| $a_l$ | $(1,1;e_l)$ | $e_l$ | $(1,1;-e_l)$ |
| $t_{lm}$ | $(0,0;-e_l-e_m)$ | | |

**Lemma 1.1.** Every residual is homogeneous for this grading, and the symmetric group $S_N$ (acting on the indices, on the
$t_{lm}$ as on the edges of $K_N$) permutes the residuals. For $n=5$ the weights of the residuals are: $(\mathrm C_l)$ $(2,1;0)$,
$(\mathrm{At}_0)$, $(\mathrm D_0)$ $(2,2;0)$, $(\mathrm{At}_l)$ $(3,1;e_l)$, $(\mathrm L^0_l)$, $(\mathrm L^e_l)$ $(1,1;-e_l)$, $(\mathrm L^p_l)$ $(2,0;0)$,
$(\mathrm D_l)$ $(3,1;-e_l)$.
*Proof.* Exact expansion (`code_F/check_sysF.py`, `run_F1.py`); the $\rho$-part is E's Lemma 5.0 read as a homogeneity statement. $\square$

Consequently, a certificate that is a polynomial identity in the unknowns, the masses **and** the $t_{lm}$ applies to every
configuration of lines and every choice of masses at once. With the masses set to 1 (allowed by the rescaling: $\rho_l=1/s_l$ and the
dilation $t=1/s_q$ map a positive solution to a positive solution with all masses 1 and $t_{lm}=s_ls_m\theta_{lm}>0$) the remaining
grading is $h$: $h=1$ on $\kappa_l,a_0,d_0,x_l,y_l,e_l,t_{lm}$ and $h=0$ on $\kappa_0,z_3,a_l,w_l,v_l$; all residuals have $h=1$ except
$(\mathrm D_l)$ ($h=2$).

**Builder checks [proved, exact; `code_F/check_sysF.py`: `ALL CHECKS PASS`].** My builder `sysF.py` (sparse integer polynomials)
coincides with E's `sysn.py` (sympy) for $N=3,4$ with symbolic $\theta$ and symbolic masses; the Klein forms are its specializations;
$S_4$-equivariance holds.

### 1.3 Ptolemy is not needed on slices [proved on slices; exact]
Before the main search I tested E's equal-mass slice LP (bidegree $(4,2)$, multipliers of degree $\le2$, $\le1$ for $(\mathrm D)$) at
Klein parameters $(A,B,C)$ **violating** $B^2=A^2+C^2$: $(1,1,1)$, $(1,2,1)$, $(2,1,2)$, $(1,1,5)$, $(5,1,1)$, $(1,5,1)$, $(1,10,3)$
(`run_slice.py`). Every one gives an exact certificate (vertex recomputed exactly; no negative orbit row). This suggested that the system
has no positive solution for **any** positive $\theta$, which §2 proves.

## 2. The certificate

### 2.1 LP
`run_F1.py H BT R DQ DC`: variables = 32 unknowns + six $t_{lm}$ (masses 1); $S_4$-equivariant multipliers (one LP column per orbit of
pairs (residual, monomial)); column = (residual $r$, body monomial $m$ of degree $\le$ DQ ($\le$ DC for $(\mathrm D_l),(\mathrm D_0)$),
$t$-monomial of the degree that makes $h(m\,t\,P_r)=H$); restriction $w_2(mP_r)\le$ BT on the $e_3$-degree. With $H=2$, BT $=2$, no
$\rho$-restriction, DQ $=2$, DC $=1$: **1020 orbit columns, 3929 orbit rows**; dual simplex 0.3 s; exact basis solve; exact $Q$: 3758
orbit rows zero, 171 positive, **none negative**.

### 2.2 Theorem 2.1 (identity) [proved, exact]
Let $P_r$ be the 26 residuals of the $(\mathcal P_5)$ system as polynomials in the 43 independent variables
$\kappa_0,\kappa_l,a_0,d_0,x_l,y_l,z_3,a_l,w_l,v_l,e_l$ ($l=1..4$), $t_{12},\dots,t_{34}$, $s_q,s_1,\dots,s_4$. With the integer multipliers of
`code_F/cert_P5_free_homog.json` (2701 terms, $|\text{coefficients}|\le3072$; per equation: 126 for each $\mathrm C_l$, 45 for $\mathrm{At}_0$, 36 for
each $\mathrm{At}_l$, 163/212/123 for each $\mathrm L^0_l/\mathrm L^p_l/\mathrm L^e_l$, **0 for $\mathrm D_0$**, 4 for each $\mathrm D_l$)
$$\sum_r\lambda_rP_r=Q,$$
where $Q\neq0$ has **2208 monomials, all coefficients positive integers** (between 20 and 30720), homogeneous of multidegree
$(8,2;1,1,1,1)$, total degrees 8–12. With the masses set to 1 the same identity is `cert_P5_free.json` (38 variables; $Q$ of degrees 2–6).

*Verification* (`code_F/verify_F.py`, stand-alone: rebuilds the 26 residuals from the formulas of E §1.2 with its own polynomial code,
$t_{lm}$ and masses as variables; imports nothing):
```
$ python3 verify_F.py cert_P5_free_homog.json
(P_n) certificate, N = 4 lines on E_3, theta_lm independent variables, masses variables (homogenized)
lines on E_3: 4; variables: 43; equations: 26; multiplier terms: 2701
Q: 2208 monomials, Q != 0: True, all coefficients integers >= 0: True; min 20, max 30720; by degree {8: 80, 9: 344, 10: 704, 11: 684, 12: 396}
identity re-checked at 5 random integer points: True
VERIFIED
```
(0.4 s; `cert_P5_free.json`: same output with 38 variables, degrees {2: 4, 3: 542, 4: 1374, 5: 252, 6: 36}, `VERIFIED`.)

*Cross-checks* (`code_F/crosscheck_F.py`, output `ALL CROSS-CHECKS PASS`): (1) the residuals typed in `verify_F.py` coincide with
`sysF.py`, hence with E's `sysn.py`, for $N=3,4,5$ with symbolic $\theta$ and masses; (2) with $\theta$ specialized to a generic integer
matrix they coincide with E's `verify_cert.py` residuals (which E and the hostile audit E checked against D's `pn_system.py`);
(3) negative controls — one coefficient changed by 1 (four random choices), or the multiplier of $\mathrm L^0_1$, $\mathrm L^p_2$, $\mathrm C_3$ or
$\mathrm D_4$ dropped — are all rejected; (4) the identity evaluated with E's sympy residuals at random positive rationals gives
$\sum\lambda_rP_r>0$ (as it must, $=Q>0$).

## 3. Consequences

**Theorem 3.1 [proved; uses C's Lemma 4.1 and the matching equations (hostile audits CD and E: VALID), E's Lemma 1.1 (positivity)].**
No convex body $K\subset\mathbb R^3$ of type $(\mathcal P_5)$ satisfies $\Pi^2K=cK$ for any $c>0$. In particular none satisfies $\Pi K=TK$,
$T\in GL(3)$.

*Proof.* Let $K$ be of type $(\mathcal P_5)$ with $\Pi^2K=cK$ (a zonoid, so the type is defined), normalized as in §1.1 ($c$ changes by a
positive factor). Its data — the 32 unknowns, the masses $s_q,s_1,\dots,s_4$ and $\theta_{lm}=|p_l\times p_m|$ — are 43 strictly positive
numbers at which all 26 residuals vanish (E Lemma 1.1). By Theorem 2.1, $Q=0$ there. But $Q$ is a nonzero polynomial with
nonnegative coefficients evaluated at a point with all coordinates $>0$, so $Q>0$. Contradiction. (No normal form, no rescaling and no
relation among the $\theta_{lm}$ is used.) For $\Pi K=TK$: (FP) $\Rightarrow$ (P2) (Paper 94, Prop. 3.1). $\square$

**Corollary 3.2 [proved, same dependencies + Paper 94 Theorem A, Theorem 9.1 of constructor B ($(\mathcal C_n)$ excluded), D's Theorem 5.1
($(\mathcal P_3)$), E's Theorem 3.1 ($(\mathcal P_4)$)].** Let $K\subset\mathbb R^3$ satisfy $\Pi K=TK$ for some $T\in GL(3)$, and suppose its
generating measure has **at most five atoms**. Then $K$ is strictly convex or a linear image of a prism $C\times[-1,1]$, $C$ a centrally
symmetric planar convex body. If the generating measure has finitely many atoms, $K$ is strictly convex, a linear image of a prism, or
of type $(\mathcal P_n)$ with $n\ge6$ (the last case is removed by Corollary 5.5).

For $\Pi^2K=cK$ alone the statement is an exclusion: no body of type $(\mathcal P_3)$, $(\mathcal P_4)$, $(\mathcal P_5)$, $(\mathcal C_n)$, or of the one-atom
type satisfies $\Pi^2K=cK$.

## 4. Larger $n$: one exact certificate for each $n=5,\dots,9$ [proved, exact]

With the $\theta_{lm}$ free, the system of $N=n-1$ lines has the full $S_N$ symmetry, and the orbit LP of §2.1 (same parameters
$H=2$, BT $=2$, DQ $=2$, DC $=1$) works for every $N$. For $N\ge5$ the full-group canonical form is too slow, so `lpFn.py` uses a canonical
form of $S_N$-orbits of monomials that does not depend on $N$ (colour refinement on the multigraph of the indices occurring in the
monomial — joined by the $t_{lm}$, coloured by the other variables carrying them — then brute force over the remaining ties). The number
of orbit columns is 1038 for every $N\ge5$, the number of orbit rows 4339 for $N\ge7$.

**Compressed format** (`"orbit_multipliers"`). An entry $(r,\mu,c)$ stands for: add $c\,\sigma(\mu)$ to the multiplier of $\sigma(r)$ for every
*distinct* image $(\sigma(r),\sigma(\mu))$, $\sigma$ an injective relabelling of the indices involved in $(r,\mu)$ into $\{1,\dots,N\}$.
`verify_F.py` performs this expansion itself. (The explicit $n=7$ certificate would be 1.5 MB.)

| $n$ | LP: orbit columns × rows | file | entries | expanded terms | $Q$: monomials, coefficients | `verify_F.py` |
|---|---|---|---|---|---|---|
| 5 | 1020 × 3929 | `cert_P5_orbit.json` (33 KB) | 349 | 3728 | 7632, in [96, 1548288] | VERIFIED |
| 6 | 1038 × 4270 | `cert_P6_orbit.json` (41 KB) | 354 | 7828 | 13992, in [384, 1572864] | VERIFIED |
| 7 | 1038 × 4333 | `cert_P7_orbit.json` (46 KB) | 328 | 11806 | 13527, in [912, 2334720] | VERIFIED |
| 8 | 1038 × 4339 | `cert_P8_orbit.json` (46 KB) | 277 | 16186 | 55093, in [720, 6451200] | VERIFIED |
| 9 | 1038 × 4339 | `cert_P9_orbit.json` (37 KB) | 188 | 14345 | 63904, in [12, 12288] | VERIFIED |

Each LP is solved in at most 0.5 s (`run_Fn.py N 2 2 2 1`); every exact vertex has no negative orbit row. These are independent of §5
and are kept as a second line of evidence for $n\le9$.

## 5. One certificate for every $n$

### 5.1 Uniform multipliers
Choose the per-member coefficients $c$ of the orbit entries **once, independently of $N$**. Then, for a row orbit $O$ (monomials with $k_O$
distinct indices), the coefficient of $Q^{(N)}$ on $O$ is an affine function of $N$ for $N\ge k_O$ (Lemma 5.2). `uniform.py 5 8` computes
the row patterns for $N=5,6,7,8$ (4270, 4333, 4339, 4339; at most 7 indices), confirms the affine dependence (0 violations), and asks for
value $\ge0$ at $N=\max(5,k_O)$ and slope $\ge0$: an LP with 8678 rows and 1038 columns, optimal in 0.2 s; exact vertex: 8167 rows zero,
511 positive, none negative. Result: **`cert_uniform.json` (17 KB), 143 orbit entries** (per residual type: $\mathrm C$ 23, $\mathrm{At}_0$ 8,
$\mathrm{At}$ 17, $\mathrm L^0$ 36, $\mathrm L^p$ 25, $\mathrm L^e$ 27, $\mathrm D_0$ 3, $\mathrm D$ 4), multiplier degree $\le3$ ($\le1$ for $\mathrm D_0,\mathrm D_l$),
integer coefficients $|c|\le1920$; masses 1, $t_{lm}$ independent variables (readable listing: `cert_uniform_readable.txt`; e.g. the
multiplier of $(\mathrm D_0)$ is $-12a_0-48\sum_lx_l-48\sum_{l<m}t_{lm}$). Write $\lambda^{(N)}_r$ for the expansion for $N$ lines and
$Q^{(N)}=\sum_r\lambda^{(N)}_rP^{(N)}_r$.

### 5.2 Locality and affine dependence on $N$
**Lemma 5.1 (locality) [proved].** Let $P^{(N)}_r$ be the residuals of $N$ lines (masses 1, $t_{lm}$ free).
(i) Setting every variable carrying the index $N$ ($\kappa_N,x_N,y_N,a_N,w_N,v_N,e_N$ and the $t_{mN}$) to zero maps $P^{(N)}_r$ to
$P^{(N-1)}_r$, for every residual $r$ not indexed by $N$.
(ii) Every monomial of every residual involves at most 4 distinct indices.
(iii) $S_N$ acts on the variables by relabelling ($t_{lm}$ as the edges of $K_N$) and permutes the residuals.

*Proof.* In E's formulas (§1.2; typed in `verify_F.py`, lines "Geometry of K" to "(D_l)") each residual is one fixed expression, the same
for all $N$, in the variables and in sums $\sum_m$ (over $[N]$ or $[N]\setminus\{l\}$) and $\sum_{l<m}$; every monomial of every summand
contains a variable carrying the summation index (indices), also with masses 1: e.g. $\eta_l=z_3+\sum_{m\ne l}v_m$,
$\zeta_l=e_l+\sum_{m\ne l}t_{lm}a_m$, $\xi_l=y_l+\sum_{m\ne l}t_{lm}w_m$, $A_0=a_0+4\sum_lx_l+4\sum_{l<m}t_{lm}$,
$H_l=y_l+x_l+\sum_{m\ne l}t_{lm}(w_m+1)$. Setting the index-$N$ variables to zero deletes exactly the summands with summation index $N$:
(i). Every product in these formulas involves at most four indices in total, counting its summation indices and the residual's own
index (four occur e.g. in $64\sum_{l<m}t_{lm}\eta_l\eta_m$ of $(\mathrm D_0)$, in $A_0\sigma_0$ of $(\mathrm C_l)$, in $16A_0\eta_l$ of
$(\mathrm{At}_l)$): (ii). The formulas are symmetric under relabelling: (iii). Exact confirmations: (i) for $N=3,\dots,9$, (ii) for $N=9$
(`check_uniform.py` (a), (b); after cancellation four distinct indices occur only in $(\mathrm D_0)$, all other residuals have at most
three); (iii) for $N=4$ (`check_sysF.py`). $\square$

**Lemma 5.2 (affine dependence) [proved].** For every monomial $M$ with $k$ distinct indices there are integers $A_M,B_M$, independent of
$N$, with $Q^{(N)}[M]=A_M+(N-k)B_M$ for all $N\ge\max I(M)$; and $Q^{(N)}[\sigma M]=Q^{(N)}[M]$ for $\sigma\in S_N$.

*Proof.* A member $(r',\mu')$ of an entry contributes to the coefficient of $M$ iff $\mu'\mid M$ and $M/\mu'\in\operatorname{supp}P^{(N)}_{r'}$; then all indices
of $\mu'$ and of $M/\mu'$ lie in $I(M)$, and only the own index $l$ of $r'$ may lie outside $I(M)$. Members with $l\in I(M)$ (or without own
index) are images under injective maps into $I(M)$; their set does not depend on $N$, nor (Lemma 5.1(i)) do their contributions: this is
$A_M$. For members with $l\notin I(M)$, a transposition $(l\,l')$ with $l'\notin I(M)$ fixes $M$ and $\mu'$ and maps the member to the member with
own index $l'$, with the same contribution (Lemma 5.1(iii)), which does not depend on $N$ (Lemma 5.1(i)); there are $N-k$ choices of $l$:
this is $(N-k)B_M$. The family of members is $S_N$-invariant by construction and the residuals are permuted by $S_N$. $\square$

### 5.3 The identity for every $n$
**Theorem 5.3 [proved: exact computation + Lemmas 5.1, 5.2].** For every $N\ge2$, $Q^{(N)}=\sum_r\lambda^{(N)}_rP^{(N)}_r$ is a nonzero
polynomial with nonnegative integer coefficients (in the $7N+4$ unknowns and the $t_{lm}$).

*Proof.* $N=2,\dots,8$ (and $N=9$, see the consistency check below): direct exact verification of the instantiated certificate
(`verify_all_F.py`, which calls `uniform_instance.py` and the stand-alone `verify_F.py`):
```
cert_uniform.json instantiated for N = 2 lines (n = 3): Q: 481 monomials, ... all coefficients integers >= 0: True | VERIFIED
cert_uniform.json instantiated for N = 3 lines (n = 4): Q: 2040 monomials, ... | VERIFIED
cert_uniform.json instantiated for N = 4 lines (n = 5): Q: 6634 monomials, ... | VERIFIED
cert_uniform.json instantiated for N = 5 lines (n = 6): Q: 17833 monomials, ... | VERIFIED
cert_uniform.json instantiated for N = 6 lines (n = 7): Q: 41661 monomials, ... | VERIFIED
cert_uniform.json instantiated for N = 7 lines (n = 8): Q: 87496 monomials, ... | VERIFIED
cert_uniform.json instantiated for N = 8 lines (n = 9): Q: 169105 monomials, ... | VERIFIED
```
(coefficients between 8 and 12288 for every $N\ge4$). $N\ge9$: by `check_uniform.py` (b) — every representative multiplier monomial
(on indices $\le5$) times every monomial of its residual for $N=9$, so that the residual monomial can use 4 fresh indices (enough by Lemma
5.1(ii)) — every monomial of every $Q^{(N)}$ involves at most 6 indices. Let $M$ be such a monomial, $k\le6$; by symmetry $I(M)\subseteq\{1,\dots,7\}$.
By (c), $Q^{(7)}[M]\ge0$ and $Q^{(8)}[M]-Q^{(7)}[M]=B_M\ge0$, so by Lemma 5.2 $Q^{(N)}[M]=Q^{(7)}[M]+(N-7)B_M\ge0$ for all $N\ge7$; and
$Q^{(N)}[M]\ge Q^{(7)}[M]>0$ for the 87496 monomials of $Q^{(7)}$. $\square$
```
$ python3 check_uniform.py
(a) N=3: residuals of N lines without index N = residuals of N-1 lines: True
   ... (same for N = 4, ..., 9: True)
(b) max indices in a residual monomial (N = 9): 4; max indices in m * tau over the certificate: 6
(c) verify_F.py on the instance N = 7: VERIFIED
(c) verify_F.py on the instance N = 8: VERIFIED
(c) Q^(7), Q^(8) nonnegative: True; max indices in a monomial of Q^(8): 6; Q^(8) >= Q^(7) on the 87496 monomials supported on 1..7: True; Q^(7) has 87496 positive coefficients
ALL UNIFORM CHECKS PASS
```
(12 s.) The comparison in (c) runs over all monomials of $Q^{(7)}$ and all monomials of $Q^{(8)}$ supported on $\{1,\dots,7\}$, a missing
coefficient counting as 0.

*Consistency check of Lemma 5.2* [exact] (`check_affine_N9.py`, 23 s): the instance $N=9$ ($n=10$) also verifies directly, and it
agrees with the affine prediction $Q^{(9)}=2Q^{(8)}-Q^{(7)}$ on every monomial supported on $\{1,\dots,7\}$:
```
N = 9: Q: 305814 monomials, Q != 0: True, all coefficients integers >= 0: True | VERIFIED
monomials supported on 1..7: 87496; Q^(9) = 2 Q^(8) - Q^(7) on all of them: True
AFFINE PREDICTION CONFIRMED
```

### 5.4 Consequences
**Theorem 5.4 [proved, modulo the matching system of E §1.2 for general $n$ (§6)].** For no $n\ge3$ does a convex body $K\subset\mathbb R^3$
of type $(\mathcal P_n)$ satisfy $\Pi^2K=cK$ with $c>0$. In particular none satisfies $\Pi K=TK$, $T\in GL(3)$.

*Proof.* As for Theorem 3.1, with $N=n-1$. At a $(\mathcal P_n)$ body with $\Pi^2K=cK$ all $7N+4$ unknowns, the masses and the $\theta_{lm}$
are positive and all residuals vanish (E's Lemma 1.1; its proof does not use the value of $N$: the unknowns are areas and support
values of strictly convex summands, and the $\kappa$'s are positive because each line equation reads $\kappa\cdot u=P$ with $P$ a nonzero
polynomial with nonnegative coefficients containing $d_0$ or $e_l$ — exact for $N\le9$, `crosscheck_general.py` (3), and for all $N$ by
Lemma 5.1, since a monomial of a line residual involves at most 5 indices together with its own). The $\mathbb Z^{2+N}$ grading of §1.2
normalizes the masses to 1 and replaces $\theta_{lm}$ by $t_{lm}=s_ls_m\theta_{lm}>0$ (homogeneity: exact for $N\le9$,
`crosscheck_general.py` (2); for all $N$ by Lemma 5.1, since two monomials of one residual involve at most 9 indices together with its
own). So $Q^{(N)}=0$ at a point with all coordinates positive, contradicting Theorem 5.3. $\square$

**Corollary 5.5 (Lemma M) [proved, modulo Theorem 5.4's dependency; uses Paper 94 Theorem A as quoted in `audit_hostile_E.md`
(which already contains B's exclusion of $(\mathcal C_n)$ and the one-atom case)].** Let $K\subset\mathbb R^3$ satisfy $\Pi K=TK$ for some
$T\in GL(3)$, and suppose its generating measure has finitely many atoms. Then $K$ is strictly convex or a linear image of a prism
$C\times[-1,1]$, $C$ a centrally symmetric planar convex body.

*Proof.* Theorem A: $K$ is strictly convex, a linear image of a prism, or of type $(\mathcal P_n)$, $n\ge3$; (FP) $\Rightarrow$ (P2) (Paper 94,
Prop. 3.1) and Theorem 5.4 exclude the last case. $\square$

For $\Pi^2K=cK$ alone this is an exclusion, not a classification: no body of type $(\mathcal P_n)$ ($n\ge3$), $(\mathcal C_n)$ or of the
one-atom type satisfies $\Pi^2K=cK$; classifying (P2) with finitely many atoms would need a (P2) version of Theorem A.

### 5.5 Remarks on the certificates [proved: exact facts about the files]
- **One-sided use of the diffuse equations.** In `cert_uniform.json` every multiplier of $(\mathrm D_0)$, $(\mathrm D_l)$ and
  $(\mathrm L^p_l)$ has only nonpositive coefficients; in `cert_P5_free.json` those of $(\mathrm D_l)$ are nonpositive and $(\mathrm D_0)$ is
  not used. So the exclusion survives replacing these equations by the inequalities $P\ge0$ (sign convention of `verify_F.py`; e.g.
  for $(\mathrm D_l)$: $c_ly_l+16\sum_{m}t_{ml}s_m^2\zeta_m\ge\sigma_l^2a_l+4\sigma_l(\gamma_lw_l+\delta_lv_l)+4\gamma_l\delta_l$). This is
  observation F5 of the hostile audit E, now for every $n$.
- **The diffuse multipliers have a closed form.** Expanded over relabellings, `cert_uniform.json` uses
  $\lambda_{\mathrm D_0}=-12A_0$ and $\lambda_{\mathrm D_l}=-12A_l-24\alpha_l$ (masses 1; $A_0=a_0+4\sum_lx_l+4\sum_{l<m}t_{lm}$,
  $A_l=a_l+4w_l+4v_l+4$, $\alpha_l=1+v_l$ as in E §1.2), for every $n$; the other 136 entries involve the atom and line equations.
- [numerical] The diffuse equations cannot simply be dropped: for $n=5$, the same LP without multipliers for $(\mathrm D_0)$,
  $(\mathrm D_l)$ finds no certificate (multiplier degree 2: the solver stops with a large primal infeasibility; degree 3: no answer within
  600 s). Not a proof that the subsystem has positive solutions.
- Small degrees suffice for every $n$: multipliers of degree $\le3$ in the unknowns and the $t_{lm}$, $Q$ of degree $\le6$ (masses 1).
- The certificate needs no information on the configuration of the lines: no Ptolemy relation, no normal form, no parameter $u$.

## 6. What the general-$n$ step rests on

The certificates are exact; the one non-certificate input that depends on $n$ is the matching system itself.
1. **Derivation** (uniform in $n$): C's Lemma 4.1 (structure of $\Pi K$ for $(\mathcal P_n)$, any $n$; hostile audit CD: VALID), D §6 (the
   matching conditions close for $n\ge4$: VALID), E §1.2 ($\kappa$-form for general $N$).
2. **Exact geometric model** [proved for the tested data; exact integer arithmetic]: hostile audit E built integer zonotope models of
   $K$, computed $\Pi K$ and $\Pi^2K$ exactly and compared every predicted part with the formulas, for $n=3,\dots,6$. I ran the same model
   (`code_F/model_Pn_ext.py` = the auditor's script with ten more pairwise independent rational directions) for $n=7,\dots,17$
   (`code_F/model_Pn_ext_output.txt`, about 1 min in total):
   ```
   N = 6 (P_7): 196 checks (two seeds)   N = 7 (P_8): 239 checks    N = 8 (P_9): 286 checks    N = 10 (P_11): 392 checks (two seeds)
   N = 12 (P_13): 514 checks             N = 14 (P_15): 652 checks  N = 16 (P_17): 806 checks (two seeds)
   every run: 0 failures: ALL PASS
   ```
3. **Same residuals** [proved, exact]: the residuals of `verify_F.py` coincide (up to the sign convention) with the auditor's independent
   residuals (`code_hostile_E/hv_cert.py`, the formulas the model confirms) for $N=2,\dots,8$ at random integer $\theta$
   (`crosscheck_general.py` (1)); with `sysF.py` and E's `sysn.py` for symbolic $\theta$ and masses, $N=3,4,5$; with E's `verify_cert.py`
   (`crosscheck_F.py`). Both implementations are local in the sense of Lemma 5.1(i) (`check_uniform.py` (a); `crosscheck_general.py`
   (4) for the auditor's code, $N=3,\dots,8$), i.e. every summand carries its summation index, so the comparisons for small $N$ test
   every kind of summand that occurs for larger $N$.

So the auditor's formulas are checked against exact geometry for $n\le17$, mine coincide with them for $n\le9$ (and with E's
symbolically for $n\le6$), and for every $n$ the input is the uniform derivation (no step uses the value of $n$).

## 7. Final ledger

| # | claim | tag | evidence |
|---|---|---|---|
| F1 | The $(\mathcal P_5)$ system has no positive solution, for all masses and all positive $\theta_{lm}$ (no Ptolemy relation, no $u$) | [proved, exact] | `cert_P5_free_homog.json`, `cert_P5_free.json`, Thm 2.1 |
| F2 | No $(\mathcal P_5)$ body satisfies $\Pi^2K=cK$; (FP) with $\le5$ atoms $\Rightarrow$ strictly convex or prism | [proved, modulo the $n=5$ matching system (§6)] | Thm 3.1, Cor 3.2 |
| F3 | Exact certificates for each $n=5,\dots,9$ | [proved, exact] | `cert_P{5..9}_orbit.json`, §4 |
| F4 | One family of multipliers gives $Q^{(N)}\ge0$, $Q^{(N)}\ne0$ for every $N\ge2$ | [proved, exact + Lemmas 5.1, 5.2] | `cert_uniform.json`, `check_uniform.py`, Thm 5.3 |
| F5 | No $(\mathcal P_n)$ body, $n\ge3$, satisfies $\Pi^2K=cK$ | [proved, modulo the general-$n$ matching system; formulas model-checked for $n\le17$] | Thm 5.4, §6 |
| F6 | **Lemma M**: (FP) with finitely many atoms $\Rightarrow$ strictly convex or linear image of a prism | [proved, modulo F5's dependency and Theorem A] | Cor 5.5 |
| F7 | E's slice LP gives certificates also at non-Ptolemy $(A,B,C)$ | [proved, exact on 7 slices; superseded by F1] | §1.3 |
| F8 | Diffuse equations and $(\mathrm L^p_l)$ are used only as one-sided inequalities | [proved, exact sign pattern of the files] | §5.5 |
| — | Explicit (uncompressed) certificate for $n=7$: 1.5 MB, over the size limit | [failed] → orbit-compressed format | §4 |
| — | Full-group canonical forms for $S_N$, $N\ge5$: too slow | [failed] → $N$-independent canonical form | §4 |

No positive solution of any $(\mathcal P_n)$ system was found or exists (Theorem 5.3), so task item (5) (realizability) does not arise.

## 8. Smallest remaining gap

1. **Audit of §5** (ROLES.md): a hostile check of Lemmas 5.1, 5.2 and of the three exact checks of `check_uniform.py`, and a blind
   reconstruction (e.g. an independent verifier of `cert_uniform.json` for $N=2,\dots,8$ and of the two-point argument). The files are
   small (17 KB).
2. **The matching system for general $n$** is the only non-certificate input (§6). It is derived uniformly in $n$ and its formulas
   agree with exact geometry for every tested $n\le17$; an auditor should confirm that no step of C Lemma 4.1 / D §6 / E §1.2 uses the
   value of $n$.
3. For N108 in $\mathbb R^3$ beyond Lemma M: generating measures with **infinitely many atoms** (Theorem A needs finitely many), Lemma S
   (strictly convex zonoids of revolution), and strictly convex solutions in general. Of these, the infinitely-many-atoms case is the
   smallest next step for the non-strictly-convex classification.

## 9. Files (`code_F/`; every file < 1 MB) and how to verify

| file | content |
|---|---|
| `verify_F.py` | stand-alone verifier (rebuilds the residuals from E §1.2 with its own polynomial code; explicit or orbit-compressed multipliers; prints `VERIFIED`; `--dump N` prints residuals) |
| `cert_P5_free_homog.json` (256 KB), `cert_P5_free.json` (229 KB) | $(\mathcal P_5)$, explicit multipliers; masses variables / masses 1 |
| `cert_P5_orbit.json` … `cert_P9_orbit.json` (33–46 KB) | per-$n$ certificates, $S_N$-orbit form (§4) |
| `cert_uniform.json` (17 KB) | one certificate for every $n\ge3$ (§5) |
| `cert_uniform_readable.txt`, `print_uniform.py` | the 143 entries in readable form (162 lines) |
| `uniform_instance.py` | writes the uniform certificate with the variables of $N$ lines |
| `check_uniform.py` | locality, index bound, two-point check (§5.3) |
| `check_affine_N9.py`, `check_affine_N9_output.txt` | direct $N=9$ instance and the affine prediction (§5.3) |
| `crosscheck_F.py`, `crosscheck_general.py`, `check_sysF.py` | builder/verifier cross-checks, general-$N$ checks (§2.2, §6) |
| `model_Pn_ext.py`, `model_Pn_ext_output.txt` | the auditor's exact discrete model, $n=7,\dots,17$ (§6) |
| `sysF.py`, `lpF.py`, `lpFn.py`, `run_slice.py`, `run_F1.py`, `run_Fn.py`, `uniform.py`, `save_F.py` | system builder and LP searches (not needed for verification) |
| `verify_all_F.py`, `verify_all_F_output.txt` | runs everything |

```
$ python3 verify_all_F.py
cert_P5_free.json: Q: 2208 monomials, ... | VERIFIED
cert_P5_free_homog.json: Q: 2208 monomials, ... | VERIFIED
cert_P5_orbit.json ... cert_P9_orbit.json: ... | VERIFIED (each)
cert_uniform.json instantiated for N = 2, ..., 8 lines: ... | VERIFIED (each)
check_sysF.py: ALL CHECKS PASS
crosscheck_F.py: ALL CROSS-CHECKS PASS
crosscheck_general.py: ALL GENERAL CHECKS PASS
check_uniform.py: ALL UNIFORM CHECKS PASS
check_affine_N9.py: AFFINE PREDICTION CONFIRMED
ALL F VERIFICATIONS PASS
```
(about 75 s). Requirements: Python 3 standard library only for `verify_F.py`, `uniform_instance.py`, `check_uniform.py`,
`check_affine_N9.py`, `crosscheck_general.py` (which also reads the auditor's `code_hostile_E/hv_cert.py`, standard library only) and
`model_Pn_ext.py`; `check_sysF.py` and `crosscheck_F.py` compare with E's sympy code; the LP scripts use `highspy`, `numpy`, `scipy`,
`python-flint`.
