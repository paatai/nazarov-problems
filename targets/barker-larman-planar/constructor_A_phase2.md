# Constructor A, phase 2: attack on Lemma L* (N116 = P137-Q5)

Notation as in `constructor_A.md` §1 and §5. We fix $\beta=\pi/4$, so $\rho_0=1$, $\kappa=1$, $A(s)=2\arctan(1+s)-\frac\pi2$, and $R$ is the shift by $\pi/2$.
- We write $u=r_K-1=v+w$, with $v$ $R$-even (modes $\equiv0\bmod4$) and $w$ $R$-odd (modes $\equiv2\bmod4$).
- $K'=R_{\pi/2}K$, and $\Pi_{\rm odd}$ is the projection onto $R$-odd functions.
- $F(u):=\Pi_{\rm odd}\ell_K=\frac12(\ell_K-\ell_{K'})$. By Prop 4, $F(u)=-\frac12\partial_\theta Q(v,w)$, so $F=0\iff Q=0$.

Scripts and outputs are in `code_A/`:
- `rigorous_defect.py` → `coeffs_p1_q4_s4_M32_R3_d0.2_rigorous_N300.txt` (Thm 1) and `hp_gn_coeffs_d{δ}_M{M}_rigorous_N{N}.txt` (Thms 2, 3);
- `hp_gn.py` → `hp_gn_d{δ}.txt` ($M\le128$), `hp_gn_d{δ}_M144-192.txt`, `hp_gn_d{δ}_M160-256.txt` and `hp_gn_d{δ}_M224-256.txt`, and the coefficient files `hp_gn_coeffs_d{δ}_M{M}.txt`. With `--fixedw` it writes `hp_gn_fixedw_d{δ}.txt` and `hp_gn_fixedw_coeffs_*`. `hp_cauchy.py` → `hp_cauchy.txt`;
- `jac_spectrum.py` → `jac_spectrum_d0.2.txt`;
- `jac_spectrum2.py` → `jac_spectrum2_d0.2.txt` and `jac_spectrum2_d0.08_d0.02.txt`;
- `jac_foldfree.py` → `jac_foldfree_d0.2.txt` and `jac_foldfree_d0.08_d0.02.txt`;
- `crosscheck_random.py` → `crosscheck_random.txt`;
- `normal_form_check.py` → `normal_form_check.txt`.

## 0. Outcome

**L\* is not proved.** Neither route closes. The obstruction is precise, and it is not the one I expected in phase 1.

1. [computer-assisted proof, rigorous] **Explicit $\varepsilon$-counterexamples down to $\varepsilon=2.4\cdot10^{-90}$ (Thms 1–3).**
   - Thm 1: $K$ has 17 dyadic cosine coefficients. It is strictly convex, $1.237B\subset K$, its radial gap to $K'$ is at least $0.4002$, and $\sup_\theta|\ell_K-\ell_{K'}|\le4.63\cdot10^{-14}$.
   - Thm 2 uses high-precision bodies with 65 cosine coefficients, certified in 320-bit ball arithmetic, at six values $\delta=0.08$–$0.35$. The defects are $3.3\cdot10^{-57}$ to $1.1\cdot10^{-27}$.
   - Thm 3 uses bodies with 129 cosine coefficients ($M=256$), certified in 512-bit ball arithmetic, at the same six $\delta$. All are strictly convex and inside $1.85B$:
     - $\delta=0.08$: $\varepsilon\le2.44\cdot10^{-90}$, gap $0.15999$, $1.3379B\subset K$;
     - $\delta=0.2$: $\varepsilon\le1.80\cdot10^{-72}$, gap $0.40020$, $1.237B\subset K$;
     - $\delta=0.35$: $\varepsilon\le9.79\cdot10^{-48}$, gap $0.68847$, $1.136B\subset K$.
   - Along the truncation $M=32,\dots,256$ the rigorous defect falls geometrically, from $4.4\cdot10^{-14}$ to $1.8\cdot10^{-72}$ at $\delta=0.2$. It falls at the decay rate of the coefficients, and the coefficient vectors are numerically Cauchy in an analytic norm [numerical].
   - [proved] By compactness (Prop 11), a counterexample pair $(K,R_{\pi/2}K)$ in such a class exists *if and only if* these bodies exist for every $\varepsilon>0$. This is the one-body form of L\*; the body is only known to be convex.
2. [proved] **Exact structure of the linearisation (§2).**
   - $DF=\Pi_{\rm odd}(\Psi'-1)R^*$, a Fourier integral operator with an explicit matrix.
   - Its cokernel consists of the $R$-odd functions invariant under *two* near-identity maps $\psi\approx\mathrm{id}+\kappa w$ and $\psi'\approx\mathrm{id}-\kappa w$. With $w$ frozen (Prop 6) only *one* map appears.
   - At every exact solution the cokernel contains $s=\mathrm{sign}(w)$. This is a fold. It is caused by an area identity at the crossing points, and it is *not* removed by adjoining the scalar equation $v(x_0)=0$.
   - The $G$-form of Prop 5(c) does remove it (Prop 10, [conditional] on (H$_{\rm lin}$)).
3. [numerical] **(H$_{\rm lin}$) holds in $L^2$ and $H^1$ with a uniform constant.**
   - Apart from $\mathrm{sign}(w)$, every singular value of the exact Jacobian is at least about $1.65\delta$, at $\delta=0.02,0.08,0.2$, uniformly up to 1280 target modes.
   - With $w$ frozen (or $v$ frozen) many singular values tend to $0$; this is Prop 6. Jointly, $v$ and $w$ fill the cokernel.
   - The linear problem of the $G$-form has no small singular value in $H^k$, $k=0,\dots,3$. This is $DF$ from $\ker Dc$ to $H_2$. Its minimum is about $2.5\delta$ in $H^1$ and $H^2$ for $\delta\le0.08$, and $0.21$–$0.39$ at $\delta=0.2$.
4. [proved] **No standard radii-polynomial CAP exists for this equation (§3).**
   - $u\mapsto DF(u)$ is not norm-continuous in any fixed space, because of composition operators.
   - Analyticity width is lost by a fixed factor at each step.
   - The tail rows have off-diagonal $\ell^2$-mass close to $1$.
5. [heuristic, with a numerical check] **Normal form (§4b).**
   - $T_\ell^2$ is, to leading order, the time-1 map of $H=\varepsilon\lambda-\varepsilon^3/3$. An exact counterexample is an unsplit separatrix chain through four degenerate equilibria.
   - The natural exponentially small scale of the free problem is therefore $e^{-3\pi/(4\delta^2)}$, not the $e^{-c/\delta}$ of the fixed-$w$ problem. Thm 3 passes it by 38–46 orders of magnitude at $\delta=0.2$–$0.35$.

**Smallest remaining step (§5): L\*$_1$.** We need a tame right inverse for the linearisation of the desingularised map $G(g,w)=Q(wg,w)/w^2$ near the numerical solution. Then a Nash–Moser theorem with explicit constants is required to make it a proof.

Equivalently, by Prop 11, we need any argument that is uniform in the truncation $M$ and shows that the defect infimum over the compact class $\mathcal C$ is $0$, not merely $\le2.4\cdot10^{-90}$.

The evidence for L\* is now very strong but not a proof (§5).

## 1. A rigorous $\varepsilon$-counterexample [computer-assisted proof, rigorous]

**Theorem 1.** Let $c_0,c_2,\dots,c_{32}$ be the 17 binary64 numbers listed in `code_A/coeffs_p1_q4_s4_M32_R3_d0.2_rigorous_N300.txt`. Examples: $c_0=1.4260847721769663$, $c_2=0.2$, $c_4=0.011579814009306607$, $c_{32}=-4.18\cdot10^{-11}$. Let
$\rho(\varphi)=\sum_kc_{2k}\cos2k\varphi$ and $K=\{tu(\varphi):0\le t\le\rho(\varphi)\}$. Then:
- (a) $\min\rho\ge1.23725$, so $B\subset\operatorname{int}K$.
- (b) $\rho^2+2\rho'^2-\rho\rho''\ge0.74095$. So $\partial K$ is an analytic curve of positive curvature, and $K$ is strictly convex.
- (c) $K$ is symmetric in both axes, hence centrally symmetric. Also $\rho(0)-\rho(\pi/2)=0.4002050933\ldots$, so $\|\rho_K-\rho_{R_{\pi/2}K}\|_\infty\ge0.4002$ and $K\ne R_{\pi/2}K$.
- (d) $\sup_\theta|\ell_K(\theta)-\ell_{R_{\pi/2}K}(\theta)|\le4.630\cdot10^{-14}$.

The body is the $\delta=0.2$, $M=32$ solution of phase 1 §7, with odd modes set to $0$. Its $R$-odd part uses the free modes $6,10,14,\dots$

The defect (d) is about 7 orders of magnitude below the fixed-$w$ plateau of the same doubly symmetric class at the same $\delta$, which is $\sup|\ell_K-\ell_{RK}|\approx5.6\cdot10^{-7}$ (§1b) [numerical comparison].
- Here $\delta=c_2$ is the amplitude of $w$ in $\rho$.
- Phase 1's value $1.3\cdot10^{-5}$ belongs to a different family: $w=\delta\sin2\theta$ in the $r$-coordinate, whose $r$-amplitude is $\delta_r\approx\sqrt2\,\delta_\rho$. It should not be compared directly; `audit_hostile.md` §3.3 (F8) makes the same point.

**The same certificate for the other stored $M=32$ solutions** [computer-assisted proof, rigorous]. Settings $N=300$, $s=0.1$, $t=0.25$; full log in `code_A/rigorous_family_M32.txt`.

| $\delta$ | $\min\rho\ge$ | curvature numerator $\ge$ | $\rho(0)-\rho(\pi/2)$ | $\sup\lvert\ell_K-\ell_{RK}\rvert\le$ |
|---|---|---|---|---|
| 0.08 | 1.3379 | 1.4017 | 0.15999 | $8.88\cdot10^{-14}$ |
| 0.12 | 1.3026 | 1.1560 | 0.24000 | $6.04\cdot10^{-15}$ |
| 0.16 | 1.2690 | 0.9375 | 0.32007 | $2.19\cdot10^{-14}$ |
| 0.20 | 1.2372 | 0.7409 | 0.40021 | $4.63\cdot10^{-14}$ |
| 0.25 | 1.2001 | 0.5241 | 0.49943 | $1.79\cdot10^{-12}$ |

For $\delta=0.3$ and $0.35$ the strip condition of Lemma 2 fails, even with $(s,t)=(0.04,0.12)$; their node defects are also only $5.6\cdot10^{-7}$ and $5.0\cdot10^{-11}$. These two double-precision bodies are [failed] / not certified. The refined bodies at $\delta=0.3$ and $0.35$ are certified in §1b (Thm 2).

**Corollary 1** [computer-assisted proof, rigorous]. Let $\omega$ be nondecreasing. Suppose $\|\rho_{K_1}-\rho_{K_2}\|_\infty\le\omega(\|\ell_{K_1}-\ell_{K_2}\|_\infty)$ holds for all centrally symmetric analytic convex $K_1,K_2\supset1.2B$ with curvature numerator at least $0.5$. Then $\omega(6.04\cdot10^{-15})\ge0.2400$ (from $\delta=0.12$), and $\omega(4.63\cdot10^{-14})\ge0.4002$ (from $\delta=0.2$).
- For $\omega(\varepsilon)=C\varepsilon$ this forces $C\ge3.9\cdot10^{13}$.
- For $\omega(\varepsilon)=C\varepsilon^{1/2}$ it forces $C\ge3.0\cdot10^6$.

So if (BL) is true, its stability modulus near $\sqrt2B$ is extremely weak. Corollary 2 (§1b) improves the linear constant by 75 orders of magnitude.

**Method.** The computation uses arb/acb ball arithmetic (python-flint 0.9) at 128 bits, with all rounding outward. It runs in about 1 s.
- (a)–(c) come from enclosures of $\rho,\rho',\rho''$ on 4000 intervals covering $[0,\pi/2]$; symmetry gives the rest.
- For (d), the line $L_\theta$ meets $\partial K$ at polar angles $a(\theta)<\theta<b(\theta)$. These solve $\rho(\varphi)\cos(\varphi-\theta)=1$, with $\theta-a,\ b-\theta\in(0,\frac\pi2)$; by convexity they are unique on each side. Then
$\ell_K(\theta)=\tan(\theta-a)+\tan(b-\theta)$ and $\ell_{K'}(\theta)=\ell_K(\theta+\frac\pi2)$.
  - $D:=\ell_K-\ell_{K'}$ is $\pi$-periodic.
  - (d1) At $n=601$ nodes $\theta_j=\pi j/n$, interval Newton is applied on balls of radius $2^{-90}$, with $\theta_j$ enclosed as balls; inclusion succeeded at every node. This gives $\max_j|D(\theta_j)|\le5.5898\cdot10^{-15}$.
  - (d2) Lemma 2 below gives $\sup|D|\le M=5.3424$ on $|\operatorname{Im}\theta|\le s=0.1$.
  - (d3) Lemma 1 below applies to $f(t)=D(t/2)$ with $s'=2s=0.2$ and $N=300$. The Lebesgue factor is $2+H_{300}\le8.2827$ and the aliasing tail is at most $8.5\cdot10^{-25}$. So $\sup|D|\le8.2827\cdot5.5898\cdot10^{-15}+8.5\cdot10^{-25}\le4.630\cdot10^{-14}$.

**Lemma 1** (trigonometric interpolation) [proved]. Let $f$ be $2\pi$-periodic, holomorphic on $|\operatorname{Im}t|<s'$, continuous on the closed strip, with $|f|\le M$ there. Let $n=2N+1$ and $t_j=2\pi j/n$. Then
$$\|f\|_\infty\le(2+H_N)\max_j|f(t_j)|+\frac{4Me^{-s'(N+1)}}{1-e^{-s'}}.$$

*Proof.*
- Let $I_nf=\sum_jf(t_j)L_j$ be the interpolant in $\mathrm{span}\{e^{ikt}\}_{|k|\le N}$.
- Aliasing gives $\|f-I_nf\|_\infty\le2\sum_{|k|>N}|\hat f_k|$. Contour shift gives $|\hat f_k|\le Me^{-s'|k|}$. Together these give the second term.
- For the first term, $L_j(t)=\frac{\sin(n\tau/2)}{n\sin(\tau/2)}$ with $\tau=t-t_j$. So $|L_j|\le1$, and $|L_j|\le\pi/(n|\tau|)$ for $|\tau|\le\pi$.
- For fixed $t$, the two nodes nearest to $t$ contribute at most $2$. The others lie at distance at least $kh$ ($h=2\pi/n$) on either side, for $k=1,\dots,N$. Each contributes at most $1/(2k)$, so they contribute at most $H_N$ in total. ∎

**Lemma 2** (continuation of the chord endpoints) [proved]. Let $\alpha=\arccos(1/\rho)$ (principal branch) and $U=\{|\operatorname{Im}\varphi|\le t\}$. Assume that on $U$:
- $|\rho|>1$ and $\operatorname{Re}(1-\rho^{-2})>0$;
- $\lambda:=\sup_U|\alpha'|<1$;
- $s+\sup_U|\operatorname{Im}\alpha|\le t$.

Then for every $|\operatorname{Im}\theta|\le s$, the maps $\varphi\mapsto\theta\mp\alpha(\varphi)$ send $U$ into $U$ and are $\lambda$-contractions. Their fixed points $a(\theta),b(\theta)$ are holomorphic in $\theta$, and for real $\theta$ they are the geometric endpoints, since $\theta-a=\alpha(a)$. Moreover $\ell_K=E(a)+E(b)$ with $E=\rho\sqrt{1-\rho^{-2}}$ ($=\tan\alpha$ on $\mathbb R$). Hence $|D|\le4\sup_U|E|$ on $|\operatorname{Im}\theta|\le s$.

*Verified* with $t=0.25$ on $300\times48$ boxes:
- $|\rho|\ge1.2164$ and $\operatorname{Re}(1-\rho^{-2})\ge0.3241$;
- $\lambda\le0.35302$ and $\sup|\operatorname{Im}\alpha|\le0.09725$;
- $\sup|E|\le1.3356$.

*Proof.* $U$ is convex and closed, the maps are holomorphic, and their derivative is bounded by $\lambda$. Iterates of a holomorphic family converge uniformly. Real $\theta$ preserves $\mathbb R\cap U$, so the fixed point is real and equals the geometric root. ∎

*What Theorem 1 does not give.* It does not give an exact solution. A Newton–Kantorovich upgrade is impossible for structural reasons (§3), not for lack of accuracy.

## 1b. High-precision refinement: defects down to $2.4\cdot10^{-90}$

**Theorem 2** [computer-assisted proof, rigorous]. For $\delta\in\{0.08,0.12,0.2,0.25,0.3,0.35\}$, let $K_\delta$ have $\rho=\sum_{k\ \rm even\le128}c_k\cos k\varphi$, where $c_k$ are the 65 decimal numbers in `code_A/hp_gn_coeffs_d{δ}_M128.txt`. They have 92 significant digits, and $c_2=\mathrm{fl}(\delta)$ exactly. Then $K_\delta$ is centrally symmetric and strictly convex, with:

| $\delta$ | $\min\rho\ge$ | $\max\rho\le\sum\lvert c_k\rvert\le$ | curvature numerator $\ge$ | $\rho(0)-\rho(\pi/2)$ | $\sup_\theta\lvert\ell_K-\ell_{RK}\rvert\le$ |
|---|---|---|---|---|---|
| 0.08 | 1.33797 | 1.4980 | 1.40171 | $0.1599901572\ldots$ | $3.29\cdot10^{-57}$ |
| 0.12 | 1.30264 | 1.5428 | 1.15606 | $0.2399952324\ldots$ | $3.30\cdot10^{-55}$ |
| 0.20 | 1.23725 | 1.6381 | 0.74095 | $0.4002050403\ldots$ | $9.42\cdot10^{-43}$ |
| 0.25 | 1.20012 | 1.7022 | 0.52416 | $0.4994311627\ldots$ | $2.15\cdot10^{-33}$ |
| 0.30 | 1.16926 | 1.7741 | 0.51273 | $0.5884319420\ldots$ | $1.77\cdot10^{-34}$ |
| 0.35 | 1.13634 | 1.8444 | 0.30593 | $0.6884655233\ldots$ | $1.11\cdot10^{-27}$ |

The method is exactly that of Thm 1, with these changes:
- 320-bit balls, and interval Newton on balls of radius $2^{-282}$.
- The parameters $N$, $(s,t)$ and the verified bounds of Lemma 2 are:

  | $\delta$ | $N$ | $(s,t)$ | $\lambda\le$ | $\sup\lvert\operatorname{Im}\alpha\rvert\le$ | aliasing tail $\le$ |
  |---|---|---|---|---|---|
  | 0.08 | 480 | $(0.15,0.25)$ | 0.131 | 0.042 | $1.6\cdot10^{-61}$ |
  | 0.12 | 480 | $(0.15,0.25)$ | 0.200 | 0.060 | $1.6\cdot10^{-61}$ |
  | 0.2 | 380 | $(0.15,0.25)$ | 0.3531 | 0.0973 | $1.9\cdot10^{-48}$ |
  | 0.25 | 440 | $(0.1,0.25)$ | 0.4797 | 0.1245 | $6.3\cdot10^{-37}$ |
  | 0.3 | 1100 | $(0.04,0.15)$ | 0.5346 | 0.1044 | $1.8\cdot10^{-36}$ |
  | 0.35 | 1900 | $(0.02,0.15)$ | 0.6363 | 0.1236 | $6.0\cdot10^{-31}$ |

- First tries that fail the condition $s+\sup|\operatorname{Im}\alpha|\le t$: $(s,t)=(0.05,0.15)$ at $\delta=0.3$ (by 0.004), and $(0.03,0.15)$ at $\delta=0.35$ (by 0.004).
- This supersedes the "[failed]" entries for $\delta=0.3,0.35$ in §1, which used the double-precision $M=32$ bodies.

Logs: `code_A/hp_gn_coeffs_d{δ}_M128_rigorous_N{N}.txt`. Each run takes 8–25 s.

**Theorem 3** [computer-assisted proof, rigorous]. The same statement holds for the bodies with 129 cosine coefficients, $k\le256$, in `code_A/hp_gn_coeffs_d{δ}_M256.txt` (148 significant digits, $c_2=\mathrm{fl}(\delta)$).
- Columns 2–5 of the Thm 2 table hold unchanged: $\min\rho$, $\sum|c_k|$, curvature numerator and $\rho(0)-\rho(\pi/2)$ agree to all printed digits.
- The defects are much smaller. The certificate uses 512-bit balls and interval Newton on balls of radius $2^{-474}$:

| $\delta$ | $N$ | $(s,t)$ | $\lambda\le$ | $\sup\lvert\operatorname{Im}\alpha\rvert\le$ | aliasing tail $\le$ | $\sup_\theta\lvert\ell_K-\ell_{RK}\rvert\le$ |
|---|---|---|---|---|---|---|
| 0.08 | 600 | $(0.2,0.25)$ | 0.1306 | 0.0417 | $2.2\cdot10^{-103}$ | $2.44\cdot10^{-90}$ |
| 0.12 | 600 | $(0.18,0.25)$ | 0.2000 | 0.0596 | $6.9\cdot10^{-93}$ | $2.79\cdot10^{-86}$ |
| 0.20 | 700 | $(0.15,0.25)$ | 0.3531 | 0.0973 | $3.9\cdot10^{-90}$ | $1.80\cdot10^{-72}$ |
| 0.25 | 700 | $(0.12,0.25)$ | 0.4797 | 0.1245 | $9.2\cdot10^{-72}$ | $1.82\cdot10^{-59}$ |
| 0.30 | 1800 | $(0.04,0.15)$ | 0.5346 | 0.1044 | $8.2\cdot10^{-61}$ | $2.87\cdot10^{-56}$ |
| 0.35 | 3000 | $(0.02,0.15)$ | 0.6363 | 0.1236 | $4.7\cdot10^{-50}$ | $9.79\cdot10^{-48}$ |

- The Lebesgue factors $2+H_N$ are $8.98$, $9.13$, $10.08$ and $10.59$ for $N=600,700,1800,3000$.
- Logs: `code_A/hp_gn_coeffs_d{δ}_M256_rigorous_N{N}.txt`. Each run takes 24–124 s.
- [numerical cross-check] `crosscheck_random.py` → `crosscheck_random.txt` evaluates $|\ell_K-\ell_{RK}|$ at 400 random $\theta$ per body, off the nodes, in 512-bit arithmetic with $\theta+\pi/2$ formed in ball arithmetic.
  - The maxima are $2.7\cdot10^{-91}$, $3.1\cdot10^{-87}$, $2.0\cdot10^{-73}$, $2.0\cdot10^{-60}$, $2.8\cdot10^{-57}$ and $9.2\cdot10^{-49}$.
  - These equal the node maxima to within 2%, and lie below the certified bounds by the Lebesgue factor ($9$–$11$).

**Rigorous defects along the truncation sequence** [computer-assisted proof, rigorous for each entry]. Bodies `hp_gn_coeffs_d{δ}_M{M}.txt`, with $(s,t)$ as in Thm 3.
- $\delta=0.2$: $N=380$ at 320 bits for $M\le128$, $N=600$ at 400 bits for $M=192$, $N=700$ at 512 bits otherwise.
- $\delta=0.3$: $N=1100$ at 320 bits for $M=128$, $N=1600$ at 400 bits for $M=192$, $N=1800$ at 512 bits otherwise.

| $M$ | 32 | 48 | 64 | 80 | 96 | 112 | 128 |
|---|---|---|---|---|---|---|---|
| $\delta=0.2$: $\sup\lvert\ell_K-\ell_{RK}\rvert\le$ | $4.39\cdot10^{-14}$ | $4.96\cdot10^{-19}$ | $9.98\cdot10^{-25}$ | $3.77\cdot10^{-30}$ | $3.81\cdot10^{-34}$ | $4.60\cdot10^{-39}$ | $9.42\cdot10^{-43}$ |
| $\delta=0.3$: $\sup\lvert\ell_K-\ell_{RK}\rvert\le$ | | | | | | | $1.77\cdot10^{-34}$ |

| $M$ | 144 | 160 | 176 | 192 | 224 | 256 |
|---|---|---|---|---|---|---|
| $\delta=0.2$: $\sup\lvert\ell_K-\ell_{RK}\rvert\le$ | $2.12\cdot10^{-50}$ | $3.96\cdot10^{-52}$ | $1.35\cdot10^{-56}$ | $1.32\cdot10^{-59}$ | $2.89\cdot10^{-64}$ | $1.80\cdot10^{-72}$ |
| $\delta=0.3$: $\sup\lvert\ell_K-\ell_{RK}\rvert\le$ | $8.77\cdot10^{-39}$ | $4.96\cdot10^{-41}$ | $2.87\cdot10^{-45}$ | $3.42\cdot10^{-47}$ | $7.05\cdot10^{-53}$ | $2.87\cdot10^{-56}$ |

**How the bodies were found** [numerical]. `code_A/hp_gn.py` runs Levenberg–Marquardt in 320-bit arithmetic.
- The unknowns are $c_0,c_4,\dots,c_M$, with $c_2=\delta$ fixed.
- The equations are all coefficients $\hat\ell_{m'}$, $m'\equiv2\bmod4$, $m'\le4M$.
- The Jacobian is exact: $\partial\ell(\theta)/\partial c_k=\rho(a)\cos(ka)/g_\varphi(a)-\rho(b)\cos(kb)/g_\varphi(b)$, by implicit differentiation of $\rho(\varphi)\cos(\varphi-\theta)=1$.
- Each $M$ is started from the previous one, padded with zeros. Outputs: `hp_gn_d{δ}.txt`.
- For $M>128$ the runs restart from the stored $M=128$ coefficients, or from $M=192$ for $\delta=0.2,0.3$ at $M=224,256$. They use 400 bits ($\delta=0.2,0.3$, $M\le192$) or 512 bits, and each $M$ takes under a minute. Outputs: `hp_gn_d{δ}_M144-192.txt`, `hp_gn_d{δ}_M160-256.txt` and `hp_gn_d{δ}_M224-256.txt`.

Observations:
- The truncated Jacobian is nearly singular ($\sigma_{\min}\approx10^{-12}$ to $10^{-29}$, the kernel of Prop 7 seen in $\rho$-coordinates). Plain Gauss–Newton diverges and damping is essential. This is consistent with the erratic phase-1 runs.
- Fine-grid sup of $|\ell_K-\ell_{RK}|/2$, for $M=32,48,64,80,96,112,128$, then for larger $M$:
  - $\delta=0.2$: $2.6\cdot10^{-15}$, $2.9\cdot10^{-20}$, $5.9\cdot10^{-26}$, $2.2\cdot10^{-31}$, $2.2\cdot10^{-35}$, $2.7\cdot10^{-40}$, $5.5\cdot10^{-44}$. Then $1.2\cdot10^{-51}$, $2.2\cdot10^{-53}$, $7.4\cdot10^{-58}$, $7.4\cdot10^{-61}$, $1.6\cdot10^{-65}$, $9.8\cdot10^{-74}$ for $M=144,160,176,192,224,256$. This is about $e^{-0.6M}$ overall.
  - $\delta=0.12$: $7.1\cdot10^{-19}$, $6.0\cdot10^{-27}$, $2.6\cdot10^{-33}$, $4.0\cdot10^{-39}$, $4.4\cdot10^{-46}$, $1.1\cdot10^{-51}$, $1.9\cdot10^{-56}$. Then $7.4\cdot10^{-67}$, $8.6\cdot10^{-73}$, $7.0\cdot10^{-82}$, $1.6\cdot10^{-87}$ for $M=160,192,224,256$.
  - $\delta=0.08$: $7.4\cdot10^{-20}$, $4.3\cdot10^{-27}$, $3.1\cdot10^{-32}$, $2.1\cdot10^{-37}$, $3.9\cdot10^{-46}$, $2.6\cdot10^{-48}$, $1.9\cdot10^{-58}$. Then $2.0\cdot10^{-63}$, $1.9\cdot10^{-73}$, $4.4\cdot10^{-81}$, $1.4\cdot10^{-91}$.
  - $\delta=0.25$: $6.3\cdot10^{-14}$, $1.8\cdot10^{-16}$, $2.2\cdot10^{-20}$, $2.7\cdot10^{-24}$, $7.9\cdot10^{-28}$, $2.7\cdot10^{-31}$, $1.2\cdot10^{-34}$. Then $5.3\cdot10^{-41}$, $2.1\cdot10^{-48}$, $4.0\cdot10^{-54}$, $1.0\cdot10^{-60}$.
  - $\delta=0.3$: $3.8\cdot10^{-13}$, $2.4\cdot10^{-17}$, $5.1\cdot10^{-20}$, $2.7\cdot10^{-25}$, $9.3\cdot10^{-29}$, $4.7\cdot10^{-33}$, $9.1\cdot10^{-36}$. Then $4.3\cdot10^{-40}$, $2.5\cdot10^{-42}$, $1.4\cdot10^{-46}$, $1.7\cdot10^{-48}$, $3.5\cdot10^{-54}$, $1.4\cdot10^{-57}$ for $M=144,\dots,256$. Phase 1, in double precision at $M=32$, reached only $5.6\cdot10^{-7}$.
  - $\delta=0.35$: $2.3\cdot10^{-11}$, $6.5\cdot10^{-13}$, $1.4\cdot10^{-16}$, $8.5\cdot10^{-19}$, $6.4\cdot10^{-23}$, $1.0\cdot10^{-25}$, $5.5\cdot10^{-29}$. Then $2.5\cdot10^{-35}$, $7.9\cdot10^{-42}$, $4.9\cdot10^{-45}$, $4.6\cdot10^{-49}$ for $M=160,\dots,256$.
    - Here the chord ends must be started by bisection. Newton from $\theta\mp\arccos(1/\rho(\theta))$ jumps to a wrong branch.
    - `hp_gn.py` now always uses bisection. The independent rigorous script checks $0<\theta-a,\ b-\theta<\pi/2$ at every node.
- The coefficient vectors are numerically Cauchy in the analytic weight $e^{k/4}$ (`hp_cauchy.txt`, 160-digit arithmetic). Successive differences $\max_k|c^{(M')}_k-c^{(M)}_k|e^{k/4}$ fall:
  - from $1.2\cdot10^{-6}$ ($M=32\to40$) to $2.3\cdot10^{-16}$ ($112\to128$) and $2.5\cdot10^{-31}$ ($224\to256$) at $\delta=0.2$;
  - from $1.1\cdot10^{-9}$ to $6.7\cdot10^{-48}$ ($224\to256$) at $\delta=0.12$;
  - from $1.0\cdot10^{-8}$ to $1.9\cdot10^{-44}$ at $\delta=0.08$;
  - from $4.3\cdot10^{-6}$ to $1.6\cdot10^{-18}$ at $\delta=0.25$;
  - from $2.3\cdot10^{-6}$ to $2.8\cdot10^{-20}$ at $\delta=0.3$.
  - At $\delta=0.35$ they stall near $6\cdot10^{-7}$ for $M\le128$, then fall to $8.2\cdot10^{-9}$ ($128\to160$) and $2.3\cdot10^{-12}$ ($224\to256$). In the plain max norm they fall from $1.1\cdot10^{-7}$ to $1.8\cdot10^{-33}$.
- The coefficients decay geometrically. At $M=256$, $\max_{240\le k\le256}|c_k|\approx e^{-\tau k}$ with $\tau\approx0.69$, $0.70$, $0.55$, $0.44$, $0.44$, $0.36$ for $\delta=0.08,0.12,0.2,0.25,0.3,0.35$.
- Between $M=128$ and $256$ the rigorous defect falls at the local decay rate of the coefficients: $e^{-0.535M}$ against $e^{-0.52k}$ at $\delta=0.2$, and $e^{-0.36M}$ against $e^{-0.34k}$ at $\delta=0.35$. This is what truncating an analytic exact solution gives.
- The strips used in Lemma 2 ($t=0.25$ and $t=0.15$) lie inside these widths.
- So the double-precision floor of phase 1 ($\sim10^{-16}$) was a precision artefact.
- **Same-class fixed-$w$ control** (`hp_gn.py --fixedw` → `hp_gn_fixedw_d{0.2,0.12}.txt`). Same solver and precision, but $c_{4j+2}=0$ for $j\ge1$, so $w=\delta\cos2\varphi$ exactly in $\rho$.
  - Fine-grid $\sup|\ell_K-\ell_{RK}|$ at $M=32,48,64,96$:
    - $\delta=0.2$: $7.5\cdot10^{-7}$, $6.1\cdot10^{-7}$, $5.6\cdot10^{-7}$, $6.0\cdot10^{-7}$;
    - $\delta=0.12$: $1.3\cdot10^{-11}$, $6.7\cdot10^{-12}$, $5.8\cdot10^{-12}$, $4.6\cdot10^{-12}$.
  - This is a plateau. It agrees with the independent values in `audit_hostile.md` §3.3 and with their fit $23e^{-\pi^2/(2\sqrt2\delta)}$, which is the second orbit mode $e^{-2\pi^2/(4\delta_r)}$ with $\delta_r=\sqrt2\delta$.
  - The rigorous free-$w$ defects of Thm 3 lie more than $65$ ($\delta=0.2$) and $74$ ($\delta=0.12$) orders of magnitude below it. Down to these levels the free-$w$ problem shows no plateau.

**Proposition 11** (compactness reduction) [proved]. Fix $1<r_0<R_0$ and $c>0$. Let $\mathcal C=\mathcal C(r_0,R_0,c)$ be the class of centrally symmetric convex bodies $K$ with $r_0B\subset K\subset R_0B$ and $\rho_K(0)-\rho_K(\pi/2)\ge c$. The proof is written out for $(r_0,R_0)=(1.2,2)$; in general the constant $30$ below becomes $2(R_0+1)/(r_0-1)$. Put $\varepsilon(K)=\sup_\theta|\ell_K(\theta)-\ell_{R_{\pi/2}K}(\theta)|$. If $\inf_{\mathcal C}\varepsilon=0$, then some $K_\infty\in\mathcal C$ has $\ell_{K_\infty}\equiv\ell_{R_{\pi/2}K_\infty}$ and $K_\infty\ne R_{\pi/2}K_\infty$. The converse is trivial.

So $(K_\infty,R_{\pi/2}K_\infty)$ is a counterexample pair in the class $\mathcal K$ of `constructor_A.md` §1 (convex bodies with $B\subset\operatorname{int}K$), and (BL) fails. This is the one-body form of L\* asked for here. $K_\infty$ is only known to be convex; the analyticity and the family in $\delta$ in L\* as stated in `constructor_A.md` §8 are not obtained this way. The same reformulation appears independently in `audit_hostile.md` §5.3; Thms 2 and 3 supply the rigorous enclosures that §5.3 asks for.

*Proof.*
- Choose $K_n\in\mathcal C$ with $\varepsilon(K_n)\to0$. By Blaschke selection, a subsequence converges in the Hausdorff metric $d_H$ to a convex body $K_\infty$. The inclusions, the central symmetry and (by the next step) the gap condition are closed, so $K_\infty\in\mathcal C$.
- Let $B(p,r)\subset K,L\subset B(p,R)$ with $d_H(K,L)\le h$. Then $K\subset L+hB\subset(1+h/r)(L-p)+p$, so the radial functions about $p$ satisfy $|\rho_{K,p}-\rho_{L,p}|\le(R/r)h$.
- With $p=0$ this passes the gap to the limit.
- With $p=u(\theta)$ we have $B(u(\theta),0.2)\subset1.2B$ and $2B\subset B(u(\theta),3)$. The chord $\ell_K(\theta)$ is the sum of the two radial values about $u(\theta)$ in the directions $\pm u(\theta)^\perp$. So $|\ell_K(\theta)-\ell_L(\theta)|\le30\,d_H(K,L)$, uniformly in $\theta$.
- $R_{\pi/2}$ is an isometry for $d_H$. Hence $\varepsilon(K_\infty)\le\varepsilon(K_n)+60\,d_H(K_n,K_\infty)\to0$. ∎

By Thm 3 [computer-assisted proof, rigorous]:
- $\inf_{\mathcal C(1.2,2,c)}\varepsilon\le2.44\cdot10^{-90}$ for $c=0.15999$ ($\delta=0.08$), $\le1.80\cdot10^{-72}$ for $c=0.4002$ ($\delta=0.2$), and $\le1.82\cdot10^{-59}$ for $c=0.4994$ ($\delta=0.25$);
- $\inf_{\mathcal C(1.1,2,c)}\varepsilon\le2.87\cdot10^{-56}$ for $c=0.5884$ ($\delta=0.3$), and $\le9.79\cdot10^{-48}$ for $c=0.6884$ ($\delta=0.35$).

So a counterexample in $\mathcal C$ exists *if and only if* this infimum is exactly $0$, i.e. there are such bodies for every $\varepsilon>0$, not just for $\varepsilon\ge2.44\cdot10^{-90}$. No finite computation can show this. It needs an argument uniform in the truncation $M$, which is §5 again.

**Corollary 2** [computer-assisted proof, rigorous]. This strengthens Cor 1. Take the same hypothesis on $\omega$, over the analytic centrally symmetric convex $K_1,K_2$ with $1.2B\subset K_i\subset2B$ and curvature numerator $\ge0.5$. By Thm 3, $\omega(2.44\cdot10^{-90})\ge0.15999$, $\omega(2.79\cdot10^{-86})\ge0.23999$, $\omega(1.80\cdot10^{-72})\ge0.4002$ and $\omega(1.82\cdot10^{-59})\ge0.4994$.
- $\omega(\varepsilon)=C\varepsilon$ forces $C\ge6.5\cdot10^{88}$.
- $\omega(\varepsilon)=C\varepsilon^{1/2}$ forces $C\ge1.0\cdot10^{44}$.
- $\omega(\varepsilon)=C\varepsilon^{1/4}$ forces $C\ge4.0\cdot10^{21}$.
- A logarithmic modulus $C/\log(1/\varepsilon)$ is only forced to have $C\ge67.5$ (from $\delta=0.25$). So the data cannot exclude stability of logarithmic type.

## 2. Exact structure of the linearisation [proved unless tagged]

**Proposition 7** (factorisation). For small analytic $u$:
$$DF(u)h=\Pi_{\rm odd}\big(h+(h\circ\sigma)\sigma'\big)=\Pi_{\rm odd}(\Psi'-1)R^*h.$$
Here $\sigma=\sigma_K$, and $\psi':=R^{-1}\sigma$ is a diffeomorphism of $\mathbb R/\pi\mathbb Z$, with $\psi'\approx\mathrm{id}-\kappa w$. Also $\Psi'g:=(g\circ\psi')\psi''$ and $R^*h=h\circ R$. In Fourier modes, for $m'\equiv2\bmod4$ and $m$ even,
$$J_{m'm}=\delta_{m'm}-\widehat{\big[e^{im'A(u)}\big]}(m'-m).$$

*Proof.*
- The first form is Thm A with $\ell=r+r\circ\sigma$.
- Since $\sigma=R\psi'$ and $R$ is a translation, $(h\circ\sigma)\sigma'=\Psi'(R^*h)$.
- Also $\Pi_{\rm odd}h=-\Pi_{\rm odd}R^*h$.
- For the matrix, substitute $\varphi=\sigma(\theta)$ and use $\sigma^{-1}=\mathrm{id}-2\arctan r$ together with $e^{2im'\arctan(1+u)}=i^{m'}e^{im'A(u)}=-e^{im'A(u)}$. ∎

So $v$-directions and $w$-directions enter only through $g=R^*h=h_v-h_w$, an arbitrary $\pi$-periodic function.

**Proposition 8** (cokernel). The $L^2$-annihilator of $\mathrm{range}\,DF(u)$ is
$$\mathcal Z(u)=\{\varphi\ R\text{-odd}:\ \varphi\circ\psi'=\varphi\}.$$
Every $\varphi\in\mathcal Z(u)$ is also invariant under $\psi:=\sigma R^{-1}=R\psi'R^{-1}\approx\mathrm{id}+\kappa w$. We have $\mathrm{Fix}(\psi')=\sigma^{-1}(u^{-1}(0))$ and $\mathrm{Fix}(\psi)=\mathrm{Fix}(\psi')+\frac\pi2$. At an exact solution with four crossings, both sets equal the crossing set (Prop 5(d)), and both maps preserve each arc $J$ between consecutive crossings. So $\varphi|_J$ is invariant under the pair $(\psi|_J,\psi'|_J)$, and $\psi\psi'=\sigma^2$ on $\mathbb R/\pi\mathbb Z$ is $\mathrm{id}+O(\delta^2)$.

If only $v$ is varied ($h$ $R$-even), the annihilator is instead the set of $R$-odd functions invariant under the single map $\chi=R\psi'^{-1}R^{-1}\psi'\approx\mathrm{id}-2\kappa w$. That set is infinite-dimensional, as in Prop 6.

*Proof.* The transpose of $\Psi'$ is $\varphi\mapsto\varphi\circ\psi'^{-1}$. Since $g$ is arbitrary, $\varphi\perp(\Psi'-1)g$ for all $g$ iff $\varphi\circ\psi'^{-1}=\varphi$. Invariance under $\psi$ follows from $\varphi\circ R=-\varphi$. For $R$-even $h$, the condition is that $\varphi\circ\psi'^{-1}$ is $R$-odd, i.e. $\varphi\circ(R\psi'^{-1})=\varphi\circ(\psi'^{-1}R)$, which is $\chi$-invariance. ∎

**Proposition 9** (the fold at exact solutions). Let $F(u)=0$, and let $w$ have exactly four simple zeros $x_k=x_0+k\pi/2$, as in Prop 5(d), so that $\sigma(x_k)=x_{k+1}$ and $r=\tilde r=1$ on them. Put $\lambda=\sigma'(x_0)$.

- (a) $s:=\mathrm{sign}(w)$ satisfies $s\circ\sigma=-s$, so $s\in\mathcal Z(u)$. For $R$-odd $f$ one has $\int_0^\pi sf=-4\,\mathrm{sgn}(w'(x_0))\,(\partial^{-1}f)(x_0)$. Hence
$\mathrm{range}\,DF(u)\subset H_1:=\{f:(\partial^{-1}f)(x_0)=0\}$.
- (b) (Area identity.) $\sigma'(x_0)\sigma'(x_1)=1$. Equivalently, $(1-v'(x_0))^2-w'(x_0)^2=1$, and $\lambda=1/(1-v'(x_0)+w'(x_0))$.
- (c) For all $h$, $(DF(u)h)(x_0)=\gamma\,Dc(h)$, where $\gamma=\frac12(\lambda-1)(1+\lambda^{-1})$ and $c(u):=v(x_0(u))$, with $x_0(u)$ the zero of $w_u$ near $x_0$. Here $Dc(h)=h_v(x_0)-\frac{v'(x_0)}{w'(x_0)}h_w(x_0)$.
- (d) Consequently $DF$ maps $\ker Dc$ into $H_2:=\{f\in H_1:f(x_0)=0\}$, and $\ker DF\subset\ker Dc$ whenever $\lambda\ne1$. Adjoining "$c(u)=0$" to $F=0$ therefore does not remove the fold in any space where point evaluation is continuous.
  - [numerical] In $L^2$ it appears to (§4). This works only because point evaluation is unbounded there, so corrections concentrated at the crossings are cheap.

*Proof.*
- (a) We have $w=\frac12(r_K-r_{K'})$.
  - If $w(\theta)>0$, the clockwise endpoint of $K$'s chord on $L_\theta$ lies outside $K'$. Since $\ell_K=\ell_{K'}$, the counterclockwise endpoint $q$ then lies inside $K'$.
  - Now $q$ is the clockwise endpoint of $K$'s chord on $L_{\sigma(\theta)}$. So $w(\sigma\theta)<0$; the case $w(\theta)<0$ is symmetric.
  - $s$ is $R$-odd, so $s\circ\psi'=(s\circ R^{-1})\circ\sigma=-s\circ\sigma=s$.
  - The integral formula comes from integrating $f$ over the arcs, using $\partial^{-1}f$ $R$-odd.
- (b) $T_\ell(\theta,r)=(\theta+2\arctan(\ell-r),\ell-r)$ has $\det DT_\ell=-1$.
  - The graphs $\Gamma_K$ and $\Gamma_{K'}$ are $T$-invariant and cross at $p_k=(x_k,1)$. $T$ acts on $\Gamma_K$ as $\sigma_K$ and on $\Gamma_{K'}$ as $\sigma_{K'}=R\sigma_KR^{-1}$.
  - Take determinants of the tangent frames: $-d_k=\sigma_K'(x_k)\sigma_{K'}'(x_k)d_{k+1}$, where $d_k=-2w'(x_k)$. Since $d_{k+1}=-d_k\ne0$, we get $\sigma_K'(x_k)\sigma_K'(x_{k+1})=1$.
  - Finally, $\sigma'=1+\tilde r'$ at $\tilde r=1$ and $\tilde r'(x_k)=r'(x_{k+1})\sigma'(x_k)$. This gives $\sigma'(x_k)=1/(1-r'(x_{k+1}))$, with $r'=v'+w'$, $v'(x_1)=v'(x_0)$ and $w'(x_1)=-w'(x_0)$.
- (c) We compute
$$(DFh)(x_0)=\tfrac12\big[h(x_0)(1-\sigma'(x_1))+h(x_1)(\sigma'(x_0)-1)\big],$$
  and $h(x_{0,1})=h_v(x_0)\pm h_w(x_0)$. By (b), $\frac{1-\lambda}{1+\lambda}=-\frac{v'(x_0)}{w'(x_0)}$.
- (d) If $DFh=0$, evaluate at $x_0$ and use (c). ∎

[numerical check, δ = 0.2 body]
- $\sigma'(0)\sigma'(\pi/2)=0.5595\times1.7873=0.99995$.
- $(1-v')^2-w'^2=1.1734^2-0.6139^2=1.0000$.
- $\frac{1-\lambda}{1+\lambda}=0.2825=-v'/w'$.

Phase 1 left the structure at the crossings open: three $T$-invariant graphs, with $DT^4=I$ at $p_k$ (the "monkey saddle"). Prop 9 settles it.

**Proposition 10** (the $G$-form removes the fold) [conditional on (H$_{\rm lin}$)].

(H$_{\rm lin}$): at the exact solution, $\mathrm{range}\,DF=H_1$ (in $H^k$, $k\ge1$).

Under (H$_{\rm lin}$):
- $DF(\ker Dc)=H_2$.
- The linearisation of $G(g,w)=Q(wg,w)/w^2$ is onto the $R$-odd functions.

*Proof.*
- By Prop 9(c), any $k_1$ with $Dc(k_1)=1$ has $(DFk_1)(x_0)=\gamma\ne0$. So $H_1=DF(\ker Dc)\oplus\mathrm{span}(DFk_1)$, which forces $DF(\ker Dc)=H_2$.
- The parametrisation $v=wg$ is exactly $\{c=0\}$, so its tangent space is $\ker Dc$.
- Since $Q=-2\partial^{-1}F$, $DQ$ maps $\ker Dc$ onto $\partial^{-1}H_2=\{q\ R\text{-odd}:q(x_0)=q'(x_0)=0\}$. This set equals $w^2\cdot\{R\text{-odd}\}$, because $w$ has simple zeros.
- At $Q=0$, $DG=DQ/w^2$. ∎

So in the $\ell$-form the correct target space is $H_1$ and the correct unknowns lie in $\ker Dc$; dividing by $w^2$ (Prop 5(c)) restores a map onto all $R$-odd functions.

## 3. Why the standard CAP (route 1) does not apply [proved, except where tagged]

The scheme requested in route (1) needs four things:
- a Banach space $X$ (weighted $\ell^1$ Fourier);
- an approximate inverse $A$, a finite block plus a diagonal tail;
- bounds $\|AF(\bar x)\|\le Y$, $\|I-ADF(\bar x)\|\le Z_0+Z_1$ and $\|A(DF(x)-DF(\bar x))\|\le Z_2r$;
- a radii polynomial negative at some $r$.

Each of the following points rules out a step of this scheme.

(a) **No $Z_2$ in a fixed space.** $DF(u)h$ contains $h\circ\sigma_u$ (Prop 7).
- For circle maps $\sigma_1\ne\sigma_2$, the composition operators satisfy $\|C_{\sigma_1}-C_{\sigma_2}\|_{X\to X}\ge c>0$, uniformly as $\sigma_2\to\sigma_1$. Test with $h=e^{iN\theta}$ and $N\approx\pi/\sup|\sigma_1-\sigma_2|$.
- This holds for $X=L^2,H^k$, analytic $A_\tau$, or weighted $\ell^1$.
- So $u\mapsto DF(u)\in L(X,X)$ is not continuous at $\bar x$, and no finite $Z_2$ exists, whatever $A$ is.

(b) **Two spaces do not help.** Lipschitz bounds hold for $DF:A_\tau\to A_{\tau'}$ with $\tau'<\tau$, via Cauchy estimates.
- But compositions only map $A_\tau$ into $A_{\tau/\sup|\sigma'|}$. For example, Lemma 2 needs $t=0.25$ for $\rho$ to get $s=0.1$–$0.15$ for $\ell$, and $t=0.15$ to get $s=0.02$ at $\delta=0.35$.
- $DF$ is an operator of order zero, and so is its right inverse (§4). So $A$ cannot map $A_{\tau'}$ back into $A_\tau$.
- The Newton map $x\mapsto x-AF(x)$ therefore loses a fixed fraction of the width at every step. An analytic Newton–Kantorovich or Ovsyannikov scheme does not close [heuristic for schemes; the loss itself is proved].
- In Sobolev spaces, composition with a smooth diffeomorphism is bounded and the $u$-dependence loses one derivative, additively. So the natural framework is Nash–Moser in $C^\infty$ (Hamilton), with tame estimates.

(c) **The tail is not diagonally dominant.**
- By Prop 7 and Parseval, $\sum_{m\ \rm even}|J_{m'm}-\delta_{m'm}|^2=\frac1\pi\int_0^\pi|e^{im'A(u)}|^2=1$ for every row.
- The diagonal correction $\widehat{[e^{im'A(u)}]}(0)\to0$ by stationary phase, roughly like $|m'|^{-1/2}$. So the diagonal tends to $1$ while the off-diagonal $\ell^2$-mass of each row tends to $1$.
- That mass is spread over about $2\kappa|m'|\sup|u'|$ entries, so off-diagonal row $\ell^1$ norms grow like $|m'|^{1/2}$.
  [numerical, `jac_spectrum_d0.2.txt`: maximum $4.6, 6.5, 9.0, 12.5$ for $N_t=40,80,160,320$.]
- Hence any approximate inverse that is diagonal beyond a finite block has $\|I-ADF\|\ge1$ already on the tail rows.
- The operator is a Fourier integral operator (FIO). Its frequency band is $|m|\in|m'|\,[1-\kappa\sup|u'|,\,1+\kappa\sup|u'|]$, with $\kappa\sup|u'|\approx0.56$ at $\delta=0.2$.

(d) **The fold.** In the $\ell$-form, the range of $DF$ at a solution is the hyperplane $H_1$ (Prop 9), so the target must be $H_1$. The natural unknowns are in $\ker Dc$, and the right formulation is the $G$-form (Prop 10). A CAP in the $\ell$-form would have to work in $H_1(u)$, which depends on $u$ through the crossing point.

So route (1), as specified, is [failed] for structural reasons. A computer-assisted proof would need an a posteriori Nash–Moser theorem with explicit constants, as in computer-assisted KAM, together with rigorous tame bounds for an FIO-type right inverse. No such bound is available (§5).

## 4. The tail: controllable or not, and how $w$ is used [numerical, with the proved structure of §2]

`code_A/jac_spectrum2.py` uses the exact matrix of Prop 7. The targets are $m'\equiv2\bmod4$ with $|m'|\le N_t$, the unknowns are all even $m$ with $|m|\le2N_t$, and the grid has 8192 points. The table lists $s_1$ (whose left singular vector is $\approx\mathrm{sign}(w)$) and $s_2$, in $L^2$.

| $N_t$ | $\delta=0.2$: $s_1$ / $s_2$ | $\delta=0.08$: $s_1$ / $s_2$ | $\delta=0.02$: $s_1$ / $s_2$ |
|---|---|---|---|
| 40 | 0.0782 / 0.3807 | 0.0334 / 0.1515 | 0.0084 / 0.03755 |
| 80 | 0.0541 / 0.3668 | 0.0229 / 0.1452 | 0.0058 / 0.03595 |
| 160 | 0.0377 / 0.3562 | 0.0160 / 0.1406 | 0.0041 / 0.03475 |
| 320 | 0.0265 / 0.3482 | 0.0112 / 0.1371 | 0.0029 / 0.03382 |
| 640 | 0.0186 / 0.3418 | 0.0079 / 0.1344 | 0.0020 / 0.03310 |
| 1280 | 0.0131 / 0.3365 | 0.0055 / 0.1322 | 0.0014 / 0.03252 |

Further results:
- **$v$ alone and $w$ alone** ($\delta=0.2$, `jac_spectrum_d0.2.txt`).
  - With $R$-even columns only, the 2nd–3rd singular values are $0.232, 0.145, 0.096, 0.069$ for $N_t=40,\dots,320$.
  - With $R$-odd columns only, the two smallest go $0.0164/0.0334$ to $0.0039/0.0133$, and the third $0.246$ to $0.121$.
  - Both decay: these are the cokernels of Prop 6 and Prop 8.
- **$H^1$ weights** ($\delta=0.2$).
  - The only small direction is again $\mathrm{sign}(w)$, with overlap $0.9999996$ and $s_1\propto N_t^{-3/2}$.
  - $s_2=0.633,0.505,0.486,0.406,0.394$ for $N_t=40,\dots,640$, still decreasing.
- **The ℓ-system augmented by $c=0$.** In $L^2$ its smallest singular value equals $s_2$ above. In $H^1$ it decays like $N_t^{-1/2}$ ($0.152\to0.039$), exactly as Prop 9(c) predicts.
- **The fold-free system of Prop 10** (`code_A/jac_foldfree.py`).
  - Unknowns are restricted to $\ker Dc$, the tangent space of the parametrisation $v=wg$. Targets are projected onto $H_2=\{f(x_0)=0=(\partial^{-1}f)(x_0)\}$, which is $-\frac12\partial$ of the $G$-form targets $w^2\cdot\{R\text{-odd}\}$.
  - Weights are $(1+|m|)^k$ on both sides. The table gives the smallest singular value $\sigma_{\min}$.

  | $\delta$, $k$ | $N_t=40$ | 80 | 160 | 320 | 640 | 1280 |
  |---|---|---|---|---|---|---|
  | 0.2, $k=0$ | 0.548 | 0.486 | 0.443 | 0.415 | 0.394 | |
  | 0.2, $k=1$ | 0.633 | 0.505 | 0.486 | 0.406 | 0.394 | |
  | 0.2, $k=2$ | 0.581 | 0.492 | 0.489 | 0.293 | 0.278 | |
  | 0.2, $k=3$ | 0.545 | 0.488 | 0.484 | 0.224 | 0.214 | |
  | 0.08, $k=1$ | 0.405 | | 0.223 | | 0.201 | 0.200 |
  | 0.08, $k=2$ | 0.639 | | 0.216 | | 0.211 | 0.211 |
  | 0.02, $k=1$ | 0.0985 | | 0.0907 | | 0.0571 | 0.0517 |
  | 0.02, $k=2$ | 0.148 | | 0.143 | | 0.0552 | 0.0539 |

  - No small singular value is left for any $k\le3$. In the full system the $\mathrm{sign}(w)$ direction falls to $8.0\cdot10^{-9}$ in $H^3$ at $N_t=640$; here it is gone.
  - For $k\ge1$, $\sigma_{\min}$ of the fold-free system equals $s_2$ of the full system to all printed digits. So the fold is exactly one-dimensional, as Props 9 and 10 say.
  - The single drop at $\delta=0.2$, $k=2,3$, between $N_t=160$ and $320$, is an interior feature. At $k=2$, 98% of the $\ell^2$-mass of the left singular vector lies at $|m'|\in[80,200]$, and 78% in $[120,160]$, for both $N_t=320$ and $640$. After the drop the value is stable.
  - In units of $\delta$:
    - at $\delta=0.2$, $\sigma_{\min}/\delta\approx2.0,\ 1.4,\ 1.1$ in $H^1,H^2,H^3$;
    - at $\delta=0.08$, about $2.5$ in $H^1$ and $2.6$ in $H^2$, the latter converged to three digits at $N_t=1280$;
    - at $\delta=0.02$, about $2.6$ and $2.7$, still drifting by 10% ($H^1$) and 2.4% ($H^2$) per doubling.
  - The inverse grows only mildly with $k$. This is the behaviour a tame estimate allows.
  - At $\delta=0.2$, $1/\sigma_{\min}$ grows by factors $1.0,1.4,1.3$ per unit of $k$. This is below the FIO band edge $\gamma=1+\kappa\sup|u'|\approx1.56$ of §3(c).
    - That fits a right inverse which moves frequency $m'$ to at most $\gamma m'$.
    - Such an inverse is bounded on every $H^k$ with $C_k\lesssim\gamma^k$, i.e. tame with no derivative loss.
    - But it maps $A_\tau$ only into $A_{\tau/\gamma}$. This is the numerical side of §3(b): route (2) must be a Sobolev Nash–Moser scheme, not an analytic one [numerical, interpretation heuristic].

**Reading.**
- $s_1\propto N_t^{-1/2}$, with left singular vector $\mathrm{sign}(w)$ (overlap $0.996\to0.9993$). This is the exact cokernel element of Prop 9(a), seen through truncation.
- $s_2\approx1.65\,\delta$ at all three $\delta$. Its relative decrease per doubling of $N_t$ falls steadily, from 4.3% to 1.8% at $\delta=0.02$. This is consistent with a positive limit of about $1.5\delta$, but a slow decay to $0$ is not excluded.
- The characteristic frequency $\pi/(\kappa\max|w|)$ is about 11 at $\delta=0.2$ and about 111 at $\delta=0.02$. The largest $N_t$ is 115 and 11.5 times larger, so up to about 11 orbit modes of Prop 6 are inside the computed range. Nothing changes as $N_t$ crosses the characteristic frequency.

**Answer to "is the tail controllable?"**
- The solvability conditions of Prop 6 (fixed $w$) persist at all high frequencies. They are the functions on the orbit circles of the single map $\chi\approx\mathrm{id}-2\kappa w$ (Prop 8). Orbit frequency $j$ lives at spatial frequencies $|\xi|\approx\pi j/(\kappa|w|)$, so every high spatial band carries some of them.
- $w$ does not meet them mode by mode. By Prop 7, the unknowns enter only through $g=h_v-h_w$, an arbitrary $\pi$-periodic function. With $w$ free, the annihilator shrinks from the invariants of one map to the invariants of the pair $\psi\approx\mathrm{id}+\kappa w$, $\psi'\approx\mathrm{id}-\kappa w$, with $\psi\psi'=\sigma^2=\mathrm{id}+O(\delta^2)$ (Prop 8).
- A function on an arc invariant under two such non-commuting maps is constant [heuristic: minimality of the group action]. That leaves exactly $\mathrm{sign}(w)$ (Prop 9a).
- In Fourier terms, a target at frequency $m'$ is met by $R$-even and $R$-odd modes of $h$ across the whole FIO band of $J$, not by the diagonal.
- Numerically this gives a right inverse onto $H_1$ that is bounded in $L^2$ and $H^1$, with norm about $1/(1.65\delta)$, uniformly up to 1280 target modes.
- So the tail is controllable at the linear level [numerical], but only as a statement about an FIO, or equivalently a spectral-gap statement for the action of $\langle\psi,\psi'\rangle$. It is not controllable by any diagonal or finite-band tail estimate (§3c).

## 4b. Normal form: the natural exponentially small scale of the free problem [heuristic derivation, numerical check]

**Reformulation** [proved]. Let $T_\ell(\theta,r)=(\theta+2\arctan(\ell(\theta)-r),\ \ell(\theta)-r)$ be the tangent-chord map of Prop 9(b), with $r$ the backward tangent length.
- $\ell_K=\ell$ iff the graph $\Gamma_K$ of $r_K$ is $T_\ell$-invariant. For the converse, $L_\theta$ meets $\partial K$ only at the two chord ends.
- If $\ell$ is $R$-invariant, then $T_\ell$ commutes with $R$, so $R\Gamma_K=\Gamma_{RK}$ is invariant too.
- Hence L\* is equivalent to the following. There is an $R$-invariant $\ell$ near $2$ whose map $T_\ell$ has an invariant graph that is not $R$-invariant and that is the graph $\Gamma_K$ of a convex $K\supset B$.

**Expansion** [heuristic derivation]. Put $\varepsilon=r-1=O(\delta)$ and $\lambda=\ell-2=O(\delta^2)$, and use $2\arctan(1+s)=\frac\pi2+s-\frac{s^2}2+\frac{s^3}6+\dots$ Then on $\mathbb R/\pi\mathbb Z$
$$T_\ell^2(\theta,\varepsilon)=\big(\theta+\pi+\lambda-\varepsilon^2+O(\delta^3),\ \varepsilon-\varepsilon\lambda'+O(\delta^4)\big).$$
- This is the time-1 map of the Hamiltonian $H=\varepsilon\lambda(\theta)-\varepsilon^3/3$.
- $T_\ell$ itself maps $H$ to $-H+O(\delta^4)$. So invariant graphs of $T_\ell$ lie on $\{H=0\}=\{\varepsilon=0\}\cup\{\varepsilon^2=3\lambda\}$, to leading order.
- For $\Gamma_K$ and $\Gamma_{RK}$ this gives $\varepsilon=\pm w$ and $\lambda=w^2/3$. The first-order expansion $\ell=2+2v+(w^2)'/2$ then forces $v=w^2/6-(w^2)'/4$.
- The four crossings $p_k$ are degenerate equilibria. $H$ is cubic there and three branches meet: the "monkey saddle" of phase 1. $\Gamma_K$ and $\Gamma_{RK}$ are chains of separatrices of $T_\ell^2$ joining consecutive $p_k$.

**Check** [numerical; `normal_form_check.py` → `normal_form_check.txt`]. On the $M=128$ bodies:
- $\sup|\lambda-w^2/3|/\sup|\lambda|=1.6\%,\ 3.5\%,\ 9\%,\ 16\%$ at $\delta=0.08,0.12,0.2,0.3$.
- The remainder scales like $\delta^{4}$: the fitted exponent is $3.97$ between consecutive $\delta$.
- The relation for $v$ holds with the same accuracy.

**Consequences** [heuristic].
- The fixed-$w$ obstruction of Prop 6 lives on the circle map $\chi\approx\mathrm{id}-2\kappa w$, whose displacement is $O(\delta)$. Its orbit modes are $e^{-j\pi^2/(4\delta_r)}$, i.e. of order $e^{-c/\delta}$.
- In the free problem an exact solution is an *unsplit* separatrix chain of $T_\ell^2$, a near-identity map with displacement $O(\delta^2)$.
  - Take $\varepsilon=w\approx\delta_r\sin2\theta$, after a rotation of $\theta$; the computed bodies have $\sup|w|=0.273$ at $\delta=0.2$, against $\sqrt2\delta=0.283$. Along it the flow is $\dot\theta=-\frac23w^2$. Its time parametrisation $t=\frac{3}{4\delta_r^2}\cot2\theta$ is singular at $\operatorname{Im}t=\pm\frac3{4\delta_r^2}$.
  - So the generic splitting of such a chain has harmonics of size about $e^{-2\pi j\cdot3/(4\delta_r^2)}=e^{-3\pi j/(4\delta^2)}$.
  - The free $R$-invariant function $\ell$ (equivalently the free modes of $w$) supplies one function's worth of parameters against one splitting function per arc. This matches the one-dimensional cokernel of §2.
- Thm 3's defects lie below the first splitting harmonic $e^{-3\pi/(4\delta^2)}$ by $14$ ($\delta=0.12$), $46$ ($0.2$), $42$ ($0.25$), $44$ ($0.3$) and $38$ ($0.35$) orders of magnitude.
  - So every harmonic $j\le2,3,4,5$ at $\delta=0.2,0.25,0.3,0.35$ has been cancelled by the free modes.
  - The natural exponentially small scale of the free problem has thus been passed several times over with no plateau. At the smallest $\delta$ (e.g. $0.08$, where $e^{-3\pi/(4\delta^2)}\approx10^{-160}$) the computations do not reach this scale, so the large-$\delta$ data are the informative ones.

## 5. The precise remaining gap, and how strong the evidence is

**L\*$_1$** (tame right inverse for the desingularised problem) [to prove]. Let $G(g,w)=Q(wg,w)/w^2$, as in Prop 5(c), with unknowns $(g,w)$ $R$-odd. Let $(\bar g,\bar w)$ be a body of Thms 1–3, with $\bar v=\bar w\bar g$. We need $k_0$, $d$, $C_k$ and an $H^{k_0}$-neighbourhood $\mathcal U$ of $(\bar g,\bar w)$ such that, for every smooth $(g,w)\in\mathcal U$, $DG(g,w)$ has a right inverse $B$ with
$$\|Bf\|_{H^k}\le C_k\big(\|f\|_{H^{k+d}}+\|(g,w)\|_{H^{k+d}}\|f\|_{H^{k_0}}\big)\qquad(k\ge k_0).$$

Three points about L\*$_1$:
- The linear core of L\*$_1$ at one point is (H$_{\rm lin}$) with a constant: $DF$ maps $\ker Dc\cap H^k$ onto $H_2\cap H^k$ with a right inverse of norm $\le C_k/\delta$.
  - §4 measures $C_1\approx C_2\approx0.4$ for $\delta\le0.08$, and $C_1\approx0.5$, $C_2\approx0.7$, $C_3\approx0.9$ at $\delta=0.2$ [numerical].
  - The tame form needed in L\*$_1$ is this bound uniformly for $(g,w)\in\mathcal U$, with the dependence on $\|(g,w)\|_{H^{k+d}}$ made explicit.
- L\*$_1$, the tame quadratic estimates (standard for compositions) and Hamilton's Nash–Moser theorem give a solution of $G=0$ near $(\bar g,\bar w)$, provided the defect is small enough. That solution is L\*. Convexity, $B\subset\operatorname{int}K$ and $K\ne K'$ then follow from Thm 1(a)–(c) and continuity.
- A computer-assisted version needs explicit constants in an a posteriori Nash–Moser theorem.
  - The $H^{k_0+d}$-smallness of the defect can be certified exactly like Thm 1(d), from DFT bounds of the node enclosures plus aliasing; I have not done this.
  - The defects of Thm 3 (down to $2.4\cdot10^{-90}$) leave an enormous margin.
  - The real missing input is a rigorous bound for the FIO right inverse in the tail.

**Alternative form of the gap via Prop 11: L\*$_2$** (uniform truncation lemma) [to prove]. For one $\delta$, for example $0.2$, there are $M_0$, $C$ and $q<1$ such that for every $M\ge M_0$ some $K_M\in\mathcal C(1.2,2,0.15)$ with $M$ cosine modes has $\varepsilon(K_M)\le Cq^M$.
- L\*$_2$ implies $\inf_{\mathcal C}\varepsilon=0$, hence, by Prop 11, a counterexample pair $(K_\infty,R_{\pi/2}K_\infty)$. That is the one-body form of L\*, with $K_\infty$ only known to be convex.
- L\*$_2$ is sufficient, not equivalent: it also asks for a geometric rate.
- Its statement needs neither the fold analysis nor Nash–Moser, only ε-solutions for all $M$.
- At $\delta=0.2$ it holds for the 13 values $M=32,\dots,256$ of §1b [computer-assisted proof, rigorous, for each listed $M$]. The fitted rate is $q\approx e^{-0.6}$ [numerical].
- Any proof for all $M$ is again a statement uniform in the frequency cut-off. I expect it to be as hard as L\*$_1$: it is what one Nash–Moser step per truncation level would give.

**Why I could not prove L\*$_1$.** Its proof is a quantitative spectral-gap statement for the action of $\langle\psi,\psi'\rangle$ on each arc, uniform in frequency. These are two analytic near-identity maps with common hyperbolic fixed points, and their composition is parabolic. I know no general theorem of this kind with tame estimates. Writing the right inverse as a Neumann-type series of transfer operators fails because the transfer operators of a Morse–Smale map are not bounded below on $L^2$ (Prop 6 is this phenomenon).

§4b suggests a different route, which I did not attempt [suggestion]. Treat L\* as an inverse problem for separatrix splitting: choose the $R$-invariant $\ell$ so that the separatrix chain of $T_\ell^2$ through the degenerate points $p_k$ does not split.
- The unknown is then $\ell$, and the separatrices are parametrised in a fixed complex time strip of width $\approx3/(4\delta_r^2)$.
- This is the setting of exponentially small splitting theory, and it may avoid the composition loss of §3(b).
- It needs the splitting function as an analytic function of $\ell$ with an invertible derivative, in exponentially weighted norms.

**Strength of the evidence for L\*.** Very strong, but not a proof.
- *For.*
  - Thm 3: rigorous $\varepsilon$-solutions with $\varepsilon\le2.44\cdot10^{-90}$ ($\delta=0.08$), $1.80\cdot10^{-72}$ ($\delta=0.2$) and $2.87\cdot10^{-56}$ ($\delta=0.3$), each with radial gap $\approx2\delta$. Thm 2 gave $3.3\cdot10^{-57}$–$1.1\cdot10^{-27}$, and Thm 1 gave $6\cdot10^{-15}$–$5\cdot10^{-14}$.
  - Suppose an obstruction (a positive lower bound for the defect) had the form $e^{-c/\delta}$, with $\delta=c_2$. Then Thm 3 forces $c>16.5$ at $\delta=0.08$, $c>23.6$ at $\delta=0.12$, $c>33.0$ at $\delta=0.2$, $c>38.3$ at $\delta=0.3$ and $c>37.8$ at $\delta=0.35$. The same-class fixed-$w$ obstruction has $c=\pi^2/(2\sqrt2)\approx3.49$ (§1b).
  - This answers the caveat of phase 1 §7: orbit-Fourier modes $j$ of size $\approx e^{-j\pi^2/(4\delta_r)}$, with $\delta_r=\sqrt2\delta$, would be invisible below the double-precision floor [heuristic sizes].
    - With the rigorous levels of Thm 3, every such mode present in this class must be cancelled by the free $w$ for $j\le9$ ($\delta=0.08$), $j\le18$ ($\delta=0.2$), $j\le21$ ($\delta=0.3$) and $j\le21$ ($\delta=0.35$).
    - The last of these have sizes $\approx6\cdot10^{-86}$, $6\cdot10^{-69}$, $9\cdot10^{-54}$ and $3\cdot10^{-46}$.
    - Nothing singles out the next mode.
  - The natural scale of the free problem is the separatrix-splitting scale $e^{-3\pi/(4\delta^2)}$ of §4b. Thm 3's defects pass it by 38–46 orders of magnitude at $\delta=0.2$–$0.35$ [rigorous defects; heuristic scale].
  - At six values of $\delta$ from $0.08$ to $0.35$ the defect decreases geometrically in $M$ up to $M=256$. It does so at the decay rate of the coefficients ($\tau\approx0.36$–$0.70$), and the coefficient vectors are Cauchy in the analytic weight $e^{k/4}$ at all six $\delta$. This is the behaviour of a truncated problem whose exact solution is analytic [numerical].
  - Formal solvability to all orders (Prop 5c).
  - The only obstruction direction in the linearisation is $\mathrm{sign}(w)$. It is completely explained (Prop 9) and removed by the $G$-form (Prop 10).
  - All other singular values are at least about $1.65\delta$ at three values of $\delta$, in $L^2$ and $H^1$, up to 1280 target modes, i.e. well beyond the characteristic frequencies where Prop 6 lives.
  - The fold-free system has no small singular value in $H^0,\dots,H^3$. At $\delta=0.08$ its $H^2$ minimum is converged to three digits ($0.211$ at $N_t=640$ and $1280$).
- *Against.*
  - A finite computation cannot exclude an obstruction below the levels reached, for instance one with $c>39$. Prop 11 makes this exact: the gap is $\inf_{\mathcal C}\varepsilon=0$ versus $\le2.44\cdot10^{-90}$.
  - At $\delta=0.2$ ($L^2,H^1$) and $\delta=0.02$ the minimum still decreases slowly with $N_t$ (by 2–10% per doubling), so its limit there is not determined.
  - The minimality of $\langle\psi,\psi'\rangle$ is heuristic.
  - No tame estimates and no Nash–Moser constants are available.
  - The singular-value computations are in floating point. They are not interval-certified, but this is a modelling caveat, not a precision one: the matrices are well conditioned apart from $s_1$.

## 6. Ledger (phase 2)
- [computer-assisted proof, rigorous] Thm 1, the $\delta$-family table, Cor 1, Thm 2, Thm 3, the $\varepsilon_M$ tables of §1b ($\delta=0.2$ and $0.3$, $M\le256$), the bounds on $\inf_{\mathcal C}\varepsilon$ after Prop 11, Cor 2. Ball arithmetic, `code_A/rigorous_defect.py`.
- [proved] Lemma 1, Lemma 2, Prop 7, Prop 8, Prop 9(a)–(d), Prop 11, §3(a), the composition loss in §3(b), and the Parseval identity in §3(c).
- [conditional] Prop 10, on (H$_{\rm lin}$).
- [numerical] §4: singular values in $L^2$ and $H^1$; $v$-only, $w$-only and augmented systems; the fold-free system in $H^0$–$H^3$; the area-identity check; the identification of the near-cokernel with $\mathrm{sign}(w)$.
- [numerical] §1b: the geometric decrease of the defect in $M$, the Cauchy property of the coefficients, and the same-class fixed-$w$ plateau (`hp_gn.py`, `hp_gn.py --fixedw`, `hp_cauchy.py`).
- [heuristic] Minimality of $\langle\psi,\psi'\rangle$; positivity of $\lim s_2$; failure of analytic-class Newton schemes; the normal form of §4b and the splitting scale $e^{-3\pi j/(4\delta^2)}$.
- [proved] The reformulation of L\* through invariant graphs of $T_\ell$ (§4b).
- [numerical] The normal-form relations $\lambda=w^2/3$ and $v=w^2/6-(w^2)'/4$ up to $O(\delta^4)$ (§4b), and the random-point cross-check of Thm 3.
- [failed]
  - Route (1) with a finite block plus diagonal tail (§3a, §3c).
  - The augmentation of the ℓ-form by $c=v(x_0)=0$ (Prop 9d).
  - The certificates for the double-precision $\delta=0.3$ and $0.35$ bodies of §1. The refined bodies at these $\delta$ are certified in Thm 2.
  - Plain Gauss–Newton on the truncated problem diverges; damping is required (§1b).
  - Route (2) was not carried out: it stops at the same step L\*$_1$.
- [to prove] (H$_{\rm lin}$) with constants, L\*$_1$, and an a posteriori Nash–Moser theorem, which together give L\*. Alternatively L\*$_2$, which gives the one-body form of L\* through Prop 11.
