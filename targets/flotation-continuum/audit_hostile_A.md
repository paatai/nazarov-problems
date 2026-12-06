# Hostile audit A of `constructor_A.md` — target `flotation-continuum`

Author of record: Paata Ivanisvili. Role: hostile auditor (A). I read `ROLES.md`, `NOTE.md`, the paper
(`data/pdf/P144.txt`, journal pagination; preprint `P144_preprint.txt` compared for the cited statements) and
`constructor_A.md`. I did **not** read `constructor_B.md`, `blind_reconstruction.md` or any other audit file.

## VERDICT: **VALID WITH FIXES**

**Version audited.** `targets/flotation-continuum/constructor_A.md`, 729 lines, file time 2026-12-06 06:39. It contains
Theorem A (unique, locally Lipschitz $\alpha(s)$; Lipschitz family $s\mapsto K_s$; each $K_s$ convex, not an ellipse, and
$(K_s)_{\delta(\alpha(s))}=\cos\alpha(s)\,K_s$), Theorem B (pairwise affine non-equivalence), Lemmas 1–5, 8, 9 and Props. 6–7.

**Summary.**
- I found no fatal error. Every inequality was re-derived and every quantifier checked.
- The paper's results are used only inside their stated hypotheses: Claim 2.1, Lemma 2.3 (via the C-norm form (1.1)),
  Claim 4.1 and Claim 4.2.
- Four local defects need correcting (§9, F1–F4). Each has an explicit one-line repair, and none changes any statement,
  constant or conclusion.
- I wrote an independent numerical implementation of the paper's §4 construction for $l=5$ (§8). It agrees with every
  claim that can be tested numerically. In particular:
  - $E(s,\cdot)$ is strictly decreasing, with a single zero, on a fixed $\alpha$-window;
  - the invariant $N_5(K_s)=s/(1+m_s)$ is strictly increasing in $s$ on $[0.001,0.02]$;
  - the affine-invariant volume product $|K_s|\,|K_s^\circ|$ is strictly decreasing in $s$, which independently corroborates Theorem B.

Numerics are evidence, not proof. The verdict rests on the line-by-line check in §§2–7.

---------------------------------------------------------------------------------------------------------------------------

## 1. Checklist (each item is detailed below)

| item | claim in constructor_A | result |
|---|---|---|
| (Q2′)/(1.1) | C-norm form of Lemma 2.3 with $L'=L(2\pi+4L)$ | OK (§2) |
| Lemma 1 | uniform $\frac12$-contraction on a fixed ball $B_1$, $\|\varphi_{s,\alpha}\|\le2L_2s^{3/2}$, for all $(s,\alpha)\in[0,s_1]\times J_0$ | OK (§3) |
| Lemma 2, (3.1) | $\|x_p-x_{p'}\|\le(1-q)^{-1}\|H_px_{p'}-H_{p'}x_{p'}\|$ | OK (§3) |
| Lemma 3 | $\mathrm{Lip}\,\rho_Q\le R\sqrt{R^2/r^2-1}$ | OK, and sharp (§3) |
| Lemma 4 | $\mathrm{Lip}\,\rho_{s,\alpha}\le C_\Lambda\sqrt s$ for **every** $\alpha\in J_0$ | OK (§3) |
| Lemma 5 | $\|\rho_{[\alpha']}-\rho_{[\alpha'']}-(\cos\alpha'-\cos\alpha'')-(T_{\alpha'}-T_{\alpha''})(\rho-1)\|\le C_5\Gamma(\Gamma+\Lambda)|\alpha'-\alpha''|$ | OK after F1–F3 (§4) |
| Prop. 6(a)–(e) | Lipschitz dependence; (c) $\vert\Delta E/s-\Delta\mu_l\vert\le C\sqrt s\,\vert\Delta\alpha\vert$ | OK (§5) |
| $\mu_l'(\alpha_l)$ | $=(\cos2\alpha_l-\cos l\alpha_l)/\sin\alpha_l=-(\cos\frac{2\beta_l}l+\sin\beta_l)/\cos\frac{\beta_l}l<0$ | OK (§5) |
| Prop. 7 | strict decrease of $E(s,\cdot)$ on a **fixed** $J$, rate $\frac{c_0}2s$; unique zero | OK; $J$ independent of $s$, constants uniform (§5) |
| Thm A | items 1–4 | OK (§6) |
| Lemma 8 | affine maps between $R_{2\pi/l}$-invariant bodies, $l\ge3$, are $x\mapsto\lambda Ux$ with $U\in O(2)$ | OK; reflections correctly included (§7) |
| Lemma 9 | $N_l$ similarity-invariant; $N_l(K_s)=s/(1+m_s)$; strictly increasing | OK; strictness via the Lipschitz bound on $s\mapsto\varphi_s$ (§7) |
| Thm B | pairwise affine non-equivalence | OK (§7) |

---------------------------------------------------------------------------------------------------------------------------

## 2. The paper's results that are used, with their exact hypotheses

- **Claim 2.1 (p. 96).**
  - Statement: if $\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}<\cos\alpha$, then $t_\pm$ are well defined and $|t_\pm-\cos\alpha|<\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}$.
  - Proof re-checked: the half-annulus areas are $\frac\pi2(2\Gamma\pm\Gamma^2)$, and the chord of the bigger disc has length $\ge2\sin\alpha$
    in the relevant range.
  - Consequence used (p. 102): $(1-\Gamma)B\subset K\subset(1+\Gamma)B$ implies $t_-\le t_\rho(\theta,\delta)\le t_+$ for all $\theta$, hence
    $t_-B\subset K_\delta\subset t_+B$. Correct for star bodies, by monotonicity of the cap area in $K$.
  - Every use (Lemma 4; Claims 5.2(b), 5.5) checks the hypothesis through $\pi\Gamma(1+\Gamma)/(2\sin\alpha)\le\kappa\Gamma<\cos\alpha$, with
    $\kappa=\pi/\sin a_-$ and $\Gamma\le1$. Correct.
- **Lemma 2.3 (p. 97; "Lemma 2.1" in the preprint, same statement).**
  - Hypotheses: $I\subset(0,\frac\pi2)$ compact, $\alpha\in I$, $\delta=\delta(\alpha)$, $0<\Gamma<\gamma(I)$, and star bodies with continuous radial
    functions satisfying $\|\rho_j-1\|_C\le\Gamma$.
  - I re-read the proof on pp. 98–100: the cone decomposition, the inclusion into $C_{\alpha_+}\setminus C_{\alpha_-}$ (case analysis as in
    constructor §1.3, correct), the chord sandwich (valid for star bodies), the elementary inequality, the localisation
    $|\theta-\theta'|\le L\sqrt\Gamma$, and the final division by $\cos(\theta-\theta')$. No gap.
  - The C-form: $Q_\sigma|f|\le4\sigma\|f\|$ and $\Gamma\|f\|_{L^1}\le2\pi\sqrt\Gamma\|f\|$, which gives (1.1) with $L'=L(2\pi+4L)$. Correct.
  - Every use of (1.1) has $\alpha\in J_0$ (compact) and $\Gamma\le s+r_1<\gamma_0$ or $\Gamma\le2\bar s<\gamma_0$. Checked in Lemma 1,
    Lemma 4 ("size of $E$") and Prop. 6(b)–(e).
- **Claim 4.1 (p. 104).**
  - Statement: $dF_\alpha$ is invertible on $C_l'$, with inverse norm uniformly bounded for $\alpha$ near $\alpha_l$.
  - Proof re-checked: $\mu_0<0$; $|\sin(mx)|<m|\sin x|$ for $m\ge2$ and $\sin x\ne0$; the tail bound for large $m$; and the resolvent identity
    $S=(\cos\alpha)^{-1}(\mathrm{Id}+TS)$ with $T:L^2\to C$ bounded.
  - $J_0$ is chosen inside the neighbourhood where it holds (§2 of the constructor). Correct.
  - For $l=5$ (numerically, §8): $\min_{m\ge2}\mu_{5m}(\alpha_5)=\mu_{10}(\alpha_5)=0.04778$ and $\mu_0(\alpha_5)=-1.289$. All $\mu_{5m}$, $m\ge2$ (checked up to
    $m=3999$), stay positive on at least $\alpha_5+[-0.30,\,0.1195]$; the right end is set by $m=5$.
- **Claim 4.2 (p. 105).** Restated with constants uniform in $(s,\alpha)$ as Lemma 1. Correct; see §3.

None of the constructor's arguments uses the paper's continuity of $\alpha\mapsto S_\alpha$ (pp. 106–107). Only the uniform bound
$M_S$ enters, through (3.1). I confirm this.

---------------------------------------------------------------------------------------------------------------------------

## 3. Lemmas 1–4

- **Lemma 1.**
  - Contraction: $H(\varphi_1)-H(\varphi_2)=S_\alpha PR$, because $dF_\alpha(\varphi_1-\varphi_2)\in C_l'$, $P$ is the identity on $C_l'$ and
    $S_\alpha=(dF_\alpha|_{C_l'})^{-1}$. Hence the factor is $3M_SL_0\sqrt{s_1+r_1}\le\frac12$ by (b).
  - $\|H(0)\|\le L_2s^{3/2}$, because $F_\alpha(1)=0$ ($B_{\delta(\alpha)}=\cos\alpha\,B$) and $P\,dF_\alpha(\cos l\theta)=0$.
  - Parts 1–3 follow. The ball $B_1$ is fixed and independent of $(s,\alpha)$, which is what (3.1) needs.
- **Lemma 2 / (3.1).**
  - The standard estimate holds.
  - $PF_{\alpha''}(1+s''\cos l\theta+\varphi'')=0$, since $S$ is injective.
  - Hence $H_{s',\alpha'}(\varphi'')-\varphi''=-S_{\alpha'}P[F_{\alpha'}(\cdots')-F_{\alpha''}(\cdots'')]$, which gives the constant $2M_S$.
- **Lemma 3.**
  - Write $n=e(\varphi_1+\psi)$ with $\cos\psi\ge r/R$. Then
    $\cos(\varphi_2-\varphi_1-\psi)=\cos\psi[\cos(\varphi_2-\varphi_1)+\sin(\varphi_2-\varphi_1)\tan\psi]\ge\cos\psi(\cos\Delta-\tau_0\sin\Delta)$.
  - Subdividing and letting $n\to\infty$ gives the bound.
  - Sharp: the square inscribed in $B$ ($R=1$, $r=2^{-1/2}$) has $\max|\rho'|=1=R\sqrt{R^2/r^2-1}$.
- **Lemma 4 (re-derived).** Let $\Gamma:=\|\rho_{s,\alpha}-1\|\le s+2L_2s^{3/2}\le2s$.
  - Claim 2.1 gives $t_-B\subset K_{[\alpha]}\subset t_+B$ with $|t_\pm-\cos\alpha|\le\kappa\Gamma$, and $K_{[\alpha]}$ is convex.
  - With $y=\kappa\Gamma/\cos\alpha\le\frac19$: $R/r\le\frac{1+y}{1-y}\le1+\frac83y$, so $R^2/r^2-1\le\frac{16}3y+\frac{64}9y^2\le7y$.
  - Lemma 3 gives $\mathrm{Lip}\,\rho_{[\alpha]}\le2\sqrt{7\kappa\Gamma/\cos a_+}$.
  - The fixed-point identity $\cos\alpha\,\rho=\rho_{[\alpha]}+E\cos l\theta$ holds at **every** fixed point, not only at $\alpha(s)$, because
    $PF_\alpha(\rho_{s,\alpha})=0$. With $|E|\le\frac4\pi(\|dF_\alpha\|+L_0\sqrt\Gamma)\Gamma\le C_Es$, it gives
    $\mathrm{Lip}\,\rho\le(2\sqrt{14\kappa s/\cos a_+}+lC_Es)/\cos a_+$.
  - There is no circularity: Lemma 3 uses only the convexity of the floating body.
  - Numerically the true size is $\mathrm{Lip}\,\rho_{s,\alpha}\approx(4.9\text{–}8.1)\,s\le0.97\sqrt s$ on the scanned $\alpha$-windows of Table 3 (§8). The bound
    $C\sqrt s$ is crude but true, and the crude rate suffices, since Lemma 5 then gives $\Gamma(\Gamma+\Lambda)=O(s^{3/2})$.

---------------------------------------------------------------------------------------------------------------------------

## 4. Lemma 5 (the mixed lemma): re-derivation

**Claim 5.1 (single chord).**
- Windows: $g_\theta'=\rho'\cos-\rho\sin\le\Lambda_0-\frac34\sin\frac{a_-}2=-c_g$ on $W_+$.
- Outside region: $g_\theta\le\cos(\alpha+w)+\Gamma\le\cos\alpha-w\sin\alpha+\Gamma<\cos\alpha-2\kappa\Gamma$.
- Middle region: the conclusion $g_\theta>\cos\alpha+2\kappa\Gamma$ is true. The displayed intermediate step is not justified by the listed
  smallness conditions; see **F2**.
- The chord is the segment $[\varphi_-,\varphi_+]$, with $u_\pm=\pm\sqrt{\rho_\pm^2-t^2}$. Correct.

**Claim 5.2.**
- $\partial_tA=-\ell$ by Cavalieri.
- $\partial_\theta A$: the integrand derivative is $t^2\sec^2(\varphi-\theta)\tan(\varphi-\theta)$, and
  $\int_{\varphi_-}^{\varphi_+}=\frac{t^2}2[\tan^2]=\frac12(u_+^2-u_-^2)=\frac12(\rho_+^2-\rho_-^2)$. The sign is correct.
- The domination statement as written is false at the corners of the chosen neighbourhood; see **F1**. The conclusion holds.
- The IFT gives $\partial_\theta t_\rho=(\rho_+^2-\rho_-^2)/(2\ell)$ and $\partial_\delta t_\rho=-1/\ell$, with $|\partial_\theta t_\rho|\le C_1\Gamma$.
- Both formulas were confirmed numerically to 9–10 digits (§8). I also reproduced the constructor's spot values $-0.0165272289$ and $-0.98680945386$.

**(5.3a)–(5.3c).** I redid the expansion. Write $\varphi_+=\theta+\alpha+b_+$ and $\varphi_-=\theta-\alpha-b_-$ (renaming the constructor's $a_\pm$; see **F3**). Then:
- $\frac12\int_{\varphi_-}^{\varphi_+}\rho^2=\alpha+\frac{b_++b_-}2+\int_{\theta-\alpha}^{\theta+\alpha}(\rho-1)+O(\Gamma^2)$;
- $b_\pm=-(\tau-r_\pm\cos\alpha)/\sin\alpha+O(\Gamma^2)$;
- $\frac{t\ell}2=\cos\alpha\sin\alpha+\tau\sin\alpha+\cos\alpha\frac{r_++r_--2\tau\cos\alpha}{2\sin\alpha}+O(\Gamma^2)$.

Collecting terms:
- the $r_\pm$ terms are $+\frac{(r_++r_-)\cos\alpha}{2\sin\alpha}-\frac{(r_++r_-)\cos\alpha}{2\sin\alpha}=0$ (exact cancellation);
- the $\tau$ terms are $-\tau(\frac1{\sin\alpha}+\sin\alpha-\frac{\cos^2\alpha}{\sin\alpha})=-2\tau\sin\alpha$;
- the constants are $\alpha-\sin\alpha\cos\alpha=\delta(\alpha)$.

Hence $\tau=T_\alpha(\rho-1)(\theta)+O(\Gamma^2)$. Correct.

**(5.3d).**
- Exact side: $-\frac1\ell=-\frac1{2\sin\alpha}+\frac{r_++r_-}{4\sin^3\alpha}-\frac{\tau\cos\alpha}{2\sin^3\alpha}+O(\Gamma^2)$. Here $|y|\le\frac a4$ with $a=2\sin\alpha$, so the
  remainder is $\le\frac43y^2/a^3$.
- Linear side: $\frac{d\alpha}{d\delta}=\frac1{2\sin^2\alpha}$ and
  $\partial_\alpha T_\alpha f=-\cot\alpha\,T_\alpha f+\frac{f(\theta+\alpha)+f(\theta-\alpha)}{2\sin\alpha}$.
- The two sides agree up to $O(\Gamma^2+\Lambda\Gamma)$. (5.3a) is the only place where $\mathrm{Lip}\,\rho$ enters here.

**Claim 5.4.**
- Integrate (5.3d) over $[\delta'',\delta']$.
- Every intermediate $\delta=\delta(\alpha)$ has $\alpha\in[\alpha'',\alpha']\subset I$, and its level lies in $U_\alpha$ (Claim 5.2(b)). So the uniform
  constant applies, and $|\delta'-\delta''|\le2|\alpha'-\alpha''|$.
- The variation bound $|M(\theta)-M(\varphi)|\le C(\Gamma+\Lambda)|\theta-\varphi||\Delta\alpha|$ is correct (split formula for
  $(T_{\alpha'}-T_{\alpha''})f$).

**Claim 5.5.**
- $t(\theta')-t(\varphi)\cos d\ge\frac{\cos a_+}2\cdot\frac{2d^2}{\pi^2}-C_1\Gamma d>0$ for $d>C_2\Gamma$. Correct.
- The $O(\Gamma)$ localisation of minimisers (instead of the paper's $O(\sqrt\Gamma)$) is essential, and it is correctly derived from
  $|\partial_\theta t_\rho|\le C_1\Gamma$.

**Conclusion of Lemma 5.**
- The two-sided bound $\frac{\Delta(\theta')}{\cos(\theta'-\varphi)}\le\rho_{[\alpha']}(\varphi)-\rho_{[\alpha'']}(\varphi)\le\frac{\Delta(\theta'')}{\cos(\theta''-\varphi)}$ is correct.
- With $\sec x-1\le x^2$ for $|x|\le1$, Lemma 5 follows.
- Numerically (§8, Table 2): the Lemma 5 error divided by $\varepsilon^2$ is constant (about 43 for a smooth body, about 18 for a triangle-wave
  body), while the naive increment is linear in $\varepsilon$.

---------------------------------------------------------------------------------------------------------------------------

## 5. Prop. 6, transversality, Prop. 7 (uniqueness of $\alpha(s)$)

**Identity (6.1).** Expanding both sides:
$F_{\alpha'}(\rho'')-F_{\alpha''}(\rho'')-(dF_{\alpha'}-dF_{\alpha''})(\rho''-1)=(\cos\alpha'-\cos\alpha'')-(\rho''_{[\alpha']}-\rho''_{[\alpha'']})+(T_{\alpha'}-T_{\alpha''})(\rho''-1)=-\mathfrak M$.
Correct.

**Prop. 6(a).**
- Lemma 5 applies to $\rho''=\rho_{s,\alpha''}$ with $\Gamma=2s$ and $\Lambda=C_\Lambda\sqrt s$. This is allowed because $s\le s_3$ forces $2s\le\Gamma_0(J_0)$ and
  $C_\Lambda\sqrt s\le\Lambda_0(J_0)$. Hence $\|\mathfrak M\|\le Cs^{3/2}|\Delta\alpha|$.
- The linear part: $P(dF_{\alpha'}-dF_{\alpha''})(s\cos l\theta+\varphi'')=(dF_{\alpha'}-dF_{\alpha''})\varphi''$, which is $O(s^{3/2}|\Delta\alpha|)$. Correct.

**Prop. 6(b), (d), (e).** Direct consequences of (1.1) and (3.1). In (d), $\Pi_l(\rho_{s',\alpha}-\rho_{s'',\alpha})=s'-s''$ exactly, because $\Pi_l\varphi=0$ on $C_l'$.

**Prop. 6(c).**
- First term: $\Pi_l\,dF_{\alpha'}(\varphi'-\varphi'')=0$, so it is $O(\sqrt s\cdot s^{3/2}|\Delta\alpha|)$.
- Second term: $(\mu_l(\alpha')-\mu_l(\alpha''))s-\Pi_l\mathfrak M$.
- So $|\Delta E-\Delta\mu_l\,s|\le Cs^{3/2}|\Delta\alpha|$. Correct.
- This is exactly the factor $|\Delta\alpha|$ that the paper's p. 107 estimate lacks. With Lemma 2.3 applied separately at two values of $\alpha$, one gets only
  $|\Delta E-\Delta\mu_l s|\le Cs^{3/2}$, with no $|\Delta\alpha|$. Gap (G1) of the constructor is therefore correctly identified, and Lemma 5 is what closes it.
- Numerically (§8, Table 3), the defect near $\alpha_5$ is in fact about $(1.9\text{–}2.3)\cdot10^3s^2|\Delta\alpha|$ for $s\le0.01$. That is sharper than $C\sqrt s$, but the
  constant is large.

**$\mu_l'$, closed form and sign.**
- Direct differentiation: $\mu_l'(\alpha)=-\sin\alpha-\frac{\cos l\alpha}{\sin\alpha}+\frac{\sin(l\alpha)\cos\alpha}{l\sin^2\alpha}$.
- Substituting $\sin(l\alpha_l)=l\sin\alpha_l\cos\alpha_l$ gives $\mu_l'(\alpha_l)=\frac{\cos2\alpha_l-\cos l\alpha_l}{\sin\alpha_l}$.
- For $l=4k+1$, $\alpha_l=\frac\pi2-\frac{\beta_l}l$: $\cos2\alpha_l=-\cos\frac{2\beta_l}l$, $\cos l\alpha_l=\cos(2k\pi+\frac\pi2-\beta_l)=\sin\beta_l$ and $\sin\alpha_l=\cos\frac{\beta_l}l$.
- Cross-check by the chain rule: $\mu_l=\psi(\beta)/(l\cos\frac\beta l)$ with $d\beta/d\alpha=-l$ gives $\mu_l'(\alpha_l)=-\psi'(\beta_l)/\cos\frac{\beta_l}l$, with
  $\psi'=\cos\frac{2\beta}l+\sin\beta>0$. Same value.
- Strictly negative for every admissible $l$, since $2\beta_l/l<\pi/5$.
- Numerically: $l=5$ gives $-1.6526432582$ (finite difference $-1.6526432581$), with $\alpha_5=1.421665913306$ and $\beta_5=0.745652067443$; $l=9,13,101$ reproduce
  the constructor's table. As $l\to\infty$ the value tends to $-(1+\sin\beta_\infty)=-1.67361$ with $\cos\beta_\infty=\beta_\infty$.

**Prop. 7: uniformity and a fixed window.**
- $c_0=\frac12|\mu_l'(\alpha_l)|$, and $\eta\in(0,\eta_0]$ is chosen from $\mu_l$ alone. So $J=[\alpha_l-\eta,\alpha_l+\eta]\subset J_0$ is **fixed, independent of $s$**.
  For $l=5$, $\mu_5'\le-c_0=-0.826$ holds on at least $\alpha_5+[-0.30,0.12]$.
- The constant $C$ of 6(c),(e) is uniform over $(s,\alpha)\in[0,s_3]\times J_0$: it depends only on $J_0,M_S,L_0,L_2,C_\Lambda,C_5$.
- $s_0$ is chosen **after** $\eta$, with $C\sqrt{s_0}\le c_0/2$ and $C\sqrt{s_0}<c_0\eta$.
- Then for every $s\le s_0$ and $\alpha''<\alpha'$ in $J$: $E(s,\alpha')-E(s,\alpha'')\le-\frac{c_0}2s(\alpha'-\alpha'')$, and the endpoint signs are strict.
  Existence, uniqueness and $|\alpha(s)-\alpha_l|\le\frac{2C}{c_0}\sqrt s$ follow. Correct.
- The uniqueness is relative to the fixed point $\varphi_{s,\alpha}\in B_1$, and this is how $E$ is defined. That is the right statement.

---------------------------------------------------------------------------------------------------------------------------

## 6. Theorem A

- **Item 1.**
  - $0=[E(s',\alpha')-E(s',\alpha'')]+[E(s',\alpha'')-E(s'',\alpha'')]$.
  - The first bracket is $\ge\frac{c_0}2s'|\Delta\alpha|$ in absolute value. The second is $\le(|\mu_l(\alpha'')|+C\sqrt{s'})|\Delta s|$ with
    $|\mu_l(\alpha'')|\le C\sqrt{s''}$.
  - Hence $|\Delta\alpha|\le C|\Delta s|/\sqrt{s'}$. Correct.
- **Item 2.**
  - $\|\varphi_{s'}-\varphi_{s''}\|\le Cs'^{3/2}\cdot C|\Delta s|/\sqrt{s'}+C\sqrt{s'}|\Delta s|\le C\sqrt{s_0}|\Delta s|$, and $s''=0$ is handled by Lemma 1. Correct.
  - Measured (§8): $\|\rho_{s'}-\rho_{s''}\|/|\Delta s|$ rises from $1.06$ to $2.13$ on $s\in[0.001,0.02]$. Consistent with $1+C\sqrt{s_0}$.
- **Item 3, homothety and which $\delta$.**
  - $F_{\alpha(s)}(\rho_s)=0$ means $(K_s)_{\delta}=\cos\alpha(s)\,K_s$ with $\delta=\delta(\alpha(s))=\alpha(s)-\sin\alpha(s)\cos\alpha(s)$, the cap area of the
    **unit** disc at half-angle $\alpha(s)$.
  - The density is $D=\delta/|K_s|$ and the ratio is $\lambda=\cos\alpha(s)$, i.e. $K_s=(\cos\alpha(s))^{-1}(K_s)_\delta$, as on paper p. 107.
  - Values for $l=5$:

    | $s$ | $\delta$ | $D$ | $\lambda$ |
    |---|---|---|---|
    | $0$ (disc) | $1.27474$ | $0.405761$ | $0.148578$ |
    | $0.01$ | $1.28143$ | $0.407828$ | $0.145196$ |
    | $0.02$ | $1.30002$ | $0.413504$ | $0.135805$ |

- **Item 3, convexity.** $K_s$ is a dilate of an intersection of half-planes. Correct. Measured convexity margin
  $\min(\rho^2+2\rho'^2-\rho\rho'')=0.90$ at $s=0.005$ and $0.84$ at $s=0.01$.
- **Item 3, not an ellipse.**
  - The centroid is fixed by $R$, hence $0$. An ellipse would be $\{x^{\mathsf T}Gx\le1\}$ with $R^{\mathsf T}GR=G$, so $G=cI$ by Lemma 8(i).
  - That contradicts $\Pi_l\rho_s=s\neq0$. Correct.
- **Item 3, not centrally symmetric.** $\Pi_l[\rho_s(\cdot+\pi)]=\cos(l\pi)\Pi_l\rho_s=-s$, because $l$ is odd. Correct.
- **Item 4.** $d_H\le\|\rho_{s'}-\rho_{s''}\|$ by the radial-segment argument. Correct.

---------------------------------------------------------------------------------------------------------------------------

## 7. Lemma 8, Lemma 9, Theorem B

**Lemma 8.**
- (i): $x^{\mathsf T}Nx=\mathrm{Re}((p-iq)z^2)$, and conjugation by $R_\omega$ multiplies $p-iq$ by $e^{2i\omega}$. So $\omega\notin\pi\mathbb Z$ forces $N=0$. Correct.
- (ii), centroid: $g(TK)=Tg(K)$, and $R-I$ is invertible, so $g(K_i)=0$ and $b=0$.
- (ii), inertia: $\Theta(MK)=|\det M|M\Theta(K)M^{\mathsf T}$. $R$-invariance gives $\Theta(K_i)=c_iI$ by (i), since $l\ge3$ means $2\pi/l\notin\pi\mathbb Z$. Then
  $MM^{\mathsf T}=\lambda^2I$. Correct.
- Isotropic normalisation: the paper's "isotropic position" (p. 101) is $I_K(x)=\langle Ax,x\rangle$ with $A\propto\mathrm{Id}$, i.e. $\Theta\propto I$. Lemma 8
  shows it is automatic under $l$-fold symmetry, so no normalisation step is needed, and none is used.
- Reflections: they are correctly allowed in (ii). Since $K_s$ is symmetric under $\theta\mapsto-\theta$, any reflection is a rotation composed with a symmetry
  of $K_s$, so the paper's "rotation and dilation" is right up to that composition. The constructor's correction is harmless and correct.

**Lemma 9(a).**
- Rotation: $\hat c_k\mapsto\lambda e^{-ik\omega}\hat c_k$.
- Reflection in the line of angle $\omega$: $\rho\mapsto\lambda\rho(2\omega-\cdot)$, so $\hat c_k\mapsto\lambda e^{-2ik\omega}\overline{\hat c_k}$.
- In both cases $|\hat c_l|$ and $\hat c_0$ scale by $\lambda$. Correct.

**Lemma 9(b).** $\rho_s$ is even, so $\hat c_l=\frac12\Pi_l\rho_s=\frac s2$, $\hat c_0=1+m_s$ and $|m_s|\le\|\varphi_s\|\le2L_2s^{3/2}$. Correct.

**Lemma 9(c): how strictness is obtained.**
- The algebra is right: $\nu(s')-\nu(s'')=\frac{(s'-s'')(1+m_{s'})-s'(m_{s'}-m_{s''})}{(1+m_{s'})(1+m_{s''})}$.
- As the task notes, the size bound $|m_s|\le Cs^{3/2}$ alone does **not** give monotonicity: a continuous $m_s$ with $|m_s|\le Cs^{3/2}$ may have slope
  $\gg1/s$ on short intervals.
- What is used is the **Lipschitz** bound $|m_{s'}-m_{s''}|\le\|\varphi_{s'}-\varphi_{s''}\|\le C\sqrt{s_0}|\Delta s|$ from Theorem A.2, which comes from
  Prop. 6(a),(b) and Theorem A.1, i.e. ultimately from Lemma 5.
- It enters multiplied by $s'\le s_0$, which gives the error $Cs_0^{3/2}|\Delta s|$. The displayed lower bound
  $(s'-s'')\frac{1-2L_2s_0^{3/2}-Cs_0^{3/2}}{(1+2L_2s_0^{3/2})^2}$ is correct.
- More generally, any Lipschitz constant $\Lambda_m$ of $s\mapsto m_s$ with $s_0\Lambda_m+2L_2s_0^{3/2}<1$ suffices. The step is robust.
- Numerically $m_s\approx0.452s^2$ and $s\,|dm_s/ds|\le7\cdot10^{-4}$ on $(0,0.02]$.

**Theorem B.** By Lemma 8(ii) the map is $\lambda U$; by Lemma 9(a), $\nu(s')=\nu(s'')$; by Lemma 9(c), $s'=s''$. Correct.

---------------------------------------------------------------------------------------------------------------------------

## 8. Independent numerics for $l=5$ (evidence only)

**Implementation.** Scratch code, written from scratch and outside the repository; the core module is listed in the Appendix.
- $\rho=\sum_{n\le M}a_n\cos(5n\theta)$.
- Chord ends $\varphi_\pm$: Newton on $\rho(\varphi)\cos(\varphi-\theta)=t$.
- Cap area: $A=\frac12\int_{\varphi_-}^{\varphi_+}\rho^2-\frac{t\ell}2$, using the exact antiderivative of $\rho^2$.
- Level $t$: Newton with $\partial_tA=-\ell$.
- $\rho_\delta$: from the support function $h=t$ (spectrally interpolated) via the envelope.
- The construction: the paper's map $H_{s,\alpha}$ (Picard, $c_n\leftarrow c_n-\hat F_n/\mu_{5n}(\alpha)$ for $n\neq1$) iterated to residual $\le10^{-15}$, then a secant
  iteration in $\alpha$ for $E(s,\alpha)=0$.

**Validation of the implementation.**
- Cap area agrees with an independent dense-polygon clipping computation to $\le3.1\cdot10^{-10}$.
- The envelope $\rho_\delta$ agrees with brute-force $\min_\theta t(\theta)/\cos(\theta-\varphi)$ to $2.4\cdot10^{-11}$, which is the brute-force grid limit.
- $\partial_\theta t$ and $\partial_\delta t$ formulas agree with finite differences to 9–10 digits.
- The disc gives $\rho_\delta=\cos\alpha$ to $2\cdot10^{-16}$.
- Off-collocation homothety residual $\sup|\rho_\delta-\cos\alpha\,\rho|$: $2.5\cdot10^{-16}$ at $s=0.005$ ($M=24$), and $1.0\cdot10^{-11}$ at $s=0.01$ ($M=30$; truncation-limited).
- Changing $M$ from 14 to 30 at $s=0.01$ changes $\alpha(s)$ by $4\cdot10^{-14}$.

**Table 1: the family $K_s$.** $M=14$ for $s\le0.012$, $M=18$ beyond; full grid $s=0.001,0.002,\dots,0.020$.

| $s$ | $\alpha(s)-\alpha_5$ | $(\alpha(s)-\alpha_5)/s^2$ | $m_s$ | $\nu(s)=N_5(K_s)=s/(1+m_s)$ | forward $\Delta\nu/\Delta s$ |
|---|---|---|---|---|---|
| 0.001 | 3.43042e-5 | 34.304 | 4.5214e-7 | 0.000999999547858 | – |
| 0.002 | 1.37237e-4 | 34.309 | 1.8170e-6 | 0.001999996366065 | 0.9999968 |
| 0.005 | 8.58199e-4 | 34.328 | 1.1716e-5 | 0.004999941420846 | 0.9999710 |
| 0.010 | 3.41981e-3 | 34.198 | 5.1586e-5 | 0.009999484168650 | 0.9998519 |
| 0.015 | 7.54570e-3 | 33.536 | 1.3094e-4 | 0.014998036140327 | 0.9995941 |
| 0.020 | 1.29049e-2 | 32.262 | 2.6238e-4 | 0.019994753795423 | 0.9991482 |

$\nu$ is strictly increasing on all 20 grid points, with $\Delta\nu/\Delta s\in[0.99915,0.999997]$. The data are consistent with
$\alpha(s)-\alpha_5\approx34.3s^2$ and $m_s\approx0.452s^2$. (By the rotation $\theta\mapsto\theta+\pi/l$, which maps the $s$-branch to the $(-s)$-branch, $E(s,\alpha)/s$ and $m_s$
are even in $s$; this is not needed for the proof.)

**Table 2: Lemma 5.** $\alpha',\alpha''=\alpha_5\pm0.01$; sup over a 256-point grid.

| body | $\varepsilon$ | error$/\varepsilon^2$ | naive increment |
|---|---|---|---|
| $1+\varepsilon(\cos5\theta+\frac12\cos10\theta)$ | 0.00125 / 0.0025 / 0.005 / 0.01 | 43.56 / 43.20 / 42.44 / 40.88 | 8.9e-4 / 1.78e-3 / 3.57e-3 / 7.17e-3 |
| triangle wave (31 harmonics) | same | 18.09 / 18.10 / 17.92 / 17.77 | 5.9e-4 / 1.21e-3 / 2.48e-3 / 5.26e-3 |

The minimiser offset $\max|\theta^*-\varphi|$ is linear in $\varepsilon$ ($0.0099,0.0199,0.0397,0.0790$ for the smooth body), which confirms Claim 5.5.

**Table 3: $E(s,\cdot)$ on a fixed window.** Grid $\alpha_5+\{-0.05,-0.04,\dots,-0.01,-0.001,0,0.001,0.01,\dots,0.04\}$. "Quotients" means difference quotients of $E/s$; Prop. 7 needs $\le-c_0/2=-0.413$.

| $s$ | $\alpha$ range converged | $E$ strictly decreasing | zeros in range | quotients of $E/s$ | $\sup\vert\Delta E/s-\Delta\mu_5\vert/\vert\Delta\alpha\vert$ | defect, pair at $\alpha_5,\alpha_5+0.001$ |
|---|---|---|---|---|---|---|
| 0.0025 | $[-0.05,0.04]$ | yes | 1 | $[-1.80,-1.45]$ | 0.069 ($=1.4\sqrt s$) | 0.0146 |
| 0.005 | $[-0.05,0.04]$ | yes | 1 | $[-1.79,-1.28]$ | 0.239 ($=3.4\sqrt s$) | 0.056 |
| 0.01 | $[-0.05,0.04]$ | yes | 1 | $[-1.76,-0.94]$ | 0.581 ($=5.8\sqrt s$) | 0.186 |
| 0.02 | $[-0.05,0.01]$ | yes | 0 (zero at $+0.0129$) | $[-1.68,-1.16]$ | 0.477 | 0.43 |

At $s=0.02$ the Picard map no longer converges at $\alpha_5+0.02$. Lemma 4's quantity on these scans is
$\mathrm{Lip}\,\rho_{s,\alpha}/s\in[4.9,8.1]$ and $\mathrm{Lip}/\sqrt s\le0.97$. At $s=0.01$, $\alpha_5+0.04$, the slope is $-0.94$: still below $-c_0/2$, though the defect
grows towards the right end of $J_0$. This shows, quantitatively, why $s_0$ must be taken small for a fixed $J$; it does not affect the theorem.

**Table 4: independent check of Theorem B.** I computed $P(s)=|K_s|\,|K_s^\circ|$, with the polar taken about the centroid ($=0$). Any affine map between two
$K_s$ is linear (centroids are 0), and $P$ is invariant under linear maps, so distinct values of $P$ give non-equivalent bodies. This uses neither Lemma 8 nor $N_l$.

| $s$ | 0.001 | 0.005 | 0.010 | 0.015 | 0.020 |
|---|---|---|---|---|---|
| $P(s)$ | 9.8695006153 | 9.8669180648 | 9.8577754102 | 9.8393595365 | 9.8080317230 |
| $(\pi^2-P)/s^2$ | 103.79 | 107.45 | 118.29 | 134.42 | 153.93 |

$P$ is strictly decreasing on the full grid $s=0.001,0.002,\dots,0.020$ (20 points). The leading coefficient matches a hand expansion for $1+s\cos5\theta$:
$|K|\approx\pi+\frac\pi2s^2$, $|K^\circ|\approx\pi-11\pi s^2$, so $\pi^2-P\approx10.5\pi^2s^2=103.6s^2$.

**Range of the $l=5$ branch.**
- The Fourier coefficients of $\varphi_s$ decay geometrically, with oscillating sign, but more slowly as $s$ grows: at $s=0.005$, $|c_{24}|=2\cdot10^{-16}$;
  at $s=0.01$, $|c_{30}|=2.5\cdot10^{-11}$; at $s=0.02$, $|c_{16}|=1.4\cdot10^{-5}$. At $s=0.025$ the Picard iteration diverges.
- So the computed branch reaches $s\approx0.02$. The proof's own smallness conditions give a far smaller $s_0$ for $l=5$: for example, Claim 5.1 needs
  $C_w\Gamma_0\le(\frac\pi2-a_+)/2$ with $C_w\approx23$, i.e. $\Gamma_0\lesssim2\cdot10^{-3}$. That is consistent, since only existence of $s_0>0$ is claimed.

---------------------------------------------------------------------------------------------------------------------------

## 9. Required fixes (all minor and fully specified; none changes a statement)

- **F1 (Claim 5.2(a), differentiation under the integral).** The sentence "On $I_0$, $\partial_\theta\frac12(\rho^2-t^2\sec^2(\varphi-\theta))=t^2\sec^2\tan$ is
  bounded" is false uniformly over $|\theta-\theta_0|\le c'$. At $\varphi=\theta_0+\frac\pi2-c'\in I_0$ and $\theta=\theta_0-c'$ one has $|\varphi-\theta|=\frac\pi2$, where $\sec$ is infinite.
  - Fix: use $|\theta-\theta_0|\le c'/2$. Then $|\varphi-\theta|\le\frac\pi2-\frac{c'}2$ on $I_0$, so the derivative is bounded by
    $(1+\Gamma)^2/(\sin^2\frac{c'}2\tan\frac{c'}2)$.
  - The support inclusion $[\theta-\alpha-w,\theta+\alpha+w]\subset I_0$ still holds, because it held for $|\theta-\theta_0|\le c'$. The rest of the argument is unchanged.
- **F2 (Claim 5.1, "Middle").** The displayed step $(1-\Gamma)\cos(\alpha-w)\ge\cos\alpha+2(1+2\kappa)\Gamma-\Gamma$ needs $\cos\alpha+2(1+2\kappa)\Gamma\le1$. That condition is
  not among the listed smallness conditions, which cover §§5.2–5.5 only.
  - Fix: write $(1-\Gamma)\cos(\alpha-w)\ge(1-\Gamma)(\cos\alpha+2(1+2\kappa)\Gamma)\ge\cos\alpha+(1+4\kappa)\Gamma-2(1+2\kappa)\Gamma^2>\cos\alpha+2\kappa\Gamma$. This is valid for every
    $\Gamma<\frac12$, hence under $\Gamma_0\le\frac14$.
  - Alternatively, add $2(1+2\kappa)\Gamma_0\le1-\cos a_-$ to the list.
- **F3 (notation, §5.3(c)).** The endpoint offsets $a_\pm$ clash with the endpoints of $I=[a_-,a_+]$, which are used in the same section (for example $\sin(a_-/2)$).
  Fix: rename the offsets $b_\pm$.
- **F4 (§5.7 numerics, evidence only).** The reported "Lemma 5 error" is a maximum over 7 directions, which underestimates the sup at larger $\varepsilon$.
  - On a 256-point grid the smooth-body values at $\varepsilon=0.005,0.01$ are $1.061\cdot10^{-3}$ ($42.4\varepsilon^2$) and $4.088\cdot10^{-3}$ ($40.9\varepsilon^2$), not
    $1.03\cdot10^{-3}$ and $3.67\cdot10^{-3}$.
  - The $\varepsilon^2$ scaling stands. Fix: replace the table by full-grid sups (Table 2 above), or footnote the sampling.

Optional clarifications (not errors):
- (i) In Lemma 9(c), say explicitly that it is the factor $s'$ in front of $m_{s'}-m_{s''}$ that makes the Lipschitz constant $C\sqrt{s_0}$ sufficient.
- (ii) The "Remark (robust weak form)" in §8 is robust only with respect to Lemma 9(c). It still needs the continuity of $s\mapsto\varphi_s$, i.e. Prop. 7, hence Lemma 5.
  Reword "Even without the Lipschitz control in Lemma 9(c)" to make this dependence explicit.
- (iii) In §1.3 (G1) the "naive" bound is stated as $O(|\Delta\alpha|)$. The other naive bound, Lemma 2.3 applied at two separate $\alpha$, gives $O(s^{3/2})$ without the factor
  $|\Delta\alpha|$. Neither yields monotonicity, so the diagnosis is unaffected.

---------------------------------------------------------------------------------------------------------------------------

## 10. What was tried in order to break it (and failed)

- **Hidden quantifiers.**
  - $J$ is chosen before $s_0$, and every constant in Lemmas 1, 4, 5 and Prop. 6 is uniform on $[0,s_3]\times J_0$.
  - Lemma 4 holds for every $\alpha\in J_0$, not only at the solution; this is needed in Prop. 6(a), and it is true.
  - Lemma 5 is applied at the fixed point $\rho_{s,\alpha''}$ with both $\alpha',\alpha''\in J_0$; its hypotheses $2s\le\Gamma_0$ and $C_\Lambda\sqrt s\le\Lambda_0$ are imposed through $s_3$.
- **Circularity.**
  - Lemma 4 uses only Claim 2.1, Lemma 3 and convexity of the floating body.
  - Lemma 5 uses only Claim 2.1 and the Lipschitz hypothesis.
  - Prop. 6 uses (1.1), (3.1) and Lemmas 4–5. No step assumes the conclusion.
- **Paper's lemmas outside hypotheses.**
  - None. In particular, Lemma 2.3 is never used for differences in $\alpha$; that is precisely the role of Lemma 5.
  - The paper's $O(\sqrt\Gamma)$ minimiser localisation is not used inside Lemma 5; Claim 5.5 replaces it.
- **Special cases.**
  - Disc: all formulas are exact.
  - Lemma 3 is sharp on the square.
  - $\mu_l'$ closed form checked for $l=5,9,13,101$.
  - Lemma 8 fails for $l=2$, as it must ($\omega=\pi$); the hypothesis $l\ge3$ is stated.
  - Non-central symmetry uses $l$ odd.
- **Numerical attack.**
  - Searched for non-monotonicity of $E(s,\cdot)$ on $\alpha_5+[-0.05,0.04]$ for $s\in\{0.0025,0.005,0.01\}$ and on $\alpha_5+[-0.05,0.01]$ for $s=0.02$: none.
  - Searched for non-monotonicity of $N_5(K_s)$ on $s\in[0.001,0.02]$: none.
  - Searched for growth of the Lemma 5 or Prop. 6(c) defects faster than claimed: none. Both are better than claimed (order $\varepsilon^2$, respectively $s^2$).

---------------------------------------------------------------------------------------------------------------------------

## Appendix: core numerical module (scratch file `/tmp/audit_flot/flot.py`, reproduced for checkability)

```python
import numpy as np
from scipy.optimize import brentq
L = 5
def delta_of(alpha): return alpha - np.sin(alpha) * np.cos(alpha)
def mu(k, alpha):
    k = np.asarray(k, float)
    return np.where(k == 0, np.cos(alpha) - alpha / np.sin(alpha),
                    np.cos(alpha) - np.sin(k * alpha) / (np.where(k == 0, 1, k) * np.sin(alpha)))
class Body:                                   # rho = sum_n a[n] cos(n*l*phi)
    def __init__(self, a, l=L):
        self.a = np.asarray(a, float); self.l = l; M = len(self.a) - 1
        self.k = np.arange(M + 1) * l
        b = np.zeros(2 * M + 1)
        for j in range(M + 1):
            for i in range(M + 1):
                b[abs(j - i)] += self.a[j] * self.a[i] / 2; b[j + i] += self.a[j] * self.a[i] / 2
        self.b = b; self.kb = np.arange(2 * M + 1) * l
    def rho(self, p):  return np.cos(np.multiply.outer(p, self.k)) @ self.a
    def drho(self, p): return -(np.sin(np.multiply.outer(p, self.k)) * self.k) @ self.a
    def R2(self, p):                          # antiderivative of rho^2
        kb = self.kb[1:]; return self.b[0] * p + (np.sin(np.multiply.outer(p, kb)) / kb) @ self.b[1:]
def chord_ends(B, th, t, pp, pm, iters=30):  # Newton for rho(phi)cos(phi-theta)=t near theta +- alpha
    for _ in range(iters):
        for sg in (1, -1):
            ph = pp if sg == 1 else pm
            g = B.rho(ph) * np.cos(ph - th) - t
            dg = B.drho(ph) * np.cos(ph - th) - B.rho(ph) * np.sin(ph - th)
            st = g / dg; ph = ph - st
            if sg == 1: pp = ph
            else: pm = ph
        if np.max(np.abs(st)) < 1e-15: break
    return pp, pm
def level(B, th, delta, alpha, iters=40):    # t(theta,delta): A(theta,t)=delta, dA/dt=-ell
    th = np.asarray(th, float); t = np.full_like(th, np.cos(alpha)); pp, pm = th + alpha, th - alpha
    for _ in range(iters):
        pp, pm = chord_ends(B, th, t, pp, pm)
        rp, rm = B.rho(pp), B.rho(pm); ell = rp * np.sin(pp - th) - rm * np.sin(pm - th)
        A = 0.5 * (B.R2(pp) - B.R2(pm)) - t * ell / 2; dt = (A - delta) / ell; t = t + dt
        if np.max(np.abs(dt)) < 1e-16: break
    pp, pm = chord_ends(B, th, t, pp, pm)
    rp, rm = B.rho(pp), B.rho(pm); ell = rp * np.sin(pp - th) - rm * np.sin(pm - th)
    return dict(t=t, ell=ell, dt_formula=(rp ** 2 - rm ** 2) / (2 * ell))
def cos_coeffs(v, l, nmax):
    F = np.fft.rfft(v) / len(v); c = np.real(F[:nmax + 1]).copy(); c[1:] *= 2; return c
def floating_radial(B, alpha, N=128):        # rho_delta via support function h=t and its envelope
    l = B.l; th = 2 * np.pi * np.arange(N) / (l * N)
    t = level(B, th, delta_of(alpha), alpha)['t']; tc = cos_coeffs(t, l, N // 2 - 1); kk = np.arange(len(tc)) * l
    def tf(x, d=0):
        C = np.multiply.outer(x, kk)
        return [np.cos(C) @ tc, -(np.sin(C) * kk) @ tc, -(np.cos(C) * kk ** 2) @ tc][d]
    phi = th.copy(); x = phi.copy()
    for _ in range(60):                       # solve x + atan(h'/h) = phi
        T0, T1, T2 = tf(x), tf(x, 1), tf(x, 2)
        st = (x + np.arctan(T1 / T0) - phi) / (T0 * (T0 + T2) / (T0 ** 2 + T1 ** 2)); x = x - st
        if np.max(np.abs(st)) < 1e-16: break
    return phi, tf(x) / np.cos(x - phi)
def F_coeffs(B, alpha, N, nmax):
    phi, rd = floating_radial(B, alpha, N); return cos_coeffs(np.cos(alpha) * B.rho(phi) - rd, B.l, nmax)
def solve_fixed_point(s, alpha, M=8, N=128, tol=1e-15, maxit=200, c_init=None):   # the paper's H_{s,alpha}
    c = np.zeros(M + 1) if c_init is None else c_init.copy(); muk = mu(np.arange(M + 1) * L, alpha)
    for it in range(maxit):
        a = c.copy(); a[0] += 1; a[1] = s; Fh = F_coeffs(Body(a), alpha, N, M)
        res = Fh.copy(); res[1] = 0; c = c - res / muk; c[1] = 0
        if np.max(np.abs(res)) < tol: break
    a = c.copy(); a[0] += 1; a[1] = s; Fh = F_coeffs(Body(a), alpha, N, M)
    return c, Fh[1], np.max(np.abs(np.delete(Fh, 1))), it    # coefficients of phi_{s,alpha}, E(s,alpha)
def alpha_l(l=L):
    beta = brentq(lambda b: (l / 2) * np.sin(2 * b / l) - np.cos(b), 0, np.pi / 2, xtol=1e-16)
    return np.pi / 2 - beta / l, beta
```

Drivers (not reproduced):
- $\alpha(s)$: secant iteration in $\alpha$ on $E(s,\alpha)$ returned by `solve_fixed_point`, warm-started.
- $\alpha$-scans: Picard with a divergence guard.
- Polygon-clipping area check, brute-force envelope check, and the volume product via $h(\theta)=\max_\varphi\rho(\varphi)\cos(\varphi-\theta)$ and
  $|K^\circ|=\frac12\int h^{-2}$.
