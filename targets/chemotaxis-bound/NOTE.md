STATUS (2026-12-31 06:18 PT): the delay (N179(b)) is no longer open: Theorem 6.2 of the source holds with t₁ = C(1 + log σ⁻¹). See `targets/chemotaxis-delay/AUDIT.md`.

STATUS (2026-12-10 14:52 PT): eighth pass VERIFIED (hostile H + blind H, clean access): Lemma T proved; τ_C ≍ L²/max{γ, log min{εM₀L², M₀/θ}} for radial data under
(1.6) (two-sided, all regimes); the source's formula L²/max{γ, log(εM₀)} fails in the gap regime. **N178 ANSWERED for radial data (progress full; result disproved).**
Open beyond the question: non-radial data; the 1/log γ loss in unit windows; T > 2 in the L¹→L∞ problem; the delay (N179(b)). See AUDIT.md.

STATUS (2026-12-10 11:40 PT): seventh pass VERIFIED (hostile G + blind G, clean access): two-sided bounds for the half-time — under (1.6) with supp ρ₁(·,0) ⊂
{L/2 ≤ |x| ≤ L}, supp η ⊂ B₂: τ_C ≤ C(L²/max{γ, log(εM₀)} + 1) (no additive log γ; known in substance from KNRY Thm 7.3) and τ_C ≥ cL²/max{γ, log(εM₀) +
min{2 log L, log⁺(1/(εθ))}}; τ_C ≍ L²/max{γ, log(εM₀)} when min{L², 1/(εθ)} ≤ (εM₀)^K. Open: the gap regime (missing Lemma T); T > 2; the delay. See AUDIT.md.

STATUS (2026-12-10 09:40 PT): sixth pass VERIFIED (hostile F + blind F): the factor log γ is needed (‖P_Tρ₀‖_∞ ≥ cγ^{1/2}T⁻¹log γ for γ ≥ γ₀, 1 ≤ T ≤ γ^{1/2})
and ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ from t ≥ 1, so the exact order is γ^{1/2}log γ for t ∈ [1,2]; the a < 1 < r₀ hitting-density dependence is closed (blind F, Lemma 5.3).
Open: the T-dependence for T > 2; the delay. N178 PARTIAL (substantially stronger). See AUDIT.md.

STATUS (2026-12-10 07:40 PT): fifth pass VERIFIED (hostile E + blind E): ‖P_t‖_{1→∞} ≤ Cγ^{1/2}log γ for all data, t ≥ 2; with the first-pass lower bound the
non-radial exponent is exactly ½. Open: whether log γ is needed; T ∈ (1,2); the delay. N178 PARTIAL (substantially stronger). See AUDIT.md.

STATUS (2026-12-10 06:33 PT): fourth pass VERIFIED (hostile D + blind D): non-radial data in a ball keep the radial order γ^{1/4}; ‖P_t‖_{1→∞} ≲ γ^{3/4} for all data
(t ≥ 2), so the non-radial exponent lies in [½, ¾]; the missing lemma (M2D) is false as stated. N178 PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-10 05:02 PT): third pass VERIFIED (hostile C + blind C): radial bound sup_{t≥1}‖P_t‖^rad_{1→∞} ≲ γ^{1/4} at every radius (exact order, prob:radial); Bessel bounds and conj:F proved; conj:L(ii) false as stated. N178 PARTIAL (stronger). Paper v2 remark 'sup √y p₁ ≤ 0.1962' is false (erratum in v3). See AUDIT.md.

STATUS (2026-12-09 03:22 PT): VERIFIED (hostile + blind), second pass: Problem prob:kernel answered (γ-uniform rim bound, Theorem K); plateau supremum ≤ 320 + 34γ^(1/4) for radial data and exact order γ^(1/4) (Theorem P, Corollary LB) (AUDIT.md). N178 PARTIAL; full annulus bound, non-radial data and prob:delay open.
# Target chemotaxis-bound — γ-free L¹→L^∞ bound for the flat-top Fokker–Planck flow (P126-Q2, main) and sharpness of τ_C (P126-Q1, secondary)

Status: literature verdict STILL OPEN for both (catalog/openness/F_operators_pde.md, blocks P126-Q1/Q2).
Locked note. Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical], [failed], [to prove].

## 1. Source (verbatim)
A. Kiselev, F. Nazarov, L. Ryzhik, Y. Yao, *Chemotaxis and reactions in biology*, arXiv:2004.06441 (v1), JEMS 25 (2023) 2641–2696.
TeX: `data/src/P126/main.tex`. Numbering as in v1 (TeX labels in brackets).

**Q2** — Remark 6.3, §6, after the proof of Theorem 6.2 [thm1], pp. 32–33 (TeX l. 2439–2462):
> The appearance of $\log \gamma$ in the definition of $t_1$ is likely not optimal. [...] this extra correction comes from the
> $\gamma^2$ factor in $Z_1$ and $Z_2$, which is due to the $\gamma$ factor in our $L^\infty$ estimate of $\rho$ in
> Theorem~\ref{thm:L_infty_bound} $\|\rho(\cdot,t)\|_\infty \leq C\gamma \|\rho_0\|_1$ for all $t\geq 1$. Such a bound would be
> optimal if we had $H=(-\Delta)^{-1}\chi_{B(0,1)}$ [...]. But for the weight $e^H$ in (\ref{eH}), the top is flat and
> $\|e^H\|_1 \sim \|e^H\|_\infty$, which suggests that there should not be a $\gamma$ factor, and we should have
> $\|f(\cdot,t) e^H\|_{L^\infty} \leq C \|f_0 e^H\|_1$ for $t\geq 1$. We can not show this [...].

Commented-out line after it (TeX l. 2461, not printed): "It would be nice to prove it -- or show that $\gamma$ is indeed needed even in this case."

**Q1** — §1, paragraph after the Remarks to Theorem 1.1 [main1], p. 5 (TeX l. 510):
> We believe that, possibly up to a logarithmic in $\gamma$ correction, the result of Theorem~\ref{main1} is sharp. It provides an
> indication that the presence of chemotaxis can significantly improve reaction rates if $\gamma\gg \log(M_0\epsilon)$. [...] one
> can expect chemotaxis to provide significant improvement only if $\gamma$ is sufficiently large.

## 2. Precise statements (notation fixed here)
Potential (4.11) [H:explicit], $r=|x|$, $r_1:=2^{-1/2}$:
$H=\frac{\gamma}{8}(1-\log2)$ ($r<r_1$); $H=\frac{\gamma}{4}(\log r+1-r^2)$ ($r_1\le r<1$); $H=-\frac{\gamma}{4}\log r$ ($r\ge1$).
$H\in C^{1,1}$, $H'(r)=-\gamma\frac{(r-r_1)(r+r_1)}{2r}$ on $[r_1,1]$, $H'=-\gamma/(4r)$ for $r\ge1$, $\Delta H=-\gamma\,\mathbf 1_{r_1<r<1}$.
FP flow (5.1): $\partial_t\rho=\Delta\rho-\nabla\!\cdot(\rho\nabla H)$; $f=\rho e^{-H}$ solves (5.3) $\partial_tf=\Delta f+\nabla H\cdot\nabla f$.
Equivalently $\rho(t)=$ law of $X_t$, $dX=\nabla H(X)dt+\sqrt2\,dB$ ($\nabla H$ is globally Lipschitz, $|\nabla H|\le\gamma/4$).
Write $N(\gamma,T):=\sup_{t\ge T}\sup_{\rho_0\ne0}\|\rho(t)\|_\infty/\|\rho_0\|_1=\sup_{t\ge T}\operatorname{ess\,sup}_{x,y}p_t(x,y)$,
and $N_{\rm rad}$ the same with radial $\rho_0$.

- **Q2(a) (literal conjecture).** $\exists C$ such that $N(\gamma,1)\le C$ for all large $\gamma$. Interpretation fixed: $C$ absolute;
  data $\rho_0\in L^1$ (the paper's class $L^1\cap L^\infty(e^{-H})$ is covered by our examples: bounded, compactly supported, $\ge0$).
- **Q2(a') (exponent).** Determine $\beta$ (resp. $\beta_{\rm rad}$) with $N(\gamma,1)=\gamma^{\beta+o(1)}$ (resp. radial).
- **Q2(b) (underlying goal).** Remove $\log\gamma$ from the delay $t_1=C(1+\log\sigma^{-1}+\log\gamma)$ of Theorem 6.2. Semi-precise; we only
  record what the answer to (a)/(a') implies for the route of Remark 6.3.
- **Q1 (sharpness).** Setting of Theorem 1.1: radial data; $\rho_2(\cdot,0)=\theta\eta$, $\eta\in C_c^\infty$ radial,
  $\chi_{B_1}\le\eta\le1$ (fix: $\operatorname{supp}\eta\subset B_{R_\eta}$, $R_\eta\le 11/10$); $\gamma=\theta\chi$. For a *lower* bound we must cap
  the mass of $\rho_1$: fix $\|\rho_1(\cdot,0)\|_1=M_0$ (as in (4.12) [oct810]) and $\operatorname{supp}\rho_1(\cdot,0)\subset\{|x|\ge L/2\}$ (the
  paper's hypothesis for $\tau_D$). $\tau_C$ = time at which $\|\rho_2\|_1$ has dropped by $\pi\theta/2$. Goal: $\tau_C\gtrsim L^2/\gamma$
  (matching $\tau_C\lesssim L^2/\gamma+\log\gamma$ up to the additive $\log\gamma$), in the regime of Theorem 1.1 when
  $\gamma\gg\log(\epsilon M_0)$; and a general lower bound of the form $\tau_C\gtrsim L^2/(\gamma+\log(\cdots))$.

## 3. Known results (verified in the TeX)
- Thm 3.1 [thm:L_infty_bound] (l. 882–893; proof l. 3243–3303, Carlen–Loss): if $\Delta\Phi\ge-\gamma$ then
  $\|\rho(t)\|_\infty\le C(d)\max\{t^{-d/2},\gamma^{d/2}\}\|\rho_0\|_1$. Here $d=2$: $N(\gamma,1)\le C\gamma$, i.e. $\beta\le1$.
- Thm 6.2 [thm1] (l. 2373–2436): delay $t_1=t_{11}+t_{12}+t_{13}$, $t_{13}=\frac1c\log(Q_1/Z^\sigma)$ with
  $Q_1=C\gamma^2\|\rho_0\|_1^2e^{-H(0)}$; the $\gamma^2$ is (the square of) the $L^\infty$ constant.
- Thm 1.1 [main1] (l. 466–484): $\tau_C\lesssim L^2/\gamma+\log\gamma$ (radial, (1.6)); $\tau_D\gtrsim L^2/\log(\epsilon M_0)$ ($\chi=0$).
- Thm 7.3 [mainalt1] (l. 2895–2898): a quarter of $\rho_2$ reacts by $C_1L^2/\gamma$. No lower bound on $\tau_C$ anywhere in the paper.
- Prop 4.2 [lemma:FP_comparison] (l. 1154–1170): radial mass comparison; Prop 4.3 [compmassprop521] (l. 1290–1302).
- Openness block: cataloguer heuristic $\beta_{\rm rad}=1/4$, $\beta=1/2$ (up to logs); arrival-window mechanism (unverified).

## 4. Case split / sub-questions
- S1 (disproof, general data): lower bound $N(\gamma,1)\ge c\gamma^{1/2}$ (point-like data at distance $\ell\approx\sqrt{\gamma/2}$). Tractable.
- S2 (disproof, radial data): $N_{\rm rad}(\gamma,1)\ge c\gamma^{1/4}$ (ring data). Tractable.
- S3 (time scale): lower bound for $N(\gamma,T)$, $1\le T\lesssim\gamma^{1/2}$: no γ-free bound before $t\sim\gamma^{1/2}$.
- S4 (matching upper bounds): $N\lesssim\gamma^{1/2}\log\gamma$, $N_{\rm rad}\lesssim\gamma^{1/4}$ (conjectural). Hard: needs arrival-flux
  control at the rim plus kernel bounds from the unit circle.
- S5 (Q1): lower bound on $\tau_C$ by duality against the strongest admissible radial drift $\gamma(-\Delta)^{-1}\eta$ (BESQ hitting times).

## 5. Forbidden / false routes
- Proving Q2(a): false (S1, S2). The "flat top, $\|e^H\|_1\sim\|e^H\|_\infty$" heuristic of Remark 6.3 is static; the peak is dynamic
  (arrival bursts at the rim $r=r_1$), so no argument using only the shape of $e^H$ can work.
- Carlen–Loss / any argument using only $\Delta H\ge-\gamma$ cannot beat $\gamma$ (the class contains $\gamma(-\Delta)^{-1}\chi_{B_1}$).
- Q2(b) via an $L^\infty$ bound $C\gamma^\beta$ for $t\ge1$ keeps $t_{13}\ge c\,\beta\log\gamma$; since $\beta\ge1/2$ this route cannot remove
  $\log\gamma$. A γ-free $L^\infty$ bound can hold only for $t\ge T\gtrsim\gamma^{1/2}$ (S3).
- Q1 for non-radial data: the comparison fails (the drift of non-radial $\rho_2\le\theta\eta$ is not controlled by enclosed mass).

## 6. Claims ledger (initial)
- C1 [to prove] S1: $\exists c,\gamma_0$: $N(\gamma,1)\ge c\gamma^{1/2}$ for $\gamma\ge\gamma_0$ (nonnegative smooth compactly supported data).
- C2 [to prove] S2: $N_{\rm rad}(\gamma,1)\ge c\gamma^{1/4}$.
- C3 [to prove] S3: $N(\gamma,T)\ge c\gamma^{1/2}/T$, $N_{\rm rad}(\gamma,T)\ge c\gamma^{1/4}T^{-1/2}$ for $1\le T\le c'\gamma^{1/2}$.
- C4 [to prove] γ-free interior bound: $\rho(x,t)\le C\delta^{-2}\|\rho_0\|_1$ if $|x|\le r_1-\delta$, $t\ge\delta^2$.
- C5 [to prove] Q1: $\tau_C\ge cL^2/\gamma$ when $\gamma\ge C\log(\epsilon M_0L^2/\gamma)$; in general $\tau_C\ge cL^2/(\gamma+\log(2+\epsilon M_0L^2/\gamma))$.
- C6 [to prove] S4 sharp upper bounds (open).

## 7. Ledger updates
- (constructor A, see `constructor_A.md`) — to be filled by the coordinator after audit.

## Ledger updates (coordinator)
- 2026-12-06 01:45 PT — constructor A [claimed, audit pending]: γ-free bound of Remark 6.3 FALSE: for γ ≥ 10^8, 1 ≤ T ≤ 10^{−4}γ^{1/2},
  ||ρ||_∞ ≥ 2.4·10^{−4}γ^{1/2}/T near T (general data), ≥ 4.4·10^{−3}γ^{1/4}T^{−1/2} (radial); γ-free bound only possible for t ≳ γ^{1/2};
  Q1 radial: τ_C > L²/(100γ) when εM_0L²/γ < 25πe^{2.11γ}. [numerical] sharp rates γ^{1/2}log γ (general), 0.077γ^{1/4} (radial).
  Missing lemma: γ-uniform rim kernel bound q_u(r_1,r_1) ≤ Cu^{−1/2}. Hostile audit (+literature) and blind reconstruction launched.
