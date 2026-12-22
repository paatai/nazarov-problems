Curated by Paata Ivanisvili

# Independent hostile check of `explicit_example.md` (N181: one scalar parabolic equation on the circle)

- **File read:** `explicit_example.md`, md5 `72b6453554ce458c13176aa16131ac15`. It was edited during this check (md5 now `c6a25791830564c16ebf4a8b781e8f84`): only the line "By hand" of Section 5 changed, Sections 1–4 are identical byte for byte. The report applies to both versions.
- **Time:** Mon Dec 21 10:27:17 PM PST 2026.
- **Independence:** no other older file of this folder, no sheet and no catalog entry on N181 was opened. The two questions were read in the published papers (Math. Scand. 8 (1960), 277–286; Kinet. Relat. Models 15 (2022), 729–752).

**Result: no error was found in Sections 1–4, and no fix is required.**

| Claim | Verdict |
|---|---|
| Theorem E | VALID |
| Gevrey bound in Theorem E | VALID |
| Section 3 (Problem 3.4 of Lions and Malgrange) | VALID |
| Section 4 (smooth $\mathcal G$, two solutions that coincide exactly for $t\ge t_*$) | VALID |
| Remark in parentheses at the end of Section 4 (Gevrey order 2 of $\mathcal G$) | VALID (true). The file gives a reference, not a proof; a proof is in item 13 |

## Line by line

1. **Building block.** $\mathsf y'=1/b$, so $b\partial_x[h(\mathsf y)]=h'(\mathsf y)$. With $Q=(y+\mathrm ia)^2$: $W_{yy}=(\frac1{2\tau}+\frac Q{4\tau^2})W=-W_\tau$. So $w_t=-W_\tau=W_{yy}=(b\partial_x)^2w$ for $|x|\le\pi$.
2. **Decay.** $\operatorname{Re}(\mathsf y+\mathrm ia)^2=x^2-(a+\kappa(1-\cos x))^2\le\pi^2-a^2<0$. By induction every derivative of $w$ is $w$ times a polynomial in $\tau^{-1}$ with coefficients smooth on $[-\pi,\pi]$, so the convergence to $0$ is uniform.
3. **The map $\sharp$.** $\overline{b(x-\pi)}=b(x)$ gives $(b\partial_xf)^\sharp=b\partial_xf^\sharp$; apply this twice. $t$ is real, so $\sharp$ commutes with $\partial_t$.
4. **Formula (3).** Leibniz rule for $b\partial_x$, and $b\partial_xw=\frac{\mathsf y+\mathrm ia}{2\tau}w$. $\zeta',\zeta''$ vanish outside $S$. Modulo $2\pi$, $S+\pi=\{\frac\pi6\le|x|\le\frac\pi3\}$, at distance $\frac\pi3$ from $S$.
5. **Bound (5).** For $x<0$, $x_0=x+\pi\equiv x-\pi$, so $U^\sharp(t,x)=\overline{w(t,x_0)}$ for both signs of $x$. $x^2-x_0^2=\pi(2|x|-\pi)$, and $(A+B)^2-(A-B)^2=4AB$ with $A=a+\kappa$, $B=\kappa\cos x<0$; the signs are right. The exact maximum on $S$ is $-\frac{5\pi^2}3-2\kappa^2$, at $|x|=\frac{2\pi}3$, so (5) has room.
6. **Coefficient.** $|\zeta E|<1$ and $U^\sharp\ne0$, so $u\ne0$ on $S$ for every $t<t_*$. $\operatorname{Re}g<0$ also near $S$; there (6) is smooth in $(t,x)$, and it is $0$ outside $S$, so the extension by $0$ is smooth. On $S+\pi$, $(cu)(x)=\overline{(cu)(x-\pi)}=\overline{F(x-\pi)}=F^\sharp(x)$. As $S$ and $S+\pi$ are disjoint, $cu=F+F^\sharp$ everywhere. For $t=t_*$ see 7.
7. **Disc, (7), Gevrey bound.** $\operatorname{Re}\tau'\ge(1-\rho)\tau$, $|\operatorname{Im}\tau'|\le\rho\tau$, $\rho(G+K)\le\frac G2$, $|\tau'|\le\frac32\tau$ give $-\frac{2G}{9\tau}$; a quarter of it is $-\frac\omega\tau$. $|1+\zeta E|\ge\frac12$ on the disc. $n$ derivatives in $x$ give at most $n$ factors $1/\tau'$, $|1/\tau'|\le\frac2\tau$; lower powers are absorbed because $\tau\le2t_*\le\omega/\log2$. Cauchy's estimate gives (7), so $c$ is smooth and flat at $t=t_*$. With $k=m+n+1$, $(k/\mathrm e)^k\le k!\le2^km!(n+1)!$, which gives $\widetilde C_n^{m+1}(m!)^2$.
8. **Cut-off.** $\chi(1+t/t_*)=1$ for $t\ge0$, so (1) is not touched. $\tau^{-k}e^{-\omega/\tau}$ increases for $\tau\le\omega/k$, so for $2t_*\le\omega/(N+1)$ the stated bound holds, and it tends to $0$ with $t_*$. The product keeps the Gevrey bound, since $\binom mj(j!)^2((m-j)!)^2\le(m!)^2$.
9. **$u(t,0)$.** $\mathsf y(0)=0$, $\zeta(0)=1$, $\zeta(\pm\pi)=0$, so $u(t,0)=\tau^{-1/2}e^{-a^2/(4\tau)}\ne0$.
10. **Known uniqueness theorems: no contradiction.** (a) Hypothesis I of the 1960 paper implies $|\operatorname{Im}a(t;v,v)|\le C\|v\|\,|v|$. For $v=e^{\mathrm ikx}\psi$, $\psi$ supported in $\{\sin x>0\}$, the left side is at least $c_0k^2$ and the right side is $O(k)$, so the hypothesis fails for every $\kappa>0$. (b) If $c$ is independent of $t$, or analytic in $t$ on $[0,t_*]$, then $u$ is analytic in $t$ up to and beyond $t_*$, hence $0$. Here $c$ is flat, but not locally zero, at $t_*$, so it is not analytic there.
11. **Section 3.** Conditions (1.1)–(1.4) and the inequality of Problem 3.4 are quoted correctly. $-\int(b\partial_x)^2v\,\overline\varphi=\int bv_x(b\overline\varphi)_x$ gives the form, and $H^2\subset D[A(t)]$. Coercivity holds with $\lambda=\frac{\alpha_0}2+\frac{\kappa^2}{2\alpha_0}+\sup|c|$. $u$ is smooth on $[0,T]\times\mathbb T$, so all four conditions hold. The answer is negative for forms that are $C^\infty$, even Gevrey of order 2, in $t$; for forms analytic in $t$ uniqueness holds, as in 10(b).
12. **Section 4.** $A$ is diagonal in the basis $e^{\mathrm ikx},\mathrm ie^{\mathrm ikx}$ with entries $\frac1{1+k^2}$: self-adjoint, compact, injective, positive. The integration by parts and $P(t)$ are right. $1-b^2=\frac{\mathrm is(2+\mathrm is)}{(1+\mathrm is)^2}$ and $bb'=-\mathrm i\kappa\cos x\,b^3$ give the two bounds, and Cauchy–Schwarz gives (8). $\Psi=P_\infty$ for all $\eta\le e^{-t_*}$ (also $\eta\le0$) and for $\eta\ge e^{t_*}$, so $\Psi$ is smooth; this is where the cut-off for $t<0$ is needed. $D\vartheta(v)h=\beta h+2r^{-2}\beta'\langle v,h\rangle v$ with $\|v\|\le2r$ gives $\Lambda$. The order of choices is correct: $\beta$; $\kappa$ with $3\kappa\Lambda\le\frac\gamma4$; $t_*$ with $\Lambda\sup|c|\le\frac\gamma4$; $r$; $\delta$. For $x_1$ both sides of the equation are $(-e^{-t},-\delta e+P(t)\delta e)$; for $x_2$ use $\vartheta(0)=0$; for $t\ge t_*$, $e=0$. Condition (1.2) of the source (bound $\frac14$) holds, and its question, whether bounded solutions that agree for $t\ge t'>0$ must agree for $t>0$, gets a negative answer.
13. **Gevrey remark, proof.** $\Psi$: (7), (8) and composition with $-\log\eta$, analytic on $[e^{-t_*},e^{t_*}]$. $\vartheta$: for $q=\|v\|^2/r^2$, $D^3q=0$, so for $\|v\|\le2r$ the norm of $D^m(\beta\circ q)$ is at most $\sum_{j\le m/2}\frac{m!}{2^jj!(m-2j)!}\sup|\beta^{(m-j)}|(\frac4r)^{m-2j}(\frac2{r^2})^j\le C^{m+1}(m!)^2$, because $\frac{((m-j)!)^2}{j!(m-2j)!}\le2^mm!$. The Leibniz rule gives the bound for $\mathcal G$, uniformly on $\mathbb H$.

## Required fixes

None.

## Optional remarks (exact text)

- After (7): "On $S+\pi$ the same bounds hold, because $c(t,x)=\overline{c(t,x-\pi)}$ there."
- After "makes it $0$ for $t\le-t_*$": "The product keeps the bound $\widetilde C_n^{m+1}(m!)^2$, with constants depending also on $t_*$, because $\binom mj(j!)^2((m-j)!)^2\le(m!)^2$."
- A stronger statement is true: "$u(t,x)\ne0$ for all $x\in\mathbb T$ and $0\le t<t_*$." Proof: for $\frac\pi3\le|x|\le\frac{2\pi}3$ both cut-offs are $1$ and $u=(1+E)U^\sharp$; there $\operatorname{Re}g$ is strictly decreasing in $|x|$ and vanishes only at $|x|=\frac\pi2$, where $g=0$ and $E=1$. On $S$ use (5), on $S+\pi$ use $u^\sharp=u$; elsewhere exactly one of $U,U^\sharp$ is not $0$. So $c=(u_t-(b\partial_x)^2u)/u$ on all of $\mathbb T$.
- The source also asks about small solutions: "For $\mu\in(0,1]$ replace $\Psi(\eta)$ by $\Psi(\eta/\mu)$ and $e^{-t}$ by $\mu e^{-t}$ in $x_1,x_2$, and take $2r\sup\|\Psi'\|\le\mu\frac\gamma2$; then $\sup_t\|x_j(t)\|\le\mu+r$."

## Numerical check

`code_audit_E/check_E.py`, output `check_E.out` (101 s), written from the definitions only.

- Equation (1), $u$ differentiated by central differences in 120-digit arithmetic, $\kappa=0.2,0.5,0.9$, five $\tau$ from $0.05$ to $0.5$, 35 points (in $S$, in $S+\pi$, elsewhere, end points): relative residual at most $8\cdot10^{-79}$. On $S$ and $S+\pi$ it is at most $1.4\cdot10^{-6}$ of $|cu|$, so the test does see $c$.
- $\operatorname{Re}g$ on 1202 points of $S$, five $\kappa$ from $0.01$ to $0.999$: the maximum is $-\frac{5\pi^2}3-2\kappa^2$ in all printed digits. The disc estimate ($-3.29$ against $-\omega=-0.731$) and the bounds for $b$ hold.
- $\kappa=0.5$: $(\sup|\partial_t^mc|/(m!)^2)^{1/m}$ is between $2.1$ and $2.7$ for $3\le m\le14$; all derivatives of $c$ of order at most 2 (cut-off included) are below $10^{-6}$, $10^{-16}$, $10^{-37}$ for $t_*=0.1,0.05,0.025$.
- $(Ae)'=-(I-P)e$ against four trigonometric polynomials, three pairs $(\kappa,\tau)$: relative error at most $2.1\cdot10^{-11}$, always at least $4\cdot10^9$ times smaller than without $c$. In a first run $\varphi=\mathrm ie^{\mathrm ix}$ gave only $0=0$, because $u(t,-x)=\overline{u(t,x)}$; the final version compares the pairings without the real part.

**Not checked:** the numbers in Section 5, the statements on the literature in Section 6, and the references to other files of the folder.
