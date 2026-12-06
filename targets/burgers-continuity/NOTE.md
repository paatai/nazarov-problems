# Target burgers-continuity — continuity at t = 0 in H^r, 0 < r < 1/2, for the critical fractal Burgers equation (P046-Q4, problem N171)

Status: literature verdict STILL OPEN (catalog/openness/F_operators_pde.md, block P046-Q4; tractability "medium").
Constructor A claims YES with a complete written proof (§7); audit + blind reconstruction pending.
Locked note. Claim tags: [proved] (pointer to a written proof, only after audit + blind reconstruction), [conditional on X],
[numerical], [failed], [to prove]. Related item: N170 / P046-Q3 (uniqueness of rough L^p solutions).

## 1. Source (verbatim)
A. Kiselev, F. Nazarov, R. Shterenberg (KNS), *Blow up and regularity for fractal Burgers equation*, Dyn. PDE 5 (2008) 211–240,
arXiv:0804.3549 (v1). TeX `data/src/P046/main.tex`; PDF text `data/pdf/P046.txt`. Numbering as in the arXiv v1 PDF.

Remark 1 after Theorem 5.3 [thmrough], end of §5, p. 31 (TeX l. 2059–2063):
> Remark 1. If $u_0\in H^s$ for some $s>1/2$ then $u$ converges to $u_0$ in the $H^s$ norm as well. However, the question whether
> we have convergence in $H^r$ norm if $u_0\in H^r$, $0<r<1/2$, is still open. For the case $r=1/2$ the answer is positive (see Section 6).

Theorem 5.3 (TeX l. 2036–2056): *Let $u_0\in L^p$ for some $p\in(1,\infty)$. Then there exists a solution $u(x,t)$ of (79) such that
$u$ is real analytic for $t>0$, $\|u(\cdot,t)-u_0\|_{L^p}\to0$ as $t\to0$ (95); $t^{1/p}\|u(\cdot,t)\|_{L^\infty}\le C(\|u_0\|_{L^p})$,
$0<t\le1$ (96); $F(t)^{-1}\|u(\cdot,t)\|_{W^1_\infty}\le C(\|u_0\|_{L^p})$, $0<t\le1$ (97).* Equation (79): $u_t=uu_x-(-\Delta)^{1/2}u$,
$u(x,0)=u_0$ on the circle. Construction (§5, (80), TeX l. 1788–1792 and l. 1957–1962): $u$ is a subsequential limit of the
smooth global solutions $u^N$ of (79) with data $u_0^N\in C^\infty$, $\|u_0^N-u_0\|_{L^p}\to0$.

## 2. Precise statement (interpretation fixed here)
- Circle $\mathbb T=\mathbb R/\mathbb Z$ (KNS work on $\mathbb S^1$; §2 uses $e^{2\pi ikx}$; the period is irrelevant). $\Lambda=(-\partial_{xx})^{1/2}$,
  $\widehat{\Lambda f}(k)=2\pi|k|\hat f(k)$. Real data, WLOG mean zero (KNS convention; mean is conserved, and Galilean invariance
  $u\mapsto u(x-ct,t)+c$ removes it anyway).
- Sign: $u$ solves (79) iff $-u$ solves $u_t+uu_x+\Lambda u=0$; $H^r$ norms are invariant. We work with **$u_t+uu_x+\Lambda u=0$**.
- $H^r$ norm: $\|f\|_{H^r}^2=|\hat f(0)|^2+\sum_{k\ne0}|k|^{2r}|\hat f(k)|^2$. Gagliardo form (exact, $0<r<1$):
  $[f]_r^2:=\int_{\mathbb R}\|f(\cdot+h)-f\|_{L^2(\mathbb T)}^2|h|^{-1-2r}dh=c_r\sum_k|k|^{2r}|\hat f(k)|^2$, $c_r=\int_{\mathbb R}4\sin^2(\pi s)|s|^{-1-2r}ds$.
- Data class: $u_0\in H^r(\mathbb T)$, $0<r<\frac12$ (no $L^\infty$ assumption). Then $u_0\in L^p$, $p=\frac{2}{1-2r}\in(2,\infty)$, so Thm 5.3 applies.
- Solution class ("the solution of Theorem 5.3"): $u=\lim u^N$, $u^N$ the global solutions of KNS Thm 3.1 ($s=1$: in
  $C([0,\infty);H^1)$, smooth on $(0,\infty)\times\mathbb T$) with $C^\infty$ data $u_0^N\to u_0$ in $L^1$. By $L^1$-contraction the whole sequence
  converges in $C([0,\infty);L^1)$, so the limit is independent of the approximating sequence and of $p$, and equals every
  subsequential limit taken in Thm 5.3. (Also: unique among solutions smooth on $(0,T]$ attaining $u_0$ in $L^1$ — see N170.)
- **Question Q.** Is $\|u(t)-u_0\|_{H^r}\to0$ as $t\to0^+$, i.e. $u\in C([0,\infty);H^r)$? (For $t>0$, $u$ is smooth, so only $t=0$ matters.)
- Ambiguities: the source asks only about $\mathbb S^1$; the line $\mathbb R$ is a side remark (needs an $L^1$-comparison for non-integrable
  differences). Data in $H^r\cap L^\infty$ is NOT assumed.

## 3. Known results (checked in the source unless marked)
- KNS Thm 5.3 (above): $L^p$-continuity at $t=0$; $\|u(t)\|_\infty\le Ct^{-1/p}$; real analytic for $t>0$. Lemma 5.1 (TeX l. 1804):
  $\|w(t)\|_{L^p}\le\|w_0\|_{L^p}$, $1<p\le\infty$, for smooth solutions.
- KNS Remark 1 / Thm 2.5 (local theory, $s>3/2-2\alpha=1/2$): $H^s$-continuity for $u_0\in H^s$, $s>1/2$. KNS Thm 6.2: global
  $C([0,\infty),H^s)$ solutions for $s\ge1/2$ (critical space $H^{1/2}$), via the $H^{s,\varphi}$ trick of §6.
- Critical spaces (openness block, not re-checked): Dong–Du–Li, IUMJ 58 (2009) ($H^{1/2}$); Miao–Wu, JDE 247 (2009) ($\dot B^{1/p}_{p,1}$).
- No result on $H^r$, $r<1/2$ (continuity or norm inflation) is known (openness check 2026-12-06).
- Scalar-structure tools (standard for scalar conservation laws with Lévy-type dissipation; proved from scratch in constructor_A.md):
  $L^1$-comparison $\int(u-v)_+(t)\le\int(u_0-v_0)_+$; maximum principle; Oleinik one-sided bound $u_x\le1/t$; Galilean invariance.

## 4. Case split / sub-questions
- S0 (reduction): Q ⟺ $\limsup_{t\to0}[u(t)]_r\le[u_0]_r$ (given $L^2$-continuity, a Hilbert-space argument).
- Split $[f]_r^2=R(f)+C(f)$ by the sign of the difference at positive steps $h>0$: rarefaction part
  $R=2\int_0^\infty\|(f(\cdot+h)-f)_+\|_2^2h^{-1-2r}dh$, compression part $C=2\int_0^\infty\|(f-f(\cdot+h))_+\|_2^2h^{-1-2r}dh$
  (same normalization as constructor_A.md (5.2)).
- S1: $R(u(t))\le R(u_0)$ for all $t$ (Galilean $L^1$-comparison + Oleinik). Tractable.
- S2: compression part: small steps $h\lesssim\lambda t$ (level $\lambda$) need a "linear-in-$h$" bound (subdivision + Oleinik);
  large steps are controlled by the data at step $h+\lambda t$. Tractable.
- S3 (side): uniform bound $\sup_{t>0}[u(t)]_r\le K_r[u_0]_r$; extensions ($W^{r,q}$ with $rq<1$; $(-\Delta)^\alpha$, $\frac12<\alpha\le1$;
  inviscid entropy solutions; the line).

## 5. Forbidden / false routes
- $H^r$ energy estimates closed with $\|u\|_\infty$: the trilinear term is $\lesssim\|u\|_\infty\|u\|^2_{\dot H^{r+1/2}}$ and
  $\|u(t)\|_\infty\sim t^{-1/p}$ (even $o(t^{-1/p})$) is not small; $H^r$, $r<1/2$, is scaling-supercritical, so Duhamel/perturbative
  arguments (high/low splitting with small high part) do not close either.
- $L^1$-contraction of translates + $L^\infty$ interpolation: $\|\delta_hu\|_2^2\le\|\delta_hu\|_\infty\|\delta_hu\|_1$ loses half the
  regularity ($B^{2r}_{1,\cdot}$ needed) and uses the bad $L^\infty$ bound.
- $L^2$-stability of differences: $\frac{d}{dt}\frac12\|\delta_hu\|_2^2=-\frac12\int u_x(\delta_hu)^2-\|\delta_hu\|_{\dot H^{1/2}}^2$; the Oleinik bound
  $u_x\le1/t$ gives only a lower bound (compression increases $\|\delta_hu\|_2$). The pointwise sign of $u_x\Gamma_r(u)$ is not informative.
- Plain level-set comparison with $u(\cdot+h)+\lambda$ is illegal ($u+\lambda$ is not a solution); the Galilean boost $u(x-\lambda t,t)+\lambda$ is.
- The Galilean $L^1$-comparison alone bounds the compression part at step $h$ by the data at step $h+\lambda t$ with weight
  $h^{-1-2r}$: non-integrable at $h=0$ (useless for $h\ll\lambda t$) — must be combined with the subdivision inequality.
- Counterexample/norm-inflation route: not expected (shocks lie in $H^r$, $r<1/2$; compression lowers the $\dot H^r$ energy of a wave
  packet by the factor $c^{2r-1}$; expansion is capped by Oleinik). Not pursued.

## 6. Claims ledger (initial)
- C1 [to prove] Galilean $L^1$-comparison: for all $h,\lambda\in\mathbb R$, $t\ge0$,
  $\int_{\mathbb T}(u(x,t)-u(x+h,t)-\lambda)_+dx\le\int_{\mathbb T}(u_0(x)-u_0(x+h+\lambda t)-\lambda)_+dx$.
- C2 [to prove] Oleinik: $u(x+h,t)-u(x,t)\le h/t$ for $h>0$, $t>0$ (a.e. $x$) for the solution of §2.
- C3 [to prove] S1: $R(u(t))\le R(u_0)$ for every $t\ge0$.
- C4 [to prove] Subdivision: $N\Phi_t(h,\lambda)\le\Phi_t(Nh,\lambda-(N-1)h/t)$, $\Phi_t(h,\lambda):=\int(u(x,t)-u(x+h,t)-\lambda)_+dx$.
- C5 [to prove] MAIN: for $u_0\in H^r$, $0<r<\frac12$: $u\in C([0,\infty);H^r)$ (answer to Q is YES), with
  $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$, $K_r$ explicit, $K_r\sim c/(1-2r)$.
- C6 [to prove] Extensions of C5 (S3).

## 7. Ledger updates
Constructor A (`constructor_A.md`, full written proofs; mechanism: Galilean-boosted $L^1$-comparison + Oleinik + layer cake).
Every item below is [claimed by constructor A, audit + blind reconstruction pending]; none is [proved] yet.
- C1 → Corollary 4 / Lemma 7(i) (smooth solutions via Lemmas 1–3, then $L^1$-limits, Prop. 6). [numerical: no violation; worst
  ratio LHS/RHS 0.972 in a shock-forming run, `code_A/checks2.py`]
- C2 → Lemma 5 / Lemma 7(ii) (maximum principle for $u_x$, $\Lambda q\ge0$ at a maximum). [numerical: $t\max u_x\le0.76$]
- C3 → Proposition 8: $R(u(t))\le R(u_0)$ for all $t>0$, any $u_0\in L^1$.
- C4 → Lemma 9 (with $\sigma=h/t$) and Corollary 10: $\Phi_t(h,\lambda)\le\min\{1,\frac{h}{\theta\lambda t}\}\Phi_0(h+\lambda t,(1-\theta)\lambda)$.
  [numerical: worst ratio 0.864]
- C5 → Theorem A: answer to Q is **YES**; $u\in C([0,\infty);H^r)$; $\sup_{t>0}[u(t)]_r^2\le K_r[u_0]_r^2$,
  $K_r=2^{1+2r}+\frac{3^{1+2r}}{2(1-2r)}+\frac{2^{3+4r}}{3}$. Only inputs: C1, C2, $u\in C([0,\infty);L^2)$ (Prop. 6(c)); KNS (97) only for
  continuity at $t>0$. Quantitative core: Theorem 11, $C(u(t))\le(1+\frac1M)^{1+2r}C(u_0)+o(1)$ as $t\to0$.
- C6 → [sketch only] $W^{r,q}$ ($rq<1$), other Lévy dissipations incl. $(-\Delta)^\alpha$, inviscid entropy solutions; the line $\mathbb R$
  not done (needs comparison for non-integrable differences).
- Numerics: the compression half genuinely grows ($C/C_0$ up to 1.48 near shock formation), so Theorem 11's error terms are
  needed; $R/C$ quadrature agrees with the Fourier seminorm to 0.06%.
- Smallest missing lemma for Q on $\mathbb T$: none identified by constructor A. Open: audit, blind reconstruction, literature check
  (layer-cake/Galilean arguments for inviscid Burgers may exist), the line $\mathbb R$, optimality of $K_r$.
