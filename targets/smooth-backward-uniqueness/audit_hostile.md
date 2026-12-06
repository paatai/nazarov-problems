# Hostile audit (with literature duty) — constructor A, target `smooth-backward-uniqueness` (P134-Q2)

Role: hostile auditor, first pass. Date: 2026-12-06.
**Version audited:** `constructor_A.md` (42 485 bytes, modified 2026-12-06 13:25) and `code_A/check_constants.py` (2 279 bytes).
**Inputs read:** `targets/ROLES.md`; `NOTE.md`; `constructor_A.md`; NZ TeX `data/src/P134/main.tex` (l. 428–560 setting and Thm 1.3, l. 566–1120 full proof of Thm 1.3, l. 1380–1520 Lemma `Tbds` and Remark `backunique`, l. 1723–1797 §4–§5); project paper `paper/backward-uniqueness/main.tex` (Thm `thm:further`, `thm:bu`, `thm:transport` l. 492–501, proof of Prop `prop:linear` l. 700–716, Lemma `lem:logconvex`, Prop `prop:gradient`, Cor `cor:NZ`, Prop `prop:smooth`, §`ss:open`); openness block P134-Q2 (`catalog/openness/F_operators_pde.md`); `targets/backward-uniqueness/literature.md`.
Scratch (not in the repository): `/tmp/audit_sbu/` (re-run of the constants script, a linear sanity check, arXiv/OpenAlex query helpers).

---

## 0. Verdicts

| Claim (constructor A numbering) | Verdict | Novelty |
|---|---|---|
| Lemmas F, E, E′, P, S, R | **VALID** | — |
| Theorem A (analytic smoothing, any bounded self-adjoint $A$, $Q$ independent of $A$) | **VALID** | NEW AS FAR AS WE CAN TELL |
| Corollary B (backward uniqueness for analytic $\mathcal G$) | **VALID** | NEW AS FAR AS WE CAN TELL |
| Corollary B′ (local version) | **VALID** (proof can be shortened, §3.2) | NEW AS FAR AS WE CAN TELL |
| Corollary C (analytic near $0$; $B(x,x)$ with $\operatorname{ess\,sup}\|x_i\|<1/(48\|B\|)$; polynomial $\mathcal G$) | **VALID** (scope sentence recommended, §3.3) | NEW AS FAR AS WE CAN TELL |
| Theorem L (linear $\mathcal G$, $\|L\|<1$, any bounded self-adjoint $A$, all weak solutions) | **VALID** | NEW AS FAR AS WE CAN TELL (elementary; special cases known) |
| Remark (ii) / ledger "A-sharp" | **VALID WITH FIXES** (wording only, fix I1) | — |
| §6.1 (a) flat extinction, (b) non-analyticity near the tail, (c) $C^\infty$ linearized coupling | **VALID** | new, routine consequences |
| §6.2 reduction Q2 ⇐ ML$_\infty$ | **VALID** (trivial); ML$_\infty$ itself open | — |
| Conjecture D, §6.4 (QA), §6.2 "analytic $P$" case | not claims; tags [conjecture]/[heuristic] are correct | — |

**No fatal error found.** Q2 as posed by NZ (general $C^\infty$ $\mathcal G$ under (1.2)) remains **open**; constructor A does not claim otherwise.
The analytic subcase it settles does include the bilinear nonlinearity of NZ's motivating application (small solutions; see §3.3 for the exact scope).

---

## 1. The cited input: NZ Theorem 1.3

Exact statement (l. 481–493): for $A$ constant, bounded, self-adjoint and $\mathcal G\in C^\infty$ satisfying (1.2) (global: $\mathcal G(0)=0$,
$\sup_x\|D\mathcal G\|\le\frac14$, $\sup_x\|D^k\mathcal G\|<\infty$), every weak $L^2_{loc}$ solution in $L^\infty(0,\infty)$ is $C^\infty$ on $(0,\infty)$ and decays exponentially
with all derivatives. There is no sign, injectivity or smallness hypothesis. Constructor A uses only:
(N1) a $C^\infty$ representative, for which (1.1) holds at every $t>0$; (N2) for every $k$, $x^{(k)}\in L^2(t_0,\infty)$ and $x^{(k)}(T)\to0$ as $T\to\infty$.

I checked that NZ's proof never uses the sign of $A$:
- Step 1 (l. 663–681) treats a possibly negative $\langle Ax,x\rangle$ by a dichotomy: either it tends to $-\infty$, which is impossible, or it is $\ge0$ throughout.
- Steps 2–5 use only Lemma `techlem` and Cor. `techcor` (l. 566–609), whose proofs are sign-free, together with Lemma `2.1lem`, which needs only self-adjointness.

The uses of NZ in Theorem A, B and B′ are within its hypotheses, since global (1.2) is assumed there. In Corollary C, global (1.2) holds for the cut-off $\tilde{\mathcal G}$, and the $x_i$ solve the $\tilde{\mathcal G}$-equation (see §3.3).
NZ is used only qualitatively: no NZ constant enters $Q$.

---

## 2. Theorem A

### 2.1 The critical point: how $x^{(k)}$ is controlled although the equation only gives $(Ax)'$
The bound is **not** obtained by inverting $A$. The device is Lemma E′, the NZ energy inequality applied to $z_k=x^{(k)}$, and it works as follows.
- Put $F_k:=\langle Az_k,z_k\rangle$. Then $F_k'=2\langle Az_{k+1},z_k\rangle$ by self-adjointness.
- The $k$-times differentiated equation (1.5) replaces $Az_{k+1}$ by $-z_k+D\mathcal G(x)z_k+R_k$. This produces the coercive term $-2(1-\gamma)|z_k|^2$, which covers all components, including those in $\ker A$.
- The boundary value $F_k(t)$ is bounded through `techlem` by $\int|Az_k|^2$.
- $Az_k$ is given by (1.5) at level $k-1$, in terms of the lower-order quantities $z_{k-1}$ and $R_{k-1}$.

The result is (1.6): an $L^2$ tail bound for $z_k$ in terms of lower-order quantities. Pointwise bounds then come from Lemma P.
Everything that needs regularity comes from (N1) and (N2): $F_k\in C^1$, $F_k(T)\to0$, integrability of $f=|R_k|^2/(1-\gamma)$, and finiteness of $I_k$ and of $N$.

I re-derived Lemma E: both branches of the case split, the $\delta$-regularisation $|z|^2\ge F^2/(|Az|^2+\delta)$, the Cauchy–Schwarz step $(t-t'')^2\le\int g\int g^{-1}$, and the limit $T\to\infty$.
I also re-derived Lemma E′, using Young's inequality $2|R||z|\le(1-\gamma)|z|^2+|R|^2/(1-\gamma)$ and multiplying by $\mu=1-\gamma$. Both are correct.
Hand check with a kernel: for $A=\mathrm{diag}(1,0)$ and $\mathcal G=(0,g(x_1))$, the solution is $x_1=ce^{-t}$, $x_2=g(ce^{-t})$, which satisfies the bounds.

### 2.2 Line-by-line check of the induction
- **Lemma F:** checked at $k=2,3$ against $(\mathcal G\circ x)'''=D\mathcal G x'''+3D^2\mathcal G[x',x'']+D^3\mathcal G[x',x',x']$.
  - The proof is correct: Peano remainder for $C^k$ Fréchet maps; replacing $u$ by $p$ costs $O(h^{l-1})o(h^k)$; the Taylor polynomial of a Banach-valued $C^k$ function is unique.
  - Also $R_1=0$ and $R_2=D^2\mathcal G[z_1,z_1]$.
- **Step 0:** $|c_a|^2\le2(a+1)\iota_a\iota_{a+1}$ and $m_a=\sqrt2\varepsilon KQ^{a-1/2}a^{-1}(a+1)^{-1/2}$ (recomputed).
- **Step 1:** (1.6) with $t''=t_0$ and $R_1=0$. Then $|Az_1|\le(1+\gamma)|x|$ (from $\mathcal G(0)=0$ and the mean-value inequality), so $\iota_1\le K\varepsilon s^{-1/2}=b_1s^{-1/2}$.
- **Lemma S:** uses $a_{i_*}\ge j/l$ and injectivity of $a\mapsto(a_{i'})_{i'\ne i}$, giving the sum $\le l\cdot l^2j^{-2}\zeta^{l-1}$. Correct.
- **Lemma R:** correct. In detail:
  - (1.4) and (2.1) give $|R_j|/j!\le C_{\mathcal G}\sum_l\rho^{-l}\sum_a\prod|c_{a_i}|$.
  - The largest part $a_{i_*}\le j-1$ carries the $L^2$ norm, via $(H_{a_{i_*}})$. Every other part satisfies $a_i\le\min(a_{i_*},j-a_{i_*})\le j/2$ and is bounded pointwise by (2.3).
  - The powers of $u$ add up to $u^{-j+1/2}$. The powers of $Q$ add up to $Q^{j-1-(l-1)/2}$, so each extra factor gains $Q^{-1/2}$; this is the majorant mechanism.
  - Minkowski over compositions, and $\Phi(\theta)\le10\theta$ for $\theta\le\frac1{16}$, since $\sum_{l\ge2}l^316^{-(l-2)}=9.9717$.
- **(Q1)–(Q4):** (Q2) is equivalent to $Q\ge512\zeta^2K^2\varepsilon^2/\rho^2$, and (Q3) to $Q\ge12800\zeta^2K^2\varepsilon^2C_{\mathcal G}^2/\rho^4$.
  (Q4) follows from (Q3) because $12800\zeta^2=87\,354\ge256\cdot\frac{16}9=455$. The stated $Q$ satisfies all four.
- **Step $k=2$ (absorption):** correct; the absorption is legitimate because $N<\infty$ is known a priori.
  - $N<\infty$ by (N2) and continuity. Take $t''=t-s/2$.
  - $|Az_2|\le(1+\gamma)|z_1|$, $r_2(\tau)\le C_{\mathcal G}\rho^{-2}\sup|z_1|\,\iota_1(\tau)$, and $|z_1|^2\le4b_1N(\sigma-t_0)^{-2}$.
  - $(1-\gamma)^2N^2\le\alpha N+\beta$ gives $N\le\alpha(1-\gamma)^{-2}+\beta^{1/2}(1-\gamma)^{-1}$. The first term is $\le\varepsilon KQ/8$ by (Q4); the second is $\le\varepsilon KQ/8$ because $Q\ge8\sqrt2K=18.9$. Hence $N\le b_2$.
- **Step $k\ge3$:** correct. In detail:
  - $t''=t-s/k$; (2.4) re-derived, using $k^2(k-1)!^2=k!^2$.
  - Lemma R needs $(H_a)$ only for $a\le\max(k-1,\lfloor k/2\rfloor+1)=k-1$.
  - $(k/(k-1))^{2k-1}\le8$, since $(1+\frac1m)^{2m+1}$ decreases and equals 8 at $k=2$. $(k/(k-1))^{2k-3}<e^2$, since $(2k-3)\log(1+\frac1{k-1})\le2-\frac1{k-1}$. And $b_{k-1}/b_k\le4/Q$.
  - The final constant is $e^2[2\eta^2+32((1+\gamma)^2+\eta^2)/Q^2]=0.4641<\frac9{16}\le(1-\gamma)^2$. The worst case is $\gamma=\frac14$, $\eta=\frac18$, $Q=40$, since the constant is monotone in $\gamma$, $\eta$ and $1/Q$.
- **Conclusion:** letting $t_0\downarrow0$ is legitimate because the constants do not depend on $t_0$.
  The integral-form Taylor remainder for $C^\infty$ $\mathbb H$-valued functions gives convergence for $|h|\le t/(4Q)$, with ratio $\le\frac14\cdot\frac{160}{159}<\frac12$.
- **Summary-table variant** ($K$ replaced by $\frac53$ in the prefactor and in $Q$): also valid. Every step is monotone, so any $K'\ge K$ with $Q'\ge Q(K')$ works. I rechecked Steps 1, 2 and $k$ with $b_k$ built from $K'$.

### 2.3 Numerics (evidence only)
- **Re-run of `code_A/check_constants.py`** (8.7 s). All checks agree with §7 of constructor A:
  - $\zeta(\frac32)=2.612375$ and $\Phi(\frac1{16})/\frac1{16}=9.9717$;
  - $\max_k(k/(k-1))^{2k-1}=8$ and $\sup_k(k/(k-1))^{2k-3}=7.38891<e^2$;
  - induction-step constant $0.464125<0.5625$;
  - composition ratio $\le0.26230$ for $j\le22$;
  - (Q1)–(Q4) hold on the grid.
- **Independent linear check** (my script, `/tmp` only), for the linear case $C_{\mathcal G}=0$, $Q=40$.
  - Setup: $\mathbb C^{150}$, $A=\mathrm{diag}(\pm\lambda_j)$ with $\lambda_j$ log-uniform in $[\lambda_{\min},1]$ and random signs, and a random non-symmetric $L$ with $\|L\|=\frac14$.
  - Decaying solutions $x=e^{-tM}x_0$ with $M=A^{-1}(I-L)$; 40 data per case, 600 times in $[10^{-6},40]$.
  - Measured $\max_t t^k\|x^{(k)}(t)\|/(k!\sup\|x\|)$ for $k=1,2,4,8,12$: $0.35,\,0.25,\,0.17,\,0.12,\,0.095$. The values change by less than 5% between $\lambda_{\min}=10^{-1}$, $10^{-2}$ and $10^{-4}$.
  - Theorem A's constants for the same $k$: $\sqrt2K\,40^{k-1/2}k^{-3/2}=14.9,\ 211,\ 1.2\cdot10^5,\ 1.1\cdot10^{11},\ 1.5\cdot10^{17}$.
  - All eigenvalues $\mu$ of $M$ satisfy $\cos\arg\mu\ge0.9998\ge\sqrt{15}/4$, as forced by the numerical range of $I-L$.
  - This is consistent with uniformity in $A$, and with Remark (ii) ($\approx(2\pi k)^{-1/2}$).
- **Nonlinear sanity check of a radius growing like $t$:** for $A=1$, $\mathcal G=x^2$ near $0$, the solution is $x=1/(1+ce^t)$.
  Its poles are at $-\log c+i\pi(2m+1)$, at distance $>t$ from every real $t>0$ when $c\ge1$, in line with the radius $\ge t/(4Q)$.

---

## 3. Corollaries B, B′, C

### 3.1 Corollary B — VALID
Lemma I holds for $\mathbb H$-valued real-analytic functions: the set $Z$ is closed and open in the connected interval $(0,\infty)$.

The "a.e." issues are handled correctly. Continuous representatives that agree a.e. on $(t',\infty)$ agree everywhere there, and the conclusion is stated a.e. on $(0,\infty)$.
Weak versus strong solutions: there is no gap, because (N1) supplies the $C^\infty$ representative, for which (1.1) holds pointwise. Theorem A is applied to each $x_i$ with $\|x_i\|_\infty\le\varepsilon$.

### 3.2 Corollary B′ — VALID
The ingredients really are local in the base point $t_0$. Optional simplification: instead of "re-running" the proof, apply Theorem A verbatim to the time translate $y(t):=x_i(t+t_0)$.
This $y$ is a bounded weak $L^2_{loc}$ solution of the same autonomous equation with $\|y\|_\infty=\sup_{t\ge t_0}\|x_i(t)\|\le r$, so (2.1) holds on the relevant ball.
Edge cases: $T_*<\infty$ by (N2), and if $t'\le T_*$ the conclusion is trivial.

### 3.3 Corollary C — VALID
Re-derived:
- Taylor bounds $\|D\mathcal N(z)\|\le2C_{\mathcal G}\rho^{-2}\|z\|$ and $\|\mathcal N(z)\|\le C_{\mathcal G}\rho^{-2}\|z\|^2$; the segment $[0,z]$ lies in the ball because $2r_1<r_0$.
- A cut-off $\chi$ with $|\chi'|\le\frac12$ exists (a smoothed ramp of slope about $\frac13$ on an interval of length 3).
- $\|D\varphi\|\le2/r_1$, hence $\|D\tilde{\mathcal G}\|\le\ell_0+8C_{\mathcal G}\rho^{-2}r_1+4C_{\mathcal G}\rho^{-2}r_1\le\frac14$. All derivatives are bounded: $\varphi$ is a function of the quadratic form $\|z\|^2$, whose derivatives are bounded on bounded sets.
- $\tilde{\mathcal G}$ is $C^\infty$ across $\|z\|=r_0$, since $\varphi\mathcal N=0$ on $\{2r_1\le\|z\|<r_0\}$.
- The $x_i$ solve the $\tilde{\mathcal G}$-equation, because $\tilde{\mathcal G}(x_i(t))=\mathcal G_0(x_i(t))$ for a.e. $t$. Condition (2.1) holds for $\tilde{\mathcal G}$ on the closed ball of radius $\varepsilon<r_1$.
- Bilinear case: $\ell_0=0$ and $\|D^2\mathcal G_0\|\le2\|B\|$, so $C_{\mathcal G}=\|B\|$, $\rho=1$ and $r_1=1/(48\|B\|)$.
- Polynomial case, also valid: $\ell_0=\|B_1\|<\frac14$, $C_{\mathcal G}=\sum_m2^m\|B_m\|r_0^m$, $\rho=r_0$ (using $\binom ml\le2^m$).

The requested checks:
- That the solution stays in the ball is a **hypothesis** ($\operatorname{ess\,sup}<r_1$ on all of $(0,\infty)$), not a conclusion.
- The analytic estimates are used only on the ball that contains the trajectory.
- (1.2) holds globally for $\tilde{\mathcal G}$, as NZ requires.

Recommended scope sentence (fix I2). "Boltzmann form" means NZ's abstract model (NZ Remark 1.1 and §4, l. 1742–1745). NZ obtain it from steady Boltzmann only after "straightforward further reductions" of earlier work by Pogan and Zumbrun and by Zumbrun, which this audit did not re-check.
Corollary C applies to whatever bounded self-adjoint $A$ and bounded bilinear $B$ those reductions produce.

Useful addition (by time translation, as in §3.2): two weak solutions of the bilinear equation that agree on $(t',\infty)$, and are both below $r_1$ in ess sup on $(T,\infty)$ for some $T<t'$, agree on $(T,\infty)$.
So large-amplitude profiles are covered on their small tails. Before that time NZ Thm 1.3 is not available, since $B(x,x)$ violates global (1.2).

---

## 4. Theorem L — VALID
- **Step 1 (localisation).** $w=\psi e\in L^2$ with support in $[a,t']$, and $Aw=\psi Ae\in H^1(\mathbb R)$ with compact support. $f=\psi'Ae\in L^2$ with support in $[a,2a]$.
  Only $e\in L^2(a,t')$ is used, so no boundedness of $e$ is needed. The worry about transforming "a solution that is only bounded" does not arise: only the compactly supported $w$ is transformed.
- **Step 2.** The transforms are entire, and integration by parts is valid for compactly supported $H^1$ functions. The exponential-type bounds hold in $\{\operatorname{Im}\zeta\ge0\}$.
- **Step 3.** $I+i\zeta A$ is normal (a polynomial in the self-adjoint $A$), and spectral mapping applies. Moreover $|1+i\mu e^{i\phi}|^2=(1-\mu\sin\phi)^2+\mu^2\cos^2\phi\ge\cos^2\phi$, with the minimum at $\mu=\sin\phi$.
  Hence $\|(I+i\zeta A)^{-1}\|\le1/|\cos\phi|$, and the Neumann series gives $\|(I+i\zeta A-L)^{-1}\|\le(|\cos\phi|-\ell)^{-1}\le\delta^{-1}$ on $S_\delta$. Neither the sign of $A$ nor $\ker A$ plays any role.
- **Step 4.** $\Sigma$ has opening $\pi-2\phi_1<\pi$, $V$ has exponential type, and $|V|\le M$ on $\partial\Sigma\subset S_\delta$. Phragmén–Lindelöf applies with order $1<\beta=\pi/(\pi-2\phi_1)$.
  The self-contained proof is correct: multiply by $e^{-\epsilon z^{\alpha'}}$ with $1<\alpha'<\beta$, using $\cos(\alpha'\pi/(2\beta))>0$. The citation (a textbook theorem for opening $\pi/2$, plus its exercise for general openings) is adequate.
- **Step 5.** $\hat W=V$, and $\hat W_+$ is bounded in both half-planes, so it is constant, and Plancherel makes the constant $0$.
- **Complexification.** $|L(u+iv)|^2=|Lu|^2+|Lv|^2\le\ell^2|u+iv|^2$.
- **Scope.** Theorem L uses neither NZ nor $\gamma\le\frac14$; any $\ell<1$ works.
- **Scalar sanity checks.** $A=\pm1$ and $A=0$ behave as expected.

---

## 5. §6.1 structure claims and the reduction to ML$_\infty$ — VALID
- **(a) Flat extinction.** $e\in C^\infty(0,\infty)$ and $e=0$ on $(t',\infty)$, so every derivative vanishes at $t'$ and $\|e(t)\|=o((t'-t)^N)$ for every $N$.
  The transport profile $\frac{\sqrt3}2\varepsilon(1-t/t')^{1/\mu}$ (paper `thm:transport`, l. 501, with $1/\mu=256/\gamma^2$) vanishes to finite order. So it is not realisable together with the zero solution under (1.2).
- **(b) Non-analyticity near the tail.** Follows from B′ and continuity at $t'$.
- **(c) Smooth linearized coupling.** $D\mathcal G\in C^\infty(\mathbb H;\mathcal L(\mathbb H))$ in norm, composed with a $C^\infty$ curve and averaged in $\sigma$. $P$ is $C^\infty$ also on $[t',\infty)$, where it equals $D\mathcal G(x_2)$.
- **Reduction.** Q2 ⇐ ML$_\infty$ is correct (immediate from (c)).

Two observations from this audit (not errors):
- (i) ML$_\infty$ is strictly stronger than Q2, because $P$ need not be the averaged derivative of an autonomous $\mathcal G$. So a counterexample to ML$_\infty$ would not settle Q2.
- (ii) By Theorem L, a counterexample to ML$_\infty$ (with $t'$ minimal) must have $P$ **non-constant on every interval $(t'-\delta,t']$**. Indeed, if $P\equiv P_0$ there, then $e$ solves $(Ae)'=-(I-P_0)e$ on $(t'-\delta,\infty)$, because $e=0$ beyond $t'$.
  Theorem L, shifted in time and applicable since $\|P_0\|\le\frac14<1$, then gives $e=0$ on $(t'-\delta,\infty)$, which contradicts the minimality of $t'$.

---

## 6. Issues (all minor; none affects a conclusion)
- **I1 (wording; Remark (ii), ledger row "A-sharp").** Replace "optimal up to constants" by "optimal up to a factor $C^kk^{O(1)}$".
  The example gives $\|x^{(k)}(t)\|\approx k!\,t^{-k}(2\pi k)^{-1/2}\varepsilon$, while the bound is $\sqrt2K\varepsilon\,k!\,Q^{k-1/2}k^{-3/2}t^{-k}$. The $t^{-k}$ dependence and the $k!$ growth are sharp; the geometric factor is not.
- **I2 (scope; Corollary C and §5 item 2).** Add the scope sentence of §3.3: the result concerns NZ's abstract bilinear model, and the reductions from steady Boltzmann are taken from NZ §4. Optionally add the tail version.
- **I3 (optional; B′).** Replace the "re-run" by the time-translation argument of §3.2.
- **I4 (optional; Theorem A).** State that any $K'\ge K$ and $Q'\ge Q(K')$ may be used. This justifies the $\frac53$-version in the summary table.

---

## 7. Literature (novelty), searches of 2026-12-06

**Citation graphs (OpenAlex API).** NZ = `W4293193617`; the arXiv DOI resolves to the same record.
- `cites:W4293193617` (NZ): **0** citing works, as before.
- `cites:W2963161256` (Pogan–Zumbrun, Kinet. Relat. Models 2019): 10.
- `cites:W2565606583` (Pogan–Zumbrun, J. Differential Equations 2018): 8.
- `cites:W2811012075` (Zumbrun 2018): 5.
- `cites:W2121171830` (Métivier–Zumbrun 2009): 15.
- I read all titles of these four lists. They concern existence or stability of kinetic shocks, BGK decay, resolvent bounds and hydrodynamic limits. None concerns time-analyticity or backward uniqueness.
- Recent items in those lists, checked by abstract: Duan–Li–Zhang arXiv:2608.23056; Choe–Kang–Kim arXiv:2605.24392; Wang–Yu arXiv:2501.04399; Wynter arXiv:2411.00971.
  For Wynter I also grepped the full text: "analytic" occurs only as "analytic perturbation theory" of spectra. The list also contains a 2026 thesis on Landau shock profiles (title only).

**arXiv API** (number of hits in parentheses; every hit was inspected):
- `abs:"backward uniqueness" AND abs:degenerate` (1: ultraparabolic operators, unrelated);
- `abs:"backward uniqueness" AND abs:kinetic` (0);
- `all:Nazarov AND all:Zumbrun` (1: NZ itself);
- `abs:"degenerate evolution equation"` (10: three Pogan–Zumbrun papers, one Zumbrun paper, the rest unrelated);
- `abs:"backward uniqueness" AND abs:"forward-backward"` (2, unrelated);
- `abs:"backward uniqueness" AND abs:analytic AND abs:nonlinear` (0);
- `abs:"shock profile" AND abs:Boltzmann AND abs:analytic` (0);
- `abs:"boundary layer" AND abs:Boltzmann AND abs:analyticity` (11, unrelated: lattice methods, hydrodynamic limits with analytic data);
- `abs:"analyticity in time" AND abs:degenerate` (2, unrelated);
- `abs:"time analyticity" AND abs:kinetic` (4, unrelated);
- `abs:"unique continuation" AND abs:stationary AND abs:"transport equation"` (0);
- `abs:"abstract kinetic" AND abs:uniqueness` (1: Karabash 2007, half-range uniqueness for $J\psi'+L\psi=0$ with $L=L^*\ge0$, a different question);
- `abs:"forward-backward" AND abs:"unique continuation"` (1, unrelated);
- `abs:"half-range" AND abs:kinetic AND abs:uniqueness` (1, Karabash);
- `abs:"Sobolev type equation" AND abs:backward` (1, regularisation, unrelated);
- `abs:"Milne problem" AND abs:analytic` (1, unrelated);
- `abs:degenerate AND abs:"backward uniqueness" AND abs:Hilbert` (0);
- author sweeps since 2021: Zumbrun with kinetic/Boltzmann/degenerate gives only NZ; Pogan gives four papers on wave equations and semigroups (unrelated); Nazarov with "uniqueness" gives 0.

**Web search:**
- "backward uniqueness degenerate evolution equation (d/dt)(Ax) Nazarov Zumbrun Boltzmann": no results.
- "Zumbrun kinetic shock … backward uniqueness heteroclinic 2024–2026": only NZ and the Pogan–Zumbrun/Zumbrun papers of 2016–2019. Their fetched texts contain no analyticity or backward-uniqueness statements.
- "real analyticity … Boltzmann shock profile …": Métivier–Zumbrun (2009) Thm 1.1 gives $|\partial_x^k(\bar f-f_{NS})|\le C_k\varepsilon^{k+2}e^{-\delta_k\varepsilon|x|}$ with **unspecified** $C_k,\delta_k$, which does not imply analyticity.
  The search engine's automatic summary claiming analyticity is an unjustified inference; the text contains no such statement (checked).
- "unique continuation … abstract kinetic … Paley–Wiener …": generic Paley–Wiener material only.
- "degenerate Sobolev-type equation … backward uniqueness / unique continuation": A. Favini and A. Yagi, *Space and time regularity for degenerate evolution equations*, J. Math. Soc. Japan 44 (1992) 331–350.
  Their framework needs $\|L(zM+L)^{-1}\|\le C$ on $\operatorname{Re}z\ge0$. For $M=A$ indefinite and $L=I$ this fails, since $zA+I$ is singular at $z=-1/\lambda>0$ for negative $\lambda\in\sigma(A)$. Their results are linear Hölder/maximal regularity, not analyticity of nonlinear solutions. The remaining hits were stochastic Sobolev equations (unrelated).
- "analyticity in time … degenerate evolution … kinetic … Gevrey": only velocity-Gevrey smoothing for the homogeneous Boltzmann equation and space–time analyticity for Navier–Stokes and Prandtl. Different settings.
- Background, not re-searched in full text: classical backward-uniqueness theory (Lions–Malgrange, Agmon–Nirenberg, Bardos–Tartar, Ghidaglia) needs log-convexity or self-adjoint structure. The forward–backward literature (Baouendi–Grisvard, Beals, Karabash, abstract kinetic theory) treats half-range boundary problems, not unique continuation from a vanishing tail.

**Verdicts:**
- **Theorem A:** NEW AS FAR AS WE CAN TELL. Time-analyticity is classical for analytic semigroups and parabolic problems (e.g. Kato–Masuda 1986) and for linear degenerate problems with $M\ge0$ (Favini–Yagi framework). It is not known to us for (1.1) with a critical-order nonlinearity, nor for indefinite $A$, where no semigroup exists. NZ give $C^\infty$ with unspecified constants depending on $\|A\|$.
- **Corollaries B, B′, C:** NEW AS FAR AS WE CAN TELL. NZ pose the question as open in 2022, there are 0 citing works, and no follow-up exists. The deduction "time-analytic ⇒ backward unique" is classical once Theorem A is available.
- **Theorem L:** NEW AS FAR AS WE CAN TELL, with an elementary proof. Known special cases: $L=0$ (NZ Lemma `Tbds`, Remark `backunique`; spectral decoupling), and $A\ge0$ injective (project paper Prop `prop:linear`, holomorphic semigroup).
- **§6.1:** new, but routine consequences of NZ Thm 1.3 and Corollary B′.

---

## 8. Status after this audit
- Proved, subject to the blind reconstruction still required by `ROLES.md`:
  - backward uniqueness for every bounded self-adjoint $A$ when $\mathcal G$ satisfies (1.2) and the uniform analyticity bound (2.1) on the ball containing the solutions;
  - its local version (B′);
  - the small-solution bilinear and polynomial case (C);
  - the linear case for every bounded self-adjoint $A$ (L).
- Open:
  - non-analytic $C^\infty$ $\mathcal G$ (and $C^1$, $C^{1,\alpha}$);
  - the smallest missing lemma ML$_\infty$ as stated by constructor A, with the extra constraint of §5(ii): any counterexample to ML$_\infty$ needs $P$ non-constant on every interval $(t'-\delta,t']$.
