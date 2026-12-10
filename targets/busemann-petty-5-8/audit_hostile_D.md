# Hostile audit D (fourth pass) of `constructor_D.md`

Curated by Paata Ivanisvili

STATUS (2026-12-10 14:05 UTC): COMPLETE. Overall verdict: **VALID WITH FIXES**. No fatal, serious or moderate error was found.
There are seven minor findings (F1–F7). Each has an exact fix of one or two sentences, and none changes a statement that
Theorem D4 uses. Theorem D4 survives this audit: every origin-symmetric convex body of revolution solving (BP5) in an even
dimension $n\ge6$ is an ellipsoid, with no smoothness assumed. The blind reconstruction required by `targets/ROLES.md` is still
needed before the result counts as proved. Numerics in this report are evidence only.

Audited version: `constructor_D.md`, file time 2026-12-10 13:24 UTC (its STATUS line says 13:32 UTC), 219 lines; code
`code_D/test_D1.py`, output `code_D/test_D1.txt`.
Inputs re-read: `constructor_B.md` (Lemma 1.1, Prop. 1.2, Remarks 3.5, 4.2, Theorem 3.2), `constructor_C.md` (Lemmas 1.1, 1.2,
2.1, 2.2, Theorem C1, Props 4.4, 4.5), `AUDIT.md`, `NOTE.md`, the labels of `paper/busemann-petty-5/main.tex`.
Not read: `blind_reconstruction_D.md`, `code_blind_D/`.
Code of this audit (`code_hostile_D/`): `exact_D1.py` (exact rational test of D1; output `exact_D1.txt`, log `exact_D1.log`),
`check_D3_operators.py` (operator identities behind (0.2) and (S1); output `check_D3_operators.txt`), `check_legendre.py`
(Legendre-step inequalities of D2 Step 2, (S2), (S4), and the constant of (2.2); output `check_legendre.txt`). All runs used
`nice -n 10` and at most 2 threads; total run time under two minutes.

## 1. Verdicts

| claim | verdict | findings |
|---|---|---|
| Lemma D1 (same-angle crossing lemma, constant 2) | VALID | none |
| Corollary D1′ | VALID WITH FIXES | F1 |
| C Prop. 4.5 (second hostile pass) | VALID | none |
| Theorem D2 (no interior accumulation) | VALID WITH FIXES | F2, F3, F4 |
| D2′ ($r_e=1$; Lemma $M_6$ for $n=6$) | VALID | none (also immediate from D4) |
| Theorem D3 (the two ends) | VALID WITH FIXES | F2, F5, F6 |
| Theorem D4 and its corollaries | VALID | F7 (bookkeeping only) |
| §5 ($n=4$) | VALID as labelled ([conditional], [open]) | none |
| §6 (odd $n$) | VALID as labelled ([failed]) | none |
| §6a numerics | VALID (reproduced exactly) | none |

**Overall verdict: VALID WITH FIXES** (F1–F7, all minor and fully specified in §2).

**Most dangerous step.** D2 Steps 2–4. The radial side of (0.1) is evaluated at a polar angle, while the support side lives at a
normal angle. The two differ by the state-dependent shift $\vartheta=\arctan(h'/h)$, so the window on which the radial function
must be controlled depends on the unknown. An error here would typically be circular: using smallness at the smaller window to
control the shift that defines it. **Conclusion: the step is sound.** The shift at radius $\nu$ is bounded by $2\nu^{k-1}F(\nu)$,
where $F(\nu)$ is the quantity at the *larger* window, already known at that stage. Inequality (2.4) compares $F$ at two radii,
both finite, and needs no a-priori smallness at the smaller one. The iteration halves $F$ at each step while the total loss of
radius is at most $4\nu_0^{k-1}F(\nu_0)\le\nu_0/2$. The cycle (3.1) of D3 has the same structure: its shrink factors depend only
on $b(\nu)$ at the larger window, and it closes for the same reason. Structurally, the argument works because the coupling map
$\alpha\mapsto\frac\pi2-\alpha$ is an involution. The system therefore closes on the pair $\{a,\frac\pi2-a\}$ (and on the pair of
ends), the $k$-jets vanish there, and each cycle gains $\nu^k$. No small divisors arise; contrast the arithmetic conditions of
Haddad–Ryabogin (§5).

## 2. Findings (all minor)

**F1 (minor; overstatement in D1′, not used).** D1′ asserts that $\mathcal A$ "is closed and invariant under
$\alpha\mapsto\frac\pi2-\alpha$" and defers the endpoints to §4. The proof (line 60) covers interior points only, and §4 proves only
$0\in\mathcal A\Rightarrow\frac\pi2\in\mathcal A$. The converse $\frac\pi2\in\mathcal A\Rightarrow0\in\mathcal A$ is proved nowhere. It is
true a posteriori, since D4 gives $\mathcal A=\emptyset$, but it cannot serve as an input. D4 does not use it.
*Fix:* replace "Then $\mathcal A$ is closed and invariant under $\alpha\mapsto\frac\pi2-\alpha$" by "Then $\mathcal A$ is closed,
$\mathcal A\cap(0,\frac\pi2)$ is invariant under $\alpha\mapsto\frac\pi2-\alpha$, and $0\in\mathcal A$ implies $\frac\pi2\in\mathcal A$ (§4)".
Make the same change in the ledger row D1′.

**F2 (minor; wrong constant, harmless).** Line 78 uses $|(1+\varphi)^{n-1}-1|\le2(n-1)|\varphi|$ under $|\varphi|\le\frac15$ (line 73);
(S2) and (S4) use the same constant. The inequality is false for even $n\ge10$. At $\varphi=\frac15$ and $n=10$,
$1.2^9-1=4.16>3.6=2(n-1)\cdot\frac15$; at $|\varphi|=0.11$ it fails for every even $n\ge14$ (`check_legendre.txt`, last line). Only
the existence of some constant depending on $n$ matters in (2.2), (S2) and (S4), so nothing breaks.
*Fix:* replace the inequality by $|(1+\varphi)^{n-1}-1|\le(n-1)(\frac65)^{n-2}|\varphi|$ for $|\varphi|\le\frac15$ (mean value theorem),
and put $(n-1)(\frac65)^{n-2}$ in $C_0$, $c_2$, $c_4$. Alternatively, shrink the windows so that $|\varphi|\le\frac1{2n}$; then
$(1+|\varphi|)^{n-2}\le e^{1/2}<2$ and the stated constant $2(n-1)$ is correct.

**F3 (minor; missing sentence in the set-up of D2).** Line 73 says "hence $|\varphi|\le\frac15$ on the direction windows by (2.3)
below". But (2.3) bounds $\varphi$ only at directions of the form $\psi(\beta)$. One must check that the direction window
$|\psi-c'|\le\nu_*$ is covered by normal angles $|\beta-c'|\le2\nu_*$. This follows from the stated assumptions. Since
$\eta'(c')=0$ and $|\eta''|\le\frac1{10}$, we have $|\eta'(\beta)|\le|\beta-c'|/10$. Hence
$|\vartheta|\le\frac{10}9|\eta'|\le\frac29\nu_*$ on $|\beta-c'|\le2\nu_*$, so $\psi(c'\pm2\nu_*)$ lies beyond $c'\pm\nu_*$. Then
$|\varphi|\le\frac1{10}+\frac1{100}<\frac15$ there.
*Fix:* insert exactly this sentence after "(2.3) below". It also explains why the windows have radius $2\nu_*$.

**F4 (minor; degenerate case and order of choices in D2).** (a) Step 4: if $F(\nu_i)=0$ for some $i$, then $\nu_{i+1}=\nu_i$, and
(2.4), which needs $\mu<\nu$, does not apply. In that case $\eta^{(k)}\equiv0$ on $|\alpha-a|\le\nu_i$ with $\nu_i\ge\nu_0/2$, which is
already the conclusion. (b) $\gamma$, $\Gamma$ and $C_0$ depend on the windows. Line 90 then requires $\nu_*\le\frac1{2C_0}$, so the
order of choices should be stated: fix $C_0$ for the initial $\nu_*$, note that shrinking $\nu_*$ does not increase $C_0$ (the
infimum of $c_k$ grows and the suprema of $|c_i|$ shrink), and only then impose $\nu_*\le\frac1{2C_0}$.
*Fix:* (a) add "if $F(\nu_i)=0$, stop: $\eta^{(k)}\equiv0$ on $|\alpha-a|\le\nu_i$"; (b) add the clause above at line 90.

**F5 (minor; operator identity in (S1)).** The partial-fraction expansion of $z^i/P_k(z)$ is an identity of rational functions.
To use it as an identity of operators on bounded continuous functions, one needs the resolvent identity
$(x\partial_x+c)^{-1}(x\partial_x+c')^{-1}=\frac1{c'-c}\big[(x\partial_x+c)^{-1}-(x\partial_x+c')^{-1}\big]$ for $c\ne c'$, together with
the stated $x\partial_x(x\partial_x+c)^{-1}=\mathrm{Id}-c(x\partial_x+c)^{-1}$. The resolvent identity follows from the principle already
used in lines 116–118. Both sides send bounded continuous $F$ to bounded solutions of $(x\partial_x+c)(x\partial_x+c')V=F$, and the
kernel $\mathrm{span}\{x^{-c},x^{-c'}\}$ has no bounded element.
*Fix:* add this sentence before "By partial fractions". (Numerical confirmation: `check_D3_operators.txt`, lines (b), (b′), (c).)

**F6 (minor; the pole point in (S4)).** (S4) uses the parametrization $x(\alpha)=h\,e(\alpha)+h'e'(\alpha)$ "as in (S2)". But B
Prop. 1.2 gives $h\in C^k(0,\pi)$, which is open at $\alpha=0$. (At the equator $\frac\pi2\in(0,\pi)$, so (S2) has no such issue.)
Nothing more is needed. On $(0,\alpha_\nu]$ the parametrization is valid. There $\psi(\alpha)$ is increasing, and $\psi(0+)=0$ because
$|\vartheta_p|\le\frac{10}9|\eta_p'|\le7b\sin^{2k-1}\alpha\to0$. The intermediate value theorem then covers every direction with
$0<\sin^2\psi\le\mu$. At $\psi=0$ itself, $G_p(0)=Z^{n-1}-1=0$. (Alternatively, $|\eta_p'|,|\eta_p''|\to0$ as $\alpha\to0^+$ together
with the evenness of $h$ give $h\in C^2$ near $\alpha=0$.)
*Fix:* replace "is $x(\alpha)$ for some $\sin^2\alpha\le\nu$" by "is $\psi(\alpha)$ for some $0<\sin^2\alpha\le\nu$, or is the polar
direction itself, where $G_p=0$".

**F7 (minor; bookkeeping).** Line 171 ("What D4 uses") omits C Lemma 1.2 and B Lemma 1.1, both verified. C Lemma 1.2 enters the
first line of the proof of D4 through the equivalent form of C1. B Lemma 1.1 enters the transfer step of D4, (E1) and C
Prop. 4.5(b). (S2) also uses the evenness of $h$ about the equator (origin symmetry) to make $e(\cdot)$ odd.
*Fix:* add C Lemma 1.2 and B Lemma 1.1 to the list, and add "($h$ is even about the equator)" after "increasing and odd".

## 3. Line-by-line check

### 3.0 Set-up (lines 27–36)
- The normalization $2\beta_k=(k-1)!/P_k(0)$ agrees with C Prop. 4.5(b), which writes $(k-1)!(g-1)=2\beta_kP_k(\delta)[u-1]$. For the
  ball, $u\equiv g\equiv1$ and $P_k(\delta)1=P_k(0)$, so both sides of (0.1) vanish.
- (0.2): by B Lemma 1.1, $\partial_x^k[x^{k-\frac12}W_p]=x^{-\frac12}P_k(x\partial_x)W_p=P_k(0)x^{-\frac12}G_e$. Integrating $k$ times from
  $0$ gives (0.2), the boundary terms vanishing (C Lemma 2.1). The output of (0.2) is bounded: it is at most
  $\sup|F|\,\Gamma(\frac12)/\Gamma(k+\frac12)$ for $F=G_e$.

### 3.1 Lemma D1 (§8 point 1; task point 1)
- (i) is immediate.
- (ii) is correct. $T=\overline{\bigcup_{\lambda>0}\lambda(M-x^*)}$ is a closed convex cone, $T\ne\mathbb R^2$ since $x^*\in\partial M$, and
  $-x^*\in T$ since $0\in M$. For a planar convex body, the boundary rays of $T$ are the two one-sided tangent directions, which
  are limits of normalized chords along $\partial M$. Local minimality gives $\langle r,x^*\rangle\ge0$ for both rays. If the opening
  of $T$ were less than $\pi$, every element of $T$ would satisfy $\langle\cdot,x^*\rangle\ge0$, contradicting $-x^*\in T$. Hence $T$ is a
  half-plane, $r_2=-r_1$, $\langle r_1,x^*\rangle=0$, $T=\{v:\langle v,x^*\rangle\le0\}$, and the normal cone is $\mathbb R_+x^*$.
  A shorter proof, optional: for small $\varepsilon$, $M\supseteq D(0,|x^*|)\cap B(x^*,\varepsilon)$. Indeed, if $y\notin M$ with
  $|y|<|x^*|$ and $y$ close to $x^*$, the boundary point $\rho(y/|y|)\,y/|y|$ is close to $x^*$ (continuity of $\rho$) and has norm
  less than $|x^*|$, which contradicts local minimality. So every support line at $x^*$ supports the disc $D(0,|x^*|)$ at $x^*$,
  that is, it is tangent to the circle.
- (iii) is correct. $E_i$ contains $\psi_i$ but not $\psi_{i\pm1}$, where $\sigma_i(\rho-1)<0$, so $E_i\subset(\psi_{i-1},\psi_{i+1})$.
  Its endpoints lie in $U$, and $\rho=1$ there. Consecutive $E_i$ have opposite signs, so they are disjoint, and they are ordered
  by $\psi_i$. For $\sigma_i=-1$, the minimizer $p_i$ of $\rho$ on $\bar E_i$ is interior. Since the radial map is continuous, the
  point $\rho(p_i)e(p_i)$ is a local minimum of $|\cdot|$ on $\partial M$, and (ii) gives $h(p_i)=\rho(p_i)<1$. The count: $m-2$
  alternating values give $m-3$ sign changes.
- (iv) is correct: $h_{M^\circ}=1/\rho_M$ and $\rho_{M^\circ}=1/h_M$ at the same angle, and inverting a positive function about $1$
  flips signs without changing the count.
- The constant $2$ is attained. In the exact test (§4(a)), the difference $\pm2$ occurs 108 times in 19,333 arcs, with 0
  violations. The test includes polygons with vertices on the circle, edges tangent to the circle, vertices at tangency points,
  and collinear points.

### 3.2 Corollary D1′ and C Prop. 4.5 (task point 2)
- C Prop. 4.5(a): zeros of $h-1$ accumulate at $\alpha^*$, and Rolle's theorem applied $k$ times needs only $h\in C^k$ near
  $\alpha^*\in(0,\frac\pi2)$. Correct.
- C Prop. 4.5(b): $\Phi(t)=t^{k-\frac12}(u-1)$ is $C^k$ near $t^*=\sin^2\alpha^*\in(0,1)$ (since $H\in C^k(0,1]$). The mean value theorem
  between consecutive alternating witnesses, applied $k$ times, carries sign changes to
  $\Phi^{(k)}=t^{-\frac12}P_k(\delta)(u-1)=P_k(0)t^{-\frac12}(g-1)$ (B Lemma 1.1 and (0.1)). Correct, using derivatives up to order $k$
  on an open interval only.
- D1′: $\mathcal A$ is closed, as is every set of accumulation points. Interior reflection invariance and the vanishing of the jets
  are correct. F1 concerns the endpoints.
- Availability of derivatives (task point 2). Every derivative used in D is available from $h\in C^k(0,\pi)$ and
  $H\in C^k(0,1]$, the latter one-sided at $s=1$, which gives $W_e\in C^k[0,x_0]$. The only point outside $(0,\pi)$ that is used is
  the pole $\alpha=0$ in (S4). There D3's own bounds supply what is needed (F6).

### 3.3 Theorem D2 (task point 3; §8 points 2, 3)
- **Step 1.** $\delta=\frac12\tan\alpha\,\frac d{d\alpha}$, so $c_k=(\frac12\tan\alpha)^k$, which is bounded below on windows inside
  $(0,\frac\pi2)$. Faà di Bruno with $w=f(\eta)$, $f(y)=\frac1{1+y}-1$:
  - For $i<k$, the term $f'(\eta)\eta^{(i)}$ is at most $2\mu^{k-i}F_c\le2\mu F_c$. A term with $m\ge2$ factors is at most
    $\mu^{mk-i}F_c^m\le\mu F_c$. Indeed $\mu^{mk-i-1}F_c^{m-1}=(\mu^{k-2}F_c)^{m-1}\mu^{k-i+2m-3}\le1$, using $\mu^{k-2}F_c\le1$,
    $\mu\le1$ and $k-i+2m-3\ge2$.
  - For $i=k$, $w^{(k)}=-(1+\eta)^{-2}\eta^{(k)}$ plus products of at least two derivatives of order $<k$. These are at most
    $\mu^kF_c^2\le\mu F_c$ by $\mu^{k-1}F_c\le1$.
  - Solving (0.1) for $w^{(k)}$ then gives (2.2), with $C_0=C_0(n,\gamma,\Gamma)$ (with F2's constant).
  
  The absorption uses only (2.1), i.e. the vanishing $(k-1)$-jets at $a$ and $b$ and the definition of $F_c$ (§8 point 3
  confirmed). The argument $\frac\pi2-\alpha$ ranges over the direction window of radius $\mu$ around $c'$.
- **Step 2.** All claims are correct.
  - Since $h\in C^k$, $k\ge2$, $\eta''(c')=0$ and $|\eta''|\le\frac1{10}$, we get $h+h''\ge0.8$. Then $x'(\beta)=(h+h'')e'(\beta)\ne0$,
    and $e(\beta)$ is the normal at $x(\beta)$.
  - From $\cos\vartheta\,e(\beta)+\sin\vartheta\,e'(\beta)=e(\beta+\vartheta)$ we get $\psi=\beta+\vartheta$ and $\rho(\psi(\beta))=\sqrt{h^2+h'^2}$.
  - $\psi'=1+\frac{hh''-h'^2}{h^2+h'^2}=\frac{h(h+h'')}{h^2+h'^2}>0$.
  - $|\vartheta|\le|h'|/h\le\frac{10}9|\eta'|$, and $|\varphi|\le|\eta|+\frac{h'^2}{2h}\le|\eta|+\eta'^2$.
  - Covering: $\psi(c'\pm\nu)$ lies beyond $c'\pm(\nu-2\nu^{k-1}F)$, which is beyond $c'\pm\mu$, and $\psi$ is monotone.
  - Bound: $|\varphi|\le\nu^kF+\nu^{2k-2}F^2\le2\nu^kF$.
  
  `check_legendre.txt` confirms all of this on synthetic data. There $\eta=\varepsilon(\beta-c')^{k+1}\cos\log|\beta-c'|$, a $C^k$
  function with zero $k$-jet that oscillates non-analytically, with $k=2,3$ and $\varepsilon=0.3,3$, on every window where
  $|\eta|,|\eta'|,|\eta''|\le\frac1{10}$. The largest observed ratio $\sup|\varphi|/(\nu^kF)$ is $0.294$, against the bound $2$.
- **Step 3.** $F_c(\mu)\le2C_0\nu^kF(\nu)+\frac12F_c(\mu)$ gives $F(\mu)\le4C_0\nu^kF(\nu)$; the order of choices is F4(b). **Windows
  match:** Step 1 at $c$ needs $\varphi$ on the direction window of radius $\mu$ around $c'=\frac\pi2-c$. Step 2 at $c'$ supplies it
  from $\eta$ on the normal window of radius $\nu$ around $c'$, and $F=\max(F_a,F_b)$ controls both centres. This is also correct
  when $a=b=\frac\pi4$.
- **Step 4.** With $C_1\nu_0^k\le\frac12$: $F(\nu_{i+1})\le C_1\nu_i^kF(\nu_i)\le\frac12F(\nu_i)$. With $8\nu_0^{k-2}F(\nu_0)\le1$:
  $\nu_0-\nu_i\le\sum_j2\nu_j^{k-1}F(\nu_j)\le4\nu_0^{k-1}F(\nu_0)\le\frac{\nu_0}2$. Monotonicity of $F$ gives
  $F(\nu_0/2)\le2^{-i}F(\nu_0)\to0$. The degenerate case is F4(a). Then $\eta\equiv0$ near $a$, by Taylor's formula with zero
  $(k-1)$-jet, which contradicts $a\in\mathcal A$.
- **Circularity: none.** See "Most dangerous step" in §1. The only smallness assumptions ($\nu_*^{k-2}F(\nu_*)\le1$,
  $8\nu_0^{k-2}F(\nu_0)\le1$, $C_1\nu_0^k\le\frac12$) concern the initial window and follow from $F\to0$ and $k\ge2$.
- Remarks (1)–(3) are accurate. Remark (4) (D2′) is correct given D2, C1 and C Prop. 4.4: C Prop. 4.4 gives definite signs of $h-1$
  near both ends when $r_e\ne1$, so $\mathcal A=\emptyset$, and C1 gives $K=B^n$, whose $r_e$ is $1$. D4 gives $r_e=1$ directly, without
  C Prop. 4.4.

### 3.4 Theorem D3 (task point 4; §8 points 4–6)
- **(E1).** The bracket (lines 116–118) is correct. The operator of (0.2) maps bounded continuous $F$ to bounded $C^k$ solutions of
  $P_k(x\partial_x)V=F$ (B Lemma 1.1). The product of resolvents does the same (each factor solves $(x\partial_x+c)V=F$, with norm
  $\le1/c$). And $P_k(x\partial_x)x^r=P_k(r)x^r$ shows that the kernel is $\mathrm{span}\{x^{-c_j}\}$, with no bounded element.
  Numerically, (0.2) and the resolvent product agree to relative error $\le7.6\cdot10^{-9}$ for $k=2,3,4$. The test function
  $F(y)=\sqrt y(|\cos(7\log y)|+|y-0.37|^{1/2})+|\sin31y|$ is continuous, not smooth, and oscillates at $0$.
- **(E2).** In $x=1-t$, $\delta=t\frac d{dt}=-(1-x)\partial_x$ and $g(\sqrt t)=g(\sqrt{1-x})$. Also $W_e\in C^k[0,x_0]$ because
  $H\in C^k(0,1]$ is one-sided at $1$. Correct.
- **(S3).** $|a_k|=(1-x)^k\ge2^{-k}$, and $\sum_{i<k}|a_i||\partial^iW_e|\le A\nu f$ since $x^{k-i}\le\nu$. Then
  $f\le2^k(P_k(0)p+A\nu f)$, and $2^kA\nu\le\frac12$ gives $f\le2^{k+1}P_k(0)p$. Correct.
- **(S1).** The mapping property $|F|\le Ax^m\Rightarrow|(x\partial_x+c)^{-1}F|\le\frac A{c+m}x^m$ is correct, and so is
  $x\partial_x(x\partial_x+c)^{-1}=\mathrm{Id}-c(x\partial_x+c)^{-1}$. The operator form of the partial fractions needs F5. The
  constants are finite and depend on $k$ only. For example, for $i=0,1,2$ they are $0.514,0.471,1.307$ ($k=2$) and
  $4.89,13.97,46.1$ ($k=6$); see `check_D3_operators.txt` (c). Exactly verified for $k=2,\dots,6$.
- **(S2).** Correct.
  - From $|W_e|\le x^kf/k!$, $|\partial_xW_e|\le x^{k-1}f$, $|\partial_x^2W_e|\le x^{k-2}f$ and $\frac d{d\beta}=2\sin\beta\cos\beta\,\partial_x$ we
    get $|\eta_e|\le2x^kf$, $|\eta_e'|\le6f\sin^{2k-1}\beta$ and $|\eta_e''|\le Cf\sin^{2k-2}\beta\to0$ (using $k\ge2$).
  - Hence $|\vartheta_e|\le12f\sin^{2k-1}\beta$.
  - Covering: $\sin e(\beta_\nu)\ge\sqrt\nu(1-12\nu^{k-1}f)$, so $\sin^2e(\beta_\nu)\ge\nu(1-24\nu^{k-1}f)\ge\mu$.
  - Weight comparison: $\sin e\ge\sin\beta(1-12\nu^{k-1}f)$, so $\sin\beta\le\sin e(1+24\nu^{k-1}f)$ once $12\nu^{k-1}f\le\frac12$. It costs
    the factor $(1+24\nu^{k-1}f)^{2k}$, which is bounded because $\nu^{k-1}f(\nu)\to0$.
  - Then $|G_e(\sin^2e)|=|(1+\varphi)^{n-1}-1|$ with $|\varphi|\le|\eta_e|+\eta_e'^2$ (2.3), which gives $a(\mu)\le c_2f(\nu)$.
  
  The equator point needs no extra regularity, since $\frac\pi2\in(0,\pi)$.
- **(S4).** Correct apart from F6. $\frac d{d\alpha}=2\cot\alpha\,x\partial_x$, $|\eta_p|\le2bx^k$, $|\eta_p'|\le6b\sin^{2k-1}\alpha$, and
  $|\eta_p''|\le Cb\sin^{2k-2}\alpha$. The $(x\partial_x)^2W_p$ term enters here, through $4\cot^2\alpha\,(x\partial_x)^2W_p$. No weight
  comparison is needed, since $p$ has weight $0$.
- **Cycle (3.1).** Correct. $24\nu_1^{k-1}f(\nu_1)\le24\nu^{k-1}c_3c_4\nu^kb(\nu)$ gives $\mu\le\nu_1(1-24\nu_1^{k-1}f(\nu_1))$, which is
  the hypothesis of (S2) at $(\nu_1,\mu)$. Then
  $b(\mu)\le c_1c_2c_3c_4\nu^kb(\nu)$, and $\mu\ge\nu(1-C'\nu^{k-1}b)$ with $C'=24(1+c_3c_4\nu_0^k)$. The shrink factors use only
  $b(\nu)$ (§8 point 6 confirmed).
- **Iteration.** Correct. Finiteness: $b(\mu)\le c_1c_2f(\nu)\le c_1c_2\sup_{[0,x_0]}|\partial_x^kW_e|<\infty$, using (S2) with the
  hypothesis of D3. Then $\prod(1-x_i)\ge1-\sum x_i\ge\frac12$, so $\nu_i\ge\nu_0/2$ and $b(\nu_0/2)=0$. The final chain is also
  correct: $W_p\equiv0$, then $p=0$ by (S4), then $f=0$ by (S3), then $W_e\equiv0$.
- **Linear level.** D3's hypothesis says that $R=1$ ($j=0$) and that the $k-1$ free data $(E_1,\dots,E_{k-1})$ of B's formal
  Theorem 3.2 take their ball values ($1\le j\le k-1$); $Z=1$ is the normalization. In B Remark 4.2 the linearized system
  $P_k(x\partial)P_k(-(1-x)\partial)A=\lambda^2A$ is Fuchsian at B's $x=\cos^2\alpha=0$, the equatorial normal, which is D's $x$ for
  $W_e$. Its indicial roots there are $0,\dots,k-1,\frac12,\dots,k-\frac12$, all $<k$, so no nonzero linear solution is $O(x^k)$.
  This agrees with D3's Remarks (1)–(2). D3 removes the flat perturbations that the formal theory cannot see. "Contact of order
  $2k-1$" (D) and "order $2k-2$" agree: $W_e$ is even in $\beta$, so the coefficient of $\beta^{2k-1}$ vanishes automatically.
- `check_legendre.txt` confirms the (S2) and (S4) inequalities on synthetic $W=\varepsilon x^k(1+\frac12\cos\log x)$ ($k=2,3$;
  $\varepsilon=0.5,5$): $a(\mu)/f(\nu)\le4.2$, $|\eta_p''|/(b\sin^{2k-2}\alpha)\le3.4$, and the $p(\mu)$ bound holds exactly as
  stated.

### 3.5 Theorem D4 (task point 5; §8 point 7)
- **$GL(n)$ normalization.** $\mathrm{diag}(R^{-1},\dots,R^{-1},Z^{-1})$ preserves (BP5) and bodies of revolution about $e_n$
  (B Remark 3.5). Correct.
- **Nonempty $\mathcal A$.** If $K\ne B^n$, C1 in its equivalent form (C Lemma 1.2) gives $S^-_Q(h-1)=\infty$, so $\mathcal A\ne\emptyset$
  by compactness of $[0,\frac\pi2]$. By D2, $\mathcal A\subset\{0,\frac\pi2\}$.
- **Transfer $0\in\mathcal A\Rightarrow\frac\pi2\in\mathcal A$.** $\Phi=x^{k-\frac12}W_p\in C^k(0,1]$, and the signs of $W_p$ at $x=\sin^2\alpha$
  are those of $1-h$. The mean value theorem between consecutive alternating witnesses produces alternating values of $\Phi'$
  in disjoint intervals accumulating at $0^+$. Repeating this $k$ times uses derivatives on $(0,1]$ only, so no regularity at
  $x=0$ is needed. $\Phi^{(k)}=x^{-\frac12}P_k(x\partial_x)W_p=P_k(0)x^{-\frac12}G_e$, so $\rho-1$ changes sign infinitely often near the
  equatorial direction. D1 on $U=(\frac\pi2-\varepsilon,\frac\pi2)$, for every $\varepsilon$, does the same for $h-1$. Correct.
- **Jet at the equatorial normal.** $W_e\in C^k[0,x_0]$ (one-sided at $0$) has zeros accumulating at $0^+$. Continuity and Rolle's
  theorem give $\partial_x^jW_e(0)=0$ for $j\le k$. D3 needs only $j\le k-1$, and gives $h\equiv1$ near $\frac\pi2$, which is a
  contradiction. Correct.
- **Corollaries.** Lemma $M_6$, B's (3.1), T4.1(c), C3.3 and Paper 95 Theorem E(c) all concern (BP5) bodies of revolution and
  hold for ellipsoids, so they follow from D4. Correct. C Prop. 4.4 is indeed not needed.
- **Dependencies.** D4 rests on B Prop. 1.2 and B Lemma 1.1, C Lemma 1.2, C1, C Prop. 4.5 (now two hostile passes), and D1–D3.

### 3.6 §5 and §6 (task point 6)
- **§5 ($n=4$) is accurate.** I checked the $k=1$ version of D2 under $h\in C^2$ near $\mathcal A\cap(0,\frac\pi2)$, a set that is
  reflection invariant by D1′, so "near accumulation points" covers both $a$ and $\frac\pi2-a$.
  - Rolle's theorem on $\eta'$ and continuity of $\eta''$ give $\eta''(c)=0$, so $F=\sup|\eta'|=o(\nu)$.
  - (2.1) becomes $|\eta|\le\nu F$, $|\eta'|\le F$, and $|\varphi|\le\nu F+F^2\le2\nu F$ once $F\le\nu$.
  - (2.4) becomes $F(\mu)\le C_1\nu F(\nu)$ for $\nu-\mu\ge2F(\nu)$, and Step 4 closes with $C_1\nu_0\le\frac12$ and
    $F(\nu_0)\le\nu_0/8$.
  
  The ends are correctly labelled [open]. For $k=1$, (S1) would need $(x\partial_x)^2W_p$: $z^2/P_1(z)$ has a polynomial part, so
  $x\partial_xG_e$ enters. (S2) would need $W_e\in C^2$ at $0$, but B Prop. 1.2 gives only $C^1$ for $k=1$. The sentence about Paper
  95 Lemma F is appropriately hedged.
- **§6 (odd $n$) is accurate.** For odd $n$ the kernel exponent $(n-4)/2$ is a half-integer, and inverting the equation requires
  a half-order Riemann–Liouville derivative, which is nonlocal. The local mechanism of D2 and D3 (the radial function at $\psi$
  is determined by the jet of $h$ at $\frac\pi2-\psi$) is therefore unavailable. [failed] is the right tag.
- **Consistency check, $n=2$** (not in D). Radon curves symmetric about both axes solve (BP5) in the plane. In D's framework,
  $k=0$: there is no derivative in (0.1) and no gain $\nu^k$, so the argument must fail, and it does.

### 3.7 §6a
Rerunning `code_D/test_D1.py` (a copy, in `/tmp`) reproduced `test_D1.txt` exactly: 5980 arcs, 0 violations, maximum $|$difference$|$
$2$, histogram $\{-2:60,-1:796,0:4380,1:703,2:41\}$. That test samples on a grid with a tolerance; §4(a) below removes both.

## 4. Computations

**(a) `exact_D1.py`: exact test of D1** (output `exact_D1.txt`).
- *Polygons.* Rational vertices, with $0$ in the interior.
- *Fan pieces.* The circle of directions is cut at quarter turns, edge normals and vertex directions. On each piece, $h-1$ has
  the sign of $\langle v,u\rangle^2-|u|^2$, where $v$ is the active vertex and $u$ the direction vector, and $\rho-1$ has the sign of
  $c^2|u|^2-\langle n,u\rangle^2$, where the active edge is $\{\langle n,x\rangle=c\}$. Both are quadratic forms in $u$, so the sign
  patterns are computed exactly.
- *Arcs and counting.* Arcs $U$ have rational endpoints; values at the endpoints are dropped because $U$ is open. Zeros
  (tangencies, coinciding values) are handled as in the definition of $S^-$.
- *Families.*
  - P1: near-circular.
  - P2: vertices on the unit circle (Pythagorean points).
  - P3: edges tangent to the unit circle at rational points, some vertices at tangency points.
  - P4: mixed, with collinear points.
- *Validation.* Against dense floating-point sampling (40,000 directions per arc): 59/59 agree.
- *Results.* 19,333 arcs, **0 violations** of $|S^-_U(h-1)-S^-_U(\rho-1)|\le2$. Maximum $|$difference$|$ $2$; histogram
  $\{-2:55,-1:1258,0:16601,1:1366,2:53\}$.
  - Per family: P1 5870 arcs, P2 5130, P3 4799, P4 3534.
  - Sanity check with two complementary half-circles: 0 bad cases.
  - Hand cases (square, triangle): all counts $0$.
  - Examples with difference $\pm2$ are printed in the output.

**(b) `check_D3_operators.py`** (output `check_D3_operators.txt`; numpy cumulative quadrature on a logarithmic grid,
$1.2\cdot10^6$ points). The test function is the rough $F$ above.
- (0.2) against the resolvent product: maximum relative difference $1.75\cdot10^{-9}$, $3.63\cdot10^{-9}$, $7.55\cdot10^{-9}$ for
  $k=2,3,4$.
- The resolvent identity for $c=\frac12,\frac32$: $1.75\cdot10^{-9}$.
- $(x\partial_x)P_2(x\partial_x)^{-1}F$, difference quotient against the partial-fraction formula: $4.4\cdot10^{-8}$.
- The partial fractions of $z^i/P_k(z)$, exactly for $k=2,\dots,6$ and $i=0,1,2$, with the resulting constants of (S1).
- The $i=0$ check equals $P_k(0)/P_k(k)$: $0.0857$, $0.0216$, $0.0054$, $0.0014$, $0.0003$ for $k=2,\dots,6$.

**(c) `check_legendre.py`** (output `check_legendre.txt`; sympy derivatives evaluated with numpy). The synthetic data are
described in §3.3 and §3.4, and only windows satisfying the proof's standing hypotheses are used.
- D2 Step 2, (2.3), the covering and $\sup|\varphi|\le2\nu^kF$: all hold. On windows that violate $|\eta''|\le\frac1{10}$, the synthetic
  curve need not be convex; those windows are outside the hypotheses and were excluded.
- (S2): all hold, with $a(\mu)/f(\nu)\le4.2$.
- (S4): all hold, including $p(\mu)\le2(n-1)(2b\nu^k+36b^2\nu^{2k-1})$ without slack. Here $|\varphi|$ is tiny, so F2 does not bite.
- The constant of (2.2): $2(n-1)$ fails at $|\varphi|=\frac15$ for even $n\ge10$ (F2).

**(d)** The rerun of `code_D/test_D1.py` is reported in §3.7.

## 5. Literature and novelty (task point 7)

Sources checked in this audit:
- `NOTE.md` §3, the literature sections of `constructor_A.md` and `audit_hostile_C.md`.
- The citing works of ANRY21 in a citation index (OpenAlex work W3124333419).
- The 60 most recent arXiv abstracts containing "Busemann-Petty".
- The arXiv abstract pages of arXiv:2605.00299 and arXiv:2609.13517.

Relevant results:
- **ANRY21** (Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021) 107920): a local theorem. For $n\ge3$, (BP5) bodies
  sufficiently close to the ball in the Banach–Mazur distance are ellipsoids. None of the citing works gives a global result on
  (BP5). The closest are local results of the same type: Yaskin, J. Funct. Anal. 287 (2024) 110561; Reuter, Trans. Amer. Math.
  Soc. (2024), arXiv:2312.10574.
- **Milman–Shabelman–Yehudayoff**, Invent. Math. 241 (2025) 509–558: $I^2K=cK$ if and only if $K$ is a centred ellipsoid. A
  different equation; their §9.2 states that Problem 5 remains open.
- **Dual Problem 5**: a local result near the ball was announced by Alfonseca–Nazarov–Ryabogin–Yaskin (ICERM 2024, MCA 2025); no
  preprint was found.
- **Haddad–Ryabogin**, *On convex bodies with constant non-central sections*, arXiv:2605.00299 (2026). Symmetric bodies of
  revolution in $\mathbb R^4$ whose sections by hyperplanes tangent to $B_4$ have constant area are balls, provided an angle
  determined by the area satisfies continued-fraction conditions. A condition on the continued fraction of an angle divided by
  $\pi$ suggests a rotation-type coupling with small divisors; this is our reading of the abstract, not checked in their proof.
  In (BP5) the coupling $\alpha\mapsto\frac\pi2-\alpha$ is an involution, and D2 exploits exactly the finite orbit
  $\{a,\frac\pi2-a\}$. This is consistent with D needing no arithmetic condition.
- **Ryabogin**, negative answer to Ulam's Problem 19 (Ann. of Math. 195 (2022)): for a related equation on convex bodies,
  non-ball solutions exist, so uniqueness in such classes is not automatic.
- **Mielke-Sulz**, *The Petty Conjecture for Convex Bodies of Revolution*, arXiv:2609.13517 (2026): Petty's projection inequality
  for bodies of revolution. A different problem.
- **Planar case** (Day 1947): Radon curves show that (BP5) fails for $n=2$.

No global classification of (BP5) bodies of revolution in any dimension $n\ge3$ was found.

Novelty labels:
- **Theorem D4** (with Lemma $M_6$, B's (3.1) for every even $n\ge6$, and the unconditional T4.1(c), C3.3 and Paper 95 Theorem
  E(c) for even $n\ge6$): **NEW AS FAR AS WE CAN TELL.** If the blind reconstruction confirms it, this is the first global
  answer to the fifth Busemann–Petty problem in a nontrivial class of bodies, for even $n\ge6$. Problem N112 itself (general
  bodies, odd $n$, and $n=4$) remains open.
- **Theorems D2 and D3:** NEW AS FAR AS WE CAN TELL as statements. The method is standard in spirit: uniqueness for a
  functional-differential system with zero jets, closed by shrinking windows despite a state-dependent shift of size
  $O(\nu^{k-1}F)$, plus a Volterra/Fuchsian resolvent analysis at the ends.
- **Lemma D1:** NEW AS FAR AS WE CAN TELL as stated. It is elementary and may be folklore; part (ii) (the radius is normal at a
  local minimum of the distance to an interior point) is classical. It is the same-angle local form of C Lemma 1.1 for the disc.
- **Corollary D1′:** immediate from D1 and C Prop. 4.5; NEW AS FAR AS WE CAN TELL.

Recommendation: apply F1–F7 (each one or two sentences) and send D1–D4 to the blind reconstruction unchanged in substance.
