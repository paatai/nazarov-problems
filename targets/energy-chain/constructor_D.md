# Constructor D — round 4 (energy chain, W001-Q7)

Author: Paata Ivanisvili. Status: IN PROGRESS (intermediate notes; claims tagged [proved] / [conditional on X] / [numerical] /
[failed]; [proved] means "full proof written here, awaiting audit").

Chain: $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $u_{-1}:=\sqrt f$, $f\in[0,1]$ measurable, data in $[0,1]$.
Code: `code_D/` (copy closure $u_{N}:=u_{N-1}$ only).

## 0. Reduction of D1 to a single trajectory [proved, elementary]
If $u$ solves the chain with $f\equiv c^2$ and zero data, then $U(s):=c^{-1}u(s/c)$ solves it with $f\equiv1$ and zero data
(A's scaling Cor. 1.1). So D1 for all $c\in(0,1]$ is the single statement $\sup_{j,s}U_j(s)<\infty$ for the one trajectory
$U$ = (zero data, $f\equiv1$), and $\sup u=c\sup U$.

(work in progress below)
