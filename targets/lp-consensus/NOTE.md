# Target lp-consensus — monotonicity in p of the ε-consensus time of asynchronous ℓ^p-relaxation (P142-Q1)

Status: literature verdict STILL OPEN (catalog/openness/G_prob_comb.md; closest: C. Gan, arXiv:2609.03856, Cor. 4.6 — worst-profile
comparison T_p ≤ C_p log(en/ε) T_2 for p ≥ 2, explicitly "a partial answer to [Question 6.1], which asks for a comparison for each common
initial profile"; Gan–Peres–Zuo arXiv:2512.05424v2 §6 pose the boundary analogue). Attack launched 2026-12-05 22:15 PT.
Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
G. Amir, F. Nazarov, Y. Peres, *Convergence rate of ℓ^p-energy minimization on graphs: sharp polynomial bounds and ...*,
arXiv:2508.19411 (2025), §6 "Open problems and concluding remarks", Question 6.1 (p. 41; TeX in `data/src/P142/`):

> The upper and lower bounds in our main theorems suggest that the $\epsilon$-consensus time should be monotone decreasing in $p$.
> **Question 6.1.** Is there an absolute constant $C$ such that for every choice of integer $n> 1$, connected graph $G$ with $n$
> vertices, initial profile $f_0$ and $\epsilon>0$, for every $1<p_1<p_2<\infty$, we have $\mathbb E[\tau_{p_2}(\epsilon)]\leq C\,\mathbb E[\tau_{p_1}(\epsilon)]$?

(Dynamics, as defined in the paper — constructors must re-read the exact definitions: at each step a uniformly random vertex $v$ is
replaced by the value minimizing $\sum_{u\sim v}|x-f(u)|^p$ (the "$p$-mean" of its neighbours); $\tau_p(\epsilon)=\min\{t:\max f_t-\min f_t\le\epsilon\}$.)

## 2. Heuristic answer (openness checker; checked informally by the coordinator)
Star $K_{1,n}$, $N=n+1$, $f_0=1$ at one leaf $\ell$, $0$ elsewhere. For $p_1=2$: $\mathbb E\tau_2(\epsilon)\le(1+o(1))N$ when
$\epsilon\ge n^{-1/2}/4$. For $p_2$: with probability $\ge 1/2$ the centre updates before $\ell$, to $v_{\min}=1/(1+(n-1)^{1/(p_2-1)})$; then two
linear-size groups of leaves (values $\ge v_{\min}$ vs $0$) form with probability $\approx0.38$, and if $\epsilon<v_{\min}$, consensus needs a
coupon-collector pass: $\mathbb E\tau_{p_2}(\epsilon)\ge(0.19-o(1))N\ln n$. Admissible choices: ($\epsilon=1/4$, $p_2=1+3\ln n$) or
($p_2=3$, $\epsilon=n^{-1/2}/4$). Hence no absolute $C$ exists.

## 3. Claims ledger
- L1 [to prove] Negative answer to Question 6.1 as stated (star example), with explicit constants and complete probability estimates.
- L2 [open/stretch] Fixed $p_1<p_2$ and fixed $\epsilon$ (e.g. $p_1=2,p_2=3,\epsilon=1/4$): is $\sup_{G,f_0}\mathbb E\tau_{p_2}/\mathbb E\tau_{p_1}<\infty$?
  Either a family of graphs with unbounded ratio, or a bound $C(p_1,p_2,\epsilon)$.
- L3 [optional] the reverse comparison / worst-profile versions.

## 4. Ledger updates
- 2026-12-06 00:00 PT — constructor A [claimed, audit pending]: L1 (star; explicit constants, n ≥ 1000: E τ_2 ≤ 1.0002N, E τ_{p_2} ≥ 0.1 N ln n
  in both versions). L2 answered NEGATIVELY for (p_1,p_2,ε) = (2,3,1/4): broom (hub with n leaves, 22% at 1, plus a path of length ⌈√n⌉):
  E τ_2(1/4) ≤ N(ln n+3), E τ_3(1/4) ≥ 0.0038 N √n for n ≥ 4·10^10 (mechanism: p=2 hub settles at 0.22 < 1/4, p=3 hub ≈ 0.35 while the far
  end of the path stays near 0). Simulations suggest ratio ≈ n/ln n. General fixed (p_1,p_2,ε) only sketched.
  Hostile audit + blind reconstruction launched.
- 2026-12-06 01:00 PT — Theorems A (L1) and B (L2) **[proved — verified]** (AUDIT.md). Next: paper.
- 2026-12-06 01:15 PT — Computation (`computation.md`) [numerical]: p-mean solver validated (9e-15); star ratio fits 0.62+0.503 ln n
  (6.34±0.09 at n=10^5); broom ratio grows like a power: (2,3,1/4) 828±135 at n=64000 (≈ n^0.79); (2,3,0.1) ≈ n^0.78; (1.5,4,1/4) ≈ n^0.45;
  (2,10,1/4) slow (17.5→24.6). Broadcast tree: ratio ≈ ln M. Reverse direction also fails numerically: for (1.5,4) on double stars
  E τ_{p1}/E τ_{p2} grows like a^{1.7} (392 → 4194).
