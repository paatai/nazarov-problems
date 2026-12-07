# Target rough-burgers — uniqueness of rough-data (L^p) solutions of the critical fractal Burgers equation (P046-Q3, problem N170)

Status: literature verdict PARTIALLY SOLVED (catalog/openness/F_operators_pde.md, block P046-Q3; OPEN_STATUS.md). Residual named
there: unconditional uniqueness among distributional solutions in C([0,T];L^p) at the critical order λ = 1, or non-uniqueness.
Locked note. Tags: [proved] (pointer to a written proof; only after audit + blind reconstruction), [conditional on X], [numerical],
[failed], [to prove], [open]. Related: N171 / `targets/burgers-continuity/` (VERIFIED, H^r-continuity of the same solution).

## 1. Source (verbatim)
A. Kiselev, F. Nazarov, R. Shterenberg (KNS), *Blow up and regularity for fractal Burgers equation*, Dyn. PDE 5 (2008) 211–240,
arXiv:0804.3549v1. TeX `data/src/P046/main.tex`; text `data/pdf/P046.txt`. Page numbers of the arXiv v1 PDF.

§1 Introduction, p. 4 (TeX l. 305–310):
> In Section~\ref{rough}, we prove existence of solutions with rough initial data, $u_0 \in L^p,$ $1<p<\infty,$ when $\alpha=1/2$
> (the case $\alpha >1/2$ is similar). These solutions become smooth immediately for $t>0,$ however the behavior near zero may be quite
> singular. The uniqueness for such solutions is not known and remains an interesting open problem.

§5, Theorem 5.3 (TeX l. 2036–2056): *Let $u_0\in L^p$ for some $p\in(1,\infty)$. Then there exists a solution $u(x,t)$ of the equation
(79) such that $u$ is real analytic for $t>0$, $\|u(\cdot,t)-u_0\|_{L^p}\to0$ as $t\to0$; $t^{1/p}\|u(\cdot,t)\|_{L^\infty}\le C(\|u_0\|_{L^p})$,
$0<t\le1$; $F(t)^{-1}\|u(\cdot,t)\|_{W^1_\infty}\le C(\|u_0\|_{L^p})$, $0<t\le1$.* Equation (79) (TeX l. 1784): $u_t=uu_x-(-\Delta)^{1/2}u$,
$u(x,0)=u_0$, on the circle; real data of mean zero (§1, TeX l. 177–184).

Remark 2 after Theorem 5.3, end of §5, p. 31 (TeX l. 2065–2069):
> Another interesting open question is the uniqueness of the solution from Theorem~\ref{thmrough}. Due to the highly singular nature
> of estimates as $t$ approaches zero, the usual uniqueness argument based on some sort of Gronwall inequality does not seem to go through.

## 2. Precise statements (interpretation fixed here)
Notation. $\mathbb T=\mathbb R/\mathbb Z$ (the period is irrelevant: $u(x,t)\mapsto u(Px,Pt)$ preserves (79)). $\hat f(k)=\int_{\mathbb T}fe^{-2\pi ikx}$.
$\Lambda=(-\partial_{xx})^{1/2}$, symbol $2\pi|k|$. $\tilde H$ = conjugate function, symbol $-i\,\mathrm{sgn}\,k$
($\tilde H\cos2\pi kx=\sin2\pi kx$, $\tilde Hf(x)=\mathrm{p.v.}\int_0^1f(y)\cot\pi(x-y)\,dy$); $\Lambda=\partial_x\tilde H$. We work with
**(B)** $u_t+uu_x+\Lambda u=0$; $u$ solves (79) iff $-u$ solves (B); all classes below are invariant under $u\mapsto-u$.

**Definition D.** Let $0<T\le\infty$, $u_0\in L^1(\mathbb T)$. A function $u\in L^2_{loc}(\mathbb T\times[0,T))$ is a *distributional solution*
of (B) with datum $u_0$ if $\int_0^T\!\int_{\mathbb T}(u\varphi_t+\tfrac12u^2\varphi_x-u\Lambda\varphi)\,dx\,dt+\int_{\mathbb T}u_0\varphi(\cdot,0)\,dx=0$ for all
$\varphi\in C_c^\infty(\mathbb T\times[0,T))$. (For (79): replace $+\frac12u^2\varphi_x$ by $-\frac12u^2\varphi_x$; this is KNS's identity (5)/(6),
TeX l. 214–229, integrated in time.)

Classes (all for distributional solutions with datum $u_0$):
- $\mathcal W_p(T)$, $1<p<\infty$: $u\in C([0,T];L^p)\cap L^2(\mathbb T\times(0,T))$ (the $L^2$ condition is automatic for $p\ge2$).
- $\mathcal S(T)$ (natural class): $u\in C([0,T];L^1)$, $C^\infty$ and classical on $\mathbb T\times(0,T]$.
- $\mathcal W^b_p(T)=\mathcal W_p(T)\cap L^\infty_{loc}((0,T];L^\infty)$ (bounded for positive times; contains the KNS solution, by (96)).
- $\mathcal E(T)$: $u\in L^\infty(0,T;L^2)\cap L^2(0,T;H^{1/2})$ (energy class; contains the KNS solution when $u_0\in L^2$).
- $\mathcal W^\infty(T)$: $u\in L^\infty(\mathbb T\times(0,T))$ (bounded data and solutions; the Alibaud–Andreianov setting).

"The KNS solution" = $S(t)u_0$, the $L^1$-limit of smooth solutions (companion paper `paper/burgers-continuity/main.tex`, Prop. 4.2 =
`prop:S`); it does not depend on the approximation or on the subsequence of KNS, and it lies in $\mathcal S,\mathcal W_p,\mathcal W^b_p$.

**Question Q (main residual).** Is $S(t)u_0$ the only element of $\mathcal W_p(T)$ with datum $u_0$, for every $u_0\in L^p$?
Sub-questions: the same for $\mathcal W^b_p$ (Q-b), $\mathcal E$ (Q-E), $\mathcal W^\infty$ (Q-∞).
Ambiguity: KNS do not specify the class. Uniqueness in class X means: X contains at most one solution per datum.

## 3. Known results (checked in the source unless marked)
- K1 KNS Thm 5.3 (above); Lemma 5.1 (TeX l. 1804): $\|w(t)\|_{L^p}\le\|w_0\|_{L^p}$, $1<p\le\infty$, for smooth solutions.
- K2 KNS Thm 2.8 (TeX l. 624–632): a weak solution $v\in C([0,T],L^2)\cap L^{3/(2\delta)}([0,T],H^\delta)$, $1\ge\delta>\frac12$, with datum
  $u_0\in H^s$, $s>\frac32-2\alpha$ ($=\frac12$ here), coincides with the smooth solution. Requires data in $H^s$, $s>\frac12$.
- K3 Natural class: every $v\in C([0,T];L^1)$, smooth on compact subsets of $\mathbb T\times(0,T]$, with $v(0)=u_0\in L^p$, equals $S(t)u_0$
  ($L^1$-contraction via Kato's inequality; companion paper Lemma 3.2 `lem:L1`, Lemma 4.1 `lem:limit`, Remark 4.3 `rem:uniqueness`;
  audited VALID in `targets/burgers-continuity/AUDIT.md`; known in substance).
- K4 Alibaud, J. Evol. Equ. 7 (2007) 145–175: entropy formulation for pure fractional diffusion of order $\lambda\in(0,1]$ (includes $\lambda=1$);
  existence and uniqueness in $L^\infty$, on $\mathbb R^N$ (abstract checked). Alibaud–Andreianov–Ouédraogo, CPDE 45 (2020): kinetic
  solutions, $L^1$ data (not re-checked).
- K5 Alibaud–Andreianov, Ann. IHP AN 27 (2010) 997–1016, arXiv:0907.3695 (read, copy in /tmp): Thm 1.1: for $\lambda\in(0,1)$ there are
  $u_0\in L^\infty(\mathbb R)$ with two weak solutions in $L^\infty(\mathbb R_+\times\mathbb R)$. Construction: an odd stationary weak solution
  with traces $v(0^\pm)=\pm1$ (Prop. 5.2) violating the Oleinik inequality $\partial_xu\le1/t$ satisfied by entropy solutions (Prop. 3.1).
  Uses $\lambda<1$, e.g. Lemma 4.1(i)(d): $L^\lambda:L^1\cap BV\to L^1$. Intro: "we focus on the range of exponent λ ∈ (0, 1)".
- K6 For $\lambda>1$ weak solutions in $L^\infty$ are unique (Droniou–Gallouët–Vovelle 2003, as reported in K5; not re-checked).
- K7 Critical spaces: Dong–Du–Li, IUMJ 58 (2009) ($H^{1/2}$); Miao–Wu, JDE 247 (2009) ($\dot B^{1/p}_{p,1}$) (openness block; not re-checked).
  Chan–Czubak, Ann. IHP AN 27 (2010), arXiv:0810.3055 (abstract checked): smooth solutions exist for $L^2(\mathbb R^N)$ data (De Giorgi
  method for bounded weak solutions with a local energy inequality); not an unconditional uniqueness result.
- K8 Companion result (VERIFIED, N171): for real $u_0\in H^r$, $0<r<\frac12$, $S(\cdot)u_0\in C([0,\infty);H^r)$.

## 4. Case split / sub-questions
- S1 (negative, main). At $\lambda=1$ the stationary equation $(\frac12u^2)_x+\Lambda u=0$ integrates to $\frac12u^2+\tilde Hu=C$: the
  boundary values of the analytic function $G=1-(\tilde Hu+c)+iu$ lie on a parabola. A conformal map onto the convex side of the
  parabola gives an explicit, logarithmically unbounded, non-entropic stationary solution. Candidate:
  $V(x)=\frac2\pi\log\cot\frac{\pi x}2$, $0<x<1$ ($V=\mathrm{Im}\,q(e^{2\pi ix})$, $q(z)=1+\frac8{\pi^2}(\mathrm{artanh}\sqrt z)^2$). Tractable.
- S2 (structure). Classify stationary distributional solutions in $L^2$ (inner functions); show bounded ones are constant, so the
  Alibaud–Andreianov mechanism yields no bounded counterexample at $\lambda=1$. Tractable.
- S3 (positive, bounded). Uniqueness among bounded distributional solutions with small oscillation, via the exact $L^2$ bound (norm 1)
  of the Duhamel operator $f\mapsto\int_0^t\partial_xe^{-(t-s)\Lambda}f(s)\,ds$ and a Galilean removal of the mean drift. Tractable.
- S4 (residual). Q-b, Q-E, Q-∞ with large oscillation. Not expected to be settled here; identify the smallest missing lemma.

## 5. Forbidden / false routes
- Gronwall/Duhamel in $L^\infty$ (KNS Remark 2): $\|\partial_xe^{-t\Lambda}\|_{L^1\to L^1}\sim t^{-1}$ is not integrable at $\lambda=1$.
- Angle "every $u\in\mathcal W_p$ is smooth for $t>0$" (De Giorgi regularization of arbitrary distributional solutions): false if S1
  holds. De Giorgi/Caffarelli–Vasseur needs level-set energy inequalities, which distributional solutions need not satisfy.
- Alibaud–Andreianov with bounded traces $v(0^\pm)=\pm1$ at $\lambda=1$: $\Lambda$ of a jump $J$ is $\frac J\pi\,\mathrm{p.v.}\frac1x$ (not $L^1_{loc}$);
  balancing it with $(\frac12u^2)_x$ forces $u^2\gtrsim\log\frac1{|x|}$, so the traces must be infinite.
- Kato/$L^1$-contraction for distributional solutions: requires entropy (or renormalized) inequalities.

## 6. Claims ledger (initial)
- C1 [to prove] $V\in\bigcap_{p<\infty}L^p(\mathbb T)$, $V\notin L^\infty$, $\frac12V^2+\tilde HV=\frac12$ a.e.; hence $V$ is a stationary distributional
  solution of (B) and $-V$ one of (79). [numerical: identity to 25 digits at 5 points, weak form to $10^{-29}$, `code_A/weak_form_mp.py`]
- C2 [to prove] Non-uniqueness: for $u_0=V$, the stationary solution and $S(t)V$ both lie in $\mathcal W_p(T)$ for every $p\in(1,\infty)$ (and in
  $C([0,T];H^s)$ for every $s<\frac12$), and differ for every $t>0$; a one-parameter family by switching at any time $t_0$. Answer to Q: NO.
- C3 [to prove] $L^2$ stationary solutions are exactly $\mathrm{Im}(q\circ I)$, $I$ inner (up to the constant); bounded ones are constant; the
  non-constant ones lie in no $H^{1/2}$, BMO or $L^\infty$.
- C4 [to prove] Small oscillation: bounded distributional solutions $u,v$ with the same datum and $|u+v-2c(t)|\le2\theta<2$ coincide.
- C5 [open] Q-b, Q-E, Q-∞ (large oscillation).

## 7. Ledger updates (after constructor A; nothing below is [proved] until audit + blind reconstruction)
- C1 → `constructor_A.md` Theorem 1, Lemma 2.1 (§2) [claimed by constructor A; audit + blind reconstruction pending].
- C2 → Theorem 2 (§3) [claimed; pending]. Answer to Q: **NO**, for every $p\in(1,\infty)$; also in $C([0,T];H^s)$, $s<\frac12$, and for KNS's
  weak-solution notion. The datum is $V$ for (B), $-V=\frac2\pi\log\tan\frac{\pi x}2$ for (79).
- C3 → Proposition 3, Lemma 4.1 (§4) [claimed; pending].
- C4 → Theorem 4, Corollary 5.2 (§5) [claimed; pending].
- C6 (new) → Theorem 5 (§6) [claimed; pending]: for every $u_0\in L^p$, $1<p<\infty$, the KNS solution is the unique distributional solution in
  $C([0,T];L^1)\cap L^2_{loc}$ satisfying, for each $\varepsilon>0$, $v(x+h,t)-v(x,t)\le\kappa_\varepsilon h$ ($t>\varepsilon$, $h>0$, a.e. $x$) for (B), i.e.
  $v(x+h,t)-v(x,t)\ge-\kappa_\varepsilon h$ for (79). Method: Oleinik duality with the adjoint $\varphi_t+a\varphi_x-\Lambda\varphi=0$.
- C5 [open] → §7 of `constructor_A.md`. Q-b and Q-∞ reduce to **Lemma M** (bounded distributional solutions at $\lambda=1$ satisfy the Oleinik
  bound; Proposition 7.1 [claimed]). Q-E is open; the counterexample is not in $\mathcal E$.
- Literature point (for K5, K7). The introduction of K5 says that weak-solution uniqueness (for bounded weak solutions) "has been generalized
  to the critical case λ = 1" by KNS, Dong–Du–Li, Miao–Wu and Chan–Czubak "for a large class of initial data". Read literally, this is Lemma M.
  KNS prove only K2, and Chan–Czubak contain no uniqueness statement. Dong–Du–Li and Miao–Wu are well-posedness results in their own classes,
  checked from abstracts only. To be checked by the auditors. Without boundedness the sentence is false (C2).
