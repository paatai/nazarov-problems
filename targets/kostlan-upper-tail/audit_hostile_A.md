Curated by Paata Ivanisvili

# kostlan-upper-tail (N095(b), upper tail) — Hostile audit of Constructor A

**Version audited:** `targets/kostlan-upper-tail/constructor_A.md`, md5 `16cc21d1d176f320bd9f22d3de2dd539`, 681 lines (its final save
03:36 AM PST, Mon Dec 21 2026; md5 re-checked unchanged at 03:58, 04:17 and 04:40 AM PST), with its code `targets/kostlan-upper-tail/code_A/`
(`check_lemmas.py`, `check_lemmas.out`). Section, lemma and equation numbers below are those of the audited file; [CB] =
`targets/nodal-concentration-bf/constructor_B.md` and [KL] = `targets/kostlan-lower-tail/constructor_A.md`, as there.

## Status

FINAL (04:41 AM PST, Mon Dec 21 2026; started 03:42 AM PST). No fatal gap found. Every item is VALID except two minor, fully specified
fixes: F1 (a wrong dependency sentence in §11) and F2 (an admissibility constant in (12.4)); F3 corrects the constructor's literature paragraph.
Overall: Theorem A₊ VALID; Corollary A₊1 VALID (given item (8) of the sheet); Theorem B′\_K VALID WITH FIX F1; Theorem C VALID WITH FIX F2;
Theorem B″ VALID WITH FIX F2; §12.10 VALID as a conditional statement. Novelty: NEW AS FAR AS WE CAN TELL.

Version 2 CONFIRMED (04:50 AM PST): `constructor_A.md` md5 `677e13fcdd124f016add95830fe619ba` (686 lines) applies F1–F3 exactly as specified and
changes nothing else (§13).

Not read (independence rules): `targets/kostlan-upper-tail/blind_statements_A.md`, every `blind_reconstruction*` file, every `code_blind*`
directory, `targets/SEVENTH_PASS_CANDIDATES.md`, `targets/analytic-upper-tail/`. Also not read, by choice: `targets/kostlan-upper-tail/AUDIT.md`.

Read: `targets/ROLES.md`; the N095 sheet `problems/N095-*/problem.tex`; the constructor file in full (twice); [CB] and [KL] at every place
cited by the constructor. Third-party sources were downloaded only to /tmp.

(Saves: 03:52, 04:18, 04:22, 04:41 AM PST.)

## 0. Verdicts per assignment item

| Item | Content | Verdict |
|---|---|---|
| 1 | Lemma K; (5.1), (5.2); Lemma N (N1), (N2), (N3); Remark 5.3 | VALID |
| 2 | Proposition E\_K; Lemma 6.1 | VALID |
| 3 | Proposition J\_K ($m=2$); Proposition J\_K^mix (§12.3) | VALID |
| 4 | (3.5), (3.8), Corollary 8.2′, Lemmas 10.1′, 10.2′; (9.1)–(9.3); Lemma 9.4; (9.5), (9.6); Lemma 9.7; Lemma 9.8 | VALID |
| 5 | §10 (Theorem A₊: assembly, parameter order, antipodal symmetry); Corollary A₊1; §11 (Theorem B′\_K, Corollary B′\_K1) | VALID; §11 VALID WITH FIX F1 |
| 6 | §12: Lemma T\_k; Lemma 12.1 and (12.1)–(12.3); (12.4); Lemma H\_a; Lemma 12.6; the change lists of 12.7 and 12.8 | VALID; (12.4) VALID WITH FIX F2; the change lists are complete |
| 7 | the exponent $n^{m/(2(m-1))}$ of Theorem B″ | VALID (re-derived; it is exactly what the argument gives) |
| 8 | novelty | NEW AS FAR AS WE CAN TELL; F3 corrects two citations in the constructor's §2 |

Ledger rows 1–23 of the constructor: every [proved] row is VALID, rows 12 and 15 with fixes F1 and F2. Row 20 (Remark 12.9, not used)
VALID. Row 21 VALID as a conditional statement. Row 22 is a statement only and is correctly labelled open. Row 23 (numerics) reproduced and
extended with adversarial checks (§10 below).

## 1. Required fixes (all minor, fully specified)

**F1 (§11 and ledger row 12; a dependency statement, the proof itself is complete).** §11 says "Proposition J\_K and Lemma H are not used",
and row 12 says "as 11 without 5 and Lemma H". But the proof of Theorem B′\_K keeps the means of §10 and the event (E2), i.e. Lemma 9.4 and (s2),
and the frame bound inside Lemma 9.4 uses the one-chart mean $C_1(\sqrt2)$ of Proposition J\_K (valid for $n\ge n_J(\sqrt2)$). Replace the
sentence by: "Lemma H and the joint (multi-chart) part of Proposition J\_K are not used ($P_1$ and the condition $|J|\ge P_1/(\eta v_{\min})$
are dropped); the one-chart mean $C_1(\sqrt2)$ of Proposition J\_K still enters through Lemma 9.4 and (s2), and $n_0$ keeps $n_J(\sqrt2)$."
Row 12: "as 11 without Lemma H; 5 only through its one-chart mean (Lemma 9.4)". Proposition J\_K is valid (item 3), so the truth of Theorem
B′\_K is not affected.

**F2 ((12.4), (E1$_1$) of 12.7, (s1$_m$); a constant depending only on $m$).** Admissibility (§6) is defined through the geodesic
midpoint $c_e$ of an arc, while (12.4) counts the points $c_G=y_i(u_{\Phi'}/\sqrt n)$, the images of the chart centres of the 1-faces. Both
points lie on the arc $G$, whose length is $\le n^{-1/2}$ ($y_i(\cdot/\sqrt n)$ is $n^{-1/2}$-Lipschitz and the side is $\le1$), so
$\delta(c_e,c_G)\le1/(2\sqrt n)$ and (12.4) gives
$\#\{G\in\mathcal G^{(1)}:\delta(c_e,x)\le t/\sqrt n\}\le A_{\mathcal G}(\tfrac32+t)^m\le(\tfrac32)^mA_{\mathcal G}(1+t)^{m+1}$.
Replace "$\mathcal G^{(1)}$ is $A_{\mathcal G}$-admissible" by "$\mathcal G^{(1)}$ is $(\frac32)^mA_{\mathcal G}$-admissible", and evaluate
$\theta_{\rm E}$, $C_{\rm E}$ at $(\frac32)^mA_{\mathcal G}$ in (E1$_1$) and in (s1$_m$). Lemma 12.6 and 12.8 (iii′) need no change: they use
only the one-arc mean $C_0$, or that every point of a piece is within $3/\sqrt n$ of $C_j$.

**F3 (§2 of the constructor, literature; no effect on any theorem).** (a) arXiv:2501.10226 is by Ancona, Gass, Letendre and Stecconi
("Zeros and critical points of Gaussian fields: cumulants asymptotics and limit theorems"), not by Gass alone. (b) Lakshmi Priya,
arXiv:2012.10302, is about Laplace eigenfunctions and does not mention Kostlan's ensemble (the word does not occur in the arXiv text, v1). The
statement that for Kostlan polynomials "the concentration inequality (1.1) is not known (neither from below nor from above)" is in
Rivera–Vanneuville, arXiv:1711.05009 (v3), §1; cite it alone, and add McAuley, arXiv:2601.04002, the sheet's most recent confirmation of
openness (only weaker *lower* concentration bounds for general fields; superpolynomial concentration, its Corollary 2.5, for stationary fields
on $\mathbb R^d$).

*Remark (not a fix).* In Lemma 6.1 the step "the midpoints within geodesic distance $t/\sqrt n$ of $x$ lie on a sub-arc of length
$\le2t/\sqrt n$" is stated without proof. It holds: for $r=t/\sqrt n<\pi/2$ the points of a great circle within distance $r$ of $x$ form an arc
of length $\le2r$ (spherical Pythagoras), and its intersection with the image of the edge (an arc of length $<\pi$) is connected; for
$r\ge\pi/2$ the whole image of the edge is an arc of length $<\pi\le2r$ (the face $\mathbb F_i$ has geodesic diameter $<\pi$). So Lemma 6.1
and $A_*$ stand as written.

## 2. Item 1: Lemma K, (5.1)–(5.2), Lemma N

**Lemma K — VALID.** Line by line: the expansion of $z\cdot\bar z'$ has four terms. $|c\cdot c'|=\cos\delta$ for the projective angle δ
(also when $c\cdot c'<0$). $|O'^{\mathsf T}c|=|P_{c'^\perp}c|=\sin\delta$. The $\mathbb C$-linear extension of an isometry preserves the
Hermitian norm, so the two cross terms are $\le\rho\sin\delta$ and the last is $\le\rho^2$; the bilinear product $z\cdot z'$ is the same.
Small angles ($\delta\le\pi/3$): $2\sin^2(\delta/2)\ge2(0.954)^2(\delta/2)^2\ge0.45\delta^2$; $q^n\le e^{n(q-1)}$ ($q>0$); AM–GM
$2\rho\sqrt n\delta\le0.2n\delta^2+5\rho^2$; exponent $\le-0.25n\delta^2+6\rho^2$. Large angles: $q\le0.5+0.2+0.01=0.71\le e^{-0.34}=0.7118$
(true, with little room) and $\delta^2/8\le(\pi/2)^2/8=0.309\le0.34$. Nothing depends on $n$ beyond $n\ge100\rho^2$, so the bound is uniform.
*Numerics* (`code_audit_A/lemma_k_adversarial.py`, $w,w'$ chosen to maximise the left side, §10): the first inequality is attained only at
$\delta=0$ (with $w=w'$, as it must be) and is strict everywhere else; the second has slack: the maximum of $n\log\max-6\rho^2+n\delta^2/8$
over δ is about $-\frac{13}3\rho^2$ ($-1.09$ at $\rho=\frac12$, $-4.34$ at $\rho=1$).

**(5.1), (5.2) — VALID.** The signed points $\sigma_kc_k$ are $D/\sqrt n$-separated (antipodes are at distance π); the small balls have
radius $D/(2\sqrt n)\le\pi/2$, where the lower volume bound applies; the upper bound $\omega_m\varrho^m$ holds for every radius; and
$(\pi/2)^{m-1}(1+2t/D)^m\le2^m(1+t)^m$ for $D\ge2$. The shell count in (5.2) is right.

**Lemma N — VALID.**
(N1): uses $c_{n,\beta}\le1$ and domination of the truncated sum by the full product series; Minkowski for the second moment.
(N2): the supremum over independent choices $(w_j,\varphi_j)$ splits, so $\Upsilon=\sum\beta_j\Psi^*_j$ is the supremum of a countable
centred Gaussian family. Variance $\le$ maximal row sum (Schur): the diagonal is $(1+|w|^2/n)^n\le e^{m\rho^2}$; off the diagonal, Lemma K at
radius $\sqrt m\rho$ needs $n\ge100m\rho^2$, which is assumed; then (5.2) with $D=2$. $\mathbb E\Upsilon\le T/2$ from $t_j\ge2m_*$, and
Borell–TIS gives exactly $\prod e^{-t_j^2/(8\sigma_N^2)}$.
(N3): I recomputed the diagonal block. The covariance of $(P(y),\nabla P(y))$ is $a^{n-2}M$ with
$M=\begin{pmatrix}a^2&ay^{\mathsf T}\\ay&aI+(1-\frac1n)yy^{\mathsf T}\end{pmatrix}$, the quadratic-form identity is correct, and the two-case bound
gives $\lambda_{\min}\ge\epsilon^2/2\ge\lambda_0$. Off-diagonal entries: Cauchy (radius 1) applied to the polynomial $(z_j(w)\cdot z_k(w'))^n$,
bounded by the bilinear half of Lemma K at radius $\rho+\sqrt m$. Weyl plus Schur give $\lambda_{\min}\ge\lambda_0/2$ once
$(m+1)e^{6(\rho+\sqrt m)^2}\epsilon_m(D)\le\lambda_0/2$. A point worth recording: $D_N$ must exceed $2\rho$, because otherwise two chart
points can map to the same point of the sphere and the covariance is singular (the numerics show exactly this at $D=2\rho$); the $D_N$
defined by the Schur condition is far larger, so there is no gap.
*Numerics* (`code_audit_A/n3_joint.py`, the exact joint covariance of $(P_j(y_j),\nabla P_j(y_j))_j$, $m=2,3$, $\rho=1,2$, lines and
triangles of 2–6 centres): the worst off-diagonal entry is at most $1.4\cdot10^{-14}$ times the Lemma K bound; the diagonal blocks have
$\lambda_{\min}\ge25\lambda_0$ ($\rho=1$) and $\ge56\lambda_0$ ($\rho=2$); the joint $\lambda_{\min}\ge\lambda_0/2$ for every tested $D\ge3$
($\rho=1$) and $D\ge6$ ($\rho=2$), and it is $0$ at $D=2\rho$ as explained.

**Remark 5.3 — VALID.** The computation gives $|\nabla P|\le\mu e^{\rho^2/2}(1+\rho)$; the stated bound is weaker, which is harmless.

## 3. Item 2: Proposition E\_K and Lemma 6.1

**Proposition E\_K — VALID.** Checked: (i) zeros on $e$ are real zeros of $\phi_e$ with $|\tau|\le\sqrt n\tan(1/(2\sqrt n))\le0.51<1$ for
$n\ge400$, and Jensen's formula at radius 2 gives $\#(Z\cap e)\le\log_2(\Psi^*_e/|f(c_e)|)$; (ii) Φ is the supremum of a countable centred
Gaussian family; its members have variance $\le\sigma_{\rm E}^2$ by (3.2), Lemma K with $\rho=2$ (so $n\ge400$) and admissibility at $x=c_e$;
(iii) $\mathbb Ee^{\lambda Y^2}\le1+\lambda/((2\sigma^2)^{-1}-\lambda)\le2$ for $\lambda\le1/(4\sigma^2)$, and AM–GM; (iv) the second factor:
the colouring degree bound, Hölder over the classes, $|(c_e\cdot c_{e'})^n|\le e^{-n\delta^2/2}$, Gershgorin ($\lambda_{\min}\ge\frac12$, so
densities $\le\pi^{-|S|/2}$), and $\mathbb E\prod_{i\le l}|X_i|^{-b}\le(1+2\pi^{-1/2}/(1-b))^l\le4^l$ for $b\le\frac12$. The choice of
$\theta_{\rm E}$ meets both constraints; $C_0$ follows by Jensen's inequality.
*Numerics* (`code_audit_A/arc_zeros.py`, exact restriction of $f_{400}$ to a great circle, 20000 samples): one arc of length $n^{-1/2}$ has
mean $0.312$ zeros (Kac–Rice $1/\pi=0.318$), $\mathbb P\{Z\ge2\}=1.1\cdot10^{-2}$, no sample with 3 zeros; the per-arc exponential moment
$\frac1k\log\mathbb E\exp(\theta\sum_{e<k}Z_e)$ for $k$ arcs at spacing $D/\sqrt n$ ($D=1,2,4$; $\theta=\frac12,1$) is flat in $k=1,\dots,16$,
i.e. the $C_{\rm E}^{|\mathcal E|}$ behaviour.

**Lemma 6.1 — VALID** (see the remark under §1 for large $t$). (3.7) applies because $c_e\in C_j$; arcs have length $\ge\frac89\cdot\frac13n^{-1/2}$
and consecutive midpoints are $\ge\frac8{27}n^{-1/2}$ apart; the face $\mathbb F_i$ has diameter $<\pi$ (the extreme cosine is $(1-m)/(1+m)>-1$);
$A_2(t+3)^2\cdot8(7t+1)\le A_*(1+t)^3$.

## 4. Item 3: Propositions J\_K and J\_K^mix

**Proposition J\_K — VALID.** Re-derived step by step. Step 1: $2(d-2)^2<k$ for $k\ge24$ (since $\lceil\sqrt k/2\rceil\le\sqrt k/2+1$ and
$k/2>2\sqrt k+2$ iff $\sqrt k>2+2\sqrt2$); $\sum_{l\ge d}(l+1)2^{-l}=2(d+2)2^{-d}$; [CB] Lemma T(ii) applied with the Taylor polynomial of degree
$\le d-1$; the hypothesis $\nabla P\ne0$ on $Z(P)$ holds a.s. by [KL] 10.2 and (3.3). Step 2: Cauchy on unit polydiscs centred at real $x'$,
$|x'|\le R+2$, inside $D(0,2R+3)$; $\|D^2P\|_{\rm op}\le4t$; the grid point satisfies $|P(y)|\le\eta+\eta^2/(4K)\le2\eta$ because $\eta\le K$
($(d+2)2^{-d}\le1$). Step 3: (N2) at $\rho_J=2R+3$ needs $n\ge100m\rho_J^2=200\rho_J^2$, included in $n_J$; (N3) at $\rho=R+1$; box volume
$16\eta^3$; at most $(2(R+2)/h)^2$ grid points; $g=C(R)(d+2)2^{-d/4}$. Step 4: $\mathbb P(\bigcap_A\alpha\cap\bigcap_G\gamma)\le\min\le$ the
geometric mean, and the sum over splittings is $\prod(a^{1/2}+g^{1/2})$; both terms are $\le C'(R)e^{-(\log2/32)\sqrt k}$. The one-chart mean
$C_1(R)$ follows. Remark 7.1 is accurate: no step uses stationarity.

**Proposition J\_K^mix — VALID.** The same steps in dimension $k$: the Taylor tail is
$\le\Psi^*\sum_{l\ge d}\binom{l+k-1}{k-1}2^{-l}\le C_kd^{k-1}2^{-d}\Psi^*$; $\|D^2P\|_{\rm op}\le2kt$; the nearest point of $h_a\mathbb Z^k$ is
within $\eta/(2K)\le\frac12$; $g_a=C(R)K^k\eta=C(R)d^{k-1}2^{-d/2}$ since $t_a^{k+1}=2^{d/2}$; $2^{-d/8}\le\exp(-\frac{\log2}8(\kappa/4)^{1/k})$
and $4^{-1/k}\ge\frac12$ for $k\ge2$. Lemma N transfers to $k$-charts: $P_{c,O}(w)=P_{c,\bar O}(w,0)$, so $\Psi^*$ is a supremum over a
sub-polydisc (hence (N1), (N2) with the $m$-dimensional $\sigma_N$), and the $k$-chart vector is a sub-vector of the $m$-chart vector of (N3),
whose covariance is a principal submatrix (Cauchy interlacing). Mixing different $k_a$ in one family is harmless because every joint bound is
taken for the extended $m$-charts. A.s. regularity on each great $k$-sphere is [KL] 10.2 for the $k$-dimensional Kostlan ensemble, which is the
restriction of $f$ (its covariance is $(x\cdot y)^n$).

## 5. Item 4: §§8–9

**(3.5) and (3.8) — VALID.** Identity (a) and the formula $T'(u_*+h)=Ah/(1+b\cdot h)$ re-derived; (b) singular values from
$|P_{c'^\perp}Ov|^2\ge|v|^2/\varrho_*^2$; (c), (d) as stated. *Numerics* (`code_audit_A/recentring.py`, 20000 random configurations, $m=2,3$):
(a) holds to $2\cdot10^{-12}$; no singular value of $DT'(u_*)$ outside $[\varrho_*^{-2},\varrho_*^{-1}]$; $\max|T'(u_*+h)|/(2|h|)=0.95$ under
$|u_*||h|\le n/2$; in (3.8), $\max_{Q_j}|T_j|/(\sqrt ms)=0.48$, and segments go to segments.

**Corollary 8.2′, Lemmas 10.1′, 10.2′ — VALID.** Faà di Bruno with $|D^jT'(u_*)|\le j!$; at a chart centre $(f,\nabla f)\sim N(0,I_{m+1})$
(re-derived from the covariance formula of (N3) at $y=0$); the density bound uses $|\det L|^{-1}\le\varrho_*^{2m}\le2^m$. In 10.1′(a) the power
of $R+1$ is $m/p=\frac12$, as written. These are transplants of [KL] 7.3, 10.1, 10.2 whose only inputs are made uniform by 8.2′.

**(9.1) — VALID, for both parities of $n$.** $Z(f)=-Z(f)$ for every $n$. Components meeting $B\cup(-B)$ are disjoint and each contains a
point of the finite set $Z\cap(B\cup-B)$, which has $\le2\#(Z\cap B)$ points; every other component lies in one open cell; the antipodal map
preserves diameters, which gives the $N^{\ge\delta}$ version.

**(9.2), (9.3) — VALID.** The stability-lemma hypotheses (a), (b) hold on $\mathrm{Good}_j$; the tubes $W_\Gamma$ lie in $\operatorname{int}K_j^{+1}$,
resp. $\operatorname{int}K_j^{+2}$, by convexity. (9.3): the three cases are exhaustive.

**Lemma 9.4 — VALID.** $\mathbb E\tilde X_j\le\mathbb ES_j+M\,\mathbb P\{\sup|G_{r,j}|\ge\mu\}$; $S_j\le N(f;\hat C_j)$ because $K_j^{+2}\subset\operatorname{int}K_j^{+3}$;
the trichotomy (in $\operatorname{int}C_j$ / meets $\partial C_j$ / misses $C_j$) is exhaustive; the components meeting $\partial C_j$ are at most
$\#(Z\cap\partial C_j)$, covered by $\le4(s+1)$ arcs. Frame: a unit square meeting $W_j$ at $p$ lies in $N_j$ since
$\operatorname{dist}(q,\partial K_j)\le\sqrt2+\operatorname{dist}(p,K_j)<3+\sqrt2$; $\operatorname{area}(N_j)\le2\rho\operatorname{per}K_j+\pi\rho^2$
(Steiner outside, [KL] 9.6 inside); $|\mathcal U|\le\operatorname{area}(N_j)$ (disjoint interiors); every lattice edge meeting $W_j$ is an edge of a
square of $\mathcal U$; re-centring at $u_l$ with $|u_l|\le R_s+\sqrt2$ and (3.5)(c) gives $T'(U_l)\subset\bar B(0,\sqrt2)$; then the one-chart mean of
Proposition J\_K. The means need only the global NS16 mean, through $2\sum_JN(f;\operatorname{int}C_j)\le N(f)$ in §10; no per-cell local
limit is used or needed.

**(9.5), (9.6), Lemma 9.7, Lemma 9.8 — VALID.** Lemma 9.7: on $\alpha_j^c$, $\|D^2P_j\|_{\rm op}\le2mt$ on $\bar B(0,\rho+1)$; the nearest grid
point has $|\nabla P_j(y)|\le\frac32\mu'$ and $|P_j(y)|\le\mu'+\frac12\mu'+\frac18\mu'\le2\mu'$; (N2) gives $(q/2)^{2|A|}$; (N3) with box
volume $(4\mu')^{m+1}$ gives $g\le C(\rho,m)(1+t)^m\mu$; the splitting of §7 Step 4 gives $(q/2+g^{1/2})^{|S|}$. Lemma 9.8: $B_1$ by
finite-range independence ($\delta(\psi_j(K_j^{+2}),\psi_k(K_k^{+2}))\ge\delta(C_j,C_k)-4/\sqrt n>2\pi r/\sqrt n\ge2\theta_0$) and Hoeffding; $B_2$
by Lemma 9.7 and $\binom{|J_a|}kq^k\le(e|J|q/k)^k\le e^{-k}$; $B_3$ by [KL] 9.5 with row sums bounded through (3.7), uniformly in $s\ge16$,
$n$, $r$. Only one-cell probabilities of $\nabla G_r$ enter, as claimed.

## 6. Item 5: §§10–11

**Theorem A₊ — VALID.** The parameter order (n1) → (s) → $R_s,D_J,C_J,P_1$ → (M), $\bar\delta$ → (μ) ($P_c$ depends on $s$ only) → (r) → $P$ →
(n0) is acyclic: no parameter is chosen before a quantity it depends on. Checks: (μ) and (r) make the right side of (9.6) $\le\bar\delta/4+\bar\delta/4$;
(r) gives $\mu\sqrt{\bar\delta}\ge2m_H$ (by 10.1′(a), $m_H\le C_m(R_s+1)^{1/2}e^{-r^2/64}$) and $M\,\mathbb P\{\sup|G_{r,j}|\ge\mu\}\le\eta v_{\min}$;
[CB] Lemma H applies by (M) and (n0); in (E2) the $\tilde X_j$ of a class $J'_a$ are independent (functions of $F_r$ on sets at projective
distance $>2\theta_0$). Arithmetic: outside (E1)–(E6),
$N(f)\le2[\frac12(\nu+\eta)V+3\eta v_{\min}|J|]+2\eta v_{\min}|J|+2\eta v_{\min}|J|+2\eta v_{\min}|J|=(\nu+\eta)V+12\eta v_{\min}|J|\le(\nu+7\eta)V$,
using $v_{\min}|J|\le V/2$. The slowest event is (E3), $e^{-c\sqrt{|J|}}$ with $|J|\ge12n/s^2$. Inclusion in a union of measurable events
avoids any measurability question. Antipodal symmetry is used exactly twice, in (9.1) and in $2\sum_JN(f;\operatorname{int}C_j)\le N(f)$, and
both uses are correct for even and odd $n$.

**Corollary A₊1 — VALID**, given item (8) of the sheet ([KL] Theorem A at $m=2$, speed $n$). *Observation (not a fix):* Theorem C and item (8),
which holds for every $m$, give the same two-sided bound $\mathbb P\{|N(f_n)-\nu V_n|>\varepsilon V_n\}\le Ce^{-c\sqrt n}$ for every $m\ge2$.
**Corollary B′\_K1 — VALID** ($N=N^{\ge\delta}+N^{<\delta}$ and Theorem B′\_K with $\varepsilon/2$).

**Theorem B′\_K — VALID WITH FIX F1.** (i): $\psi_j$ is $n^{-1/2}$-Lipschitz, so a component of geodesic diameter $\ge\delta/\sqrt n$ has chart
diameter $\ge\delta$. (ii): the complement of the grid lines is a union of open squares of diameter $h\sqrt2<2h=\delta$; on $\mathrm{Good}_j$,
$\min(a,b)\le\min(a,M)+(b-M)_+$. (iii): the arcs from cell $j$ have their midpoints within $3/\sqrt n$ of $C_j$, so (3.7) with $s\ge16$ gives
$\le36A_2(1+t)^2$ cells, each with $\le n_h$ arcs: $A^{(\delta)}$-admissibility holds. The expansion
$\prod_J(1+e^{\theta(S_j-M)})=\sum_Be^{-\theta M|B|}e^{\theta\sum_BS_j}$ and Proposition E\_K on each sub-family give
$(1+e^{-\theta_1M}C_1'^{\,n_h})^{|J|}$; then Chebyshev. Every event runs at speed $|J|\asymp n$. The only defect is the dependency sentence
corrected by F1. Measurability of $N^{\ge\delta}$ is not checked (§11 says so); the probability is then an outer probability, and the proof
bounds it by inclusion in measurable events, so the theorem holds in that sense (as item (6) of the sheet does). The same applies to B″.

## 7. Item 6: §12

**Lemma T\_k — VALID.** (i): a component Γ contained in $Q$ is a compact connected $C^2$ hypersurface; Jordan–Brouwer gives the bounded
component $D_\Gamma$ with $\partial D_\Gamma=\Gamma$, and $D_\Gamma\subset\operatorname{conv}\Gamma\subset Q$ (a point outside $\operatorname{conv}\Gamma$ is joined
to infinity by a ray that avoids it); the flow-box and nodal-domain steps of [CB] Lemma T use nothing else that is planar. (ii), Step 7: each
bounded component $V_i$ of $\{p>t\}$ has $p=t$ on $\partial V_i$ and an interior maximum $>t$, which survives the perturbation $p+a\cdot x$ for
small $a$; Sard gives $a$ with $-a$ a regular value of $\nabla p$, so the points $z_i$ are nondegenerate, hence isolated in the complex variety
$\{g_1=\dots=g_k=0\}$ (holomorphic inverse function theorem), hence irreducible components of the intersection of the projective closures
(an isolated point of the affine part is isolated in the projective intersection), and Fulton's Example 8.4.6 bounds their number by
$\prod\deg g_l\le(d-1)^k$. If some $g_l$ is constant, $D^2p$ has a zero row everywhere, so no nondegenerate critical point exists and $\ell=0$.

**Lemma 12.1 and (12.1)–(12.3) — VALID.** A component Λ of $Z(f)\cap G$ lying in $\operatorname{relint}G$ is a component of $Z(f|_{\mathbb S_G})$
([KL] 9.2(a)); otherwise the component of $Z(f)\cap\chi(\Phi')$ through a point of $\Lambda\cap\chi(\Phi')$ lies in Λ; distinct Λ are disjoint;
unrolling the induction, an $l$-face is reached by $(k-l)!$ chains of facets; at $k=1$ the vertices carry no zeros a.s. (12.1): the components
meeting $B$ and those meeting $-B$ are exchanged by $x\mapsto-x$ (factor 2). (12.2): $\lceil s'\rceil\le s+1$ and $\le3^{m-1}$ faces. (12.3):
$y_i$ maps the affine plane of $\Phi'$ into a great $k$-sphere, $T(\Phi')\subset\mathbb R^k\times0$, and $|T|\le2|h|\le\sqrt k$ because
$|b\cdot h|\le\frac12$ for $n\ge m$.

**(12.4) — VALID WITH FIX F2.** The half-lattice count and $d(y_i(v),y_i(v'))\ge|v-v'|/(1+m)$ on $[-1,1]^m$ are right (when $x$ is not in the
face, measure from one centre within $t/\sqrt n$ of $x$; this doubles $t$ and changes only $A_{\mathcal G}$). The step to admissibility needs F2.

**Lemma H\_a — VALID.** Re-derived: $y\ge1$ in both parts; $\sum\min((S_j-M)_+,y)\ge y$ on the event; the telescoping weights $w_k$ vanish for
$k>\lceil y\rceil$ and satisfy $w_k\le\theta e^{\theta k}$ with $\theta k=\frac c4k^a(k/y)^{1-a}\le\frac c2k^a$ (as $k\le\lceil y\rceil\le2y$);
expanding the product over one class and using the hypothesis for every subset gives $(1+\beta)^{|J_b|}$. (ii): $\beta\le\theta C''$, and
Chebyshev gives $e^{-\theta y/2}=e^{-cy^a/8}$ when $C''|J|\le y/2$, i.e. $x\ge2PC''|J|$. (i): $(M+k)^a\ge2^{a-1}(M^a+k^a)$ and
$\frac c42^{1-a}=c2^{a-1}2^{-2a}<c2^{a-1}$ give $\beta\le\theta A(M)$ with $A(M)\to0$. For $a=\frac12$ this is [CB] Lemma H.

**Lemma 12.6 — VALID.** Change (1) is (12.1) restricted to the facets of $Q_j$, with $\mathbb EN^\circ(G)\le C_2$ (Proposition E\_K for arcs,
J\_K^mix through (12.3) for $k\ge2$). Change (2): a component contained in $W_j$ lies in an open unit cube or meets a lattice facet at a point of
$W_j$, and every closed unit cube containing that point meets $W_j$; Lemma 12.1 applies a.s. (countably many vertices);
$\operatorname{vol}N_j\le C_m(s+1)^{m-1}$ by Steiner's formula outside (quermassintegrals are monotone under inclusion of convex bodies) and by
$\rho\cdot$(surface area) inside; re-centring puts every unit cube and every face piece inside $\bar B(0,\sqrt m)$. Facets shared by two cubes
are counted twice, which only over-counts.

**Theorem C: the change list of 12.7 is complete; VALID WITH FIX F2.** I checked every step of §10 for a hidden use of $m=2$. The replacements
are (9.1)→(12.1), Lemma 6.1→(12.4), Lemma 9.4→Lemma 12.6, (E1)→(E1$_k$), and (E3)→J\_K^mix with Lemma H$_{1/m}$; (s1), (s2), $R_s$, $P_1$,
the power $(R_s+1)^m$ in (r) and $n_0\ge ms^2,n_J(\sqrt m)$ are adjusted; (9.2), (9.3), (9.5)–(9.8), (E2), (E4)–(E6), the means and the
conclusion are dimension-free. Nothing else uses $m=2$. Re-derivations:
- (E1$_1$): $|\mathcal G^{(1)}|\log C_{\rm E}\le2m3^{m-1}(s+1)^{m-1}|J|\log C_{\rm E}\le\frac12\theta_{\rm E}x$ by (s1$_m$), so Chebyshev gives
  $e^{-\theta_{\rm E}x/2}$: speed $|J|$ (with the constant of F2).
- (E1$_k$), $2\le k\le m-1$: greedy colouring of $\mathcal G^{(k)}$ (repeated pieces fall into different classes) into
  $P_{\mathcal G}\le1+A_{\mathcal G}(1+D_J(\sqrt m))^m$ classes; J\_K^mix for the $k$-charts $(c_G,O_G)$, $E_G\subset\bar B(0,\sqrt m)$, gives the
  hypothesis of Lemma H$_{1/k}$ for $\tilde N_G\ge N^\circ(G)$; Lemma H$_{1/k}$(ii) needs $x\ge\max(P_{\mathcal G},2P_{\mathcal G}C''|\mathcal G^{(k)}|)$, and
  $2P_{\mathcal G}C''|\mathcal G^{(k)}|\le4m3^{m-1}P_{\mathcal G}C''(s+1)^{m-1}|J|\le x$ is exactly (s1$_m'$). Speed $(x/P_{\mathcal G})^{1/k}\asymp|J|^{1/k}$.
- (E3) for $m\ge3$: J\_K^mix with $k_a=m$ and $E_j=K_j^{+2}\subset\bar B(0,R_s)$, classes from (3.7); Lemma H$_{1/m}$(i) with
  $M\ge M_0(C_J,c_J,\frac1m,\eta v_{\min},P_1)$. Speed $|J|^{1/m}\asymp\sqrt n$; this is the slowest event.
- Conclusion: $N(f)\le(\nu+\eta)V+6\eta v_{\min}|J|+2\eta v_{\min}|J|+2\eta v_{\min}|J|+2(m-1)!\,(m-1)x\le(\nu+7\eta)V$.

**Theorem B″: the change list of 12.8 is complete; VALID WITH FIX F2.** (ii′): a connected set of diameter $\ge\delta>h\sqrt m$ is not inside
one open cube of $h\mathbb Z^m$, so it meets $H_h$, at a point of a closed $(m-1)$-cube of the lattice that meets $K_j^{+2}$; Lemma 12.1 with
$\chi=\psi_j$ gives $N^{\ge\delta}(f_j;K_j^{+2})\le S^{(\delta)}_j$; the truncation inequality is that of §11. (iii′), re-derived:
(1) pigeonhole over $\le n_h$ pieces, with $N^\circ\le\tilde N$; (2) every point of a piece is within $3/\sqrt n$ of $C_j$ (the $(m-1)$-cubes
have diameter $h\sqrt{m-1}<\frac12$ and meet $K_j^{+2}$, so they lie in $K_j^{+3}$), so one arc per cell of a class is admissible by (3.7),
and Proposition E\_K with Chebyshev bounds the arc part by $\prod C_{\rm E}e^{-\theta_{\rm E}\kappa'_j}$; (3) the re-centred pieces of distinct
cells of a class are $D_J(\sqrt m)/\sqrt n$-separated (the projective angle is a metric), and J\_K^mix bounds the part with $k\ge2$;
(4) $\mathbb P(A_1\cap A_2)\le\min\le\sqrt{\mathbb P(A_1)\mathbb P(A_2)}$; (5) a union over $\le n_h^{|B|}$ choices; (6)
$\kappa'^{1/k}\ge\kappa^{1/(m-1)}/(n_h(m-1)!)$ for $k\le m-1$ (both when $\kappa\ge n_h(m-1)!$ and when $\kappa'=1$), and
$e^{-\theta\kappa'}\le e^{-\theta\kappa'^{1/(m-1)}}$ for arcs. So the joint tails are $\prod C_he^{-c_h\kappa_j^{1/(m-1)}}$, and Lemma
H$_{1/(m-1)}$(i) gives speed $|J|^{1/(m-1)}$. The boundary term (12.1) is still needed in B″, so (E1$_{m-1}$) also runs at speed $|J|^{1/(m-1)}$.

**12.10 (full speed for $m\ge3$, conditional) — VALID as a conditional statement.** Under Lemma U\_K^{(k)}, $2\le k\le m-1$, the pieces with
$k\ge2$ get joint tails $\prod Ce^{-c\kappa}$; in (iii′) pieces of different dimensions in one class are combined by the same geometric-mean
device over at most $m-1$ types, which keeps exponential tails; Lemma H$_1$(i), (ii) give speed $|J|\asymp n^{m/2}$ for (iii′) and (E1$_k$), and
every other event already runs at speed $|J|$. Points (2)–(3) after the claim are labelled sketch and heuristic; they are not claims and I did
not check them. **Remark 12.9 — VALID** (not used anywhere).

## 8. Item 7: the exponent $n^{m/(2(m-1))}$

**VALID (re-derived).** $|J|=(m+1)K^m$ with $K=\lceil2\sqrt n/s\rceil$ and $s$ fixed (it depends on $m,\varepsilon,\delta$), so $|J|\asymp n^{m/2}$.
The events of Theorem B″ run at these speeds: (E1$_1$), (E2), (E4)–(E6) at $|J|$; (E1$_k$) at $|J|^{1/k}$, $2\le k\le m-1$; (iii′) at
$|J|^{1/(m-1)}$. The minimum is $|J|^{1/(m-1)}\asymp n^{m/(2(m-1))}$, attained by (E1$_{m-1}$) and (iii′). Checks: for $m=2$ the formula gives $n$
(Theorem B′\_K); $m/(2(m-1))>\frac12$ for every $m$, so B″ improves on the speed $\sqrt n$ that Theorem C gives for $N^{\ge\delta}\le N$; it is
$\frac34$ for $m=3$ and tends to $\frac12$ as $m\to\infty$. The loss has one source: a count $\ge\kappa$ on a $k$-piece forces a polynomial
approximation of degree $\asymp\kappa^{1/k}$ (Lemma T\_k), hence tails $e^{-c\kappa^{1/k}}$, and Lemma H\_a turns these into speed $|J|^{1/k}$.
So the exponent is exactly what the argument gives, not an artefact of the bookkeeping.

## 9. Item 8: novelty

**Verdict: NEW AS FAR AS WE CAN TELL** for Theorems A₊, B′\_K, C and B″; Corollary A₊1 (and its extension to all $m\ge2$, §6) is new as the
combination of these with item (8).

*Searches* (03:58–04:12 AM PST; third-party files only in /tmp). Seven web searches: Kostlan / random real algebraic hypersurfaces with number
of components, upper tail, concentration, large deviations and rarefaction; nodal domains of spherical ensembles; giant components of excursion
sets; numbers of ovals of Kostlan curves; low-degree approximation. Twenty-five arXiv API queries sorted by date, on abstracts: Kostlan ∧
concentration; Kostlan ∧ components; "nodal components" ∧ concentration; "upper tail" ∧ nodal; Kostlan ∧ "large deviation"; "Betti numbers" ∧
"random real algebraic"; "connected components" ∧ Kostlan; "nodal domains" ∧ "large deviation"; "number of components" ∧ "exponential
concentration"; "Bargmann-Fock" ∧ concentration; "excursion sets" ∧ "number of components" ∧ concentration; "Betti numbers" ∧ Gaussian ∧
concentration; "Betti numbers" ∧ "real algebraic" ∧ random; Kostlan ∧ tail; nodal ∧ Kostlan ∧ deviation; "random algebraic" ∧ concentration ∧
components; "nodal set" ∧ "concentration inequality"; rarefaction ∧ "real algebraic"; author Gass ∧ Gaussian; Kostlan ∧ Betti; nodal ∧ Kostlan;
"stretched exponential" ∧ nodal; nodal ∧ concentration ∧ sphere; "random homogeneous polynomials" ∧ components; "Betti numbers" ∧
concentration ∧ random. Read in the source: Rivera–Vanneuville arXiv:1711.05009 (§1); McAuley arXiv:2601.04002 (introduction, Corollary 2.5);
Diatta–Lerario arXiv:1812.10137; Ancona arXiv:2009.11951; Aguirre–Nguyen–Wang arXiv:2402.08773 (Theorems 2.4, 2.9); Lakshmi Priya
arXiv:2012.10302; Lerario–Lundberg arXiv:1212.3823; abstracts of the other items below.

*Closest results, and why they do not cover the claims.*
- Rarefaction (Gayet–Welschinger; Diatta–Lerario, Theorem 8 of the arXiv version; Ancona): exponentially small probabilities for counts of the
  order of the *maximal* count, not for $(\nu+\varepsilon)V_n$. These supply the low-degree-approximation mechanism used in Proposition J\_K,
  through [CB].
- Lower tail: Beliaev–Muirhead–Rivera, Corollary 2.18 of arXiv v3 (speed $n^{m/(m+2)}$), and item (8) of the sheet (speed $n^{m/2}$).
- Rivera–Vanneuville §1: for Kostlan polynomials concentration "is not known (neither from below nor from above)". McAuley (2026): only weaker
  lower bounds for general fields, and superpolynomial (not exponential) concentration for stationary fields on $\mathbb R^d$.
- Muirhead–Wigman, arXiv:2406.09659 (Probab. Theory Related Fields, 2026): volume concentration of the giant component of excursion sets on
  the sphere, not the component count. Lakshmi Priya and Nazarov–Sodin (2009): eigenfunction fields only.
- Aguirre–Nguyen–Wang: $m=1$; Theorem 2.4 is a large-deviation bound far above the mean, Theorem 2.9 a two-sided bound at speed
  $\sqrt n/\log^{D_2}n$ for roots in an interval of length $\asymp\sqrt n$; no claim is made for $m=1$.
- Newer items, none about upper tails near the mean: Kişisel–Bayraktar arXiv:2604.18350 (expected numbers of large components and nests of
  Kostlan curves); Azaïs–Dalmao–De Castro arXiv:2606.17665 (tails of the supremum of the Kostlan field); Ancona–Gass–Letendre–Stecconi
  arXiv:2501.10226 (cumulants and limit theorems for zeros and critical points); Subag arXiv:2303.11924 (large polynomial systems);
  Ghosh–Ramachandran–Shekhar arXiv:2605.29095 (mean number of components of random lemniscates); Lerario–Lundberg arXiv:1212.3823 (reports
  Sarnak's letter, which concerns the real Fubini–Study ensemble, not Kostlan's).

*What is new and what is transplanted.* The probabilistic mechanism is that of [CB] Theorems B and B′ (the sheet's items (5), (6)), run on the
finite-range decomposition of [KL] (item (8)). New, as far as we can tell, are the Kostlan inputs that replace stationarity: Lemma K
(uniform-in-$n$ bounds for the complexified kernel in centred gnomonic charts), Lemma N, the uniform one-cell estimates of §§8–9, and for
$m\ge3$ the face recursion with Lemma T\_k (refined Bézout) and Lemma H\_a. These are natural, but I found them nowhere.

## 10. Numerics (`targets/kostlan-upper-tail/code_audit_A/`; evidence only)

Each script ran on one core, `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 <name>.py > <name>.out`, at most two at a
time; every file is below 25 KB.

| Script | What it tests | Result |
|---|---|---|
| `lemma_k_adversarial.py` | Lemma K with $w,w'$ chosen to **maximise** the left side (Nelder–Mead with restarts on $|w|=|w'|=\rho$; by the docstring's reduction $m\le3$ covers all $m$); $\rho\in\{\frac12,1,2,3,5\}$, $n=\lceil100\rho^2\rceil$ and $4\times$; $\sqrt n\delta\in[0,12]$ and up to $\sqrt n\pi/2$ | see §10.1 |
| `n3_joint.py` | (N3): exact joint covariance of $(P_j(y_j),\nabla P_j(y_j))_j$ from $\mathbb E\partial^\alpha P_j\partial^{\alpha'}P_k=\partial^\alpha_w\partial^{\alpha'}_{w'}(z_j\cdot z_k)^n$; $m=2,3$; $\rho=1,2$; 2–6 centres on lines and triangles; adversarial $y_j$ | off-diagonal entries $\le1.4\cdot10^{-14}\times$ the Lemma K bound; diagonal blocks $\lambda_{\min}\ge25\lambda_0$ ($\rho=1$), $\ge56\lambda_0$ ($\rho=2$); joint $\lambda_{\min}\ge\lambda_0/2$ for all tested $D\ge3$ ($\rho=1$), $D\ge6$ ($\rho=2$); singular at $D=2\rho$ (two chart points on one sphere point), consistent with the proof's large $D_N$ |
| `recentring.py` | (3.5)(a)–(c) and (3.8), 20000 random configurations | (a) to $2\cdot10^{-12}$; no singular value outside $[\varrho_*^{-2},\varrho_*^{-1}]$; $\max|T'|/(2|h|)=0.95$; $\max|T_j|/(\sqrt ms)=0.48$; segments to segments |
| `arc_zeros.py` | zeros of $f_{400}$ on arcs of length $n^{-1/2}$ of one great circle (exact restriction, 20000 samples, mesh $n^{-1/2}/50$) | mean $0.312$ (Kac–Rice $0.318$); $\mathbb P\{Z\ge2\}=0.011$; $\mathbb Ee^{Z}=1.57$, $\mathbb Ee^{2Z}=3.45$; per-arc log-moment of $k$ arcs flat in $k\le16$ for spacings $D=1,2,4$ |

The constructor's `code_A/check_lemmas.out` (random $w$; Lemma K ratio $\le0.32$, (N3) ratio $\ge8$, covariance formula to $3\cdot10^{-14}$, arc
mean $0.318$) is consistent with these; its Lemma K test did not probe the worst case, which the adversarial test above does.

**10.1 Lemma K, adversarial** (complete run, $m=1,2,3$; finished 04:38 AM PST). First inequality: the ratio $\max|\cdot|/q$ is $\le1$
throughout; its largest value is exactly 1, at $\delta=0$, where $w=w'$ attains $1+\rho^2/n$, and on the 264 printed rows with $\delta>0$ it is
at most $0.9991$. Second
inequality: the largest value of $n\log\max|\cdot|-6\rho^2+n\delta^2/8$ over the whole grid is $-1.09$ ($\rho=\frac12$, $n=100$, $\sqrt n\delta=1.5$;
ratio $0.33$). A finer scan in δ ($m=2$, $n=\lceil100\rho^2\rceil$) gives the largest values $-1.09,-4.34,-17.4,-39.1,-108.6$ for
$\rho=\frac12,1,2,3,5$, at $\sqrt n\delta\approx2.64\rho$. This matches the small-angle computation: the maximum is attained with $z,z'$ tilted
towards each other, $\max|\cdot|\approx(1+\rho^2/n)\cos(\delta-2\rho/\sqrt n)$, so the exponent is $\approx-5\rho^2-\frac12(t-2\rho)^2+\frac18t^2$
($t=\sqrt n\delta$), maximal at $t=\frac83\rho$ with value $-\frac{13}3\rho^2$. So (K2) holds with a margin $e^{-4.3\rho^2}$, which vanishes only in the
trivial limit $\rho,\delta\to0$ where both sides tend to 1; for large $\sqrt n\delta$ the margin is hundreds or thousands in the exponent.

## 11. Overall verdicts

- **Theorem A₊** ($m=2$: $\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-c\sqrt n}$): **VALID.**
- **Corollary A₊1** ($m=2$, two-sided at speed $\sqrt n$): **VALID**, given item (8); by Theorem C it extends to every $m\ge2$.
- **Theorem B′\_K** ($m=2$: $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)4\pi n\}\le Ce^{-cn}$): **VALID WITH FIX F1** (a dependency statement;
  the proof is complete).
- **Theorem C** ($m\ge2$: $\mathbb P\{N(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-c\sqrt n}$): **VALID WITH FIX F2** (a constant depending only on $m$).
- **Theorem B″** ($m\ge3$: $\mathbb P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le C\exp(-cn^{m/(2(m-1))})$): **VALID WITH FIX F2.**
- **§12.10** ((b) at the full speed $n^{m/2}$ for $m\ge3$, conditional on Lemma U\_K^{(k)}, $2\le k\le m-1$): **VALID as a conditional
  statement**; Lemma U\_K^{(k)} is open.
- **Novelty: NEW AS FAR AS WE CAN TELL** (F3 corrects two citations in the constructor's literature paragraph).

The file's own status line ("(a) is proved, (b) is proved for $m=2$, and (c) is proved for every $m\ge3$ at speed $\sqrt n$; (b) for $m\ge3$
… only at the slower speed") is accurate.

## 12. Text I would accept on the N095 sheet

A new item after (8) in the answer, in the sheet's style (one paragraph):

```latex
\item[(9)] \emph{Part (b): the upper tail for Kostlan's ensemble.} Let $f_n$, $N(f_n)$ and $\nu_{BF}$ be as in (8), $V_n=\operatorname{vol}(\mathbb S^m)\,n^{m/2}$,
and let $N^{\ge\delta}(f_n)$ be the number of components of $Z(f_n)$ of geodesic diameter at least $\delta/\sqrt n$. For every $m\ge2$, $\varepsilon>0$
and $\delta\in(0,1]$ there are $c,C>0$, depending only on $m$, $\varepsilon$ and $\delta$, such that for all $n\ge1$
\[
\P\{N(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-c\sqrt n},\qquad \P\{N^{\ge\delta}(f_n)>(\nu_{BF}+\varepsilon)V_n\}\le Ce^{-cn^{s'_m}},
\]
with $s'_2=1$ (the natural speed $n^{m/2}$) and $s'_m=m/(2(m-1))$ for $m\ge3$. With (8), $N(f_n)$ concentrates at speed $\sqrt n$ in both directions
for every $m\ge2$. This is new as far as we can tell: Rivera--Vanneuville \cite{RV19} state that concentration for Kostlan polynomials is not
known in either direction, and the rarefaction bounds \cite{GW11,DL22,Anc20} concern counts of the order of the maximal count. The proofs are
those of (5) and (6), run on the finite-range decomposition of (8); new are bounds for the complexified Kostlan kernel in centred gnomonic
charts, uniform in $n$, which replace stationarity, and, for $m\ge3$, a recursion over the faces of the cell boundaries (pieces of great
$k$-spheres, on which $f_n$ is the $k$-dimensional Kostlan ensemble) with a $k$-dimensional version of the box-count bound (refined B\'ezout
theorem). Still open: the speed $n^{m/2}$ for $N(f_n)$ for every $m\ge2$, and for $N^{\ge\delta}(f_n)$ for $m\ge3$; the latter would follow from
exponential joint tails for the component counts of the $k$-dimensional Kostlan ensemble in separated boxes of size $O(n^{-1/2})$,
$2\le k\le m-1$, a Kostlan analogue of Lemma~U.
```

In "Still open", the clause "in part (b), the upper tail for Kostlan's ensemble on $\mathbb S^m$, $m\ge2$, at any exponential speed (natural rate
$e^{-cn^{m/2}}$)" would become "in part (b), the upper tail for Kostlan's ensemble at the natural speed $n^{m/2}$ (proved for $N^{\ge\delta}$ when
$m=2$)"; the trigonometric ensemble stays open in both directions.

## 13. Confirmation of version 2

**CONFIRMED** (04:50 AM PST, Mon Dec 21 2026). `constructor_A.md` version 2 has md5 `677e13fcdd124f016add95830fe619ba` and 686 lines, and
equals HEAD. I checked it against `git diff aacf8582 HEAD` (version 1 at aacf8582 has md5 `16cc21d1…`; 12 insertions, 7 deletions, six hunks).
It applies F1–F3 exactly as specified in §1 and changes nothing else.
- **F1.** The sentence in §11 is my replacement word for word. Ledger row 12 now reads "as 11 without Lemma H; 5 only through its one-chart
  mean (Lemma 9.4); 3 for the grid arcs". Keeping "; 3 for the grid arcs" is correct: F1 replaced only the quoted phrase, and the clause is true,
  because row 3 is Proposition E\_K, which §11(iii) applies to the δ-grid arcs $\mathcal E^{(\delta)}$.
- **F2.** (12.4) now says $(\frac32)^mA_{\mathcal G}$-admissible, and (E1$_1$) and (s1$_m$) evaluate $\theta_{\rm E}$, $C_{\rm E}$ at
  $(\frac32)^mA_{\mathcal G}$. No other place uses the admissibility constant of $\mathcal G^{(1)}$; B″ inherits (s1$_m$) from 12.7.
- **F3.** arXiv:2501.10226 is credited to Ancona, Gass, Letendre and Stecconi, with its title. Lakshmi Priya is no longer cited for "not known",
  which now cites Rivera–Vanneuville §1 alone, with the quotation. McAuley is added. Its description is word for word that of F3 and is accurate:
  the sheet lists arXiv:2601.04002 as its most recent confirmation of openness, and Corollary 2.5 there is superpolynomial concentration for
  stationary fields on $\mathbb R^d$ (under covariance decay faster than every power).
- The only other change is the "Version 2" note under STATUS, which describes the changes accurately.

Optional, not required: the one-line reason for the constant in F2 ($c_e$ and $c_G$ lie on one arc of length $\le n^{-1/2}$, so
$\delta(c_e,c_G)\le1/(2\sqrt n)$) is given in §1 and could be added to the proof of (12.4).
