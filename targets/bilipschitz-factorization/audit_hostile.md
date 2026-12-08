# Hostile audit — N082 = P034-Q2, `constructor_A.md`

Auditor role: hostile referee (protocol `targets/ROLES.md`). Goal: find a fatal error.
Version audited: `constructor_A.md`, md5 `8aac2c0ff06299c61d2ae9a23db10fd4` (computed at the start of the audit, Dec 8, 2026, 19:51 UTC).
Also read: `NOTE.md` (same date), `code_A/`, source TeX `data/src/P034/main.tex` (§3 lines 653–872, §7.1 lines 1579–1598).
Scratch code of this audit: `code_hostile/` (outputs `.txt`). All runs `nice -n 10`, at most 2 threads.

Status of this file: written incrementally; novelty in §9, final verdict table and recommendation in §10.

## 1. Lemma 1.1, Theorem 1, Remark 1.2, Corollary 1.3, Remark 1.4

**Lemma 1.1.** Re-derived line by line.
(a) $\Delta(\varphi u)=u\Delta\varphi+2\nabla\varphi\cdot\nabla u+\varphi\Delta u$ and $\Delta\varphi=-q\varphi$, $\Delta F=-q\varphi u$ give
$\varphi\Delta u+2\nabla\varphi\cdot\nabla u=0$, i.e. $\operatorname{div}(\varphi^2\nabla u)=0$ and $\Delta u=-2\nabla\psi\cdot\nabla u$. For real
$\psi,u$: $\psi_zu_{\bar z}=\frac14(\psi_xu_x+\psi_yu_y)+\frac i4(\psi_xu_y-\psi_yu_x)$, so $\psi_zu_{\bar z}+\psi_{\bar z}u_z=\frac12\nabla\psi\cdot\nabla u$; with
$\Delta u=4g_{\bar z}$ this gives $g_{\bar z}=-\psi_{\bar z}g-\psi_z\bar g$. Correct.
(b) $|f|\le|\psi_{\bar z}|+|\psi_z|=2|\psi_z|=|\nabla\psi|$; $|T_{\mathbb D}f|\le\frac1\pi\|f\|_\infty\sup_z\iint_{\mathbb D}|\zeta-z|^{-1}dA\le2\|f\|_\infty$
(rearrangement: the disc of area $\pi$ centred at $z$ maximizes the integral of the radially decreasing kernel). $G_{\bar z}=e^{-s}(g_{\bar z}-fg)=0$ a.e.
(on $\{g=0\}$, $\nabla g=0$ a.e.; here $g$ is smooth anyway), $G\in W^{1,p}_{loc}$, Weyl. Correct.
(c) Correct up to a cosmetic point: the Green potential is copied from NPS (TeX line 702) **without the factor $\frac1{2\pi}$**
($\Delta_z\log|z-w|=2\pi\delta_w$). With the correct normalization the gradient bound is $2\|q\|\|F_i\|$ instead of $4\pi\|q\|\|F_i\|$.
Only absolute constants change. The inequality $|w|/|1-z\bar w|\le1/|z-w|$ follows from $|1-z\bar w|^2-|z-w|^2=(1-|z|^2)(1-|w|^2)\ge0$. Correct.
**Verdict: VALID** (cosmetic fix: the factor $\frac1{2\pi}$, inherited from the source).

**Theorem 1.** (i) Re-derived: $\tilde w_z=(1+\bar c)u_z$, $\tilde w_{\bar z}=(1-c)\overline{u_z}$ from $\tilde v_{\bar z}=ic\,\overline{u_z}$ and reality of $\tilde v$;
moduli give (a); $c=-1$ is excluded by (a); (c) follows; (b): $\partial_z(c\overline{u_z})=-\frac i4\Delta\tilde v$ in $\mathcal D'$, purely imaginary.
(ii) $\partial_zV=\frac12(\operatorname{div}V+i\operatorname{curl}V)$ (checked), so $\operatorname{curl}(2ic\overline{u_z})=4\operatorname{Re}\partial_z(c\overline{u_z})=0$; Poincaré lemma for
$L^2_{loc}$ curl-free fields on the disc; $\nabla\tilde v=2\tilde v_{\bar z}$; Stoilow (F2) for $\tilde w\in W^{1,2}_{loc}$; Riemann map to normalize
$h(\mathbb D)=\mathbb D$, $h(0)=0$. Uniqueness by (F1). (iii) For $c=\varphi^2$: $v_{\bar z}=\frac12(-\varphi^2u_y+i\varphi^2u_x)=i\varphi^2u_{\bar z}$, so
$\tilde v=v$ is the NPS stream function, and $\kappa=m$, matching NPS's $\mu=m\frac{u_x+iu_y}{u_x-iu_y}$ (TeX line 757) since
$u_x+iu_y=2\overline{u_z}$. I also checked that $c$ is uniquely determined by $\kappa$ (the real-linear map $c\mapsto\kappa(1+\bar c)-(1-c)$ has
determinant $1-|\kappa|^2\ne0$), so the parametrization by $c$ is faithful. Quantifiers: (i) needs $h$ qc (fine: every map in
(Q2-int) is $K$-qc, and every bi-Lipschitz homeomorphism is $L^2$-qc).
*Issue (scope, not an error):* Theorem 1 is a statement **for a fixed positive solution $\varphi$**. The phase
$\overline{u_z}/u_z$ depends on $\varphi$ through $u=F/\varphi$, and (Q2-int) (interpretation (c) of `NOTE.md`) also allows changing $\varphi$.
So "the phase is forced for all admissible $h$" (Remark 1.2; `NOTE.md` §4 S1) must read "for all admissible $h$ with a given
$\varphi$". This is consistent with how the result is used (Cor. 5.1 is proved for every $\varphi$), but the wording in `NOTE.md` S1
should be fixed.
**Verdict: VALID** (wording fix in Remark 1.2 / `NOTE.md` S1: "for fixed $\varphi$").

**Remark 1.2, Corollary 1.3.** $c\equiv1$ admissible iff $\Delta u=0$: correct. Cor. 1.3:
$c\,\overline{u_z}=\varphi^2\overline{u_z}+\overline{AG}$, $\partial_z\overline{AG}=0$; $|1-c|\le\varepsilon'$, $|1+c|\ge2-\varepsilon'$. Correct.
**Verdict: VALID.**

**Remark 1.4.** Correct as an illustration, but note that $\varphi\equiv\varphi_0\ne1$ for $q\equiv0$ violates interpretation (c)
($|\varphi-1|\le C\|q\|=0$); with the NPS $\varphi$ ($\equiv1$ for $q\equiv0$) the NPS map is the identity. The remark shows that the
NPS map depends on the (non-canonical) choice of $\varphi$; it should say that it is outside the regime of (c).
**Verdict: VALID** (add the caveat).

## 2. Lemma 2.1, Proposition 2.2, Corollary 2.3

**Lemma 2.1.** Finite vanishing order from $|u_z|\ge c|z-z_0|^k$ (if all derivatives of $u-u(z_0)$ vanished, all derivatives of
$u_z$ would vanish); the degree-$(d-2)$ part of $\varphi^2\Delta u+\nabla\varphi^2\cdot\nabla u=0$ is $\varphi(z_0)^2\Delta P_d$ (the second term is
$O(|z-z_0|^{d-1})$); harmonic homogeneous $P_d=\operatorname{Re}(a(z-z_0)^d)$; $u_z=\frac{ad}2(z-z_0)^{d-1}+O(|z-z_0|^d)$; compare with $|u_z|\asymp|z-z_0|^k$.
**Verdict: VALID.**

**Proposition 2.2.** Re-derived. Local degree $+1$ and invertible differential give $\det\Lambda=|\alpha|^2-|\beta|^2>0$. The two
expansions $u-u(z_0)=Q(z-z_0)+o(|z-z_0|^{j+1})=P_d(z-z_0)+O(|z-z_0|^{d+1})$ with $Q,P_d$ homogeneous and nonzero force $j+1=d$, $Q=P_d$.
Coefficient of $\zeta^{n-1}\bar\zeta$ in $\operatorname{Re}\big(b(\alpha\zeta+\beta\bar\zeta)^n\big)$ is $\frac12(\gamma_1+\overline{\gamma_{n-1}})$ with
$|\gamma_1|=n|b||\alpha|^{n-1}|\beta|$, $|\gamma_{n-1}|=n|b||\alpha||\beta|^{n-1}$; it must vanish since $\operatorname{Re}(a\zeta^n)$ has no mixed terms; for
$n\ge3$ and $\beta\ne0$ this gives $|\alpha|=|\beta|$, contradiction. For $n=2$ only $\operatorname{Re}(b\alpha\beta)=0$: correct remark.
Note: only differentiability **at the single point** $z_0$ is used, no qc assumption. **Verdict: VALID.**

**Corollary 2.3** (checked carefully, as requested). If $h_{\rm NPS}\in C^1(V)$ with invertible differential, then $h_z\ne0$ on $V$
and $\mu_h=h_{\bar z}/h_z$ is continuous on $V$; on $V\setminus\{z_0\}$ (no other critical points for $V$ small) the continuous function
$m\,e^{-2i\operatorname{Im}s}\,\overline G/G$ equals $\mu_h$ a.e., hence everywhere; but $\overline G/G=e^{-2ik\arg(z-z_0)}\overline{G_1}/G_1$ has no limit at
$z_0$ ($k\ge1$) while $m\to m(z_0)\ne0$ and $e^{-2i\operatorname{Im}s}$ is continuous. The argument is correct, and the conclusion is
stronger than Prop. 2.2 for this particular map (any order $k\ge1$).
What it does and does not give:
- To conclude "(Q2-$C^1$) fails for $h_{\rm NPS}$" one needs, for the given $q$ and $\varphi$, a solution $F$ with a critical point
  of $u=F/\varphi$ at a point $z_0\in\frac12\mathbb D$ where $\varphi\ne1$. This is not stated but is immediate when $q\not\equiv0$ on $\frac12\mathbb D$: then
  $\varphi\not\equiv1$ on $\frac12\mathbb D$ ($\Delta\varphi=-q\varphi$). (If $\varphi\equiv1$ on $\frac12\mathbb D$, which a $q$ vanishing on $\frac12\mathbb D$ does not exclude, then $\mu_{\rm NPS}=0$
  there and $h_{\rm NPS}$ is conformal on $\frac12\mathbb D$.) For $\|q\|<\varepsilon_0$ the Dirichlet problem is uniquely solvable, so the solution space is
  infinite-dimensional and the three linear conditions $F(z_0)=0$, $\nabla F(z_0)=0$ leave nonzero solutions, for which
  $\nabla u(z_0)=(\nabla F-u\nabla\varphi)(z_0)/\varphi(z_0)=0$ and $u\not\equiv$ const. (For $q\equiv\lambda$: $F=\operatorname{Re}\mathcal H_2$ centred at $z_0$.)
- It is **qualitative and elementary**: it only uses that $\mu_{\rm NPS}$ is discontinuous at critical points, which is visible
  from the NPS formula itself. It answers (Q2-$C^1$) negatively **for the NPS map** (for every $q$ with $q\not\equiv0$ on $\frac12\mathbb D$, e.g.
  $q\equiv\lambda\ne0$), not for the
  question as posed ("can $h$ be chosen"). For general admissible $h$, Prop. 2.2 only forces $\mu_h(z_0)=0$ at critical points of
  order $\ge2$; a $C^1$ admissible map is not excluded.
**Verdict: VALID WITH FIXES** (add the one-line existence statement above; state explicitly that the negative answer concerns
the NPS map only).

## 3. Theorem 3, Remark 3.1, Proposition 3.4

**Theorem 3.** Re-derived. (a) $\Theta'=\operatorname{Re}\frac{1-w}{1+w}=\frac{1-|w|^2}{|1+w|^2}>0$, $\operatorname{Arg}(1+w)$ is single-valued and
$2\pi$-periodic since $\operatorname{Re}(1+w)>0$; $h$ maps rays linearly onto rays, so it is a homeomorphism of $\mathbb C$ (its inverse has
the same structure). (b) Locally $h$ is a holomorphic branch of $\Phi^{1/n}$, $\Phi=z^n+b\bar z^n$: $\mu_h=b(\bar z/z)^{n-1}$. (c) $h_z=(z/h)^{n-1}$,
$|h_z|=|1+w|^{-(n-1)/n}\in[(1+|b|)^{-1},(1-|b|)^{-1}]$; $|Dh|\le\frac{1+|b|}{1-|b|}$, $\ell(Dh)\ge\frac{1-|b|}{1+|b|}$; segments meet $0$ at most once.
(d) $f\circ h^{-1}$ is an injective entire function, hence affine. (e) $D(0,1-|b|)\subset h(\mathbb D)\subset D(0,1+|b|)$ (star-shaped image);
$\overline{D(0,\frac{1+|b|}2)}\subset D(0,1-|b|)$ iff $|b|<\frac13$; Schwarz gives $|A|\le\rho_b<1$ on $E$; Koebe on $E$ and on $D(0,\rho_b)$.
Cosmetic: "on $A(E)\subset D(0,\rho_b)$ (convex)": $A(E)$ need not be convex, but the integration can be done in the convex disc
$D(0,\rho_b)$, where $|(A^{-1})'|\le 8/(1-\rho_b^2)$. Fine.
Numerics (`code_hostile/check_models.py`, `out_check_models.txt`): finite-difference $\mu_h$ matches $b(\bar z/z)^k$ for
$k\le100$, $|b|\le0.99$; the image of the unit circle winds once with monotone argument; sampled ratios
$|h(z_1)-h(z_2)|/|z_1-z_2|$ stay in $[1/L,L]$ and approach the endpoints as $k\to\infty$ (e.g. $|b|=0.9$, $k=100$: $[0.0530,18.42]$ vs
$[0.0526,19]$), so the constant $\frac{1+|b|}{1-|b|}$ is **asymptotically sharp** and the uniformity in $k$ is genuine.
**Verdict: VALID.**

**Remark 3.1.** The formulas $\partial_{\bar z}(re^{ip\theta})=\frac{1-p}2e^{i(p+1)\theta}$, $\partial_z(re^{ip\theta})=\frac{1+p}2e^{i(p-1)\theta}$ are correct
(write $re^{ip\theta}=z^{(1+p)/2}\bar z^{(1-p)/2}$); for $j=2$ the only degree-1 candidates differ from $z\log|z|^2$ by $cz$, so no
Lipschitz first-order correction exists. Correct (and standard).

**Proposition 3.4.** Re-derived: rotation rule $\mu_{h'(e^{i\gamma}\cdot)}=e^{-2i\gamma}\mu'(e^{i\gamma}\cdot)$; for $h=z+\eta(y)$:
$h_{\bar z}=\frac i2\eta'$, $h_z=1-\frac i2\eta'$; $\mu_h=\mu'$ for $\frac i2\eta'=\mu'/(1+\mu')$; $\eta$ bounded and $\pi/N$-periodic (each mode
$e^{-2iNjt}$, $j\ge1$, has mean zero); $y\mapsto y+\operatorname{Im}\eta$ strictly increasing; $h_z=1/(1+\mu')$. Numerics: ratios in
$[1/L,L]$ and approaching the endpoints, independently of $N\in\{1,10,10^3\}$.
Minor gap: "the disc version on $\frac12\mathbb D$ follows by the Koebe argument of Theorem 3(e)" needs a smallness condition on $|b|$
that is not stated. Since $\eta(0)=0$ and $|\eta'|\le\frac{2|b|}{1-|b|}$, $|h(z)-z|\le\frac{2|b|}{1-|b|}|z|$, and the argument of 3(e) works
verbatim for $|b|<\frac17$ (then $h(\frac12\mathbb D)$ lies compactly inside a disc contained in $h(\mathbb D)$).
**Verdict: VALID** (add "$|b|<1/7$" to the disc version).

## 4. Theorem 4, Corollary 4.2, Proposition 4.3

**Theorem 4 (residue formula).** Re-derived line by line. $\partial_{\bar w}\Phi=\nu(w)(w-z_0)^{-2}$; Green's formula
$\iint_\Omega\partial_{\bar w}\Phi\,dA=\frac1{2i}\oint_{\partial\Omega}\Phi\,dw$. *Outer circle*: on $|w-c|=R$, $\bar w=\bar c+R^2/(w-c)$, so $\Phi$ agrees
on the circle with a rational $\Phi_R$ whose poles lie in $\{c\}\cup Z(G)\cup\{z_0\}\subset D$ and which is $O(|w|^{-n-2})$ at $\infty$; its
integral is $0$. This is the key (correct) trick and it is what makes the value independent of the disc. *Small circles*: the
contribution at $a\ne z_0$ is $-\pi\overline{(P(a)-P(z_0))}\operatorname{Res}_a+O(\delta^2)$; at $z_0$ the leading term is
$\propto\delta^{-1}e^{-i(2N_0+3)\theta}$, whose integral against $dw=i\delta e^{i\theta}d\theta$ vanishes since $2N_0+2\ne0$. The principal value
exists and equals (4.1), also when $z_0\in Z(G)$. No gap.
Numerics (`code_hostile/check_residue.py`, `out_check_residue.txt`, independent of `code_A/`): direct p.v. quadrature in polar
coordinates centred at $z_0$, with the angular limit of $\nu$ at $z_0$ subtracted (so no cancellation of large terms), over three
**non-concentric** discs $D(0,4)$, $D(0.3+0.2i,2.5)$, $D(-0.5+0.1i,1.8)$: agreement with (4.1) to $\le2\cdot10^{-6}$ for $N=3,5,9$; a disc
not containing all zeros ($D(1,0.9)$, $N=5$) gives a different value ($-0.9708$ vs $-1.2833$), so the test is sensitive.
**Verdict: VALID.**

**Corollary 4.2.** Hermite interpolation is well posed ($\sum_ak_a=n$ conditions, degree $\le n-1$); residue theorem with $O(w^{-3})$
decay; the algebra is right. Numerics: for random simple zeros ($n=5,7,9$), $\partial_z\Psi(z_0)$ (60-digit central differences)
equals (4.1) to all printed digits, $|\partial_{\bar z}\Psi-\nu|\le3\cdot10^{-39}$, and both agree with direct quadrature to $\le3\cdot10^{-6}$.
**Verdict: VALID.**

**Proposition 4.3.** (a) $P(a)=(-1)^Ma^{N+M+1}\frac{N!M!}{(N+M+1)!}$ (Beta integral), $\operatorname{Res}_a=(-1)^{M-1}\frac{(N+M)!}{(M-1)!(N+1)!}a^{-N-M-1}$; product
$-(\bar a/a)^{N+M+1}\frac{M}{(N+1)(N+M+1)}$: correct. Numerically confirmed for $(N,M)\in\{(0,1),(0,3),(1,1),(2,3),(3,2)\}$, including
$z_0$ a zero of order $N\ge1$ (quadrature with the angular limit $e^{-2iN\theta}\bar\gamma/\gamma$ subtracted).
(b) $G_N'(a)=N/(a(a-1))$ at $a^N=1$; $\sum_{m<N}mx^m=N/(x-1)$ for $x^N=1\ne x$; $\sum_{k=1}^{N-1}\omega^{-kl}=N[N\mid l]-1$; the only surviving
terms are $m=N-j$; $B\nu_N(1)=-\frac1N\sum_{j<N}\frac{N-j}j=1-H_N$, $B\nu_N(0)=\frac1N-\frac1{N-1}$. **Recomputed numerically** (as requested):
(4.1) at 60 digits for $N\in\{2,3,4,5,8,9,16,24,32,48,64\}$ gives $|B\nu_N(1)-(1-H_N)|\le1.3\cdot10^{-60}$ and
$|B\nu_N(0)-(\frac1N-\frac1{N-1})|\le2.4\cdot10^{-61}$ (e.g. $N=64$: $-3.74389090370577$); direct quadrature (above) agrees for $N=3,5,9$.
The consequence "$|B\nu(z_0)|=H_{n+1}-1$ in degree $n$" is right ($G_{n+1}$ has degree $n$ and $G_{n+1}(1)=n+1\ne0$).
**Verdict: VALID.**
Side remark on Remark 4.4 / ledger A12 (heuristic, not a claimed result): the stated distortion exponent "$N^{2\beta/(1-\beta)}$" is
**not** what the numerics show. The resonant radial mode is present only on a half-disc, which halves the first-order term
($1-H_N\approx-\log N$, against $-2\log N$ for the full radial mode), and the nonlinear computation of §6 gives
$|\partial_zH^b(1)/\partial_zH^b(0)|\approx N^{0.57\text{–}0.61}$ at $|b|=0.6$ (heuristic: $N^{3}$). A12 should read "$\approx N^{\beta+O(\beta^2)}$".

## 5. Cited facts F1–F8 (exact hypotheses)

- **F1 (MRMT), F2 (Stoilow), F3 (chain rule, $J_h>0$ a.e.), F5 (Weyl).** Correctly stated and correctly used. F2 is used in Theorem 5
  in the form "a homeomorphic $W^{1,2}_{loc}$ solution composed with the inverse of a qc solution of the same equation is conformal",
  which is the standard form of Stoilow's theorem ([AIM] Thm 5.5.1 is stated with the principal solution; same proof).
- **F4.** $\iint_{\mathbb D}|\zeta-z|^{-1}dA\le\iint_{D(z,1)}|\zeta-z|^{-1}dA=2\pi$ (rearrangement), so $|T_{\mathbb D}f|\le2\|f\|_\infty$. Correct.
- **F6.** Correct and classical. Corollary 5.1 needs the *local* version (maps defined on $D(0,R_i)$, $R_i\to\infty$, uniform $k$ only on
  compacts). It follows from the global one: on $D(0,R)$ write $H_{\delta_i}=W_i\circ\Phi_i$ with $\Phi_i$ the principal solution of
  $\mu_{H_{\delta_i}}\chi_{D(0,R)}$; $\Phi_i\to\Phi$ locally uniformly (dominated convergence in the Neumann series), $W_i$ conformal and
  $W_i\to H\circ\Phi^{-1}$ locally uniformly, a holomorphic injective limit; so $\mu_H=\mu_\Phi$ on $D(0,R)$. I did not verify the theorem
  numbers quoted (Lehto–Virtanen V.5.3, [AIM] 5.5.7); the facts are true.
- **F7.** Two issues, neither fatal.
  (i) *Imprecise:* "holomorphic into $L^p$ on $\{|b|<1\}$" is false for a **fixed** $p>2$ (the Neumann series converges only for
  $|b|<1/\|B\|_{L^p}$ and $\|B\|_{L^p}>1$). Correct version: holomorphic into $L^2$ on $\{|b|<1\}$ (since $\|B\|_{L^2}=1$ and $\nu'\in L^2$),
  and into $L^{p(r)}$ on $\{|b|<r\}$. The $L^2$ version is all that the averaging argument needs.
  (ii) *Sketched step* (the one flagged "short sketch"): uniform-in-$b$ interior $C^2$ bounds and $\partial_zH^b\ne0$. True, but
  "Schauder theory + normality" hides a localization that must be written out, because $\nu'=\nu_N\chi_{D(0,4)}$ is discontinuous
  elsewhere (at $Z(G_N)$ and on $\partial D(0,4)$) and global Schauder estimates do not apply. **Fix** (complete): take $U=D(z_*,\rho)$, $z_*\in\{0,1\}$,
  $\rho=\sin(\pi/N)$ (so $\nu_N$ is real-analytic on $U$), $\chi\in C^\infty_c(U)$, $\chi=1$ on $\frac12U$, and let $H_1$ be the principal solution
  of $\mu_1=b\chi\nu_N$. (a) Since $\mu_1\in C^\infty_c$ with $\|\mu_1\|_{C^m}\le C_m$ for $|b|\le r$ and $B$ commutes with derivatives, the
  $W^{m,p}$ bootstrap of $\sigma_1=(I-\mu_1B)^{-1}\mu_1$ ($p=p(r)$) gives $\|H_1-z\|_{C^m(D(0,5))}\le C(m,r,N)$; and $\partial_zH_1=e^{\omega}$ with
  $\omega_{\bar z}-\mu_1\omega_z=\partial_z\mu_1$, $\omega\in W^{1,p}$, so $\partial_zH_1\ne0$. (b) $\Phi:=H^b\circ H_1^{-1}$ is a principal qc map
  ($\Phi(z)=z+O(1/z)$, dilatation supported in a fixed compact set, $\|\mu_\Phi\|_\infty\le\frac{2r}{1+r^2}$), conformal on $H_1(\frac12U)$; such maps
  form a normal family, so Cauchy estimates bound $\Phi',\Phi'',\Phi'''$ on $H_1(\frac14U)$ uniformly, and $\Phi'\ne0$ there.
  (c) $\partial_zH^b=\Phi'(H_1)\,\partial_zH_1$ is then $C^2$ on $\frac14U$ with bounds uniform in $|b|\le r$ and does not vanish. The rest of
  F7 is correct: means over $D(z,\epsilon)$ are continuous linear functionals on $L^2$, hence holomorphic in $b$; they converge to
  $\partial_zH^b(z)$ uniformly on $|b|\le r$ (error $\le C_r\epsilon$); by Weierstrass the limit is holomorphic and its derivative at $0$ is
  $\lim_\epsilon(\text{mean of }B\nu')=B\nu'(z)$ ($B\nu'$ is continuous near $z$).
  **Numerical test of F7** (`code_hostile/fft_holo.py`, `out_fft_holo_N16_b0.3.txt`, `out_fft_holo_N32_b0.6.txt`): $f(b)=\log\frac{\partial_zH^b(1)}{\partial_zH^b(0)}$
  computed by an independent FFT Beltrami solver at $b=\beta e^{2\pi ij/8}$. Fourier coefficients in $\gamma$: $c_m$, $m\le0$, are
  $\le4\cdot10^{-5}$ ($N=16$, $\beta=0.3$) and $\le4\cdot10^{-3}$ ($N=32$, $\beta=0.6$, resolution-limited), i.e. $f$ is holomorphic in $b$ to solver
  accuracy; $c_1/\beta=-2.37670$ vs $f'(0)=1-H_{16}+\frac1{240}=-2.37656$, and $c_1/\beta=-3.0537$ vs $-3.0575$.
  **Verdict: VALID WITH FIXES** (replace (i) by the $L^2$ statement; insert the localization (a)–(c)).
- **F8.** Correct, and more elementary than stated. Gehring–Osgood (J. Analyse Math. 36 (1979), Thm 3): for $K$-qc $H$,
  $k_{\Omega}(H(0),H(1))\le c(K)\max(k,k^{1/K})$ with $k=k_{D(0,4)}(0,1)=\log\frac43$, $\Omega=H(D(0,4))$, $k$ = quasihyperbolic distance. For $g$ univalent
  on $\Omega$, Bieberbach's $|a_2|\le2$ on $D(w,d(w,\partial\Omega))$ gives $|g''/g'|(w)\le4/d(w,\partial\Omega)$, so $\log|g'|$ is $4$-Lipschitz for $k_\Omega$:
  $C_K=4c(K)\max(k,k^{1/K})$. ($\Omega$ is bounded, so $\Omega\ne\mathbb C$; "conformal" must mean univalent, which is the case in Theorem 5.)
  **Verdict: VALID.**

## 6. Theorem 5

Line by line:
1. $h_\gamma$ (homeomorphic $W^{1,2}_{loc}$ solution, $\|\mu\|_\infty=\beta<1$) is $K$-qc; $g=h_\gamma\circ(H^b)^{-1}$ is conformal on $H^b(D(0,4))$ (F2). ✓
2. $0,1\notin Z(G_N)$; $H^b$ is $C^\infty$ near $0,1$ (F7 as fixed), so $h_\gamma=g\circ H^b$ is differentiable there and $\partial_zh_\gamma=g'(H^b)\partial_zH^b$. ✓
3. $|\partial_{\bar z}h_\gamma|=\beta|\partial_zh_\gamma|$ at $0,1$, so $|Dh_\gamma|=(1+\beta)|\partial_zh_\gamma|\le L$, $\ell(Dh_\gamma)=(1-\beta)|\partial_zh_\gamma|\ge1/L$. ✓ (In fact
   $|\log|\partial_zh_\gamma||\le\log L$, so $M=2\log L+C_K$ would do; the stated $M$ is larger, hence also fine.)
4. With F8 applied to $H=H^b|_{D(0,4)}$ ($K$-qc, $K=\frac{1+\beta}{1-\beta}$): $|\operatorname{Re}f(b)|\le M$ for **every** $|b|=\beta$; this uses the hypothesis
   "for every $\gamma$" correctly, with constants independent of $\gamma$. ✓
5. $f$ holomorphic on $\{|b|<1\}$, $f(0)=0$, single-valued branch (F7: $\partial_zH^b(z)\ne0$, simply connected parameter disc). ✓
6. Maximum principle for $\operatorname{Re}f$; $\tan\frac{\pi w}{4M'}$ maps the strip $\{|\operatorname{Re}w|<M'\}$ conformally onto $\mathbb D$ ($\tan\zeta=-i\frac{e^{2i\zeta}-1}{e^{2i\zeta}+1}$, and
   $e^{2i\zeta}$ maps $\{|\operatorname{Re}\zeta|<\pi/4\}$ onto the right half-plane, which the Cayley map sends onto $\mathbb D$); derivative $\frac\pi{4M'}$ at $0$; Schwarz:
   $|f'(0)|\le\frac{4M'}{\pi\beta}$ for all $M'>M$. ✓
7. $f'(0)=B_{D(0,4)}\nu_N(1)-B_{D(0,4)}\nu_N(0)$ (F7; $\partial_zH^0\equiv1$) $=1-H_N+\frac1{N(N-1)}$ (Theorem 4, Prop 4.3(b); $D(0,4)\supset Z(G_N)\cup\{0,1\}$),
   so $|f'(0)|=H_N-1-\frac1{N(N-1)}\ge H_N-2$ for $N\ge3$ (and $N=2$ is excluded by the hypothesis $H_N-2>0$). ✓
8. "In particular" (Lemma T false): for given $b_0,L$ take $\beta=b_0$ and $N,\gamma$ from the theorem; a global $L$-bi-Lipschitz solution
   restricts to a forbidden one. ✓
Sign conventions: the FFT solver uses the multiplier $\bar\xi/\xi$ independently of `code_A/`, and its first-order coefficient matches
$1-H_N+\frac1{N(N-1)}$ to 4 digits (above), so the signs and the normalization of $B$ in Theorem 4 agree with $\partial_zH^b=1+bB\nu'+O(b^2)$.
Nonlinear sanity check (`code_hostile/fft_beltrami.py`, $\mu=b\,\nu_N\,\chi$ with a smooth cutoff $\chi$ ($=1$ on $D(0,3)$, $=0$ off $D(0,4)$),
$[-8,8]^2$ periodic box, grid step $1/128$; box $[-12,12]^2$ and step $1/256$ change $D$ by $\le4\cdot10^{-4}$ resp. $\le2.4\cdot10^{-3}$):
$D=\log|\partial_zH^b(1)/\partial_zH^b(0)|$:

| $b$ | $N=4$ | $N=8$ | $N=16$ | $N=32$ | $N=64$ | first order $\operatorname{Re}(bf'(0))$, $N=4/8/16/32/64$ |
|---|---|---|---|---|---|---|
| $-0.6$ | $+0.610$ | $+1.134$ | $+1.579$ | $+1.998$ | $+2.418$ | $0.60/1.02/1.43/1.83/2.25$ |
| $+0.6$ | $-0.433$ | $-0.851$ | $-1.286$ | $-1.688$ | $-2.086$ | $-0.60/-1.02/-1.43/-1.83/-2.25$ |
| $+0.3$ | $-0.272$ | $-0.477$ | $-0.675$ | $-0.880$ | — | $-0.30/-0.51/-0.71/-0.92$ |
| $-0.3$ | $+0.313$ | $+0.544$ | $+0.753$ | $+0.959$ | — | $0.30/0.51/0.71/0.92$ |
| $+0.3i$ | $-0.019$ | $-0.031$ | $-0.041$ | $-0.042$ | — | $0$ |

($N=64$ with grid step $1/256$.) $D$ grows by $\approx|b|\log2$ per doubling of $N$, without saturation up to $N=64$; for imaginary $b$ the
real part of $f$ vanishes at first order, as predicted, and the extremal directions are $b$ real, as in the proof (some $\gamma$ must fail,
and here $\gamma\in\{0,\pi\}$ do). The obstruction is real at the nonlinear level,
not an artefact of linearization. (Theorem 5 does not need this; it is a consistency check.)
**Verdict: VALID** (conditional only on the F7 fix of §5, which is complete).

## 7. Corollary 5.1

Line by line:
1. Helmholtz polynomials: with $\zeta=z-z^*$, $t=|\zeta|^2$, $\Delta(\zeta^jE(t))=4\zeta^j((j+1)E'+tE'')$ and
   $4(k+1)(j+k+1)e_{k+1}=-\lambda e_k$ give $(\Delta+\lambda)\mathcal H_j=0$; coefficients $\frac{j!}{k!(j+k)!}(-\lambda/4)^k$ satisfy the recursion. ✓
2. $\varphi\not\equiv1$ on $\frac12\mathbb D$ (else $0=\Delta\varphi=-\lambda\ne0$ there); $\beta=|m(z^*)|\in(0,1)$; $\alpha$ with $\operatorname{sgn}(m(z^*))e^{-2i\alpha}=e^{i\gamma}$. ✓
3. Blow-up: $F_\delta(z^*+\delta\zeta)=\operatorname{Re}\sum_jp_j\zeta^jE_j(\delta^2|\zeta|^2)\to\operatorname{Re}P$ in $C^\infty_{loc}$; $\partial_\zeta U_\delta\to P'/(2\varphi(z^*))=e^{i\alpha}G_N/(2\varphi(z^*))$
   (the term $-F_\delta\,\delta\varphi_z/\varphi^2$ is $O(\delta)$); the factor $\delta$ cancels in the phase; limit coefficient
   $m(z^*)e^{-2i\alpha}\overline{G_N}/G_N=\beta e^{i\gamma}\nu_N$ off $Z(G_N)$. ✓
4. $H_\delta$ $L$-bi-Lipschitz on growing discs, $H_\delta(0)=0$; Arzelà–Ascoli; the limit is $L$-bi-Lipschitz on $\mathbb C$, hence a homeomorphism
   onto $\mathbb C$ (image open by invariance of domain and closed by the lower bound). ✓ F6 (local version, §5). ✓
5. Logic: "every NPS map is $L$-bi-Lipschitz" ⇒ for every $\gamma$ a forbidden solution exists ⇒ contradiction; so some $F_\delta$ (for some $\gamma$,
   some small $\delta$) has a non-$L$-bi-Lipschitz NPS map. ✓
**Issue (statement too broad, minor).** "Let $\varphi>0$ be *any* positive solution" is not right as stated: positive solutions on the open disc
can have $\inf_{\mathbb D}\varphi=0$ or $\sup_{\mathbb D}\varphi=\infty$ (Martin-kernel type solutions, e.g. the Poisson kernel for $\lambda=0$ and its perturbations),
and then $\|m\|_{L^\infty(\mathbb D)}=1$, the Beltrami equation is degenerate and "the NPS map" is not defined by F1; the proof also writes
$\max_{\overline{\mathbb D}}|m|$, which presupposes continuity up to the boundary. **Fix:** "let $\varphi$ be a positive solution with
$0<\inf_{\mathbb D}\varphi\le\sup_{\mathbb D}\varphi<\infty$ (e.g. NPS Lemma 3.3, where $|\varphi-1|\le C\|q\|$)", and replace $\max_{\overline{\mathbb D}}|m|$ by $\sup_{\mathbb D}|m|<1$.
(The blow-up itself only needs $|m|\le k<1$ near $z^*$, which always holds; the global bound is needed only for the NPS map to exist.)
**Verdict: VALID WITH FIXES.** Scope, to be stated with the result: it refutes (Q2-NPS) (NPS's $\varphi$ and NPS's $h$) for every fixed small
$\lambda\ne0$; it says nothing about (Q2-int)/(Q2-glob), where $\varphi$ and $h$ may be chosen depending on $F$ (constructor §7 says so correctly).

## 8. Context claims in `NOTE.md` and constructor §7

**"(Q2-int) would remove the $\sqrt{\log\log\lambda}$ loss" (NOTE §2): CORRECT.** Checked against the TeX. With $F(0)=0$ and an
admissible $(\varphi,U,h)$ as in (Q2-int): (1) $\operatorname{Area}(\{F>0\}\cap\frac12\mathbb D)\ge L^{-2}\operatorname{Area}(\{U>0\}\cap h(\frac12\mathbb D))$. Here $S=\{F>0\}\cap\frac12\mathbb D$ has
$h(S)=\{U>0\}\cap h(\frac12\mathbb D)$ ($\varphi>0$), and $\operatorname{Area}h(S)=\int_SJ_h\le L^2\operatorname{Area}S$ because $h$ is $L$-Lipschitz on $\frac12\mathbb D$. (2) Mori (NPS (3.7)) gives $h(\frac12\mathbb D)\supset\rho\mathbb D$, $\rho=2^{-K}/16$. (3) NPS Theorem 2.2 applies to $U(\rho\,\cdot)$
(harmonic on a neighbourhood of $\overline{\mathbb D}$, $U(0)=F(0)/\varphi(0)=0$): $\operatorname{Area}(\{U>0\}\cap\rho\mathbb D)\ge\rho^2c_0/\log\beta^*(\mathbb D,U(\rho\cdot))$.
(4) Doubling comparison as in the proof of Lemma 3.9: $\max_{\rho\mathbb D}|U|\le\frac{\max\varphi}{\min\varphi}\max_{\mathbb D}|F|$ and $h^{-1}(\frac\rho2\mathbb D)\supset r_2\mathbb D$, $r_2=r_2(K)$
(Mori), so $\beta(\mathbb D,U(\rho\cdot))\le C+\ell\beta(F)$, $\ell=\lceil\log_2(1/r_2)\rceil$, and $\log\beta^*(U(\rho\cdot))\le\log\beta^*(F)+C$. Hence Theorem 3.2 holds as
$\ge c/\log\beta^*(F)$, without the rescaling step. (5) NPS §5 (TeX lines 1231–1265) uses Theorem 3.2 only on good discs, with
$\log\beta^*(F)\lesssim\log\lambda$ (Donnelly–Fefferman, NPS `thmweak`, §4), so the good-disc lemma (`lemmagood`) and Theorem 1.4 follow with
$a/\log\lambda$, which is sharp by NPS Theorem 1.5. Only $K\le K_0$ and $c\le\varphi\le C$ are used, so (Q2-weak) also suffices, and the strong form $L\to1$ is not
needed. This agrees with NPS's own diagnosis (intro: "the double logarithm term is the price we pay for … quasiconformal
homeomorphism, which in general is only Hölder") and with the Logunov–Malinnikova review ("The extra factor of log log λ is the
price payed for using quasiconformal mappings").

**Sharpening (observation of this audit; matters for the program).** The chain uses only the *upper* bound
$J_h\le L^2$ on $\frac12\mathbb D$ in step (1); steps (2) and (4) use only that $h$ is $K$-qc. NPS's loss comes from exactly this direction: Astala's
$\operatorname{Area}h(E)\le c_3\operatorname{Area}(E)^{1/K}$ with $E=\{F>0\}$. So the application needs only the following:
> (Q2-Lip) $h$ is $K_0$-qc, $c\le\varphi\le C$, and $\sup_{\frac12\mathbb D}|Dh|\le L$ (one-sided; for qc $h$ this is equivalent to $J_h\le C'$).

This is implied by (Q2-int) and a priori weaker. **Corollary 5.1 as proved does not refute (Q2-Lip) for $h_{\rm NPS}$.**
- Theorem 5 needs two-sided bounds at the two points $0$ and $1$ to bound $|\operatorname{Re}f|\le M$.
- Under a one-sided bound the blow-ups $H_\delta$ may degenerate, if $h_\delta$ contracts near $z^*$ at scale $\delta$.
- A one-sided version of the argument works if one also knows that the local scale factor $\lambda_\delta=\delta^{-1}\max_{|z-z^*|\le\delta}|h_\delta(z)-h_\delta(z^*)|$
  is bounded below. Renormalize $\tilde H_\delta=H_\delta/\lambda_\delta$ and apply Borel–Carathéodory/Harnack to $\log\partial_zH^b(1)$ alone: if
  $\operatorname{Re}\le M$ on $|b|=\beta$, then $|f_1'(0)|\le2M/\beta$, while $|f_1'(0)|=|B\nu_N(1)|=H_N-1$.
- Heuristically $\lambda_\delta\gtrsim1$. At scales $\delta\ll|z-z^*|\ll1$ one has $u_z\approx c\,(z-z^*)^{N-1}$, whose exact model (Theorem 3) is uniformly
  bi-Lipschitz, and the corrections are Dini-summable over scales (relative size $O(\delta/r)$, $O(\|q\|r^\alpha)$). This suggests that $h_{\rm NPS}$ also fails
  (Q2-Lip). But this needs a Teichmüller–Wittich–Belinskii-type multi-scale estimate around the Theorem 3 model, and it is **not proved**.

Consequences:
- NOTE §5 ("Any proof of (Q2-int) through $h_{\rm NPS}$ … false") is correct for (Q2-int), but the application-level route "$h_{\rm NPS}$ has
  bounded Jacobian on $\frac12\mathbb D$" remains **open**. Record it in the ledger as [open].
- The smallest missing lemma is the lower bound on $\lambda_\delta$ described above.
  - Given that lemma, the one-sided argument closes. Koebe on $H^b(D(0,1))\Subset H^b(D(0,4))$ and the normalization
    $\max_{|\zeta|\le1}|\tilde H|=1$ give $|g'(H^b(0))|\ge c_K$, and F8 then gives $|g'(H^b(1))|\ge c_K'$. So $\operatorname{Re}\log\partial_zH^b(1)\le M_1:=\log\frac L{c_0}+C_K''$ for every $\gamma$
    ($c_0$ the lower bound on $\lambda_\delta$), and Harnack yields $H_N-1\le2M_1/\beta$, a contradiction for large $N$.
  - The lemma itself looks provable with standard tools (not checked in detail). Let $h_0$ be the Theorem 3 model at $z^*$ with
    $b=m(z^*)\cdot$(phase of $p_N$). The coefficient of $\tilde h=h_\delta\circ h_0^{-1}$ has size $O(\lambda r+\lambda r^2+\delta/r)$ at $|w-h_0(z^*)|\asymp r$, uniformly in $N$: the
    lower-order terms give $\sum_{k\ge1}(\delta/r)^k$, and $E_j'$, $\varphi_z$ give $O(\lambda r)$. This is Dini-summable over the dyadic scales
    $C\delta<r<r_0$, so modulus estimates of Reich–Walczak/Teichmüller–Wittich–Belinskii type on round annuli in the $w$-plane bound
    the change of scale factor. The top scale is handled by Mori.

**Other NOTE items.**
- §3, "Lemma 3.3: $1-c_1\|q\|\le\varphi\le1$": correct; NPS normalize $\varphi=\psi/\|\psi\|$ (TeX line 719).
- §4 S1 and C1: add "for fixed $\varphi$" (the phase $\overline{u_z}/u_z$ depends on $\varphi$ through $u=F/\varphi$; see §1 of this audit).
- §4 S5 and C12, "any positive $\varphi$": add the boundedness condition of §7 (it is implicit in interpretation (c), but C12 as written
  is broader).
- §5, "$C^1$ for $h_{\rm NPS}$: false at critical points of order $\ge2$": understated, not wrong. Cor 2.3 covers every order $k\ge1$
  for $h_{\rm NPS}$; the order-$\ge2$ restriction concerns arbitrary admissible maps (Prop 2.2).
- §6 C9/C12 "modulo cited F6–F8": after this audit, F6 and F8 are fine, and F7 needs the written localization of §5.

**Constructor §7.**
- "**Blow-ups cannot disprove (Q2-int)** [proved, elementary]". The proved content is correct: with $A\equiv(1-\varphi(z^*)^2)e^{s(z^*)}$ one has
  $c(z^*)=1$ and $|c-1|\le C\|q\||z-z^*|^\alpha$ ($|\varphi^2(z)-\varphi^2(z^*)|\le C\|q\||z-z^*|$; the other term is $O(\|q\|^2|z-z^*|^\alpha)$), and $c$ is admissible
  by Cor 1.3. The title is a meta-statement that is not a theorem: it only shows that this particular single-point obstruction can
  be removed by a choice of amplitude. Re-tag as [remark].
- The "weighted reformulation" (C13) is correct: $\operatorname{div}(\frac12\nabla u)=\frac12\Delta u=-\nabla\log\varphi\cdot\nabla u$, with the sign conventions of §0.
- The descriptions of Route B and of the smallest open test case are heuristics and are tagged as such. Fine.

## 9. Novelty

**Searches done** (Dec 8, 2026).
1. *OpenAlex*, works citing NPS (`W2019921075`): 54 records, titles and abstracts screened. Full TeX sources of the 16 citing works
   available on arXiv were grepped for Lipschitz / $C^1$ / smooth / quasiconformal / Beltrami / Stoilow:
   - Mangoubi: math/0511329, math/0703663, 0806.3327.
   - Roy-Fortin: 1408.7101, 1510.02376.
   - Logunov–Malinnikova: 1605.02595, 1903.10619, and the review 1908.01639.
   - Logunov–Malinnikova–Nadirashvili–Nazarov: 2007.07034.
   - Chanillo–Logunov–Malinnikova–Mangoubi: 2008.00677.
   - Georgiev: 1607.03816. Georgiev–Mukherjee: 1602.07110, 1608.05344.
   - Muirhead–Wigman: 2604.22567.
   - Z. Wang: 2609.11444.
   - An unrefereed 2026 preprint: arXiv:2611.37608.

   **None** states, proves or conjectures that the NPS map is or is not bi-Lipschitz or $C^1$, and none addresses NPS §7.1. Closest
   statements:
   - The review 1908.01639: "price payed for using quasiconformal mappings"; "We do not know the change of variables g explicitly".
   - Roy-Fortin 1408.7101 credits a remark that a $K$-qc map may send a circle to a non-rectifiable curve. This is about general qc
     maps, not the NPS map.
   - Mangoubi's papers use the same qc transfer, with the same kind of loss.
   - Wang 2609.11444 treats NPS §7.4, not §7.1. The 2026 preprint cites NPS only for lemniscate areas.
2. *arXiv API* (`export.arxiv.org`). Control queries return hits (e.g. quasiconformal AND Lipschitz: 84), so the zero counts below
   are genuine.
   - Zero hits:
     - bi-Lipschitz + quasiconformal + eigenfunctions; bi-Lipschitz + Schrödinger + quasiconformal; Lipschitz + quasiconformal +
       Schrödinger; Lipschitz + quasiconformal + eigenfunctions; abs:quasiconformal + abs:"Schrödinger equation";
       abs:quasiconformal + abs:"Laplace eigenfunctions".
     - Teichmüller + bi-Lipschitz + "quadratic differential"; abs:"Teichmüller map" + Lipschitz; abs:Teichmüller + abs:bi-Lipschitz;
       Lipschitz + Teichmüller + polynomial.
     - "Beurling transform" + unimodular; "Beurling transform" + polynomial + residue; abs:Beurling transform + unimodular;
       abs:Beurling transform + Teichmüller.
     - Stoilow + bi-Lipschitz; Stoilow + Lipschitz; "divergence form" + quasiconformal + "critical points"; Beltrami + "second type"
       + regularity.
     - abs:"positive set" + abs:"Laplace eigenfunction".
   - Hits, none relevant:
     - ti:quasiconformal + abs:bi-Lipschitz (17); abs:Beltrami + bi-Lipschitz + coefficient (2); abs:Nadirashvili + quasiconformal
       (2); abs:quasiconformal + nodal (4).
     - abs:"positivity set" + abs:eigenfunction (1); abs:"sign and area" (8, unrelated); abs:nodal + abs:"log log" (2). Of these,
       Charron 2608.01345 is on the inner radius in $d\ge3$.
     - "conformality at a point" (30, including Shishikura 1802.09137).
3. *Web search* (7 queries):
   - the NPS bi-Lipschitz factorization question and removal of $\sqrt{\log\log\lambda}$;
   - the local form of Teichmüller maps at zeros;
   - the Beurling transform of $\overline{P'}/P'$;
   - Teichmüller maps of polynomial quadratic differentials and bi-Lipschitz bounds;
   - Alessandrini–Magnanini / Alessandrini–Nesi on the regularity of the Stoilow factor of $\sigma$-harmonic functions (two queries);
   - Shishikura's criterion.

   *Warning (hallucination risk, cf. NOTE §0):* two search-engine auto-summaries made claims that the quoted sources do not support:
   - "Teichmüller maps of polynomial differentials fail to be bi-Lipschitz near zeros" contradicts Theorem 3 and is not in the cited
     pages.
   - "the Stoilow factor $\chi$ is $C^{1,\alpha}$ for Lipschitz $\sigma$": Alessandrini–Nesi (Ann. Mat. Pura Appl. 2021) prove $\chi\in C^{1,\alpha}$ only on
     $\overline B\setminus B_\rho$, where $\nabla u\ne0$. That is consistent with Cor 2.3.

**Verdicts.**
- Lemma 1.1: **KNOWN**. This is the Bers–Vekua similarity principle (Vekua, *Generalized analytic functions*; Bers–Nirenberg 1954).
- Theorem 1, Cor 1.3:
  - KNOWN ingredients: the stream-function representation $f=u+i\tilde u$, $f_{\bar z}=\frac{1-\sigma}{1+\sigma}\frac{\overline{f_z}}{f_z}f_z$, is classical
    (Bers–Nirenberg; Alessandrini–Magnanini, SIAM J. Math. Anal. 25 (1994); Alessandrini–Nesi 2021).
  - The parametrization of **all** admissible factorizations by $c$ with $\operatorname{Re}\partial_z(c\overline{u_z})=0$ is **NEW AS FAR AS WE CAN TELL**
    (elementary).
- Lemma 2.1: **KNOWN** (Hartman–Wintner; Bers; Alessandrini–Magnanini 1994: isolated critical points of finite order).
- Prop 2.2, Cor 2.3: **NEW AS FAR AS WE CAN TELL** for the NPS map, but elementary.
  - The mechanism is standard for Teichmüller maps: "As μ cannot be smooth at such points, the extremal Teichmüller mapping cannot be
    a diffeomorphism" (Martin–Yao, arXiv:2607.04051, Introduction).
  - Credit: "an elementary observation, analogous to the Teichmüller case".
- Theorem 3: **KNOWN in substance**. $\mu=b(\bar z/z)^k=b\,\bar\phi/|\phi|$ with $\phi=z^{2k}dz^2$; $h$ is the affine stretch $\zeta\mapsto\zeta+b\bar\zeta$ in the
  natural parameter $\zeta=z^{k+1}/(k+1)$, i.e. the local model of a Teichmüller map at a zero (Strebel, *Quadratic differentials*;
  Encyclopaedia of Mathematics, "Teichmüller mapping"; standard lecture notes).
  - The sharp Euclidean bi-Lipschitz constant $\frac{1+|b|}{1-|b|}$, uniform in $k$, is not found stated. It is elementary; credit it as a remark.
- Remark 3.1: standard.
- Prop 3.4: **KNOWN in substance**. Coefficients depending on one variable (laminates, shear maps $z+\eta(y)$) have explicit solutions;
  this is textbook material.
- Theorem 4, Cor 4.2:
  - The technique is standard: Green's formula plus $\bar w=\bar c+R^2/(w-c)$ on circles. Cf. the computations of Cauchy and Beurling
    transforms on discs in Kalaj–Melentijević–Zhu, arXiv:2008.03068.
  - The residue formula for $B(\overline G/G)$, $G$ a polynomial, and its Hermite form are **NEW AS FAR AS WE CAN TELL**.
- Prop 4.3: **NEW AS FAR AS WE CAN TELL**: the closed forms, $B\nu_N(1)=1-H_N$, and hence unboundedness of $B(\overline G/G)$ over polynomials.
  - Unboundedness of $B$ on $L^\infty$ in general is classical (radial-type modes give $\log$ growth). The point here is that it occurs
    inside the class of Teichmüller phases $\overline G/G$.
- F7, F8: **KNOWN** (Ahlfors–Bers 1960; Gehring–Osgood 1979; Koebe/Bieberbach), with the F7 localization of §5 written out.
- Theorem 5 (constant-amplitude Teichmüller-phase maps are not uniformly bi-Lipschitz over polynomials; "Lemma T" false): **NEW AS
  FAR AS WE CAN TELL**.
- Corollary 5.1 ((Q2-NPS) is false; the map constructed by NPS is not uniformly bi-Lipschitz on $\frac12\mathbb D$ for $q\equiv\lambda\ne0$ small): **NEW
  AS FAR AS WE CAN TELL**.
  - NPS only pose the question. No citing work states the answer.
  - Context: the Teichmüller–Wittich–Belinskii / Gutlyanskii–Martio theory of conformality at a point (Shishikura, Ann. Acad. Sci.
    Fenn. Math. 2018, arXiv:1802.09137) concerns the same first-order quantity $\iint\mu/z^2$. It requires smallness of $|\mu|$ near the
    point, so it does not apply to constant $|\mu|$. Bishop, "Bi-Lipschitz approximations of quasiconformal maps", Ann. Acad. Sci.
    Fenn. Math. 27 (2002), 97 (citation verified, abstract not retrieved), replaces a qc map by a bi-Lipschitz one with related
    boundary behaviour. The Beltrami coefficient is not prescribed there, so it is not relevant to (Q2).

## 10. Verdict table, overall verdict, recommendation

| Result | Verdict | Novelty |
|---|---|---|
| Lemma 1.1 | VALID | KNOWN (similarity principle) |
| Theorem 1 | VALID (wording fix "for fixed $\varphi$" in Remark 1.2 and NOTE S1) | ingredients KNOWN; parametrization new, elementary |
| Remark 1.2, Cor 1.3, Remark 1.4 | VALID | elementary |
| Lemma 2.1 | VALID | KNOWN |
| Prop 2.2 | VALID | new, elementary |
| Cor 2.3 | VALID WITH FIXES (existence of $F$: $\operatorname{Re}\mathcal H_2$ at $z_0$; scope = NPS map) | new for NPS, Teichmüller analogue KNOWN |
| Theorem 3 | VALID (cosmetic: convex disc in (e)) | KNOWN in substance (Teichmüller local model) |
| Prop 3.4 | VALID (add $\lvert b\rvert<1/7$ for the disc version) | KNOWN in substance |
| Theorem 4, Cor 4.2 | VALID | technique standard; formula NEW AS FAR AS WE CAN TELL |
| Prop 4.3 | VALID (recomputed to 60 digits) | NEW AS FAR AS WE CAN TELL |
| F1–F6, F8 | VALID | KNOWN |
| F7 | VALID WITH FIXES ($L^2$ holomorphy; localization (a)–(c) of §5) | KNOWN |
| Theorem 5 | VALID (given F7 as fixed) | NEW AS FAR AS WE CAN TELL |
| Cor 5.1 | VALID WITH FIXES ($0<\inf\varphi\le\sup\varphi<\infty$; $\sup_{\mathbb D}\lvert m\rvert$; local F6) | NEW AS FAR AS WE CAN TELL |
| Remark 4.4 / A12 (heuristic) | exponent wrong: $N^{\beta+O(\beta^2)}$, not $N^{2\beta/(1-\beta)}$ | — |
| §7 "blow-ups cannot disprove" | content VALID; re-tag as [remark] | — |
| NOTE: (Q2-int) ⇒ no $\sqrt{\log\log}$ | CORRECT (also for (Q2-weak)); only the one-sided bound $J_h\le C$ on $\frac12\mathbb D$ is used, i.e. (Q2-Lip) suffices | — |
| Scope of Cor 5.1 | refutes two-sided (bi-Lipschitz) bounds for $h_{\rm NPS}$; does **not** refute (Q2-Lip) for $h_{\rm NPS}$ (open; §8) | — |

**Overall verdict: no fatal error found.** Every proved claim is VALID or VALID WITH FIXES, and all fixes are minor and fully
specified above. The one sketched step (F7, pointwise holomorphy) is a minor gap with a complete written fix, and it is also
confirmed numerically (holomorphy in $b$ and the first-order coefficient). The nonlinear FFT computation independently confirms that the
ring-with-a-gap obstruction persists beyond first order ($D\approx|b|\log N$ up to $N=64$).

The main issue found is one of scope, not correctness. The application to Theorem 1.4 needs only an upper Lipschitz (Jacobian) bound
for $h$, and Cor 5.1 does not refute that bound for the NPS map. Neither `NOTE.md` nor the constructor should describe the NPS route
to removing $\sqrt{\log\log\lambda}$ as closed.

**Recommendation.**
- After the fixes, the following can be claimed as new partial results on NPS §7.1, subject to the blind reconstruction required by
  `ROLES.md`:
  - (i) Corollary 5.1 together with Theorem 5: the factorization map constructed by NPS is not bi-Lipschitz with constants depending
    only on $\|q\|$, already for $q\equiv\lambda\ne0$. This is a negative answer to the question for NPS's specific $(\varphi,h)$, via the
    unboundedness of $B(\overline G/G)$ over polynomials (Theorem 4, Prop 4.3).
  - (ii) Cor 2.3: NPS's map is not $C^1$ at critical points of $u$ where $\varphi\ne1$. Present it as an elementary observation
    analogous to the Teichmüller case.
- Credit Theorem 3 to the classical Teichmüller local model, and Prop 3.4 to the classical one-variable/laminate examples. Credit
  Lemma 1.1 to Bers–Vekua, F7 to Ahlfors–Bers, and F8 to Gehring–Osgood and Koebe.
- **Do not** present any of this as an answer to the question as posed. The literal question, and (Q2-int)/(Q2-glob), allow $\varphi$
  and $h$ to depend on $F$, and by Theorem 1 and constructor §7 the single-point obstruction can be removed by another admissible
  amplitude. (Q2-int) remains **OPEN**, and the problem status stays STILL OPEN.
- Do not describe the $h_{\rm NPS}$ route to the application as closed. (Q2-Lip) for $h_{\rm NPS}$ is open. The smallest missing lemma is a
  lower bound on the local scale factor $\lambda_\delta$ in the blow-up of Cor 5.1 (§8), and with it the one-sided analogue of Theorem 5
  follows by Harnack. This is the natural next target for the constructor. If it holds, Cor 5.1 upgrades to "not uniformly Lipschitz".
- Wording for the ledger:
  - C9, C12: "[proved, hostile audit VALID WITH FIXES; blind reconstruction pending]".
  - C3, C6, C7: "[proved, hostile audit VALID]".
  - C4, C5: "[proved; KNOWN in substance]".
  - New item: "(Q2-Lip) for $h_{\rm NPS}$ (one-sided; suffices for removing $\sqrt{\log\log\lambda}$)" [open].

*End of hostile audit (completed Dec 8, 2026). Scratch code and outputs: `code_hostile/` (`check_residue.py`, `check_models.py`,
`fft_beltrami.py`, `fft_holo.py`, and the `out_*.txt` files).*
