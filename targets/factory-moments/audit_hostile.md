# Hostile audit — factory-moments (P047-Q2 / N186)

Auditor: hostile auditor (first audit), 2026-12-08. Curated by Paata Ivanisvili.
Audited version: `constructor_A.md` (first pass, file dated 2026-12-08 15:35) and `NOTE.md` (15:36), code `code_A/check_B1.py`.
Scratch code of this audit: `code_hostile/`. `blind_reconstruction.md` was not read.

Status of this file: FINAL. Per-item verdicts: §0–§8; numerics §9; literature and novelty §10; fixes §11; verdict table and overall
verdict §12.

## 0. Reused toolbox from [BF] (`paper/bernoulli-factory/main.tex`) — checked against the TeX

| cited item | what constructor A uses | check |
|---|---|---|
| [BF, Lemma 2.1] (elevation, l. 126–144) | $c^{(n)}_k(P)=\sum_jH_{n,m}(k,j)c^{(m)}_j(P)$, hypergeometric law with mean $k/n$; $\mathcal B^+_m\subset\mathcal B^+_n$; $\preceq_n\Rightarrow\le$ | verbatim |
| [BF, Lemma 2.2] (l. 146–161) | (a) $1/n\le\Delta_n\le n^{-1/2}$; (b) $\Delta_n(y)\le\Delta_n(x)+\lvert y-x\rvert$; (c) $\Delta_n\le\Delta_m\le2\Delta_n$ for $m\le n\le2m$ | verbatim. The squared form $\Delta_n(y)^2\le\Delta_n(x)^2+\lvert y-x\rvert\Delta_n(x)$ is in the *proof* of (b), not in the statement; it is correct (re-derived). |
| [BF, Lemma 2.3] (l. 167–182) | moments $\le C_\beta\Delta^\beta$ for $\beta\ge1$, binomial and hypergeometric ($m\le n$, $x=k/n$, bound in $\Delta_m(x)$) | verbatim |
| [BF, Prop. 2.4] (l. 187–218) | fair-coin Result 3, both directions, any $S\subset[0,1]$ | verbatim |
| [BF, Def. 5.1, Lemma 5.2] (l. 358–382) | QI of order $q$, $n\ge\max\{q,2q-2\}$, (R), (Loc) with $\Delta_n(k/n)/2$, ($\Lambda$) with $\Lambda_q\ge1$ | verbatim (constructor writes "Def. 5.1, Lemma 5.2"; in the TeX they are `def:qi`, `lem:qi` of §5 — numbering consistent with amsart section numbering) |
| [BF, Lemma 6.1] (l. 453–481) | HNP barrier inequality for every exponent $>0$, $\theta\ge\theta_0$, all $m\ge1$, $0\le k\le2m$; $\Delta^\beta\le\varphi\le(\theta+1)\Delta^\beta$ | verbatim (the lemma is stated with exponent "$\alpha>0$"; constructor renames it $\beta$) |
| [BF, Lemmas 7.2, 7.3] (l. 536–563) | filling + rounding | the proof of Lemma 7.2 uses only (a) coefficient range, (b) dyadic consistency, (c) sandwich of Prop. 7.1, plus (d) for the rate; with (d) dropped the conclusion is exactly (F). Re-derived (F) and (0.1): correct, including $\sum_{m=n}^{2n-1}((m+1)^\alpha-m^\alpha)=(2^\alpha-1)n^\alpha$ and the bound $n_0^\alpha$ for $m<n_0$. |

Verdict on the toolbox: **VALID** (all statements match the audited source; (F) is a correct specialization).

Small elementary facts (Δ)(i)–(iii) of §0: re-derived. (i) both entries of the max scale by $\le\sqrt{m/n}$; (ii) from $D^2\le d^2+td$ (case $d<D/2$ gives $td>\frac34D^2$); (iii) $\operatorname{Var}(J/m)=x(1-x)/(2m-1)$ for $H_{2m,m}(k,\cdot)$, $\mathbf E|T|\le(4(2m-1))^{-1/2}\le(2\sqrt m)^{-1}$; Hoeffding's lemma per summand gives $\mathbf Ee^{t|K-np|}\le2e^{nt^2/8}$. **VALID.**

## 1. Lemma 0.1 (weighted Bernstein inequality)

Re-derived. Rescaling $|P'(t)|\le d\|P\|/\sqrt{1-t^2}$ from $[-1,1]$ to $[a,b]$ gives $|P'(x)|\le d\|P\|_{[a,b]}/\sqrt{(x-a)(b-x)}$, hence $C_1=1$.
Induction ($u\le\frac12$, $I=[u/2,1-u/2]$, $u$ interior to $I$): $\min_I\varphi=\varphi(u/2)$, $\varphi(u/2)^2=\frac u2(1-\frac u2)\ge\frac38u\ge\frac38\varphi(u)^2$;
$(u-\frac u2)(1-\frac u2-u)=\frac u2(1-\frac32u)\ge\frac u8\ge\varphi(u)^2/8$; so $C_{s+1}=\sqrt8(8/3)^{s/2}C_s$. (0.2): $\Delta_{d^2}(u)=\max\{\varphi(u)/d,d^{-2}\}$;
in the second case Markov on $[0,1]$ ($\|P'\|\le2d^2\|P\|$, iterated) gives $2^s\Delta_{d^2}(u)^{-s}$; $u\in\{0,1\}$ falls in this case. **VALID.**

Notation (fix F1, §11): the letter $C_s$ denotes these Bernstein constants (also $C_r$ in Theorem B(b), $C'_{q+1}$ in Lemma A1) *and* the
[BF, Lemma 2.3] moment constants ($C_M$ in (A′), (B′), $C_B$; $C_1,C_{\beta+1}$ in $c_*$; $C_L$ in $C'_B$; $C_{2\beta}$ in $K_3$). I checked every
occurrence: each is used with the right meaning, but one family must be renamed.

## 2. §1 Reformulation

"Only if": [BF, Prop. 2.4(a)] gives (i), (ii′), (iii), (iv) and $T_n:=h_n-g_n=\P_\cdot(N>n)$, and $\mathbf E_pN^\alpha=\sum_{n\ge0}((n+1)^\alpha-n^\alpha)T_n(p)$.
"If": (iv) gives $g_m\le g_n$ and $h_n\le h_m$ for $m<n$, so $T_n(p)$ is nonincreasing in $n$; hence $\sum_{n\in\mathcal L}n^\alpha T_n(p)\le C_\alpha\sum_nn^{\alpha-1}T_n(p)$,
and (F) applies to the dyadic subsequence (consistency along $\mathcal L$ is (iv) chained). The text omits this one-line monotonicity
remark (fix F2). **VALID WITH FIXES** (F2).

## 3. Proposition A0, Lemma A1, Theorem A and its Remarks

**Proposition A0.**
- (A′): $f_n-f=\mathrm{QI}_nR-R$ with $|R(p)|\le\varepsilon_n$; node bound $1+|z-p|/\Delta\le\frac32(1+u_k)$ from (Loc) and [BF, 2.2(b)];
  $(1+u)^M\le2^{M-1}(1+u^M)$; binomial moments; total $\le\varepsilon_n[\Lambda_q(\frac32)^M2^{M-1}(1+C_M)+1]\le C_B\varepsilon_n$ ✓.
- (B′): $P\in\Pi_q\subset\Pi_n$ cancels by (R) in both degrees and [BF, 2.1]; nodes of $\lambda_{2n,k}$ lie within $\Delta_{2n}(x)/2\le\Delta_n(x)/2$;
  hypergeometric moments in $\Delta_n(x)$ ✓.
- Consistency: $c_n-c_{2n}=C_B\varepsilon_n$ ✓.
- Coefficient range: $\sum_iw_{k,i}=1$ by (R) for constants, and $|z-k/n|\le\frac12n^{-1/2}$ ✓.
- Tail: $m'>m/2$ and $\mathcal L\subset\{2^\ell\}$ ✓. Moment sum by interchange, with $\sum_{n\in\mathcal L,n\le m}n^\alpha\le m^\alpha/(1-2^{-\alpha})$ ✓.
- The minimizer in $\varepsilon_n$ exists: the objective is convex, continuous and coercive, since the weight is $\ge(1+1/\Delta)^{-M}>0$ ✓.

**VALID.**

**Lemma A1.** Checked: $T^q_xQ_0=Q_0$; the Taylor remainder; (0.2) with $d=2^i$; (Δ)(i) with $m=4^i\le4^J\le n$; (Δ)(ii) for $u\in[x,y]$;
$\|Q_i\|\le E_{2^i}+E_{2^{i-1}}\le2E_{2^{i-1}}$; $C''=2^{q+1}C'_{q+1}/(q+1)!$ ✓. **VALID.**

**Theorem A.** Here $J=\lfloor\ell/2\rfloor$. Both sums are evaluated exactly; the geometric ratio $2^{\alpha-(q+1)/2}$ is $<1$ because $q+1>2\alpha$. Also
$4^{i\alpha}E_{2^i}\le c_\alpha^{-1}\sum_{2^{i-1}<k\le2^i}k^{2\alpha-1}E_k$ ✓. **VALID.**

**Remarks on Theorem A.**
- Remark 1 is VALID: apply A0 with any exponent $\alpha'<s$; the tail bound itself needs only $\sum_\ell\varepsilon_{2^\ell}<\infty$.
- Remarks 3 and 4 are VALID (heuristic content, correctly labelled).
- Remark 2 (novelty) is correct but understated (fix F3).
  - Take Taylor's Prop. 3.3 with $\alpha_j:=E_{2^j}(f)$ in place of $C4^{-qj}$. Branch $j$ then has probability $2\gamma_j=4(E_{2^j}+E_{2^{j-1}})$
    and budget $L4^j$, so $\mathbf EN^\alpha\le n_{\rm base}^\alpha+4L^\alpha\sum_j4^{j\alpha}(E_{2^j}+E_{2^{j-1}})<\infty$ under (B$_\alpha$). This holds uniformly in $p$,
    because the law of $N$ does not depend on $p$.
  - Transfer to HNP's rounds. The branch is chosen by reading fair bits until the dyadic interval is inside one branch interval, with
    branches ordered $0,J+1,J+2,\dots$. Then $\P(\text{more than }t\text{ bits})\le2^{-t}(1+\#\{j:\sum_{l>j}2\gamma_l\ge2^{-t}\})\lesssim(1+t/\alpha)2^{-t}$,
    since $\sum_{l>j}\gamma_l\lesssim4^{-j\alpha}$. The final coefficient coin needs a geometric number of fair bits. Both add variables with all
    moments finite.
  - So Theorem A is a routine consequence of Taylor's Lemmas 3.1–3.2 in both counting conventions. The sandwich proof given here is
    independent and gives the explicit $\varepsilon_n$-tail.

## 4. Lemma B1 (one-bump localized sandwich)

Parameters: $Lc_*=\gamma/((\theta+1)2^{2\beta}(C_1+C_{\beta+1}))<2^{\beta/2}2^{-2\beta-2}<1$ ✓. $A\ge2\cdot3^L\ge2^{1+L/2}$ (needed in Step 4) ✓.
$|(\log\mathcal K)'|=L|u|/(1+u^2)\le L/2$ ✓.

- **Step 1, (4.1).**
  - Taylor case: $W(x)\ge3^{-L}aw^{-\beta}$ for $|x-\xi|\le2w$ ✓.
  - Far case: $|y-x|>|x-\xi|/2$ and $1+|x-\xi|/w\le\frac32|x-\xi|/w$, so the product equals $a$ exactly ✓.
  - The hypothesis $\Delta\le w$ is not used in Step 1 (harmless).
- **Step 2(a).** Uses $e^{-t}\ge1-t$ and [BF, 6.1] at $m=n$. Then $\varphi_n(J/n)\le(\theta+1)2^{\beta-1}(\Delta_n(x)^\beta+|T|^\beta)$, with hypergeometric moments for
  $s=1$ and $s=\beta+1$. The choice of $c_*$ gives exactly $\gamma2^{-\beta-1}\Delta_n(x)^\beta\le\frac\gamma2\Delta_{2n}(x)^\beta\le\frac\gamma2\varphi_{2n}(x)$ ✓.
- **Step 2(b).**
  - Jensen needs $\beta/2\ge1$, true since $q\ge1$ ✓.
  - $\mathbf E[\frac Kn(1-\frac Kn)]=p(1-p)(1-\frac1n)\ge\frac12p(1-p)$ needs $n\ge2$, true since $n\ge N_b\ge n_0\ge2$ ✓.
  - $\gamma2^{-\beta-1}\le\frac142^{-\beta/2}$ ✓.
- **Step 3 (resolved regime).**
  - $c^{(2n)}_k(B_n[W\varphi_n])=\mathbf E[(W\varphi_n)(J/n)]$, so the coefficient identity is right.
  - The brace is $\ge\frac\gamma2W(x)\varphi_{2n}(x)\ge\frac\gamma22^{-\beta}W(x)\Delta_n(x)^\beta$, and $D\cdot$brace $=C'_BK_\psi W(x)\Delta_n(x)^\beta\ge|d_{2n,k}|$ ✓.
  - Sandwich: $3\cdot2^{\beta/2}/(2\gamma)\ge1$ ✓.
- **Step 4 (unresolved regime).**
  - (4.2) follows from log-Lipschitz continuity, $e^{-t}\ge1-t$ and (Δ)(iii). Both lower bounds hold because $c_0\ge L/2$ and
    $c_0\ge L/(4(1-2^{-\alpha/2}))$ ✓.
  - **Decreasing heights.** $\rho_{2n}=2^{-\alpha/2}\rho_n$ and $\mathcal K$ is decreasing, so $\Phi_{2n}\le2^{-\alpha/2}\Phi_n$. One averaging step loses at most
    the factor $1-L/(4c_0)\ge2^{-\alpha/2}$, so consistency holds with margin $\ge0$ ✓.
  - (S1): $n<N_b$ gives $n\le N_b/2$, hence $\rho_n\ge1$. Also $|p-\xi|\sqrt n/c_0<1/(c_*c_0)\le1$ and $\frac12A2^{-L/2}\ge1$ ✓.
- **Step 5 (transition $N_b/2\to N_b$).**
  - The node radius is $\le c_*w/2$, so $\lambda_{N_b,k}(b)\ne0$ only if $|x-\xi|<2w$ ✓. Also $\Delta_{N_b}\le c_*w\le w$ ✓ and $\rho_{N_b/2}=1$.
  - $(1+u^2)^{-L/2}\ge(1+|x-\xi|/w)^{-L}$, since $u\le|x-\xi|/w$ and $1+t^2\le(1+t)^2$ ✓.
  - Both coefficient inequalities hold ✓. If $N_b=n_0$ there is no unresolved regime ✓.
- **Step 6.**
  - (S3): $\tau_n\in\mathcal B^+_n$ ✓. Coefficient bounds: $Aa\rho_{n_0}<Aa(c_*w)^{-\alpha}$ and $Aa\le K_4\varepsilon w^\alpha$ (as $w,c_*\le1$) ✓.
  - (S4), unresolved: Hoeffding with $nt^2/8=L^2/(32c_0^2)\le\frac18$; $4e^{1/8}<5$ ✓.
  - (S4), resolved: Cauchy–Schwarz, then Hoeffding with $t=2L/(wn)$ and $nt^2/8=L^2/(2w^2n)\le(Lc_*)^2/2\le\frac12$, then Minkowski;
    $\sqrt2e^{1/4}<2$ ✓.
- **Step 7 (S5).**
  - Resolved sum: $N_b^{\alpha-\beta/2}\le(c_*w)^{\beta-2\alpha}$ and $(1+\delta/w)^{-L}\le\min\{1,(w/\delta)^\alpha\}$ ✓.
  - Unresolved sum: $n^\alpha\rho_n=(N_b/2)^{\alpha/2}n^{\alpha/2}$. Split at $\nu=c_0^2/\delta^2$; both geometric sums are $\le\min\{\nu,N_b/2\}^{\alpha/2}/(1-2^{-\alpha/2})$ ✓.
    The final step uses $c_0c_*\ge1$ ✓.

**Barrier consistency across consecutive degrees** is verified in all three cases ($n,2n<N_b$; $n=N_b/2$; $n\ge N_b$). In each case
$G_{2n}-G_n$, $H_n-H_{2n}$ and $\tau_n$ have nonnegative Bernstein coefficients (**coefficient positivity**). **VALID WITH FIXES**: only F1
(notation). It is confirmed numerically end to end with practical constants (N1, §9).

## 5. Theorem B

**(a)**
- Each $b_j$ satisfies the hypotheses of Lemma B1: $w_j\le2^{-10}$, $\xi_j\in(\frac12,\frac12+2^{-7}]$, $\varepsilon\le\varepsilon_0<1$. Also $\mathcal L$ and all constants
  are independent of $j$ ✓.
- $\sum_jK_4\varepsilon w_j^\alpha\le K_4\varepsilon/(1-2^{-\alpha})\le\frac14$ ✓. So the sums converge in the finite-dimensional $\Pi_n$ and coefficientwise,
  and (S1), (S2) add up ✓.
- Two close indices $j<j'$ would give $|\xi_j-\xi_{j'}|<2^{-j/2}/32<2^{-j/2}/14$, a contradiction ✓. For non-close $j$,
  $(w_j/|p-\xi_j|)^\alpha\le64^\alpha2^{-j\alpha/2}$ ✓.
- The bound is as stated. **VALID.**

**(b)**
- Upper bound.
  - $\|b_j^{(s)}\|=a_jw_j^{-s}\|\psi^{(s)}\|$. Splitting at $w_j\le1/k$ gives two geometric sums, with ratios $4^{-\alpha}$ and $2^{s-2\alpha}>1$; the second
    is dominated by its last term, which is $<k^{s-2\alpha}$ ✓.
  - $E_k$ is countably subadditive: near-best approximants have summable norms and $\Pi_k$ is closed ✓. $C_U$ is independent of $\varepsilon$ ✓.
- Lower bound.
  - **Stencil separation.** Only the node $i=r/2$ of $\{\xi_j+(i-\frac r2)w_j\}$ meets the open support of $b_j$. Moreover
    $|\xi_j-\xi_{j'}|>\frac1{14}2^{-\min(j,j')/2}>(\frac r2+1)2^{-\min(j,j')}\ge\frac r2w_j+w_{j'}$, by $2^{j_0/2}>14(1+\frac r2)$ ✓. Constants are annihilated, so
    $\Delta^r_{w_j}f(t_j)=\binom r{r/2}a_j$ ✓.
  - **Use of Lemma 0.1.** On $[\frac14,\frac34]$, $\varphi\ge\sqrt3/4$, which gives $\|P_m^{(r)}\|\le C_6\varepsilon2^{m(r-2\alpha)}$ ✓.
  - Also $w_j^r2^{m(r-2\alpha)}=2^{-2\alpha j}2^{-\sigma(r-2\alpha)}$, and $\sigma$ is independent of $\varepsilon$ ✓.
  - The monotonicity step is correct ✓. $E_k(f)>0$ for small $k$, since $f$ is not a polynomial ✓.
- **VALID.**

**Remarks on Theorem B.**
- Remark 1 is VALID. "$f$ lies in the Zygmund-type class" needs the DT direct/converse theorems for $\omega^r_\varphi$
  ($E_k=O(k^{-\lambda})\Leftrightarrow\omega^r_\varphi(f,t)=O(t^\lambda)$ for $0<\lambda<r$; Ditzian–Totik, *Moduli of Smoothness*, 1987, Ch. 7), which should be cited (fix F4).
  The appeal to Taylor's necessity in HNP's model is correct: an HNP factory is an enterprise in Taylor's sense with the same number of
  $p$-tosses.
- Remarks 2 and 3 are VALID.
- Framing: Theorem B refutes the "only if" half of the formalization (S$_\alpha$) = "(U$_\alpha$) ⟺ (B$_\alpha$)" (NOTE §2). HNP's own remark is vaguer
  ("should involve the Besov smoothness of $f$, with proper attention to boundary effects"). A uniformly local Besov-type condition such as
  (L$_\alpha$) is not refuted.

## 6. Proposition C, a self-contained replacement for Result 11 (Lemma C0), Corollary C1

**HNP Result 11, exact statement** (`data/src/P047/smooth.tex` l. 566–578, attributed to Lorentz 1963, Thm 3): for each $r\ge1$ and $H>0$
there is $K_r=K_r(H)$ such that, if $\Omega$ is increasing and positive on $h\ge0$ with $\Omega(2h)\le H\Omega(h)$, then every Bernstein-positive
$P_n$ of degree $n$ with $P_n(x)\le\Omega(\Delta_n(x))$ on $[0,1]$ satisfies $|P_n^{(r)}(x)|\le K_r\Delta_n(x)^{-r}\Omega(\Delta_n(x))$ on $[0,1]$. HNP add (l. 563)
that they use it only for $\Omega(t)=t^j$.

Hypotheses at the point of use:
- $P_i=h_{2^i}-h_{2^{i+1}}\in\mathcal B^+_{2^{i+1}}$ by (iv) ✓, with $\Delta_m$ taken in the same degree $m=2^{i+1}$ ✓.
- $0\le P_i\le h_{2^i}-f_0\le T_{2^i}\le M2^{-i\alpha}$, by (iii) and the hypothesis at $n=2^i\ge1$ ✓.
- $\Omega(h)=M2^{-i\alpha}(1+h)$ is increasing and positive with $\Omega(2h)\le2\Omega(h)$, and $P_i\le\Omega(\Delta_m)$ ✓.
- The conclusion uses $\Omega(\Delta_m)\le2M2^{-i\alpha}$ and $\Delta_m^{-2}\le\frac{16}3m$ on $[\frac14,\frac34]$ ✓.

Taylor's Lemma 4.2 applies Result 11 in the same way, with $\Omega(h)=M(1+h)$. So this is a correct application of a published theorem
outside the special case HNP needed, and it is the only external input.

**Sign pattern with $\delta^2_s$.**
- $2e(\frac12)=e(\frac12+s)+e(\frac12-s)-\delta^2_sh_n+\delta^2_sf_0$ is an identity.
- $e\ge0$ at $\frac12\pm s\in[\frac14,\frac34]$ (as $s\le\frac14$) may be dropped because its coefficients are $+1$ ✓.
- $|\delta^2_sh_n|\le s^2\sup|h_n''|$ ✓. Also $h_1''=0$ and $\sum_{i<J}2^{i(1-\alpha)}\le2^{J(1-\alpha)}/(2^{1-\alpha}-1)$ ✓.
- The choice of $\eta$ gives $2c\eta^{2\alpha}-K_9\eta^2\ge c\eta^{2\alpha}$ ✓. $T_n(\frac12)\ge e(\frac12)$, since $g_n\le f_0$ ✓. The series $\sum_J(1-2^{-\alpha})c_8$ diverges ✓.

**(a)** Jackson for $|x-\frac12|^{2\alpha}$ (Hölder, or $C^{1,2\alpha-1}$) and the Stechkin bound at the single point with $r=2>2\alpha$ ✓. **(c)** Markov ✓.
**Verdict: VALID.** The only external input, Result 11, is quoted exactly and applied within its hypotheses.

**Optional fix F5 (recommended): an elementary replacement for Result 11 that also localizes the hypothesis.**
*Lemma C0.* Let $m\ge1$, $P=\sum_kc_kp_{m,k}$ with all $c_k\ge0$, and $P\le\Omega$ on $[\frac18,\frac78]$. Then $|P''(x)|\le K_0m\Omega$ for $x\in[\frac14,\frac34]$,
where $K_0:=2(16/3)^2\cdot8e^{1/4}<600$.
*Proof.*
- Fix $x$ and put $u:=1/(8\sqrt m)$. Then $|u/x|,|u/(1-x)|\le\frac12$, and $\log(1+v)\ge v-v^2$ for $|v|\le\frac12$. Also $k/x^2+(m-k)/(1-x)^2\le16m$. Hence
  $\log\frac{p_{m,k}(x\pm u)}{p_{m,k}(x)}\ge\pm\frac{u(k-mx)}{x(1-x)}-16mu^2$.
- Averaging over $\pm$, and using $x(1-x)\le\frac14$,
  $\frac{p_{m,k}(x+u)+p_{m,k}(x-u)}{2p_{m,k}(x)}\ge e^{-1/4}\cosh\frac{u(k-mx)}{x(1-x)}\ge e^{-1/4}\bigl(1+\frac{(k-mx)^2}{8m}\bigr)$.
- Multiply by $c_k\ge0$ and sum: $\sum_kc_kp_{m,k}(x)(1+\frac{(k-mx)^2}m)\le4e^{1/4}(P(x+u)+P(x-u))\le8e^{1/4}\Omega$.
- Finally $p''_{m,k}=p_{m,k}\frac{(k-mx)^2-(k-mx)(1-2x)-mx(1-x)}{x^2(1-x)^2}$, so $|p''_{m,k}(x)|\le(\frac{16}3)^2\,2m\,p_{m,k}(x)(1+\frac{(k-mx)^2}m)$. Multiply by $c_k$
  and sum. ∎

In the proof of (b), apply Lemma C0 with $m=2^{i+1}$ and $\Omega=M2^{-i\alpha}$. This gives $\sup_{[1/4,3/4]}|P_i''|\le2K_0M2^{i(1-\alpha)}$, so one may take
$K_9:=2K_0M/(2^{1-\alpha}-1)$. Only $P_i\le T_{2^i}$ on $[\frac18,\frac78]$ is used. So (b) holds under the weaker hypothesis "$\P_p(N>n)\le Mn^{-\alpha}$ for
$p\in[\frac18,\frac78]$". It applies to any factory for $f_0$ on a set $S\supseteq[\frac18,\frac78]$, including $p$-coin-only factories, by [BF, Prop. 2.4(a)]
with this $S$. LP check N4 (§9): the sharp constant is $\max|P''(x)|=m\Omega/(x(1-x))$, well inside $K_0m\Omega$. If F5 is adopted, §5 Remark 3
should read "uses a uniform hypothesis on a neighbourhood of $\frac12$" (fix F6).

**Corollary C1.**
- $E_0(f_1)=\frac12\max_ja_j=\frac12\varepsilon_02^{-2\alpha j_0}$ and $E_0(f_0)=c2^{-2\alpha-1}$ ✓.
- The two constraints on $c$ give $E_k(f_0)\le E_k(f_1)$ for all $k\ge0$ ✓, and $c<2^{2\alpha-1}$ holds automatically ✓.
- The logical conclusion holds: no rule that is monotone or $\asymp$-invariant in $(E_k)$ characterizes (U$_\alpha$) for $0<\alpha<1$ ✓.

**VALID.**

**§5 Remarks.** All VALID.
- Remark 1: off-centre coefficients of $\delta^r_s$ have both signs for $r\ge4$ ✓, and for $\alpha>1$ the sum $\sum_i2^{i(1-\alpha)}$ is bounded ✓. The
  $\sqrt{\log n}$ route is correctly tagged [failed].
- Remark 2: correct, by Remark 1 of Theorem A with $s=\alpha$.
- Remark 3: see F6.

## 7. §6 (pointwise version)

- Bullet 1 ✓.
- Bullet 2: HNP Thm 8 and [BF, Thm 1.1] give $\P_p(N>n)\le C\Delta_n(p)^\beta$ for the stated classes. At $p\in\{0,1\}$, $\Delta_n=1/n$ gives finiteness
  for $\beta>\alpha$; and $\Delta_n\le n^{-1/2}$ gives the uniform statement for $\beta>2\alpha$ ✓.
  - The sentence "uniform and endpoint requirements differ by a factor 2 in smoothness" overstates. These are *sufficient* Hölder
    thresholds from one construction, and nothing necessary is shown at the endpoints (bullet 3 itself says no pointwise necessary
    condition is known).
  - Fix F7: replace it by "the sufficient Hölder thresholds from HNP Thm 8 differ by a factor 2".
- Bullet 3 ([open]) is a heuristic. The two-sided form needs $\sup|g_n''|$ as well as $\sup|h_n''|$; both are $\lesssim\Delta_n^{-2}$ by Result 11 with
  $\Omega(h)=1+h$, since the coefficients lie in $[0,1]$. Acceptable as labelled.

**VALID WITH FIXES (F7).**

## 8. §7 (Conjecture D and what is proved toward it)

- (B$_\alpha$) ⇒ (L$_\alpha$) is proved only for $M\ge2q+2$: Lemma A1 is stated for $M=2q+2$, and $e_n$ decreases in $M$. For $q+1\le M<2q+2$
  the text gives no proof.
  - Fix F8: define (L$_\alpha$) with $M=2q+2$ (or $M\ge2q+2$) and state Conjecture D for that $M$.
  - As written, "(U$_\alpha$) ⟺ (L$_\alpha$)" is ambiguous in $M$: for fixed $q$ the condition weakens as $M$ grows.
- Theorem B's $f\in$(L$_\alpha$): re-derived for every $M\ge\beta$, hence also for $M=2q+2$.
  - Resolved scales use (4.1) and $\sum_{\Delta_{2^\ell}(p)\le w}2^{\ell\alpha}\Delta_{2^\ell}(p)^\beta\lesssim w^{\beta-2\alpha}$. This uses $2^{\ell\alpha}\le\Delta_{2^\ell}^{-2\alpha}$ and
    $\Delta_{2^{\ell+1}}\le\Delta_{2^\ell}/\sqrt2$.
  - Unresolved scales, with $P=0$, give $\lesssim\varepsilon\min\{1,(w/\delta)^{2\alpha}\}$ (uses $M>2\alpha$).
  - $e_n$ is countably subadditive, as $E_k$ is, and the sum over $j$ is as in Theorem B(a) ✓.
- The cusp fails (L$_\alpha$) for every $M$.
  - Restrict to $|y-\frac12|\le\Delta_n(\frac12)$, where the weight is $\ge2^{-M}$, and rescale.
  - $\kappa=E_q(|t|^{2\alpha};[-1,1])>0$ needs only $|t|^{2\alpha}\notin\Pi_q$, i.e. $2\alpha\notin2\mathbb N$ ✓.
  - $2^{\ell\alpha}\Delta_{2^\ell}(\frac12)^{2\alpha}=4^{-\alpha}$ ✓.
- Consistency of Conjecture D with A, B and C ✓; the "Caution" paragraph is correctly tagged heuristic.
- D1 and D2 are plans, not claims. Remark on D1: by [BF, 2.2(b)], $\Delta_n(y)\le\Delta_n(x)+|y-x|$, so
  $1+|z-x|/\Delta_n(x)\le(1+s)(1+|z-y|/\Delta_n(y))$ with $s=|y-x|/\Delta_n(x)$. Hence $e_n(f;y)\le(1+|y-x|/\Delta_n(x))^Me_n(f;x)$ exactly: $u_n=Ce_n(f;\cdot)$
  satisfies D1's hypothesis with exponent $M$, and the parenthetical "$2M$" is unnecessary.

**VALID WITH FIXES (F8).**

## 9. Numerics (evidence only; scripts and outputs in `code_hostile/`)

- **N0.** `code_A/check_B1.py` re-run: its output is identical to `code_A/check_B1_out.txt` ✓. It tests two ingredients separately: the
  unresolved consistency and the Step 2(a) margin.
- **N1** (`sandwich_B1.py`, `sandwich_B1_out_a05.txt`): end-to-end test of Lemma B1, with exact degree raising.
  - Practical constants: $q=1$ ($\mathrm{QI}_n=B_n$), $\beta=L=2$, $\theta=1$, $c_*=1$, $D=1.25\times$ the numerically needed value, and $A$, $c_0$ by the
    formulas of the text.
  - Cases: $\alpha=0.5$; $w\in\{1/16,1/32,1/64\}$ with $\xi=0.5$, and $w=1/32$ with $\xi=0.3$; all dyadic degrees $2\le n\le16N_b$.
  - (S1): minimal margin$/a$ lies in $[1.6\cdot10^{-7},4.1\cdot10^{-6}]$ for $w\ge1/32$ and is $1.9\cdot10^{-8}$ for $w=1/64$; it is positive in every case.
  - (S2): every coefficient margin between consecutive degrees is $>0$, including the transition $N_b/2\to N_b$.
  - (S3): $\max|{\rm coef}|/(\varepsilon w^\alpha)\approx74$–$79$, independent of $w$.
  - (S5): $\sum_nn^\alpha\tau_n(p)/(\varepsilon\min\{1,(w/\delta)^\alpha\})\approx640$–$1430$ for $\delta/w\in[0,32]$, independent of $w$.
  - Consistent with the proof: decreasing heights, transition, localized profile.
- **N2** (`lp_result11.py`): LP maximum of $|P''(x_0)|\Delta_m(x_0)^2$ over Bernstein-positive $P\le1$ on $[0,1]$, $m\le256$.
  - Values: $1.00$ at $x_0\in\{\frac12,\frac14\}$; $\le1.6$ at $x_0\in\{\frac1{10},\frac1m\}$ ($\approx1.0$ for $m\ge16$); at $x_0=0$, $4.5$–$5.4$, increasing and
    apparently converging.
  - Bounded in $m$, consistent with Result 11 for constant $\Omega$.
- **N3** (`lp_propC.py`): LP minimum of $h_{2^J}(\frac12)-f_0(\frac12)$ over dyadic-consistent Bernstein sandwiches with $f_0\le h_{2^i}\le f_0+M2^{-i\alpha}$ on a grid.
  - $\alpha=0.5$: $\min\cdot n^\alpha$ settles at $0.0173$ ($M=1$, $J=8$) and $0.0050$ ($M=4$, $J=10$). $\alpha=0.25$, $M=1$: $\approx0.087$ ($J=9$).
  - For $\alpha=\frac12$ the limits scale roughly like $1/M$, as predicted by $c_8\propto M^{-\alpha/(1-\alpha)}$.
  - For larger $M$ the constraint is vacuous until $M2^{-i\alpha}<1$, so small $J$ is transient.
  - Smooth control: the minimum is $\approx0$ ($\le10^{-9}$). So the lower bound is specific to the cusp, as Proposition C(b) predicts.
- **N4** (`lp_lemmaC0.py`, `lp_lemmaC0_out.txt`): LP maximum of $|P''(x_0)|/m$ over Bernstein-positive $P$ with $P\le1$ on $[\frac18,\frac78]$ only.
  - For $m=8,\dots,512$: exactly $1/(x_0(1-x_0))$, i.e. $5.333,\ 4.267,\ 4.000$ at $x_0=\frac14,\frac38,\frac12$.
  - The LP is bounded although nothing is imposed outside $[\frac18,\frac78]$, as Lemma C0 asserts; its constant $K_0\approx584$ is crude but valid.

## 10. Literature and novelty check (searches run 2026-12-08; downloads kept in /tmp, not in the repo)

**Searches.**
1. OpenAlex `cites:W2076086394` (HNP, DOI 10.1007/s00365-010-9108-5): 12 citing works.
   - Read: Taylor arXiv:2610.38964 (full text, below).
   - Abstracts read:
     - arXiv:2510.01941 (debiased factory; boundedness for $f\in C^\rho$, $\rho>3$);
     - Morina–Łatuszyński–Nayar–Wendland, AAP 2022 (rational $f$; exponential tails, bounded mean);
     - Morina's thesis (Warwick 2026; dice enterprises, "fast" = exponential tails);
     - Łatuszyński–Kosmidis–Papaspiliopoulos–Roberts, RSA 2011 (reverse-time martingales);
     - arXiv:1407.5770 (perfect simulation with atomic regeneration);
     - a quantum-to-quantum factory paper (2026).
   - The remaining three are unrelated.
   - None treats $\alpha$-th moments for non-smooth $f$ or a Besov-type criterion.
2. OpenAlex `cites:W1975763279` (Nacu–Peres 2005): 79 citing works.
   - Keyword scan of titles and abstracts: moment, Besov, tail, Hölder, smooth, expected number, number of coins/tosses/inputs,
     running time, Zygmund, polynomial approximation. 23 hits, all read at abstract level.
   - Relevant: Taylor; Morina's thesis; combinatorial factories (2021/2023, polytopes); Mendo 2024 (irrational constants, exponential
     tails); an exact likelihood-coin sampler (2026, mean-work identity for specific factories).
   - Nothing on $\alpha$-moments.
3. arXiv API:
   - `abs:Bernoulli AND abs:factory`: 77 results (titles scanned). Adding `abs:moment`: 7, none relevant. Adding `abs:tosses`: 2 (Morina et al.;
     Łatuszyński et al.).
   - `all:"Bernoulli factory" AND all:Besov`: 0. `"Bernoulli factory" AND "expected number"`: 1 (arXiv:2611.17223, combinatorial factories;
     unrelated).
   - `au:Mendo AND abs:Bernoulli`: 4 (power-series factory, SPA 2019; irrational bias, 2024; two estimation papers). All specific algorithms.
   - `au:Mossel AND au:Peres`: math/0304143 (finite automata; rational and algebraic $f$).
   - Thomas–Blanchet, arXiv:1106.2508: envelope cascades for linear, concave and convex $f$.
   - `abs:Bernstein AND abs:Besov AND abs:positive`: 2, unrelated.
4. Web search ("Bernoulli factory finite moment number of tosses Besov smoothness characterization"; "… uniformly bounded moment … Nacu
   Peres question 3").
   - Found: HNP; NP; an online Q&A thread (a lower bound for $\mathbf EN$ under exponential tails); and an informal web compilation by
     P. Occil.
   - That compilation's "Open Questions on the Bernoulli Factory Problem" lists: "For each $r>0$, characterize the functions $f$ that admit a
     Bernoulli factory where the expected number of coin flips, raised to the power of $r$, is finite". It is listed as open, with no results;
     its table records only NP Prop. 22.
5. Nacu–Peres (read).
   - Prop. 22: finite $k$-th moment with uniformly vanishing tails on an open $S\subset(0,1)$ ⇒ $C^k(S)$.
   - Prop. 23: $\sup_I\mathbf EN<\infty$ ⇒ $f$ Lipschitz on $I$.
   - Question 3: "uniformly bounded $k$th moment iff $k$ continuous derivatives?"
   - On $[0,1]$, in HNP's model, the "if" direction already fails by Taylor's Thm 1.1. Example: $\frac12+\frac14|x-\frac12|^{3/2}$ is $C^1$ with $E_k\asymp k^{-3/2}$,
     so no factory has $\sup_p\mathbf E_pN<\infty$.
   - The "only if" direction holds with much more: (U$_k$) forces $E_n=O(n^{-2k})$.
   - Theorem B and Proposition C neither contradict nor go beyond this for integer $k$ (Prop. C is for $\alpha<1$). NP's setting (open $S$, $p$-coin
     only) differs.
6. Ditzian–Totik theory (*Moduli of Smoothness*, 1987, Ch. 7) and DeVore–Lorentz Ch. 7: the approximation-theoretic halves are standard.
   - Theorem B(b): lacunary bumps with $E_k\asymp k^{-2\alpha}$, in $B^{2\alpha}_{\infty,\infty}(\varphi)$ but not in $B^{2\alpha}_{\infty,1}(\varphi)$.
   - Proposition C(a): Bernstein's estimate for $|x|^s$.
   - Lemma 0.1: an iterated Bernstein–Markov inequality.
   - Nothing there concerns consistent Bernstein-positive sandwiches with moment budgets.

**What Taylor (arXiv:2610.38964, 28 Oct 2026, unrefereed) proves**, re-read in full:
- Thm 1.1: for continuous $f:\Delta^m\to(0,1)$ and $q>0$, some enterprise has $\sup_p\P_p(N>n)=O((1+n)^{-q})$ iff $E_k(f)=O(k^{-2q})$.
  - Sufficiency is by an oblivious mixture (Lemma 3.1 Bernstein inversion, Lemma 3.2 mixing signed corrections, Prop. 3.3).
  - Necessity (Prop. 4.3) holds for adaptive enterprises; it uses Result 11 in Lemma 4.2.
  - For $q>1$, $\sup_p\mathbf E_pN<\infty$.
- Thm 1.2 covers several dice. Cor. 6.1 gives a criterion via a modulus of the spherical lift; Cor. 6.2 a Hölder sufficient condition.
- Counting convention: $N$ = number of die rolls; fair flips are free (finite a.s., expectation not bounded, p. 2). The paper notes (p. 3) that
  HNP count rounds of one input toss plus one fair toss.
- Nothing on $\alpha$-th moments beyond "$q>1$ ⇒ bounded mean": no summability (Besov) condition, no single-point lower bound, nothing
  localized.

**Novelty verdicts.**
- **Theorem A: not new in substance.** It is a routine consequence of Taylor's Prop. 3.3 mechanism with summable budgets, in both counting
  conventions (§3). The explicit HNP-model statement is not in print, and the sandwich proof is independent. The constructor's Remark 2
  and the NOTE's "weak" (FM1) are accurate.
- **Theorem B: new as far as these searches show.** It gives a factory with $\sup_p\mathbf E_pN^\alpha<\infty$ for an $f\notin B^{2\alpha}_{\infty,1}(\varphi)$, i.e. (B$_\alpha$) is not
  necessary. Taylor does not imply it: his rate $O(n^{-\alpha})$ does not give a finite $\alpha$-moment. Nor does HNP Thm 8, whose rates for $C^\beta$,
  $\beta<2\alpha$, are too slow. Its part (b) is standard approximation theory.
- **Proposition C(b), (c) and Corollary C1: new as far as these searches show.** The tool (Result 11 plus positivity) is the one HNP and Taylor
  use for necessity. But the borderline conclusion $\mathbf E_{1/2}N^\alpha=\infty$ under the optimal uniform tail, and the non-determinacy by $(E_k)$, are
  stated nowhere found. Part (a) is classical.
- **Conjecture D:** a new formulation; no literature.

## 11. Fixes (all minor and fully specified; none changes a statement)

- **F1** (notation; §0, §2, §4, Theorem B(b)). Rename one of the two constant families called $C_s$.
  - Bernstein constants: Lemma 0.1, (0.2), $C'_s$, $C''$, $C_r$ and $C_6$ in Theorem B(b).
  - Moment constants of [BF, Lemma 2.3]: $C_M$ in (A′), (B′) and $C_B$; $C_1,C_{\beta+1}$ in $c_*$; $C_L$ in $C'_B$; $C_{2\beta}$ in $K_3$.
- **F2** (§1). Add: "(iv) makes $T_n(p)$ nonincreasing in $n$, so restricting to $\mathcal L$ costs only a factor $C_\alpha$."
- **F3** (Theorem A, Remark 2). Say that Theorem A follows, in both counting conventions, from Taylor's Prop. 3.3 with $\alpha_j=E_{2^j}(f)$
  (§3 of this audit: the fair bits for the branch choice have tail $\lesssim(1+t/\alpha)2^{-t}$).
- **F4** (Theorem B, Remark 1). Cite the Ditzian–Totik direct and converse theorems for $\omega^r_\varphi$ (Ch. 7) for "$f$ lies in the Zygmund-type class".
- **F5** (Proposition C(b); optional, recommended). Replace Result 11 by Lemma C0 (§6). This makes the proof self-contained and weakens the
  hypothesis to $p\in[\frac18,\frac78]$.
- **F6** (§5 Remark 3). If F5 is adopted, replace "global hypothesis of Result 11" by "a uniform hypothesis on a neighbourhood of $\frac12$".
- **F7** (§6, bullet 2). Replace "uniform and endpoint requirements differ by a factor 2 in smoothness" by "the sufficient Hölder thresholds from
  HNP Thm 8 differ by a factor 2".
- **F8** (§7).
  - Fix $M=2q+2$ (or $M\ge2q+2$) in (L$_\alpha$) and in Conjecture D; the [proved] bullets then hold as written (§8 of this audit).
  - In D1, note that $e_n(f;y)\le(1+|y-x|/\Delta_n(x))^Me_n(f;x)$ exactly, by [BF, 2.2(b)].
- **NOTE.** No error found.
  - The status line correctly restricts non-determinacy by $(E_k)$ to $0<\alpha<1$.
  - Recommended addition to S3/FM6: for $\alpha\ge1$ the candidate "(U$_\alpha$) ⟺ $E_k(f)=O(k^{-2\alpha})$" (the DT–Zygmund class $B^{2\alpha}_{\infty,\infty}(\varphi)$) is not
    excluded by anything proved. Conjecture D predicts that it is false.
  - "Refutes the 'only if' half" refers to the formalization (S$_\alpha$), not to HNP's looser remark (§5).
  - FM1–FM9 match constructor A's claims and tags.

## 12. Verdicts

| item | verdict |
|---|---|
| [BF] toolbox, (F), (0.1), (Δ) | VALID |
| Lemma 0.1 | VALID (notation F1 affects later uses only) |
| §1 reformulation | VALID WITH FIXES (F2) |
| Proposition A0 | VALID |
| Lemma A1 | VALID |
| Theorem A | VALID |
| Remarks on Theorem A | VALID WITH FIXES (F3: novelty remark understated) |
| Lemma B1, (S1)–(S5), heights $\rho_n$, consistency across degrees, coefficient positivity | VALID WITH FIXES (F1) |
| Theorem B(a) | VALID |
| Theorem B(b), Jackson, Stechkin-type bound, stencil separation, use of Lemma 0.1 | VALID |
| Remarks on Theorem B | VALID WITH FIXES (F4) |
| Proposition C(a), (b), (c), Result 11 hypotheses, $\Omega(h)=M2^{-i\alpha}(1+h)$, sign pattern | VALID (optional F5 removes the citation) |
| Corollary C1 | VALID |
| §5 Remarks | VALID (F6 if F5 is adopted) |
| §6 pointwise version | VALID WITH FIXES (F7) |
| §7 Conjecture D and proved facts toward it | VALID WITH FIXES (F8) |
| §8 numerics (`code_A`) | VALID (reproduced) |
| NOTE.md | VALID (one recommended addition) |

**Overall verdict: VALID WITH FIXES (minor, fully specified: F1–F8).**
- Every [proved] claim was re-derived line by line, with no gap: 0.1, A0, A1, A, B1, B(a), B(b), C(a)–(c), C1, and the [proved] bullets of §6–§7.
- The only external input beyond [BF] is HNP Result 11 in Proposition C(b). It is quoted exactly and applied within its hypotheses, and
  Lemma C0 replaces it.

**Novelty verdict.**
- Theorem A is known in substance (Taylor's mixture).
- Theorem B (finite uniform $\alpha$-moment outside the Besov class), Proposition C(b)/(c) (the cusp) and Corollary C1 are new as far as the
  searches of §10 show. Their approximation-theoretic halves are standard.

Status of this file: FINAL (first hostile audit, 2026-12-08).
