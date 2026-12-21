Curated by Paata Ivanisvili

# Hostile audit A — `constructor_A.md` (upper tail for Kostlan's ensemble at speed $n$, N095)

Object: `targets/natural-upper-tail-kostlan/constructor_A.md`, 513 lines, md5 `eaecf64bce2bf69b608ebdd0fd7ebe5e` (checked before reading). Audit started 14:19 PT, 21 December 2026.
No file `blind_*` and nothing in the three sibling folders was read; `targets/NATURAL_SPEED_BRIEF.md` was read after the first complete pass. Every step of the report was re-derived independently; the proofs inside [KU] and [KL] were not re-audited, only their statements, their hypotheses and the places where they are used.
[KU] = `targets/kostlan-upper-tail/constructor_A.md` (version 2), [KL] = `targets/kostlan-lower-tail/constructor_A.md`.

## 0. Verdict

**VALID WITH FIXES.** I found no gap and no false step. The fixes F1–F6 (§6) are wording, credit and bookkeeping; none of them changes a proof step or a statement of Theorems 1, 2, 4, 5 or Proposition 12.9. Theorem 3 is correct as stated; only the sentence that identifies it with a lemma of [KU] is inaccurate (F1).

| Claim | Verdict | Novelty |
|---|---|---|
| Theorem 1 ($m=2$, speed $n$) | **VALID** | NEW AS FAR AS WE CAN TELL |
| Theorem 2 ($m\ge3$, speed $n$) | **VALID** | NEW AS FAR AS WE CAN TELL |
| Theorem 3 (joint tails) | **VALID**; F1 (wording) | NEW AS FAR AS WE CAN TELL |
| Theorem 4 (core estimate) | **VALID**; F3 (bookkeeping) | NEW AS FAR AS WE CAN TELL |
| Theorem 5 (every level) | **VALID** | NEW AS FAR AS WE CAN TELL |
| Proposition 12.9 (lower bound, optimality for $m=2$) | **VALID** | new for this ensemble as far as we can tell; standard method |

Consequence: with [KL] Theorem A, part (b) of N095 holds in full for Kostlan's ensemble on $\mathbb S^2$: $\mathbb P\{|N(f_n)/n-4\pi\nu_{BF}|>\varepsilon\}\le Ce^{-cn}$, and the speed is optimal on both sides. (To be recorded as verified only after the blind reconstruction.)
Two additions found during the audit (not part of the audited report) are in §7: A1, $\mathbb P\{N(f_n)\ge x\}\le Ce^{-cx^{2/m}}$ for all $x\ge Cn^{m/2}$ (short proof), and S1, a sketch that would give the natural speed for components of diameter $\ge\delta/\sqrt n$ when $m=3$.

## 1. Item by item

**§1.** (1.1): $\arctan s\le s$, and $\tan s\le2s$ on $[0,1]$ since $\tan s/s$ increases and $\tan1<1.56$. VALID. **(1.2)**: $(t+\frac\tau2)/\frac\tau2=1+\frac{2t}\tau\le\frac{2(1+t)}\tau$ for $\tau\le2$; the small balls are disjoint because $d(\pm a,\pm a')\ge\delta(a,a')$. VALID. **1.3**: the re-centring facts are [KU] (3.5)(a)–(d), quoted correctly ($|u_*|\le n$; $\|DT'\|\le1$, $\|D^2T'\|\le2$; $|T'(u_*+h)|\le2|h|$ if $|u_*||h|\le n/2$). VALID. **1.4** = [KU] (3.1), (3.2). VALID.
**1.5.** (T1) correct. (T2): checked against the text of Milnor's paper (Theorem 3 is in the part "added in proof"): "$X\subset R^m$ defined by polynomial inequalities $f_1\ge0,\dots,f_p\ge0$ with total degree $d=\deg f_1+\dots+\deg f_p$, then $\operatorname{rank}H^*X\le\frac12(2+d)(1+d)^{m-1}$" (Čech cohomology; rank $H^0$ = number of components). Quoted correctly. (T3) is the last statement of [KL] Lemma 10.2 (all $n\ge1$, all dimensions $\ge1$). (T4) correct.
**Lemma 1.1.** VALID: total degree $2d$ gives $(1+d)(1+2d)^{m-1}\le(1+2d)^m$; $d=0$ included.

**Lemma 2.1.** VALID. (a): the collar has exactly one side in $D_\Gamma$ (as $\partial D_\Gamma=\partial E_\Gamma=\Gamma$), $\mathbb R^m\setminus E$ is connected for $m\ge2$; the injectivity argument is correct; $\pi\psi(\Omega_\Gamma)$ is open, connected and relatively closed in $\mathbb{RP}^m\setminus\pi(Z(f))$ because $\overline{\Omega_\Gamma}$ is compact. (b)–(d) correct. No measurability is used.

**Lemma 3.1.** VALID: $2\sin^2(\delta/2)\ge0.4559\,\delta^2$ on $[0,\pi/3]$; $(\rho_1+\rho_2)a\le0.2a^2+\frac54(\rho_1+\rho_2)^2$ and $\frac54(\rho_1+\rho_2)^2+\rho_1\rho_2\le3(\rho_1^2+\rho_2^2)$; for $\delta>\pi/3$, $0.71<e^{-0.34}$ and $\pi^2/32<0.31$.
**Lemma 3.2.** VALID. (a): $|\alpha|\ge0.95$, $|w|^2\le2.3(1+|v|^2)$, exponent $2.3+|v|-1.7|v|^2\le2.45<3$. (b): for real $x'$ with $x'\cdot v'=0$ also $x'\cdot\bar v'=0$, so $|x\cdot\bar v'|\le\sin\delta|v'|$; the weights $e^{-4|v|^2-4|v'|^2}$ beat $e^{3(|v|^2+|v'|^2)}$; $\delta(x,x')\ge\frac12\delta(c_i,c_{i'})$; row sums $\le1+1$; $\mathbb E\Upsilon\le T/2$; Borell–TIS with $\sigma^2=2$ gives $e^{-T^2/16}$. The supremum of the weighted sum is the weighted sum of the suprema because the parameters of different $i$ are independent. **The re-centring at every point $x$ is what makes the constant 1 on the diagonal uniform in $r$**: correct and essential.
**Lemma 3.3.** VALID ((a) uses $D^2(g\circ T')=D^2g[DT',DT']+Dg[D^2T']$ at $T'(u_*)=0$; (c) uses $p_j$ on $|w|\le\sqrt D\le\alpha_0\sqrt n$).

**Lemma 4.1.** VALID. Checked in detail:
- $|x|\rho\le2r^2\le n/2$, so the whole of $\bar B(x,\rho)$ lies in the domain of $T'$ and lands in $\bar B(0,2\rho)$; $q$ is counted in the chart at $c$ but the images are the chart points at $\hat x$ of the same $q$ peaks.
- $D\le3c_0n\le\alpha_0^2n$ from $q\le(3n)^m$; $D/(9e^8\rho^2)\ge c_0C_1e^\lambda/(18e^8)\ge e^{\lambda+3}$, hence $3\rho\le\sqrt D/2$ and $\tau\le Me^{-\frac D2(\lambda+3)}$.
- On the component $U$ of $\{p\ne0\}$ neither factor of $p$ vanishes, so $|\cdot|<3\rho$ and $T_D>\tau$ on $U$, where $|P-T_D|\le\tau$: $P>0$ on $U$. Different peaks lie in different $U$ by Lemma 2.1(d) in the chart at $\hat x$. $1+2(2D+2)\le9D$; $(9D)^m\le2^{-m}q$.
- Few points ($c_0q^{1/m}<1$): $\rho\le\frac14$, the segment stays in $|u|\le\frac12$, Taylor at the critical point $u$ gives $|f|\le8C_2'M_*\rho^2$, and $C_1\ge8C_2'/c_0$ gives $G\ge\lambda\ge c_0q^{1/m}\lambda$ for **all** the points.
- Order: $\alpha_0,C_2'\to c_0\to C_1\to c_1$. No dependence on $r$, $n$, the load.

**Lemma 5.1.** VALID; the constant depends on $(m,c_1,C_1)$ only.
- (5.2): exchange of sums and the covering number $A_m$ are correct; (H) is used only for centres in $Y'$ and $\rho_t\le2r$.
- Step 2: $q_t\ge2^{-mt}\mathcal K$ gives $\mu_t\ge\log\frac{2^t\mathcal K^{1/m}}{4C_1r^2}\ge\lambda_0+t\log2$.
- Step 3: every $y\in\bar B(x,\rho_{t+1})$ has $q_t(y)\ge q_{t+1}(x)$, so $g(t)\ge\eta_{t+1}(x)^2$. $\eta\le(\max\eta)^{1-1/m}(q/\mathcal K)^{1/m}$ gives (5.4) with $\theta=\frac{m-1}{2m}$.
- Step 4: $p(1-\theta)=1$, $p=\frac{2m}{m+1}$; $w_t\le2w_{t+1}$ because $\lambda_0\ge1$; Young with exponents $1/\theta$, $p$; the induction closes for $B\ge\max(1,B^\theta(2^{p\theta}+1),1+2B^\theta)$, possible as $\theta<1$; $B=B(m)$.
- Step 5: $\operatorname{avg}\ell\le\log2\sum_tg(t)\le C(1+s)$ needs $p>1$, i.e. $m\ge2$; then $s\ge\lambda_0/B_1\ge1/B_1$ absorbs the $1$.
- **Sharpness test of the recursion.** One cluster that contains a fraction $\varphi$ of the points inside scale $2^{-t}$ has $\operatorname{avg}(q/\mathcal K)^{1/m}\mathbf 1=\varphi^{1+1/m}$ and $g=\varphi^2$: (5.3) gives $g\le w_t^{2m/(m+1)}$. So $p$ is exactly the exponent of the worst case, and for $m=1$ the sum over $t$ diverges logarithmically. The nested profile that saturates this at all scales was tested by linear programming (§5, D): the ratio stays below 2.
**Corollary 5.2.** VALID ($k\le2r^2$, $\frac{C_*k}{2c_2\mathcal K^{1/m}}\le\frac{C_*}{c_2C_0^{1/m}}$).

**6.1, Lemma 6.1.** VALID ($a_\beta=h_\beta\sqrt{\beta!}/c_{n,\beta}$, $c_{n,\beta}^2\ge2^{-|\beta|}$ for $|\beta|\le n/2$).
**Lemma 6.2.** VALID. (6.2) is the fundamental theorem of calculus in $\sigma_{j+1}$; the telescoping sum is correct with the convention $\int_{[w]}g=g(w)$; in the remainder both factors $(w-x_b)_{l}$, $(w-x_b)_{l'}$ occur, so value and gradient vanish at $x_b$ whether or not nodes coincide. (ii): $|a+\sum\zeta_iv_i|\le r+j\frac{2e}j(\rho+r)$ and $(j/2e)^j\le2^{-j}j!$. The bound does not depend on the positions of the nodes. Verified in exact rational arithmetic, also for repeated nodes (§5, B).
**Lemma 6.3.** VALID ($q^{2(n-j)}\le\max(q^n,q^{2n})$ covers $q>1$; $32^{d/2}<6^d$; exponents $6+\frac1{16}<7$ and $\frac18-\frac1{16}=\frac1{16}$).
**Lemma 6.4.** VALID: degree of $p_{b,l}$ is $\le2(k-1)+1=d$; block triangular matrix with unit diagonal blocks; Cauchy–Binet, Cauchy–Schwarz, Hadamard; exponent $2\cdot(m+1)\cdot2\sum\ell=4(m+1)\sum\ell$.

**Proposition 6.5.** VALID.
- $U_i=\mathsf D_i\mathsf R_i$ holds on all of $\mathcal H$ because $\mathsf R_ih\in\mathcal H_i$ (degree $\le2k_i-1=d_i$) and $\mathcal L_i$ reproduces values and gradients at the nodes. Hence $U\mathsf T=\mathsf D\mathsf A$ exactly.
- (6.4) for balls of very different radii: the factor for the row ball is $C2^{d_i}e^{4\gamma_1^2r_i^2}$, for the column ball $6^{d_{i'}}$, together $e^{C_7(r_i^2+r_{i'}^2)}$, and $\Delta_{ii'}^2\ge L^2(r_i+r_{i'})^2\ge L^2(r_i^2+r_{i'}^2)$. No conjugation is needed: the decay is quadratic in the distance and in both radii.
- Schur with the symmetric majorant $e^{-\Delta^2/64}$: $\|\mathsf E\|\le\frac12$, $\|\mathsf T\|^2\le\frac32$. $UU^{\mathsf T}\ge\frac12\mathsf D\mathsf A\mathsf A^{\mathsf T}\mathsf D^{\mathsf T}\ge\frac18\mathsf D\mathsf D^{\mathsf T}$, monotonicity of $\det$.
- $L$ depends on $C_7$ and the packing constant only, hence on $m$ only; it is fixed before $C_0$. The hypothesis $r_i\le\gamma_2\sqrt n$ is used for $\rho=\gamma_1r_i\le\sqrt n/10$ and $d_i\le n/2$.

**Lemma 7.1.** VALID. $\mathcal T\subset\liminf_l\{|Q_{1/l}|\ge v_{1/l}\}$: the segment $[x^0,x]$ stays in the convex ball, $\|D^2f_i\|\le C_2'M_i$ there; (7.1) with $Z_i-1$ is an open condition at $x^0$; a ball of radius $\epsilon/2$ fits. $\mathbb P^*(\mathcal T)\le\mathbb P(\liminf)\le\liminf$ of Markov bounds; $Q_\epsilon$ is jointly measurable. The linear change $(P,\nabla P)\to(f,\nabla f)$ has determinant $\varrho^{m+1}$. The factor $e^{-\frac12\cdot4(m+1)\Sigma_i}$ cancels $e^{+2(m+1)\Sigma_i}$ exactly, so $\int_{\mathcal X}$ is a plain volume. Powers of $M_i$: $k_i(m+1)\log M_i$, absorbed in $C_8k_i\log M_i$.
**Proposition 7.2.** VALID. With $\mathsf X=C_0^{1/m}$: gain $\frac12\mathsf Y_i=\frac{c_2}4\mathsf X\lambda_0r_i^4$, loss $4C_8\mathsf Xr_i^4$; the gain wins only through $\lambda_0=\frac12\log\mathsf X$, and $c_2,C_8$ do not depend on $C_0$. $M_i^2/16\ge\frac1{12}\mathsf X^3r_i^6\ge\mathsf Y_i$. The mixed events are handled by the geometric mean; $c_3=c_2/(64m)$.

**Theorem 4.** VALID; F3. 8.1: the multiplicity $CA$ is correct. 8.2: $r_a$ is the maximum over a finite non-empty set of powers of 3; every non-selected $a$ has an earlier selected $a'$ with $r_{a'}\ge r_a$ and $\delta<2Lr_{a'}/\sqrt n$; the load of $\mathfrak U_i$ is bounded by maximality or, if $(2L+1)r_i>\sqrt n$, by $|Y|\le(3n)^m$ (here $3\le36$). 8.3: $\Lambda\Theta\asymp\eta'nC_0^{-1/2}\log C_0$ against $|\mathcal N|e^{-\frac12c_3\Lambda}$: correct for all large $C_0$. 8.4: $\sum_{l<l_0}w_l\le\frac34$; the entropy uses $w_l\ge\frac142^{-l}$ and the gain uses $w_l\ge\frac142^{-(l_0-l)}$; $81^lq_l\ge\frac1481^{l_0}(3^{2m-4}/2)^{l_0-l}$ and $3^{2m-4}/2\ge4.5$ for $m\ge3$; $81^{l_0}\ge\frac1{81}\Theta^{2/m}\asymp n$.

**Theorem 3.** VALID; F1, F4. The selection only charges the load of a non-selected centre to peaks of the same function near a selected one; the condition defining $\mathfrak F$ involves the given $\kappa_a$ only, so the union bound is over deterministic families. $m\ge3$: $\sum r_i^4\ge(\sum r_i^{2m})^{2/m}$ and $(\sum_{\mathcal S}\kappa_a)^{2/m}\le(\sum_{\mathcal S'}\kappa_a)^{2/m}+C_0R^{2m}|\mathcal S|$ are correct.

**Theorem 1 (§10).** VALID; F5. (10.1): $v_{\min}|J|\ge(1+m)^{-(m+1)/2}(\frac s2)^m(m+1)(\frac{2\sqrt n}s)^m=b_mn^{m/2}$. Overlap: $2R_s/s+2\sqrt m\le4\sqrt m+\frac38$ for $s\ge16$. The sum of the exceptional terms is $(6+2+2+2)\eta v_{\min}|J|\le6\eta V$. I went through [KU] §10 term by term: (E1) uses Proposition E\_K, (E2) Hoeffding and finite range, (E4)–(E6) Lemma 9.8 (Lemmas 9.7, N, [KL] 6.3, 7.4, 9.5); Proposition J\_K enters only in (E3) and, through the one-chart mean $C_1(\sqrt2)$, in Lemma 9.4. $s$ is fixed before $M$; $M_4$ depends on $s,\eta$ only.

**Theorem 2 (§11).** VALID. The great $k$-sphere of a face is determined by the face chart, the free coordinates and $m-k$ lattice values (spacing $\ge\frac89$, at most $\frac94\sqrt n+1$ of them): $|\mathfrak S_k|\le C_{10}n^{(m-k)/2}$. On each of them $f$ is the $k$-dimensional ensemble **of the same degree $n$**, so Theorem 4 in dimension $k$ has speed $n$, not $n^{k/2}$. $M^{(k)}$ depends on $(m,\varepsilon)$ only, so (11.2) can be met by $s$ large. $\sum_{\Sigma}\eta_kn^{k/2}\le C_{10}\eta_kn^{m/2}=\frac{\eta b_mn^{m/2}}{2(m-1)(m-1)!}\le\frac x2$. The number of spheres is absorbed by $e^{-cn}$. No other term of [KU] 12.7 uses the joint part of Proposition J\_K$^{\rm mix}$.

**§12.** Corollaries 12.1, 12.2: VALID. Lemma 12.4: VALID (superadditivity; the definition agrees with $\nu(\ell)$ of items (11), (16), (17) of the sheet). **Proposition 12.5**: VALID. (a) $f^{c,O}-t=\varrho g_c$; $|Y_t|\le2(1+4n)^m$ because $g_c$ divides the polynomial $P^2-t^2(1+|u|^2/n)^n$ of degree $\le2n$ with a continuous cofactor and $\{p\ne0\}$ is dense; (b) $\operatorname{Re}(1+w\cdot w/n)>0$ for $|w|<\sqrt n$, so the branch is holomorphic; (c) $c_0\cdot10n\le\alpha_0^2n$; (d) the density bound is uniform in the value; (e) $\{M+|t|>M_i\}\subset\{M>M_i/2\}$; (f) one of the two caps carries half of the load, admissibility depends on projective angles only, and the antipodal degeneracy never occurs because only one cap per ball is used; the factor $2^{|I|}$ is absorbed.
**Lemma 12.6**: VALID. $|T_j(u_j+h)-A_jh|\le2|h|^2/\sqrt n\le\frac12$; compactness in $(A_j,s'_j)$; the coupling $h_n\to F$ is global on $\mathbb R^m$, so the stability lemma applies as stated; reverse Fatou with the uniform $L^2$ bound of 12.5(ii). **Lemma 12.7**, **Lemma 12.8**: VALID (translation of a Gaussian vector keeps the density bounds; Lemma 9.7 is re-proved with $f$ in place of $P$, which is necessary because $f-\tau$ is not a multiple of $P$ for $\tau\ne0$).
**Theorem 5**: VALID. $\{f=t\}\cap(-C_j)=-(\{f=(-1)^nt\}\cap C_j)$; $\nu_{-t}=\nu_t$; total $6+8=14$ terms $\eta v_{\min}|J|\le7\eta V$.
**Proposition 12.9**: VALID. $S\ge\frac12$ on the boundary of each of the $q^m$ boxes and $-\frac12$ inside; $\rho=\sqrt{2qm}\le\sqrt n/10$ for $n\ge200qm$; $\varrho_q^2\asymp q\log(q+1)\ll q^2$, which makes $|I|q^m/V_n\to\infty$; $\|h\|^2\le C(q)n^{m/2}$; Markov for the number of spoiled centres; Cameron–Martin with $\mathbb P\{\langle h,f\rangle>2\|h\|\}<0.03$.

## 2. Order of constants, uniformity, small $n$, measurability

§14 is correct. The critical point is that $L$, $C_L$, $A_m'$, $c_2$, $C_8$ are fixed before $C_0$: checked (they come from Lemmas 3.2–6.4 only). $C_0$ then depends on $\eta'$ only, and $M$ on $C_0$, $R$, $A$. All estimates are uniform in the number of balls (they are products), in the radii $1\le r_i\le\gamma_2\sqrt n$ and in the loads. Bounded $n$: Theorem 4 and Theorems 1, 2, 5 by enlarging $C$; Theorem 3 because the counts are bounded for $n<n_4(R)$.
Outer probability is needed only for the choice of the peaks; every use is monotone or countably subadditive. (E3) and $\mathcal E_\Sigma$ are bounded by inclusion.

## 3. Quoted repository results

| Used | Statement there | Hypotheses met |
|---|---|---|
| [KU] (3.1)–(3.9) | as quoted | yes |
| [KU] Prop. E\_K, Lemma 6.1 | $n\ge400$, admissible families | yes |
| [KU] Lemmas 9.4, 9.7, 9.8, (9.1)–(9.6), (10.1) | as quoted | yes; one-chart mean of Prop. J\_K needs $n\ge n_J(\sqrt2)$ (kept) |
| [KU] Lemma 12.1, (12.1)–(12.4), Lemma 12.6, 12.7 | as quoted | yes; one-chart mean needs $n\ge n_J(\sqrt m)$ (F5) |
| [KU] Lemma U\_K$^{(k)}$ (12.10) | stated for $2\le k\le m-1$, $k$-charts on possibly different great spheres | **not** the statement of Theorem 3 (F1) |
| [KL] Theorem A, Lemmas 7.4, 8.1, 8.3, 8.4, 9.1, 10.2, 11.1 | as quoted | yes |
| Lemma H′ of `nodal-concentration-bf/constructor_B.md` (Remark 9.1) | exponential joint tails $\Rightarrow$ $Pe^{-c\eta\lvert J\rvert/(4P)}$ | yes |
| NS16 Theorem 1, Theorem 3 with §2.2 | mean of $N(f_n)$, as recorded in item (8) | yes |

## 4. Attempts to break the theorem

1. **One overloaded ball.** To have $\asymp D^m$ components in a ball of radius $r$ ($D\ge r^2$) the field must be of size $e^{-\frac D2\log(D/r^2)}$ there, i.e. all $\asymp D^m$ coefficients of degree $\le D$ must be small: cost $\asymp D^{m+1}\log(D/r^2)$. Theorem 4 only claims cost $\ge c\,r^2D\log(D/r^2)$ with $D=C_0^{1/m}r^2$. Consistent, with room $D^m/r^2$.
2. **Many balls, optimisation.** Excess $\varepsilon n^{m/2}=\sum D_i^m$ at cost $\sum D_i^{m+1}\log(D_i/r_i^2)$: the cost per component grows with $D_i$, so the cheapest way is $D_i=O(1)$ in a positive fraction of all unit balls, at cost $\asymp n^{m/2}$ (this is Proposition 12.9). For $m=2$ this is $n$; for $m=3$, $n^{3/2}\gg n$. Numerically (§5, E) the cost per component of an explicit pattern has its minimum at a small bounded degree and then grows.
3. **Lower-dimensional concentration.** $m=3$, all the excess in a unit tube about a great circle: load $\varepsilon n$ per unit ball, $D\asymp n^{1/3}$, total cost $\asymp\sqrt n\,n^{4/3}=n^{11/6}\gg n^{3/2}$. About a great 2-sphere: $D\asymp n^{1/6}$, cost $n\cdot n^{2/3}=n^{5/3}\gg n^{3/2}$. In between only convexity is seen; nothing is cheaper than spreading.
4. **Large amplitude instead of small values.** A shift by $A\ell^{2j}g$ ($\ell$ linear) makes $f$ relatively small only near $\{\ell=0\}$ and gives at most the components of $f$ in that band; a shift $h$ that itself creates $\varepsilon n^{m/2}$ components must be $\gtrsim1$ on a positive fraction of the sphere, so $\|h\|^2\ge cn^{m/2}$ by the mean-value inequality for the Bombieri norm (Proposition 12.9 is of this type).
5. **Clusters.** Peaks concentrated at one point or on nested scales are the danger for the density bound (determinant $\to0$). The nested profile $g(t)\asymp(s/t)^{2m/(m+1)}$ is the worst case of Lemma 5.1; it is summable exactly for $m\ge2$, and the linear programme (§5, D) confirms a bounded ratio there.
6. **Peaks on a hypersurface of low degree** do not matter: only $k=\lceil r^2\rceil$ points are used and the test polynomials are products of linear factors, so no general-position hypothesis enters. This is also why the exponent is $r^4$ and not $r^{2m}$ (the loss for $m\ge3$).
7. **Antipodal degeneracy.** At level $0$ peaks live in $\mathbb{RP}^m$; at levels $t\ne0$ only one of two antipodal caps is used per ball. Two balls with centres $c$, $-c'$: all bounds involve the projective angle only, so nothing changes.
8. **$m=1$ control.** The proof breaks where it should: $p=1$ in Lemma 5.1 and $\mathbb R\setminus E$ disconnected in Lemma 2.1.
None of these gives a contradiction. I regard the theorem as safe.

## 5. Numerics (evidence only; `code_audit_A/check_audit.py`, output `check_audit.out`; about one minute on one core)

(A) Lemma 3.1 on $4\cdot10^5$ parameters concentrated at $\delta\approx\pi/3$, $\rho\approx\sqrt n/10$: $\log(\mathrm{LHS}/\mathrm{RHS})\le-0.005$; the weighted covariance bound of Lemma 3.2(b) for $m\le4$, $4\cdot10^4$ samples: $\le-0.009$. (B) Lemma 6.2 in exact rational arithmetic for generic (not ridge) polynomials in two variables, $k=2,3$, clusters down to $10^{-6}$ and repeated nodes: degree $\le2k-1$, value and gradient reproduced exactly at every node. (C) The operator inequality $UU^{\mathsf T}\ge\frac18\mathsf D\mathsf D^{\mathsf T}$ (stronger than the determinant test of the report), $n=2500$, families $k=(4,1)$, $(9,1,1)$, $(4,4)$, six random configurations each: smallest generalised eigenvalue $\ge0.94$ for separation $1.5(r_i+r_{i'})$ and $1.0$ for $2(r_i+r_{i'})$; at separation $1.0(r_i+r_{i'})$ it can be as small as $0.002<\frac18$, so a separation constant is really needed. (D) Lemma 5.1: the minimum of $\operatorname{avg}G$ under the averaged form of (H) by linear programming ($m=2$, $\mathcal K=300,900$; uniform, one cluster, hierarchical, pairs, extremal nested profile): $\mathcal K^{1/m}\max(\lambda_0,\operatorname{avg}\ell)/\operatorname{avg}G\le1.98$, no growth with $\mathcal K$. (E) see 4.2. (F) see S1 in §7. The constructor's `check_core.py` was re-run: identical output.

## 6. Fixes

**F1 (required, wording; §0 Theorem 3, §14 row 10).** Replace "this is Lemma U\_K$^{(k)}$ of [KU] §12.10 for $k=m=2$" by: "this is the analogue for $k=m=2$ of Lemma U\_K$^{(k)}$ of [KU] §12.10, which is stated there for $2\le k\le m-1$ and for $k$-charts that may lie on different great $k$-spheres; that lemma is not proved here". Reason: the Vitali step charges a non-selected centre to peaks of the same function; peaks of $f|_{\Sigma}$ and $f|_{\Sigma'}$ on different spheres are unrelated. **Consequence for the sheet:** its sentence (lines 940–942) speaks of "the $k$-dimensional Kostlan ensemble in separated boxes", which for $k=2$ *is* Theorem 3; read literally it would now give $N^{\ge\delta}$ at the speed $n^{3/2}$ for $m=3$. That conclusion is not proved: [KU] 12.8 needs boxes on different great 2-spheres of $\mathbb S^3$. The sentence must be reworded (done in `n095_text.tex` (iv)); see also §7, S1.
**F2 (required, credit; §16 and the sheet).** The bound of the number of components by a low-degree approximation is the mechanism of Diatta–Lerario (Theorem 8), Ancona (Theorem 1.5) and, by other means, Gayet–Welschinger; Kergin interpolation for Gaussian vectors at clustered points is used by Gass–Stecconi (PTRF 190 (2024)) and Ancona–Letendre (Anal. PDE 18 (2025)); local bounds for clustered points of Gaussian analytic functions: Nazarov–Sodin (CMP 310 (2012)). The interpolation formula is Kergin's in Micchelli's form (1980). §16 mentions the first three only for their results and the others not at all. Also say that Diatta–Lerario's bound $\mathbb P\{b(Z(f_n))\ge\alpha n^m\}\le\gamma_1e^{-\gamma_2n}$ has the same speed $n$, for counts of maximal order; Theorem 2 contains it for the number of components.
**F3 (bookkeeping; 8.2–8.4, §14).** State once: "$C_0(\eta')$ satisfies $C_0\ge C_9$, $C_0\ge(3/\gamma_2^2)^m$, $c_3\Lambda\ge2$ and the displayed condition of 8.3 ($m=2$), resp. $C(l+1)+\log(C_0/\eta')\le\frac12c_3\Lambda81^l$ for all $l\ge0$ ($m\ge3$); each of these holds for all sufficiently large $C_0$, so they are compatible." In §14 add $C_0\ge(3/\gamma_2^2)^m$ to the list.
**F4 (reference; §9, small $n$).** "By Lemma 1.1" should be "By Lemma 2.1(a), (b)": a.s. $N(P_a;E_a)\le|Y|\le(3n)^m$.
**F5 (two half-sentences).** After (10.4): "(Theorem 4 is applied with $M_4$; $(\cdot-M)_+\le(\cdot-M_4)_+$.)" In 11.2: "$n_J(\sqrt m)$ is kept, for [KU] Lemma 12.6."
**F6 (sheet text, §17).** The proposed text omits that item (10) is superseded entirely: the first bound for every $m\ge2$, and, since $N^{\ge\delta}\le N$, also the bound for $N^{\ge\delta}$, whose speed improves from $n^{m/(2(m-1))}$ to $n$ for $m\ge3$ (for $m=2$ it is contained in Theorem 1). "Natural" and "optimal" must be restricted to $m=2$. Use the notation $\nu_{BF}(\ell)$ of item (17) for the level constant. Corrected pieces: `code_audit_A/n095_text.tex`.

## 7. Additions (not in the report; each needs its own independent check before use)

> **A1.** Let $m\ge2$. There are $C<\infty$, $c>0$ depending only on $m$ with $\mathbb P\{N(f_n)\ge x\}\le C\exp(-c\,x^{2/m})$ for all $n\ge1$ and $x\ge Cn^{m/2}$. In particular $\mathbb P\{N(f_n)\ge\alpha n^m\}\le C_\alpha e^{-c_\alpha n^2}$ for every $\alpha>0$.

*Proof.* A.s. $\mathbb S^m\setminus Z(f)$ has $N(f)+1$ components (each of the disjoint closed hypersurfaces separates $\mathbb S^m$, $m\ge2$), and a component of $\mathbb{RP}^m\setminus\pi(Z(f))$ has at most two lifts; so $N(f)\le2|Y|$. Let $|\mathcal N|\le C_{11}n^{m/2}$ and let $C_0=C_0(m)$ be fixed below. If $N(f)\ge x\ge4C_0C_{11}n^{m/2}$, then
$\frac x2\le|Y|\le\sum_{\mathcal N}\kappa_a\le C_0|\mathcal N|+\sum_{\mathcal A}\kappa_a$, so $\sum_{\mathcal A}\kappa_a\ge\frac x4$, and 8.2 gives a family as in (8.2) with $\Theta=x/(4A_m'C_LC_0)$. $m=2$: the union bound of 8.3 is $\exp(-\frac12c_3\Lambda\Theta+2C_{11}n)\le e^{-\frac14c_3\Lambda\Theta}$ if $x\ge Cn$. $m\ge3$: in 8.4, $|\mathcal N|/q_l\le4C_{11}n^{m/2}2^l3^{2ml}/\Theta\le C(m)2^l3^{2ml}$
(as $x\ge4C_0C_{11}n^{m/2}$), so one $C_0(m)$ makes the entropy $\le\frac12c_3\Lambda81^l$ for all $l$; the total is $\le(C\log n+2|\mathcal N|)\exp(-c\,\Theta^{2/m})$, and $x^{2/m}\ge C^{2/m}n$ absorbs the prefactor. For bounded $n$ the count is bounded by $2(3n)^m$. $\square$

So for $m=2$ the upper tail is $e^{-cx}$ in the whole range $Cn\le x\le n^2$. For the number of components this improves the speed $n$ of Diatta–Lerario's Theorem 8 to $n^2$; for $m=2$ and curves within $an$ of the maximal number of ovals, Bayraktar–Karaca (C. R. Math. 362 (2024)) state $Cn^2e^{-n^2}$. New as far as we can tell for general $\alpha$ and for $m\ge3$ (same searches as §8).

### S1. Suggestion: large components at the natural speed for $m=3$ (sketch, **not** verified; not part of the audited report)

The obstacle named in F1 can apparently be avoided, because great $k$-spheres of one pencil decouple in the density bound although their overloaded balls may be close to each other.
*Decoupling.* Fix a face chart $i$ and the set of $k$ free coordinates. The spheres are $\Sigma_\tau=\mathbb S^m\cap\operatorname{span}(e_\tau,e_l:l\text{ free})$, $e_\tau=(e_i+\sum_{l\,{\rm fixed}}\tau_le_l)/|\cdot|$. For $x=se_\tau+y$, $x'=s'e_{\tau'}+y'$ the covariance is
$(ss'g_{\tau\tau'}+y\cdot y')^n=\sum_j\binom njg_{\tau\tau'}^j(ss')^j(y\cdot y')^{n-j}$, $g_{\tau\tau'}=e_\tau\cdot e_{\tau'}$. If the $\tau$'s are $D/\sqrt n$-separated with $D=D(m,\kappa)$ large, then $(g_{\tau\tau'}^j)_{\tau,\tau'}\ge\frac12I$ for all $j\ge\kappa n$, and it is $\ge0$ for every $j$; by the Schur product theorem the covariance matrix of any jets on the spheres is
$\ge\frac12\bigoplus_\tau$ (covariance of the jets on $\Sigma_\tau$ of the part of $f|_{\Sigma_\tau}$ of degree $\ge\kappa n$ in $s$). In the region of the cells $s\ge(1+m)^{-1/2}$, and there the part of degree $<\kappa n$ of an element of $\mathcal H_c^{(d)}$, $d\le\vartheta n$, has norm $\le e^{-cn}$ ($\kappa,\vartheta$ small), so Proposition 6.5 holds for the truncated ensemble on each sphere (with a smaller $\gamma_2$).
(For the Bargmann–Fock field the covariance is a product, and the decoupling is immediate: $\operatorname{Cov}\ge\frac12\bigoplus_t\operatorname{Cov}_t$ for parallel $k$-planes at mutual distance $\ge D$.) In Lemma 3.2(b) the row sums stay bounded, because the Schur test is applied for fixed parameters $x_i\in\mathfrak B_i$. Numerical check (§5, F; exact covariances, 90 digits): three great 2-spheres of $\mathbb S^3$ at mutual distance $D/\sqrt n$ with six points on each, all in one ball: the smallest eigenvalue of the joint covariance relative to the direct sum is $0.20$, $0.79$, $0.98$ for $D=1,2,3$, the same for spread-out points and for clusters of relative size $10^{-3}$, and for $n=400$ and $n=2500$.
*Consequence.* Proposition 7.2 would hold jointly for families of overloaded balls on all spheres of a $D$-separated class, and the union bound of §8 over all $\asymp n^{m/2}$ unit balls of these spheres would bound the total excess on the $k$-dimensional pieces with probability $1-Ce^{-cn^{m/k}}$ (natural speed for $k=2$). As $N^{\ge\delta}$ needs only pieces of dimension $\le m-1$ ([KU] 12.8, with a grid in the face charts), this would give
$$\mathbb P\{N^{\ge\delta}(f_n)>(\nu+\varepsilon)V_n\}\le Ce^{-cn^{m/(m-1)}}\qquad(m\ge3),$$
that is, **the natural speed $n^{3/2}$ for $m=3$**, and $R^{2m/(m-1)}$ for the Bargmann–Fock field on $\mathbb R^m$. This deserves a constructor; the grid bookkeeping and the details for the truncated ensemble are unchecked.

## 8. Literature (14:33–14:50 PT)

Searches: 46 arXiv API queries (Kostlan with concentration, tail, large deviations, rarefaction, components, topology, density; nodal components/domains with concentration; overcrowding; Kergin interpolation; moments of critical points; recent papers by Bayraktar, Lerario, Muirhead, Nguyen, Sodin; all of 2025–26 for nodal and level-set components), 10 web searches, the citation lists since 2024 (one database) of NS09, NS16, GW11, RV19, DL22, Anc20, ANW25, McAuley, Lakshmi Priya, Muirhead–Wigman, Gass–Stecconi and Ancona–Letendre, and the texts of DL22, Anc20, Bayraktar–Karaca, Muirhead–Wigman, Gass–Stecconi, Ancona–Letendre at the relevant places.
- **Upper tail near the mean for Kostlan, $m\ge2$:** nothing found at any speed. Diatta–Lerario Theorem 8: speed $n$ for $b(Z(f_n))\ge\alpha n^m$; their Theorem 5 gives $\mathbb P\{N\ge\tau n^{m/2}\}\lesssim n^Ce^{-c\tau^{2/m}}$, effective only for $\tau\gg(\log n)^{m/2}$. Ancona Theorems 1.2, 1.3: maximal or almost maximal hypersurfaces. Rivera–Vanneuville: concentration for Kostlan "not known (neither from below nor from above)". McAuley 2026: stationary Euclidean fields, super-polynomial. Muirhead–Wigman Theorem 1.2: speed $n$ for the *area* of the giant component; the report's quotation is correct.
- **Theorem 1: NEW AS FAR AS WE CAN TELL. Theorem 2: NEW AS FAR AS WE CAN TELL. Theorem 3: NEW AS FAR AS WE CAN TELL** (overcrowding bounds in print concern zeros in one variable and nodal length, not component counts). **Theorem 4: NEW AS FAR AS WE CAN TELL. Theorem 5: NEW AS FAR AS WE CAN TELL. Proposition 12.9:** elementary Cameron–Martin argument, no reference found.
- **Methods.** Known ingredients and their sources: F2. New as far as we can tell: the averaging lemma (Lemma 5.1), the selection of $\lceil r^2\rceil$ peaks whose total smallness beats the degeneracy of the joint density, density bounds with an explicit dependence on the number of points for families of balls of different sizes (Proposition 6.5; Gass–Stecconi and Ancona–Letendre work with a fixed number of points and qualitative constants), and the use of the core estimate on the great subspheres that carry the walls.

## 9. For the coordinator

1. After the blind reconstruction: item (10) is superseded (F6); part (b) of the problem is then settled for Kostlan's ensemble on $\mathbb S^2$. The sentences of the sheet that change are listed at the end of `n095_text.tex`.
2. Decide whether A1 (§7) goes on the sheet; it needs an independent check. It is written as an optional block in the LaTeX file.
   Decide also whether to launch S1 (§7) as a new target: large components at the natural speed in dimension three, for this ensemble and for the Bargmann–Fock field.
3. In the merged item, the shared part of the four reports is: peaks, property (H), Lemma 5.1, Corollary 5.2, the first-moment lemma, the Vitali union bound; the ensemble-specific part is the growth bound and the joint density bound.
