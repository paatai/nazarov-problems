# N064 — Constructor B (second pass): the robust-spiral lemma with explicit constants, and $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$

Curated by Paata Ivanisvili

Scope: Lemma RS of `constructor_A.md` §5 and its consequence Corollary 5.3. Scratch code is in `code_B/` (outputs `*.txt`).
Tags: [proved] = complete proof here (or cited with exact hypotheses); [numerical] = evidence only;
[conditional on X]; [failed]; [heuristic] = not used anywhere.

**Summary.**
- A's Lemma RS is false as stated: with an absolute $s_a=C$, (ii') fails near the outer end once $L$ is large (Remark 6.1). [proved]
- A corrected version, Theorem RS' (§1.4), holds, with $s_a=2g=4\sqrt{\log L}$, no taper, and every constant explicit; it holds for every $L\ge L_0=10^{12}$. [proved]
- With Lemma 5.1 and Proposition 5.2 of constructor_A (with fixes F5, F6), it gives Corollary 5.3', $\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for $R\ge5\cdot10^{11}$, hence $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for all $R\ge2$. [proved; see the ledger for the audit status of the chain]

---

## 0. Openness re-check (2026-12-08) [proved = checked]

I re-checked for new work since 2026-12-06:
- the arXiv listings in math.PR and math.CV for gradient curves or basins of Gaussian entire functions, gravitational allocation, and the lengths of curves;
- the 71 works citing Nazarov–Sodin–Volberg (*Transportation to random zeroes by the gradient flow*), listed through the open bibliographic index;
- a general web search.

None of them bounds $\mathbb P\{\ell_z>R\}$ for the length $\ell_z$ of the gradient curve or determines the order of $\Lambda(R)$. The most recent citers (up to 2026-09) deal with other questions. **N064 is still open.** The lower side of the window comes from the paper; this file addresses the upper side, i.e. lower bounds for the probability.

---

## 1. Setting, corrected statement, results

### 1.1 Notation
- $f=\sum_{k\ge0}\xi_ke_k$, where $e_k(z)=z^k/\sqrt{k!}$ and the $\xi_k$ are i.i.d. standard complex Gaussians (density $\pi^{-1}e^{-|w|^2}$).
- $U_F=\log|F|-\frac12|z|^2$. Identify $\mathbb R^2=\mathbb C$ and write $\langle a,b\rangle=\operatorname{Re}(a\bar b)$.
- Then $\nabla U_F=\overline{F'/F}-z$. The flow of the paper is $\dot Z=X_f(Z)=Z-\overline{f'(Z)/f(Z)}=-\nabla U_f(Z)$ (`main.tex`, proof of Lemma `lem:meas`).
- For entire $F$ put
$$F^\flat(z)=F(z)e^{-|z|^2/2},\qquad F^\sharp(z)=(F'(z)-\bar zF(z))e^{-|z|^2/2},\qquad\text{so}\qquad
\overline{\nabla U_F}=F^\sharp/F^\flat,\quad U_F=\log|F^\flat| .$$
- Coherent states: $k_q(z)=e^{z\bar q-|q|^2/2}$. Then $|k_q^\flat(z)|=e^{-|z-q|^2/2}$, $k_q^\sharp=(\bar q-\bar z)k_q^\flat$, $|\langle k_q,k_{q'}\rangle_{\mathcal F}|=e^{-|q-q'|^2/2}$ and $\langle k_q,e_k\rangle_{\mathcal F}=e^{-|q|^2/2}\bar q^k/\sqrt{k!}$, where $\mathcal F$ is the Fock space with reproducing kernel $e^{z\bar w}$.
- One Stirling bound is used repeatedly. Let $r=|z|$, $u=\sqrt k-r$, and $\gamma(u)=1$ for $u\ge0$, $\gamma(u)=\frac12$ for $u<0$. Then:
$$|e_k(z)|e^{-r^2/2}\le e^{-\gamma(u)u^2},\qquad |e_k^\sharp(z)|=\frac{|k-r^2|}{r}\,|e_k(z)|e^{-r^2/2}.\tag{1.1}$$
  *Proof.* $e_k'-\bar ze_k=z^{k-1}(k-|z|^2)/\sqrt{k!}$ gives the identity.
  - For $k\ge1$, $\log k!\ge k\log k-k+\frac12\log(2\pi k)$ gives $\log(|e_k|e^{-r^2/2})\le-\frac k2\varphi(r^2/k)$ with $\varphi(t)=t-1-\log t$.
  - For $\tau=r/\sqrt k\le1$: $\varphi(\tau^2)-2(1-\tau)^2=-2\log\tau-(1-\tau)(3-\tau)=:\chi(\tau)$, with $\chi(1)=0$ and $\chi'(\tau)=-2(1-\tau)^2/\tau\le0$. Hence $\chi\ge0$ and the exponent is $\le-(\sqrt k-r)^2$.
  - For $\tau\ge1$: $\varphi(\tau^2)-(\tau-1)^2=2(\tau-1-\log\tau)\ge0$, so the exponent is $\le-\frac12(\sqrt k-r)^2$.
  - For $k=0$ the bound is $e^{-r^2/2}$, which is the case $u=-r$. $\square$ [proved]

### 1.2 Parameters (all absolute; $L>1$)
$$g=2\sqrt{\log L}\ (A_0=4),\quad b=\tfrac g{2\pi},\quad \rho_{\rm in}=L^{1/4},\quad \rho_{\rm out}=\sqrt{gL/\pi},\quad v=(gL)^{-1/2},\quad
\sigma_c=2g,\quad W=\tfrac12,\quad \eta=L^{-2},\quad a=3\sqrt{\log L}.$$

*The spiral.*
- $P(\theta)=b\theta e^{i\theta}$ for $\theta\in[\theta_{\rm in},\theta_{\rm out}]=[\rho_{\rm in}/b,\rho_{\rm out}/b]$, traversed inwards.
- Arclength from the outer end: $S(\theta)=\mathsf F(\theta_{\rm out})-\mathsf F(\theta)$ with $\mathsf F(u)=\frac b2(u\sqrt{1+u^2}+\operatorname{asinh}u)$ (so $\mathsf F'(u)=|P'(u)|=b\sqrt{1+u^2}$).
- $L_{\rm arm}=S(\theta_{\rm in})$, $p(s)=P(\theta(s))$ for $s\in[0,L_{\rm arm}]$, $t=p'$, $n=it$, and $\kappa$ is the signed curvature ($t'=\kappa n$).
- $\psi(s)=\int_0^s\operatorname{Im}(\bar pp')=\frac{b^2}3(\theta(s)^3-\theta_{\rm out}^3)$.

*The model function, and A's spiral function without taper.*
$$g_*=\int_0^{L_{\rm arm}}e^{-vs}e^{i\psi(s)}k_{p(s)}\,ds,\qquad c_k=\langle g_*,e_k\rangle_{\mathcal F}=\int_0^{L_{\rm arm}}e^{-vs}e^{i\psi}e^{-|p|^2/2}\frac{\bar p^k}{\sqrt{k!}}ds.$$

*The pinning event.*
- $D(\rho)=\frac{v\pi}g(\rho_{\rm out}^2-\rho^2)$, $\varepsilon_k=\eta e^{-D(\sqrt k)}$, $K_0=\lfloor(\rho_{\rm out}+a)^2\rfloor$.
- $$E=\{|\xi_k-c_k|\le\varepsilon_k,\ 0\le k\le K_0\}\cap E_{\rm tail},\qquad E_{\rm tail}=\{|\xi_k|\le1+\log k,\ k>K_0\}.\tag{1.2}$$

*The strip.*
- $s_a=\sigma_c=2g$ and $s_b=L_{\rm arm}-2g$.
- $Q=[s_a,s_b]\times[-W,W]$, $\Psi(s,y)=p(s)+yn(s)$, $S=\Psi(Q)$.

$E$ is a closed subset of the space of entire functions, since each $\xi_k=f^{(k)}(0)/\sqrt{k!}$ is a continuous functional. Hence $E$ is Borel.

### 1.3 Numerical conditions (Lemma C)
Put
- $\bar\kappa=(1+\theta_{\rm in}^{-2})/\rho_{\rm in}$ and $\bar\kappa'=b(1+4\theta_{\rm in}^{-2})/\rho_{\rm in}^3$;
- $\varepsilon_2=\bar\kappa^2\sigma_c^2/3+\bar\kappa/2$ and $\varepsilon_1=\frac{vg}{4\pi}\log\frac{\rho_{\rm out}}{\rho_{\rm in}}$;
- $g_1=g(1-\frac{g^2}{32\rho_{\rm in}^2})$ and $\bar\Phi=170\,g^2e^{0.36(g-1)-(g-1)^2/2}$;
- $\varepsilon_h=60\eta(\rho_{\rm out}+4.5)+\bar S_2$, where $\bar S_2=2(L+2a+3)(3L+2a+2)(a+1)^2e^{0.36(a-1.5)-(a-1.5)^2}$;
- $T_0=\int_{|\sigma|>\sigma_c}e^{v|\sigma|-\sigma^2/2}d\sigma$ and $T_1=\int_{|\sigma|>\sigma_c}|\sigma|e^{v|\sigma|-\sigma^2/2}d\sigma$.

The conditions are:

| | condition | value at $L_0=10^{12}$ |
|---|---|---|
| (A1) | $g\ge10$ | $g=10.513$ |
| (A2) | $\bar\kappa\le0.002$ | $1.000\cdot10^{-3}$ |
| (A3) | $\varepsilon_2\le0.01$ | $6.5\cdot10^{-4}$ |
| (A4) | $v\le0.01$ | $3.1\cdot10^{-7}$ |
| (A5) | $g\le0.3\rho_{\rm in}$ and $g^3\le16\rho_{\rm in}^2$ | $0.0105\rho_{\rm in}$; $1162\le1.6\cdot10^7$ |
| (A6) | $\theta_{\rm in}\ge10$ | $597.7$ |
| (A7) | $\varepsilon_1\le0.01$ | $1.9\cdot10^{-6}$ |
| (A8) | $1.28\bar\kappa'\le v/40$ | $2.1\cdot10^{-9}\le7.7\cdot10^{-9}$ |
| (A9) | $\bar\Phi\le v/20$ | $e^{-31.98}\le e^{-17.99}$ |
| (A10) | $\varepsilon_h\le v/20$ | $e^{-36.7}\le e^{-17.99}$ |
| (A11) | $T_0+T_1\le10^{-40}$ | $\approx e^{-215}$ |
| (A12) | $(a+1.5)/\rho_{\rm out}\le10^{-4}$ | $9.4\cdot10^{-6}$ |
| (A13) | $(\rho_{\rm out}+a)^2+1\le1.001\rho_{\rm out}^2$ | ratio $1+1.7\cdot10^{-5}$ |

**Lemma C.** (A1)–(A13) hold for every $L\ge L_0=10^{12}$. [proved]

*Proof.* Write $\ell=\log L\ge27.6$. At $L_0$ each condition is a finite arithmetic check; the values are in the table and in `code_B/constants.txt`. Each side is then monotone in $L$, as follows.
- (A1), (A4), (A6) and (A12): $g$ increases; $v$ decreases; $\theta_{\rm in}=2\pi L^{1/4}/g$ increases; $(a+1.5)/\rho_{\rm out}$ decreases.
- (A2), (A3) and (A5): they involve $\bar\kappa\le1.01L^{-1/4}$, $\bar\kappa g\asymp\sqrt\ell e^{-\ell/4}$, $g/\rho_{\rm in}=2\sqrt\ell e^{-\ell/4}$ and $g^3/\rho_{\rm in}^2=8\ell^{3/2}e^{-\ell/2}$, all decreasing for $\ell\ge4$.
- (A7): $\varepsilon_1=\frac{\sqrt g}{4\pi\sqrt L}(\frac\ell4+\frac12\log\frac g\pi)$ decreases for $\ell\ge4$.
- (A8): $51.2\bar\kappa'/v=\frac{51.2}{2\pi}g^{3/2}L^{-1/4}(1+4\theta_{\rm in}^{-2})$ and $g^{3/2}L^{-1/4}=2^{3/2}\ell^{3/4}e^{-\ell/4}$ decreases.
- (A9): with $L=e^{g^2/4}$, $\log(20\bar\Phi/v)=\log3400+2.5\log g+1.36g-0.86-\frac38g^2$, whose $g$-derivative $2.5/g+1.36-0.75g$ is negative for $g\ge3$.
- (A10): $20\varepsilon_h/v\le1200(\rho_{\rm out}+4.5)L^{-2}\sqrt{gL}+20\bar S_2\sqrt{gL}$. Here $\rho_{\rm out}\sqrt{gL}\,L^{-2}=g\pi^{-1/2}L^{-1}$, and $\bar S_2\sqrt{gL}\le\mathrm{poly}(\ell)L^{2.5}e^{-9\ell+11\sqrt\ell}$, since $(a-1.5)^2=9\ell-9\sqrt\ell+2.25$ and $0.36a=1.08\sqrt\ell$; both decrease.
- (A11): $T_0+T_1\le4\sigma_ce^{-(\sigma_c-v)^2/2+v^2/2}$ decreases.
- (A13): it is equivalent to $2a/\rho_{\rm out}+(a^2+1)/\rho_{\rm out}^2\le0.001$, which decreases.

`code_B/constants.py` also confirms every condition on a grid $L=10^{12},10^{12.1},\dots,10^{300}$. $\square$

### 1.4 Main results

**Theorem RS' (robust spiral, corrected Lemma RS).** Let $L\ge10^{12}$, with the parameters of §1.2. For every $f\in E$:
1. $p|_{[s_a,s_b]}$ is $C^\infty$ with unit speed. $|\kappa|\le\kappa_0:=\bar\kappa\le0.002$, so $W=\frac12\le\frac1{2\kappa_0}$. $\Psi$ is injective on $Q$, $s_b-s_a\ge1$, and $S\subset D(0,\rho_{\rm out}+\frac12)$.
2. $f$ has no zero on $S$.
3. $0.9\,v\le\langle-\nabla U_f(\Psi(s,y)),t(s)\rangle\le1.1\,v$ for all $(s,y)\in Q$. Hence (ii') holds.
4. $\langle-\nabla U_f(\Psi(s,\pm W)),\pm n(s)\rangle\ge0.99$ for all $s\in[s_a,s_b]$. Hence (i') holds.

So every $f\in E$ satisfies all hypotheses of Lemma 5.1 of constructor_A, including fix F5, with the same $p,W,v,s_a,s_b$. [proved, §6]

**Corollary 5.3'.** $\Lambda(R):=-\log\mathbb P\{\ell_z>R\}$ satisfies $\Lambda(R)\le26\,R^{3/2}(\log R)^{1/4}$ for $R\ge R_0=5\cdot10^{11}$, and
$\limsup_{R\to\infty}\Lambda(R)/(R^{3/2}(\log R)^{1/4})\le4(6+\frac1\pi)\approx25.27$. Hence there is an absolute $C$ with
$\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for all $R\ge2$. With Corollary `cor:window` of the paper:
$$4R-4\log R-\log(1.5\cdot10^6)\ \le\ \Lambda(R)\ \le\ CR^{3/2}(\log R)^{1/4}\qquad(R\ge2).$$
[proved, §7; the chain uses A's Lemma 5.1 and Prop. 5.2, see the ledger]

Consequence: the upper side of the window improves from $R^{8/5}$ to $R^{3/2}(\log R)^{1/4}$. So $\mathbb P\{\ell_z>R\}$ is **much larger** than the NSV distance tail $\mathbb P\{|z-a_z|>R\}=e^{-\Theta(R^{8/5})}$ (`eq:nsv-distance`), in the sense of the exponent. The upper side is thus not governed by $|z-a_z|$: long winding gradient curves are cheaper than long displacements.

### 1.5 Differences from A's Lemma RS (and why)
1. **$s_a=C$ is impossible.** With an absolute $s_a=C$ the statement is false (Remark 6.1). Near the outer end, the truncation of the arm (or any fixed taper) produces a tangential error $\asymp e^{-C^2/2}$ in $\partial_s\log|g_*^\flat|$. This error does not decay with $L$, while $v\to0$. We take $s_a=2g=4\sqrt{\log L}$ and $s_b=L_{\rm arm}-2g$, which costs $O(\sqrt{\log L})$ of length and nothing in the exponent. [proved]
2. **No taper.** The ends are harmless once $s_a\ge\sigma_c$. Our amplitude is exactly $e^{-vs}$. [design choice]
3. **Arm length.** $L_{\rm arm}\in[L-\pi\sqrt L/g,\,L]$ (G1). A's text uses $L$.
4. **The constants of RS.** $\eta=L^{-2}$, $a=3\sqrt{\log L}$, $A_0=4$; any $A_0>1$ works (Remark 6.3).
5. **The strip.** It is centred on $p$ itself; A's "around the crest line" is not needed. The crest is at normal offset $O(\bar\kappa)$ (Prop. A(4)).
6. **Content (a) of A's sketch.** A claims that the tangential curvature error has $s$-derivative $O(\kappa|\kappa'|)$. What we prove (and what is true off the crest) is $O(|\kappa'|)$, which still suffices: $\bar\kappa'\asymp gL^{-3/4}\ll v=(gL)^{-1/2}$ (§8: numerically $\approx0.04|\kappa'|$ at $|y|=\frac12$, and $O(\kappa|\kappa'|)$ only at $y=0$).

---

## 2. Spiral geometry

Throughout, (A1)–(A13) hold. Write $\rho(s)=|p(s)|=b\theta(s)$.

**G1 (arclength and amplitude) [proved].**
(a) For $\rho_{\rm in}\le\rho\le\rho_{\rm out}$, let $s(\rho)$ be the arclength from the outer end. Then
$$\tfrac\pi g(\rho_{\rm out}^2-\rho^2)\le s(\rho)\le\tfrac\pi g(\rho_{\rm out}^2-\rho^2)+\tfrac b2\log\tfrac{\rho_{\rm out}}\rho .$$
In particular $L-\pi\sqrt L/g\le L_{\rm arm}\le L$.

(b) For all $s,s_0\in[0,L_{\rm arm}]$,
$$e^{v(s_0-s)}\le e^{\varepsilon_1}\exp\Big(\tfrac{2\sqrt\pi}g|p(s)-p(s_0)|\Big).$$

*Proof.*
(a) $s(\rho)=\int_{\rho/b}^{\theta_{\rm out}}b\sqrt{1+u^2}\,du$ and $bu\le b\sqrt{1+u^2}\le bu+\frac b{2u}$. Also $\int bu\,du=\frac1{2b}(\rho_{\rm out}^2-\rho^2)=\frac\pi g(\rho_{\rm out}^2-\rho^2)$. With $\pi\rho_{\rm out}^2/g=L$ and $\pi\rho_{\rm in}^2/g=\pi\sqrt L/g$ this gives the bounds on $L_{\rm arm}$; for the upper one, $\frac b2\log\frac{\rho_{\rm out}}{\rho_{\rm in}}\le\pi\sqrt L/g$.

(b) Let $\rho=\rho(s)$ and $\rho_0=\rho(s_0)$.
- If $s\le s_0$, the two-sided integrand bound in the proof of (a), integrated over $[\theta_0,\theta]$, gives $s_0-s\le\frac\pi g(\rho^2-\rho_0^2)+\frac b2\log\frac{\rho_{\rm out}}{\rho_{\rm in}}$.
- If $s>s_0$, the same bound gives $s-s_0\ge\frac\pi g(\rho_0^2-\rho^2)$.

In both cases $v(s_0-s)\le\frac{v\pi}g(\rho^2-\rho_0^2)+\varepsilon_1$. Moreover $\frac{v\pi}g(\rho+\rho_0)(\rho-\rho_0)\le\frac{v\pi}g\,2\rho_{\rm out}(\rho-\rho_0)_+=\frac{2\sqrt\pi}g(\rho-\rho_0)_+$ and $(\rho-\rho_0)_+\le|p(s)-p(s_0)|$. $\square$

**G2 (curvature) [proved].** The unsigned curvature and its arclength derivative are
$$|\kappa|=\frac{\theta^2+2}{b(\theta^2+1)^{3/2}}\qquad\text{and}\qquad\Big|\frac{d\kappa}{ds}\Big|=\frac{\theta(\theta^2+4)}{b^2(\theta^2+1)^3}.$$
Both decrease in $\theta$ (for $\theta\ge2$), and
$$|\kappa|\le\frac{1+\theta^{-2}}\rho\le\bar\kappa\qquad\text{and}\qquad\Big|\frac{d\kappa}{ds}\Big|\le\frac{b(1+4\theta^{-2})}{\rho^3}\le\bar\kappa'$$
on $[0,L_{\rm arm}]$. The sign of $\kappa$ is constant.

*Proof.*
- The formula for $|\kappa|$ is the standard one for $r=b\theta$.
- $\frac{d|\kappa|}{d\theta}=-\theta(\theta^2+4)/(b(\theta^2+1)^{5/2})$ and $\frac{ds}{d\theta}=-b\sqrt{1+\theta^2}$, which give the derivative formula.
- First bound: with $x=\theta^2$ it reads $(x+2)x^{3/2}\le(x+1)^{5/2}$. After squaring, this follows from $(x+1)^5-(x+2)^2x^3=x^4+6x^3+10x^2+5x+1>0$.
- Second bound: $\theta(\theta^2+4)/(\theta^2+1)^3\le(\theta^2+4)/\theta^5$.
- Monotonicity of the second quantity: $\frac d{d\theta}\log=\frac1\theta+\frac{2\theta}{\theta^2+4}-\frac{6\theta}{\theta^2+1}<0$ for $\theta\ge2$.

The maxima are at $\theta_{\rm in}$. $\square$

**G3 (separation of distant parameters) [proved].** If $s,s'\in[0,L_{\rm arm}]$ and $|s-s'|\ge\sigma_c$, then $|p(s)-p(s')|\ge g_1$.

*Proof.* Let $\theta'>\theta$ be the angles and $\Delta=\theta'-\theta$. Then $|P(\theta')-P(\theta)|^2=b^2(\Delta^2+4\theta\theta'\sin^2\frac\Delta2)$.
- If $\Delta\ge2\pi$, the chord is $\ge b\Delta\ge g$.
- If $\Delta\le\pi$:
  - $\sigma_c\le|s-s'|\le\Delta\,b\sqrt{1+\theta'^2}\le1.005\,\Delta\rho'$ by (A6), so $\Delta\rho'\ge1.99g$.
  - $\rho=\rho'-b\Delta\ge\rho'-\frac g2\ge0.85\rho'$ by (A5).
  - $\sin\frac\Delta2\ge\frac\Delta\pi$.
  - Hence the chord is $\ge\frac2\pi\sqrt{\rho\rho'}\,\Delta\ge\frac2\pi\sqrt{0.85}\cdot1.99g\ge1.16g$.
- If $\pi\le\Delta<2\pi$, write $\Delta=2\pi-\epsilon$ with $\epsilon\in(0,\pi]$. Using $\sin\frac\epsilon2\ge\frac\epsilon\pi$, the squared chord is $\ge b^2(2\pi-\epsilon)^2+\frac{4\rho\rho'}{\pi^2}\epsilon^2$. Minimizing this quadratic in $\epsilon$ gives
$$\text{chord}^2\ \ge\ \frac{(2\pi b)^2}{1+\pi^2b^2/(4\rho\rho')}=\frac{g^2}{1+g^2/(16\rho\rho')}.$$
  Since $(1+x)^{-1/2}\ge1-\frac x2$, the chord is $\ge g(1-\frac{g^2}{32\rho_{\rm in}^2})=g_1$. $\square$

**G4 (counting) [proved].** For $z\in\mathbb C$ and $R>0$, $\mu_z(R):=m_1\{s\in[0,L_{\rm arm}]:|p(s)-z|\le R\}\le30R(\frac Rg+1)$.

*Proof.*
- *Case $|z|\ge2R$.*
  - Points of the set have radius in $[|z|-R,|z|+R]$ and argument within $\alpha=\arcsin(R/|z|)\le\frac{\pi R}{2|z|}\le\frac\pi6$ of $\arg z$ (mod $2\pi$).
  - So $\theta$ lies in windows of width $2\alpha$ centred at $\arg z+2\pi j$. At most $\frac{2R+2b\alpha}{2\pi b}+1\le\frac{2R}g+1.17$ of them meet $\{\theta:|b\theta-|z||\le R\}$.
  - On each window $ds=b\sqrt{1+\theta^2}\,d\theta\le1.005(|z|+R)\,d\theta$. So each window contributes $\le2\alpha\cdot1.005\cdot1.5|z|\le4.74R$.
  - Total: $\le4.74R(\frac{2R}g+1.17)\le9.5R(\frac Rg+1)$.
- *Case $|z|<2R$.* The set lies in $D(0,3R)$. By G1(a) the arclength of the arm inside $D(0,3R)$ is $\le\frac\pi g9R^2+\frac b2\log\frac{3R}{\rho_{\rm in}}$ (or $0$ if $3R<\rho_{\rm in}$). Since $\frac b2\log x\le\frac g{4\pi}x$ and $\frac g{4\pi}\cdot\frac{3R}{\rho_{\rm in}}\le R$ by (A5), this is $\le28.3R^2/g+R\le30R(\frac Rg+1)$. $\square$

**G5 (the strip) [proved].** $\Psi$ is injective on $Q$. Moreover $\rho_{\rm in}-\frac12\le|z|\le\rho_{\rm out}+\frac12$ on $S$, and $s_b-s_a=L_{\rm arm}-4g\ge1$.

*Proof.*
- If $|s_1-s_2|\ge\sigma_c$, then $|p(s_1)-p(s_2)|\ge g_1>1\ge|y_1|+|y_2|$ by G3.
- Otherwise let $0<\sigma=s_2-s_1<\sigma_c$ and $\alpha(u)=\int_0^u\kappa(s_1+w)dw$, so $t(s_1+u)=t(s_1)e^{i\alpha(u)}$ and $|\alpha(u)|\le\bar\kappa|u|$. Then
$$\langle\Psi(s_2,y_2)-\Psi(s_1,y_1),t(s_1)\rangle=\int_0^\sigma\cos\alpha-y_2\sin\alpha(\sigma)\ \ge\ \sigma\big(1-\tfrac{\bar\kappa^2\sigma^2}6-\tfrac{\bar\kappa}2\big)\ge0.99\sigma>0$$
  by (A3), using $\langle n(s_1),t(s_1)\rangle=0$.

The radial bounds hold because $|y|\le\frac12$. The length bound follows from G1(a). $\square$

---

## 3. The model integral near a point of the strip

Fix $s_0\in[s_a,s_b]$ and $|y|\le\frac12$, and put
- $z=\Psi(s_0,y)$, $t_0=t(s_0)$, $\kappa_0=\kappa(s_0)$;
- $\alpha(u)=\int_0^u\kappa(s_0+w)\,dw$, so that $t(s_0+u)=t_0e^{i\alpha(u)}$;
- $\mathcal E(s;z)=z\bar p(s)-\frac12|p(s)|^2+i\psi(s)-\frac12|z|^2$, so that $\operatorname{Re}\mathcal E(s;z)=-\frac12|z-p(s)|^2$;
- $H(\sigma)=\mathcal E(s_0+\sigma;z)-\mathcal E(s_0;z)$, for $\sigma\in I:=[-s_0,L_{\rm arm}-s_0]$.

Then
$$g_*^\flat(z)=e^{-vs_0}e^{\mathcal E(s_0;z)}J(s_0,y),\qquad J(s_0,y)=\int_I e^{-v\sigma}e^{H(\sigma)}d\sigma,\qquad
U_*(\Psi(s_0,y))=-vs_0-\tfrac{y^2}2+\log|J|,\tag{3.1}$$
where $U_*=U_{g_*}$ and $|e^{\mathcal E(s_0;z)}|=e^{-y^2/2}$. From $\partial_{s_0}\Psi=(1-\kappa_0y)t_0$ (because $n'=-\kappa t$) and $\partial_y\Psi=n_0$:
$$\langle\nabla U,t_0\rangle=(1-\kappa_0y)^{-1}\partial_{s_0}(U\circ\Psi),\qquad\langle\nabla U,n_0\rangle=\partial_y(U\circ\Psi).\tag{3.2}$$

**Lemma 3.1 (identities) [proved].** Let $H_0(\sigma)=iy\sigma-\frac{\sigma^2}2$ (the straight-line case $\alpha\equiv0$). For $\sigma\in I$:
1. $\partial_s\mathcal E(s;z)=(z-p(s))\overline{t(s)}$, and
$$H(\sigma)=\int_0^\sigma\Big[iye^{-i\alpha(\tau)}-\int_0^\tau e^{i(\alpha(u)-\alpha(\tau))}du\Big]d\tau .$$
2. $\partial_yH(\sigma)=i\int_0^\sigma e^{-i\alpha(\tau)}d\tau$.
3. The total derivative in $s_0$, with $z=\Psi(s_0,y)$ moving and $\sigma$ fixed, is
$$\partial_{s_0}H(\sigma)=iy\big(e^{-i\alpha(\sigma)}-1\big)-\int_0^\sigma e^{i(\alpha(u)-\alpha(\sigma))}du+(1-\kappa_0y)\int_0^\sigma e^{-i\alpha(u)}du .$$

*Proof.*
1. $\partial_s(z\bar p-\frac12|p|^2+i\psi)=z\bar p'-\operatorname{Re}(\bar pp')+i\operatorname{Im}(\bar pp')=(z-p)\bar p'$. Insert $z-p(s_0+\tau)=iyt_0-t_0\int_0^\tau e^{i\alpha}$.
2. $H=z(\bar p(s_0+\sigma)-\bar p(s_0))-\frac12(|p(s_0+\sigma)|^2-|p(s_0)|^2)+i(\psi(s_0+\sigma)-\psi(s_0))$, in which $|z|^2$ cancels. So $\partial_yH=it_0(\bar p(s_0+\sigma)-\bar p(s_0))$.
3. Differentiating the same expression gives $\partial_{s_0}H=(1-\kappa_0y)t_0(\bar p(s_0+\sigma)-\bar p(s_0))+(z-p(s_0+\sigma))\bar t(s_0+\sigma)-(z-p(s_0))\bar t_0$, where $(z-p(s_0))\bar t_0=iy$. Insert $t(s_0+u)=t_0e^{i\alpha(u)}$. $\square$

**Lemma 3.2 (local bounds) [proved].** For $|\sigma|\le\sigma_c$ (and $\sigma\in I$):
$$\begin{aligned}
&\text{(L1)}\quad \operatorname{Re}H(\sigma)\le-(1-\varepsilon_2)\tfrac{\sigma^2}2;&&
\text{(L2)}\quad |H(\sigma)-H_0(\sigma)|\le\bar\kappa\big(|y|\tfrac{\sigma^2}2+\tfrac{|\sigma|^3}6\big);\\
&\text{(L3)}\quad |\partial_{s_0}H(\sigma)|\le\bar\kappa'\big(|y|\tfrac{\sigma^2}2+0.51|\sigma|^3\big);&&
\text{(L4)}\quad |\partial_yH(\sigma)-i\sigma|\le\bar\kappa\tfrac{\sigma^2}2 .
\end{aligned}$$

*Proof.* Take $\sigma\ge0$; for $\sigma<0$ reverse the orientation of all integrals, which gives the same bounds with $|\sigma|$. We use $|\alpha(u)|\le\bar\kappa|u|$, $|\alpha(u)-\alpha(\tau)|\le\bar\kappa|u-\tau|$ and $|e^{ix}-1|\le|x|$.

*(L1).* $\operatorname{Re}H=\int_0^\sigma[y\sin\alpha(\tau)-\int_0^\tau\cos(\alpha(u)-\alpha(\tau))du]d\tau\le\int_0^\sigma[|y|\bar\kappa\tau-\tau+\bar\kappa^2\tau^3/6]d\tau$. This equals $-\frac{\sigma^2}2(1-|y|\bar\kappa-\bar\kappa^2\sigma^2/12)$, and the bracket is $\ge1-\varepsilon_2$.

*(L2).* $|H-H_0|\le\int_0^\sigma[|y|\,|e^{-i\alpha(\tau)}-1|+\int_0^\tau|e^{i(\alpha(u)-\alpha(\tau))}-1|du]d\tau\le\int_0^\sigma(|y|\bar\kappa\tau+\bar\kappa\tau^2/2)d\tau$.

*(L3) — circle cancellation.* Let $C(\sigma)$ be the right side of Lemma 3.1(3) with $\alpha(u)$ replaced by $\kappa_0u$. Both integrals there equal $(1-e^{-i\kappa_0\sigma})/(i\kappa_0)$, so
$$C(\sigma)=iy(e^{-i\kappa_0\sigma}-1)-\kappa_0y\frac{1-e^{-i\kappa_0\sigma}}{i\kappa_0}=0 .$$
This is rotation invariance for a circle; for $\kappa_0=0$ it is trivial. Put $\beta(u)=\alpha(u)-\kappa_0u$. G2 gives $|\kappa(s_0+w)-\kappa_0|\le\bar\kappa'|w|$, so $|\beta(u)|\le\bar\kappa'u^2/2$ and $|\beta(u)-\beta(\sigma)|\le\bar\kappa'(\sigma^2-u^2)/2$ for $0\le u\le\sigma$. Subtracting $C(\sigma)=0$ term by term:
$$|\partial_{s_0}H|\le|y|\tfrac{\bar\kappa'\sigma^2}2+\int_0^\sigma\tfrac{\bar\kappa'(\sigma^2-u^2)}2du+(1+\tfrac{\bar\kappa}2)\int_0^\sigma\tfrac{\bar\kappa'u^2}2du
=\bar\kappa'\Big(|y|\tfrac{\sigma^2}2+\tfrac{\sigma^3}3+1.001\tfrac{\sigma^3}6\Big).$$
Finally $\frac13+\frac{1.001}6<0.51$.

*(L4).* $|\partial_yH-i\sigma|\le\int_0^\sigma|e^{-i\alpha}-1|\le\bar\kappa\sigma^2/2$. $\square$

**Lemma 3.3 (far field) [proved].** Let $\mathrm{Far}=\{s\in[0,L_{\rm arm}]:|s-s_0|\ge\sigma_c\}$ and $d(s)=|z-p(s)|$. For $s\in\mathrm{Far}$:
1. (F1) $d(s)\ge d_0:=g_1-\frac12\ge g-1$.
2. (F2) $|e^{-v(s-s_0)}e^{H(s-s_0)}|\le F_0(d(s))$, where $F_0(d):=e^{\varepsilon_1+\frac{2\sqrt\pi}g(d+\frac12)+\frac18-\frac{d^2}2}$.
3. (F3) $|\partial_{s_0}H(s-s_0)|\le2.01(d(s)+\frac12)$ and $|\partial_yH(s-s_0)|\le d(s)+\frac12$.
4. (F4) The quantity
$$\Phi:=\int_{\mathrm{Far}}F_0(d(s))\cdot2.01(d(s)+1)\,ds+2\sup_{d\ge d_0}F_0(d)$$
satisfies $\Phi\le\bar\Phi$.

*Proof.*
- (F1): G3 and $|z-p(s_0)|=|y|\le\frac12$. Also $g-g_1=g^3/(32\rho_{\rm in}^2)\le\frac12$ by (A5).
- (F2): $|e^{H(s-s_0)}|=e^{-d^2/2+y^2/2}$, then G1(b) with $|p(s)-p(s_0)|\le d+\frac12$.
- (F3): from the three-term expression in the proof of Lemma 3.1(3), using $|1-\kappa_0y|\le1.001$, together with $\partial_yH=it_0(\bar p(s)-\bar p(s_0))$.
- (F4):
  - By (A1), $\frac{2\sqrt\pi}g\le0.3545$, so $F_0(d)\le e^{0.01+0.1773+0.125}e^{0.3545d-d^2/2}\le1.367e^{q(d)}$ with $q(d)=0.36d-\frac{d^2}2$. Hence the integrand is $\le\mathsf G(d):=2.75(d+1)e^{q(d)}$, since $1.367\cdot2.01\le2.75$.
  - $\mathsf G$ decreases on $[1.5,\infty)$. Put $\mu(R)=m_1\{s\in\mathrm{Far}:d(s)\le R\}$; then $\mu=0$ on $[0,d_0)$ and $\mu(R)\le M(R):=30R(R/g+1)$ by G4.
  - Two integrations by parts in the Stieltjes integral give $\int_{\mathrm{Far}}\mathsf G(d)\,ds\le\mathsf G(d_0)M(d_0)+\int_{d_0}^\infty\mathsf G(R)M'(R)dR$.
  - Since $d_0\le g$, $M(d_0)\le60d_0$.
  - Write $R=d_0+w$. Then $q(R)-q(d_0)\le-\lambda w$ with $\lambda=d_0-0.36\ge8$, and $M'(R)=30(2R/g+1)\le90(1+w)$. So $\int_{d_0}^\infty\mathsf G M'\le90\,\mathsf G(d_0)\int_0^\infty(1+w)^2e^{-\lambda w}dw\le90\cdot0.161\,\mathsf G(d_0)$.
  - Hence $\int_{\mathrm{Far}}\mathsf G\le\mathsf G(d_0)(60d_0+14.5)\le165(d_0+1)^2e^{q(d_0)}$. Adding $2\sup F_0\le2.74e^{q(d_0)}$ gives $\Phi\le170(d_0+1)^2e^{q(d_0)}$.
  - $(d+1)^2e^{q(d)}$ decreases for $d\ge2$, and $d_0\ge g-1$. This gives $\bar\Phi$. $\square$

---

## 4. Proposition A: uniform asymptotics of $g_*$ and $\nabla U_*$ on the strip

Let $J_0(y)=\int_{\mathbb R}e^{-v\sigma}e^{H_0(\sigma)}d\sigma=\sqrt{2\pi}\,e^{(iy-v)^2/2}$. Then $|J_0|=\sqrt{2\pi}e^{(v^2-y^2)/2}\ge\sqrt{2\pi}e^{-1/8}=2.2121$ and $\partial_yJ_0=(-y-iv)J_0$. Define
$$C_1'=\int_{\mathbb R}e^{0.01|\sigma|-0.495\sigma^2}\Big(\tfrac{\sigma^2}4+\tfrac{|\sigma|^3}6\Big)d\sigma=1.3397,\quad
C_2'=\int_{\mathbb R}e^{0.01|\sigma|-0.495\sigma^2}\Big(\tfrac{\sigma^2}4+0.51|\sigma|^3\Big)d\sigma=2.7676,$$
$$C_3'=\int_{\mathbb R}e^{0.01|\sigma|-0.495\sigma^2}\Big(\tfrac{\sigma^2}2+\tfrac{|\sigma|^3}4+\tfrac{\sigma^4}6\Big)d\sigma=3.6458 .$$
These are one-dimensional integrals of explicit elementary functions (`code_B/constants.txt`). In the proofs we use $C_1'\le1.4$, $C_2'\le2.8$, $C_3'\le3.7$.

**Proposition A [proved].** For $s_0\in[s_a,s_b]$ and $|y|\le\frac12$:
1. $|J-J_0|\le1.4\bar\kappa+T_0+\Phi\le0.0034$. Hence $|J|\ge2.20$ and $|g_*^\flat(\Psi(s_0,y))|\ge1.94\,e^{-vs_0}$.
2. $|\partial_{s_0}J|\le2.8\bar\kappa'+\Phi$. Hence $|\partial_{s_0}\log|J||\le v/20$.
3. $|\partial_yJ-\partial_yJ_0|\le3.7\bar\kappa+T_1+\Phi$.
4. Consequently:
   - $0.949v\le\langle-\nabla U_*,t_0\rangle\le1.052v$;
   - $\partial_yU_*=-2y+e_y$ with $|e_y|\le0.0044$;
   - $\langle-\nabla U_*(\Psi(s_0,\pm\frac12)),\pm n_0\rangle\ge0.995$;
   - $|\nabla U_*|\le1.02$ on $S$.

*Proof.* Since $s_0\in[\sigma_c,L_{\rm arm}-\sigma_c]$, we have $[-\sigma_c,\sigma_c]\subset I$, and $I\setminus[-\sigma_c,\sigma_c]$ corresponds to Far.

*(1)*
- Split $J-J_0$ into three parts: the near window $\int_{|\sigma|\le\sigma_c}e^{-v\sigma}(e^H-e^{H_0})$, the Gaussian tail $-\int_{|\sigma|>\sigma_c}e^{-v\sigma}e^{H_0}$, and the far integral $\int_{\mathrm{Far}}$.
- Near window: $|e^A-e^B|\le|A-B|\max(e^{\operatorname{Re}A},e^{\operatorname{Re}B})$, which follows from the mean value theorem on the segment, where $\operatorname{Re}$ is affine. With (L1), (L2) and (A3), (A4), this part is $\le\bar\kappa C_1'$.
- Tail: $\le T_0$.
- Far integral: $\le\Phi$ by (F2), since $1\le2.01(d+1)$.
- Numerically: $1.4\bar\kappa\le0.0028$, $T_0\le10^{-40}$, and $\Phi\le\bar\Phi\le v/20\le5\cdot10^{-4}$.
- Then $|g_*^\flat|=e^{-vs_0}e^{-y^2/2}|J|\ge e^{-vs_0}e^{-1/8}\cdot2.20$, by (3.1).

*(2)*
- $H(\sigma;s_0,y)$ is $C^1$ jointly. By Leibniz' rule with the moving limits of $I$,
$$\partial_{s_0}J=e^{vs_0}e^{H(-s_0)}-e^{-v(L_{\rm arm}-s_0)}e^{H(L_{\rm arm}-s_0)}+\int_Ie^{-v\sigma}e^{H}\partial_{s_0}H\,d\sigma .$$
- Boundary terms: $s=0$ and $s=L_{\rm arm}$ lie in Far, so these terms are $\le2\sup_{d\ge d_0}F_0$.
- Near window: $\le\bar\kappa'C_2'$ by (L1), (L3).
- Far part: $\le\int_{\mathrm{Far}}F_0\cdot2.01(d+\frac12)$ by (F3).
- Total: $\le2.8\bar\kappa'+\Phi$.
- Then $|\partial_{s_0}\log|J||=|\operatorname{Re}(\partial_{s_0}J/J)|\le(2.8\bar\kappa'+\bar\Phi)/2.2\le1.273\bar\kappa'+0.455\bar\Phi$, which is $\le v/40+v/43$ by (A8), (A9).

*(3)*
- $\partial_yJ=\int_Ie^{-v\sigma}e^H\partial_yH$, since the limits do not depend on $y$, and $\partial_yJ_0=\int_{\mathbb R}e^{-v\sigma}e^{H_0}i\sigma$.
- On the near window, write $e^H\partial_yH-e^{H_0}i\sigma=e^H(\partial_yH-i\sigma)+i\sigma(e^H-e^{H_0})$. By (L1), (L2), (L4) this part is $\le\bar\kappa C_3'$.
- Tail: $\le T_1$. Far part: $\le\Phi$ by (F3).

*(4)*
- By (3.1)–(3.2), $\langle-\nabla U_*,t_0\rangle=(1-\kappa_0y)^{-1}(v-\partial_{s_0}\log|J|)\in[\frac{0.95v}{1.001},\frac{1.05v}{0.999}]$.
- Next, $\partial_yU_*=-y+\operatorname{Re}(\partial_yJ/J)$ with $\operatorname{Re}(\partial_yJ_0/J_0)=-y$, and
$$\Big|\frac{\partial_yJ}J-\frac{\partial_yJ_0}{J_0}\Big|\le\frac{|\partial_yJ-\partial_yJ_0|}{|J|}+\Big|\frac{\partial_yJ_0}{J_0}\Big|\frac{|J-J_0|}{|J|}
\le\frac{3.7\bar\kappa+0.5001\cdot1.4\bar\kappa+1.51\bar\Phi+2\cdot10^{-40}}{2.2}\le0.0044 .$$
- At $y=\pm\frac12$: $\langle-\nabla U_*,\pm n_0\rangle=\mp\partial_yU_*=1\mp e_y\ge0.995$.
- Finally $|\nabla U_*|\le|\langle\nabla U_*,t_0\rangle|+|\partial_yU_*|\le0.011+1.0044$. $\square$

*Remark 4.1 (what (2) says).* A truncated or tapered straight line has $\partial_{s_0}\log|J|\equiv0$ away from its ends. A circle has it $\equiv0$ by rotation invariance. For the spiral, Lemma 3.2 (L3) shows that only the **variation** of the curvature, $|\kappa'|\le\bar\kappa'\asymp gL^{-3/4}$, enters. Therefore the drift along the arm is exactly $v$ up to a relative error $O(g^{3/2}L^{-1/4})$; it does not suffer the $O(\kappa)=O(L^{-1/4})$ absolute error, which would be fatal because $\kappa\gg v$. This cancellation is the heart of RS. Numerically, $\partial_{s_0}\log|J|\approx\pm0.04|\kappa'|$ at $y=\pm\frac12$ for radii 10–320 (§8).

---

## 5. Lemma P: the pinned remainder

For $f\in E$ put $h=f-g_*=\sum_k\delta_ke_k$ with $\delta_k=\xi_k-c_k$. This series converges absolutely and locally uniformly, together with its derivatives:
- $\sum|c_k||e_k(z)|\le\|g_*\|_{\mathcal F}(\sum|e_k(z)|^2)^{1/2}$, and $\|g_*\|_{\mathcal F}<\infty$ by Lemma 7.1;
- on $E_{\rm tail}$, $|\xi_k|\le1+\log k$.

Thus $h^\flat=\sum\delta_ke_k^\flat$ and $h^\sharp=\sum\delta_ke_k^\sharp$. Also $|c_k|\le L_{\rm arm}\sup_{\rho\ge0}\rho^ke^{-\rho^2/2}/\sqrt{k!}\le L$, because $k!\ge k^ke^{-k}$.

**Lemma P [proved].** For $f\in E$ and $z=\Psi(s_0,y)\in S$, with $r=|z|$:
$$|h^\flat(z)|+|h^\sharp(z)|\ \le\ e^{-D(r)}\big(60\eta(r+4)+\bar S_2\big)\ \le\ 1.22\,e^{-vs_0}\,\varepsilon_h .$$

*Proof.* By (1.1) and $r\ge1$, with $u_k=\sqrt k-r$,
$$|e_k^\flat(z)|+|e_k^\sharp(z)|\le\big(1+\tfrac{|k-r^2|}r\big)e^{-\gamma(u_k)u_k^2}\le(1+|u_k|)^2e^{-\gamma(u_k)u_k^2},$$
since $|k-r^2|/r=|u_k|(2+u_k/r)\le2|u_k|+u_k^2$.

*Terms $k\le K_0$.*
- $|\delta_k|\le\varepsilon_k=\eta e^{-D(r)}e^{D(r)-D(\sqrt k)}$, and $D(r)-D(\sqrt k)=\frac{v\pi}g(k-r^2)\le\frac{v\pi}g(\sqrt k+r)(u_k)_+$.
- Here $\sqrt k+r\le2\rho_{\rm out}+a+1.5$, and $\frac{v\pi}g(2\rho_{\rm out}+a+1.5)=\frac{2\sqrt\pi}g(1+\frac{a+1.5}{2\rho_{\rm out}})\le0.36$ by (A1), (A12). So the term is $\le\eta e^{-D(r)}F(u_k)$, with $F(u)=(1+|u|)^2e^{0.36u_+-\gamma(u)u^2}\le G(|u|)$ and $G(x)=(1+x)^2e^{0.36x-x^2/2}$.
- Group the $k$ by $m=\lfloor\sqrt k\rfloor$ ($2m+1$ values each, with $u_k\in[w,w+1)$ for $w=m-r$, and $2m+1\le2r+1+2|w|$). Then
$$\sum_{k\le K_0}\le\eta e^{-D(r)}\Big[(2r+1)\sup_{\phi}\sum_{w\in\mathbb Z-\phi}\tilde F(w)+2\sup_\phi\sum_{w\in\mathbb Z-\phi}|w|\tilde F(w)\Big],\qquad\tilde F(w)=\sup_{[w,w+1]}F .$$
- Crude lattice bounds. $G$ increases on $[0,1.25]$ and decreases afterwards, with $\max G=3.635$. At most 4 lattice points have $|w|<2$. On each side, at most one point lies in $[n,n+1)$ for each $n\ge2$, where $\tilde F\le\sup_{x\ge n-1}G(x)$. Using $G(1)=3.478$, $\sum_{m\ge1}G(m)=6.539$ and $\sum_{m\ge1}(m+1)G(m)=16.74$:
$$\sum\tilde F\le4(3.635)+2(3.635+6.539-3.478)\le28,$$
$$\sum|w|\tilde F\le8(3.635)+2\big(3\cdot3.635+16.74-2G(1)+6.539-G(1)\big)\le77 .$$
- So the sum is $\le\eta e^{-D(r)}(28(2r+1)+154)\le60\eta e^{-D(r)}(r+4)$.
- (The numerical sups over the shift are $11.0$ and $14.9$; see `constants.txt`.)

*Terms $k>K_0$.*
- Here $\sqrt k>\rho_{\rm out}+a$, so $u_k>a-\frac12$, and $e^{D(r)}\le e^{0.36u_k}$: indeed $D(r)\le\frac{v\pi}g2\rho_{\rm out}(\rho_{\rm out}-r)_+$ and $\rho_{\rm out}-r<u_k$.
- $|\delta_k|\le1+\log k+L\le1+2\sqrt k+L\le3L+2u_k$.
- So the term is $\le e^{-D(r)}\varphi(u_k)$ with $\varphi(u)=(3L+2u)(1+u)^2e^{0.36u-u^2}$, which decreases for $u\ge1$.
- Group by $m=\lfloor\sqrt k\rfloor\ge\rho_{\rm out}+a-1$, so $w=m-r\ge a-1.5$. There are $2m+1\le L+2w$ terms per group, each $\le(3L+2w+2)(w+2)^2e^{0.36w-w^2}$.
- So group $m$ contributes at most $e^{-D(r)}\Xi(w)$, where $\Xi(w):=(L+2w)(3L+2w+2)(w+2)^2e^{0.36w-w^2}$. $\Xi$ decreases on $[2,\infty)$ with $\Xi(w+1)\le\frac12\Xi(w)$ for $w\ge2$, and $a-1.5\ge14$. Hence $\sum_{k>K_0}\le2e^{-D(r)}\Xi(a-1.5)\le e^{-D(r)}\bar S_2$.

*Conversion to $s_0$.*
- $r\le\rho_0+\frac12$, where $\rho_0=\rho(s_0)$.
- By G1(a), $s_0\le\frac\pi g(\rho_{\rm out}^2-\rho_0^2)+\frac b2\log\frac{\rho_{\rm out}}{\rho_0}$.
- So $D(r)\ge\frac{v\pi}g(\rho_{\rm out}^2-\rho_0^2)-\frac{v\pi}g(\rho_0+\frac14)\ge vs_0-\varepsilon_1-\frac{\sqrt\pi}g(1+\frac1{4\rho_{\rm out}})\ge vs_0-0.188$, using (A1), (A7).
- Since $e^{0.188}\le1.22$ and $r+4\le\rho_{\rm out}+4.5$, the lemma follows. $\square$

---

## 6. Proof of Theorem RS'

Let $f\in E$ and $z=\Psi(s_0,y)\in S$.

1. **Geometry.** G2, G5 and (A2) give item 1 of the theorem.
2. **No zeros.** By Lemma P and (A10), $|h^\flat(z)|\le1.22e^{-vs_0}\varepsilon_h\le6.1\cdot10^{-4}e^{-vs_0}$, while $|g_*^\flat(z)|\ge1.94e^{-vs_0}$ by Prop. A(1). So $|f^\flat(z)|\ge|g_*^\flat|-|h^\flat|>0$, which is item 2.
3. **Perturbation.** From $\frac{f^\sharp}{f^\flat}-\frac{g_*^\sharp}{g_*^\flat}=\frac{h^\sharp-(g_*^\sharp/g_*^\flat)h^\flat}{g_*^\flat+h^\flat}$ and Prop. A(4),
$$|\nabla U_f(z)-\nabla U_*(z)|\le\frac{|h^\sharp|+|\nabla U_*||h^\flat|}{|g_*^\flat|-|h^\flat|}\le\frac{1.02\cdot1.22\,\varepsilon_h}{1.94-0.0007}\le0.642\,\varepsilon_h\le0.033\,v .$$
4. **(ii').** By Prop. A(4), $\langle-\nabla U_f,t_0\rangle\in[0.949v-0.033v,\ 1.052v+0.033v]\subset[0.9v,1.1v]\subset[\frac v2,2v]$.
5. **(i').** At $y=\pm\frac12$, $\langle-\nabla U_f,\pm n_0\rangle\ge0.995-0.033v\ge0.99>0$, which is item 4.

With $\kappa_0=\bar\kappa$, all hypotheses of Lemma 5.1 hold (C², unit speed, $|\kappa|\le\kappa_0$, $W\le1/(2\kappa_0)$, injectivity, $f\ne0$ on $S$, (i'), (ii'), and F5: $s_b\ge s_a+1$). $\blacksquare$ [proved]

**Remark 6.1 (an absolute $s_a$ is not admissible; A's RS is false as stated) [proved].** Fix any $C\ge1$ and keep everything else (untapered amplitude). For $L\ge L_1(C)$, every $f\in E$ has
$$\langle-\nabla U_f(p(C)),t(C)\rangle\le1.22v-0.389e^{-C^2/2}<0,$$
so (ii') fails at $(s,y)=(C,0)$.

*Proof.* Take $s_0=C$, $y=0$. The near window is now $[-C,\sigma_c]$; Lemma 3.2 is pointwise and still applies, and Lemma 3.3 applies to $\sigma>\sigma_c$.
- *$J$ is close to a positive constant.* Let $J^{\rm tr}=\int_{-C}^\infty e^{-v\sigma-\sigma^2/2}d\sigma\in[1.24,2.51]$. As in Prop. A(1), $|J-J^{\rm tr}|\le1.4\bar\kappa+T_0+\bar\Phi\le0.0034$, so $J=J^{\rm tr}(1+\omega)$ with $|\omega|\le0.003$.
- *The boundary term at $\sigma=-C$ dominates.* Here $\partial_{s_0}J=F(-C)-F(L_{\rm arm}-C)+\int e^{-v\sigma}e^H\partial_{s_0}H$. By (L2) at $y=0$, $F(-C)=e^{vC}e^{H(-C)}=e^{vC-C^2/2}e^{\zeta}$ with $|\zeta|\le\bar\kappa C^3/6\le0.01$ for $L\ge L_1(C)$. The other two terms are $\le2.8\bar\kappa'+2\bar\Phi$.
- *Real part.* $\operatorname{Re}\frac{F(-C)}J\ge\frac{e^{-C^2/2}}{2.51}\cdot\frac{e^{-0.01}\cos(0.01+0.003)}{1.003}\ge0.389e^{-C^2/2}$. Hence $\partial_{s_0}\log|J|\ge0.389e^{-C^2/2}-(2.8\bar\kappa'+2\bar\Phi)/1.23\ge0.389e^{-C^2/2}-0.13v$, by (A8), (A9).
- *The model drift.* $\langle-\nabla U_*,t\rangle=v-\partial_{s_0}\log|J|\le1.13v-0.389e^{-C^2/2}$.
- *Perturbation.* Lemma P holds at $p(C)$: its proof only uses $\rho_{\rm in}-\frac12\le r\le\rho_{\rm out}+\frac12$. We have $|\partial_yJ|\le\int e^{0.01|\sigma|-0.495\sigma^2}(|\sigma|+\bar\kappa\sigma^2/2)+\bar\Phi\le2.1$ and $|J|\ge1.23$, so $|\nabla U_*(p(C))|\le1.72$. Hence the perturbation is $\le1.72\cdot1.22\varepsilon_h/1.229\le1.71\varepsilon_h\le0.086v$.
- So $\langle-\nabla U_f,t\rangle\le1.22v-0.389e^{-C^2/2}$, which is negative once $v<0.3e^{-C^2/2}$. $\square$

Any fixed taper profile (A's erf ramps of width $\sigma_0=2$) replaces $e^{-C^2/2}$ by another positive constant independent of $L$, so the conclusion is the same [heuristic; not used]. Hence $s_a\to\infty$ with $L$ is necessary. $s_a=\sigma_c=2g$ suffices, and the error is then $\le\bar\Phi$-size.

**Remark 6.2 (crest).** By Prop. A(4), $\partial_yU_*=-2y+O(\bar\kappa)$, and $|\nabla U_f-\nabla U_*|\le0.033v$. So the crest of $U_f$ (where $\partial_yU_f=0$) lies within $O(\bar\kappa)=O(L^{-1/4})$ of $p$, confirming A's description. It is not needed.

**Remark 6.3 (the constant $A_0$).** The only place where $g^2=A_0\log L$ matters is (A9): $\bar\Phi\asymp g^2e^{1.36g}L^{-A_0/2}$ must be $\ll v\asymp L^{-1/2}$. Any $A_0>1$ works with a larger $L_0$, and the final constant scales like $A_0^{1/4}$. For the dependence on $g$ in the cost, see §7.

---

## 7. Corollary 5.3' with the full chain

**Lemma 7.1 (cost of $E$) [proved].** For $L\ge10^{12}$:
1. $\|g_*\|_{\mathcal F}^2=\sum_k|c_k|^2\le2.53L$.
2. $-\log\mathbb P(E)\le\frac{\sqrt g}\pi L^{3/2}+3\sqrt{L/g}+1.28\,gL\log L+5.06L+1.26$.

*Proof.*

(1)
- $\|g_*\|^2\le\iint e^{-v(s+s')}|\langle k_{p(s)},k_{p(s')}\rangle|\,ds\,ds'\le L_{\rm arm}\sup_s\int_0^{L_{\rm arm}}e^{-|p(s)-p(s')|^2/2}ds'$.
- Fix $s$. The proof of (L1) uses only $|\kappa|\le\bar\kappa$ on the window, so it applies at base point $s$ with $y=0$, where $\operatorname{Re}H=-\frac12|p(s')-p(s)|^2$. Hence $|p(s')-p(s)|^2\ge0.99(s'-s)^2$ for $|s'-s|\le\sigma_c$, and the near part is $\le\sqrt{2\pi/0.99}\le2.52$.
- The far part is $\le\bar\Phi$ by G3, G4 and the computation in (F4), since $e^{-d^2/2}\le F_0(d)$.

(2)
- The $\xi_k$ are independent. $\mathbb P(|\xi-c|\le\varepsilon)\ge\varepsilon^2e^{-(|c|+\varepsilon)^2}$, because the density is $\ge\pi^{-1}e^{-(|c|+\varepsilon)^2}$ on the disc. Also $\mathbb P(|\xi_k|\le1+\log k)=1-e^{-(1+\log k)^2}$.
- So $-\log\mathbb P(E)\le\sum_{k\le K_0}[2\log\frac1{\varepsilon_k}+(|c_k|+\varepsilon_k)^2]+c_t$, with:
  - $c_t=-\sum_{k\ge2}\log(1-e^{-(1+\log k)^2})$. Since $(1+\log k)^2\ge1+2\log k$, $-\log(1-x)\le1.06x$ for $x\le0.1$, and $\sum_{k\ge2}k^{-2}=\pi^2/6-1$: $c_t\le1.06e^{-1}(\pi^2/6-1)\le0.26$. (Numerically $c_t=0.0761$.)
  - $2\log\frac1{\varepsilon_k}=4\log L+2D(\sqrt k)$.
  - Dropping the negative terms $k>\rho_{\rm out}^2$: $\sum_{k\le K_0}2D(\sqrt k)\le\frac{2v\pi}g\sum_{0\le k\le\rho_{\rm out}^2}(\rho_{\rm out}^2-k)\le\frac{v\pi}g(\rho_{\rm out}^2+1)^2$. This equals $\frac{\sqrt g}\pi L^{3/2}(1+\rho_{\rm out}^{-2})^2\le\frac{\sqrt g}\pi L^{3/2}+3\sqrt{L/g}$.
  - $(K_0+1)\cdot4\log L\le1.001\rho_{\rm out}^2\cdot4\log L\le1.28\,gL\log L$, by (A13).
  - $\sum(|c_k|+\varepsilon_k)^2\le2\|g_*\|^2+2\sum_{k\le K_0}\varepsilon_k^2\le5.06L+1$. Here $\varepsilon_k\le\eta e^{5.32}$, since $-D(\sqrt k)\le\frac{v\pi}g(2a\rho_{\rm out}+a^2)=\frac{2\sqrt\pi a}g(1+\frac a{2\rho_{\rm out}})\le3\sqrt\pi\cdot1.0001$. $\square$

**Proof of Corollary 5.3' [proved, given the chain below].**

*Step 1: from Theorem RS' to a probability bound.*
- Let $L\ge10^{12}$, $\lambda(L)=\frac12(s_b-s_a-1)=\frac12(L_{\rm arm}-4g-1)$ and $r=\rho_{\rm out}+1$.
- By Theorem RS', every $f\in E$ satisfies the hypotheses of Lemma 5.1 with the same $p,W,v,s_a,s_b$, and $S\subset D(0,r)$. $E$ is Borel (§1.2).
- Prop. 5.2 (in the corrected form F6) gives
$$\mathbb P\{\ell_0\ge\lambda(L)\}\ge\mathbb P(E)\,\frac{W}{4\pi r^2}\,e^{-6(s_b-s_a)/v}.$$
- With $6(s_b-s_a)/v\le6L\sqrt{gL}$, $\log(8\pi r^2)\le\log(8.01gL)\le2\log L$ and Lemma 7.1:
$$-\log\mathbb P\{\ell_0\ge\lambda(L)\}\le B(L):=(6+\tfrac1\pi)\sqrt g\,L^{3/2}+1.28\,gL\log L+5.1L+3\sqrt L+2\log L+2 .$$

*Step 2: choice of $L$.*
- For $R\ge R_0=5\cdot10^{11}$ put $L=2R+2\sqrt R\ge10^{12}$.
- By G1(a), $2(\lambda(L)-R)\ge2\sqrt R-\pi\sqrt L/g-4g-1\ge2\sqrt R-0.446\sqrt R-8\sqrt{\log(2.1R)}-1>0$. So $\lambda(L)>R$ and $\Lambda(R)\le-\log\mathbb P\{\ell_0\ge\lambda(L)\}\le B(L)$.

*Step 3: the constant.*
- For $R\ge R_0$: $L^{3/2}\le(2R)^{3/2}(1+2.2\cdot10^{-6})$ and $\log L\le\log R+\log2+10^{-5}\le1.026\log R$.
- Hence $\sqrt g=\sqrt2(\log L)^{1/4}\le1.0064\sqrt2(\log R)^{1/4}$.
- The leading term of $B$ is $\le4(6+\frac1\pi)\cdot1.0064\cdot(1+2.2\cdot10^{-6})R^{3/2}(\log R)^{1/4}\le25.436R^{3/2}(\log R)^{1/4}$.
- Relative to it, the other terms of $B$ are $\le1.28\sqrt g\log L/((6+\frac1\pi)\sqrt L)+\dots\le1.2\cdot10^{-4}$, and this decreases in $L$.
- So $\Lambda(R)\le25.44R^{3/2}(\log R)^{1/4}\le26R^{3/2}(\log R)^{1/4}$. Since the correction factors tend to 1, the $\limsup$ is $\le4(6+\frac1\pi)=25.27$. `code_B/corollary_check.txt` confirms the ratio $\le25.435$ on a grid $R\in[5\cdot10^{11},10^{300}]$.

*Step 4: small $R$.*
- $\Lambda$ is nondecreasing, and $\Lambda(R_0)<\infty$.
- For $2\le R<R_0$: $\Lambda(R)\le\Lambda(R_0)\le26R_0^{3/2}(\log R_0)^{1/4}\le C\,2^{3/2}(\log2)^{1/4}\le CR^{3/2}(\log R)^{1/4}$, with $C=26R_0^{3/2}(\log R_0)^{1/4}/2.58\approx8\cdot10^{18}$.
- This $C$ is absolute but useless numerically; the meaningful statement is the large-$R$ constant.
- The lower side is Corollary `cor:window` of the paper. $\square$

**The chain of references (every link, with hypotheses).**

| link | statement used | hypotheses checked | status |
|---|---|---|---|
| (R1) | paper §2: basins, $\ell_z$, the full-measure set $\mathcal P$ with (P1)–(P2) (which rests on NSV Thm 1.2, via [Iva §6.2]), $m_2(\mathbb C\setminus\mathcal B_f)=0$; (`eq:cov`): the law of $\ell_z$ does not depend on $z$ | — | paper (cited results of NSV and [Iva]) |
| (R2) | paper Lemma `lem:meas`(b): Borel versions of $\ell_z(f)$ on $\mathbb C\times H$ (needed for Tonelli in Prop. 5.2) | — | paper |
| (R3) | A, Lemma 5.1 (tentacle lemma for curved strips; flux/Liouville form of NSV §9), with **F5** ($s_b\ge s_a+1$) | $C^2$ unit speed, $\lvert\kappa\rvert\le\kappa_0$, $W\le1/(2\kappa_0)$, $\Psi$ injective on $Q$, $f\ne0$ on $S$, (i'), (ii'), F5: all from Theorem RS' | [proved] in A; hostile audit VALID WITH FIXES; **no blind reconstruction on record** |
| (R4) | A, Prop. 5.2, with **F6** ($\ge\lambda$) | $E$ Borel, the same $p,W,v,s_a,s_b$ for all $f\in E$, $S\subset D(0,r)$ | [proved] in A; hostile audit VALID WITH FIXES; no blind reconstruction |
| (R5) | Theorem RS' | (A1)–(A13), i.e. $L\ge10^{12}$ (Lemma C) | [proved] here, new |
| (R6) | Lemma 7.1 (cost of $E$) | independence of the $\xi_k$ | [proved] here |
| (R7) | paper Corollary `cor:window`, lower side $4R-4\log R-\log(1.5\cdot10^6)\le\Lambda(R)$ (Theorem A) | — | paper |

I re-read the proof of A's Lemma 5.1 for this use and found no gap. The key steps are:
- the Jacobian $1-\kappa y\in[\frac12,\frac32]$;
- $ds/d\tau\in[\frac v3,4v]$;
- $L_X\omega=2\omega$ for $\omega=\iota_X(dx\wedge dy)$, since $\operatorname{div}(-\nabla U)=2$ off the zeros;
- the hitting time $\le3(s'-s)/v$;
- $F(s_b)\ge vW$.

This is not a blind reconstruction.

*Remark 7.2 (constant and exponent).*
- The constant $4(6+\frac1\pi)$ has two parts. The term $6\sqrt gL^{3/2}$ is the rate $e^{-6L/v}$ of Lemma 5.1, which uses the crude speed bound $ds/d\tau\ge v/3$. The term $\frac1\pi\sqrt gL^{3/2}$ is the pinning cost $\frac2\pi\int D\,dm_2$.
- Theorem RS' gives $ds/d\tau\in[0.89v,1.11v]$, so redoing Lemma 5.1 with these bounds lowers $6$ to $2/0.89$; the constant becomes $\approx4(2.25+\frac1\pi)\approx10.3$ [heuristic; not proved here].
- The exponent $\frac32$ is the optimum of this construction: tentacle cost $\asymp L/v$, pinning cost $\asymp vgL^2$, optimum at $v\asymp(gL)^{-1/2}$. Turn separation needs $g\gtrsim\sqrt{\log L}$. [heuristic]

---

## 8. Numerical checks [numerical]

All scripts are in `code_B/`, use at most 2 threads and ran at `nice -n 10`; outputs are the `.txt` files.

1. **`local_check.py`** checks Lemma 3.2 and Prop. A on the actual spiral, with gap 4, radii $\rho=10,\dots,320$ and $y\in\{-\frac12,0,\frac12\}$.
   - $H$ is computed from differences, so large phases do not cancel.
   - Ratios of each side of (L1)–(L4) to its bound, over $0.05\le|\sigma|\le8$:
     - (L1): $\max(\operatorname{Re}H+(1-\varepsilon_2)\sigma^2/2)=0$, attained at $\sigma=0$;
     - (L2): $\le0.99997$, tending to $1$ as $\rho\to\infty$ at $y=0$ (asymptotically sharp);
     - (L3): between $0.77$ and $0.908$ at $|y|=\frac12$, and $\le0.38$ at $y=0$, so the constant $0.51$ is nearly sharp;
     - (L4): $\le0.99996$, also asymptotically sharp.
   - $|J|\in[2.20,2.51]$, compared with $|J_0|\in[2.212,2.507]$, and $|J-J_0|/\kappa\le0.11$.
   - **Cancellation:** $\partial_{s_0}\log|J|/|\kappa'|\in[-0.06,0.06]$ over all rows, while $|\kappa'|$ ranges over $6\cdot10^{-4}$ down to $2\cdot10^{-8}$. The ratio to $\kappa$ tends to $0$ like $\rho^{-2}$. At $y=0$ the ratio to $|\kappa'|$ itself decays like $1/\rho$, matching A's $O(\kappa|\kappa'|)$ on the crest. The same holds with drift $v=0.01$.
   - $(\partial_y\log|J|+y)/\kappa\approx\pm0.25$ at $y=\pm\frac12$, so the normal error is genuinely $O(\kappa)$.
   - The finite-difference check of the closed form of $\partial_{s_0}H$ agrees to $10^{-8}$–$10^{-3}$ for $\rho\le80$. At $\rho\ge160$ it is limited by rounding, since it differences numbers of size $\rho^2$; (L3) is then evaluated from the closed form, which was validated at smaller $\rho$.
2. **`constants.py`** computes $C_1'=1.3397$, $C_2'=2.7676$, $C_3'=3.6458$, $c_t=0.0761$, and the lattice sums (11.0 and 14.9, against the crude bounds 28 and 77). It checks (A1)–(A13) at $L_0=10^{12}$ and on a grid up to $10^{300}$: all hold.
3. **`corollary_check.py`** gives $\lambda(2R+2\sqrt R)>R$ and $B(2R+2\sqrt R)\le25.435\,R^{3/2}(\log R)^{1/4}$ on $R\in[5\cdot10^{11},10^{300}]$, decreasing to $25.273$.
4. A's end-to-end RK4 flows (`code_A`, gaps 2.5–4, small radii, tapered) show long winding curves of the predicted kind. That is evidence for the mechanism only; the proof above does not use it.

---

## 9. Claims ledger

| # | claim | tag | where |
|---|---|---|---|
| 0 | N064 still open on 2026-12-08 (no new result on the length tail since 2026-12-06) | [proved = checked] | §0 |
| 1 | Stirling bound (1.1) and the formula for $e_k^\sharp$ | [proved] | §1.1 |
| 2 | Lemma C: (A1)–(A13) hold for all $L\ge10^{12}$ | [proved] (values at $L_0$ plus monotonicity; grid check [numerical]) | §1.3 |
| 3 | G1 arclength / amplitude–radius bound; $L-\pi\sqrt L/g\le L_{\rm arm}\le L$ | [proved] | §2 |
| 4 | G2 curvature bounds $\lvert\kappa\rvert\le\bar\kappa$, $\lvert\kappa'\rvert\le\bar\kappa'$ | [proved] | §2 |
| 5 | G3 separation $\lvert p(s)-p(s')\rvert\ge g_1$ for $\lvert s-s'\rvert\ge\sigma_c$ | [proved] | §2 |
| 6 | G4 counting $\mu_z(R)\le30R(R/g+1)$ | [proved] | §2 |
| 7 | G5 injectivity of $\Psi$ on $Q$ and the strip bounds | [proved] | §2 |
| 8 | Lemma 3.1 identities, including the closed form of $\partial_{s_0}H$ | [proved] | §3 |
| 9 | Lemma 3.2 (L1)–(L4), including the circle cancellation (L3) | [proved] (and [numerical] check) | §3, §8 |
| 10 | Lemma 3.3 far field: other turns and arm ends, $\Phi\le\bar\Phi=170g^2e^{0.36(g-1)-(g-1)^2/2}$ | [proved] | §3 |
| 11 | Prop. A: $J=J_0+O(\bar\kappa)$, $\lvert\partial_{s_0}\log\lvert J\rvert\rvert\le v/20$, $\partial_yU_*=-2y+O(\bar\kappa)$, $\lvert\nabla U_*\rvert\le1.02$ | [proved] | §4 |
| 12 | Lemma P: $\lvert h^\flat\rvert+\lvert h^\sharp\rvert\le1.22e^{-vs_0}\varepsilon_h$ on $S$ for $f\in E$ | [proved] | §5 |
| 13 | **Theorem RS'** (corrected Lemma RS: $s_a=2g$, no taper, explicit constants, $L\ge10^{12}$) | **[proved]** | §6 |
| 14 | A's Lemma RS with absolute $s_a=C$ is false for large $L$ (untapered amplitude) | [proved] (Remark 6.1) | §6 |
| 15 | Same failure for A's erf taper | [heuristic] | §6 |
| 16 | Any $A_0>1$ works (larger $L_0$) | [proved] in outline (only (A9) changes); not written with constants | Rem. 6.3 |
| 17 | Lemma 7.1: $\lVert g_*\rVert^2\le2.53L$, $-\log\mathbb P(E)\le\frac{\sqrt g}\pi L^{3/2}+O(gL\log L)$ | [proved] | §7 |
| 18 | **Corollary 5.3'**: $\Lambda(R)\le26R^{3/2}(\log R)^{1/4}$ for $R\ge5\cdot10^{11}$; $\limsup\le4(6+\frac1\pi)$; $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for all $R\ge2$ | **[proved]**, conditional only on A's Lemma 5.1 and Prop. 5.2 (with F5, F6), which are [proved] in A and VALID WITH FIXES in the hostile audit, but have no blind reconstruction | §7 |
| 19 | Window $4R-4\log R-\log(1.5\cdot10^6)\le\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$; hence $\Lambda(R)=o(R^{8/5})$, so the length tail is heavier than the NSV distance tail | [proved] given 18 and the paper | §1.4, §7 |
| 20 | Sharper Lemma 5.1 lowers the constant to $\approx10.3$; exponent $\frac32$ is optimal for this construction | [heuristic] | Rem. 7.2 |
| 21 | Numerical checks of (L1)–(L4), the cancellation $\partial_{s_0}\log\lvert J\rvert\approx\pm0.04\lvert\kappa'\rvert$, and the constants | [numerical] | §8 |

**What remains open.**
1. **Lower side.** It is still the paper's $\Lambda(R)\ge4R-O(\log R)$. A superlinear lower bound needs a length version of NSV Theorem 4.3 (the paper's §"The remaining gap", and A's Lemma SL); nothing here addresses it.
2. **Order of $\Lambda(R)$.** It is open between $R$ and $R^{3/2}(\log R)^{1/4}$.
3. **Verification.** Before Corollary 5.3' is promoted, three things need an independent check:
   - a hostile audit and blind reconstruction of Theorem RS', in particular the circle cancellation (L3), the far-field bound (F4) and Lemma P;
   - a blind reconstruction of A's Lemma 5.1 and Prop. 5.2;
   - a check that the tags above are not overstated.
