# Hostile audit B (second pass) — target gradient-curve-tail (N064), `constructor_B.md`

Curated by Paata Ivanisvili

Role: hostile auditor (second pass), with novelty duty. Date: 2026-12-08. Only this file and the scratch folder
`code_hostile_B/` (small scripts, outputs as `.txt`) were written; no git write command was run. All numerics ran at
`nice -n 10` with at most 2 threads.

**Version audited.** `targets/gradient-curve-tail/constructor_B.md` at commit `290a911`, md5
`4a2c83a40136faa1392b66ab9b74ac42` (verified at the start; 48374 bytes). Also re-checked: `constructor_A.md` §5 (Lemma 5.1,
Prop. 5.2, Lemma RS, Cor. 5.3), the earlier audit `audit_hostile.md` (fixes F5, F6), and the published paper
`paper/gradient-curve-tail/main.tex` (Corollary `cor:window`, `eq:nsv-distance`, `eq:cov`, Lemma `lem:meas`).

**Scope.** Every [proved] item of `constructor_B.md`: Lemma C and (A1)–(A13); G1–G5; Lemmas 3.1–3.3; Proposition A;
Lemma P; Theorem RS′; Remark 6.1 (A's Lemma RS is false); Lemma 7.1; Corollary 5.3′ and its chain, including A's Lemma 5.1
and Proposition 5.2, re-checked from scratch. The [heuristic] items (Remark 7.2, ledger 15, 16, 20) were read, not audited.

Scratch files: `code_hostile_B/recompute.py` → `recompute.txt` (all of §1.2–§1.3, (A1)–(A13) from the text definitions at
40 digits, the constants of §3–§7, the worst-case arithmetic of Prop. A and Theorem RS′, Remark 6.1, Corollary 5.3′);
`code_hostile_B/spiral_check.py` → `spiral_check.txt` (an independent end-to-end evaluation of $\nabla U_{g_*}$ on a
scaled-down spiral, with and without A's taper; evidence only).

---

## 1. Verdicts

| result (constructor_B) | verdict | main point |
|---|---|---|
| Remark 6.1: "A's Lemma RS is false as stated" | **VALID WITH FIXES** (B1, B2) | The proof is correct for the **untapered** amplitude with B's parameters and any fixed $s_a=C\ge1$, except the bound $\lvert\nabla U_*(p(C))\rvert\le1.72$. The correct bound is $1.79$ (B1), and the conclusion is unchanged. The Summary's "false as stated [proved]" overstates this: A's RS literally uses the erf taper and ties $\eta,a$ to $C$, and that case is only [heuristic] in B (ledger 15). The wording must be changed (B2). |
| Lemma C, (A1)–(A13) for $L\ge10^{12}$ | **VALID** | All 13 conditions were recomputed from the text definitions; every one holds at $L_0$ with the margins in the table, and all margins are monotone. Cosmetic: the (A11) entry, and `code_B` checks three expressions that differ slightly from the text (B5). |
| G1–G5 (spiral geometry) | **VALID** | Every inequality was re-derived. |
| Lemma 3.1 (identities) | **VALID** | Re-derived, including the closed form of $\partial_{s_0}H$. |
| Lemma 3.2 (L1)–(L4), with the circle cancellation (L3) | **VALID** | $C(\sigma)\equiv0$ was re-derived; the constant 0.51 holds; the hypotheses are only $\lvert\kappa\rvert\le\bar\kappa$ and $\lvert\kappa'\rvert\le\bar\kappa'$ on the window. |
| Lemma 3.3 (far field, $\Phi\le\bar\Phi$) | **VALID** | The Stieltjes and integration-by-parts steps, the constants 1.367, 2.75, 0.161, 165 and 170, and the monotonicity were all checked. |
| Proposition A | **VALID** | Worst-case arithmetic: $\lvert J-J_0\rvert\le0.0033$, $\lvert\partial_{s_0}\log\lvert J\rvert\rvert\le0.0476v$, model drift in $[0.951v,1.049v]$, $\lvert e_y\rvert\le0.00434$. |
| Lemma P (pinned remainder) | **VALID** | Lattice sums $27.93\le28$ and $76.58\le77$; tail; the conversion $D(r)\ge vs_0-0.188$. |
| **Theorem RS′** (corrected Lemma RS) | **VALID** | No zeros on $S$; drift in $[0.916v,1.085v]\subset[0.9v,1.1v]$ with the text's own constants; outward push $\ge0.9947$. Every hypothesis of A's Lemma 5.1 (with F5) holds. |
| Lemma 7.1 (cost of $E$) | **VALID** | |
| **Corollary 5.3′** ($\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for $R\ge5\cdot10^{11}$; $\limsup\le4(6+\frac1\pi)$; $\le CR^{3/2}(\log R)^{1/4}$ for $R\ge2$) | **VALID WITH FIXES** (B3) | One rounding step is wrong: $1.026^{1/4}=1.00644>1.0064$. The true ratio gives $1.00637$, and the constants 25.436, 25.44 and 26 are unaffected. |
| A's Lemma 5.1 (with F5) and Prop. 5.2 (with F6), re-checked for this use | **VALID** | Re-derived independently, including the flux identity, the bijectivity of the hitting map and the measurability; one remark (B4) is optional. |
| Chain (R1)–(R7) and cited facts (NSV, the paper's `cor:window`, `lem:meas`, `eq:cov`) | **correct** | |

**Novelty.** Theorem RS′ and Corollary 5.3′: **NEW AS FAR AS WE CAN TELL** (§13). The ingredients are known: pinning
Taylor coefficients as in NSV's lower-bound constructions, coherent-state (Laplace) asymptotics, and the NSV flux
argument. The statement, that the length tail is $e^{-O(R^{3/2}(\log R)^{1/4})}$ and hence strictly heavier than the
distance tail $e^{-\Theta(R^{8/5})}$, was not found anywhere.

**Overall.** **VALID WITH FIXES (minor, fully specified).** No gap was found in Theorem RS′ or in Corollary 5.3′. §15 gives
the recommendation.

---

## 2. Remark 6.1 and the claim "A's Lemma RS is false"

### 2.1 What is proved

Remark 6.1 keeps B's parameters ($A_0=4$, $\eta=L^{-2}$, $a=3\sqrt{\log L}$), keeps the **untapered** amplitude $e^{-vs}$, and
sets $s_a=C$ for a fixed $C\ge1$. It shows that every $f\in E$ has
$\langle-\nabla U_f(p(C)),t(C)\rangle\le1.22v-0.389e^{-C^2/2}<0$ once $L\ge L_1(C)$. I re-derived each step.

- **Leibniz boundary term.** With $s_0=C$ the lower limit of $I$ is $-C$, and the term is $+e^{vC}e^{H(-C)}$. At $y=0$,
  (L2) gives $H(-C)=-C^2/2+\zeta$ with $\lvert\zeta\rvert\le\bar\kappa C^3/6$, which tends to 0 as $L\to\infty$ with $C$ fixed. Correct.
- **Model integral.** $J^{\rm tr}=\int_{-C}^\infty e^{-v\sigma-\sigma^2/2}d\sigma\in[1.24,2.51]$ for every $C\ge0$; the exact
  values are 2.109 at $C=1$ and 2.449 at $C=2$. Also $\lvert J-J^{\rm tr}\rvert\le1.4\bar\kappa+T_0+\bar\Phi\le0.0034$, so
  $\lvert\omega\rvert\le0.0034/1.24\le0.003$. Correct.
- **Real part.** $\operatorname{Re}(F(-C)/J)\ge e^{-C^2/2}\cdot0.3984\cdot e^{-0.01}\cos(0.013)/1.003=0.3932\,e^{-C^2/2}\ge0.389e^{-C^2/2}$.
  The remaining terms are bounded by $(2.8\bar\kappa'+2\bar\Phi)/1.23\le(0.0547+0.1)v/1.23\le0.126v\le0.13v$. Correct.
- **Gap (B1).** The step "$\lvert\partial_yJ\rvert\le2.1$ and $\lvert J\rvert\ge1.23$, so $\lvert\nabla U_*(p(C))\rvert\le1.72$"
  bounds only the **normal** component $\lvert\partial_yU_*\rvert=\lvert\operatorname{Re}(\partial_yJ/J)\rvert\le2.1/1.23=1.707$.
  The perturbation step needs the modulus $\lvert g_*^\sharp/g_*^\flat\rvert=\lvert\nabla U_*\rvert$. The tangential component
  is $\lvert v-\partial_{s_0}\log\lvert J\rvert\rvert$, and at $s_0=C$ it is of order $e^{-C^2/2}/J^{\rm tr}$, up to 0.51 at $C=1$.
  The worst-case Euclidean bounds are 1.7831 ($C=1$), 1.7304 ($C=1.5$), 1.7119 ($C=2$) and 1.7074 ($C=3$)
  (`recompute.txt`), so 1.72 is false for $C<1.8$ or so.
  **Fix B1:** replace 1.72 by 1.79. Then the perturbation is $\le1.79\cdot1.22\,\varepsilon_h/1.229\le1.777\,\varepsilon_h\le0.089v$, and
  $\langle-\nabla U_f,t\rangle\le1.13v+0.089v-0.389e^{-C^2/2}\le1.22v-0.389e^{-C^2/2}$. The displayed conclusion stands as written.

With B1 the proof is complete for the untapered variant. Lemma P applies at $p(C)$: its proof uses only
$\rho_{\rm in}-\frac12\le r\le\rho_{\rm out}+\frac12$ and $vs_0\le D(r)+0.188$, and the latter holds for any $s_0$ by G1(a).

### 2.2 Does this refute A's Lemma RS *as stated*?

A's RS (constructor_A §5) asserts the existence of absolute $A_0,C$ such that, with $\eta=L^{-C}$, $a=C\sqrt{\log L}$, $s_a=C$,
$s_b=L-C$ **and the erf taper $\sigma_0=2$ in $g_*$ and in the $c_k$**, every $f\in E$ satisfies (i′) and (ii′). A refutation
must therefore cover:
- the tapered model;
- every $A_0>0$;
- $\eta$ and $a$ tied to $C$.

Remark 6.1 covers none of the three. B is aware of this: the last paragraph of Remark 6.1 and ledger item 15 label the
taper case [heuristic]. But Summary bullet 1 ("A's Lemma RS is false as stated … [proved]") and §1.5 item 1 overstate it.

My assessment of the literal statement:
- **Numerically, the taper makes things worse.**
  - With A's taper on the scaled-down spiral ($g=6$, $v=0.004$), the drift at $y=0$ is $-381.8v$, $-237v$, $-114v$, $-32.9v$, $-3.07v$ at
    $s_0=2,4,6,8,10$. It is $0.856v$ at $s_0=12$ and $v$ only from $s_0\approx16$ on (`spiral_check.txt`).
  - In the straight-line limit, the taper's contribution to $\partial_{s_0}\log\lvert J\rvert$ at $s_0=C$ is
    $c_\chi(C)=\partial_s\log\int_0^\infty\chi_\infty(u)e^{-(u-s)^2/2}du\big|_{s=C}>0$. Its values are 1.53, 0.953, 0.461,
    0.135, $1.6\cdot10^{-2}$, $5.7\cdot10^{-4}$, $5.4\cdot10^{-6}$ at $C=2,4,\dots,14$, and it is independent of $L$.
  - So for every fixed $C$ the drift at $(C,0)$ tends to $-c_\chi(C)<0$, while (ii′) requires $\ge v/2$.
- **A proof sketch for $C>\sqrt3/2$ and every $A_0>0$.**
  - Take $f_0=\sum_{k\le K_0}c_k^\chi e_k$. It lies in $E$, since $\xi_k=c_k$ for $k\le K_0$ and $\xi_k=0$ beyond.
  - By (1.1), $\lvert c_k^\chi\rvert\le Le^{-(\sqrt k-\rho_{\rm out})^2}$ for $k>K_0$. So the remainder
    $\lvert(f_0-g_*^\chi)^\flat\rvert+\lvert(f_0-g_*^\chi)^\sharp\rvert$ at $p(C)$ is $O(L\rho_{\rm out}a^2e^{-2(a-1)^2})=L^{3/2-2C^2+o(1)}$, which
    tends to 0. This follows by grouping the terms by $\lfloor\sqrt k\rfloor$ as in Lemma P.
  - The model terms converge to the straight-line limit: $\bar\kappa,\bar\kappa'\to0$, and the other turns are $\le\bar\Phi(g)\to0$ for any $A_0>0$.
  - The failure margin $c_\chi(C)$ is of order 1, so neither a perturbation $o(1)$ nor centring the strip on the crest line
    (within $O(L^{-1/4})$ of $p$) can restore (ii′).
  - For $C\le\sqrt3/2$ a sharper bound on $c_k$, or a different element of $E$, is needed. Neither is in B.

**Fix B2 (wording).** Replace Summary bullet 1 and the first sentence of §1.5 item 1 by:
"With an absolute $s_a=C\ge1$ and the untapered amplitude (all other parameters as in §1.2), (ii′) fails near the outer end
for large $L$ (Remark 6.1) [proved]. The same failure for A's erf taper, i.e. for A's Lemma RS as literally stated, is
[heuristic] (ledger 15)."

None of the main results uses Remark 6.1. It only motivates the choice $s_a=2g$.

---

## 3. Lemma C: parameters (§1.2) and (A1)–(A13), recomputed

`recompute.py` codes every quantity from the **text** definitions, at 40 digits:
- $T_0$ and $T_1$ by quadrature;
- $L_{\rm arm}=\mathsf F(\theta_{\rm out})-\mathsf F(\theta_{\rm in})$ exactly.

Values at $L_0=10^{12}$:

| quantity | value | condition | margin |
|---|---|---|---|
| $g$ | 10.51304 | (A1) $\ge10$ | ✔ |
| $\bar\kappa$ | $1.0000028\cdot10^{-3}$ | (A2) $\le0.002$ | ✔ |
| $\varepsilon_2$ | $6.474\cdot10^{-4}$ | (A3) $\le0.01$ | ✔ |
| $v$ | $3.0842\cdot10^{-7}$ | (A4) $\le0.01$ | ✔ |
| $g/\rho_{\rm in}$; $g^3/(16\rho_{\rm in}^2)$ | 0.01051; $7.26\cdot10^{-5}$ | (A5) | ✔ |
| $\theta_{\rm in}$ | 597.656 | (A6) $\ge10$ | ✔ |
| $\varepsilon_1$ | $1.938\cdot10^{-6}$ | (A7) $\le0.01$ | ✔ |
| $1.28\bar\kappa'/(v/40)$ | 0.2778 | (A8) $\le1$ | ✔ |
| $\log\bar\Phi-\log(v/20)$ | $-13.996$ | (A9) $\le0$ | ✔ |
| $\log\varepsilon_h-\log(v/20)$ | $-18.761$ | (A10) $\le0$ | ✔ |
| $\log(T_0+T_1)$ | $-220.31$ | (A11) $\le\log10^{-40}$ | ✔ |
| $(a+1.5)/\rho_{\rm out}$ | $9.44\cdot10^{-6}$ | (A12) $\le10^{-4}$ | ✔ |
| $((\rho_{\rm out}+a)^2+1)/\rho_{\rm out}^2$ | $1+1.7\cdot10^{-5}$ | (A13) $\le1.001$ | ✔ |

G1(a) is confirmed exactly: $L-\pi\sqrt L/g=999\,999\,701\,171.9\le L_{\rm arm}=999\,999\,701\,178.2\le L$.

**Monotonicity.** I re-derived each reduction in the proof:
- the formulas $\varepsilon_1=\frac{\sqrt g}{4\pi\sqrt L}(\frac\ell4+\frac12\log\frac g\pi)$, $51.2\bar\kappa'/v=\frac{51.2}{2\pi}g^{3/2}L^{-1/4}(1+4\theta_{\rm in}^{-2})$ and
  $\log(20\bar\Phi/v)=\log3400+2.5\log g+1.36g-0.86-\frac38g^2$ (with $\ell=g^2/4$);
- for (A10), the exponent of $\bar S_2$, which is $-9\ell+10.08\sqrt\ell-2.79$; B's "$11\sqrt\ell$" is a valid upper bound;
- for (A11), $T_0+T_1\le2e^{v^2/2}e^{-(\sigma_c-v)^2/2}\big(1+\frac{1+v}{\sigma_c-v}\big)\le4\sigma_ce^{-(\sigma_c-v)^2/2+v^2/2}$ for $\sigma_c\ge2$.

All are correct. Every margin moves in the right direction between $10^{12}$, $10^{12.5}$, $10^{13}$, $10^{20}$ and $10^{100}$.
All 13 conditions hold on the grid $10^{12}$ to $10^{14}$ (step $10^{0.002}$), then to $10^{300}$ (step $10^{0.05}$).

**Cosmetic (B5).**
- In the table, (A11) is listed as "$\approx e^{-215}$". The value is $e^{-220.3}$; the text's figure is a loose upper estimate.
- `code_B/constants.py` checks three expressions that differ from the text, all in the safe direction or harmless:
  - (A11): $T_0$ only, with the worst-case $v=0.01$;
  - (A12): $(a+0.25)/\rho_{\rm out}$ instead of $(a+1.5)/\rho_{\rm out}$;
  - its docstring says "(A1)–(A10)".

  The text's own expressions hold (`recompute.txt`).
- For (A10), "poly($\ell$)" is not written out. The log-derivative of the majorant is $\le O(1/\ell)-6.5+5.5/\sqrt\ell<0$ for $\ell\ge27.6$, so this is cosmetic.

---

## 4. Spiral geometry G1–G5

- **G1.**
  - (a): from $bu\le b\sqrt{1+u^2}\le bu+\frac b{2u}$, $\pi\rho_{\rm out}^2/g=L$, and $\frac b2\log\frac{\rho_{\rm out}}{\rho_{\rm in}}\le\pi\sqrt L/g$.
  - (b): both cases of the sign of $s-s_0$ are right; also $\frac{v\pi}g2\rho_{\rm out}=\frac{2\sqrt\pi}g$ and $\varepsilon_1=v\frac b2\log\frac{\rho_{\rm out}}{\rho_{\rm in}}$. ✔
- **G2.** The curvature of $r=b\theta$, its derivative $\frac{d|\kappa|}{d\theta}=-\theta(\theta^2+4)/(b(\theta^2+1)^{5/2})$, the polynomial
  identity $(x+1)^5-(x+2)^2x^3=x^4+6x^3+10x^2+5x+1$, and the monotonicity were re-derived. ✔
- **G3.** All three cases were checked:
  - $\Delta\ge2\pi$: the chord is $\ge b\Delta\ge g$.
  - $\Delta\le\pi$: $b\sqrt{1+\theta'^2}\le1.005\rho'$ by (A6); $\rho\ge0.85\rho'$ by (A5); $\frac2\pi\sqrt{0.85}\cdot\frac2{1.005}=1.168\ge1.16$.
  - $\pi\le\Delta<2\pi$: the quadratic minimum $g^2/(1+g^2/(16\rho\rho'))$.

  Each bound is $\ge g_1$. ✔
- **G4.** Both cases were re-derived:
  - $|z|\ge2R$: window count $\frac{2R}g+1.17$ (since $\alpha/\pi\le\frac16$); per window $\pi R\cdot1.005\cdot1.5=4.74R$.
  - $|z|<2R$: $\frac{9\pi}gR^2+\frac b2\log\frac{3R}{\rho_{\rm in}}$ and $\frac{3g}{4\pi\rho_{\rm in}}\le1$.
- **G5.**
  - $\langle\Psi(s_2,y_2)-\Psi(s_1,y_1),t_1\rangle=\int_0^\sigma\cos\alpha-y_2\sin\alpha(\sigma)$. This uses
    $\langle n(s_2),t_1\rangle=\langle it_1e^{i\alpha(\sigma)},t_1\rangle=-\sin\alpha(\sigma)$ and $\langle n_1,t_1\rangle=0$.
  - The bound $\ge\sigma(1-\bar\kappa^2\sigma^2/6-\bar\kappa/2)\ge0.99\sigma$ holds by (A3).
  - Far pairs are handled by G3 ($g_1>1$). ✔

---

## 5. Lemmas 3.1–3.3

- **Lemma 3.1.** I re-derived all three identities from $H=z(\bar p(s_0+\sigma)-\bar p(s_0))-\frac12(|p(s_0+\sigma)|^2-|p(s_0)|^2)+i(\psi(s_0+\sigma)-\psi(s_0))$.
  The derivation uses $-\operatorname{Re}(\bar pp')+i\operatorname{Im}(\bar pp')=-p\bar p'$, $\partial_{s_0}z=(1-\kappa_0y)t_0$ and
  $(z-p(s_0))\bar t_0=iy$. ✔
- **Lemma 3.2.**
  - (L1): $\operatorname{Re}H=\int_0^\sigma[y\sin\alpha-\int_0^\tau\cos(\alpha(u)-\alpha(\tau))du]$. This gives $-\frac{\sigma^2}2(1-|y|\bar\kappa-\bar\kappa^2\sigma^2/12)$ and the
    bracket is $\ge1-\varepsilon_2$. ✔
  - (L3): with $\alpha=\kappa_0u$, both integrals equal $(1-e^{-i\kappa_0\sigma})/(i\kappa_0)$, so
    $C(\sigma)=iy(e^{-i\kappa_0\sigma}-1)+iy(1-e^{-i\kappa_0\sigma})=0$. ✔ The term-by-term subtraction then uses
    $|\beta(\sigma)|\le\bar\kappa'\sigma^2/2$, $|\beta(u)-\beta(\sigma)|\le\bar\kappa'(\sigma^2-u^2)/2$ and $|1-\kappa_0y|\le1.001$. It gives
    $\bar\kappa'(|y|\frac{\sigma^2}2+\frac{\sigma^3}3+\frac{1.001\sigma^3}6)$, with $\frac13+\frac{1.001}6=0.50017<0.51$. ✔
  - The window $[s_0-\sigma_c,s_0+\sigma_c]\subset[0,L_{\rm arm}]$ for $s_0\in[s_a,s_b]$, and the sign of $\kappa$ is constant (G2), so
    $|\kappa(s_0+w)-\kappa_0|\le\bar\kappa'|w|$ is legitimate.
  - (L2) and (L4) are immediate. ✔
- **Lemma 3.3.**
  - (F1): uses $g-g_1=g^3/(32\rho_{\rm in}^2)\le\frac12$.
  - (F2): $|e^H|=e^{-d^2/2+y^2/2}$, plus G1(b).
  - (F3): the three-term bound $1.001(d+\frac12)+d+\frac12=2.001(d+\frac12)$.
  - (F4): $e^{0.01+0.17725+0.125}=1.3665\le1.367$; $1.367\cdot2.01=2.748\le2.75$; $\mathsf G$ decreases on $[1.5,\infty)$; the
    Stieltjes identity $\int_{\rm Far}\mathsf G(d(s))ds=-\int\mu\,d\mathsf G\le\mathsf G(d_0)M(d_0)+\int_{d_0}^\infty\mathsf GM'$ holds
    because $\mu(d_0^-)=0$ and $-\mathsf G'\ge0$; $M'(d_0+w)\le30(3+w)\le90(1+w)$; $\int_0^\infty(1+w)^2e^{-8w}dw=0.16016\le0.161$;
    $60d_0+14.5\le60(d_0+1)$; $2\sup F_0\le2.734e^{q(d_0)}$; and $(d+1)^2e^{q(d)}$ decreases for $d\ge2$.

  All ✔. Neither G3 nor G4 needs $s_0\in[s_a,s_b]$, which Lemma 7.1(1) uses.

---

## 6. Proposition A

- **Leibniz.** The Leibniz formula with moving limits (signs $+e^{vs_0}e^{H(-s_0)}$ and $-e^{-v(L_{\rm arm}-s_0)}e^{H(L_{\rm arm}-s_0)}$) is
  correct. Both endpoints lie in Far because $s_0\in[\sigma_c,L_{\rm arm}-\sigma_c]$.
- **The window integrals.** $C_1',C_2',C_3'$ correctly majorize the window integrals, using $e^{v|\sigma|}\le e^{0.01|\sigma|}$, $e^{\operatorname{Re}H}\le e^{-0.495\sigma^2}$ and
  $|e^A-e^B|\le|A-B|\max(e^{\operatorname{Re}A},e^{\operatorname{Re}B})$. Recomputed: $C_1'=1.33967$, $C_2'=2.76765$, $C_3'=3.64576$.
- **Worst case.** I re-evaluated every numerical step at the worst values allowed by (A1)–(A13):
  - $\bar\kappa=0.002$, $v=0.01$, $\bar\Phi=v/20$, $T_0,T_1\le10^{-40}$;
  - results: $|J-J_0|\le0.0033$; $|J|\ge2.2088$; $|g_*^\flat|\ge1.9415e^{-vs_0}$; $|\partial_{s_0}\log|J||\le0.0476v$;
  - the model drift is in $[0.9515v,1.0486v]$, against the text's $[0.949v,1.052v]$, so the text is conservative;
  - $|e_y|\le0.004341$; the push is $\ge0.99566$; $|\nabla U_*|\le1.0149$.

  All are within the text's bounds.
- **(3.1)–(3.2).** $U_*\circ\Psi=-vs_0-\frac{y^2}2+\log|J|$, and the factor $(1-\kappa_0y)^{-1}$ comes from $\partial_{s_0}\Psi=(1-\kappa_0y)t_0$. Both ✔.

---

## 7. Lemma P

- **Pointwise bound.** $1+|k-r^2|/r\le(1+|u|)^2$ for $r\ge1$; I checked both signs of $u$.
- **Terms $k\le K_0$.**
  - The factor $e^{D(r)-D(\sqrt k)}\le e^{0.36u_+}$ holds since $\frac{2\sqrt\pi}g(1+\frac{a+1.5}{2\rho_{\rm out}})\le0.3545$.
  - The grouping by $m=\lfloor\sqrt k\rfloor$ uses $2m+1\le2r+1+2|w|$.
  - $G$ has its maximum 3.63501 at $x=1.2492$; $G(1)=3.47743$; $\sum_{m\ge1}G(m)=6.53938$; $\sum_{m\ge1}(m+1)G(m)=16.7374$.
  - I re-derived the crude lattice bounds with the side-by-side bound $\sup_{x\ge n-1}G$. They give $27.934\le28$ and $76.579\le77$, and
    $56r+182\le60(r+4)$. ✔
- **Terms $k>K_0$.**
  - $u_k>a-\frac12$; $e^{D(r)}\le e^{0.36u_k}$, which is trivially true when $r>\rho_{\rm out}$.
  - $|\delta_k|\le1+\log k+L\le3L+2u_k$; the group count is $\le L+2w$.
  - $\Xi(w+1)\le\frac12\Xi(w)$ for $w\ge2$; and $2\Xi(a-1.5)\le\bar S_2$, with the $(w+2)$ and $+2$ there coming from taking the
    polynomial factor at $w+1$. ✔
- **Conversion.** $D(r)\ge vs_0-\varepsilon_1-\frac{\sqrt\pi}g(1+\frac1{4\rho_{\rm out}})\ge vs_0-0.188$, and $e^{0.188}=1.2068\le1.22$. ✔
- **Side facts.** The convergence of the series for $h$ and its derivative is correct, by Cauchy–Schwarz with $\|g_*\|<\infty$ and the tail
  bound on $E_{\rm tail}$. So is $|c_k|\le L$, since $\sup_\rho\rho^ke^{-\rho^2/2}=(k/e)^{k/2}$ and $k!\ge k^ke^{-k}$.

---

## 8. Theorem RS′ (§6)

- **No zeros.** $|h^\flat|\le1.22e^{-vs_0}\varepsilon_h\le1.22\cdot(v/20)e^{-vs_0}\le6.1\cdot10^{-4}e^{-vs_0}$, while
  $|g_*^\flat|\ge1.94e^{-vs_0}$. ✔
- **Perturbation identity.** $\overline{\nabla U_F}=F^\sharp/F^\flat$ (from $\nabla\log|F|=\overline{F'/F}$ and $\nabla\frac{|z|^2}2=z$), and
  $\frac{f^\sharp}{f^\flat}-\frac{g^\sharp}{g^\flat}=\frac{h^\sharp-(g^\sharp/g^\flat)h^\flat}{g^\flat+h^\flat}$. Both ✔.
  The factors $e^{-vs_0}$ cancel, giving $1.02\cdot1.22/1.9393=0.6417$, so the perturbation is
  $\le0.642\varepsilon_h\le0.0321v$. ✔
- **(ii′) and (i′).** (ii′): $[0.9515v-0.0321v,\,1.0486v+0.0321v]=[0.919v,1.081v]$ with my constants, or $[0.916v,1.085v]$ with the
  text's, both $\subset[0.9v,1.1v]$. (i′): $\ge0.9957-0.0321v\ge0.99$. ✔
- **Hypotheses of A's Lemma 5.1, one by one.**
  - $p|_{[s_a,s_b]}$ is a $C^\infty$ unit-speed reparametrisation of a regular curve.
  - $|\kappa|\le\kappa_0=\bar\kappa\le0.002$ (G2, (A2)), and $W=\frac12\le1/(2\kappa_0)=250$.
  - $\Psi$ is injective on $Q$ (G5), and $f\ne0$ on $S$.
  - (i′) holds with strict inequality.
  - (ii′) holds with the same $v$ that appears in the rate $e^{-6(s_b-s_a)/v}$.
  - F5: $s_b-s_a=L_{\rm arm}-4g\ge1$.
  - All of $p,W,v,s_a,s_b$ are deterministic functions of $L$, as Prop. 5.2 requires.
- **Independent numerics.** `spiral_check.py` evaluates $g_*$ directly on a scaled-down spiral with B's design ($g=6$,
  $\rho_{\rm in}=30$, $\rho_{\rm out}=140$, $v=0.004$). It uses a cancellation-free formula for $\mathcal E(s;z)-\mathcal E(s_0;z)$,
  and $U$ is base-point independent to $10^{-15}$. Results:
  - The drift is $1.0000v$ at $y=0$ for all $6\le s_0\le L_{\rm arm}-8$, and $1.031v$ at $L_{\rm arm}-4$, which is still inside
    $[2g,L_{\rm arm}-2g]$ for this small $g$ only up to $L_{\rm arm}-12$. At $y=\mp\frac12$ it is $(1\pm0.004)v$ to $(1\pm0.017)v$.
    This is exactly the factor $(1-\kappa y)^{-1}$ (with $|\kappa|\approx1/\rho$), because the error in $\partial_{s_0}\log|J|$ is $O(\kappa')$,
    as Remark 4.1 says.
  - The normal pushes are 0.992–1.008.
  - Outside $[2g,L_{\rm arm}-2g]$ the drift fails, e.g. $-12.9v$ at $s_0=2$ and $+72.5v$ at $s_0=L_{\rm arm}-1$, as Remark 6.1 predicts.

  This is evidence only, but it is an end-to-end check of the mechanism independent of `code_A` and `code_B`.

---

## 9. Lemma 7.1 and Corollary 5.3′ (§7)

**Lemma 7.1.**
- **(1).**
  - $\|g_*\|^2=\sum|c_k|^2$, since $\{e_k\}$ is an orthonormal basis of $\mathcal F$, $g_*$ is a Bochner integral in $\mathcal F$
    ($\|k_q\|=1$, continuous in $q$), and $\langle k_q,e_k\rangle=e^{-|q|^2/2}\bar q^k/\sqrt{k!}$.
  - The near part is $\sqrt{2\pi/0.99}=2.5193\le2.52$. (L1) at a base point near the ends is legitimate, since its proof is
    pointwise and uses only $|\kappa|\le\bar\kappa$.
  - The far part is $\le\bar\Phi$ by G3, G4 and the (F4) computation, which do not need $s\in[s_a,s_b]$.

  ✔
- **(2).**
  - $\mathbb P(|\xi-c|\le\varepsilon)\ge\varepsilon^2e^{-(|c|+\varepsilon)^2}$.
  - $c_t=0.0761$, against the bound $1.06e^{-1}(\pi^2/6-1)=0.2515$.
  - $\sum_{k=0}^{N}(X-k)\le(X+1)^2/2$ for $N=\lfloor X\rfloor$: the difference is $(N+1)+\{X\}^2>0$.
  - $\frac{v\pi}g\rho_{\rm out}^4=\frac{\sqrt g}\pi L^{3/2}$, and the $3\sqrt{L/g}$ correction is right.
  - $1.001\cdot4/\pi=1.2745\le1.28$.
  - $-D(\sqrt k)\le3\sqrt\pi\cdot1.0001=5.318\le5.32$ for $k\le K_0$, since $a/g=\frac32$.

  ✔

**Corollary 5.3′.**
- **Step 1.**
  - $P\ge\mathbb P(E)\frac{W}{4\pi r^2}e^{-6(s_b-s_a)/v}$, with $8\pi r^2\le8.01gL\le L^2$ and $6(s_b-s_a)/v\le6\sqrt gL^{3/2}$.
  - $B(L)$ majorizes the sum: $5.06L+1.26+3\sqrt{L/g}\le5.1L+3\sqrt L+2$.

  ✔
- **Step 2.**
  - $2(\lambda-R)\ge2\sqrt R-\pi\sqrt L/g-4g-1$, which is positive.
  - Recomputed without cancellation: $\lambda-R\ge0.789\sqrt R$ at $R_0$, rising to $0.958\sqrt R$ at $10^{300}$. ✔
  - $\lambda(L)>R$ gives $\{\ell_0\ge\lambda\}\subset\{\ell_0>R\}$. ✔
- **Step 3.**
  - $(1+R^{-1/2})^{3/2}-1=2.12\cdot10^{-6}\le2.2\cdot10^{-6}$.
  - $\log L/\log R=1.02573$ at $R_0$. **But** the text then writes "$\le1.026\log R$, hence $\sqrt g\le1.0064\sqrt2(\log R)^{1/4}$", and
    $1.026^{1/4}=1.006438>1.0064$.

    **Fix B3:** write $\log L\le1.02574\log R$, whose fourth root is $1.006372\le1.0064$, or replace 1.0064 by 1.00644.
    With 1.00644 the leading term is $25.2732\cdot1.006438\cdot(1+2.2\cdot10^{-6})=25.43599\le25.436$, so every later constant
    (25.436, 25.44, 26, and the $\limsup$ $4(6+\frac1\pi)=25.2732$) stands.
  - The other terms of $B$, relative to the leading one, are $\approx1.8\cdot10^{-5}\le1.2\cdot10^{-4}$ at $L_0$, and decrease. ✔
  - Grid: the maximum of $B(L)/(R^{3/2}(\log R)^{1/4})$ is $25.4348$ at $R_0$, and the ratio decreases to $25.2796$ at $10^{300}$. ✔
- **Step 4.**
  - $\Lambda$ is nondecreasing, and $\Lambda(R_0)<\infty$ because $P\ge\mathbb P(E)\cdot(\dots)>0$.
  - $R^{3/2}(\log R)^{1/4}$ increases on $[2,\infty)$.
  - $C=26R_0^{3/2}(\log R_0)^{1/4}/(2^{3/2}(\log2)^{1/4})=8.11\cdot10^{18}$. ✔
- **Limsup.** $(6+\frac1\pi)\sqrt g\,L^{3/2}$ with $L\sim2R$ and $\sqrt g\sim\sqrt2(\log R)^{1/4}$ gives $4(6+\frac1\pi)R^{3/2}(\log R)^{1/4}$. ✔

---

## 10. A's Lemma 5.1 (with F5) and Proposition 5.2 (with F6), re-checked for this use

I re-derived A's proof (constructor_A §5, lines 245–277) without using B's summary of it.
- **Speed bounds.** $\det D\Psi=1-\kappa y\in[\frac12,\frac32]$ and $|\nabla s|=(1-\kappa y)^{-1}\le2$. The speed
  $ds/d\tau=\langle X,t\rangle/(1-\kappa y)\in[\frac v3,4v]$ under (ii′). ✔
- **Exits.** No zeros and no critical points lie in $S$, since the drift is $\ge0.9v>0$. Forward curves leave $S$ only through
  the sides or through $J(s_b)$, and backward curves cannot leave through the sides, by (i′). ✔
- **Hitting map.** The first-hitting map $\Theta:\Gamma_s\to\Gamma_{s'}$ is injective (uniqueness of the flow) and onto: the
  backward curve from a point of $\Gamma_{s'}$ reaches $J(s)$ within time $3(s'-s)/v$ while staying in $S$, and the point it
  reaches lies in $\mathcal T$. The hitting time is smooth by transversality, since $\langle X,t(s')\rangle>0$ on $J(s')$. ✔
- **Flux identity.** For $\omega=\iota_X(dx\wedge dy)$: $L_X\omega=d\iota_X\omega+\iota_Xd\omega=0+\iota_X(\operatorname{div}X\,dx\wedge dy)=2\omega$,
  because $\operatorname{div}(-\nabla U)=-\Delta U=2$ off the zeros (`main.tex`, line 70). Since $\omega(X)=0$, the variable
  hitting time drops out and $\Theta^*\omega=e^{2t_{s'}}\omega$ on $\Gamma_s$. So $F(s')\le e^{6(s'-s)/v}F(s)$, and
  $F(s_b)\ge\frac v2\cdot2W$. ✔
- **Area.** $\int_{s_a}^{s_a+1}\!\int\mathbf 1_{\mathcal T}(1-\kappa y)\,dy\,ds\ge\frac12\cdot\frac W2e^{-6(s_b-s_a)/v}$. This needs F5. ✔
- **Length.** The increment of $s$ is $\ge s_b-s_a-1$ and $|\nabla s|\le2$, so $\ell_z\ge\frac12(s_b-s_a-1)$. ✔
- **Prop. 5.2.**
  - Tonelli needs joint Borel measurability, which is `lem:meas`(b).
  - Stationarity, i.e. that the law of $\ell_z$ does not depend on $z$, is `eq:cov` (`main.tex` line 185).
  - "A.e. point lies in a basin" holds on the full-measure set $\mathcal P$ ((P2), $m_2(\mathbb C\setminus\mathcal B_f)=0$).
  - With F6 ($\ge\lambda$), $\mathbb P(\ell_0\ge\lambda)\ge\mathbb P(E)\frac W{4\pi r^2}e^{-6(s_b-s_a)/v}$. ✔
- **Remark B4 (optional).** Neither A nor B says why $\mathcal T$ is measurable, which the area integral needs. $\mathcal T$ is
  closed. Suppose $z_n\in\mathcal T$ and $z_n\to z$. The hitting times are $\le3(s_b-s_a)/v$, so pass to a convergent
  subsequence. By continuous dependence, the limit curve stays in the closed set $S$ and ends on the closed set $J(s_b)$.
  One sentence would close this.

The fixes F5 and F6 of the first hostile audit are needed and sufficient. B satisfies F5 explicitly (G5) and uses the F6 form.

---

## 11. Cited facts

| fact | where | check |
|---|---|---|
| Corollary `cor:window`: $4R-4\log R-\log(1.5\cdot10^6)\le\Lambda(R)\le C_0R^{8/5}$, for $R\ge1$ | `main.tex` lines 105–114 | ✔. B uses the lower side for $R\ge2$, within range. |
| `eq:nsv-distance`: $ce^{-CR^{8/5}}\le\mathbb P\{|z-a_z|>R\}\le Ce^{-cR^{8/5}}$ | `main.tex` lines 70–73; NSV Theorem 1.5 | ✔ (NSV abstract and Thm 1.5 re-read in the arXiv HTML) |
| NSV Theorem 1.2 (partition into basins of area $\pi$), used through (R1) | `main.tex` line 70 | ✔ |
| NSV Question 12.2 (the order of $\mathbb P\{\ell_z>R\}$) is open | NSV §12.2 | ✔, re-read |
| `eq:cov`, and the laws of $\ell_z$ and $\tau_z$ do not depend on $z$ | `main.tex` lines 181–185 | ✔ |
| `lem:meas`(b): Borel versions of $a_z,\tau_z,\ell_z$ on $\mathbb C\times H$ | `main.tex` lines 187–192 | ✔ |
| NSV flux argument (§9, TeX label `lemma8.2`), the source of the technique of Lemma 5.1 | NSV | attribution correct |
| [Iva] (N2), §2.1, §6.2 | cited through the paper | not re-audited here; used only as the paper uses it |

The consequence claimed in §1.4 is correct. $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}=o(R^{8/5})$, while the distance tail has
exponent $\Theta(R^{8/5})$. So $\mathbb P\{\ell_z>R\}\ge e^{-o(R^{8/5})}\gg\mathbb P\{|z-a_z|>R\}$, i.e. the length tail is strictly
heavier in the exponent.

---

## 12. Numerics

- **B's scripts**, rerun in a scratch copy at `nice -n 10`:
  - `constants.txt` and `corollary_check.txt` are reproduced byte for byte.
  - `local_check.py` reproduces the 29 lines it prints. The stored `local_check.txt` has **18 extra trailing lines**
    ("rho= … L2= … L3= … L4= … L1= …") that the stored script does not print. They repeat the table's ratios to more digits,
    and §8's quoted ranges (L3: 0.773–0.908 at $|y|=\frac12$; $\le0.38$ at $y=0$) are consistent with the table. This is a
    provenance nit (B5).
- **`code_hostile_B/recompute.py`** (40-digit arithmetic, text definitions) covers:
  - (A1)–(A13) at $L_0$ and on the grid;
  - the one-dimensional constants and lattice sums;
  - the worst-case arithmetic of Prop. A and Theorem RS′;
  - the Remark 6.1 constants;
  - Corollary 5.3′.

  Everything agrees with the text except B1, B3 and the (A11) table entry.
- **`code_hostile_B/spiral_check.py`** does the end-to-end evaluation of $\nabla U_{g_*}$ (§8 above), and evaluates A's taper
  and $c_\chi(C)$ (§2.2). It is independent of `code_A` and `code_B`. A first version double-conjugated $\bar p-\bar p_0$, and
  its output was rejected because $U$ depended on the base point. After the fix, $U$ is base-point independent and agrees with
  a 30-digit direct evaluation.

---

## 13. Novelty

**Verdicts.**
- **Theorem RS′** (the corrected robust-spiral lemma): **NEW AS FAR AS WE CAN TELL.** The ingredients are known:
  - pinning finitely many Taylor coefficients of $f$ near those of a model function, as in NSV's lower-bound constructions;
  - Laplace and coherent-state asymptotics in the Fock space;
  - the flux (Liouville) argument of NSV §9.

  Not found anywhere: the Archimedean-spiral chirp $g_*$ with the phase $\psi=\frac{b^2}3(\theta^3-\theta_{\rm out}^3)$, the
  circle cancellation (L3) that leaves only $\kappa'$ in the tangential error, and a robust strip with drift $\asymp(gL)^{-1/2}$.
- **Corollary 5.3′**, i.e. $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$, so the length tail is strictly heavier than the NSV distance tail
  $e^{-\Theta(R^{8/5})}$: **NEW AS FAR AS WE CAN TELL.**
  - The only published bounds on $\mathbb P\{\ell_z>R\}$ are the trivial $\ell_z\ge|z-a_z|$, which gives exponent $\frac85$, and the
    paper's own lower side.
  - NSV Question 12.2 is posed as open in every source found.

**Searches done (2026-12-08).**
1. **Works citing NSV** (*Transportation to random zeroes by the gradient flow*), through the open bibliographic index (work
   id W2080797741; 71 records returned, the newest dated 2026-09-06).
   - Every title and abstract was screened for "length", "gradient curve", "flow line", "travel time", "spiral", "tail",
     "allocation" and "basin". The only hits were unrelated uses (tails of matchings and allocations, chapters of a
     time–frequency monograph).
   - The 2025–2026 records are on: a CLT for real zeros of random Weyl polynomials; a variance transfer principle for
     hyperuniform processes; repelled point processes; zero correlations of orthonormal Gaussian functions; optimal matchings of
     perturbed lattices; lecture notes *Complex Gaussian zeros and eigenvalues*; sampling properties of GEF zeros; optimal
     transport of stationary point processes. None concerns $\ell_z$.
2. **Works since 2023, same index,** citing:
   - Chatterjee–Peled–Peres–Romik, *Gravitational allocation to Poisson points* (16 records);
   - the Nazarov–Sodin ICM survey *Random complex zeroes and random nodal lines* (7);
   - *Gravitational allocation for uniform points on the sphere* (6).

   None concerns the length of flow lines.
3. **arXiv API**, all-field queries:
   - "gravitational allocation": 4 results, 2006–2017;
   - "gradient flow" AND "Gaussian entire": 1 (NSV);
   - "gradient curve" AND random AND zeros: 0;
   - "Gaussian entire function" AND basin: 1 (NSV);
   - "random zeros" AND transport: 2 (NSV and an unrelated 2026 optimisation preprint);
   - spiral AND "Gaussian entire": 0;
   - "flow lines" AND zeros AND Gaussian: 1, unrelated;
   - allocation AND "Gaussian analytic": 0.
4. **General web searches**, five in all:
   - three today: the tail of the gradient-curve length for the GEF (lower bound, spiral); NSV and the length of gradient curves
     as an open question; the 2025 lecture notes together with gradient flow and basins;
   - two earlier in this session: length tails in gravitational allocation, and the status of Question 12.2.

   Found: NSV (Q12.2 still posed); the ICM survey, whose full text I grepped for "length of", "travel time" and "tentacle" and
   which has nothing on $\ell_z$; the lecture notes, whose abstract does not treat gradient-flow lengths; catalogue pages; and
   unrelated pages.
5. These results agree with B's §0 check made the same day.

**Limitations.** For the citing works only titles and abstracts were read; the full texts of the 2025–2026 citers were not.
Very recent preprints may not yet be indexed.

---

## 14. Fixes (all minor, fully specified)

- **B1 (Remark 6.1, "Perturbation" bullet).**
  - Replace "$|\nabla U_*(p(C))|\le1.72$" by "$|\nabla U_*(p(C))|\le1.79$ (Euclidean norm)". The supporting bounds are: normal
    component $\le2.1/1.23\le1.708$; tangential component $\le v+(e^{vC-C^2/2+0.01}+2.8\bar\kappa'+2\bar\Phi)/1.23\le0.52$ for $C\ge1$.
  - Replace "$1.72\cdot1.22\varepsilon_h/1.229\le1.71\varepsilon_h\le0.086v$" by "$1.79\cdot1.22\varepsilon_h/1.229\le1.777\varepsilon_h\le0.089v$".

  The displayed bound $1.22v-0.389e^{-C^2/2}$ is unchanged.
- **B2 (Summary bullet 1; §1.5 item 1).** Replace "A's Lemma RS is false as stated … [proved]" by the wording in §2.2:
  [proved] for the untapered amplitude with the parameters of §1.2 and any fixed $s_a=C\ge1$; [heuristic] for A's erf taper,
  i.e. for A's RS as literally stated (ledger 15). Optionally add the sketch of §2.2, which covers $C>\sqrt3/2$ and every $A_0$.
- **B3 (Corollary 5.3′, Step 3).** Replace "$\log L\le\log R+\log2+10^{-5}\le1.026\log R$" by "… $\le1.02574\log R$". Then
  $1.02574^{1/4}\le1.0064$ holds as written. Equivalently, keep 1.026 and replace 1.0064 by 1.00644; the leading constant is still
  $\le25.436$.
- **B4 (optional; A's Lemma 5.1).** Add: "$\mathcal T$ is closed (limits of curves in $S$ that end on $J(s_b)$ in bounded time), hence
  Borel." This is needed for the area integral.
- **B5 (cosmetic).**
  - In the (A11) table entry, replace "$\approx e^{-215}$" by "$\approx e^{-220}$".
  - In `code_B/constants.py`: check $T_0+T_1$ at the actual $v$ for (A11), use $(a+1.5)$ in (A12), and change the docstring
    "(A1)–(A10)" to "(A1)–(A13)".
  - Regenerate `code_B/local_check.txt` from the stored script, or store the code that printed its last 18 lines.

---

## 15. Overall verdict and recommendation

**Overall: VALID WITH FIXES (minor, fully specified).**

| result | verdict |
|---|---|
| Theorem RS′ | VALID |
| Corollary 5.3′ | VALID WITH FIXES (B3, rounding only) |
| Remark 6.1 | VALID WITH FIXES (B1, a constant; B2, the wording of the claim about A's RS) |
| Lemma C, G1–G5, Lemmas 3.1–3.3, Prop. A, Lemma P, Lemma 7.1 | VALID |
| A's Lemma 5.1 (F5) and Prop. 5.2 (F6), as used | VALID (optional remark B4) |

Given this audit, for an absolute $C$,
$$4R-4\log R-\log(1.5\cdot10^6)\ \le\ \Lambda(R)\ \le\ CR^{3/2}(\log R)^{1/4}\qquad(R\ge2),$$
with $\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for $R\ge5\cdot10^{11}$ and $\limsup\Lambda(R)/(R^{3/2}(\log R)^{1/4})\le4(6+\frac1\pi)$.
In particular the length tail is strictly heavier than the distance tail. **N064 remains open**: the order of $\Lambda(R)$ lies
somewhere between $R$ and $R^{3/2}(\log R)^{1/4}$.

**Recommendation.**
1. Apply B1–B3, and optionally B4 and B5. None of them changes a stated result.
2. **Before promotion to the paper**, the protocol still requires a **blind reconstruction** of:
   - Theorem RS′, in particular the circle cancellation (L3), the far-field bound (F4) and Lemma P;
   - A's Lemma 5.1 and Prop. 5.2.

   This audit found nothing that should block it. A's two results now have two independent hostile re-derivations, the first
   audit and §10 here, but still no blind reconstruction. A file `blind_reconstruction_B.md` appeared in the target folder while
   this audit was being written. It was not read and is not assessed here.
3. If promoted, the paper's upper side changes from $C_0R^{8/5}$ to $CR^{3/2}(\log R)^{1/4}$, and the paper can state that the length
   tail is not governed by $|z-a_z|$, with the novelty status "new as far as we can tell". The paper's published statements are
   unaffected by this audit.
4. B's tags are accurate apart from Summary bullet 1 (B2). Ledger items 14 and 15 already have the correct tags.
