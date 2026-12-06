# Constructor D — round 4 (energy chain, W001-Q7)

Author: Paata Ivanisvili. Status: IN PROGRESS (intermediate notes; claims tagged [proved] / [conditional on X] / [numerical] /
[failed]; [proved] means "full proof written here, awaiting audit").

Chain: $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $u_{-1}:=\sqrt f$, $f\in[0,1]$ measurable, data in $[0,1]$.
Code: `code_D/` (copy closure $u_{N}:=u_{N-1}$ only).

## 0. Reduction of D1 to a single trajectory [proved, elementary]
If $u$ solves the chain with $f\equiv c^2$ and zero data, then $U(s):=c^{-1}u(s/c)$ solves it with $f\equiv1$ and zero data
(A's scaling Cor. 1.1). So D1 for all $c\in(0,1]$ is the single statement $\sup_{j,s}U_j(s)<\infty$ for the one trajectory
$U$ = (zero data, $f\equiv1$), and $\sup u=c\sup U$.

## Intermediate findings (to be written up with full proofs)
1. Shift reduction [proved, to write]: with $D_j(s)=u_{j+1}(s+\frac12)-u_j(s)$, $\sup_{j,t}u_j\le\frac3{\sqrt2}+\sup_r\sum_m\sup_j D_j(r+\frac m2)^+$.
   [numerical] $\sup_j|D_j(s)|$ decays like $e^{-0.457s}$ (2.1e-2, 2.5e-3, 1.5e-5, 1.9e-9 at s=5,10,20,40).
2. Integrated self-shift difference $Z_j=\sum_{k\ge j}(w_k^2-u_k^2)$, $w_j(t)=u_{j+1}(t+\frac12)$: exact identity
   $Z_j'=a_j(Z_{j-1}-Z_j)+b_j(Z_j-Z_{j+1})$, $a_j=u_j+w_j$, $b_j=(u_{j-1}^2+w_{j-1}^2)/(u_j+w_j)$ [proved, to write].
3. [numerical] A weighted energy $\frac12\sum\rho_jZ_j^2$, $\rho_j=e^{\varphi(j-2t)}(u_jw_j)^{-p}$, $p\approx1.36$, optimized
   piecewise-linear $\varphi$: the normalized tridiagonal form has max eigenvalue $\le-0.1017$ at all phases, $t\in[15,35.5]$;
   robust to 3% relative perturbations of the state.
