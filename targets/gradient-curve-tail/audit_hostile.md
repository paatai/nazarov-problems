# Hostile audit (with literature duty) — target gradient-curve-tail (P037-Q2), constructor A

Role: hostile auditor + literature check. Date: 2026-12-06. Only this file was written; no git command was run. Scratch code and
outputs are in `/tmp/gct_audit/` (not persisted; §6 describes each script in enough detail to be rewritten). At most 2 cores were used.

**Version audited.** `constructor_A.md` (34858 bytes, mtime 2026-12-06 17:59, sha256 prefix `923e1509b15df9ed`), `NOTE.md`
(sha256 prefix `ac403e3351a46c88`). `code_A/` concerns only the conditional/numerical items and was not needed. [Iva] =
`paper/gef-basins/main.tex`. NSV = Nazarov–Sodin–Volberg, GAFA 17 (2007), arXiv:math/0510654v3; every number below was checked in
`data/pdf/P037.txt` (printed numbering) against the TeX in `data/src/P037/`.

**Scope.** The [proved] items: Lemmas 2.1–2.5, Corollary 2.6, Lemma 2.7, Theorem 1 with its remarks, Proposition 3, Lemma 5.1,
Proposition 5.2 (and, in passing, the "[proved, given the $c_k$]" pinning estimate of §5). Lemma RS, Lemma SL, Cor. 3.1, Cor. 5.3,
Conjecture 4.1 and §6 are conditional, heuristic or numerical and were not audited.

## 0. Verdicts

| Claim (constructor A) | Verdict | Novelty |
|---|---|---|
| **T**: Lemma 2.1 ($m_2\{z\in B(a):\tau_z>t\}=\pi e^{-2t}$) and Lemma 2.2 ($\mathbb P(\tau_z>t)=e^{-2t}$) | **VALID** (only the attribution F3 changes) | **KNOWN**. NSV §12.2 state it, pointing to the area identity $dA/dt=-2A$ proved in NSV §8.1. The same Liouville computation is written out in CPPR Annals §4 (citing NSV §12.2), in CPPR GAFA Lemma 4.2, and in HPZ Lemma 12 and §1.4. What is new is a complete write-up of the stationary step (measurability + mass transport). |
| Lemma 2.3 ($\lambda^2\le\Delta\tau\,\Delta U$) | **VALID** | **KNOWN** (CPPR GAFA Lemma 4.1, verbatim for $d\ge5$) |
| Lemma 2.4 (terminal disc) | **VALID** | routine |
| Lemma 2.5 (Palm/Kac–Rice), Cor. 2.6 | **VALID** | **KNOWN** (standard Kac–Rice/Palm computation for GAF zeros) |
| Lemma 2.7 ($\mathbb P(\mathrm{Dep}(a_0)>K)\le14620e^{-2K}$) | **VALID** (constant recomputed: $14618.2\le14620$) | new as stated but elementary; the rate $e^{-2K}$ is sharp (numerics: $e^{2K}\mathbb P\approx5$) |
| **Theorem 1** ($\mathbb P(\ell_z>R)\le CRe^{-2R}$, $C=e^2(C_1+2)$) | **VALID WITH FIXES** F1–F3. The inequality, its proof and the constant are correct. **Remark (b) is false**: the same tools give rate $4$ (Theorem 1′, §4). | **NEW AS FAR AS WE CAN TELL** (no tail bound for $\ell_z$ in the literature, §7). It is a short combination of known tools and far from the conjectured $R^{3/2}$. |
| Window $2R-\log R-C\le\Lambda(R)\le CR^{8/5}$ | **VALID**; can be sharpened to $4R-4\log R-C\le\Lambda(R)$ (§4) | lower side new as far as we can tell; the upper side is NSV Thm 1.5 + $\ell_z\ge\lvert z-a_z\rvert$ |
| Proposition 3 (reduction) | **VALID** (remark-level fix F7) | **KNOWN technique**: the length analogue of the NSV §8.2 decomposition (also CPPR GAFA §4, $d\ge5$) |
| Lemma 5.1 (tentacle lemma, curved strip) | **VALID WITH FIXES** F5 (add $s_b\ge s_a+1$) | **KNOWN technique**: NSV Lemma 9.3 (TeX label `lemma8.2`), extended to curved strips; the flux-form proof is clean |
| Proposition 5.2 | **VALID WITH FIXES** F6 ($\ge$ vs $>$; typo in the §0 table) | routine |

**No fatal error was found.** §2 lists what was checked and how; §3 gives the fixes, each fully specified; §4 gives the
improvement that refutes Remark (b).

## 1. Conventions and citations

**1.1 Conventions.** $\nabla U=U_x+iU_y=2\partial_{\bar z}U=\overline{f'/f}-z$ is the real gradient written as a complex number, so
$|dZ/d\tau|=|\nabla U|$ and $d\ell/d\tau=|\nabla U|$ (as in NSV §12.2). The flow is the descending one, $dZ/d\tau=X=-\nabla U$, exactly NSV
§8.1 ("$dZ/dt=-\nabla U(Z(t))$"). Off the zeros $\Delta U=-2$, so $\operatorname{div}X=+2$ (NSV: "$\operatorname{div}(\nabla U)=-2$"). The
descending flow therefore *expands* area at rate 2, and each zero absorbs the flux: distributionally $\operatorname{div}X=2-2\pi\sum_a\delta_a$,
which is consistent with basins of area $\pi$. Time is the flow parameter of $X$; no rescaling occurs anywhere in §2. Near a simple
zero, $\nabla U=(z-a)/|z-a|^2+O(1)$ (NSV §8.1), so $\frac{d}{d\tau}|Z-a|^2=-2+O(|Z-a|)$. The residual time is $\frac12|Z-a|^2(1+o(1))$
and the residual length is $|Z-a|(1+o(1))$. The proofs only use the inequality $\le-1$ of [Iva, Lemma `sink`]. All signs and factors in
§2 of the constructor's file are consistent with these conventions.

**1.2 Citation check.** Every NSV reference in `constructor_A.md` and `NOTE.md` was checked.

| Where | Cited as | NSV (printed; `P037.txt` line) | Status |
|---|---|---|---|
| constructor §0, NOTE §3 | Thm 1.5, distance to the sink, $ce^{-CR^{8/5}}\le\mathbb P(\lvert z-a_z\rvert>R)\le Ce^{-cR^{8/5}}$ | Thm 1.5, l. 234 | ✔ |
| constructor §1 | Thm 1.2 (partition: basins bounded by finitely many smooth curves, area $\pi$) | Thm 1.2, l. 180 | ✔ |
| constructor Thm 1 Rem. (a); [Iva] (N3) | Thm 1.4, long gradient curve: $\mathbb P(\exists$ curve joining $\partial Q(0,R)$, $\partial Q(0,2R))\le Ce^{-cR(\log R)^{3/2}}$ | Thm 1.4, l. 218 | ✔ |
| [Iva] (N1), used through $\mathcal G$ | Lemma 7.2 (a.s. nondegenerate critical points etc.) | Lemma 7.2, l. 1380 | ✔, but Remark (a) omits it (F2) |
| NOTE §3 | Thm 1.3, two-sided diameter bound $e^{-R(\log R)^{3/2}}$ | Thm 1.3, l. 209 | ✔ |
| NOTE §3; constructor §3 Rem. (a) | Thm 4.3 ($\beta>0$, $\rho$ sufficiently large, $\log^2\rho\le M\le\rho^2$, $\gamma\subset\rho^4\mathbb D$, diam $\ge\beta\rho$, $\max_\gamma U<-M$: $\le e^{-c\rho M^{3/2}}$) | Thm 4.3, l. 681 | ✔ (Remark (a) drops "$\rho$ sufficiently large" and the strict level: F7) |
| NOTE §3 | Lemma 4.1 ($\mathbb P(\max_{\lvert z\rvert\le\rho}U>M)\le C\rho^2e^{-ce^{2M}}$) | Lemma 4.1, l. 635 | ✔ |
| NOTE §3 | Prop. 8.2 (length–area) | Prop. 8.2, l. 1563 | ✔ |
| constructor §1 (l. 69) | zero intensity $1/\pi$ [NSV §1] | TeX `intro_a.tex` l. 53 | ✔ |
| constructor §3 Rem. (a) | NSV §8.2 decomposition (first point at level $-R^\delta$, then Thm 4.3) | §8.2, TeX `section8_b.tex` l. 112–140 | ✔ |
| NOTE §3 | §9 ridge $F=z^ne^{zR^{\delta-1}-R^\delta}/\sqrt{n!}$, $n=R^2$; Lemmas 9.3, 9.5, 9.7 | TeX `section9.tex` l. 157–163; l. 1873, 1932, 2141 | ✔ |
| constructor §4, §5 | "[NSV §9] source labels `lemma8.2`, `lemma8.3`" | `lemma8.1`–`lemma8.4` = printed Lemmas 9.1, 9.3, 9.5, 9.7 | ✔; cite printed numbers (F4) |
| constructor §0 table | "NSV §12.2 assert this without proof" | §12.2 (printed p. 49 = PDF p. 51; TeX `section12.tex` l. 26–37): "one can show using Liouville's theorem that this probability *equals* $e^{-2t}$ (cf. Section 8)" | essentially ✔; the pointer to §8 should be recorded (F3) |
| the question | Question 12.2 | §12.2, TeX `section12.tex` l. 17–26 | ✔ |
| `catalog/openness/C1_random_zeros.md`, block P037-Q2 (not audited, noted for completeness) | "(NSV Thm 1.4)" for the distance lower bound | should be Thm 1.5 | ✗ (already flagged in `NOTE.md`; F8) |

## 2. Line-by-line audit of the [proved] items

### 2.1 Lemma 2.1 (Liouville)
- $\Omega_a=B(a)\setminus\{a\}$ is open and invariant in both time directions ✔.
- Backward orbit of $y\in\Omega_a$: it is bounded ($f\in\mathcal G$) and lies in $\{U\ge U(y)\}$, because $U$ increases backwards. That set is
  closed and, on bounded sets, at positive distance from $\mathcal Z_f$ ✔. So the orbit stays in a compact subset of
  $\mathbb C\setminus\mathcal Z_f$, and [Iva, Lemma `flow`(b)] gives existence for all backward time ✔. By uniqueness a non-critical
  orbit cannot reach a critical point in finite time; its backward limit (a source, or a saddle via a separatrix) is irrelevant.
- $\Phi^t:E_t(a)\to\Omega_a$ is injective and onto, since $z=\Phi^{-t}(y)$ has $\tau_z=t+\tau_y>t$ ✔. $E_t(a)$ is open (the flow domain is
  open) ✔. $\det D\Phi^t=\exp\int_0^t\operatorname{div}X=e^{2t}$ ✔. The area is $\pi$ on $\mathcal P$ (NSV Thm 1.2) ✔.
- *Saddles, sources, separatrices, zeros.* Critical points and the stable separatrices of saddles never reach $a$, so they are not in
  $\Omega_a$; they lie in $\partial B(a)$, a finite union of smooth curves and hence null ✔. Points near $a$ arrive in time
  $\approx|z-a|^2/2<t$, so $E_t(a)$ stays away from the singularity of $X$ at $a$ ✔. No exceptional set is mishandled.
- *Already in NSV.* In NSV §8.1, $A(t)=m_2(B(a)\setminus D(t))$, where $D(t)$ is the time-$t$ preimage of the disc $D(a,\varepsilon)$, satisfies
  $dA/dt=-2A$. Since $\{z\in B(a):\tau_z>t\}$ and $B(a)\setminus D(t)$ differ only by the arrival time inside $D(a,\varepsilon)$
  (about $\varepsilon^2/2$), letting $\varepsilon\to0$ gives Lemma 2.1. The constructor's proof is cleaner, but the identity is NSV's.

### 2.2 Lemma 2.2 (travel time)
- *Measurability.* $\sigma_k\uparrow\tau_z$: if $\sigma=\sup\sigma_k<\tau_z$, then $Z(\sigma)=\lim Z(\sigma_k)=a_z$, which contradicts $Z(\sigma)\notin\mathcal Z_f$ ✔.
- *Mass transport.* Measurability and $\mathbb Z[i]$-covariance of $\mu_f$ hold as in [Iva, Lemma `meas`(d)] ✔.
  $\mathbb E\mu_f(Q\times\mathbb C)=\pi e^{-2t}\,\mathbb E\#(\mathcal Z\cap Q)=e^{-2t}$ ✔. $\mathbb E\mu_f(\mathbb C\times Q)=\int_Q\mathbb P(\tau_z>t)\,dz=\mathbb P(\tau_0>t)$
  by Tonelli and $\tau_z(f)=\tau_0(T_zf)$ ✔. [Iva, Lemma `mtp`] gives equality ✔.
- *Null sets.* Points outside the basins (zeros, critical points, basin boundaries) form a null set a.s. ([Iva] (N2)), and
  $\mathbb P(0\in\mathcal Z\cup\operatorname{Crit})=0$ ✔.
- *Numerics (§5.1).* 4,000,000 independent curves from $0$, all terminated. Mean $\tau$ = 0.50015, variance 0.25018 (exact 0.5, 0.25).
  The Kolmogorov–Smirnov test against Exp(2) gives $p=0.72$. Tail z-scores are within $\pm1.5$ for $t=0.25,\dots,6$. A deterministic
  per-basin check (§5.2) gives basin areas within $0.13\%$ of $\pi$ and fractions $\{\tau>t\}$ matching $e^{-2t}$.

### 2.3 Lemma 2.3 (Cauchy–Schwarz) ✔
One line, correct. It is identical to CPPR GAFA Lemma 4.1 ($L(t^*)^2\le t^*(U(\Gamma(0))-U(\Gamma(t^*)))$, $d\ge5$).

### 2.4 Lemma 2.4 (terminal disc)
- (i) $\nabla U\cdot\overline{(z-a)}=\overline{(z-a)f'/f}-z\overline{(z-a)}=1+\overline{(z-a)g'/g}-z\overline{(z-a)}=1+e$ ✔. If $|e|\le\frac14$, then
  $\Re(1+e)\ge\frac34>\frac58\ge\frac12|1+e|$ ✔. The cone condition holds for small dyadic $\rho$ ✔.
- (ii) $\frac{d}{d\tau}|Z-a|=-\langle\nabla U,Z-a\rangle/|Z-a|\le-\frac12|\dot Z|$ ✔. The no-exit argument is correct ✔. The length after
  $\tau_1$ is at most $2|Z(\tau_1)-a|\le2\rho\le1$, using $\rho\le\frac12$ ✔. Termination: $|Z-a|$ decreases to some $r_\infty$. If
  $r_\infty>0$, the curve stays in a compact annulus where $X\ne0$, which contradicts [Iva, Lemma `flow`(b)]. So $Z\to a$ ✔.
- (iii) $\partial_rU=\langle\nabla U,z-a\rangle/r>0$ ✔.
- (iv) Let $q$ be the first point on the circle; then $U(q)\ge-\mathrm{Dep}(a)$ by definition. Lemma 2.3 on $[0,\tau_1]$ with
  $\tau_1\le\tau_z$ gives the first piece, and the rest has length at most 1 ✔. The $\max(0,\cdot)$ is consistent: if $U(z)\le-\mathrm{Dep}(a)$,
  the curve cannot reach the circle from outside, because $U$ decreases along it. So $z$ is already in the disc and $\ell_z\le1$ ✔.
- *Measurability paragraph* ✔: $1+e$ extends continuously to $z=0$ with value 1. The cone set is open ∩ relatively closed, and
  $\rho_g(0)$ and $\mathrm{Dep}_g(0)$ are Borel and phase invariant.
- *Numerics.* Out of $4\cdot10^6$ curves there are 0 violations of (iv); the largest ratio $\ell_0/(\sqrt{\tau_0(U(0)+\mathrm{Dep})_+}+1)$ is 0.818.

### 2.5 Lemma 2.5 and Corollary 2.6 (Palm)
- Step 1. $S_\varepsilon\subset D(a_i,C\varepsilon)$ because $f$ is injective near $a_i$ with $f'(a_i)\ne0$. Then
  $\int_{S_\varepsilon}|f'|^2=m_2(f(S_\varepsilon))=\pi\varepsilon^2e^{|a_i|^2}(1+o(1))$, and the weight $e^{-|w|^2}$ tends to $e^{-|a_i|^2}$ ✔.
- Step 2. With $g=T_wf$: $g(0)=f(w)e^{-|w|^2/2}$ and $g'(0)=(f'(w)-\bar wf(w))e^{-|w|^2/2}$, so $f'(w)e^{-|w|^2/2}=g'(0)+\bar wg(0)$ ✔.
  The density of $\xi_0$ at 0 is $1/\pi$ ✔. Dominated convergence applies ✔.
- Step 3 (Scheffé, uniform integrability) ✔. Step 4: finite Borel measures on a metrisable space that agree on bounded continuous
  functions are equal ✔.
- Cor. 2.6 = [Iva, Prop. `palm`] + Lemma 2.5 ✔.
- *Numerics.* The law of $\mathrm{Dep}(a_0)$ read off the flow ($4\cdot10^6$) agrees with $\mathrm{Dep}(0)$ under the Palm sample
  ($\xi_0=0$, $|\xi_1|^2\sim\Gamma(2,1)$; $2\cdot10^6$). Two-sample KS $p=0.756$; table in §5.4.

### 2.6 Lemma 2.7 (depth tail)
Each step was recomputed:
- $B\ge\sup_{|z|\le1/2}|\psi'|$ ✔.
- $\rho_*<\frac12$, so a dyadic $2^{-j}\in(\rho_*/2,\rho_*]$ exists with $j\ge2$ ✔.
- $|\psi|\ge s-\rho_*B\ge\frac{15}{16}s$ ✔, and $|e|\le2\rho_*B/s+\rho_*^2\le\frac14$ ✔.
- Monotonicity (iii) gives $\min_{|z|=\rho(0)}U\ge\min_{|z|=\rho_1}U$ ✔.
- $\mathrm{Dep}(0)\le\log\max(8\sqrt2/s,64B/s^2)+\frac1{16}$ ✔. Then $\mathrm{Dep}(0)>K$ implies $s^2<X$, with $X$ independent of $\xi_1$ ✔.
- $\int_0^xue^{-u}du\le x^2/2$ ✔.
- Minkowski: $\sum_{k\ge2}(k-1)2^{2-k}/\sqrt{k!}=1.32903$, so $\mathbb EB^2\le1.7665$ ✔.
- $\frac12(128^2e^{1/4}+64^2e^{1/8}\cdot1.7665)=\frac12(21037.5+8199.0)=14618.2\le14620$ ✔.

*Sharpness.* In the Palm sample, $e^{2K}\mathbb P(\mathrm{Dep}>K)\in[4.7,5.8]$ for $K\in[1.5,5.5]$. The rate $e^{-2K}$ is sharp; the constant is
about 3000 times too large, which is harmless.

### 2.7 Theorem 1
- $2x=\sqrt{K_1^2+4S^2}-K_1\ge2S-K_1$ ✔. The union "$\tau_0>x$ or $U(0)>K_1$ or $\mathrm{Dep}(a_0)>x$" is exhaustive, because
  $\tau_0(U(0)+\mathrm{Dep})>x(x+K_1)$ ✔.
- $\mathbb P(U(0)>\log S)=\mathbb P(|\xi_0|>S)=e^{-S^2}\le Se^{-2S}$ for $S\ge2$ ✔. Lemma 2.7 applies at level $x\ge0$ ✔.
- $S=R-1$: $(C_1+2)(R-1)e^{-2(R-1)}\le e^2(C_1+2)Re^{-2R}$ ✔. $C=e^2\cdot14622=1.0804\cdot10^5\le1.1\cdot10^5$ ✔. For $1\le R<3$ the bound
  exceeds $3Ce^{-6}>1$ ✔.
- The "log R loss" comes only from the choice $K_1=\log S$ for the Gaussian tail of $U(0)$. With $K_1=\frac12\log(2S)$, one gets
  $\mathbb P(U(0)>K_1)=e^{-2S}$ and $x\ge S-\frac14\log(2S)$, so the loss drops to $\frac12\log R+O(1)$. This is cosmetic: Theorem 1′
  supersedes it.
- **Remark (a)** omits NSV Lemma 7.2 (F2). **Remark (b) is false** (F1, §4). **Remark (c)** is correct as stated and improvable (§4).
- The theorem is vacuous in the observable range: $CRe^{-2R}<1$ needs $R\gtrsim6.6$. Numerics can only show that the true tail is far
  lighter (§5.3), which they do.

### 2.8 Proposition 3
- Case 1 (arc $0\to p$ longer than $L$): Lemma 2.3 gives $L^2<\tau_p(U(0)+M)\le\tau_0(U(0)+M)$. So $\tau_0>L^2/(2M)$ (probability
  $e^{-L^2/M}$) or $U(0)>M$ (probability $\mathbb P(|\xi_0|>e^M)=e^{-e^{2M}}$) ✔.
- Case 2: $|p|\le L$; the arc $p\to a_0$ has length $>L$ and lies in $\{U\le-M\}$, since $U$ decreases from $U(p)=-M$. Its first sub-arc of
  length $L$ lies in $\bar D(0,2L)$ ✔. The outer probability is needed because $\mathrm{SL}_{M,L}$ need not be measurable ✔.
- It is a *sufficient* reduction, as the constructor says in §3 Remark (b) ✔. §3 Remark (a) needs F7.

### 2.9 Lemma 5.1 (tentacle)
- Frenet: $t'=\kappa n$, $n'=-\kappa t$, $\partial_s\Psi=(1-\kappa y)t$, $\partial_y\Psi=n$. The Jacobian is $1-\kappa y\in[\frac12,\frac32]$ and
  $|\nabla s|=(1-\kappa y)^{-1}\le2$ ✔. $\frac{ds}{d\tau}\in[\frac{v/2}{3/2},\frac{2v}{1/2}]=[\frac v3,4v]$ ✔.
- (i') is strict on the closed sides, so exits are transversal. Backward curves cannot leave through the sides and must leave through
  $J(s_a)$ ✔. $\Theta:\Gamma_s\to\Gamma_{s'}$ is a bijection; the backward curve from $\Gamma_{s'}$ avoids zeros and critical points
  ($f\ne0$ on $S$, and $\langle X,t\rangle\ge v/2$) ✔. The hitting time is at most $3(s'-s)/v$ ✔.
- For $\omega=\iota_X(dx\wedge dy)$: $L_X\omega=d\iota_X\omega+\iota_Xd\omega=\iota_X(\operatorname{div}X\,dx\wedge dy)=2\omega$, since
  $\iota_X\iota_X=0$ and $d\iota_X(dx\wedge dy)=\operatorname{div}X\,dx\wedge dy$ ✔. So $(\Phi^t)^*\omega=e^{2t}\omega$. Then
  $\Theta^*\omega=e^{2t_{s'}}\omega$, because $\omega(X)=0$ kills the $dt_{s'}\otimes X$ term ✔. $F(s_b)\ge vW$ ✔.
- Area: $\int_{s_a}^{s_a+1}\!\int\mathbf 1_{\mathcal T}(1-\kappa y)\,dy\,ds\ge\frac12\cdot\frac W2e^{-6(s_b-s_a)/v}$ ✔, **provided $s_a+1\le s_b$** (F5).
- Length: $s$ increases by at least $s_b-s_a-1$ and $|\nabla s|\le2$ ✔.

### 2.10 Proposition 5.2
- Tonelli and stationarity are fine, and $\ell_z$ is Borel by the same $\sigma_k$-type limit ✔. Lemma 5.1 gives $\ell_z\ge\lambda$, so the
  proof must use $\{\ell_z\ge\lambda\}$ (F6).
- **Observation O1 (strengthening, not a fix).** The proof only uses a pointwise lower bound for $m_2\{z\in D(0,r):\ell_z\ge\lambda\}$ on $E$.
  So the strip may depend on $f$, provided $W$, $v$ and $s_b-s_a$ are fixed and $S_f\subset D(0,r)$. This removes the ambiguity in
  Lemma RS ("around the crest line of $U_f$").

### 2.11 Pinning estimate (§5, "[proved, given the $c_k$]")
- $\mathbb P(|\xi-c|\le\varepsilon)\ge\varepsilon^2e^{-(|c|+\varepsilon)^2}$ ✔. $\sum_k2D(\sqrt k)\approx\int2D(\sqrt x)\,dx=\frac2\pi\int D\,dm_2$ for radial $D$ ✔.
- $\mathbb P(E_{\rm tail})\ge\prod_k(1-e^{-(1+\log k)^2})>0$, uniformly in $K_0$ ✔.

## 3. Fixes (none fatal; each fully specified)

- **F1 (Theorem 1, Remark (b): false).** Replace Remark (b) with: "*(b) Since $\tau_0$ is independent of the sink environment (Lemma I
  of the audit), the same ingredients give $\mathbb P(\ell_0>R)\le CR^4e^{-4R}$ (Theorem 1′). Rate 4 is the limit of Cauchy–Schwarz
  down to the cone circle: $\mathbb P(\tau_0\,\mathrm{Dep}(a_0)>r^2)\le e^{-4r+O(\log r)}$, with equality in the exponent as soon as
  $\mathbb P(\mathrm{Dep}(a_0)>K)\ge ce^{-2K}$ (seen numerically; heuristically a second zero at distance $e^{-K/2}$, of Palm probability
  $\asymp e^{-2K}$).*" Then update the window to
  $4R-4\log R-C\le\Lambda(R)\le CR^{8/5}$ in Remark (c), in the §0 ledger (l. 24), in the "Together with Theorem 1" sentence after
  Cor. 5.3 (l. 325) and in `NOTE.md` §4/§6. §3 Remark (b), "Theorem 1 is the best proved bound", should cite Theorem 1′. If Theorem 1′
  is not adopted, delete Remark (b). The NOTE's forbidden route ("plain Cauchy–Schwarz stops at exponent 1") stays true: $4R$ still
  has exponent 1.
- **F2 (Theorem 1, Remark (a)).** "only through $\mathcal P$ (Thm 1.2 and, via [Iva, Prop. `global`], Thm 1.4 *and Lemma 7.2*)".
- **F3 (attribution).** In the §0 table replace "(NSV §12.2 assert this without proof)" with "(stated in NSV §12.2, with a pointer to the
  area identity $dA/dt=-2A$ of NSV §8.1, which is Lemma 2.1 up to $\varepsilon\to0$; the same computation is in CPPR Annals §4,
  CPPR GAFA Lemma 4.2 and HPZ Lemma 12; we add the stationary step)". Add "(= CPPR GAFA Lemma 4.1)" to Lemma 2.3.
- **F4 (NSV §9 labels).** Cite printed numbers: `lemma8.2` = Lemma 9.3, `lemma8.3` = Lemma 9.5 (and `lemma8.1` = Lemma 9.1,
  `lemma8.4` = Lemma 9.7). This affects §4 (l. 198, 206) and §5 (l. 269).
- **F5 (Lemma 5.1).** Add the hypothesis $s_b\ge s_a+1$. Without it the region $\Psi([s_a,s_a+1]\times[-W,W])$ leaves $Q$, where $\Psi$
  and the hypotheses are not defined.
- **F6 (Prop. 5.2).** In the proof write $\mathbb P(\ell_0\ge\lambda)$ and $\{z:\ell_z\ge\lambda\}$, with $\lambda=\frac12(s_b-s_a-1)$. In the §0
  table replace "$\mathbb P(\ell_0\ge\frac L2)$" with "$\mathbb P(\ell_0\ge\frac12(s_b-s_a-1))$".
- **F7 (§3 Remark (a), remark only).** NSV Thm 4.3 needs "$\rho\ge\rho_0(\beta)$" and a strict level. Apply it with $M-1$, take $\beta=1$,
  and take the union over dyadic $\rho\in[L/\sqrt M,4L]$ (an arc of diameter $d\in[\rho,2\rho)$). This costs a factor $O(\log L)$, which
  is harmless for $M=\sqrt L$.
- **F8 (outside the audited file).** In `catalog/openness/C1_random_zeros.md`, block P037-Q2, the distance lower bound "(NSV Thm 1.4)"
  should read "(NSV Thm 1.5)".

## 4. Theorem 1′: the same tools give rate 4

**Lemma I (independence of travel time and sink environment).** For every Borel phase-invariant $\varphi\ge0$ on $H$ and $t\ge0$,
$$\mathbb E\bigl[\varphi(T_{a_0}f)\,\mathbf 1\{\tau_0>t\}\bigr]=e^{-2t}\,\mathbb E\,\varphi(T_{a_0}f).$$
So $\tau_0\sim\mathrm{Exp}(2)$ is independent of the environment seen from the sink (modulo phase), in particular of
$(\rho(a_0),\mathrm{Dep}(a_0))$.

*Proof.* Repeat the mass transport of Lemma 2.2 with weights:
$\mu_f(E)=\sum_{a\in\mathcal Z_f}\varphi(T_af)\int\mathbf 1_E(a,z)\mathbf 1_{E_t(a)}(z)\,dz$.
- Covariance holds because $T_{a-k}T_kf=cT_af$ with $|c|=1$ ([Iva, §2]) and $\varphi$ is phase invariant. Measurability is as in
  [Iva, Lemma `meas`(d)].
- By Lemma 2.1, $\mu_f(Q\times\mathbb C)=\pi e^{-2t}\sum_{a\in Q}\varphi(T_af)$, whose mean is $e^{-2t}\mathbb E\varphi(T_{a_0}f)$ by [Iva, Prop. `palm`].
- $\mu_f(\mathbb C\times Q)=\int_Q\varphi(T_{a_z}f)\mathbf 1\{\tau_z>t\}\,dz$, whose mean is $\mathbb E[\varphi(T_{a_0}f)\mathbf 1\{\tau_0>t\}]$, because
  $(T_{a_z}f,\tau_z(f))=(c\,T_{a_0}(T_zf),\tau_0(T_zf))$.
- Apply [Iva, Lemma `mtp`]. $\square$

*Pushforward version and mean length.* Sending mass from $z$ to $\Phi^t(z)$ instead gives
$\mathbb E[\varphi(T_{Z_0(t)}f);\tau_0>t]=e^{-2t}\mathbb E\varphi(f)$, using the Jacobian $e^{2t}$ and $\Phi^t(E_t)=\bigcup_a\Omega_a$. With
$\varphi(g)=|\nabla U_g(0)|$,
$$\mathbb E\,\ell_0=\int_0^\infty\mathbb E[|\nabla U(Z_0(t))|;\tau_0>t]\,dt=\tfrac12\,\mathbb E|\nabla U(0)|=\tfrac12\,\mathbb E|\xi_1|\,\mathbb E|\xi_0|^{-1}=\tfrac12\cdot\tfrac{\sqrt\pi}2\cdot\sqrt\pi=\tfrac\pi4 .$$
This is the GEF version of HPZ identity (1.8) and of their Prop. 6. For zeros of the spherical Gaussian polynomial they get
$F=\sqrt\pi\,\zeta_1/\zeta_0$ and mean flow length $\sqrt\pi/4$ at density 1, which is $\pi/4$ at density $1/\pi$. So it is **KNOWN** by
analogy. Numerics: $\mathbb E\ell_0=0.78548\pm0.00019$ against $\pi/4=0.78540$.

**Theorem 1′.** $\mathbb P(\ell_z>R)\le CR^4e^{-4R}$ for $R\ge1$; hence $\Lambda(R)\ge4R-4\log R-C$.

*Proof.* Let $R\ge3$, $r=R-1$, $M=\log R$ and $D=\mathrm{Dep}(a_0)$.
- By Lemma 2.4(iv), $\ell_0>R$ implies $\tau_0(U(0)+D)_+>r^2$. If moreover $U(0)\le M$, then $\tau_0(M+D)>r^2$ with $M+D>0$.
- Put $h(K)=\exp(-2r^2/(M+K))$ for $K>-M$ and $h=0$ otherwise. By Lemma I and Lemma 2.2, $\mathbb P(\tau_0(M+D)>r^2\mid T_{a_0}f)=h(D)$.
- $h$ is nondecreasing, so $\mathbb Eh(D)=\int_{-M}^\infty h'(K)\mathbb P(D>K)\,dK\le h(0)+C_1\int_0^\infty h'(K)e^{-2K}dK$ (Lemma 2.7).
- Substitute $u=M+K$ and use $2r^2/u+2u\ge4r$:
  $$\int_0^\infty h'(K)e^{-2K}dK=e^{2M}\!\int_M^\infty\frac{2r^2}{u^2}e^{-2r^2/u-2u}\,du\le e^{2M}e^{-4r}\,\frac{2r^2}{M}.$$
- Hence
  $$\mathbb P(\ell_0>R)\le e^{-R^2}+e^{-2(R-1)^2/\log R}+2e^4C_1\,\frac{R^2(R-1)^2}{\log R}\,e^{-4R}.$$
  The first two terms are $o(e^{-4R})$, and enlarging $C$ covers $1\le R\le R_0$. $\square$

*Remarks.*
- Rate 4 is the limit of this route. $\tau_0$ and $D$ are independent, with tails $e^{-2t}$ and $\asymp e^{-2K}$ (numerically $e^{2K}\mathbb P(D>K)\approx5$),
  and $\min_x(2x+2r^2/x)=4r$. The constructor's union bound treated "long time" and "deep sink" as alternatives, but the
  Cauchy–Schwarz event needs their *product* to be large, and independent costs add.
- Numerics support the independence: $\operatorname{corr}(\tau_0,\mathrm{Dep}(a_0))=-0.0006$, and $\mathbb P(\tau_0>1\mid\mathrm{Dep}>3)=0.1373$
  ($n=55{,}479$) against $e^{-2}=0.1353$.
- The product formula $\mathbb Eh(D)$, evaluated on the empirical law of $D$, reproduces the empirical $\mathbb P(\tau_0(\log R+D)>(R-1)^2)$ for
  $R=2,\dots,4$: at $R=3$, $3.063\cdot10^{-2}$ against $3.061\cdot10^{-2}$; at $R=4$, $1.763\cdot10^{-3}$ against $1.762\cdot10^{-3}$.
- By contrast, $\operatorname{corr}(\tau_0,U(0))=0.55$: $\tau_0$ is *not* independent of the environment at the starting point.

## 5. Numerical evidence (evidence only; not proofs)

**5.1 Travel time from a fixed point** ($N=4\cdot10^6$ independent GEFs, curve from $0$; all $4\cdot10^6$ runs terminated at a zero).

| $t$ | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|---|
| $\mathbb P(\tau_0>t)$ emp. | 0.60648 | 0.36789 | 0.13559 | 0.049869 | 0.018309 | 2.4907e-3 | 3.395e-4 | 4.45e-5 | 6.75e-6 (27) |
| $e^{-2t}$ | 0.60653 | 0.36788 | 0.13534 | 0.049787 | 0.018316 | 2.4788e-3 | 3.355e-4 | 4.54e-5 | 6.14e-6 |
| z-score | −0.23 | +0.06 | +1.47 | +0.75 | −0.10 | +0.48 | +0.44 | −0.27 | +0.49 |

Mean 0.50015, variance 0.25018, KS statistic $3.5\cdot10^{-4}$ ($p=0.72$); max $\tau_0=8.72$.

**5.2 Deterministic per-basin check of Lemma 2.1** (one GEF sample per seed; grid of cell centres with spacing $h=0.02$; basins whose
sink satisfies $|a|\le W-2.3$, all fully inside the window).

| seed, window | basins | area$/\pi$ range | mean frac. $\tau>0.5,1,1.5,2$ | $e^{-1},e^{-2},e^{-3},e^{-4}$ |
|---|---|---|---|---|
| 11, $[-5.5,5.5]^2$ | 9 | 0.9992–1.0009 | 0.36788, 0.13523, 0.05053, 0.01877 | 0.36788, 0.13534, 0.04979, 0.01832 |
| 7, $[-4,4]^2$ | 2 | 1.0001–1.0013 | 0.36847, 0.13582, 0.05058, 0.01832 | same |

For $t\le1$ the agreement is better than $0.5\%$. For $t\ge1.5$ the excess of 0–2.5% is a resolution effect: $\{\tau>t\}$ then
contains strips along the saddle separatrices thinner than $h$. The $4\cdot10^6$-sample test in §5.1 is the decisive one.

**5.3 Length tail** (same $4\cdot10^6$ curves; $\mathbb E\ell_0=0.78548\pm0.00019$ against $\pi/4=0.78540$).

| $R$ | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 |
|---|---|---|---|---|---|---|
| $\mathbb P(\ell_0>R)$ | 0.2684 | 3.907e-2 | 3.116e-3 | 1.595e-4 | 4.0e-6 (16) | 2.5e-7 (1) |
| $-\log\mathbb P$ | 1.32 | 3.24 | 5.77 | 8.74 | 12.43 | 15.2 |
| $\mathbb P(\lvert a_0\rvert>R)$ | 0.2228 | 1.770e-2 | 8.59e-4 | 2.90e-5 | 2.5e-7 | 2.5e-7 |

Max $\ell_0=4.10$, max $|a_0|=3.86$. $-\log\mathbb P(\ell_0>R)$ grows superlinearly: 1.32, 5.77 and 12.43 at $R=1,2,3$, passing $2R$
near $R=1.4$ and $4R$ near $R=2.9$. This is consistent with Theorems 1 and 1′, which are vacuous at these $R$ because of their constants.
The length tail is visibly heavier than the distance tail. Lengths of order 3 say nothing about the asymptotic exponent.

**5.4 Sink depth and Palm law** (flow: $\mathrm{Dep}(a_0)$ for the $4\cdot10^6$ curves; Palm: $2\cdot10^6$ samples of $f^{(0)}$ with size-biased
$\xi_1$). Distribution of $\rho(a_0)$: $\frac12$: 2,776,974; $\frac14$: 1,144,585; $\frac18$: 73,817; $\frac1{16}$: 4,354; $\frac1{32}$: 270.

| $K$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| flow $\mathbb P(\mathrm{Dep}(a_0)>K)$ | 0.9899 | 0.4353 | 9.431e-2 | 1.387e-2 | 1.651e-3 | 2.223e-4 | 2.53e-5 |
| Palm $\mathbb P(\mathrm{Dep}(0)>K)$ | 0.9899 | 0.4352 | 9.458e-2 | 1.374e-2 | 1.700e-3 | 2.390e-4 | 2.25e-5 |
| $e^{2K}\times$ Palm | 0.99 | 3.22 | 5.16 | 5.54 | 5.07 | 5.26 | 3.66 |

Two-sample KS between the flow and Palm columns: $p=0.756$. This confirms Cor. 2.6 numerically, with the bound
$14620e^{-2K}$ valid and loose.

## 6. Scratch scripts (`/tmp/gct_audit/`, not persisted)

- `sim.py` (compiled numerics, `NUMBA_NUM_THREADS=2`).
  - $f=\sum_{k\le210}\xi_kz^k/\sqrt{k!}$, evaluated by Horner with a radius-dependent number of terms; the neglected terms are below
    $e^{-52}$ relative to the largest term for $|z|\le8$.
  - Field $X=z-\overline{f'/f}$. Integration is in the parameter $\sigma$ with $dZ/d\sigma=X/(1+|X|)$, $d\tau/d\sigma=1/(1+|X|)$,
    $d\ell/d\sigma=|X|/(1+|X|)$. Dormand–Prince 5(4) with tolerance $10^{-9}$ on $(Z,\tau,\ell)$; step at most 0.05 and at most half the
    Newton distance $|f/f'|$.
  - Stop when $|f/f'|<10^{-6}$: refine the zero $a$ by Newton, then add $|Z-a|^2/2$ to $\tau$ and $|Z-a|$ to $\ell$. Abort if $|z|>7$
    (never triggered in the origin runs).
  - $\rho(a)$: largest $2^{-j}$ ($j\ge1$) for which the cone inequality and $f\ne0$ hold on a staggered grid of 6 radii × 24 angles.
    $\mathrm{Dep}=-\min U$ over 96 points of the circle. The grid test can rarely overestimate $\rho$; the flow-vs-Palm agreement shows no
    visible bias.
- `run_main.py`.
  - $4\cdot10^6$ GEFs (seed 20261206, batches of $2\cdot10^4$), curve from 0; records status, $\tau$, $\ell$, $|a_0|$, $U(0)$, $\rho(a_0)$,
    $\mathrm{Dep}(a_0)$.
  - Palm sample: $\xi_0=0$, $|\xi_1|^2\sim\Gamma(2,1)$ with uniform phase, other $\xi_k$ standard, 40 coefficients.
  - Total wall time about 7 minutes on 2 cores.
- `run_basin.py seed h W`: one GEF; every grid centre is integrated to its sink; basins are identified by the sink rounded to $10^{-6}$;
  area $=$ count $\times h^2$.
- `analyze.py`: produces the tables of §§4–5 (KS tests, z-scores, conditional laws, product formula).

## 7. Literature (local copies were read in `/tmp/gct_audit/lit/`; nothing was added to the repository)

- **NSV (GAFA 2007).**
  - §8.1 proves $dA/dt=-2A$ (Lemma 2.1 up to $\varepsilon\to0$).
  - §12.2 states $\mathbb P(\tau_z>t)=e^{-2t}$ "using Liouville's theorem (cf. Section 8)"; the travel-time question is credited there to M. Douglas. It
    also suggests using $d\ell/d\tau=|\nabla U|$ and the known law of $\nabla U$, which is what Theorem 1 does.
  - Prop. 8.2 and §11 use the length–area estimate pathwise.
  - NSV contain no bound on $\ell_z$.
- **S. Chatterjee, R. Peled, Y. Peres, D. Romik**, *Gravitational allocation to Poisson points*, Ann. of Math. 172 (2010),
  arXiv:math/0611886. §4 derives $V_{t,\infty}=V_{0,\infty}e^{-d\kappa_dt}$ from Liouville's theorem ("a similar argument … was briefly
  mentioned in [NSV, Section 12.2]"), i.e. an exact exponential travel time for a uniform point of a cell. No length tails.
- **Same authors**, *Phase transitions in gravitational allocation*, GAFA 20 (2010), arXiv:0903.4647.
  - Lemma 4.1 is our Lemma 2.3, and Lemma 4.2 is the Liouville lemma.
  - Their $d\ge5$ upper bound (Thms 4.3–4.4) combines "time × potential drop" exactly like Theorem 1 / Prop. 3, but for the
    *distance*. No length tails.
- **N. Holden, Y. Peres, A. Zhai**, *Gravitational allocation for uniform points on the sphere*, Ann. Probab. (2021), arXiv:1704.08238.
  - Lemma 12 is the pushforward Liouville lemma, and §1.4 says the law of $\tau_x$ "may be calculated exactly using Liouville's theorem
    and turns out to be exponential".
  - Identity (1.8) (mean flow length $=\frac1{2\pi}\times$ mean $|F|$) and Prop. 6 (zeros of the spherical Gaussian polynomial, mean flow
    length $\sqrt\pi/4$) are the analogue of our $\mathbb E\ell_0=\pi/4$.
  - Their open problems (§9) ask about cell diameters, not lengths.
- **F. Nazarov, M. Sodin**, *Random complex zeroes and random nodal lines*, Proc. ICM 2010, arXiv:1003.4237. A survey of the
  gradient-flow transport; nothing on travel times or lengths.
- **M. Sodin, B. Tsirelson**, *Uniformly spread measures and vector fields*, arXiv:0801.2505. Discrepancy and the divergence equation;
  nothing relevant.
- **L. D. Abreu**, *Local maxima of white noise spectrograms and Gaussian entire functions*, J. Fourier Anal. Appl. 28 (2022),
  arXiv:2210.06721. Also the time–frequency reassignment literature (reassignment as the gradient flow of the log-spectrogram, with
  "basins of attraction"). The same gradient field appears, but there are no travel-time, flow-length or tail results.
- **Searches.**
  - The 61 records citing arXiv:math/0510654 in a scholarly citation index were screened by title/abstract, and the PDFs of the
    relevant ones were read. This complements the 71 citers screened for the openness file.
  - arXiv full-text and listing queries: "gradient curve" with "length" and "Gaussian entire"; "travel time" with "gravitational
    allocation"; "Liouville" with "basin" and "exponential"; "flow line length" with "random zeros".
  - None of these gives a tail bound for $\ell_z$, the independence of travel time and sink environment, or a GEF mean-length identity.

**Novelty conclusions.**
- T, Lemma 2.3 and Lemma 2.5 are KNOWN.
- The mean-length identity and Lemma I are KNOWN-type consequences of the same Liouville/mass-transport argument; Lemma I is not
  stated anywhere we looked, but it is immediate.
- Theorem 1 (and Theorem 1′) are NEW AS FAR AS WE CAN TELL, as the first proved lower bound on $\Lambda(R)$ beyond trivialities.
- Prop. 3 and Lemma 5.1 / Prop. 5.2 are transcriptions or extensions of NSV §8.2 and §9 techniques.
- Question 12.2 remains open: the proved window is $4R-4\log R-C\le\Lambda(R)\le CR^{8/5}$ (with F1), conjecturally $R^{3/2+o(1)}$.
