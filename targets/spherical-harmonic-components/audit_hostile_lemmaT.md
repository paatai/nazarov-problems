# Hostile audit — Lemma T and the unconditional Theorem 4 (N089 = P067-Q14)

Curated by Paata Ivanisvili. Role: hostile auditor (see `targets/ROLES.md`).

**Version audited.** `targets/spherical-harmonic-components/constructor_A_lemmaT.md` at commit `4380792`
(md5 `eefbebd522b3aa612beb6b2b5455be2e`; verified at the start of the audit: the working-tree file and
`git show 4380792:targets/spherical-harmonic-components/constructor_A_lemmaT.md` both hash to this value; re-verified, unchanged, at the end).
Also re-read, as far as Lemma T uses them: `constructor_A.md` (frozen, commit `7d33e95`) §5.1 (construction, (S1), (S2)),
§5.2 (Lemmas A, P), §5.3 (Lemma D, statement and proof), §5.4 (outline); `audit_hostile.md`; `NOTE.md`;
`code_A/lemmaT_constants.py`, `code_A/lemmaT_checks.py` and their outputs.
Auditor scratch code and outputs: `code_hostile_lemmaT/` (all runs at `nice -n 10`, at most 2 threads).

Status of this file: written incrementally during the audit; complete. Verdict table and overall verdict at the end (§9).

---

## 1. Frozen inputs that Lemma T uses (re-checked)

Lemma T uses from `constructor_A.md`: the construction and the signs (S1), (S2); Lemma A(i), (ii); Lemma P(i), (ii)(a)–(c),
(iii) first part; Lemma D (statement and, in Step 5 of Lemma T0, the diagonal estimate in its proof). I re-derived each of
these rather than relying on the earlier audit.

- **(S1).** $m=n/2=14m'$ is even; $\varphi_j=\frac{(2j+1)\pi}{2m}$ gives $n\varphi_j=(2j+1)\pi$, so $\cos n\varphi_j=-1$,
  $\sin n\varphi_j=0$ and $E(p)=\sin^n\tau_i$. All zeros of $p_n^m$ lie in $(\theta_c,\pi-\theta_c)$ (Lemma A(i)), and
  $\sin\theta_c=\frac{\sqrt{n^2-1}}{2n+1}\ge\frac12(1-\frac1n)$, so $E(p)\ge2^{-n}(1-\frac1n)^n\ge2^{-n}/4$. The window
  $t\omega\le\varepsilon E(p)/8$ reduces to $32\omega\le n^4$. Correct.
- **(S2).** $\varphi'_j=\frac{(2j+1)\pi}{2m'}$: $m\varphi'_j=7(2j+1)\pi$, $n\varphi'_j=14(2j+1)\pi$, so $\cos m\varphi'_j=-1$
  ($k=7$ odd), $\cos n\varphi'_j=1$, $\sin m\varphi'_j=\sin n\varphi'_j=0$. With $p_n^m>0$ on $(0,\theta_c]$,
  $P_{\rm cap}(q)=-(p_n^m(\vartheta)+\varepsilon\sin^n\vartheta)<0$. Southern cap: $p_n^m(\pi-\theta)=p_n^m(\theta)$
  ($n-m=m$ even) and $\sin^n(\pi-\theta)=\sin^n\theta$, so $P_{\rm cap}\circ\iota=P_{\rm cap}$. Correct.
- **Lemma A(i)** (Riccati comparison $v=w-s$, $v'=-v(w+s)+|s'|$, $\theta v\to\mu+\frac12-\sqrt{\mu^2-\frac14}>0$). Correct.
- **Lemma A(ii)** ($|p'|\le\frac{n+4}{2\sin\theta}p$ on $(0,0.1]$, $\mu=n/2$). I re-derived the supersolution inequality
  $V'>-2sV+|s'|$ for $V=1/\sin\theta$: it is equivalent to $A(2-\cos\theta)/\sin\theta-2B\sin\theta>s\cos\theta$
  ($A=\mu^2-\frac14$, $B=(n+\frac12)^2$), and $s\le\sqrt A/\sin\theta$ reduces it to $A(2-\cos\theta)-2B\sin^2\theta>\sqrt A$,
  true for $\theta\le0.1$, $n\ge4$. The limit $\theta v\to(\mu+\frac12)(1-\sqrt{1-x})<1=\lim\theta V$ holds, and the
  first-touching argument is correct. Then $p'/p=w-\frac12\cot\theta\in(s-\frac12\cot\theta,\ s+\frac1{\sin\theta})$ gives
  even $|p'|\le\frac{n+2}{2\sin\theta}p$. Correct. This lemma is nearly sharp: numerically
  $\max|p'/p|/\frac{n+4}{2\sin\theta}=0.99605,\ 0.99802,\ 0.99824$ on $[0.001,0.1]$ for $n=1008,2016,2268$, and
  $0.99802,0.99901,0.99912$ with $n+2$ (`code_hostile_lemmaT/ferrers_indep.txt`). Since the proof is correct, the near-sharpness
  is no problem; it only means that this constant cannot be improved.
- **Lemma P(i)–(iii).** Sonin–Pólya $F'=-u'^2Q'/Q^2$; the equatorial values via Wallis; the modified Prüfer equation
  $\psi'=Q^{1/2}+\frac{Q'}{4Q}\sin2\psi\ge(1-\kappa_J)Q^{1/2}$ (valid whatever the sign of $Q'$, which matters on the
  symmetric interval of Lemma P$^*$); (a) zero count, (b) $|u'|=F^{1/2}Q^{1/2}$ at zeros (this is just the definition of
  $F$), (c) the amplitude bound (I checked the case where $\psi$ reaches no multiple of $\pi$ inside $J$: then the distance
  to $\partial J$ controls it, as stated); (iii) the Sturm–Wronskian argument with $v=\cos(\sqrt K(\theta-\theta_c))$ and
  $Q(\tau_1)\ge Q'(\tau_1)(\tau_1-\theta_c)$ ($Q'$ decreasing). Correct.
- **Lemma D.** Re-checked every constant: contraction $\frac1{10}$, $|z_*|\le2\gamma/\sigma\le r/10$,
  $|G(z_*)-P(0)|\le6.4\gamma^2/\sigma<\pi_0$; on $\partial B$, $|P|\le\pi_0+\gamma r\le\sigma r^2/10$ and
  $Mr^3/6\le\sigma r^2/120$, total $<\sigma r^2/8$; arcs $|\sin2\phi|<\frac14$ have half-width $\frac12\arcsin\frac14=0.1263$;
  $|\partial_\phi G|\ge\sigma r^2(\frac{\sqrt{15}}4-\frac1{20}-\frac1{40})>0$; no closed component (it would enclose an
  extremum, i.e. a second critical point); on the diagonal $\Lambda$, $sF\ge\frac{\sigma\tau^2}2-\frac{M|\tau|^3}6\ge0.49\sigma\tau^2$
  and $sG\ge\pi_0-\frac{\gamma^2}{1.96\sigma}>0$ because $\pi_0\ge8\gamma^2/\sigma$. The norm of $D^3F$ is the trilinear-form
  norm throughout (this is what the Taylor remainders need), which is the norm Lemma T0 bounds. Correct.

Verdict §1: **VALID** (as in `audit_hostile.md`).

## 2. One-dimensional tools of `constructor_A_lemmaT.md` §2

- **Lemma B** (Bernstein in coordinates). (1) $\varphi\mapsto f(\theta,\varphi)$ is a trigonometric polynomial of degree
  $\le n$; $\partial_\varphi=x\partial_y-y\partial_x$ maps $\mathcal H_n$ to itself, so $\|\partial^b_\varphi f\|_\infty\le n^b\|f\|_\infty$.
  (2) For fixed $\varphi$, $\theta\in\mathbb R$ runs over a full great circle, and the restriction of $\partial_\varphi^bf$ is a
  trigonometric polynomial of degree $\le n$ that agrees with the coordinate function on $(0,\pi)$. (3) $p_n^\mu=c\sin^\mu\theta
  P_n^{(\mu)}(\cos\theta)$ has degree $\le n$, its values on $\mathbb R$ are $\pm$ its values on $[0,\pi]$, and the addition
  theorem gives $|p_n^\mu|\le\sqrt{(2n+1)/2}$ (for $\mu\ge1$ even $\sqrt{(2n+1)/4}$). Correct. **VALID.**
- **Fact Z** (zero spacing $\ge\pi/(n+\frac12)$). The proof uses $Q\le(n+\frac12)^2$, which holds for $\mu\ge\frac12$ but
  **fails for $\mu=0$** ($Q=(n+\frac12)^2+\frac1{4\sin^2\theta}$); the statement "for every $\mu$" is false for $\mu=0$ (e.g.
  $P_2$: zeros $0.9553,2.1863$, spacing $1.2310<\pi/2.5=1.2566$). Only $\mu=m,m'\ge1$ are used. The Sturm comparison itself
  is correct. **VALID WITH FIXES** (fix F1: "for every $\mu\ge1$"). Numerically the minimal spacing is $3.596\cdot10^{-3}$ vs
  $\pi/(n+\frac12)=3.115\cdot10^{-3}$ ($n=1008$, $\mu=m$), $3.82\cdot10^{-3}$ vs $3.12\cdot10^{-3}$ ($\mu=m'$ in $I_n$).
- **Lemma A$^*$** (explicit forbidden-zone decay). Step 1: $n^2\sigma^2-s^2=\frac1{4\sin^2t}+n+\frac14$ — re-derived. Step 2:
  $\int_0^{\pi/6}dt/\sigma=\log\sqrt3$ and $\int_\theta^{\pi/6}\frac{dt}{4\sin^2t\,\sigma}=\frac12\operatorname{arccosh}\frac{\cot\theta}{\sqrt3}$ —
  re-derived by the substitutions $x=\cos t$, $u=\cot t$, and confirmed by quadrature to 15 digits
  (`constants_indep.txt`); extending the range from $[\theta,\theta_c]$ to $[\theta,\pi/6]$ is legitimate (positive
  integrand). Step 3: $\sigma(\theta_c)^2=\frac{4n+5}{4(n^2-1)}$, $\frac\pi6-\theta_c\le\frac2{\sqrt3}(\frac12-\sin\theta_c)$,
  $\frac12-\sin\theta_c=\frac{n+5/4}{(2n+1)(n+\frac12+\sqrt{n^2-1})}\le\frac1{2(2n-1)}$ — every step re-derived (the last one
  reduces to $\frac1n\le1$). $u(\theta_c)\le\sqrt{\sin\theta_c}\,\omega\le\sqrt{(2n+1)/4}$. $\Delta_n(\theta)\le\Delta_n$ on
  $[\arcsin\mu',\theta_c]$ (cot decreasing). $\Delta_n$ and each of its three terms are decreasing on $4\le n\le10^6$
  (checked on the integer grid) and asymptotically. $\Delta_{1008}=0.56027$, $\Delta_{2268}=0.55620$, $\Delta_{6188}=0.55328$
  (recomputed). Numerically the bound holds with margin $e^{-3.9}$ to $e^{-4.3}$. **VALID.**
- **Lemma A$''$.** Ferrers equation $p''=-\cot\theta\,p'+(\frac{m^2}{\sin^2\theta}-n(n+1))p$; on $(0,0.1]$ the bracket is
  positive and $\le\frac{n^2}{4\sin^2\theta}$; $|\cot\theta||p'|\le\frac{n+4}{2\sin^2\theta}p$; $n^2+2n+8\le(n+2)^2$ for
  $n\ge2$. Correct. Numerically $\max|p''/p|/\frac{(n+2)^2}{4\sin^2\theta}=0.994$–$0.997$ (nearly sharp, holds). **VALID.**
- **Lemma P$^*$.** 1: $Q(\arcsin0.6)=(n+\frac12)^2-\frac{n^2-1}{1.44}$; $\sqrt K(\frac\pi4-\arcsin0.6)=23.571\times0.14190=3.3446>\pi$
  at $n=41$, increasing in $n$; the Wronskian argument (strict monotonicity of $W$, $W(\alpha)\le0\le W(\alpha+\pi/\sqrt K)$)
  is correct; $Q'(\pi/4)=n^2-1$. 2: for $n\in28\mathbb N$, $m$ is even, so $p(\pi-\theta)=p(\theta)$ (the statement says only
  "$n$ even"; for $n\equiv2\pmod4$ one has $p(\pi-\theta)=-p(\theta)$, which gives the same conclusions — cosmetic); $F$ is
  minimal at $\pi/2$ on $J$. 3, 4: as stated; the minimum in (c) is the second entry because $Q^{1/2}r\le(n+\frac12)\frac\pi{4(n+1)}$.
  Numerically: $\tau_1=0.538811$ ($n=1008$), $Q(\tau_1)^{3/2}/(\frac\pi2(n^2-1))=7.49$, $\min_i|p'(\tau_i)|/\beta_*=8.15$,
  $\min|p|$ on the meridian ranges $/\beta_2=15.2$. **VALID.**
- **Lemma P$_h$.** $\sin\theta_c(m')<\mu'$; $Q\ge n^2q(\theta)$; $\kappa\le\frac{2n^2\mu'^2/\sin^3\theta}{4n^3q_2^{3/2}}\le\frac{14}{nq_2^{3/2}}$
  (uses $\sin\theta\ge\mu'$ on $J_h$); $F\ge1/\pi$; item 2 needs no Prüfer at all ($|u'|=F^{1/2}Q^{1/2}$ at zeros by the
  definition of $F$); item 3: distance to $\partial J_h$ is $\ge\eta/2\ge r/2$. Correct. Numerically ($n=1008$, $\eta=0.005$):
  $\min|p_h'|$ at zeros in $I_n$ is $2869$ vs $\beta'_*=273$; $\min|p_h|$ on the meridian ranges is $2.1\cdot10^{-4}$ vs
  $\beta_2^c=6.7\cdot10^{-6}$. **VALID.**

Verdict §2: all VALID, except Fact Z: **VALID WITH FIXES** (F1, the restriction $\mu\ge1$; nothing downstream changes).

## 3. Lemma T0 (the abstract tube lemma), line by line

**Chart and Lemma D input.** In the chart $z=(\theta-\vartheta_i,s_c(\varphi-\varphi_j)/\lambda)$,
$F=A\,a(\vartheta_i+z_1)\cos(\nu\varphi_j+s_cnz_2)$, because $\nu\lambda=n$. At $z=0$: $F=\partial F=\partial_{z_1}^2F=\partial_{z_2}^2F=0$
($\cos\nu\varphi_j=0$, $a(\vartheta_i)=0$) and $\partial_{z_1}\partial_{z_2}F=-s_cAn\,a'(\vartheta_i)(-1)^j$, so the choice of
$s_c$ gives the normal form $\sigma_cz_1z_2+O(|z|^3)$ that Lemma D needs. Third derivatives: $|A\,a^{(k)}n^l\cdot\text{trig}|\le An^3\omega$
by Bernstein (Lemma B), and the trilinear norm is $\le K\|u\|_1\|v\|_1\|w\|_1\le2\sqrt2K$. Lemma D is a statement in the Euclidean
$z$-disc; no spherical metric enters. Correct.

**Step 0.**
- (e1) $|\cos\nu\varphi|=|\sin\nu(\varphi-\varphi_j)|\ge\frac2\pi\nu\cdot\text{dist}$ (concavity of $\sin$ on $[0,\frac\pi2]$); on the
  $\varphi$-range of $T^\parallel$ the distance is $\ge\lambda r/2$ and $\nu\lambda r/2=nr/2$. At $\varphi_j\pm\frac{\lambda r}2$:
  $|\cos|=\sin\frac{nr}2\ge\frac{nr}\pi$. Correct.
- (e2) $\cos\frac{nr}2\ge\cos\frac\pi8>\frac12$, since $nr\le\frac{n\pi}{4(n+1)}$. Correct.
- (e3) $|a''|\le n^2\omega$ (Bernstein); with $40\sqrt2n^2\omega r\le\beta\le|a'(\vartheta_i)|$:
  $|a'(\theta)|\ge(1-\frac1{80\sqrt2})|a'(\vartheta_i)|$ for $|\theta-\vartheta_i|\le\frac r2$, and
  $|a(\vartheta_i\pm\frac r2)|\ge(1-\frac1{160\sqrt2})\frac{\beta r}2=0.4978\,\beta r\ge0.495\,\beta r$. Correct.
- (e4) Neighbours are at chart distance $\ge\min(\frac\pi{n+1/2},\frac\pi n)$ (data, and $\frac{\pi/\nu}\lambda=\frac\pi n$), and
  $4r\le\frac\pi{n+1}$, so the closed balls are pairwise disjoint. The sentence "the zero set of $F$ in $B_c$ consists of the two
  axes" needs $a\ne0$ on $[\vartheta_i-r,\vartheta_i+r]\setminus\{\vartheta_i\}$, while (e3) is stated only on the half-width
  $\frac r2$. **Fix F2 (one line):** the same estimate on the full width gives $|a'|\ge(1-\frac1{40\sqrt2})|a'(\vartheta_i)|>0$ on
  $|\theta-\vartheta_i|\le r$; and $\cos\nu\varphi$ has no zero other than $\varphi_j$ within $\lambda r<\frac\pi\nu$. (In fact Step 5
  only needs that the quadrant $R\cap B_c$ is a $(-s)$-quadrant, which already follows from $sF<0$ on $\mathrm{int}\,R$ and
  $F=\sigma_cz_1z_2+O(|z|^3)$.)

**Step 1 (parallel tubes).** $|\partial_\theta F|\ge A\frac\beta2\cdot\frac{nr}\pi$; (P1) leaves $|\partial_\theta G|\ge\frac{A\beta nr}{4\pi}$;
at the two ends $|F|\ge0.495A\beta r\frac{nr}\pi>\pi_1$ (P2) with opposite signs (by (e3) $a$ is monotone with a zero at $\vartheta_i$).
So there is exactly one zero on each normal segment; the IFT gives a $C^1$ graph. On the graph $A|a|\le\pi_1/|\cos\nu\varphi|\le\frac{\pi\pi_1}{nr}$,
hence $|\partial_\varphi G|\le\frac{\pi\pi_1}{\lambda r}+\pi_\varphi$, and the chart slope $\lambda|f'|<1$ is exactly (P3). Correct.

**Step 2 (meridian tubes).** $|\partial_\varphi F|\ge\frac{A\nu\beta_2}2$ by (T0.3), (e2); (M1); at the ends
$\cos(\nu\varphi_j\pm x)=\mp\sin\nu\varphi_j\sin x$ gives opposite signs and $|F|\ge\frac{A\beta_2nr}\pi>\pi_1$ (M2). On the graph
$|\cos\nu\varphi|\le\pi_1/(A\beta_2)$, $|a'|\le n\omega$, so $|\partial_\theta G|\le\frac{n\omega\pi_1}{\beta_2}+\pi_\theta$, and the chart
slope $|f'|/\lambda<1$ is exactly (M3). Correct.

**Step 3 (cores).** If $d_\theta,d_\varphi\ge\frac r2$: $|F|\ge A\beta_2\cdot\frac2\pi n\frac r2>\pi_1$ (M2). If exactly one of them is
$<\frac r2$, the point lies in the corresponding tube (the tube ranges are exactly the complementary ranges). If both are $<\frac r2$, the
chart distance to the nearest corner is $<r/\sqrt2$. So $Z(G)\cap R_{ij}\subset\bigcup T\cup\bigcup B$. Correct.

**Step 4 (matching, ratios $\lambda=2$ and $28$).** In the chart at $c$ (taken with $s_c=+1$, which does not change the ball) the parallel
arc is $z_1=\tilde f(z_2)$, $z_2\in[\frac r2,\frac\pi n-\frac r2]$, with $|\tilde f|<\frac r2$ and $|\tilde f'|=\lambda|f'|<1$. Then
$\frac{d}{dz_2}|z|^2=2(z_2+\tilde f\tilde f')>2(z_2-\frac r2)\ge0$, and symmetrically the chart distance to $c^+=(0,\frac\pi n)$ is strictly
decreasing. The ball $B_{c^+}$ is the disc of radius $r$ about $(0,\frac\pi n)$ in the same chart (same ratio $\lambda$). Values:
$|z|^2<\frac{r^2}2$ at $z_2=\frac r2$; $|z|\ge\frac\pi{2n}\ge2r$ at the midpoint. Hence exactly one hit of $\partial B_c$ (before the
midpoint), exactly one hit of $\partial B_{c^+}$ (after it), and $\sigma_e$ is a single compact arc, with endpoints in
$\mathrm{int}\,T_e$ (since at the hit $z_2>\frac r2$ and $|\tilde f|<\frac r2$). The hit point has $|z_1|<\frac r2=\frac{|z|}2$, i.e. angle
$<\frac\pi6$ from the half-axis of this edge; the other three Lemma D(b) points are at angle $\ge\frac\pi2-0.13>\frac\pi6$ from it, so the hit
is the Lemma D(b) point of this half-axis. For meridian tubes the same computation runs in $z_1\in[\frac r2,\ell-\frac r2]$ with
$|\tilde f'|=|f'|/\lambda<1$ and $\ell/2>2r$. This is where the two ratios enter: (P3) bounds the slope $\lambda|f'|$ and (M3) the slope
$|f'|/\lambda$, both in chart units, which is what the monotonicity of $|z|^2$ needs. Correct for $\lambda=2$ and $\lambda=28$ alike
(nothing else depends on $\lambda$ except through (P3), (M3), (e1), (e2), which use $\nu\lambda=n$).

**Step 5 (pairing, Jordan curve, open-and-closed, distinct cells).** I checked each claim.
- *Pairing.* Two disjoint arcs in $\bar B_c$ with endpoints the four boundary points in cyclic order pair consecutive points (a crossing
  pairing would force an intersection, by the Jordan curve theorem in the disc). An arc cutting off an $s$-quadrant would separate $y$ from
  $-y$ ($y=r(1,s)/\sqrt2$, which lies in an $s$-quadrant since $s\,y_1y_2>0$), while the diagonal $\Lambda\subset\{sG>0\}$ joins them; so both
  arcs cut off $(-s)$-quadrants. The diagonal estimate is in the proof of Lemma D(c) (re-checked in §1). Correct.
- *Boundary rows.* At $c_{1j}$ (and $c_{Kj}$) one half-axis has no tube. This is harmless: $\Gamma_R$ only uses the two edges of $R$ at each
  corner, and the openness argument at points of $A_c$ removes the other arc $A'_c$ wherever it goes. Correct (not stated, not needed).
- *Jordan curve.* 8 simple arcs glued cyclically ($A_{c_1},\sigma_{e_1},A_{c_2},\dots$). Disjointness away from the gluing points:
  $\sigma_e\subset\mathrm{int}\,T_e$ and $\mathrm{int}\,T_e$ meets no closed ball other than those of its two end corners (other balls are at
  chart distance $>4r-\frac r2$ in $\theta$ or $\ge\frac\pi n$ in the chart $\varphi$-direction); $\sigma_e\cap\bar B_c=\{x_{c,e}\}$ by Step 4;
  perpendicular tubes at $c$ meet only on $\{|z_1|=|z_2|=\frac r2\}\subset B_c$; opposite tubes are disjoint ($\ell>4r$, resp. $\frac\pi\nu>\lambda r$);
  the closed balls are disjoint. Correct.
- *Open in $Z(G)$.* The three neighbourhoods ($\mathrm{int}\,T_e\setminus\bigcup\bar B$; $B_c\setminus A'_c$; a small disc in $\mathrm{int}\,T_e$
  avoiding $A'_c$ and the other balls) cover every point of $\Gamma_R$ (a point of $\sigma_e$ other than its endpoints lies on no $\partial B$,
  by the previous item; a point of $A_c$ is in $B_c$ or is an endpoint). In each, $Z(G)\cap V\subset\Gamma_R$ follows from item 2 and Lemma
  D(c) ($Z(G)\cap\bar B_c=A_c\sqcup A'_c$). Correct.
- *Closed and connected.* $\Gamma_R$ is compact and connected (a Jordan curve). A connected, open and closed subset of $Z(G)$ is a component;
  hence no other point of $Z(G)$ touches it. Correct.
- *Distinct cells.* Adjacent cells have opposite signs of $F$ ($a$ has simple zeros, $\cos\nu\varphi$ simple zeros), so two $(-s)$-cells share
  no edge. The mid-edge point of $\sigma_e$ lies in no other tube (adjacent parallel tubes of a row are separated by the balls) and in no
  ball, so it is not in $\Gamma_{R'}$; two components that differ are disjoint. Correct.
- *Count per row.* On row $i$ the sign of $a$ is constant (no zero of $a$ in $(\vartheta_i,\vartheta_{i+1})$ by the data), and
  $\cos\nu\varphi$ alternates over the $2\nu$ columns: exactly $\nu$ cells with $sF<0$. Correct.

**Global hypotheses actually used.** Only data in a neighbourhood of each $\bar R$ (balls, tubes, cores). In particular nothing is assumed
about $Z(G)$ outside $\Omega$, and none is needed: the clopen argument is local.

Verdict §3: **VALID WITH FIXES** (F2: extend (e3) to the full ball width, one line; purely expository).

## 4. Part (a): the band ($n\in28\mathbb N$, $n\ge1008$)

**Data.** $A=1$, $a=p_n^m$, $\nu=m$, $\lambda=n/m=2$, $K=m$, $\beta=\beta_*$, $\beta_2=\frac{1-1/2\pi}\pi\beta_*r_b$, $\pi_1=\varepsilon+t\omega$,
$\pi_\theta=\pi_\varphi=n\pi_1$, $s=+1$. Structural data: $\sup_{\mathbb R}|p_n^m|\le\omega$ (addition theorem, $\omega^2=\frac{2n+1}2$), simple
zeros with $|p'(\tau_i)|\ge\beta_*$ (P$^*$.3), spacing (Fact Z, $\mu=m\ge1$), $\sin\tau_i>\frac{\sqrt{n^2-1}}{2n+1}\ge\frac{n-1}{2n}$ (the last
step is $4n^2+3n+1\ge0$ after squaring). Correct.

**(T0.4) and $\|P_{\rm band}\|_{C^1}\le2n^{-5}$.** $P_{\rm band}\in\mathcal H_n$, $\|E\|_\infty\le1$, $\|h\|_\infty\le\omega$, so $|P|\le\pi_1$ and,
by Bernstein on great circles, $|\partial_\theta P|,|\partial_\varphi P|\le n\pi_1$ everywhere; $(n+1)(n^{-6}+2^{-n}n^{-10}\omega)\le2n^{-5}$.
Correct; no hidden constant.

**(T0.1) Lemma D at the band crossings**, re-derived in the chart $z=(\theta-\tau_i,\pm(\varphi-\varphi_j)/2)$:
- (D1) $Mr_b=2\sqrt2n^3\omega\cdot\beta_*/(40\sqrt2n^2\omega)=n\beta_*/20\le\sigma/20$: identity. Correct.
- (D2) chart Hessian entries $n^2\pi_1$, $2n^2\pi_1$, $4n^2\pi_1$ (each $\partial_{z_2}$ costs a factor 2), Frobenius $5n^2\pi_1\le8n^2\pi_1$.
  Correct.
- (D3) The essential point is that $\gamma$ is bounded by a multiple of $E(p)=\sin^n\tau_i$, which can be as small as $2^{-n}/4$; otherwise
  (D5) would fail. The text achieves this: $|\partial_\theta E|\le\frac n{\sin\theta}\sin^n\theta\le\frac n{0.49}V_bE(p)$ (on $B_p$,
  $\sin\theta>0.49$, and $\sin^n\theta/\sin^n\tau_i\le e^{nr_b\cot(\arcsin0.49)}\le V_b$); $|\partial_{z_2}E|\le2n\sin^n\theta\cdot n|\varphi-\varphi_j|$
  since $\sin n\varphi_j=0$; and the $th$ term $3tn\omega$ equals at most $12n^{-4}\omega\cdot\varepsilon nE(p)$ precisely because
  $t=4n^{-4}\varepsilon\cdot2^{-n}/4\le4n^{-4}\varepsilon E(p)$. Correct.
- (D4) $\pi_0\le\varepsilon E(p)+t\omega\le\frac98\varepsilon E(p)$; (D5) $\pi_0\ge\frac78\varepsilon E(p)$, and $8\gamma^2/\sigma\le\frac78\varepsilon E(p)$
  reduces to $64\varepsilon ng_b^2\le7\beta_*$ (using $E(p)\le1$ once). Correct.
- Sign $P_{\rm band}(p)>0$, so $s=+1$: the cells with $Y<0$ are the ones encircled. Correct.

**(T0.2), (T0.3), (T0.5).** $40\sqrt2n^2\omega r_b=\beta_*$ (definition); P$^*$.4 gives (T0.3); the six domination conditions are the
specialisations of (P1)–(M3) with $A=1$, $\nu=m$, $\lambda=2$ (I re-derived each: e.g. (M1) $2n\pi_1\le m\beta_2/2$ is $8\pi_1\le\beta_2$).

**Numbers (independent, `constants_indep.txt`).** At $n=1008$: $\beta_*=65.9334$, $r_b=3.6122\cdot10^{-8}$, $\beta_2=6.3744\cdot10^{-7}$,
$\pi_1=9.5332\cdot10^{-19}$, $g_b=2.0023$, $V_b=1.0000632$. Lower bounds (L1) $3.821\cdot10^{-4}$, (L2) $1.606\cdot10^{-4}$, (L3)
$7.388\cdot10^{-12}$, long sides $1.366\cdot10^{-11}$: all four match the text. Ratios LHS/RHS at $n=1008$: (D2) $1.46\cdot10^{-15}$ (with the
Frobenius $5n^2\pi_1$; $2.33\cdot10^{-15}$ with the text's $8n^2\pi_1$), (D3) $1.6\cdot10^{-11}$, (D4) $2.47\cdot10^{-7}$, (D5)
$5.34\cdot10^{-16}$ (my script uses $\sin\theta\ge0.4995-r_b$; with the text's $0.49$ the constructor's $5.55\cdot10^{-16}$ is reproduced),
(P1) $5.0\cdot10^{-12}$, (P2) $7.0\cdot10^{-8}$, (P3) $4.3\cdot10^{-7}$, (M1) $1.2\cdot10^{-11}$, (M2) $1.3\cdot10^{-7}$, (M3)
$2.98\cdot10^{-4}$, (H0) $4.6\cdot10^{-5}$, (S1) window $6.7\cdot10^{-10}$ (my form $t\omega/(\varepsilon E/8)$). **Every condition was evaluated
at every $n\in28\mathbb N$ with $1008\le n\le2\cdot10^6$ (71 393 values) and at $n=10^8,10^{12}$: all hold, and for every decaying condition
the maximum over $n$ is attained at $n=1008$.** The identity (D1) is exact; $r_bn^{11/6}=0.01159$. The monotonicity argument of the text
(power of $n$ times non-increasing factors times a factor in $[0.999,1]$) is correct, and the exhaustive check agrees with it.

**IFT/monotonicity.** Steps 1–2 of T0 (one zero per normal segment, IFT, slopes $<1$ in chart units) apply verbatim. The
"monotonicity" in the task (strict monotonicity of $|z|^2$ along tube arcs) is Step 4 of T0; it holds here with $\lambda=2$.

**Count.** Rows $1\le i\le m-1$, $2m$ columns, $m$ cells with $Y<0$ per row: $m(m-1)$. Correct.

Verdict §4: **VALID.**

## 5. Part (b): the caps

**Standing conditions.** (C0) $r_c\le\eta/2$, (C1) $\kappa_h\le\frac12$, (C2) $I_n\ne\emptyset$; then $\Omega_c\subset\{\arcsin\mu'+\frac\eta2\le\theta<0.1\}$
and $1/s_c\le28$ with $s_c=\sin(\theta_a-r_c)$. Correct.

**§5.1, $P_{\rm cap}$ and its sign.**
- $S''=-\sigma'>0$ ($\sigma$ is decreasing), so $S$ lies above its tangent at $\theta_1$; on $\Omega_c$, $\theta_1-\theta\ge n^{-1/2}-r_c>0$, so
  $e^{-nS}\le X=2^{-n}e^{-\sigma_1(\sqrt n-nr_c)}$. Correct.
- $|Y|\le p_n^m\le\sqrt{\frac{2n+1}{4\sin\theta}}e^{\Delta_n}e^{-nS}$ (Lemma A$^*$; $\Omega_c\subset[\arcsin\mu',\theta_c]$). Correct.
- $\sin^n\theta\le2^{-n}e^{-nS(\theta)}$: recalled in §1 of the text with the derivative of $\log\frac1{\sin\theta}-S(\theta)$, which is
  $(\sqrt{1-4\sin^2\theta}-2\cos\theta)/(2\sin\theta)<0$, and its value $\log2$ at $\frac\pi6$. Re-derived; equivalently
  $\sqrt{\frac1{4\sin^2u}-1}\le\cot u$ (i.e. $\frac14\le1$) gives $S(\theta)\le\log\frac1{2\sin\theta}$. Correct.
- $|\partial_\theta P_{\rm cap}|\le\frac{n+5}{2\mu'}\pi_1^c$ needs $(n+5)\sqrt{\frac{2n+1}{4\mu'}}e^{\Delta_n}\ge2n$ (true by a factor $>100$);
  $|\partial_\varphi P_{\rm cap}|\le n\pi_1^c$. Correct.
- Size: $|P_{\rm cap}|+|\nabla P_{\rm cap}|\le(1+n+14(n+5))\pi_1^c\le57n^{3/2}e^{\Delta_n}2^{-n}e^{-\sigma_1(\sqrt n-nr_c)}$; I checked
  $(15n+71)\sqrt{14n+7}/n^{3/2}=56.40$ at $n=1008$, decreasing to $15\sqrt{14}=56.12$. So $P_{\rm cap}$ is of order $n^{3/2}e^{-nS}$, as stated.
- Sign: $P_{\rm cap}(q)=-(p_n^m(\vartheta_i)+\varepsilon\sin^n\vartheta_i)<0$ at every cap crossing, in both caps (S2). Correct.

**§5.2, Lemma D at the cap crossings (ratio 28).** Re-derived: $V_c=e^{r_c(n+4)/s_c}$ dominates both $e^{r_c(n+4)/(2s_c)}$ (Lemma A(ii)) and
$e^{nr_c/s_c}$ ($|\partial_\theta\log\sin^n|\le n/s_c$). The gradient at the crossing has no $z_2$-component ($\sin m\varphi'_j=\sin n\varphi'_j=0$)
and grows linearly, which gives the $784n^2r_c$ term ($784=28^2$: one factor 28 from $\partial_{z_2}=28\partial_\varphi$, one from
$|\varphi-\varphi'_j|<28r_c$). Hessian entries: $\frac{(n+2)^2}{s_c^2}$ (Lemma A$''$ and $|(\sin^n)''|\le\frac{n^2}{\sin^2}\sin^n$, which is
$(n-1)\cos^2+\sin^2\le n$), $\frac{28(n+2)^2}{s_c}$ (uses $\frac{m(n+4)}2\le(n+2)^2$), $784n^2$, all times $V_c\pi_0$; with $1/s_c\le28$ each is
$\le784(n+2)^2V_c\pi_0$ and the row-sum bound gives $1568(n+2)^2V_c\pi_0$. (D1c) identity; (D2c)–(D5c) reduce as stated, using
$\pi_0\le\pi_1^c$ and $\sigma\ge\sigma'_*=tn\beta'_*$. Correct.

**§5.3 and §5.4 (constants and $N_0(\eta)$).** Recomputed independently: for $\eta=0.01,0.005,0.002,0.001$ I get $c_0(\frac1{28},\eta)=0.0009807,
0.0010443,0.0010722,0.0010785$; $q=0.3894,0.2304,0.1032,0.0537$; $q_2=0.2304,0.1265,0.0537,0.0274$; $N_0=1008,1008,2268,6188$ (first $n$
from which **all** conditions hold for every $n\in28\mathbb N$ up to $2\cdot10^6$); at $N_0$: $r_c=1.944,1.496,0.2966,0.04748\cdot10^{-7}$,
$\kappa_h=0.1256,0.3088,0.4961,0.4987$, $\Delta_{N_0}=0.5603,0.5603,0.5562,0.5533$. Largest Lemma D/domination ratio at $N_0$ (always (M3c)):
$2.1\cdot10^{-26}$, $1.0\cdot10^{-25}$, $2.2\cdot10^{-55}$, $8.3\cdot10^{-118}$. All agree with the table of §5.4. The binding condition is
indeed (C1) $\kappa_h\le\frac12$ (ratio $0.992$, $0.997$ at $N_0$ for $\eta=0.002,0.001$). The remark that (C1) can be relaxed to $\kappa_h<1$
is correct (it only enters through $\beta_2^c\propto1-\kappa_h$ and the row count, which needs $\kappa<1$); not needed.
At large $n$ the only non-decaying conditions are "$\theta_{\rm top}<0.1$" (ratio $\to\theta_1/0.1=0.9706$) and (C2) (ratio
$\to\theta_a/\theta_1$); both hold for all $n\ge N_0$.

**Notation clash (cosmetic).** In §5.2 $s_c$ denotes $\sin(\theta_a-r_c)$, while in §3 $s_c$ is the sign of the chart. No formula mixes them.
Suggest renaming one (e.g. $\underline s:=\sin(\theta_a-r_c)$).

**§5.5, southern cap.** $Y\circ\iota=Y$ ($n-m=m$ even), $E\circ\iota=E$, $h\circ\iota=(-1)^{n-m'}h$; for $n=2268$, $m'=81$ is odd, so the
minus sign does occur. The proof handles it with $a=\pm p_h$ (Lemmas B, P$_h$ are sign-blind), and the crossing sign is still $s=-1$ because it
comes from $P_{\rm cap}$, which is $\iota$-invariant. Per row the $m'$ cells with $\pm h>0$ are shifted by one column; the count is unchanged.
Correct.

Verdict §5: **VALID** (one cosmetic remark: the $s_c$ notation clash).

**Statement vs proof.** I compared the statement of Lemma T (§1 of the text) item by item with what §§3–5 prove: tube shapes ($\lambda r/2=r_b$,
resp. $14r_c$), the four lower bounds, the slopes in $\varphi$-units ($<\frac12$, $<2$; $<\frac1{28}$, $<28$; all $<1$ in chart units), Lemma D at
all crossings with the stated signs, the matching, the components and the counts $m(m-1)$ and $m'(\rho_n-1)$ per cap. Everything stated is
proved. The recalled (S1) uses $t\sqrt{n+1}$, slightly stronger than the $t\omega$ needed.

## 6. Proposition C and Theorem 4

**Proposition C.**
- Item 1: band curves lie in $\{\theta\ge\tau_1-r_b\}$, and $\tau_1>\theta_c\ge\arcsin0.4995=0.5230$, so in $\{0.52<\theta<\pi-0.52\}$; cap curves
  in $[\theta_a-r_c,\theta_{\rm top}]\subset(0,0.1)$ and its mirror image. Disjoint ranges, so all certified curves are distinct components.
  Correct.
- Item 2: Lemma P(ii)(a) on $I_n$ ($\kappa<1$ makes $\psi$ increasing; $Q$ is increasing in $\theta$ on $(0,\frac\pi2)$, so
  $\int|Q'|/4Q=\frac14\log\frac{Q(b)}{Q(a)}$); $Q\ge n^2q(\theta)$ since $(n+\frac12)^2\ge n^2$ and $m'^2-\frac14\le m'^2$; the cut at
  $\theta_1-n^{-1/2}$ costs at most $n\cdot n^{-1/2}$; $Q(b)/Q(a)\le(1+\frac1{2n})^2/q\le(1+\frac1n)^2/q$. Correct.
- Item 3: $m(m-1)=\frac{n^2}4-\frac n2$, $2m'=\frac n{14}$, $\frac n2+\frac n7=\frac{9n}{14}$. Correct. The script's table rounds $\rho_n$ down;
  since $\rho_n$ is an integer the ceiling of the bound is legitimate (the text uses it only in the $n=2268$ instance, and says so).

**$\rho_n$, proved vs actual** (actual = number of zeros of $p_h$ in $I_n$, `ferrers_indep.txt`): $n=1008$: $\ge3.51$ vs $6$ ($\eta=0.005$);
$n=2016$: $\ge14.07$ vs $16$; $n=2268$: $\ge17.70$ vs $20$ ($\eta=0.002$). The proved bounds hold. Along the meridian $\varphi=\pi/m'$, $g$
changes sign 11 times in the north cap at $n=1008$ (from $\theta=0.0421$ to $0.0817$; $th$ dominates $Y$ up to $\theta\approx0.0845$), so the
cut $\theta_1-n^{-1/2}=0.0656$ loses about half of the actual cap rows at this $n$; at $n=2268$ it is 31 sign changes against 20 rows used
(`spot_meridian.txt`). This is a loss, not an error.

**Theorem 4.** $g$ depends on $n$ only (not on $\eta$), so for each fixed $\eta$ the bound of Proposition C holds for all large $n\in28\mathbb N$.
$c_N=\limsup_n n^{-2}\max_{\mathcal H_n}N\ge\liminf_{n\in28\mathbb N}n^{-2}N(g)\ge\frac14+\frac{I(\eta)}{14\pi}$ (the right-hand side of Proposition C
divided by $n^2$ converges). Then $\eta\downarrow0$ by monotone convergence. $\frac{I(0)}{14\pi}=\frac{2\mu'}\pi I(0)$ with $2\mu'=\frac1{14}$.
Quantifiers in order. **$c_0(\frac1{28})=0.00108207226$** (mpmath quadrature with an endpoint-safe integrand, 15 digits), so
$\frac14+c_0=0.2510820723$. Correct. The scope (proof for $k=7$ only) is stated honestly in the text.

**Explicit instances.** $n=2268$, $\eta=0.002$: $N(g)\ge1134\cdot1133+162\cdot17=1\,287\,576$ vs $m(m+1)=1\,287\,090$ (recomputed). Also
$n=2128$, $\eta=0.005$: $\rho_n\ge15.31$, so $\rho_n\ge16$, and $N(g)\ge1\,131\,032+152\cdot15=1\,133\,312>m(m+1)=1\,133\,160$. This is the smallest
$n\in28\mathbb N$ I found with a proved count above $m(m+1)$ (scanning $\eta\in\{0.01,0.005,0.002,0.001\}$). With $\eta=0.005$ the proved count
exceeds $m(m+1)$ for every $n\in28\mathbb N$ from $2128$ to $2\cdot10^5$ (checked), and beyond because the bound on $\rho_n$ increases with $n$.

**Consequence for Leydold's conjecture.** Leydold's thesis (1993), Theorem 1 (p. 63) gives nonsingular harmonics of degree $2k$ with
$k^2+k+1$ nodal domains, and the Remark on p. 66 conjectures that this is maximal for nonsingular harmonics of even degree (as recorded
in `audit_hostile.md`). Every certified $\Gamma_R$ is a regular closed curve (Lemma D: $\nabla G\ne0$ on $Z(G)\cap\bar B$; tubes: $\partial_\nu G\ne0$),
so it persists under small perturbations, and nonsingular harmonics are dense. Hence at $n=2268$ there is a nonsingular $g'$ with at least
$1\,287\,576$ nodal curves, i.e. at least $1\,287\,577$ nodal domains, $>k^2+k+1=1\,287\,091$ ($k=1134$). If Lemma T is right, the conjecture
is false for these degrees (and for all large $n\in28\mathbb N$).

Verdict §6: Proposition C **VALID**; Theorem 4 **VALID** (given §§1–5).

## 7. Numerical tests [numerical; evidence only]

All scripts in `code_hostile_lemmaT/`, written from scratch (none imports the constructor's code), run at `nice -n 10` with one
thread each, at most two at a time.

**7.1 Constants** (`constants_indep.py` → `constants_indep.txt`). mpmath: $\theta_1=0.0970632485134102$ (root of $S=\log2$, bracketing
solver), $\sin\theta_1=0.0969109103787$, $\sigma_1=5.0615392251$, $\arcsin\frac1{28}=0.0357218823981$, $c_0(\frac1{28})=0.00108207226169433$.
The two closed-form integrals of Lemma A$^*$ agree with quadrature to 15 digits. All band and cap conditions, as log-ratios, for every
$n\in28\mathbb N$ in $[1008,2\cdot10^6]$ and at $10^8,10^{12}$ (§4, §5). Every constant in the text that I recomputed agrees (to the printed digits)
except the explained (D2)/(D5) variants in §4.

**7.2 One-dimensional claims vs the actual Ferrers functions** (`ferrers_indep.py` → `ferrers_indep.txt`; own log-scaled recursion;
validated by $\int p^2\sin\theta=1$ to $10^{-12}$ and by the closed-form equatorial value to $10^{-12}$). $n=1008,2016,2268$:

| quantity | $n=1008$ | $n=2016$ | $n=2268$ | claim |
|---|---|---|---|---|
| zeros of $p_n^m$ | 504 | 1008 | 1134 | $=m$ |
| min zero spacing $\times(n+\frac12)/\pi$ | 1.155 | 1.155 | 1.155 | $\ge1$ (Fact Z) |
| $\min_i\lvert p'(\tau_i)\rvert/\beta_*$ | 8.15 | 9.22 | 9.42 | $\ge1$ (P$^*$.3) |
| $Q(\tau_1)^{3/2}/(\frac\pi2(n^2-1))$ | 7.49 | 7.63 | 7.65 | $\ge1$ (P$^*$.1) |
| $\min\lvert p\rvert$ on meridian ranges $/\beta_2$ | 15.2 | 17.2 | 17.6 | $\ge1$ (P$^*$.4) |
| $F(\pi/2)$, $\mu=m$ / $m'$ | 0.735 / 0.637 | 0.735 / 0.637 | 0.735 / 0.637 | $\ge1/\pi$ |
| $\max[\log p-\log\text{(A}^*\text{ bound)}]$ on $[\arcsin\mu',\theta_c]$ | $-3.91$ | $-4.25$ | $-4.30$ | $\le0$ |
| $\max\lvert p'/p\rvert/\frac{n+4}{2\sin\theta}$ on $[0.001,0.1]$ | 0.99605 | 0.99802 | 0.99824 | $\le1$ (A(ii)) |
| $\max\lvert p''/p\rvert/\frac{(n+2)^2}{4\sin^2\theta}$ on $[0.001,0.1]$ | 0.99406 | 0.99702 | 0.99735 | $\le1$ (A$''$) |
| zeros of $p_h$ in $I_n$ (proved $\rho_n\ge$) | 6 ($3.51$) | 16 ($14.07$) | 20 ($17.70$, $\eta=0.002$) | |
| $\min\lvert p_h'\rvert$ at those zeros $/\beta'_*$ | 10.5 | 10.2 | 14.5 | $\ge1$ (P$_h$.2) |
| $\min\lvert p_h\rvert$ on meridian ranges $/\beta_2^c$ | 32.2 | 25.5 | 62.5 | $\ge1$ (P$_h$.3) |
| $\max_{\Omega_c}\lvert P_{\rm cap}\rvert/t$ (actual) vs $\pi_1^c/t$ | $10^{-54.9}$ vs $10^{-37.4}$ | $10^{-79.6}$ vs $10^{-63.2}$ | $10^{-85.0}$ vs $10^{-68.6}$ | actual $\le$ bound |

(cap rows: $\eta=0.005$ for $n=1008,2016$; $\eta=0.002$ for $n=2268$.) Every proved bound holds for the actual functions. Lemmas A(ii) and A$''$
are within $0.2$–$0.6\%$ of sharp. Their proofs are correct (§1, §2), and in any case a constant-factor loss there would be absorbed: they enter
only the cap derivative bounds and $V_c=1+O(n^{-1/2})$, and the cap conditions have margins below $10^{-25}$.

**7.3 High-precision 2D spot checks of the actual $g$ at $n=1008$** (`spot2d.py` → `spot2d_n1008.txt`; mpmath, 430 digits for the band,
140 for the caps). These test the *conclusions* of Lemma D and of T0 items 2–3 for the actual $g=Y+\varepsilon E+th$, with
$\varepsilon=n^{-6}$, $t=2^{-n}n^{-10}$.
- Band crossings $i\in\{1,2,252,503,504\}$ (the first and last two rows border the caustic, where $P(c)=7.5\cdot10^{-311}$ is smallest;
  $i=252$ is next to the equator, $P(c)=9.5\cdot10^{-19}$), $j\in\{0,7,1007\}$: 15 crossings.
- Cap crossings ($\eta=0.005$), the first and last zero of $p_h$ in $I_n$ ($\vartheta_1=0.0420914$, $\vartheta_6=0.0637081$),
  $j\in\{0,1,71\}$: 6 crossings, $P(c)/t=-3.7\cdot10^{-152}$ and $-6.7\cdot10^{-62}$.
- At every one of the 21 crossings: Newton finds a critical point $z_*$ with $|z_*|/r$ between $6\cdot10^{-306}$ and $6\cdot10^{-17}$; $g(z_*)/P(c)=1.000$;
  the sign of $g(z_*)$ is $s$ ($+1$ band, $-1$ caps); the Hessian is indefinite (a saddle). On $\partial B$ (720 angles) $g$ has exactly 4 sign
  changes, each between the two samples adjacent to a half-axis (resolution $0.009$ rad; Lemma D(b) allows $0.13$). On the diagonal joining
  the two $s$-quadrants, $sg>0$ at all 201 points; on the other diagonal $g$ changes sign twice (the two cut-off $(-s)$-quadrants).
- Mid-edge normal segments of the parallel and the meridian tube at $j=0$ for every tested row (except the last, which has no meridian tube):
  exactly one sign change each (101 points).

**Same test at $n=2268$, the explicit counterexample instance** (`spot2d_n2268.txt`; 763 digits, $\eta=0.002$). Band crossings
$i\in\{1,2,567,1133,1134\}$, $j\in\{0,7,2267\}$, with $P(c)=1.3\cdot10^{-688}$ at the caustic rows and $7.3\cdot10^{-21}$ next to the equator. Cap
crossings in the first and the last of the 20 rows in $I_n$ ($\vartheta_1=0.0393595$, $\vartheta_{20}=0.0747508$), $j\in\{0,1,161\}$, with
$P(c)/t=-2.9\cdot10^{-408}$ and $-3.4\cdot10^{-94}$. All 21 crossings and all tube segments pass every test listed above. (Where $|z_*|/r$ is
below $10^{-308}$ the script prints $0.0$; this is double-precision underflow of the printout only, and $g(z_*)/P(c)=1.000$ confirms the location.)

**7.4 Cap rows along a meridian** (`spot_meridian.py` → `spot_meridian.txt`). On $\varphi=\pi/m'$ (centre of an $h$-column), $g=p_n^m-\varepsilon\sin^n\theta-tp_h$.
At $n=1008$, $g$ has 11 sign changes for $\theta\in[0.002,0.5]$, all in $[0.0421,0.0817]$, and $t|p_h|>p_n^m$ up to $\theta\approx0.0845$.
The proof uses only the zeros in $I_n=[0.0407,0.0656]$ (6 of them; proved $\ge4$). At $n=2268$: 31 sign changes, in $[0.0394,0.0907]$, with
$t|p_h|>p_n^m$ up to $\theta\approx0.0907$ (the last sign change is the edge of the dominance region); the proof uses the 20 zeros in
$I_n=[0.0377,0.0761]$ (proved $\ge18$). So the certified cap rows are a conservative subset of the rows that are actually there.

**7.5 What cannot be tested.** A complete count of the components of $Z(g)$ at any admissible $n$ is out of reach. Near a crossing the two
branches of $Z(g)$ are at distance $\approx2\sqrt{2\pi_0/\sigma}$. At $n=1008$ this is $3\cdot10^{-158}$ at the caustic rows and $3\cdot10^{-12}$
near the equator, with $5\cdot10^5$ band crossings. A grid count would need resolution below these numbers on the whole sphere. A crossing-by-crossing
certification at 430 digits would take of the order of a month of CPU time, and it would replicate the proof's own structure. Below
$n\approx270$ the window $I_n$ is empty, so the cap mechanism certifies nothing, and a small-$n$ count could only test the band, which is the
classical mechanism (and gives fewer components than EJN). So the global conclusion rests on the proof. The numerics confirm every
quantitative input (7.1, 7.2) and the local conclusions at the hardest crossings, at $n=1008$ and at $n=2268$ (7.3).

## 8. Novelty

**Earlier searches** (`audit_hostile.md`, 2026-12-08): 18 arXiv API queries; OpenAlex lists of works citing Eremenko–Jakobson–Nadirashvili
(2007), Nazarov–Sodin (2011 survey) and Leydold (1996); web searches; Leydold's thesis read in `/tmp` (Theorem 1 p. 63, Remark p. 66). Result there:
no improvement of $\frac14$ for components and no counterexample to Leydold's non-singular conjecture.

**New searches (this audit, 2026-12-08).**
- arXiv API, sorted by date: `all:"nodal domains" AND all:"spherical harmonics"` (6 hits, newest 2022, on the Nazarov–Sodin constant);
  `all:Leydold AND all:nodal` (6; the 2025 and 2026 hits concern Leydold's *hypercube* conjecture on strong nodal domains of graph eigenvectors,
  a different conjecture); `all:"nodal components" AND all:"spherical harmonics"` (2, random harmonics); `abs:"nodal domains" AND abs:sphere AND
  abs:"lower bound"` (1, 2013, arithmetic random waves); `abs:Leydold AND abs:conjecture` (2, hypercube); `abs:nodal AND abs:"spherical harmonic"
  AND abs:"maximal number"` (0); `abs:Courant AND abs:"spherical harmonics"` (2, irrelevant); `abs:"nodal lines" AND abs:"spherical harmonics"`
  (4, random); `abs:"many nodal domains"` (3, irrelevant); `all:Eremenko AND all:Jakobson AND all:Nadirashvili` (EJN itself);
  `abs:"nodal set" AND abs:"spherical harmonics" AND abs:degree` (3, 2007–2008).
- OpenAlex, works citing EJN (38), Nazarov–Sodin's 2011 survey "Random complex zeroes and random nodal lines" (37) and Leydold 1996 (43),
  newest first. The newest are a December 2026 preprint on the number of critical points of eigenfunctions on surfaces, and Badger–Jeznach
  (Ann. H. Lebesgue 2026) on nodal domains of caloric polynomials. Neither concerns the maximal number of nodal components of spherical
  harmonics. Also all 29 works since 2025-01-01 citing Nazarov–Sodin, "On the number of nodal domains of random spherical harmonics" (2009,
  205 citations): all are about random fields, random polynomials or spectral asymptotics; none about the deterministic maximum.
- Web (two queries: improvements of $n^2/4$ for the maximal number of nodal domains or components of spherical harmonics; Leydold's
  conjecture, $k^2+k+1$, counterexample). Hits: EJN; Bérard–Helffer (Stern revisited), which states Leydold's conjecture as open and says that
  Leydold constructed singular-free harmonics with about half the conjectured maximum of domains; Leydold's own abstracts. No improvement and no
  counterexample.

**Verdict on novelty: NEW AS FAR AS WE CAN TELL.** I found no published or preprint lower bound $c_N>\frac14$ for nodal components, and no
non-singular harmonic of even degree $2k$ with more than $k^2+k+1$ nodal domains. When the result is written up it must cite Leydold's thesis
(Theorem 1, p. 63, and the Remark on p. 66), Leydold 1996, and EJN 2007, and it must state the disproof of Leydold's non-singular conjecture
explicitly.

## 9. Verdicts

| item | verdict |
|---|---|
| Frozen inputs used: (S1), (S2), Lemma A(i)–(ii), Lemma P(i)–(iii), Lemma D (incl. the diagonal estimate) | **VALID** |
| Lemma B (Bernstein in coordinates, $\sup\lvert p_n^\mu\rvert\le\omega$) | **VALID** |
| Fact Z (zero spacing) | **VALID WITH FIXES** — F1 |
| Lemma A$^*$ (explicit forbidden-zone decay, $\Delta_n$) | **VALID** |
| Lemma A$''$ | **VALID** |
| Lemma P$^*$ | **VALID** (cosmetic C1) |
| Lemma P$_h$ | **VALID** |
| Lemma T0: Jordan curve, open-and-closed component, nothing else touching, distinct cells disjoint, matching via Lemma D(b) with $\lambda=2$, $28$ | **VALID WITH FIXES** — F2 |
| Part (a) band: data, $\lVert P_{\rm band}\rVert_{C^1}\le2n^{-5}$, Lemma D, lower bounds, IFT/slopes, all $n\in28\mathbb N$, $n\ge1008$ | **VALID** |
| Part (b) caps: $P_{\rm cap}=O(n^{3/2}e^{-nS})$ and its sign, $r_c,\kappa_h,\beta_2^c,\pi_1^c$, $N_0(\eta)$, southern cap | **VALID** (cosmetic C2) |
| Proposition C ($N(g)\ge m(m-1)+2m'(\rho_n-1)^+$, bound on $\rho_n$) | **VALID** |
| Theorem 4 ($\eta\downarrow0$; $c_0(\frac1{28})=0.0010821$) | **VALID** |
| Novelty | **NEW AS FAR AS WE CAN TELL** |

**Fixes (all minor, fully specified).**
- **F1.** Fact Z: replace "for every $\mu$" by "for every $\mu\ge1$" (the proof needs $Q\le(n+\frac12)^2$, i.e. $\mu\ge\frac12$; false for $\mu=0$).
- **F2.** Lemma T0, (e4): add "by the estimate of (e3) on $|\theta-\vartheta_i|\le r$, $|a'|\ge(1-\frac1{40\sqrt2})|a'(\vartheta_i)|>0$ there, and
  $\lambda r<\pi/\nu$", which justifies "the zero set of $F$ in $B_c$ is the two axes". (Not needed by Step 5, which only uses that
  $R\cap B_c$ is a $(-s)$-quadrant.)
- **C1** (cosmetic). Lemma P$^*$.2: "$n$ even" should read "$m$ even (true for $n\in28\mathbb N$)"; for $m$ odd, $p(\pi-\theta)=-p(\theta)$, with
  the same conclusions.
- **C2** (cosmetic). §5.2 uses $s_c$ for $\sin(\theta_a-r_c)$, clashing with the chart sign $s_c$ of §3; rename.
- **C3** (cosmetic). Use one rounding convention for $\rho_n$ (the script floors, the $n=2268$ instance uses the ceiling; both are legitimate).

**Hidden $o(1)$ terms or constants.** None found. Every constant is explicit: $\Delta_n$ (Lemma A$^*$), $n\ge41$ (P$^*$.1), $\kappa_h$, $V_b$, $g_b$,
$V_c$, $G_1$, $1568(n+2)^2$. The only limits are $n\to\infty$ in Theorem 4 (where Proposition C is an explicit inequality for each $n\ge N_0(\eta)$)
and $\eta\downarrow0$. The monotonicity in $n$ is proved factor by factor and agrees with an exhaustive evaluation for every
$n\in28\mathbb N$ up to $2\cdot10^6$.

**Overall verdict.** Lemma T is proved: **VALID WITH FIXES** (F1, F2, both one-line and expository). Theorem 4 holds unconditionally:
$$c_N\ \ge\ \tfrac14+c_0(\tfrac1{28})\ =\ 0.2510820723\ldots,$$
and for all large $n\in28\mathbb N$ (explicitly from $n=2128$) there are harmonics of degree $n$ with more than $\frac n2(\frac n2+1)$ nodal
components. With density of non-singular harmonics and the stability of the certified curves this disproves Leydold's 1993 conjecture (thesis,
Remark p. 66) for those degrees: e.g. $n=2268$, at least $1\,287\,577>1\,287\,091=k^2+k+1$ nodal domains.

**Residual risk and recommendation.** This audit is one reader's line-by-line check, with re-derivation of every inequality and an independent
numerical recomputation. The global topology cannot be confirmed numerically at admissible $n$ (§7.5), so it rests on Lemma T0 and Lemma D,
which I checked twice. Lemmas A(ii) and A$''$ are within $0.6\%$ of sharp, but their proofs are correct and the conditions they feed have
margins below $10^{-25}$. Before the result is announced I recommend a blind reconstruction of §3 (Lemma T0) and §5.2 (Lemma D at the cap crossings) by a reader who has not seen this
proof, and a short write-up that cites Leydold's thesis and EJN.
