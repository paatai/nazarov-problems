# Constructor D — round 4 (energy chain, W001-Q7)

Author: Paata Ivanisvili. Status: round-4 write-up (complete for this round). Tags: **[proved]** = full proof written here, awaiting
audit; **[conditional on X]**; **[numerical]** = evidence only; **[failed]**; **[sketch]** = argument outlined, not claimed.

Chain: $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $f\in[0,1]$ measurable, data in $[0,1]$. Code: `code_D/`
(RK4, copy closure $u_{N}:=u_{N-1}$ only).

## Summary

| ID | Statement | Tag | § |
|---|---|---|---|
| D-R | D1 for every $c\in(0,1]$ is equivalent to $\sup U<\infty$ for the single trajectory $U$ ($f\equiv1$, zero data); $\sup u=c\sup U$ | [proved] | 1 |
| D-S | **Shift reduction**, valid for every solution: $u_j(t)^2\le\frac92+\sum_{i=1}^{\min(j,\lfloor2t\rfloor)}P_{j-i}(t-\frac i2)^+$ with $P_k(s)=u_{k+1}(s+\frac12)^2-u_k(s)^2$ | [proved] | 2 |
| D-P | **Energy-phase pinning** ($f\equiv1$, finitely supported data): $Z_0(t)=2\int_t^{t+1/2}u_0-u_0(t+\frac12)^2$ and $\lvert Z_0(t)\rvert\le4.69\,e^{-t/2}$ | [proved] | 3 |
| D-Z | **Integrated self-shift identity**: $Z_j=\sum_{k\ge j}(w_k^2-u_k^2)$ with $w_j(t)=u_{j+1}(t+\frac12)$ satisfies $Z_j'=a_j(Z_{j-1}-Z_j)+b_j(Z_j-Z_{j+1})$ | [proved] | 3 |
| D-E | Weighted $Z$-energy identity with weight $\rho_j=e^{\varphi(j-2t)}(u_j+w_j)^{-q}$, $q\in[2,3]$. The time derivative of the weight cancels the anti-diffusion: $N_{jj}=-\varphi'-(\frac q2-1)b_j-a_j+\frac q2c_j$. Summability is proved | [proved] | 4 |
| D-C | **Conditional theorem**: if the normalized form satisfies $N(t)\le-\gamma$ for a.e. $t\ge T_0$ (hypothesis ML-Z), then $\sup U<\infty$ with an explicit bound. Same for every finitely supported datum with $f\equiv1$ | [conditional on ML-Z] | 5 |
| D-T | Tail lemma: for $q\in(2,3]$ the leading-edge block is negative definite, given only $a_{j+1}\le C_1a_j^2$ and smallness | [proved] (algebraic) | 6 |
| D-LE | **Leading-edge lemma**: a growth-rate and smallness condition (S1) on one strip for all times implies $a_{j+1}\le C_1a_j^2$ with $C_1=2^{\beta-1}/\lambda_*$ ahead of the strip, uniformly in $t$ | [proved] | 6 |
| D-B | IMS localization plus Gershgorin bulk bound $-0.1404+18\varepsilon$ when the wake is $\varepsilon$-close to 1. Together with D-LE and D-T this reduces ML-Z to three front-local conditions (window eigenvalue, (S1), wake closeness) | [proved] | 6 |
| D-N | ML-Z holds along the computed orbit with $\lambda_{\max}(N(t))\le-0.1016$ for every snapshot $t\in[10,40]$ ($\le-0.017$ for $t\ge5$). The weight is explicit and robust, the same weight works for 5 other data sets for $t\ge20$, and the identity is checked to $1.5\cdot10^{-4}$ | [numerical] | 7 |
| D-F | Static weights, $q\le2$, the $uw$-weight with $p\le1$, unweighted or $k_1=0$, and $e$-variable moving-frame energies | [failed] | 8 |
| ML | **Smallest missing lemma: ML-Z**, a uniform Lyapunov inequality $N(t)\le-\gamma$ along the orbit for $t\ge T_0$. It is implied by the front-local ML-W: a 27-site window eigenvalue, the strip condition (S1), and wake closeness, persisting for all $t\ge T_0$. A computer-assisted plan is given | — | 9 |

---

## 0. Facts used (all verified in earlier rounds or elementary)

- (F0) [A0] Global existence, uniqueness and $u_j\ge0$. For $f\equiv1$ and finitely supported data, $u_j(t)>0$ for all $t>0$ and
  $j\ge0$. Proof: $u_0(t)=e^{-\int_0^tu_1}u_0(0)+\int_0^te^{-\int_s^tu_1}ds>0$. Inductively,
  $u_j(t)\ge\int_0^te^{-\int_s^tu_{j+1}}u_{j-1}(s)^2ds>0$.
- (F1) Short time: $\sup_ju_j(s)\le1/(1-s)$ for $0\le s<1$, for all admissible $f$ and data. Proof: for $M(t)=\max(1,\sup_ju_j(t))$
  (finite by B1) we have $u_j(t)\le1+\int_0^tM^2$ for $j\ge1$ and $u_0(t)\le1+t\le1+\int_0^tM^2$. Put $v=1+\int_0^tM^2$; then
  $v'=M^2\le v^2$ and $v(0)=1$, so $M\le v\le1/(1-t)$.
- (F2) [C2(a)] $u_0(t)\le\frac1{\sqrt2}+\sqrt2=\frac3{\sqrt2}$ for all $t$, all admissible $f$ and data.
- (F3) [C3] For $f\equiv1$ and $m=\sup_k\lvert u_k(0)-1\rvert\le1$: $\lvert u_j(t)-1\rvert\le\sqrt2\,m\,2^{j/2}e^{-t/2}$.
- (F4) Energy identity. Take $f\equiv1$ and data supported in $[0,j_0]$. By B1 ($u\le R:=1+t$ on $[0,t]$) and
  $u_{k}(t)\le\int_0^tu_{k-1}^2\le R\int_0^tu_{k-1}$ for $k>j_0$, we get $u_k(t)\le R^{k-j_0+1}t^{k-j_0}/(k-j_0)!$, a factorial
  decay that is uniform on compacts.
  Hence $T_j(t):=\sum_{k\ge j}u_k(t)^2$ is $C^1$, with $T_j'=2u_{j-1}^2u_j$ for $j\ge1$ and $T_0'=2u_0$. The derivative series
  converges uniformly on compacts and telescopes, and the flux $u_K^2u_{K+1}\to0$. So
  $T_0(t)=T_0(0)+2\int_0^tu_0$.

## 1. D-R — reduction of D1 to one trajectory [proved]

If $u$ solves the chain with $f\equiv c^2$ and zero data, then $U_j(s):=c^{-1}u_j(s/c)$ satisfies
$\frac{dU_j}{ds}=c^{-2}u_j'(s/c)=U_{j-1}^2-U_jU_{j+1}$ and $\frac{dU_0}{ds}=1-U_0U_1$, with zero data. Hence $\sup u=c\sup U$, and
D1 for all $c$ is the single statement $\sup_{j,s}U_j(s)<\infty$. [numerical] $\sup U=1.4461$ (killer), so the conjectured sharp
form is $\sup u\le1.4461\,c$.

## 2. D-S — shift reduction [proved]

**Lemma D-S.** Let $u$ be any solution (any admissible $f$, data in $[0,1]$). Put $P_k(s):=u_{k+1}(s+\frac12)^2-u_k(s)^2$ for
$k\ge0$, $s\ge0$. For all $j\ge0$ and $t\ge0$, with $n:=\min(j,\lfloor2t\rfloor)$,
$$u_j(t)^2=u_{j-n}(t-\tfrac n2)^2+\sum_{i=1}^{n}P_{j-i}(t-\tfrac i2),\qquad u_{j-n}(t-\tfrac n2)^2\le\tfrac92 .$$
Hence $\sup_ju_j(t)^2\le\frac92+\sum_{i=1}^{\lfloor2t\rfloor}\pi(t-\frac i2)$ with $\pi(s):=\sup_kP_k(s)^+$.

*Proof.* The identity telescopes: $P_{j-i}(t-\frac i2)=u_{j-i+1}(t-\frac{i-1}2)^2-u_{j-i}(t-\frac i2)^2$. Base value:

- If $n=j$, it is $u_0(t-\frac j2)^2\le\frac92$ by (F2).
- Otherwise $s:=t-\frac n2\in[0,\frac12)$, and $u_{j-n}(s)\le1/(1-s)<2$ by (F1). ∎

**Corollary.** If $\pi(s)\le Ae^{-\gamma s}$ for $s\ge0$, then
$\sup_{j,t}u_j^2\le\frac92+\sum_{i\le2t}Ae^{-\gamma(t-i/2)}\le\frac92+\frac{A}{1-e^{-\gamma/2}}$. So D1 follows from exponential
decay of the *self-shift defect* $\pi$. The same holds for any shift $\sigma\in(0,1)$ in place of $\frac12$, with base value
$\max(\frac92,(1-\sigma)^{-2})$.

[numerical] For $U$: $\sup_k\lvert P_k(s)\rvert=5.7\cdot10^{-3}, 3.7\cdot10^{-5}, 2.1\cdot10^{-7}$ at $s=10,20,30$ (rate $\approx0.5$).
For the unsquared defect, $\sup_k\lvert u_{k+1}(s+\frac12)-u_k(s)\rvert\approx e^{-0.457s}$
($2.1\cdot10^{-2}$, $2.5\cdot10^{-3}$, $1.5\cdot10^{-5}$, $1.9\cdot10^{-9}$ at $s=5,10,20,40$).

## 3. The self-shift pair: D-P and D-Z [proved]

Throughout §§3–5: $f\equiv1$, data finitely supported in $[0,1]$ (zero data included). Put $w_j(t):=u_{j+1}(t+\frac12)$ and
$g(t):=u_0(t+\frac12)^2$. Then $w_0'=g-w_0w_1$ and $w_j'=w_{j-1}^2-w_jw_{j+1}$: $w$ solves the chain with forcing $g$ (note
$g\le\frac92$; $w$ need not be admissible, which is never used). Define
$$Z_j(t):=\sum_{k\ge j}\big(w_k(t)^2-u_k(t)^2\big)=T_{j+1}(t+\tfrac12)-T_j(t)\qquad(j\ge0),$$
so that $Z_j-Z_{j+1}=w_j^2-u_j^2=P_j(t)$.

**Lemma D-P (energy-phase pinning).** $Z_0(t)=2\int_t^{t+1/2}u_0(s)\,ds-u_0(t+\frac12)^2$, and
$\lvert Z_0(t)\rvert\le4.69\,m\,e^{-t/2}$.

*Proof.* By (F4), $T_1(t+\frac12)=T_0(t+\frac12)-u_0(t+\frac12)^2$ and $T_0(t+\frac12)-T_0(t)=2\int_t^{t+1/2}u_0$. Split
$Z_0=2\int_t^{t+1/2}(u_0-1)-(u_0(t+\frac12)^2-1)$ and use (F3) with $j=0$ and (F2):

- $2\int_t^{t+1/2}\sqrt2me^{-s/2}ds=4\sqrt2(1-e^{-1/4})me^{-t/2}=1.2514\,me^{-t/2}$;
- $\lvert1-u_0^2\rvert\le\lvert1-u_0\rvert(1+\frac3{\sqrt2})\le\sqrt2e^{-1/4}(1+\frac3{\sqrt2})me^{-t/2}=3.4378\,me^{-t/2}$. ∎

So the total energies of $u(\cdot)$ and of its half-period shift agree up to $O(e^{-t/2})$. This is what pins the phase of the
front (see §6, translation mode).

**Lemma D-Z.** For $j\ge1$ and $t\ge0$ (with $a_j>0$ by (F0), also at $t=0$ since $w_j(0)=u_{j+1}(\frac12)>0$):
$$Z_j'=2(w_{j-1}^2w_j-u_{j-1}^2u_j)=a_j(Z_{j-1}-Z_j)+b_j(Z_j-Z_{j+1}),\qquad a_j=u_j+w_j,\quad b_j=\frac{u_{j-1}^2+w_{j-1}^2}{u_j+w_j}.$$
Also $Z_0'=2(gw_0-u_0)$.

*Proof.* The first equality is (F4) applied to $u$ and to $w$. For the second, expand
$(u_j+w_j)(w_{j-1}^2-u_{j-1}^2)+(u_{j-1}^2+w_{j-1}^2)(w_j-u_j)=2w_{j-1}^2w_j-2u_{j-1}^2u_j$. ∎

The coefficients satisfy $a_j\ge0$ and $b_j\ge0$, but the upper off-diagonal of the linear system is $-b_j\le0$, so the
$Z$-system has no comparison principle (consistent with C6).

## 4. D-E — the weighted $Z$-energy [proved]

Fix $q\in[2,3]$ and a Lipschitz $\varphi:\mathbb R\to\mathbb R$ with $\lvert\varphi'\rvert\le L$. Put $x_j(t)=j-2t$,
$$\rho_j(t)=e^{\varphi(x_j(t))}a_j(t)^{-q}\ (j\ge1),\qquad E(t)=\tfrac12\sum_{j\ge1}\rho_jZ_j^2,\qquad
c_j:=\frac{u_ju_{j+1}+w_jw_{j+1}}{u_j+w_j}\le\max(u_{j+1},w_{j+1}).$$

**Lemma D-E.** $E$ is finite and locally absolutely continuous on $[0,\infty)$. For a.e. $t$,
$$E'=\sum_{j\ge1}m_jZ_j^2+2\sum_{j\ge1}o_jZ_jZ_{j+1}+\rho_1a_1Z_0Z_1,\qquad m_j=\tfrac12\dot\rho_j-\rho_j(a_j-b_j),\quad
o_j=\tfrac12(\rho_{j+1}a_{j+1}-\rho_jb_j).$$
Moreover $\dot a_j=a_j(b_j-c_j)$, so that
$$\frac{m_j}{\rho_j}=-\varphi'(x_j)-\Big(\frac q2-1\Big)b_j-a_j+\frac q2c_j .\tag{4.1}$$

*Proof.*

1. *Identity.* $\dot a_j=u_{j-1}^2+w_{j-1}^2-(u_ju_{j+1}+w_jw_{j+1})=a_jb_j-a_jc_j$. Then
   $\dot\rho_j/\rho_j=-2\varphi'(x_j)-q(b_j-c_j)$, which gives (4.1).
2. *Formal computation.* $E'=\sum\frac12\dot\rho_jZ_j^2+\sum\rho_jZ_j[a_jZ_{j-1}-(a_j-b_j)Z_j-b_jZ_{j+1}]$. Re-indexing
   $\sum_{j\ge2}\rho_ja_jZ_{j-1}Z_j=\sum_{j\ge1}\rho_{j+1}a_{j+1}Z_jZ_{j+1}$ leaves the term $\rho_1a_1Z_0Z_1$ from $j=1$.
3. *Summability.* Fix $[t_1,t_2]$. Let $u_k^*(t)=\max_{s\le t}u_k(s)$. For $k>j_0$, $u_{k+1}\le\int_0^tu_k^2$ gives
   $u^*_{k+1}(t)\le t\,u_k^*(t)^2$. By (F4) choose $k_0>j_0$ with $(t_2+\frac12)u^*_k(t_2+\frac12)\le\frac14$ for $k\ge k_0$. Then,
   for $k\ge k_0$ and $s\le t_2+\frac12$:
   - $u^*_{k+1}(s)\le\frac14u^*_k(s)$, hence $\sum_{l\ge k}u_l^*(s)^2\le\frac{16}{15}u_k^*(s)^2$;
   - from $u_k'\ge-u_ku_{k+1}$, $u_k(s)\ge u_k(r)e^{-\int_r^su_{k+1}}\ge e^{-1/16}u_k(r)$ for $r\le s$, i.e. $u_k(s)\ge e^{-1/16}u_k^*(s)$.

   With $A_j^*:=u_j^*(t)+u_{j+1}^*(t+\frac12)\le1$ we get, for $j>k_0$ and $t\in[t_1,t_2]$:
   - $e^{-1/16}A_j^*\le a_j\le A_j^*$ and $\lvert Z_j\rvert\le\frac{16}{15}A_j^{*2}$;
   - $\lvert Z_j'\rvert\le2A_{j-1}^{*2}A_j^*$ and $b_j\le e^{1/16}A_{j-1}^{*2}/A_j^*$.

   Hence each of $\rho_jZ_j^2$, $\lvert\dot\rho_j\rvert Z_j^2$, $\rho_j\lvert Z_jZ_j'\rvert$, $\rho_jb_j\lvert Z_jZ_{j\pm1}\rvert$ and
   $\rho_ja_j\lvert Z_jZ_{j-1}\rvert$ is at most $C\,e^{\varphi(x_j)}A_j^{*(3-q)}A_{j-1}^{*2}\le Ce^{\lvert\varphi(0)\rvert+L\lvert x_j\rvert}A_{j-1}^{*2}$,
   using $q\le3$ and $A^*\le1$. This is summable in $j$ uniformly on $[t_1,t_2]$, since $A^*_{j-1}$ decays factorially. The
   finitely many sites $j\le k_0$ have $a_j\ge\min>0$ on $[t_1,t_2]$ and Lipschitz terms. So the series of derivatives converges
   absolutely and uniformly, $E$ is absolutely continuous, and the re-indexing in step 2 is legitimate. ∎

**Normalized form.** Put $\xi_j=\sqrt{\rho_j}Z_j$, so $\lVert\xi\rVert_2^2=2E$. Then
$E'=\langle\xi,N\xi\rangle+\rho_1a_1Z_0Z_1$ with $N$ symmetric tridiagonal:
$$N_{jj}=\frac{m_j}{\rho_j}\ \text{(4.1)},\qquad N_{j,j+1}=\tfrac12\big(e^{\Delta_j/2}a_{j+1}-e^{-\Delta_j/2}b_j\big),\qquad
\Delta_j=\log\frac{\rho_{j+1}}{\rho_j}=\varphi(x_j+1)-\varphi(x_j)-q\log\frac{a_{j+1}}{a_j}.$$
By the absolute convergence above, $\langle\xi,N\xi\rangle$ is the limit of the truncated forms. So "$N(t)\le-\gamma$ on finitely
supported vectors" implies $\langle\xi(t),N(t)\xi(t)\rangle\le-\gamma\lVert\xi(t)\rVert^2$.

*Why this weight.* For a static weight $e^{\varphi}$, $N_{jj}=-\varphi'-(a_j-b_j)$. At the leading edge $b_j\approx u_{j-1}^2/u_j$ is
huge (numerically $b\approx21.4\cdot2^{x}$), so no static weight works (§8). The factor $a_j^{-q}$ contributes
$-\frac q2(b_j-c_j)$, because $b_j$ is exactly the $(u_j,w_j)$-weighted average of the growth rates
$u_{j-1}^2/u_j,\ w_{j-1}^2/w_j$. For $q>2$ the anti-diffusion turns into strong damping $-(\frac q2-1)b_j$, with no condition on
the ratio $u_j/w_j$. (The earlier weight $(u_jw_j)^{-p}$ needs $\alpha_j/\beta_j\le p/(2-p)$ at the tip.)

## 5. D-C — conditional theorem [conditional on ML-Z]

**Hypothesis ML-Z$(\varphi,q,\gamma,T_0)$.** For a.e. $t\ge T_0$, $\langle\xi,N(t)\xi\rangle\le-\gamma\lVert\xi\rVert^2$ for all
finitely supported $\xi$.

**Theorem D-C.** Let $f\equiv1$, data finitely supported in $[0,1]$, $m=\sup_k\lvert u_k(0)-1\rvert\le1$, and $q\in[2,3]$. Let
$\varphi$ be Lipschitz with $\varphi\ge\varphi_*$ on $\mathbb R$ and $\varphi(x)\le\varphi^b+k_1\lvert x\rvert$ for $x\le0$, where
$0<k_1<\frac12$. Put $\mu=\frac12-k_1$. Assume ML-Z$(\varphi,q,\gamma,T_0)$ with $T_0\ge3$ and $\gamma\ne\mu$, and put
$\nu=\min(\gamma,\mu)$. Define
$$K_0=\sup_{k,\ s\le T_0+\frac12}u_k(s),\qquad \bar F=\sqrt{2E(T_0)}+\frac{4.69\,m\,e^{\varphi^b/2}e^{-\mu T_0}}{\lvert\gamma-\mu\rvert},$$
$$A=\max(\tfrac92,K_0^2)+21.2\,m\,e^{-T_0/2},\qquad B=\frac{2^{1+q/2}e^{-\varphi_*/2}\bar F}{1-e^{-\nu/2}} .$$
Then $\sup_{j,t}u_j(t)\le\kappa_{\max}$, the positive root of $\kappa^2=A+B\kappa^{q/2}$. In particular
$\sup u\le\max\{\sqrt{2A},(2B)^{2/(4-q)}\}$.

*Proof.*

1. *Forcing.* For $t\ge3$, (F3) gives $u_1\ge1-2e^{-3/2}>0.55$ and $w_1=u_2(t+\frac12)\ge1-2\sqrt2e^{-7/4}>0.50$, so $a_1\ge1$.
   Hence $\sqrt{\rho_1}\,a_1=e^{\varphi(x_1)/2}a_1^{1-q/2}\le e^{\varphi(x_1)/2}\le e^{\varphi^b/2}e^{k_1t}$, since
   $x_1=1-2t<0$ and $\lvert x_1\rvert\le2t$. By D-P,
   $\lvert\rho_1a_1Z_0Z_1\rvert\le S(t)\lVert\xi\rVert$ with $S(t)=4.69\,m\,e^{\varphi^b/2}e^{-\mu t}$.
2. *Decay.* With $F=\lVert\xi\rVert=\sqrt{2E}$, D-E and ML-Z give $(F^2/2)'\le-\gamma F^2+SF$ a.e. on $[T_0,\infty)$. So
   $F_\epsilon=\sqrt{F^2+\epsilon^2}$ satisfies $F_\epsilon'\le-\gamma F^2/F_\epsilon+S$, and letting $\epsilon\to0$ in the integrated form,
   $F(t)\le e^{-\gamma(t-T_0)}F(T_0)+\int_{T_0}^te^{-\gamma(t-s)}S(s)ds\le\bar Fe^{-\nu(t-T_0)}$. For the last step write
   $e^{-\gamma(t-s)-\mu s}\le e^{-\mu T_0}e^{-\nu(t-T_0)}e^{-(\gamma-\nu)(t-s)-(\mu-\nu)(s-T_0)}$; one of the two exponents vanishes
   and the other is $\lvert\gamma-\mu\rvert$.
3. *Pointwise.* Let $\kappa(t)=\sup_{k,\,s\le t}u_k(s)$. For $j\ge1$,
   $\lvert P_j\rvert=\lvert Z_j-Z_{j+1}\rvert\le F(\rho_j^{-1/2}+\rho_{j+1}^{-1/2})$ with
   $\rho_j^{-1/2}=e^{-\varphi(x_j)/2}a_j^{q/2}\le e^{-\varphi_*/2}(2\kappa(s+\frac12))^{q/2}$ at time $s$. Also
   $\lvert P_0\rvert\le\lvert Z_0\rvert+\lvert Z_1\rvert$. Hence
   $\pi(s)\le4.69me^{-s/2}+2^{1+q/2}e^{-\varphi_*/2}\kappa(s+\frac12)^{q/2}F(s)$.
4. *Shift reduction from $T_0$.* For $t\ge T_0$ let $n=\lfloor2(t-T_0)\rfloor$ and $\tau=t-\frac n2\in[T_0,T_0+\frac12)$.
   Telescoping as in D-S for $\min(j,n)$ steps,
   $u_j(t)^2\le\max(\frac92,K_0^2)+\sum_{i=1}^{n}\pi(t-\frac i2)$. All times satisfy $t-\frac i2\ge T_0$ and
   $t-\frac i2+\frac12\le t$. Summing the geometric series ($l=n-i$):
   $\sum_i4.69me^{-(t-i/2)/2}\le4.69me^{-T_0/2}/(1-e^{-1/4})=21.2me^{-T_0/2}$ and
   $\sum_ie^{-\nu(t-i/2-T_0)}\le(1-e^{-\nu/2})^{-1}$. Hence $\sup_ju_j(t)^2\le A+B\kappa(t)^{q/2}$ for $t\ge T_0$, and
   $\le K_0^2\le A$ for $t\le T_0+\frac12$. Taking sup over $s\le t$: $\kappa(t)^2\le A+B\kappa(t)^{q/2}$ for every $t$.
   Since $q/2\le\frac32<2$, the set $\{\kappa\ge0:\kappa^2\le A+B\kappa^{q/2}\}$ is $[0,\kappa_{\max}]$. If
   $\kappa>\max(\sqrt{2A},(2B)^{2/(4-q)})$, then $\kappa^2/2>A$ and $\kappa^2/2>B\kappa^{q/2}$. ∎

*Remarks.*

- (i) By D-R, the theorem for zero data gives D1 for every $c$, conditional on ML-Z for the single trajectory $U$.
- (ii) The constant is poor because the only rigorous boundary rate is C3's $e^{-t/2}$. With the weight of §7 ($\varphi_*=0$,
  $\varphi^b=7.07$, $k_1=0.3$, $q=2.711$, $\gamma=0.1016$), $T_0=40$ gives $\bar F\approx0.55$, $B\approx57$ and
  $\kappa_{\max}\approx5\cdot10^2$. The true $\lvert Z_0\rvert$
  decays like $e^{-(1.0\text{ to }1.3)t}$ [numerical]. A rate-1 version of C3 would allow larger $k_1$ and a near-sharp constant.
  (C3 needs $\theta\ge\frac12$, because $q_\theta$ can be negative at front tips when $\theta<\frac12$.)
- (iii) The hypothesis is a pointwise-in-time spectral condition on a tridiagonal matrix built from the state at time $t$ and
  $t+\frac12$. It is local in time, checkable, and satisfied with margin along the computed orbit (§7). It does presuppose that
  the orbit stays near the front profile, so D-C is a *mechanism theorem*, not a proof of D1.

## 6. The leading edge

**Lemma D-T (tail block) [proved].** Fix $t$, $q\in(2,3]$, and $J\ge2$. Suppose $\lvert\varphi'\rvert\le L_T$ on $[x_J,\infty)$
and $\lvert\varphi(x_{j+1})-\varphi(x_j)\rvert\le L_T$ for $j\ge J$. Suppose there are $C_1>0$ and $\eta\in(0,\frac14]$ with
$$a_{j+1}\le C_1a_j^2\ (j\ge J-1),\qquad C_1a_{J-1}\le\eta .\tag{T1}$$
Put $\theta=e^{L_T/2}\eta(1+\eta)$ and assume $\frac q2-1-2\theta>0$. Then for every finitely supported $\xi$ with support in
$\{j\ge J\}$,
$$\langle\xi,N\xi\rangle\le-\gamma_T\lVert\xi\rVert^2,\qquad
\gamma_T=\frac{\frac12(\frac q2-1-2\theta)-\frac q2\eta}{C_1}-L_T .$$

*Proof.*

1. By induction, $C_1a_j\le\eta$ and $a_{j+1}\le\eta a_j\le\eta/C_1$ for $j\ge J-1$.
2. From $\frac12(u+w)^2\le u^2+w^2\le(u+w)^2$: $\frac{a_{j-1}^2}{2a_j}\le b_j\le\frac{a_{j-1}^2}{a_j}$. Hence $b_j\ge1/(2C_1)$ and
   $\sqrt{b_jb_{j+1}}\ge\frac12a_{j-1}\sqrt{a_j/a_{j+1}}$.
3. Write $N_{j,j+1}=\frac12(e^{\delta_j/2}X_1-e^{-\delta_j/2}X_2)$ with $X_1=a_j^{q/2}a_{j+1}^{1-q/2}$ and
   $X_2=(a_{j+1}/a_j)^{q/2}b_j$.
   - $X_1/\sqrt{b_jb_{j+1}}\le2\frac{a_j}{a_{j-1}}(\frac{a_{j+1}}{a_j})^{(3-q)/2}\le2C_1a_{j-1}\le2\eta$.
   - $X_2/\sqrt{b_jb_{j+1}}\le2(\frac{a_{j+1}}{a_j})^{(q+1)/2}\frac{a_{j-1}}{a_j}\le2C_1^{(q+1)/2}a_j^{(q-1)/2}a_{j-1}\le2(C_1a_{j-1})^q\le2\eta^2$.

   So $\lvert N_{j,j+1}\rvert\le\theta\sqrt{b_jb_{j+1}}$.
4. By (4.1) and $c_j\le a_{j+1}$: $N_{jj}\le L_T-(\frac q2-1)b_j+\frac q2\eta/C_1$.
5. Using $2\sqrt{b_jb_{j+1}}\lvert\xi_j\xi_{j+1}\rvert\le b_j\xi_j^2+b_{j+1}\xi_{j+1}^2$,
   $\langle\xi,N\xi\rangle\le\sum_j[L_T+\frac q2\eta/C_1-(\frac q2-1-2\theta)b_j]\xi_j^2$. Conclude with $b_j\ge1/(2C_1)$. ∎

Only *upper* information enters (T1). No relative closeness of $u_j$ and $w_j$ is needed at the tip. Example: $q=2.711$,
$\eta=0.01$, $L_T=1$ give $\gamma_T=0.147/C_1-1$, which is large for $C_1=1/(2\lambda_*)$ with $\lambda_*\approx20$. The coupling of
the tail block to the window is one entry $N_{J-1,J}$. If the window block is $\le-\gamma_W$, then $N\le-\gamma$ follows from the
$2\times2$ test $N_{J-1,J}^2<(\gamma_W-\gamma)(\gamma_T-\gamma)$.

*Crude version of (T1) [proved].* By the far-tail estimates in the proof of D-E,
$u_{k+1}(t)\le t\,u_k^*(t)^2\le te^{1/8}u_k(t)^2$, and the same for $w$. So (T1) holds at every fixed $t$ for $j\ge k_0(t)$, with
$C_1=e^{1/8}(t+\frac12)$. This gives $\gamma_T\approx0.13/(t+\frac12)-L_T$, which is not uniform in $t$. The next lemma gives
(T1) uniformly in $t$.

**Lemma D-LE (leading edge) [proved].** Let $f\equiv1$, data supported in $[0,j_0]$, $t>0$, $x_*>j_0$, $\lambda_*>0$,
$\beta\in[0,1)$ and $\delta\in(0,1]$ with
$$2^\beta\delta\le\lambda_*,\qquad\delta\le(2^{1-\beta}-1)\lambda_* .\tag{6.1}$$
Put $\Lambda(x)=\lambda_*2^{\beta(x-x_*)}$. Define the tail region $\mathcal R=\{(j,s):0\le s\le t,\ x_j(s)\ge x_*\}$ and the strip
$\mathcal S=\{(i,s):0<s\le t,\ x_*-1\le x_i(s)<x_*\}$. Assume

> (S1) $u_i(s)\le\delta$ and $u_i'(s)\ge\Lambda(x_i(s))\,u_i(s)$ for all $(i,s)\in\mathcal S$.

Then for all $(j,s)\in\mathcal R$ with $s>0$:

- (a) $u_j'(s)\ge\Lambda(x_j(s))u_j(s)$;
- (b) $u_j(s)\le u_{j-1}(s)^2/(2\Lambda(x_j(s)-1))$;
- (c) $u_j(s)\le\delta/2$.

Consequently (T1) holds at every $s\le t-\frac12$ for all sites with $x_{j+1}(s)\ge x_*$, with
$$C_1=2^{\beta-1}/\lambda_*,\qquad a_{J-1}\le2\delta\ \text{for}\ x_{J-1}\in[x_*-1,x_*)\ \text{(so one may take $\eta=2^\beta\delta/\lambda_*$)}.$$

*Proof.* Sites leave $\mathcal R$ as time increases ($x_j(s)$ decreases) and never enter it. For $(j,s)\in\mathcal R$ and
$0<r\le s$, $x_{j-1}(r)=x_j(s)-1+2(s-r)\ge x_*-1$, so $(j-1,r)\in\mathcal R\cup\mathcal S$. Also $u_j(0)=0$ for
$(j,0)\in\mathcal R$, since $j\ge x_*>j_0$. Let $M=1+t$ (B1) and $\epsilon=\delta/(2M^2)$. We prove by induction on $n$ the claim
C$(n)$: (a)–(c) hold on $\mathcal R\cap\{s\le n\epsilon\}$. C$(0)$ is trivial since $u\equiv0$ there. Assume C$(n)$ and let
$I=[n\epsilon,(n+1)\epsilon]$.

1. *Forward bound.* If $(j,s)\in\mathcal R$ with $s\in I$, then $(j,n\epsilon)\in\mathcal R$, so $u_j(n\epsilon)\le\delta/2$ by C$(n)$.
   Hence $u_j(s)\le u_j(n\epsilon)+\int_{n\epsilon}^su_{j-1}^2\le\delta/2+\epsilon M^2=\delta$.
2. *Induction on $j$.* Suppose (a) holds for site $j-1$ on $(\mathcal R\cup\mathcal S)\cap\{0<r\le(n+1)\epsilon\}$. It holds there
   by (S1), by C$(n)$, or by the induction hypothesis on $I$. Let $(j,s)\in\mathcal R$ with $s\in I$.
   - For $0<r\le s$: $\frac{d}{dr}\log u_{j-1}(r)\ge\Lambda(x_{j-1}(r))\ge\Lambda(x_{j-1}(s))$, because $\Lambda$ is nondecreasing and
     $x_{j-1}(r)\ge x_{j-1}(s)$. Here $u_{j-1}>0$ by (F0). So $u_{j-1}(r)\le u_{j-1}(s)e^{-\Lambda(x_{j-1}(s))(s-r)}$.
   - Hence $u_j(s)=\int_0^su_{j-1}(r)^2e^{-\int_r^su_{j+1}}dr\le\int_0^su_{j-1}^2\le u_{j-1}(s)^2/(2\Lambda(x_j(s)-1))$, which is (b).
   - Since $u_{j-1}(s)\le\delta$ (by (S1) or step 1), $u_j(s)\le2^\beta\delta^2/(2\lambda_*)\le\delta/2$, which is (c).
   - Finally, by (b), step 1 for $u_{j+1}(s)$, and (6.1),
     $u_j'/u_j=u_{j-1}^2/u_j-u_{j+1}\ge2^{1-\beta}\Lambda(x_j)-\delta\ge\Lambda(x_j)+(2^{1-\beta}-1)\lambda_*-\delta\ge\Lambda(x_j)$,
     which is (a).

   The induction on $j$ starts from sites that never lie in $\mathcal R$ during $I$. So C$(n+1)$ holds, and finitely many steps
   cover $[0,t]$.

For (T1): $w_j(s)=u_{j+1}(s+\frac12)$ and $x_{j+1}(s+\frac12)=x_j(s)$. So (b) applied to $u$ at times $s$ and $s+\frac12$ gives
$a_j\le(u_{j-1}^2+w_{j-1}^2)/(2\Lambda(x_j-1))\le2^{\beta-1}a_{j-1}^2/\lambda_*$ when $x_j(s)\ge x_*$. Strip sites have
$u,w\le\delta$. ∎

*Remark.* The same proof works for a strip $[x_*(s)-1,x_*(s))$ that moves backward, with $x_*$ nonincreasing and 2-Lipschitz and
$\Lambda$ measured from $x_*(s)$. This allows a strip at $x_*=1$ at early times and $x_*=0$ at late times (§9).

[numerical] (S1) along the zero-data orbit for all $s\in(0,40]$ with $\beta=\frac12$ (`d12`, `d15`):

| strip cut $x_*$ | $\lambda_*$, all $s\le40$ | $\lambda_*$, $s\ge10$ | max $u$ in strip | strip values, $s\ge10$ |
|---|---|---|---|---|
| $0$ | $3.93$ | $13.8$ | $0.31$ | $[7\cdot10^{-6},1.3\cdot10^{-2}]$ |
| $1$ | $8.45$ | $29.7$ | $0.042$ | $[10^{-12},8\cdot10^{-6}]$ |
| $2$ | $19.7$ | — | $1.2\cdot10^{-4}$ | — |

In each case the minimum over all times sits at $s\approx0.5$. With $x_*=1$, $\lambda_*=8.45$, $\delta=0.042$: (6.1) holds,
$C_1=0.084$, $\eta=0.0070$, and D-T with $L_T=0$ (flat $\varphi$ for $x\ge1$, see below) gives an **analytic tail bound
$\gamma_T=1.93$**. The numerical tail-block eigenvalue is $\le-15.9$. Measured $\max a_{j+1}/a_j^2$ for $x_j\ge1$ is $0.0057$, so
(b) is conservative.

**Lemma D-B (localization; bulk) [proved].**

- (i) *IMS localization.* Let $N$ be symmetric tridiagonal on $\ell^2(\{j\ge1\})$, and let $\chi_k\ge0$ satisfy
  $\sum_k\chi_k(j)^2=1$. Then
  $$\langle\xi,N\xi\rangle\le\Big(\max_k\lambda_k+\max_j\lvert N_{j,j+1}\rvert D_j\Big)\lVert\xi\rVert^2,\qquad
  D_j=\sum_k(\chi_k(j)-\chi_k(j+1))^2,$$
  where $\lambda_k$ is the top of the form of the principal block on $\operatorname{supp}\chi_k$.
- (ii) *Bulk.* For a block of rows with $\varphi'=-k_1$ (i.e. $x_j<-10$ for $W^*$) and with
  $\lvert u_i-1\rvert,\lvert w_i-1\rvert\le\varepsilon\le0.005$ for all $i$ involved, Gershgorin within the block gives
  $\lambda_B\le k_1-1+2e^{-k_1/2}-e^{k_1/2}+18\varepsilon$ for $k_1=0.3$, $q=2.711$. That is $\lambda_B\le-0.1404+18\varepsilon$.

*Proof.*

- (i) Using $\sum_k\chi_k(i)\chi_k(j)=1-\frac12\sum_k(\chi_k(i)-\chi_k(j))^2$,
  $\langle\xi,N\xi\rangle=\sum_k\langle\chi_k\xi,N\chi_k\xi\rangle+\sum_jN_{j,j+1}\xi_j\xi_{j+1}D_j$. Then use
  $\lvert\xi_j\xi_{j+1}\rvert\le\frac12(\xi_j^2+\xi_{j+1}^2)$ and $\sum_k\lVert\chi_k\xi\rVert^2=\lVert\xi\rVert^2$.
- (ii) With $u,w\in[1-\varepsilon,1+\varepsilon]$: $a\in[2-2\varepsilon,2+2\varepsilon]$,
  $b\in[(1-\varepsilon)^2/(1+\varepsilon),(1+\varepsilon)^2/(1-\varepsilon)]\subset[1-3\varepsilon,1+3.1\varepsilon]$,
  $c\in[1-\varepsilon,1+\varepsilon]$ and $\lvert\log(a_{j+1}/a_j)\rvert\le2.01\varepsilon$.
  - By (4.1), $N_{jj}\le k_1-1+(2q-1)\varepsilon=k_1-1+4.42\varepsilon$.
  - $N_{j,j+1}=\frac12(e^{\Delta/2}a_{j+1}-e^{-\Delta/2}b_j)$ with $\Delta\in-k_1\pm2.01q\varepsilon$ lies in
    $[0,\ 0.2798+6.58\varepsilon]$ (using $e^x\le1+x+x^2$ for $x\le1$).
  - The row sum is at most $-0.1404+17.6\varepsilon$. ∎

**Reduction of ML-Z to three front-local conditions.** Use pieces bulk $x<x_b$, window $[x_b-\ell,x_*)$, tail $x\ge x_*$, with a
$\cos/\sin$ ramp on $[x_b-\ell,x_b]$ (so $D_j\le(\pi/2\ell)^2$) and a sharp cut at $x_*$. D-B, D-LE and D-T give
$$\lambda_{\max}(N(t))\le\max\{\lambda_W(t),\ -0.1404+18\varepsilon_B,\ -\gamma_T\}+\max_j\lvert N_{j,j+1}\rvert D_j .$$
[numerical] With $x_b=-16$, $\ell=10$, $x_*=1$ and the flat-tail weight, at every snapshot $t\in[12,39.5]$ (`d14`, `d17`):

- the 27-site window block has $\lambda_W\le-0.1016$;
- the wake satisfies $\varepsilon_B=\max_{x\le-15}(\lvert u-1\rvert,\lvert w-1\rvert)\le8.2\cdot10^{-4}$, so the bulk bound is
  $\le-0.126$ (actual $-0.140$);
- $\gamma_T=1.93$ (analytic);
- the localization error is $0.0069$.

So the total is $\le-0.0948$.

**Translation mode.**

**Translation mode.**

- [proved, trivial] On $\mathbb Z$, a travelling wave and its translates are solutions at constant mutual distance in any
  translation-invariant metric. So no strict contraction of $e$-differences $u-\tilde u$ can hold near the wave.
- [heuristic] On the half-line, the integrated variable excludes this mode. A translate changes the total energy, so
  $Z_j\to\text{const}\ne0$ behind the front, which has infinite $e^{k_1\lvert x\rvert}$-weighted norm. Meanwhile D-P forces
  $Z_0\to0$. This is the lattice analogue of the integrated-variable (anti-derivative) method for viscous shocks, with energy
  playing the role of mass.

## 7. Numerical evidence for ML-Z [numerical]

The orbit is computed with RK4, $dt=0.0025$, copy closure, $N=3.2T+140$ sites, $T=40$, snapshots every $0.01$, and the shift
$\frac12$ equal to 50 snapshots. The window is all sites $j\ge1$ with $u_j,w_j>10^{-250}$, i.e. up to $x\approx5$; beyond that is
D-T territory.

**The weight $W^*$** (`code_D/d06_weight_final.npy`): $q=2.711$. $\varphi$ is piecewise linear on the knots
$x=-10,\dots,5$, with values (min normalized to 0)
`7.073, 6.656, 6.205, 5.700, 5.230, 5.003, 4.725, 3.672, 2.715, 2.159, 1.951, 3.262, 4.788, 0.296, 0.000, 15.407`.
The slope is $-k_1=-0.3$ left of $-10$ and $+6.20$ right of $5$. It was found by minimizing the soft-max over phases of
$\lambda_{\max}(N)$ (`d06_zq.py`, Nelder–Mead then Powell, $q$ free, $k_1\le0.45$).

| check | result |
|---|---|
| identity of D-E vs finite differences of $E$, $t\in\{6.1,7.8,10.4,15.2,20.1,25.3\}$ | relative error $\le1.5\cdot10^{-4}$ (`d09`) |
| $\sup_{t\in[T_0,40]}\lambda_{\max}(N(t))$, every snapshot (`d10`) | $T_0=4$: $+0.046$; $5$: $-0.017$; $6$: $-0.057$; $7$: $-0.082$; $8$: $-0.095$; $10,15,20,30$: $-0.10165$ |
| periodicity | for $t\ge20$ the maximum over one half-period is $-0.10165$ to 5 digits at every base time (the front profile is time-periodic) |
| truncation level $u_{\min}\in[10^{-290},10^{-60}]$ | identical eigenvalues |
| flat tail: $\varphi\equiv\varphi(x_f)$ for $x\ge x_f$, $x_f\in\{1,2,3\}$ (`d12`) | identical margin $-0.10165$, so the tail part of $W^*$ is irrelevant and $L_T=0$ is free |
| block reduction (D-B + D-LE + D-T), $x_b=-16$, $\ell=10$, $x_*=1$ (`d17`) | bound $\le-0.0948$ at every snapshot of $[12,39.5]$ |
| dependence on $k_1$ | front-limited: $-0.10165$ for $k_1\in[0.25,0.45]$. Bulk symbol rate is $1-k_1-2e^{-k_1/2}+e^{k_1/2}$ ($0.118$ at $0.25$, $0.140$ at $0.3$) |
| dependence on $q$ ($\varphi$ fixed) | $q=2$: $+1.94$; $2.5$: $-0.072$; $2.711$: $-0.1017$; $3$: $-0.033$. Re-optimized $\varphi$ at $q=2$: $+0.18$ |
| iid relative perturbations of $(u,w,g)$, all sites (runs with $k_1=0.45$; front-limited, see the $k_1$ row) | 1%: $-0.118$; 3%: $-0.002$; 5%: $+0.08$; failures localize in the wake at $x\approx-5$ (`d07`, `d08`) |
| same, perturbing only $x\le1$ | 3%: $-0.072$; 5%: $-0.009$ |
| phase error $w_j=u_{j+1}(t+\frac12+d)$ | $d\in[-0.2,0.1]$: $\le-0.063$; $d=0.2$: $+0.016$ |
| other finitely supported data, $f\equiv1$, same $W^*$ re-centred at the front (`d11`); max over a half-period at $t_0=20/30/39$ | ones on $j\le4$: $-0.093/-0.093/-0.093$; uniform$[0,1]$ on $j\le20$: $-0.061/-0.096/-0.096$; $0.5$ on $j\le10$: $-0.096/-0.096/-0.096$; ones on $j\le30$: $-0.094/-0.094/-0.094$; alternating on $j\le19$: $-0.093/-0.095/-0.095$. At $t_0=10$–$15$ three cases are still positive (transients) |
| decay of $F=\sqrt{2E}$, front window $x\in[-10,2]$ | $3.5\cdot10^{-3}, 3.0\cdot10^{-5}, 2.6\cdot10^{-7}, 5.2\cdot10^{-9}$ at $t=10,20,30,39.5$ (rate $\approx0.47\gg\gamma$) |
| $\lvert Z_0\rvert$ | $2.0\cdot10^{-3}, 8.8\cdot10^{-6}, 7.1\cdot10^{-8}, 9.5\cdot10^{-11}$ at $t=5,10,15,20$ (rate $1.0$–$1.3$), then an RK4 floor $1.6\cdot10^{-11}$ |

Note: the back part of $F$ grows for $t\ge30$ in the computation. That is the RK4 floor of $Z_0$ times $\sqrt{\rho_1}\sim e^{k_1t}$,
an artifact; the window part keeps decaying.

Log-scale perturbations $u_j\mapsto u_j^{1+\eta_j}$ at the tip with $\eta=3\%$ give positive eigenvalues. These perturbations
violate $u_{j+1}\le\int u_j^2$, i.e. (T1), so they are not states of the dynamics. The relevant robustness class is
"relative closeness in the window plus (T1) at the tip", which is the tube in §9.

## 8. Failed routes [failed]

- **Static weights $e^{\varphi(j-2t)}$ for the $Z$-energy.** $N_{jj}=-\varphi'-(a_j-b_j)$ is $+\infty$-large at the tip, since
  $b_j\approx21.4\cdot2^x$ [numerical]. [failed]
- **$\rho=e^{\varphi}(u_jw_j)^{-p}$ with $p\le1$, or $e^{\varphi}a_j^{-q}$ with $q\le2$.** The optimized maximum is $+0.18$ in both
  cases [numerical]. For $q<2$, (4.1) has $+(1-\frac q2)b_j$, which is unbounded at the tip. The $uw$-weight with $p=2$ has
  off-diagonals $\approx e^{\delta\varphi/2}(r_j\alpha_{j+1}+\beta_{j+1}/r_j)$ with $r_j=w_j/u_j$, which blow up unless $r\equiv1$
  (overflow in the optimizer). [failed]
- **Unweighted $Z$-energy or $k_1=0$ behind the front.** In the bulk ($a=2$, $b=1$) the symbol is
  $k_1-1+\lvert2e^{-k_1/2}-e^{k_1/2}\rvert$, which equals $0$ at $k_1=0$ (constant modes are neutral) [proved, symbol computation].
  [failed] for strict decay.
- **$e$-variable (C4-type) moving-frame energies of the pair $(u,w)$.** These run into the translation mode (§6). [failed]
- **Earlier boundary row.** An earlier version of these notes used the $j=0$ row $\frac12\dot\rho_0-\rho_0(a_0-b_0)$. The correct
  row is $\frac12\dot\rho_0+\rho_0b_0>0$, because $Z_{-1}$ is not a variable. The fix is to treat $Z_0$ as forcing (D-P). By
  Cauchy interlacing the old bound $-0.1017$ still bounds the $j\ge1$ block.

## 9. The smallest missing lemma

**ML-Z.** There are $T_0<\infty$ and $\gamma>0$ such that, along the trajectory $U$ ($f\equiv1$, zero data) and with the weight
$W^*$ of §7, $N(t)\le-\gamma$ on $\ell^2(\{j\ge1\})$ for a.e. $t\ge T_0$. Here $N$ is the normalized tridiagonal matrix of §4, an
explicit function of $u(t)$ and $u(t+\frac12)$. Any Lipschitz $\varphi$ and $q\in[2,3]$ would also do.

- ML-Z $\Rightarrow$ D1 for every $c$, by D-C and D-R.
- Evidence (§7): it holds at every snapshot of $[10,40]$ with $\gamma=0.1016$; the binding constraint sits at the front and is
  time-periodic; it is robust to phase errors up to $0.1$ and to about 3% relative perturbations; and the same weight works for
  five other finitely supported data once $t\ge20$.

**Front-local form (the smallest concrete statement).** By D-B, D-LE and D-T (all [proved]), ML-Z follows from **ML-W**: with
$W^*$ flattened for $x\ge1$, there is $T_0$ such that

Write $e(t)=\max_j\lvert N_{j,j+1}\rvert D_j$ for the localization error of D-B(i), with the ramp on $[-26,-16]$ and the cut at
$x_*=1$. Given (B), D-B(ii) bounds the ramp part by $(0.2798+6.58\varepsilon_B)(\pi/20)^2\le0.0071$. The conditions are:

- (W) for all $t\ge T_0$, the top eigenvalue $\lambda_W(t)$ of the 27-site window block of $N(t)$ (sites with
  $x_j(t)\in[-26,1)$) satisfies $\lambda_W(t)+e(t)\le-\gamma$;
- (B) for all $t\ge T_0$, $\lvert u_j(t)-1\rvert,\lvert w_j(t)-1\rvert\le\varepsilon_B$ for $x_j(t)\le-15$, with
  $-0.1404+18\varepsilon_B+e(t)\le-\gamma$;
- (S1) for all $s>0$, the strip condition of D-LE at $x_*=1$ holds with $(\lambda_*,\delta)$ satisfying (6.1), and $\gamma_T$
  from D-T satisfies $-\gamma_T+e(t)\le-\gamma$.

Each condition involves only the solution on a bounded window around the front, plus a sup bound on the wake. [numerical] All
three hold along the computed orbit on $[12,40]$ with $\gamma=0.0948$, $\varepsilon_B=8.2\cdot10^{-4}$, $\lambda_*=8.45$,
$\delta=0.042$ and $\gamma_T=1.93$. What is missing is **persistence for all $t\ge T_0$**, i.e. orbital stability of the
time-periodic front in this window.

**Route to a proof [plan, not done].** A computer-assisted bootstrap:

1. Enclose $U$ rigorously on $[0,T_0+1]$ (interval arithmetic). This gives (S1) for $s\le T_0+1$ and the reference states
   for one period.
2. Prove a **tube inequality**. For phases $\tau\in[T_0,T_0+\frac12)$ and every state relatively $\varepsilon$-close to the
   reference on the window, prove (W) by interval eigenvalue bounds on a $27\times27$ tridiagonal matrix. Prove (S1) on the strip
   from the late-time margin ($\lambda_*=29.7$ late vs $8.45$ needed), and (B) from closeness. The sites at $x\in[0,1)$ have
   $u\sim10^{-12}$ to $10^{-6}$ at late times. Relative control there should come from two-sided versions of D-LE(b) propagated
   one or two sites from $x<0$, or from the moving-strip variant (Remark after D-LE).
3. *Closure.* While the state is in the tube, $F$ decays (D-C, step 2). The telescoped differences of D-S give
   $\lvert u_j(t)^2-u_{j-n}(\tau)^2\rvert\le\sum\pi$, and the factor $a^{q/2}$ in $\rho^{-1/2}$ makes this a *relative* bound at the
   tip of size $\lesssim\sum F\cdot e^{-\varphi/2}a^{q/2-2}$. At $x_*=0$ the factor is $\approx530$, so $\varepsilon=1\%$ needs
   $\bar F\lesssim10^{-6}$. This returns the state to $\mathcal T_{\varepsilon/2}$. The binding quantity is the boundary forcing
   $e^{\varphi^b/2}e^{-\mu T_0}/\lvert\gamma-\mu\rvert$ with the rigorous C3 rate. It needs $T_0\approx85$–$105$ with C3 as is
   ($k_1\in[0.25,0.3]$), or $T_0\approx30$ with a rate-1 bound for $u_0\to1$.

Under steps 1–3 one gets the near-sharp bound $\sup U\le1.4462$ [conditional on 1–3], i.e. D1 with
$\sup u\le1.4462\,c$.

## 10. D2 notes

- **[proved]** D-S is a statement about *every* solution. It reduces the uniform bound to summability of the self-shift defect
  $\pi(s)=\sup_k(u_{k+1}(s+\sigma)^2-u_k(s)^2)^+$ along the orbits $s=t-i\sigma$, for any $\sigma\in(0,1)$. In particular, a large
  value at $(j,t)$ requires an accumulated defect $\ge u_j(t)^2-\frac92$ along the characteristic $(j-i,t-i\sigma)$. This is a
  translation-invariant reformulation (ML-T-like). It is not a proof for general $f$: for oscillating $f$ the defect need not decay.
- **[conditional on ML-Z for the given trajectory]** D-C holds verbatim for every finitely supported datum with $f\equiv1$
  (§§3–5 only used finite support). [numerical] ML-Z holds on five such data with margin $\ge0.06$ for $t\ge20$ and
  $\ge0.093$ for $t\ge30$ (§7). This
  covers the D2 class "finitely supported data with constant forcing", modulo ML-Z.
- **[proved]** The $Z$-system is not monotone (upper off-diagonal $-b_j<0$), so the integrated route cannot run through a
  comparison principle; it must be an energy method.
- **[heuristic]** The method is tied to (asymptotically) constant forcing. For general $f$, D-P becomes
  $Z_0=2\int_t^{t+1/2}fu_0-u_0(t+\frac12)^2$, which has no reason to vanish, and there is no front to linearize about.

## 11. Code (`code_D/`, all small)

- `coreD.py` — numba RK4 (copy closure), snapshots, single-thread.
- `d01_explore.py`, `d02_selfshift.py` — front, wake, self-shift defect decay; check of the D-Z identity by central differences
  (error $2\cdot10^{-10}$).
- `d03_zenergy.py`, `d04_zopt.py`, `d05_zcheck.py` — first ($uw$-weight) versions. They include the incorrect $j=0$ row; see §8.
- `d06_zq.py` — $q$-weight, rows $j\ge1$, optimizer. Outputs `d06_best*.npy`, `d06_weight_final.npy` ($W^*$), and logs
  `d06_free.log` and `d06_q2.log`.
- `d07_check.py`, `d08_localize.py` — phases, truncation, perturbations, energy decay (logs `d07_check.log`, `d08_localize.log`).
- `d09_identity.py` — the D-E identity vs finite differences, $k_1$ and $q$ dependence (log `d09_identity.log`).
- `d10_fullscan.py` — every-snapshot scan (log `d10_fullscan.log`, data `d10_scan.npy`).
- `d11_otherdata.py` — other finitely supported data (log `d11_otherdata.log`).
- `d12_tailchecks.py` — flat tail, (S1) at $x_*\in\{1,2,3\}$, measured $C_1$ (log `d12_tailchecks.log`).
- `d13_blocks.py` — naive 3-block split; it fails because the bulk-window coupling is $0.28$ (log `d13_blocks.log`).
- `d14_ims.py` — IMS-localized block bound (log `d14_ims.log`).
- `d15_strip.py` — (S1) at $x_*\in[-1,1]$, early vs late (log `d15_strip.log`).
- `d17_bulk.py` — wake closeness to 1 (also reproduces `d16_wake.log`), and the final block bound with $x_b=-16$ (log
  `d17_bulk.log`).
