Curated by Paata Ivanisvili

# Hostile audit of n045_P15_audit_version/constructor_P1_order15.md (N045, N050 and N037, N041, N056: every pair (s,d) with min(s,d−s) ≤ 15 is positive)

**Verdict. Theorem 1, Corollary 2, Proposition 7 and Lemmas 3–6: VALID** (computer-assisted; the finite computation was repeated completely with own programs from the definition). **The text: VALID WITH FIXES** (one proof is only quoted, issue 1; the instruction for the sheets, issue 3). No gap, nothing false.

Text read: md5 10f0d437a996449b88e790420acb85dc; certificate form15.json md5 6fe4c3513c6d43bc263bc752c9ff7e34. Started 30 December 2026, 15:14 PT, finished 30 December 2026, 15:49 PT. No blind report was opened.

| Statement | Verdict |
|---|---|
| Lemma 3 (bounds of B_j) | **VALID** (derived again) |
| Lemma 4 (□, dual kernels), Lemma 5 (multipliers), Lemma 6 (from m_n to (A3)) | **VALID** (derived again; (3.1) confirmed by an independent formula and by quadrature) |
| **Proposition 7** (a), (b): positivity of Φ for all n ≥ 0, τ ≠ 0 | **VALID**, computer-assisted; confirmed completely with own programs. The written proof of the error constants: VALID WITH FIXES (issue 1) |
| **Theorem 1**: (s,d) positive for real s > 1, d > s, if s ≤ 15 or d−s ≤ 15 | **VALID**, given [A], Theorem 3, and [A4], Theorem 8(a) (both audited earlier; read again) |
| **Corollary 2**: N041, N045 for s ∉ ℤ, N037, N050 for integers | **VALID**, given [A], Theorem 2 (audited earlier) |
| Section 8 (changes of the sheets) | VALID WITH FIXES (issue 3): exact texts in Section 6 below |
| Remark 1 (dimension 195), Remark 3 (null forms) | right (checked); the margins in Remarks 1, 2 are numerical and were not checked |

**One correction to the wording of the task.** There are not fifteen forms with polynomials in one variable. The text has ONE kernel, of order 15. All other pairs follow by change of dimension and duality. The function to be controlled is one function Φ of two parameters, the degree n = 0, 1, 2, … and τ. The dimension d does not enter: if all multipliers m_n are ≥ 0, the kernel is positive for every d ≥ 16.

## 1. The attacks asked for

| Attack | What I did | Result |
|---|---|---|
| (1) Range of the free parameter n | w = (n−5)/2+iη, so Re w ≥ −5/2. \|w\| ≤ 20 forces n ≤ 45; everything else lies in part (a), where w is a continuous variable | complete |
| (1) n → ∞ and τ → ∞ | in part (a) the charts are compact and contain r = ∞ (ε = r^{−1/2} = 0). The leading function P_0 vanishes to second order at h = 1 (τ/n → 0); there P_1 has a double and P_2, P_3 a simple zero, exactly, and the blow-up 1−h ~ ε² settles the corner | controlled, uniformly |
| (1) τ → 0 | for n = 0, 2, 4 the poles of Γ(w+½)/Γ(w) cancel by a rational identity (here (E2) enters); the limits are positive for all n | right |
| (2) Symmetry s → d−s | Theorem 8(a) read again; its use for B_j = □^jB in dimension 30+2j; numerics for j = 1, 2, 5, 15 and one integral over ℝ×S³¹ | right |
| (2) Reduction to all pairs | (a): N = 30+2j > d, N ≥ s+16, i = N−15−s ≥ 1, i ≤ N−d ⟺ d ≤ s+15, and s < d (erratum 1 of [A]). (b): d_1 ≥ max(d,2s+1), s* = d_1−s, s*−s ≥ 1, then restriction to d | complete, also for real s |
| (3) Exact or floating point | β and all polynomials: rational numbers. Γ and π^{−1/2}: ball arithmetic, 220 bits. Floating point numbers only in printed values and in interval end points that are checked afterwards by exact assertions | rigorous |
| (3) Recomputation | order 15 completely with own programs; orders 5, 7, 9, 11, 13 completely from scratch (own kernels, no file of the project) | confirmed |
| (4) Printed consequences | Section 6 | texts supplied |

## 2. The points that decide the validity, own derivation

**(a) The multipliers, without L and without (3.1).** B is a finite sum of monomials c·P^aQ^bR^e, a+b+e = −15 (486 of them). On P = e^t, Q = e^{−t}, R = 2cosh t−C the coefficient of C^n of R^e is ((−e)_n/n!)(2cosh t)^{e−n}, and ∫e^{(a−b)t}(2cosh t)^{−ν}e^{−iτt}dt = ½Γ((ν+a−b)/2−iη)Γ((ν−a+b)/2+iη)/Γ(ν). With ν = n−e this gives

 (∗) n! m_n(τ) = ½ Σ c · Γ((n+15)/2+a−iη) Γ((n+15)/2+b+iη)/Γ(−e), η = τ/2

(for the sum, by continuation in an exponent ζ as in Lemma 5). The smallest a is −10, so all arguments are w̄+(10+a), w+(10+b) with w = (n−5)/2+iη and 10+a, 10+b ≥ 0. Hence n! m_n = τη|Γ(w)|²Φ, Φ = A+|g|²C+π^{−1/2}(B_1 Im g/η+B_2 Re g), g = Γ(w+½)/Γ(w), with A, C, B_1, B_2 ∈ ℚ[Re w,η²]. My programs use only this. It agrees with (3.1) (60 random cases, 10⁻⁴⁶), with the constructor's S_A, S_B, S_C (200 random complex w, 10⁻⁴³) and with quadrature of the kernel (8 cases, 10⁻⁵ to 10⁻⁹).

**(b) Uniformity for |w| → ∞.** I used another remainder: from ψ(z) = log z+∫_0^∞(1/t−1/(1−e^{−t}))e^{−zt}dt one gets

 log g(w) = ½ log w − ½∫_0^∞ t^{−1}tanh(t/4) e^{−wt}dt, t^{−1}tanh(t/4) = Σ_{k≥0} 8/(t²+4π²(2k+1)²).

Rotate the ray to arg t = −φ/2: then Re(wt) = |w||t|h, h = cos(φ/2) ≥ .661, and |t²+b²| ≥ b² sin φ for φ > 90°. After N = 12 terms the remainder is ≤ ½|c_N|(2N)!/(sin φ_max·(rh)^{2N+1}), and the same with one more derivative; |Im E|/sin φ ≤ (φ/sin φ)·r·sup|E'|. With 24 terms of g/w^{1/2} the total error is ≤ 4.6·10⁻¹⁰·max(1/r,1−h)². Then 2h r^{−13}Φ = Σ_eε^eP_e(h)+error, ε = r^{−1/2}, P_e ∈ ℚ[h] for even e, π^{−1/2}ℚ[h] for odd e. Exact: (1−h)² | P_0, P_1 and (1−h) | P_2, P_3. So after 1−h = κε² (κ ≤ 1) or 1−h = σ², ε = μσ (μ ≤ 1) and division by ε⁴ or σ⁴ one has polynomials on compact rectangles that contain r = ∞. Complete Taylor polynomials at the centres: 37+931 rectangles, everywhere > 10⁻⁷+error. This is Proposition 7(a), and it controls the leading coefficients.

**(c) |w| ≤ 20.** F = ηΦ|D|², D = (w+½)(w+3/2)(w+5/2), is odd and analytic in η. On each interval: Taylor coefficients at the centre, order 14, Lagrange remainder on the whole interval, 240 bits. n = 0, …, 45: 22,111 intervals, all positive (also |w| ≤ 21, n ≤ 47: 24,018). For n = 0, 2, 4 the coefficient of η in F is 0 exactly, the one of η³ is positive. The function is small compared with its natural size (smallest normalized value 1.09·10⁻⁶ at n = 9, η = 4.78, as the text says), but this is decided safely with 240 bits and intervals of length about 1/40.

**(d) The symmetry.** With M_n = n! m_n the operator □ = ∂_P∂_Q−∂_C² gives M_n[□G] = |(s+n)/2+iη|²M_n[G]−M_{n+2}[G] for G of order s, and b̂_l^{(N)}[G] = 2π^{N/2}Σ_kM_{l+2k}/(k!Γ(l+k+N/2)). As |(s+l)/2+k+iη|²−k(l+k−1+N/2) = |(s+l)/2+iη|²+k(s+1−N/2), for N = 2s+2 the factor is constant: b̂_l^{(32)}[□B] = |(15+l)/2+iη|²b̂_l^{(32)}[B] for s = 15. So (17,32) is positive by one line of algebra. For j > 1 Theorem 8(a) is needed; numerically its formula holds for (19,34), (25,40), (45,60) with relative deviations ≤ 3·10⁻⁷ (cut-off of the series).

## 3. Numbers and programs (n045_P15_audit_hostile_code/)

`kernel.py` (exact: structure, (E0), (E1), (E2), symmetry), `phi.py`, `test_multiplier.py`, `region_a_poly.py`, `region_a.py`, `region_b.py`, `other_orders.py`, `test_duality.py`, `test_chain.py`; outputs in `*_output*.txt`. The programs for order 15 (the first six) were written before I read the constructor's programs. The constructor's `verify15.py 20 123` was run from a copy: all checks passed, same numbers as in his record.

*The chain for non-integer s* (`test_chain.py`, multipliers with 60 digits): I_2□B = π²B and I_4□²B = π⁴B (relative deviation ≤ 4·10⁻⁸). For (16.5,31) Section 5 gives the kernel I_{2.5}□²B from (19,34): some m_n are negative, but b̂_l > 0 in dimension 31 for l = 0, 1, 2, 3, 6 and η = .05, 1, 6. For s = 14.5 the kernel I_{2.5}□B has positive m_n in all tested cases, so it works in every dimension.

## 4. Other orders from scratch

`other_orders.py` reads no file. For s = 5, 7, 9, 11 (integers u > v ≥ 0, u+v ≤ H = (s+1)/2) and s = 13 (with two powers of D/(PQ), u+v ≤ H+k): exact solution of the vertex identity with c = 2(s−1), linear programme, rounding, exact proof that n! m_n = τη|Γ(x_n−K+iη)|²Π(n,η²) with Π > 0 for all n ≥ 0, η: Sturm sequences for n < 12, Bernstein coefficients in rational arithmetic in z = 1/n, t = η²/(n²+η²) for n ≥ 12. Kernels found (β(u,v)):
s = 5: (1,0) ¾, (2,0) −7/4, (2,1) 7/4, (3,0) 1. s = 7: (1,0) −21/16, (2,0) 57/16, (2,1) −19/16, (3,0) −13/4, (3,1) 33/16, (4,0) 1. s = 9: (1,0) −3, (2,0) 5, (3,0) −1, (3,1) −1, (3,2) 2, (4,0) −2, (4,1) 1, (5,0) 1. s = 11: 11 numbers with denominators ≤ 8. s = 13: 60 numbers.
With Section 5 of the text (13 in place of 15) the kernel of order 13 alone proves again that all pairs with min(s,d−s) ≤ 13 are positive.

## 5. Corrections of the text, with the exact places

**Issue 1** (to be fixed (completeness)). Section 4, Part 2, line 63. The error constants are quoted from a blind reconstruction of another text. I derived them; this is the complete proof for the constants of `verify15.py`.

Old: `|E|<=C_E r^{-17} and |Im E|/sin phi<=C'_E r^{-17} from Stirling's formula with the classical remainder and Cauchy's estimate, exactly as in blind_reconstruction_A5, Section 3 (|w|>=0.466 r is used there).`

New: `|E|<=C_E r^{-17} and |Im E|/sin phi<=C'_E r^{-17}. *Proof.* log g(w)=(1/2)log w+sum_{k=1}^{8}c_kw^{1-2k}+R(w), c_k=B_{2k}(2^{1-2k}-2)/(2k(2k-1)). The remainders of log Gamma(w) and log Gamma(w+1/2) after these terms are int_0^oo(B_18-b(x))/(18(w+x)^18)dx and int_0^oo(B_18(1/2)-b(x+1/2))/(18(w+x)^18)dx, b the periodic extension of the Bernoulli polynomial B_18(x), 0<=x<=1. B_18 and B_18(1/2) are the two extreme values of b, so both numerators have a constant sign; |w+x|>=(|w|+x)cos(arg w/2); for w>0 each remainder is at most the first omitted term. Hence |R(w)|<=C_R|w|^{-17}, C_R=2|B_18|/(18*17)*h_0^{-18}, if |arg w|<=phi_0, cos phi_0=-1/8, h_0=cos(phi_0/2). The rho_j are the coefficients of exp(sum_{k<=8}c_kz^{2k-1}) up to z^16; with the majorant exp(sum|c_k|z^{2k-1}) this gives |E(w)|<=C_E|w|^{-17} for |w|>=0.466r_0. If sin phi>=0.4, then |Im E|/sin phi<=(5/2)C_E r^{-17}. If sin phi<0.4, then cos phi>0.916, E is real on the positive axis, and the discs of radius 0.45r about the points of the segment from Re w to w lie in {|z|>=0.466r, Re z>0}; so |Im E(w)|<=r sin phi*(0.45r)^{-1}C_E(0.466r)^{-17} by Cauchy's estimate. So C'_E=(5/2)(0.466)^{-17}C_E is admissible. []`

**Issue 2** (cosmetic). ledger, first line, line 18. The proofs are complete in the text; no blind file is needed.

Old: `[proved], as in blind_reconstruction_A5 with the changes stated`

New: `[proved]; complete proofs in Sections 2 and 3, with [A], Section 2.2 and Lemma 2.4, and [A4], Lemmas 6 and 7`

**Issue 3** (to be fixed). Section 8, line 85. A global replacement would falsify two places on N041 (the paper with the complete proof covers only <= 14; item (epsilon) describes the orders up to 14), and the kernel of order 15 has to be described on N041, because N045 and N050 refer to that place.

Old: `"min(s,d-s)<=14" becomes "<=15" on N037, N041, N045, N050 (and N046, N056, N058 where the same range is quoted).`

New: `The 26 replacements of Section 6 of the audit on N037, N041, N045, N046, N050, N056, N058. Not changed: N041, item (epsilon), and the line on the paper with the complete proof for min(s,d-s)<=14.`

## 6. The consequences as they will be printed

Base: branch commit 8abd88bf7 (md5 of the sheets: N045 8b748bb2160f7966e596dc4310b5942d, N050 b925f9c93cd40815a28bacdcd4828266, N041 086ce83c96d22035f44e9550e24e8a3a). Every old text below occurs exactly once on its sheet; all seven changed sheets were compiled without errors and without overfull lines. 26 replacements. *Condition:* on N045 (line 41) and N050 (line 39) the range stands in one sentence with the label "verified (passed hostile audit and blind reconstruction)". So the new range may be printed only when the blind reconstruction of this text is positive, too.

**N045 will read:** "The answer is yes for all non-integer s ∈ (1,d−1) if d ≤ 58, and for d ≥ 59 if s ≤ 15 or d−s ≤ 15 (and for some further pairs). The problem remains open for d ≥ 59, s > 15 and d−s > 15 (some of these pairs are also settled)." Theorem (a), (b) there holds for these pairs: correct ([A], Theorem 2(i), (ii); growth excludes atoms).

**N050 will read:** "The answer is yes for all 1 < n < d−1 if d ≤ 59, and for d ≥ 60 if n ≤ 15 or d−n ≤ 15 (and for some further pairs). The problem remains open for d ≥ 60, n ≥ 16 and d−n ≥ 16 (some of these pairs are also settled; the first open ones are d = 60, n = 18, 20, …, 42)." Correct ([A], Theorem 2(iii)). The list of the first open pairs does not change, because 18 ≤ n ≤ 42 and d = 60 give min(n,d−n) ≥ 18.

**N045** (4 places)

line 25. Old:
```latex
\newcommand{\provedrange}{if $d\le58$, and for $d\ge59$ if $s\le14$ or $d-s\le14$ (and for some further pairs)}
```
New:
```latex
\newcommand{\provedrange}{if $d\le58$, and for $d\ge59$ if $s\le15$ or $d-s\le15$ (and for some further pairs)}
```
line 26. Old:
```latex
\newcommand{\openrange}{$d\ge59$, $s>14$ and $d-s>14$ (some of these pairs are also settled)}
```
New:
```latex
\newcommand{\openrange}{$d\ge59$, $s>15$ and $d-s>15$ (some of these pairs are also settled)}
```
line 41. Old:
```latex
and in every dimension for $s\le14$ and for $s\ge d-14$. It remains open only for
```
New:
```latex
and in every dimension for $s\le15$ and for $s\ge d-15$. It remains open only for
```
line 85. Old:
```latex
with integration over additional variables and with a Fourier transform that exchanges $s$ and $d-s$, this holds for all pairs above (problem N041, section \emph{Our progress}, step 3).
```
New:
```latex
with integration over additional variables and with a Fourier transform that exchanges $s$ and $d-s$, this holds for all pairs above (problem N041, section \emph{Our progress}, step 3). The range $14<\min(s,d-s)\le15$ was added on 30~December 2026; there the positivity is proved with a computer, in exact and ball arithmetic (step~3($\zeta$) in problem N041).
```

**N050** (4 places)

line 25. Old:
```latex
\newcommand{\provedrange}{if $d\le59$, and for $d\ge60$ if $n\le14$ or $d-n\le14$ (and for some further pairs)}
```
New:
```latex
\newcommand{\provedrange}{if $d\le59$, and for $d\ge60$ if $n\le15$ or $d-n\le15$ (and for some further pairs)}
```
line 26. Old:
```latex
\newcommand{\openrange}{$d\ge60$, $n\ge15$ and $d-n\ge15$ (some of these pairs are also settled; the first open ones are $d=60$, $n=18,20,\dots,42$)}
```
New:
```latex
\newcommand{\openrange}{$d\ge60$, $n\ge16$ and $d-n\ge16$ (some of these pairs are also settled; the first open ones are $d=60$, $n=18,20,\dots,42$)}
```
line 39. Old:
```latex
and in every dimension for $n\le14$ and for $n\ge d-14$. It remains open only for
```
New:
```latex
and in every dimension for $n\le15$ and for $n\ge d-15$. It remains open only for
```
line 78. Old:
```latex
with integration over additional variables and with a Fourier transform that exchanges $n$ and $d-n$, this holds for all pairs above (problem N041, section \emph{Our progress}, step 3).
```
New:
```latex
with integration over additional variables and with a Fourier transform that exchanges $n$ and $d-n$, this holds for all pairs above (problem N041, section \emph{Our progress}, step 3). The range $14<\min(n,d-n)\le15$ was added on 30~December 2026; there the positivity is proved with a computer, in exact and ball arithmetic (step~3($\zeta$) in problem N041).
```

**N041** (6 places)

line 26. Old:
```latex
\newcommand{\provedrange}{if $d\le58$, and for $d\ge59$ if $s\le14$ or $d-s\le14$ (and for some further pairs)}
```
New:
```latex
\newcommand{\provedrange}{if $d\le58$, and for $d\ge59$ if $s\le15$ or $d-s\le15$ (and for some further pairs)}
```
line 27. Old:
```latex
\newcommand{\openrange}{$d\ge59$, $s>14$ and $d-s>14$ (some of these pairs are also settled)}
```
New:
```latex
\newcommand{\openrange}{$d\ge59$, $s>15$ and $d-s>15$ (some of these pairs are also settled)}
```
line 49. Old:
```latex
and in every dimension for $s\le14$ and for $s\ge d-14$. It remains open only for
```
New:
```latex
and in every dimension for $s\le15$ and for $s\ge d-15$. It remains open only for
```
line 129. Old:
```latex
For order $15$ we did not find an $L$ as in ($\beta$) that works in every dimension.
```
New:
```latex
For order $15$ we did not find an $L$ as in ($\beta$), with integers $u,v$, that works in every dimension (with half-integers there is one, see ($\zeta$)).
```
line 131. Old:
```latex
uses an explicit kernel $VL$ of order $14$, with integers and half-integers $u,v$, that is positive in every dimension.
```
New:
```latex
uses an explicit kernel $VL$ of order $14$, with integers and half-integers $u,v$, that is positive in every dimension.
\item[($\zeta$)] \emph{The orders between $14$ and $15$} (added on 30~December 2026). Let $H=8$ and $D=(P+Q-R)^2-4PQ$. There are $153$ rational numbers $\beta_k(u,v)$ such that $VL$ with
\[\textstyle L=\sum_{k=0}^2\bigl(\frac D{PQ}\bigr)^k\sum_{(u,v)}\beta_k(u,v)\,(P^{u-H}Q^{v-H}-P^{v-H}Q^{u-H})R^{1-u-v},\]
$u,v\in\frac12\Z$, $u>v\ge0$, $u+v\le H+k$, is a kernel of order $15$ with the right sum over the vertices that makes $(15,d)$ positive for \emph{every} $d\ge16$. The Fourier transform of the coefficient of $(2\cos\angle(y-x,z-x))^n$ in $VL$ is $\frac{\tau^2}{2\,n!}|\Gamma(w)|^2\,\Phi_n(\tau)$ with $w=\frac{n-5}2+\frac{i\tau}2$, where $\Phi_n(\tau)$ is a combination of $1$, $|g|^2$, $\operatorname{Re}g$ and $\frac1\tau\operatorname{Im}g$, $g=\Gamma(w+\frac12)/\Gamma(w)$, whose coefficients are explicit polynomials in $n$ and $\tau^2$. That $\Phi_n(\tau)>0$ for all $n\ge0$ and all $\tau\ne0$ is proved with a computer: for $|w|\ge20$ by an expansion in powers of $|w|^{-1/2}$, uniformly up to infinity, and for $|w|\le20$, where $n\le45$, on finitely many intervals. The coefficients are treated in exact rational arithmetic and the values of $\Gamma$ in ball arithmetic, with two programs written independently of each other. By the duality ($\delta$), $\square^jVL$ makes $(15+2j,30+2j)$ positive for $j\ge1$. With ($\gamma$) this gives all pairs with $d-s\le15$, and the duality for the kernels obtained in this way (see the end of ($\delta$)) gives all pairs with $s\le15$.
```
line 196. Old:
```latex
For $d\le58$ or $\min(s,d-s)\le14$ the inequality in (ii)
```
New:
```latex
For $d\le58$ or $\min(s,d-s)\le15$ the inequality in (ii)
```

**N037** (2 places)

line 25. Old:
```latex
\newcommand{\provedrange}{if $n\le59$, and for $n\ge60$ if $m\le14$ or $n-m\le14$ (and for some further pairs)}
```
New:
```latex
\newcommand{\provedrange}{if $n\le59$, and for $n\ge60$ if $m\le15$ or $n-m\le15$ (and for some further pairs)}
```
line 26. Old:
```latex
\newcommand{\openrange}{$n\ge60$, $m\ge15$ and $n-m\ge15$ (some
```
New:
```latex
\newcommand{\openrange}{$n\ge60$, $m\ge16$ and $n-m\ge16$ (some
```

**N046** (2 places)

line 32. Old:
```latex
for all pairs with $d\le59$, and in every dimension for $n\le14$ and for $n\ge d-14$
```
New:
```latex
for all pairs with $d\le59$, and in every dimension for $n\le15$ and for $n\ge d-15$
```
line 78. Old:
```latex
and let $d\le59$ or $\min(n,d-n)\le14$.
```
New:
```latex
and let $d\le59$ or $\min(n,d-n)\le15$.
```

**N056** (3 places)

line 36. Old:
```latex
If $d\le58$, $s\le14$ or $d-s\le14$, the
```
New:
```latex
If $d\le58$, $s\le15$ or $d-s\le15$, the
```
line 106. Old:
```latex
and $d\le58$ or $s\le14$ or $d-s\le14$.
```
New:
```latex
and $d\le58$ or $s\le15$ or $d-s\le15$.
```
line 112. Old:
```latex
all of which satisfy $d\ge59$, $s>14$ and $d-s>14$
```
New:
```latex
all of which satisfy $d\ge59$, $s>15$ and $d-s>15$
```

**N058** (5 places)

line 27. Old:
```latex
and in every dimension for $s\le14$ and for $s\ge d-14$ (and for some further pairs)}
```
New:
```latex
and in every dimension for $s\le15$ and for $s\ge d-15$ (and for some further pairs)}
```
line 28. Old:
```latex
($d\ge60$ if $s$ is an integer), $s>14$ and $d-s>14$ (some
```
New:
```latex
($d\ge60$ if $s$ is an integer), $s>15$ and $d-s>15$ (some
```
line 174. Old:
```latex
positive for all real $1<s<d$ with $s\le14$ or $d-s\le14$,
```
New:
```latex
positive for all real $1<s<d$ with $s\le15$ or $d-s\le15$,
```
line 174. Old:
```latex
this rests in general on a finite exact computation.) The pairs with $d-s\le14$ come from the orders up to $14$ by a duality
```
New:
```latex
this rests in general on a finite exact computation, for $14<\min(s,d-s)\le15$ in exact and ball arithmetic.) The pairs with $d-s\le15$ come from the orders up to $15$ by a duality
```
line 254. Old:
```latex
matters only for non-integer $s>14$ with $d-s>14$, $d\ge59$,
```
New:
```latex
matters only for non-integer $s>15$ with $d-s>15$, $d\ge59$,
```

**Not to be changed:** N041, the line "Paper with the complete proof of the theorem for all pairs with $d\le58$ or $\min(s,d-s)\le14$", and the rest of item (ε) there. The lines "Complete proofs and audit records" on all seven sheets need the path of the new target.

## 7. Closing remarks

**(1) Do the theorems answer the questions of the sheets?** Partly, as the text says. N045 (s ∉ ℤ): new are the pairs d ≥ 59 with 14 < s < 15 or 14 < d−s < 15; open remain d ≥ 59, s > 15, d−s > 15 (apart from some settled pairs). N050: new are n = 15 and n = d−15 for large d (for d ≤ 76 these pairs were known); open remain d ≥ 60, n ≥ 16, d−n ≥ 16, and the first open pairs are still d = 60, n = 18, 20, …, 42. The theorem is no evidence for order 16: according to the text the linear programme has a negative margin there (numerical, not checked).

**(2) Novelty and credit.** The method is that of [A], [A4], [A5]; new is the larger class of kernels (half-integers, u+v ≤ H+k at the level (D/(PQ))^k) and the certificate. In a short search I found no result in the literature for these pairs. The preprint quoted on N046 and N050 treats AD-regular measures only.

**Not checked:** [A], Theorem 2, and the results of [I] on which it rests (audited earlier; not read again); the numerical statements in Section 6, items 1 and 2; the programs that found the form (`lpa.py`, `refine.py`, `nullspace.py`, not needed for the proof). `blind_reconstruction_A5.md` was not opened.

DONE
