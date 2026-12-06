# Constructor A — chemotaxis-bound (P126-Q2 main, P126-Q1 secondary)

Source: Kiselev–Nazarov–Ryzhik–Yao, arXiv:2004.06441 (TeX `data/src/P126/main.tex`). Notation as in `NOTE.md` §2.
Tags (ROLES.md set):
- **[proved]**: complete proof written here, pending hostile audit and blind reconstruction. Standard theorems are cited, with their hypotheses checked where used.
- **[conditional on X]**.
- **[numerical]**: evidence only (`code_A/`).
- **[failed]**.
- **[to prove]**: open item, as in NOTE.md.

Heuristic derivations are marked "heuristic" and are not claims.
Throughout $r_1:=2^{-1/2}$, $\kappa:=\gamma(1+r_1)/2\approx0.854\gamma$, $\|P_t\|_{1\to\infty}:=\sup_{\rho_0\ge0}\|\rho(t)\|_\infty/\|\rho_0\|_1$.

## 0. Results at a glance

| # | Statement | Tag |
|---|---|---|
| A1 | $\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$: data $\rho_0\ge0$ (bounded, compact support, $\|\rho_0\|_1=1$) and $t_*\in[T,T(1+12\gamma^{-1/2})]$ with $\|\rho(t_*)\|_\infty\ge 2.4\cdot10^{-4}\,\gamma^{1/2}/T$ | [proved] |
| A2 | same, radial data: $\|\rho(t_*)\|_\infty\ge 4.4\cdot10^{-3}\,\gamma^{1/4}T^{-1/2}$ | [proved] |
| ⇒ | Remark 6.3's conjecture $\|f(t)e^H\|_\infty\le C\|f_0e^H\|_1$ ($t\ge1$) is **false**: it fails once $\gamma>\max(10^8,1.8\cdot10^7C^2)$ (radial data: $\gamma>\max(10^8,2.7\cdot10^9C^4)$) | [proved] |
| A3 | a γ-free bound $\sup_{t\ge t_0}\|P_t\|_{1\to\infty}\le K$ forces $t_0\ge\min\{10^{-4},2.4\cdot10^{-4}/K\}\gamma^{1/2}$ | [proved] |
| A4 | the route of Remark 6.3 cannot remove $\log\gamma$ from $t_1$ in Thm 6.2 (only its coefficient can drop, by a factor ≤ 2, resp. 4 radially) | [proved] (L^∞ form); [numerical] (sharp $I_1$ form) |
| C | γ-free interior bound $\rho(x,t)\le 40\,\delta^{-2}\|\rho_0\|_1$ for $\lvert x\rvert\le r_1-\delta$, $t\ge\delta^2$ | [proved] |
| E1 | arrival-window bound $\mathbb P_{r_0}(T_1\in[s,s+\eta])\lesssim\gamma^{1/2}(\eta+\gamma^{-3/2})/s$, uniformly in $r_0>1$ ($\gamma\ge32$; explicit constants in §8.3) | [proved] |
| B | Q1, radial: $\tau_C>L^2/(100\gamma)$ if $\gamma\ge20$, $L^2\ge250R_\eta^2$, $\epsilon M_0L^2/\gamma<25\pi e^{2.11\gamma}$; in general $\tau_C> L^2/(64\max\{0.91\gamma,\log(2+\epsilon M_0L^2)\})$ | [proved] (uses the paper's Prop 4.2, re-proved independently) |
| B′ | with Thm 1.1: $L^2/(100\gamma)<\tau_C\le C(L^2/\gamma+\log\gamma)$ on a nonempty regime; $\tau_C\asymp L^2/\gamma$ if also $L^2\ge\gamma\log\gamma$ | [proved] (upper bound: the paper's Thm 1.1, cited) |
| D | sharp rates: $N(\gamma,1)\sim\gamma^{1/2}\log\gamma/(16\pi^{3/2})$ (general), $N_{\rm rad}(\gamma,1)\sim0.0771\,\gamma^{1/4}$ | [numerical] (plus a heuristic model, §8.1) |
| E | matching upper bounds $N_{\rm rad}\lesssim\gamma^{1/4}$, $N\lesssim\gamma^{1/2}\log\gamma$ | [to prove]; [conditional on E1′, E2, E3] (§8.3) |

Correction to the openness sketch: γ^{1/4} is the **radial** rate. For general (point-like) data the failure is by γ^{1/2} (up to log).

## 1. Setting and standing facts

**1.1 Potential.** $H$ is (4.11) [H:explicit] (TeX l. 1281). Note that the intro formula (1.9) (l. 577) writes the far field as $-\frac{\gamma\pi}{2}\log|x|$, which is inconsistent with (4.11). We use (4.11), which is what §5–6 use ((5.2) [eH], l. 1422).
- $H'(r)=0$ on $(0,r_1)$; $H'(r)=-\frac{\gamma}{2r}(r^2-r_1^2)$ on $[r_1,1]$; $H'(r)=-\frac{\gamma}{4r}$ on $[1,\infty)$. $H'$ is continuous. $H''\in[-\gamma,-\frac34\gamma]$ on $(r_1,1)$ and $H''=\frac{\gamma}{4r^2}$ on $(1,\infty)$.
- **(F0)** $\nabla H(x)=H'(|x|)x/|x|$ is continuous with $|\nabla H|\le\gamma/4$, and it is globally Lipschitz with constant $\gamma$. Indeed $D\nabla H=H''\hat x\otimes\hat x+\frac{H'}{r}(I-\hat x\otimes\hat x)$ a.e., with $|H''|\le\gamma$ and $|H'|/r\le\gamma/4$. [proved]
- **(F1)** The radial drift is $b(r):=\frac1r+H'(r)$:
  - $b=1/r$ on $(0,r_1]$;
  - on $[r_1,1]$, $b(r)-\sqrt2=-(r-r_1)\big[\frac1{rr_1}+\frac\gamma2(1+\frac{r_1}{r})\big]\le-\kappa(r-r_1)$;
  - $b=(1-\gamma/4)/r$ on $[1,\infty)$, hence $b\le-(\gamma-4)/8$ on $[1,2]$.
  
  [proved]
- **(F2)** The equilibrium $e^H/\|e^H\|_1$ has maximum $e^{H(0)}/\|e^H\|_1<2/\pi$, since $\|e^H\|_1>\pi r_1^2e^{H(0)}$. Numerically it equals 0.570, 0.615, 0.630, 0.634 for $\gamma=10^3,\dots,10^6$.

**1.2 Lemma 1 (FP solution = law of the diffusion).**
- Since ∇H is bounded and Lipschitz, $dX=\nabla H(X)dt+\sqrt2\,dB$ has a unique strong solution from every $x$. The solutions form a strong Markov family.
- By Girsanov (bounded drift), the law of $X^x_t$ has a density $p_t(x,\cdot)$ for $t>0$.
- For $0\le\rho_0\in L^1$, the solution of (5.1) [eq:fp_const] (l. 1394) is $\rho(t)=\int\rho_0(x)p_t(x,\cdot)dx$. Hence, for every Borel $A$ with $0<|A|<\infty$,
$$\|\rho(t)\|_\infty\ \ge\ \frac1{|A|}\int_A\rho(t)=\|\rho_0\|_1\,\frac{\mathbb P_{\bar\rho_0}(X_t\in A)}{|A|},\qquad\bar\rho_0=\rho_0/\|\rho_0\|_1.\tag{1.1}$$
- Justification:
  - $\int\rho_0p_t$ is a distributional solution (Itô on $\varphi(X_t)$, $\varphi\in C_c^\infty$).
  - Uniqueness in $L^\infty(0,T;L^1)$ follows by duality. For $\varphi\in C_c^\infty$ the backward problem $\partial_su+\Delta u+\nabla H\cdot\nabla u=0$, $u(t)=\varphi$, has a solution in $C^{1,2}_b$ (parabolic Schauder theory; $\nabla H\in C^{0,1}_b\subset C^\alpha_b$). Testing the difference of two solutions against $u$, with a cutoff removed via $L^1$ bounds, gives $0$.
  - See e.g. Bogachev–Krylov–Röckner–Shaposhnikov, *Fokker–Planck–Kolmogorov equations* (AMS 2015), Ch. 9.
  - The smooth solutions used in the paper belong to this class.

  [proved] This is the standard duality argument; its inputs (Schauder theory for Hölder coefficients, Girsanov) are cited.

**1.3 Polar decomposition.**
- $X$ does not hit $0$ a.s. (Girsanov; planar BM does not hit points). Write $X_t=R_te^{i\theta_t}$ with $\theta$ continuous.
- Itô gives
$$dR=b(R)\,dt+\sqrt2\,dW,\qquad d\theta=\frac{\sqrt2}{R}\,dW^\perp,$$
where $W=\int\hat X\cdot dB$ and $W^\perp=\int\hat X^\perp\cdot dB$ are independent standard BMs (Lévy's characterisation). Here $\Delta|x|=1/|x|$, $\Delta\arg=0$, and $\hat x^\perp\cdot\nabla H=0$.
- Rotation equivariance: since $H$ is radial, $OX^x\overset d=X^{Ox}$ for every rotation $O$.
- At a stopping time $\tau$, $X_{\tau+\cdot}$ is a solution started at $X_\tau$, driven by $B_{\tau+\cdot}-B_\tau$, which is independent of $\mathcal F_\tau$.

## 2. Far field: arrival moments

**Lemma 2.** [proved] Let $\gamma>16$ and $|X_0|=r_0>1$, and let $T_1:=\inf\{t:R_t=1\}$. Then $T_1<\infty$ a.s., and
$$\text{(a)}\ \mathbb E T_1=\frac{2(r_0^2-1)}{\gamma-8};\qquad \text{(b)}\ \operatorname{Var}T_1\le\frac{32(r_0^4-1)}{(\gamma-16)(\gamma-8)^2};\qquad \text{(c)}\ \mathbb E\!\int_0^{T_1}\!\!\frac{ds}{R_s^2}=\frac2\gamma\log r_0^2,\quad \mathbb E(\theta_{T_1}-\theta_0)^2=\frac4\gamma\log r_0^2 .$$

*Proof.*
1. On $[0,T_1]$ we have $R\ge1$. Put $a:=(\gamma-8)/2$. Then $Z:=R^2$ satisfies $dZ=-a\,dt+dM$ with $M=2\sqrt2\int R\,dW$. Itô also gives
$$d(Z^2)=(16-\gamma)Z\,dt+dM',\qquad d\log Z=-\tfrac\gamma2 Z^{-1}dt+2\sqrt2R^{-1}dW.$$
2. Let $S_N:=\inf\{t:R_t\ge N\}$ and $\tau=T_1\wedge S_N\wedge n$. The stopped integrals are $L^2$ martingales, and $Z_\tau\ge1$. This gives
   - $a\mathbb E\tau=r_0^2-\mathbb EZ_\tau\le r_0^2-1$;
   - $(\gamma-16)\mathbb E\int_0^\tau Z=r_0^4-\mathbb EZ_\tau^2\le r_0^4-1$.
3. Let $n,N\to\infty$. Since $S_N\to\infty$ (bounded drift), monotone convergence gives $\mathbb ET_1\le(r_0^2-1)/a$ (so $T_1<\infty$ a.s.) and $\mathbb E\int_0^{T_1}Z\le(r_0^4-1)/(\gamma-16)$.
4. Hence $M^{T_1}$ is an $L^2$-bounded martingale with $\mathbb EM_{T_1}=0$ and $\mathbb EM_{T_1}^2=8\mathbb E\int_0^{T_1}Z$.
5. At $T_1$ we have $Z=1$, so $aT_1=r_0^2-1+M_{T_1}$. This gives (a), and (b) follows from $\operatorname{Var}T_1=\mathbb EM_{T_1}^2/a^2$.
6. For (c): on $[0,T_1]$ the integrand $2\sqrt2/R$ is at most $2\sqrt2$ and $\mathbb ET_1<\infty$, so $\int_0^{T_1}2\sqrt2R^{-1}dW$ has mean $0$. Since $0=\log Z_{T_1}$, the first identity follows.
7. Finally, $\theta_{T_1}-\theta_0=\sqrt2\int_0^{T_1}R^{-1}dW^\perp$ is $L^2$-bounded, and the Itô isometry gives the second identity. ∎

Monte Carlo agrees (`code_A/mc_moments.py`): for example, at γ = 400, $\mathbb E\int R^{-2}$ is 2.6422e-2 (MC) against 2.6416e-2 (exact) [numerical].

## 3. Two Brownian lemmas

**Lemma 3 (drawdown).** [proved] For a standard BM $W$ and $x,u>0$:
$$\mathbb P\big(\sup_{0\le s\le t\le u}(W_s-W_t)\ge x\big)\le 2e^{-x^2/(2u)}.$$
*Proof.* By Lévy's theorem (Revuz–Yor, Ch. VI §2), $(\max_{s\le t}W_s-W_t)_t\overset d=(|W_t|)_t$. By the reflection principle and $\mathbb P(N\ge z)\le\frac12e^{-z^2/2}$, $\mathbb P(\sup_{t\le u}|W_t|\ge x)\le4\,\mathbb P(W_u\ge x)\le2e^{-x^2/(2u)}$. ∎

**Lemma 4 (drawup with drift).** [proved] Let $V_t=\sqrt2W_t-\beta t$ with $\beta,h,u,m>0$. Then
$$\mathbb P\big(\sup_{0\le s\le t\le u}(V_t-V_s)\ge h\big)\le\frac{\beta m}{e^{\beta h}-1}+\mathbb P\big(\sup_{t\le u}(-V_t)\ge m\big),\qquad \mathbb P\big(\sup_{t\le u}(-V_t)\ge m\big)\le e^{-(m-\beta u)^2/(4u)}\ \ (m\ge\beta u).$$
Write $D(\beta,h,u)$ for the resulting bound $\frac{\beta(\beta u+2\sqrt{uL})}{e^{\beta h}-1}+e^{-L}$, obtained with $m=\beta u+2\sqrt{uL}$; we fix $L=10$.

*Proof.*
1. Put $I_t=\inf_{s\le t}V_s$. The drawup at time $t$ is $V_t-I_t$, and $e^{\beta V}$ is a martingale (scale function).
2. Fix $\delta\in(0,h)$ and $K=\lceil m/\delta\rceil$. Let $\zeta_j:=\inf\{t:V_t=-j\delta\}$.
3. On $\{-I_u<K\delta\}$, every $t\le u$ lies in some $[\zeta_j,\zeta_{j+1})$ with $j<K$, where $I_t>-(j+1)\delta$. So a drawup $\ge h$ forces $V$ to reach $-(j+1)\delta+h$ after $\zeta_j$ and before $-(j+1)\delta$.
4. By the strong Markov property and the scale function, this has probability $\frac{e^{\beta\delta}-1}{e^{\beta h}-1}$.
5. A union bound over $j<K$ followed by $\delta\to0$ gives the first bound.
6. For the second: $-I_u\le\beta u+\sqrt2\sup_{t\le u}(-W_t)$, so the reflection principle applies. ∎

## 4. Capture at the rim

**Lemma 5.** [proved] Let $\gamma>4$ and $|X_0|=1$. Let $w\in(0,r_1-\frac12]$, $h:=w/2$ and $u_1>0$. Put $\beta_1:=\kappa h-\sqrt2>0$, $\beta_2:=(\gamma-4)/8$, $\beta':=\min(\beta_1,\beta_2)$ and $u_0:=2(1-r_1)/\beta'\le u_1$. Let $G$ be the event that all of the following hold:
- (G1) $\sigma_h:=\inf\{t:R_t\le r_1+h\}\le u_0$;
- (G2) $R_t<r_1+w$ for $t\in[\sigma_h,u_1]$;
- (G3) $R_t>r_1-w$ for $t\in[0,u_1]$.

On $G$ we have $R_t\in(r_1-w,r_1+w)\subset[\frac12,1)$ for all $t\in[u_0,u_1]$, and
$$\mathbb P(G^c)\le2e^{-w^2/(4u_1)}+D(\beta_1,h,u_1)+\tfrac12e^{-\beta'^2u_0/16}+D(\beta_2,1,u_0),\tag{4.1}$$
$$\mathbb P\big(G\cap\{\sup_{t\le u_1}|\theta_t-\theta_0|\ge\alpha\}\big)\le \frac{2u_1}{(r_1-w)^2\alpha^2}\le\frac{8u_1}{\alpha^2}.\tag{4.2}$$

*Proof.*
- **(G3) fails.** Let $t^*$ be the first time $R=r_1-w$, and let $\sigma$ be the last time before $t^*$ with $R=r_1$. On $(\sigma,t^*]$ we have $R<r_1$, so $b=1/R>0$ and $-w=R_{t^*}-R_\sigma>\sqrt2(W_{t^*}-W_\sigma)$. Lemma 3 with $x=w/\sqrt2$ bounds this by $2e^{-w^2/(4u_1)}$.
- **(G2) fails.** Since $r_1+2h=r_1+w\le1$, take the last passage at $r_1+h$ before the first hit of $r_1+2h$. On that interval $b\le\sqrt2-\kappa h=-\beta_1$ by (F1). So $V=\sqrt2W-\beta_1t$ has a drawup $\ge h$ on $[0,u_1]$, and Lemma 4 applies.
- **(G1) fails.** There are two cases.
  - $R$ reaches $2$ before $u_0$: on $[1,2]$, $b\le-\beta_2$, so there is a drawup of size $1$, bounded by $D(\beta_2,1,u_0)$.
  - $R\in(r_1+h,2)$ on $[0,u_0]$: there $b\le-\beta'$. So $r_1+h<R_{u_0}\le1-\beta'u_0+\sqrt2W_{u_0}$, which forces $\sqrt2W_{u_0}\ge\beta'u_0-(1-r_1)=\beta'u_0/2$. This has probability $\le\frac12e^{-\beta'^2u_0/16}$.
- **(4.2).** Let $\tau:=\inf\{t:R_t\le r_1-w\}$. Then $\Theta_{t\wedge\tau}=\sqrt2\int_0^{t\wedge\tau}R^{-1}dW^\perp$ has quadratic variation at most $2u_1/(r_1-w)^2$ on $[0,u_1]$. Doob's $L^2$ maximal inequality gives the bound, and on $G$ we have $\tau>u_1$. ∎

## 5. Theorem A: the γ-free bound is false

**Theorem A.** [proved] Let $\gamma\ge10^8$ and $1\le T\le10^{-4}\gamma^{1/2}$. Put
$$\ell:=\big(1+T(\gamma-8)/2\big)^{1/2},\quad \varepsilon_0:=1/\gamma,\quad D:=\{re^{i\phi}:\ell<r<\ell+\varepsilon_0,\ |\phi|<\varepsilon_0/\ell\},\quad D_{\rm rad}:=\{\ell<|x|<\ell+\varepsilon_0\}.$$
There is $t_*\in[T,T(1+12\gamma^{-1/2})]$, depending only on $(\gamma,T)$, such that:
- **(A1)** every probability density $\rho_0$ supported in $\bar D$ satisfies $\|\rho(t_*)\|_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}/T$;
- **(A2)** every probability density $\rho_0$ supported in $\bar D_{\rm rad}$ (in particular every radial one) satisfies $\|\rho(t_*)\|_\infty\ge4.4\cdot10^{-3}\gamma^{1/4}T^{-1/2}$.

Equivalently, for (5.3) [eq:f] with $f_0=\rho_0e^{-H}\in L^\infty\cap L^2(e^H)$ (the class of Thm 6.2): $\|f(t_*)e^H\|_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}T^{-1}\|f_0e^H\|_1$.

**Parameters.**
- $\sigma_*:=\big(32((\ell+\varepsilon_0)^4-1)/((\gamma-16)(\gamma-8)^2)\big)^{1/2}$.
- $\delta_m:=2((\ell+\varepsilon_0)^2-\ell^2)/(\gamma-8)$.
- Window $\mathcal W:=[T-2\sigma_*,\,T+\delta_m+2\sigma_*]$ of length $\Delta:=4\sigma_*+\delta_m$.
- $w:=(8\log32\cdot\Delta)^{1/2}$ and $h=w/2$.
- $\beta_1,\beta_2,\beta',u_0$ as in Lemma 5.
- $u_1:=\Delta+u_0$ and $t_*:=T+\delta_m+2\sigma_*+u_0=\sup\mathcal W+u_0$.
- Angles: $\alpha_0:=\varepsilon_0/\ell$, $\alpha_1:=\big(\frac{32}\gamma\log(\ell+\varepsilon_0)^2\big)^{1/2}$, $\alpha_2:=(128\Delta)^{1/2}$.

**Step 0 (arithmetic).** For $\gamma\ge10^8$ and $1\le T\le10^{-4}\gamma^{1/2}$:
- (i) $11.31\,T\gamma^{-1/2}\le\Delta\le11.32\,T\gamma^{-1/2}$.
  - Upper bound: $\ell^2\le T\gamma/2$, $(\ell+\varepsilon_0)^4\le\frac{T^2\gamma^2}{4}(1+7/\gamma)$, so $\sigma_*^2\le\frac{8T^2}{\gamma}(1+\frac{40}\gamma)$; also $\delta_m\le2.9\sqrt T\gamma^{-3/2}$.
  - Lower bound: $\ell^4-1\ge T^2(\gamma-8)^2/4$, so $\sigma_*^2\ge8T^2/\gamma$.
- (ii) $w\le17.8\sqrt T\gamma^{-1/4}\le0.178<r_1-\frac12$.
- (iii) $h\ge8.85\sqrt T\gamma^{-1/4}$, so $\kappa h\ge7.5\sqrt T\gamma^{3/4}$. Hence $\beta'\ge7\gamma^{3/4}$ (as $\beta_2=(\gamma-4)/8>7.5\gamma^{3/4}$ for $\gamma\ge10^8$) and $u_0\le0.084\gamma^{-3/4}\le10^{-3}\Delta$. Therefore $u_1\le2\Delta$, $u_0\le2\sigma_*$, and $T\le t_*\le T+\Delta\le T(1+12\gamma^{-1/2})$.
- (iv) With $L=10$: $D(\beta_1,h,2\Delta)+\frac12e^{-\beta'^2u_0/16}+D(\beta_2,1,u_0)\le2e^{-10}+10^{-1000}\le10^{-4}$. Here $\beta_1h\ge0.99\kappa h^2\ge66T\gamma^{1/2}\ge6.6\cdot10^5$, $\beta'^2u_0/16=\beta'(1-r_1)/8$, and $\beta_2\ge10^7$.
- (v) $\alpha_0+\alpha_1\le0.01\,\alpha_2$ and $\alpha_0+\alpha_1+\alpha_2<\pi$. Indeed $(\ell+\varepsilon_0)^2\le T\gamma$, so $\alpha_1/\alpha_2\le0.149\sqrt{\log(T\gamma)}\,\gamma^{-1/4}\le0.0065$.

`code_A/check_constants.py` recomputes all of these from the exact definitions (50-digit arithmetic, γ up to 10^40, the full T-range). It finds that the final constants are at least 2.84e-4 and 4.76e-3 [numerical check of arithmetic].

**Step 1 (arrival in the window).** Let $y\in D$, so $r_0=|y|\in(\ell,\ell+\varepsilon_0)$ and $|\theta_0|<\alpha_0$.
- By Lemma 2(a), $\mathbb E_yT_1\in[T,T+\delta_m]$; by Lemma 2(b), $\operatorname{Var}_yT_1\le\sigma_*^2$. Chebyshev gives $\mathbb P_y(T_1\notin\mathcal W)\le1/4$.
- By Lemma 2(c) and Chebyshev, $\mathbb P_y(|\theta_{T_1}-\theta_0|\ge\alpha_1)\le\frac{(4/\gamma)\log r_0^2}{\alpha_1^2}\le\frac18$.
- So $E_1:=\{T_1\in\mathcal W,\ |\theta_{T_1}|<\alpha_0+\alpha_1\}$ has $\mathbb P_y(E_1)\ge5/8$.

**Step 2 (capture).** Apply §1.3 at $T_1$ and Lemma 5 to $\tilde X=X_{T_1+\cdot}$ with $u_1\le2\Delta$. Then $2e^{-w^2/(4u_1)}\le2e^{-w^2/(8\Delta)}=1/16$ and $8u_1/\alpha_2^2\le16\Delta/(128\Delta)=1/8$. So a.s. on $\{T_1<\infty\}$, the event $E_2:=\tilde G\cap\{\sup_{t\le u_1}|\tilde\theta_t-\tilde\theta_0|<\alpha_2\}$ has conditional probability
$$\mathbb P(E_2\mid\mathcal F_{T_1})\ge1-\tfrac1{16}-10^{-4}-\tfrac18\ge0.81 .$$

**Step 3.** On $E_1\cap E_2$ we have $u:=t_*-T_1\in[u_0,u_0+|\mathcal W|]=[u_0,u_1]$. Hence $R_{t_*}\in(r_1-w,r_1+w)$ and $|\theta_{t_*}|<\alpha:=\alpha_0+\alpha_1+\alpha_2<\pi$. That is, $X_{t_*}\in A:=\{re^{i\phi}:|r-r_1|<w,\ |\phi|<\alpha\}$, and so $\mathbb P_y(X_{t_*}\in A)\ge\frac58\cdot0.81\ge0.50$ for every $y\in D$.

**Step 4.** By (ii), (v) and (i),
$$|A|=4r_1w\alpha\le4r_1\sqrt{8\log32\,\Delta}\cdot1.01\sqrt{128\Delta}\le170.2\,\Delta\le1927\,T\gamma^{-1/2}.$$
Then (1.1) gives (A1): $0.50/1927\ge2.4\cdot10^{-4}$.

For (A2), take $A_{\rm rad}=\{|r-r_1|<w\}$ with no angular constraint. Then $\mathbb P\ge\frac34(1-\frac1{16}-10^{-4})\ge0.70$ and $|A_{\rm rad}|=4\pi r_1w\le158.2\sqrt T\gamma^{-1/4}$, so the bound is $0.70/158.2\ge4.4\cdot10^{-3}$. ∎

**Disproof of Q2(a).** Take $T=1$. If $\|\rho(t)\|_\infty\le C\|\rho_0\|_1$ held for all $t\ge1$, then (A1) at $t_*\ge1$ would give $C\ge2.4\cdot10^{-4}\gamma^{1/2}$ for every $\gamma\ge10^8$. [proved]

**Corollary A3 (time scale).** [proved] Let $\gamma\ge10^8$ and $t_0\in[1,10^{-4}\gamma^{1/2}]$. Then $\sup_{t\in[t_0,t_0(1+12\gamma^{-1/2})]}\|P_t\|_{1\to\infty}\ge2.4\cdot10^{-4}\gamma^{1/2}/t_0$; with radial data, $\ge4.4\cdot10^{-3}\gamma^{1/4}t_0^{-1/2}$. Hence a bound $\|P_t\|_{1\to\infty}\le K$ for all $t\ge t_0$ forces $t_0\ge\min\{10^{-4},2.4\cdot10^{-4}/K\}\gamma^{1/2}$. A γ-free $L^1\to L^\infty$ bound can only start at times of order $\gamma^{1/2}$.

**Corollary A4 (the route of Remark 6.3).** [proved]
- In the proof of Thm 6.2 [thm1] (l. 2286–2301, 2423–2436), the only input from Thm 3.1 is a constant $K_*$ with $\|\rho(t)\|_\infty\le K_*\|\rho_0\|_1$ for all $t\ge1$ and all data. The paper uses $K_*=C\gamma$.
- This yields $Q_1=CK_*^2\|f_0e^H\|_1^2e^{-H(0)}$ and $t_{13}=c^{-1}\log(Q_1/Z^\sigma)=c^{-1}\log(CK_*^2/\sigma)$.
- By (A1), every admissible $K_*$ is $\ge2.4\cdot10^{-4}\gamma^{1/2}$. For the radial application, (A2) gives $K_*^{\rm rad}\ge4.4\cdot10^{-3}\gamma^{1/4}$.
- So this route gives $t_{13}\ge c^{-1}(\log\gamma+\log(C/\sigma)-16.7)$, or $c^{-1}(\frac12\log\gamma+\log(C/\sigma)-10.9)$ radially. The $\log\gamma$ cannot be removed this way, only its coefficient lowered.
- The proof actually needs only $I_1(t)\le Q_1$ for $t\ge1$ ([eq:def_Z1], $I_1=e^{-H(0)}\int_{B_{r_1}}|\rho-\tilde\rho(r_1)|^2$). Numerically, even the sharp $Q_1$ grows like $\gamma^{1/2}$: $\sup_tI_1/(e^{-H(0)}\|\rho_0\|_1^2)=0.0074\gamma^{1/2}$ (ring, $\gamma=10^6$) and $0.024\gamma^{1/2}$ (point, $\gamma=10^5$) [numerical]. So the route keeps at least $\frac1{2c}\log\gamma$.
- Whether $t_1$ itself can be made γ-free by a different argument is [to prove] (open).

## 6. γ-free interior bound

**Proposition C.** [proved] For every $\gamma>0$, $0\le\rho_0\in L^1$, $\delta\in(0,r_1]$, $|x_0|\le r_1-\delta$ and $t_0\ge\delta^2$:
$$\rho(x_0,t_0)\le40\,\delta^{-2}\|\rho_0\|_1 .$$

*Proof.*
1. On $Q=B_\delta(x_0)\times(t_0-\delta^2,t_0]\subset B_{r_1}\times(0,\infty)$, $H$ is constant, so $\rho$ is a nonnegative (smooth) solution of the heat equation. Also $\|\rho(s)\|_1=\|\rho_0\|_1=:M$.
2. Take cutoffs:
   - $\psi\in C^{1,1}_c(B_\delta(x_0))$ with $\psi=1$ on $B_{\delta/2}$, $|\nabla\psi|\le4/\delta$, $|\Delta\psi|\le32/\delta^2$;
   - $\zeta(s)$ equal to $0$ for $s\le t_0-\delta^2$ and $1$ for $s\ge t_0-\delta^2/2$, with $0\le\zeta'\le4/\delta^2$.
3. Put $v=\zeta\psi\rho$. Duhamel gives $v(x_0,t_0)=\iint G\,F$, where $F=\zeta'\psi\rho-\zeta(2\nabla\psi\cdot\nabla\rho+\rho\Delta\psi)$ and $G$ is the heat kernel. Integrating the $\nabla\rho$ term by parts,
$$\rho(x_0,t_0)=\iint\big[\zeta'\psi G+\zeta(2\nabla_yG\cdot\nabla\psi+G\Delta\psi)\big]\rho\,dy\,ds .$$
4. Kernel bounds:
   - on the support of $\zeta'$, $t_0-s\ge\delta^2/2$ gives $G\le(2\pi\delta^2)^{-1}$;
   - on the support of $\nabla\psi$ we have $|y-x_0|\ge\delta/2$, which gives $G\le4/(\pi e\delta^2)$ and $|\nabla G|\le64/(\pi e^2\delta^3)$.
5. Since $\iint_Q\rho\le\delta^2M$,
$$\rho(x_0,t_0)\le\Big[\frac1\pi+\frac{512}{\pi e^2}+\frac{128}{\pi e}\Big]\frac M{\delta^2}\le40\,\frac M{\delta^2}.\ ∎$$

So the γ-free bound holds at γ-independent depth inside the plateau. Combined with (A1), points where $\rho(t_*)\ge c\gamma^{1/2}/T$ lie in $\{|x|>r_1-\sqrt{40T/c}\,\gamma^{-1/4}\}$. The failure is a rim boundary-layer effect, consistent with the numerics (peak at $r=0.7071$–$0.711$).

## 7. Theorem B: lower bound for τ_C (Q1)

**Setting (S).**
- System (1.4) [eq:original_system] (l. 414), with a global smooth nonnegative radial solution. This is the paper's standing framework.
- $\rho_2(\cdot,0)=\theta\eta$, where $\eta$ is smooth and radial, $0\le\eta\le1$, $\eta=1$ on $B_1$, and $\operatorname{supp}\eta\subset\bar B_{R_\eta}$ with $1\le R_\eta\le\frac{11}{10}$.
- $\rho_1(\cdot,0)\ge0$ radial, $\int\rho_1(\cdot,0)=M_0$, $\operatorname{supp}\rho_1(\cdot,0)\subset\{|x|\ge L/2\}$, and $L>2R_\eta$.
- $\gamma=\theta\chi$ and $m_2(t):=\int\rho_2(t)$. $\tau_C$ is the first time with $m_2(0)-m_2(t)=\pi\theta/2$ (l. 458).
- $\nu:=\gamma\|\eta\|_1/(4\pi)\in[\gamma/4,\gamma R_\eta^2/4]$ and $\mathsf h(u):=u-1-\log u$.
- $H_+:=\gamma(-\Delta)^{-1}\eta$, and $\mathbb P^+$ denotes the radial diffusion $dR=(1/R+H_+'(R))dt+\sqrt2dW$.

**Theorem B.** [proved] Assume (S) and $\gamma\ge20$.
- **(B1)** $m_2(0)-m_2(t)\le\epsilon\theta M_0\,t\,P^+(t)$, where $P^+(t):=\sup_{r_0\ge L/2}\mathbb P^+_{r_0}(T_{R_\eta}\le t)$.
- **(B2)** $P^+(t)\le2\exp(-(\nu-1)\mathsf h(u))$, where $u:=\frac{L^2}{16(t+s')(\nu-1)}$ and $s':=\frac{R_\eta^2}{2(\nu-1)}$, whenever $u\ge1$.
- **(B3)** If $L^2\ge250R_\eta^2$ and $\epsilon M_0L^2/\gamma<25\pi e^{2.11\gamma}$, then $\tau_C>L^2/(100\gamma)$.
- **(B4)** Put $\Lambda:=\max\{3(\nu-1),\log(2+\epsilon M_0L^2)\}$. If $L^2\ge32R_\eta^2\Lambda/(\nu-1)$, then $\tau_C>\frac{L^2}{64\Lambda}\ge\frac{L^2}{64\max\{0.91\gamma,\ \log(2+\epsilon M_0L^2)\}}$.

*Proof.*
1. **Weaker attraction.** Since $\partial_t\rho_2=-\epsilon\rho_1\rho_2\le0$, we have $\rho_2(t)\le\theta\eta$. Then $\Phi:=\chi(-\Delta)^{-1}\rho_2(t)$ is radial, and by (4.2) [eq:div_thm] (l. 1112)
$$\partial_r\Phi=-\frac\chi r\int_0^rs\rho_2\,ds\ \ge\ -\frac\gamma r\int_0^rs\eta\,ds=H_+'(r).$$
2. **Comparison.**
   - Let $\hat\rho$ solve the linear equation $\partial_t\hat\rho=\Delta\hat\rho-\nabla\cdot(\hat\rho\nabla\Phi)$ with $\hat\rho(0)=\rho_1(0)$. Then $\rho_1\le\hat\rho$: the difference solves the same linear equation with source $\epsilon\rho_1\rho_2\ge0$ (positivity / Feynman–Kac).
   - Let $\rho^+$ solve $\partial_t\rho^+=\Delta\rho^+-\nabla\cdot(\rho^+\nabla H_+)$ with $\rho^+(0)=\rho_1(0)$.
   - Prop 4.2 [lemma:FP_comparison] (l. 1154), with $u_1=\rho^+$, $H_1=H_+$, $u_2=\hat\rho$ and $H_2=\Phi$ radial, applies because $\partial_rH_2\ge\partial_rH_1$ and the data are equal. It gives $\int_{B_r}\hat\rho(t)\le\int_{B_r}\rho^+(t)$ for all $r,t$.
   - Independent proof: the radial parts satisfy $dR^{(i)}=(1/R^{(i)}+\beta_i)dt+\sqrt2dW$ with $\beta_1=H_+'\le\beta_2=\partial_r\Phi$, both smooth on $(0,\infty)$. The 1D pathwise comparison theorem (Ikeda–Watanabe Ch. VI Thm 1.1; Revuz–Yor Ch. IX §3), localized to $[\varepsilon,1/\varepsilon]$ (neither process hits 0), gives $R^{(1)}\le R^{(2)}$.
3. **Consumption.** Since $\rho_2\le\theta\mathbf 1_{B_{R_\eta}}$,
$$m_2(0)-m_2(t)=\epsilon\iint\rho_1\rho_2\le\epsilon\theta\int_0^t\!\!\int_{B_{R_\eta}}\rho^+.$$
   By Lemma 1 (for $\nabla H_+$, which is bounded and Lipschitz), $\int_{B_{R_\eta}}\rho^+(s)\le M_0\sup_{|y|\ge L/2}\mathbb P_y(T_{R_\eta}\le s)$, and this is nondecreasing in $s$. This gives (B1).
4. **BESQ hitting times.**
   - For $r\ge R_\eta$, $H_+'=-\gamma\|\eta\|_1/(2\pi r)=-2\nu/r$, so up to $T_{R_\eta}$, $Y=R^2/2$ solves $dY=(2-2\nu)dt+2\sqrt Y\,dW$. Continue it as the (Yamada–Watanabe) solution up to its hitting time $T_0$ of 0.
   - For $\lambda,s>0$, $M_t=(1+2\lambda(s-t))^{\nu-1}\exp\!\big(-\lambda Y_t/(1+2\lambda(s-t))\big)$ is a bounded martingale on $[0,s\wedge T_0]$: the generator is $2y\partial_{yy}+(2-2\nu)\partial_y$, and the exponent $\nu-1$ is forced. Also $M_{T_0}\ge1$.
   - Optional stopping and optimisation over λ give $\mathbb P_{y_0}(T_0\le s)\le e^{-(\nu-1)\mathsf h(y_0/(2s(\nu-1)))}$ when $y_0\ge2s(\nu-1)$.
   - $\mathbb E_{y_\eta}T_0\le y_\eta/(2\nu-2)$, where $y_\eta=R_\eta^2/2$.
   - The strong Markov property at $T_{y_\eta}$ and Markov's inequality give $\mathbb P(T_{y_\eta}\le s)\le2\,\mathbb P(T_0\le s+s')$.
   - With $y_0\ge L^2/8$, this proves (B2).
5. **(B3).** Let $t=L^2/(100\gamma)$.
   - $\nu-1\ge\gamma/5$, so $s'\le t$.
   - Hence $u\ge3.125\gamma/(\nu-1)\ge10.33$.
   - $n\mapsto n\,\mathsf h(3.125\gamma/n)$ is decreasing and $\nu-1\le0.3025\gamma$, so $(\nu-1)\mathsf h(u)\ge0.3025\gamma\,\mathsf h(10.33)\ge2.116\gamma$.
   - So $m_2(0)-m_2(t)\le2\epsilon\theta M_0\frac{L^2}{100\gamma}e^{-2.116\gamma}<\pi\theta/2$.
6. **(B4).** Let $t=L^2/(64\Lambda)$.
   - $s'\le t$ by hypothesis.
   - $u\ge2\Lambda/(\nu-1)\ge6$, and $\mathsf h(u)\ge u/2$ for $u\ge6$, so $(\nu-1)\mathsf h(u)\ge\Lambda$.
   - Hence $m_2(0)-m_2(t)\le\frac{2\epsilon\theta M_0L^2e^{-\Lambda}}{64\Lambda}\le\frac{\theta}{32\Lambda}<\frac{\pi\theta}2$.
   - Finally $3(\nu-1)\le0.91\gamma$. ∎

The arithmetic constant $2.116$ is re-checked in `code_A/check_constants.py`.

**Corollary B′ (sharpness of Thm 1.1).** [proved, given Thm 1.1 of the paper]
- Assume (S) with $\operatorname{supp}\rho_1(\cdot,0)\subset\{L/2\le|x|\le L\}$, which makes (1.5) [oct714] hold.
- Assume the hypotheses of Thm 1.1: $\chi\gamma/\epsilon\ge c$, and (1.6) [oct702] with $B=B(c)$.
- Assume also $\gamma\ge20$, $L^2\ge303$ and $\epsilon M_0L^2/\gamma<25\pi e^{2.11\gamma}$.

Then $L^2/(100\gamma)<\tau_C\le C(L^2/\gamma+\log\gamma)$. If also $L^2\ge\gamma\log\gamma$, then $\tau_C\asymp L^2/\gamma$.

The regime is nonempty for every large γ. Example: $\theta=\chi=\gamma^{1/2}$, $\epsilon=1$, $M_0=B\gamma$ and $\max(303,\gamma\log\gamma)\le L^2<78e^{2.11\gamma}/B$. So the belief at l. 510 ("sharp up to a logarithmic in γ correction") holds on this regime, with the log needed only additively.

**Remark (second half of the belief, l. 515).** (B4) gives $\tau_C\gtrsim L^2/\log(2+\epsilon M_0L^2)$ whenever $\gamma\lesssim\log(\epsilon M_0L^2)$. This has the same form as the paper's $\tau_D\gtrsim L^2/\log(\epsilon M_0)$, up to the factor $L^2$ inside the log. So in the radial setting, chemotaxis cannot push $\tau_C$ below that scale unless $\gamma\gtrsim\log(\epsilon M_0L^2)$ [proved]. The matching upper bound for $\tau_D$ is only heuristic in the paper (§2, (2.5)–(2.6)).

**Non-radial data.** [failed] Step 2 needs $\rho_2(t)$ to be radial. For non-radial $\rho_1(0)$, the radial component of $\nabla\Phi$ at a point can exceed $|H_+'|$ (mass concentrated near the point), and Prop 4.2 only compares in the other direction.

## 8. Sharp rates (conjectural) and the upper-bound gap

**8.1 Boundary-source model** (heuristic derivation; not a claim).
- After arrival at $r=1$, the particle reaches the rim within $O(\gamma^{-1}\log\gamma)$ (Lemma 5). It then diffuses in the plateau; the outer layer, of width $\sim\gamma^{-1/2}$ with $H\approx H(r_1)-\gamma(r-r_1)^2/2$, acts as a reflecting wall.
- The arrival law is $J(s,\theta')\approx g_\sigma(s-T)\varphi_V(\theta')$, where:
  - $g_\sigma$ is the $N(T,\sigma^2)$ density with $\sigma^2=8T^2/\gamma$ (Lemma 2b);
  - $\varphi_V$ is the $N(0,V)$ density with $V=\frac4\gamma\log\ell^2$ (Lemma 2c).
- Locally, the Neumann kernel between boundary points is $2(4\pi u)^{-1}e^{-d^2/4u}$. This gives:
  - **point data:** $\rho(r_1,t)\approx\int g_\sigma(t-u)\frac{1}{2\pi u}\big(1+\frac{r_1^2V}{2u}\big)^{-1/2}du$. The maximum is $\approx\frac{\gamma^{1/2}}{2\pi\sqrt{2\pi}\sqrt8\,T}\big[\log\frac{\sigma}{r_1^2V}+O(1)\big]\sim\frac{\gamma^{1/2}\log\gamma}{16\pi^{3/2}T}$.
  - **ring data:** $\rho(r_1,t)\approx\frac{1}{2\pi r_1}\int g_\sigma(t-u)(\pi u)^{-1/2}du$. The maximum is $\frac{\max F}{2^{5/4}\pi^{3/2}}\gamma^{1/4}T^{-1/2}=0.0771\,\gamma^{1/4}T^{-1/2}$, with $F(\tau)=\int_0^\infty\phi(\tau-v)v^{-1/2}dv$ and $\max F=1.0211$.

**8.2 Numerics** [numerical] (`code_A/RESULTS.txt`). The hybrid scheme uses the exact far-field BESQ arrival law and an inner finite-volume solve with Fourier modes. It agrees with a full-domain solve to ≤ 0.2%, and is converged to 4 digits under grid and time-step refinement.

| γ | equilibrium max | ring peak | ring/γ^{1/4} | point peak | point/γ^{1/2} |
|---|---|---|---|---|---|
| 1e3 | 0.570 | 0.589 | 0.105 | 2.77 | 0.088 |
| 1e4 | 0.615 | 0.884 | 0.088 | 10.2 | 0.102 |
| 1e5 | 0.630 | 1.474 | 0.083 | 38.0 | 0.120 |
| 1e6 | 0.634 | 2.536 | 0.080 | 140.3 | 0.140 |

- The ring constant approaches the model value 0.0771.
- The point peaks match $\gamma^{1/2}(\log\frac{\sigma}{r_1^2V}+1.64)/44.5$ within 3%. The $\log$ prefactor converges very slowly, so a local power fit gives the misleading exponent ≈ 0.57.
- T-dependence (γ = 1e5, T = 1, 4, 16): point peak·T/γ^{1/2} = 0.120, 0.152, 0.190 against model values 0.120, 0.150, 0.179. The ring peak decreases like $T^{-1/2}$ until it reaches the equilibrium level.

**Conjecture D.**
- $N(\gamma,1)=(c_*+o(1))\gamma^{1/2}\log\gamma$ with $c_*=(16\pi^{3/2})^{-1}$;
- $N_{\rm rad}(\gamma,1)=(0.0771+o(1))\gamma^{1/4}$;
- more generally, for $1\le T\ll\gamma^{1/2}$, $\sup_{t\ge T}\|P_t\|_{1\to\infty}\asymp\gamma^{1/2}T^{-1}\log(\gamma T^2)$ and the radial analogue is $\asymp\gamma^{1/4}T^{-1/2}$.

Known bounds: $\gamma^{1/2}\lesssim N\lesssim\gamma$ and $\gamma^{1/4}\lesssim N_{\rm rad}\lesssim\gamma$ (Thm A; Thm 3.1).

**8.3 Upper-bound programme (main remaining gap).** For radial data and $r<1$, the first-passage decomposition gives $q_t(r_0,r)=\int\mathbb P_{r_0}(T_1\in ds)\,q_{t-s}(1,r)$ ($q$ = radial density). Then $N_{\rm rad}(\gamma,1)\le C\gamma^{1/4}$ would follow [conditional on E1′, E2, E3] from the lemmas below. One splits $u=t-s$ at $u\approx\gamma^{-1/2}$ and uses $\int_0^a\!u^{-1/2}\cdot\gamma^{1/2}du+a^{-1/2}\lesssim\gamma^{1/4}$.

- **(E1)** [proved] Let $\gamma\ge32$. Uniformly in $r_0>1$ and for $s,\eta>0$,
$$\mathbb P_{r_0}(T_1\in[s,s+\eta])\le\frac2s\sqrt{\frac\nu{2\pi}}\Big(\eta+\frac{1}{\sqrt2(\nu-1)\sqrt{\nu-2}}\Big),\qquad\nu=\gamma/8.$$
  *Proof.*
  1. **The law of $T_0$.** For $r\ge1$, (4.11) gives $H'=-\gamma/(4r)=-2\nu/r$. So up to $T_1$, $Y=R^2/2$ solves $dY=(2-2\nu)dt+2\sqrt Y\,dW$. Continue $Y$ as in §7, Step 4, up to its hitting time $T_0$ of 0; then $T_0\overset d=y_0/(2\Gamma_\nu)$ with $y_0=r_0^2/2$. The martingale $M$ of §7, Step 4, uses only this SDE, so it applies with $\nu=\gamma/8$. Let $\lambda\to\infty$ in $\mathbb E[M_{T_0\wedge s}]=M_0$ after dividing by $(2\lambda)^{\nu-1}$ (dominated convergence; the term on $\{T_0>s\}$ is at most $(2\lambda)^{1-\nu}\to0$). This gives
$$\mathbb E(s-T_0)_+^{\nu-1}=s^{\nu-1}e^{-y_0/(2s)}\quad\text{for all }s>0 .$$
     The left side is a Riemann–Liouville integral of the law of $T_0$, and its Laplace transform is $\Gamma(\nu)\lambda^{-\nu}\mathbb Ee^{-\lambda T_0}$, so it determines the law. The law $y_0/(2\Gamma_\nu)$ satisfies the same identity (substitute $x=y_0/(2s)+z$). This agrees with Göing-Jaeschke–Yor, Bernoulli 9 (2003).
  2. **Deconvolution.** Write $T_0=T_1+S$ with $S\perp T_1$ (strong Markov) and $S\overset d=1/(4\Gamma_\nu)$.
     - $\mathbb ES=\frac1{4(\nu-1)}$ and $\mathrm{sd}\,S=\frac1{4(\nu-1)\sqrt{\nu-2}}$.
     - Let $J=[\mathbb ES-\sqrt2\,\mathrm{sd}\,S,\ \mathbb ES+\sqrt2\,\mathrm{sd}\,S]$. By Chebyshev, $\mathbb P(S\in J)\ge\frac12$.
     - $J\subset[0,\infty)$ because $\nu\ge4$. Hence $I+J\subset[s,\infty)$ for $I=[s,s+\eta]$, and $\lvert I+J\rvert=\eta+\frac{1}{\sqrt2(\nu-1)\sqrt{\nu-2}}$.
     - Independence gives $\mathbb P(T_1\in I)\le2\,\mathbb P(T_0\in I+J)$.
  3. **Density bound.** With $g_\nu$ the Gamma($\nu$) density, $f_{T_0}(s')=x g_\nu(x)/s'$ where $x=y_0/(2s')$. So $f_{T_0}(s')\le\sup_x x g_\nu(x)/s'=\nu^\nu e^{-\nu}/(\Gamma(\nu)s')\le\sqrt{\nu/2\pi}/s'$, by Stirling's lower bound $\Gamma(\nu)\ge\sqrt{2\pi}\nu^{\nu-1/2}e^{-\nu}$. Integrate over $I+J\subset[s,\infty)$.
- **(E1′)** [to prove; sketch] The pointwise bound $\sup_{s\ge1/4}f_{T_1}(s)\le C\gamma^{1/2}$. Write $f_{T_1}$ as the flux through $r=1$ and bound the in-transit density by the explicit BESQ$^{2-2\nu}$ kernel killed at 0, $\frac1{2t}(y/x)^{-\nu/2}e^{-(x+y)/2t}I_\nu(\sqrt{xy}/t)\lesssim(t\sqrt\nu)^{-1}$.
- **(E2)** [to prove — the key missing lemma] A γ-uniform kernel bound for the radial diffusion started in $\bar B_1$:
$$\sup_{r\ge r_1/2}q_u(r_0,r)\le C\big(u^{-1/2}+\gamma^{1/2}\mathbf 1_{u\le C_0\gamma^{-1}\log\gamma}+1\big).$$
  This reduces to the on-diagonal rim bound $q_u(r_1,r_1)\le Cu^{-1/2}$, using symmetry with respect to the speed measure $m=re^H$, for which $m(r)/m(r_1)\le1$ on $(0,r_1]$.
  - Carlen–Loss, Nash with weight $e^H$, and doubling+Poincaré criteria all fail uniformly in γ, because $m$ is not uniformly doubling in the annulus.
  - A localized argument at the rim is needed, e.g. a time change onto $[0,r_1]$ (trace process = BES(2) reflected at $r_1$) plus control of the time spent outside.
- **(E3)** [to prove; sketch] A γ-free bound on the not-yet-arrived density for $r\ge1$, $t\ge1/2$. It should follow from the same explicit kernel.

The general-data analogue needs (E2) in 2D, together with the angular law of the arrivals. It would give $N(\gamma,1)\lesssim\gamma^{1/2}\log\gamma$ via $\int J\cdot\min(u^{-1},(Vu)^{-1/2})du$ [conditional on a 2D version of E2, E1′, E3 and an angular arrival-law bound].

## 9. Claims ledger

| id | claim | tag |
|---|---|---|
| L1 | FP solution = law of SDE; (1.1) | [proved] (standard duality argument; Schauder theory and FPK uniqueness cited) |
| L2 | arrival moments (a)–(c) | [proved]; MC [numerical] |
| L3, L4 | drawdown / drawup bounds | [proved] |
| L5 | capture at the rim (4.1)–(4.2) | [proved] |
| C1 | Thm A1: $\|\rho(t_*)\|_\infty\ge2.4\cdot10^{-4}\gamma^{1/2}/T$ ($\gamma\ge10^8$, $1\le T\le10^{-4}\gamma^{1/2}$) ⇒ Q2(a) false | [proved] |
| C2 | Thm A2: radial $\ge4.4\cdot10^{-3}\gamma^{1/4}T^{-1/2}$ | [proved] |
| C3 | Cor A3: γ-free bounds only for $t\gtrsim\gamma^{1/2}$ | [proved] |
| C4 | Prop C: interior bound $40\delta^{-2}$ | [proved] |
| C5 | Thm B (B1)–(B4) | [proved] (Prop 4.2 cited and independently re-proved by SDE comparison) |
| C6 | Cor B′: τ_C ≍ L²/γ on a nonempty regime of Thm 1.1 | [proved] (lower bound: Thm B; upper bound: the paper's Thm 1.1, cited) |
| C7 | Cor A4: Remark 6.3 route keeps log γ | [proved] (L^∞ form); [numerical] (sharp-$I_1$ form) |
| C8 | Conjecture D (γ^{1/2}log γ general, 0.0771γ^{1/4} radial) | [numerical] (the §8.1 model is a heuristic, not a claim) |
| C9 | (E1) arrival-window bound ($\gamma\ge32$) | [proved] (law of $T_0$ derived in the proof) |
| C10 | matching upper bounds | [to prove]; the reduction is [conditional on E1′, E2, E3], with E2 the key missing lemma |
| C11 | Q1 for non-radial data | [failed] (comparison method); the question is [to prove] |
| C12 | Q2(b): γ-free delay $t_1$ by another route | [to prove] |

## 10. References used (hypotheses checked where used)
- Kiselev–Nazarov–Ryzhik–Yao, arXiv:2004.06441: (4.2) [eq:div_thm], Prop 4.2 [lemma:FP_comparison] (radial $H_2$, $\partial_rH_2\ge\max_\phi\partial_rH_1$, ordered data), Thm 1.1 [main1], Thm 3.1, Thm 6.2 [thm1].
- Revuz–Yor, *Continuous martingales and Brownian motion*, 3rd ed.: Lévy's theorem (Ch. VI), Doob's inequality (Ch. II), comparison and Yamada–Watanabe (Ch. IX), squared Bessel processes (Ch. XI).
- Ikeda–Watanabe, *Stochastic differential equations and diffusion processes*, Ch. VI (comparison theorem).
- Bogachev–Krylov–Röckner–Shaposhnikov, *Fokker–Planck–Kolmogorov equations*, AMS 2015, Ch. 9 (uniqueness).
- Göing-Jaeschke–Yor, A survey and some generalizations of Bessel processes, Bernoulli 9 (2003). The law of $T_0$, used only as a cross-check in (E1); (E1) proves it directly.


## Post-audit fixes (coordinator, 2026-12-06 03:40 PT; from audit_hostile.md)
- Cor A3: add the hypothesis "t_0 ≥ 1, or γ > (K/2.4·10^{−4})²".
- Replace "the bound is γ-free inside |x| < r_1" by: for every fixed δ > 0, sup_{|x| ≤ r_1 − δ} ρ(t,x) ≤ 40δ^{−2}||ρ_0||_1 for t ≥ 1 (Prop C);
  the supremum over the open disk itself equals the global peak numerically.
