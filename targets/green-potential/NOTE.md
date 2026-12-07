# N006 / P011-Q3 — Are the Green-potential sufficient conditions of NTV (Thm 8.2, 8.3) necessary for the two-weight Hilbert transform?

Author: Curated by Paata Ivanisvili. Status of this note: written by the note-writer (first pass). §3–§6 were updated with constructor A's results (constructor_A.md,
version 3). The claims ledger is at the end; every claim carries a tag. All [proved] entries are awaiting hostile audit and blind
reconstruction.

## 1. Source (verbatim, exact location)
F. Nazarov, S. Treil, A. Volberg, *Bellman functions and two weight inequalities for Haar multipliers*, J. Amer. Math. Soc. 12
(1999), no. 4, 909–928, DOI 10.1090/S0894-0347-99-00310-0, arXiv:math/9711209. §8 "Hilbert transform. Sufficient conditions via
Green's potentials", p. 29 of the arXiv PDF (source TeX `data/src/P011/main.tex`, lines 2009–2026); Theorems 8.2, 8.3 on p. 30
(TeX lines 2082–2118).

> Another kind of results is represented very well by the following theorem of Dechao Zheng in [Z]: $H$ is bounded from
> $L^2(w^{-1})$ to $L^2(v)$ if for a positive number $\eta$ $\sup_{z \in {\mathbb D}} v^{1 +\eta}(z) w^{1 +\eta}(z) < \infty$.
> Sarason asked a question essentially equivalent to the question whether one can get rid of $\eta$. The counterexample of
> Nazarov [N] shows that $\eta$ cannot be made $0$. [...] Here we add another list of sufficient conditions to the existing
> collection of such conditions. We do not know whether our list represent necessary conditions. Most probably it does not.
> However, our conditions are completely different of those found before.

Journal version (quoted in the openness check): "However these conditions are most probably not necessary."

## 2. Precise statement (normalisations fixed)
* $m$ = normalised arc length on $\mathbb T$; $dA$ = area measure on $\mathbb D$.
* For a function (or finite positive measure) $f$ on $\mathbb T$, $f(z)=\int P_z f\,dm$ is its Poisson extension,
  $P_z(t)=\frac{1-|z|^2}{|1-\bar z t|^2}$. (The TeX prints the denominator without the square — a misprint.) So $f(z)^2\neq f^2(z)$.
* For real harmonic $u$: $u'=\partial u/\partial z=\tfrac12(u_x-iu_y)$ (holomorphic), hence $|u'|=\tfrac12|\nabla u|$.
* $G(z,\zeta)=\log\bigl|\frac{1-\bar z\zeta}{z-\zeta}\bigr|\ge 0$, $G(\mu)(z)=\int_{\mathbb D}G(z,\zeta)\,d\mu(\zeta)$, $G(f)=G(f\,dA)$.
  Correct normalisation: $\Delta G(\mu)=-2\pi\mu$ (the source writes $\Delta G(\mu)=\mu$; irrelevant since all conditions carry an
  arbitrary constant $C$). Green's formula: for $\phi\in C^2(\mathbb D)\cap C(\overline{\mathbb D})$,
  $\phi(z)=P[\phi|_{\mathbb T}](z)-\frac1{2\pi}G(\Delta\phi)(z)$.
* $H$ as in the source: $H(\sum a_k e^{ik\theta})=-i\sum_{k\ge0}a_ke^{ik\theta}+i\sum_{k<0}a_ke^{ik\theta}$, i.e. $H=i(I-2P_+)$,
  $P_+$ the Riesz projection onto $k\ge0$. It differs from the conjugate function by the rank-one map $f\mapsto -i\hat f(0)$.
* "$H:L^2(w^{-1})\to L^2(v)$ bounded" means $\int|Hf|^2v\,dm\le C\int|f|^2w^{-1}dm$. Writing $f=\phi w$ this is
  $\|H(\phi w)\|_{L^2(v)}\le C\|\phi\|_{L^2(w)}$: in the notation of Lacey–Sawyer–Shen–Uriarte-Tuero, $\sigma=w$, $\omega=v$. The
  second form makes sense for finite positive measures $w,v$ (weights may vanish on sets).
* Conditions (all with some finite $C$, for all $z\in\mathbb D$):
  (8.1) $\sup_z w(z)v(z)<\infty$; (8.2) $G(|v'|^2w)\le Cv$; (8.3) $G(|w'|^2v)\le Cw$;
  (8.4) $\|H_0\|_{L^2(w^{-1})\to L^2(v)}<\infty$, $(H_0f,g)=\int_{\mathbb D}f(z)g(z)\bigl|\frac{w'}{w}\bigr|\bigl|\frac{v'}{v}\bigr|(1-|z|)\,dA$;
  Thm 8.3: $K=G(|w'v'|)$, $M=G\bigl(Kw\frac{|w'v'|}{wv}\bigr)$, $N=G\bigl(Kv\frac{|w'v'|}{wv}\bigr)$; (8.5) $M\le Cw$, (8.6) $N\le Cv$.
* Ambiguity: Thm 8.3 says (8.5)+(8.6) "together are sufficient for the boundedness of $H$", but the preceding Remark presents
  them as the analogue for $H_0$ of the testing Theorem 0.3; its proof is "left to the reader". For necessity this does not
  matter: we ask whether boundedness of $H$ implies (8.5), (8.6).

**Question Q(X)** for X ∈ {(8.2), (8.3), (8.4), (8.5), (8.6)}: does boundedness of $H:L^2(w^{-1})\to L^2(v)$ imply X?
A negative answer = a pair $(w,v)$ with $H$ bounded and X failing (for every $C$).
Variants: Q-meas (finite positive measures, form $H(\cdot\,w):L^2(w)\to L^2(v)$); Q-quant (is the constant in X bounded by a
function of $\|H\|$? — refuted by a family with bounded $\|H\|$ and exploding constants; a gluing argument turns such a family
into a single pair).

## 3. Known results (with sources)
* NTV Thm 8.2: (8.1)–(8.4) sufficient. Their proof starts from $|\int Hf\cdot g\,dm|\le C\int_{\mathbb D}|f'||g'|(1-|z|)\,dA$
  and bounds this *positive* form, so (8.1)–(8.4) in fact imply boundedness of $B(f,g)=\int|f'||g'|(1-|z|)dA$ on
  $L^2(w^{-1})\times L^2(v^{-1})$ — the continuous analogue of uniform boundedness of all Haar multipliers. Thm 8.3: stated only.
* Dyadic analogue (NTV Thms 0.1–0.3): for the family $T_\sigma$ the analogues (1.1)–(1.3) + testing for $T_0$ are necessary and
  sufficient. (1.2) is the average over sign choices of the testing condition on $\chi_J w$.
* Zheng (JFA 138 (1996)): $\sup_z v^{1+\eta}(z)w^{1+\eta}(z)<\infty$ ($\eta>0$) suffices; Nazarov (1997 preprint): $\eta=0$ does
  not suffice (Sarason's conjecture fails); Treil–Volberg–Zheng (Rev. Mat. Iberoam. 13 (1997)): Orlicz refinements.
* One weight (Hunt–Muckenhoupt–Wheeden 1973): $H$ bounded on $L^2(v)$ iff $v\in A_2$; this is the case $w=1/v$.
* Two weights, solved: Lacey–Sawyer–Shen–Uriarte-Tuero (Duke 163 (2014), arXiv:1201.4319) and Lacey (Duke 163 (2014),
  arXiv:1301.4663): for locally finite positive Borel measures $\sigma,\omega$ on $\mathbb R$ without common point masses,
  $H_\sigma:L^2(\sigma)\to L^2(\omega)$ is bounded (uniformly over the hard truncations $H_{\epsilon,\delta}$) iff the full Poisson $A_2$
  condition $\sup_IP(\sigma,I)P(\omega,I)<\infty$, $P(\nu,I)=\int\frac{|I|}{|I|^2+\mathrm{dist}(x,I)^2}d\nu$ (main theorem `t:main` of arXiv:1201.4319, checked in the TeX), and the two testing conditions
  $\int_I|H(\chi_I\sigma)|^2d\omega\le\mathfrak T^2\sigma(I)$, $\int_I|H(\chi_I\omega)|^2d\sigma\le\mathfrak T_*^2\omega(I)$ hold, with
  $\|H_\sigma\|\simeq\sqrt{\mathcal A_2}+\mathfrak T+\mathfrak T_*$. Hytönen (Proc. LMS 117 (2018), arXiv:1312.0843): common point masses.
* Pivotal/energy: NTV's pivotal condition is sufficient (with $A_2$ + testing); Lacey–Sawyer–Uriarte-Tuero (J. Funct. Anal. 263
  (2012), arXiv:1001.4043, Theorem `t.example`, checked in the TeX) show the dual pivotal condition is **not necessary**:
  $\omega$ = Cantor measure, $\sigma=\sum_{k,j}(2/9)^k\delta_{z^k_j}$ with $z^k_j$ the zero of $\mathcal H\omega$ in the $k$-th generation gap
  $G^k_j$ (not the centre: with atoms at the centres the inequality "appears" to fail, per the authors). Boundedness is derived
  from their energy-hypothesis theorem after checking $A_2$, testing and energy. Audit point: their derivation of the weak
  boundedness property from $A_2$ + testing is written only for measures without point masses (and $\sigma$ is atomic). The
  2014 characterisation route avoids it. Constructor A re-verifies $A_2$ and both testing conditions on all intervals and all
  truncations (constructor_A §6.6), so the results here do not depend on the source's verification.
* Necessity of (8.1): $[H,b_z]$ ($b_z$ a Blaschke factor) is rank one with norm $2\sqrt{w(z)v(z)}$, so $\sup_z w(z)v(z)\le\|H\|^2$
  (classical type of argument from the Toeplitz-product literature; proof in constructor_A.md §2).
* No later work on (8.2)–(8.6) (273 citing works scanned in the openness check).

## 4. Case split
(a) One-weight case $w=1/v$, $v\in A_2$ (power weights, products, log factors): **all** conditions hold (constructor A, Prop. 2)
    → not decisive. Mechanism: (8.2)/(8.3) = Poisson entropy bounds via $\Psi=v\log(vw)$, $K$ = Jensen gap
    ($|\nabla\log w|^2=-\Delta\log w$), (8.4) = Carleson embedding + Muckenhoupt.
(b) Two weights, (8.2)/(8.3)/(8.5)/(8.6): Poisson *tails* suffice. If $w$ is concentrated near points far from $\mathrm{supp}\,v$, then
    $v(z)\simeq\mathrm{Im}z$ near $\mathrm{supp}\,w$ and $G(|v'|^2w)/v$ is comparable to the logarithmic potential of $w$; separated
    supports make $H$ trivially bounded. Settled (constructor A, Thm. 3).
(c) (8.4): separated supports never break it (constructor A, Lemma 4), and neither do bounded weights (Lemma 7). Genuine
    interaction of unbounded weights is needed. Testing $H_0$ on $g=v$ gives the necessary condition $\sum_z w(\{z\})P(v,G_z)^2<\infty$
    (a global dual pivotal sum), which fails for the LSUT pair. Settled (constructor A, Thms. 5, 6, with §6.6).
(d) Measures vs absolutely continuous weights: truncate + smear the Cantor pair (uniform bounds by an oscillation argument),
    then glue rescaled copies (constructor A, Thm. 6).

## 5. Forbidden / false routes
* (8.1) is necessary — it cannot be the failing condition.
* Bounded weights: $G(|v'|^2)=\frac\pi4(P[v^2]-v^2)$, hence $G(|v'|^2w)\le\frac\pi4\|w\|_\infty\|v\|_\infty\,v$ (same for (8.3)).
  A counterexample needs unbounded weights (or a family with $\|w\|_\infty\|v\|_\infty\to\infty$ at bounded $\|H\|$).
* Homogeneous (scale-invariant) pairs such as $w=|x|^a\chi_{x<0}$, $v=x^{-a}\chi_{x>0}$: all conditions reduce to finite angular
  integrals and hold (heuristic check only).
* (Corrected.) An earlier heuristic here claimed that a single point-mass concentration cannot break (8.2) and that a Carleson-sum
  failure over many gaps at all scales is needed. **This is false:** one smeared atom of $w$ at positive distance from
  $\mathrm{supp}\,v$ already makes the constants in (8.2), (8.3), (8.5), (8.6) of size $\log(1/\text{width})$ at bounded $\|H\|$, and a
  sequence of such atoms gives a single pair (constructor A, Thm. 3, Cor. 3'). The multi-scale (Cantor) structure is needed only
  for (8.4).
* Separated supports cannot break (8.1) or (8.4) (constructor A, Lemma 4). Bounded weights cannot break (8.2)/(8.3)
  qualitatively (bound above), nor (8.4): $\|H_0\|\le\pi\sqrt{\|w\|_\infty\|v\|_\infty}$ (constructor A, Lemma 7). Pairs dominated by an $A_2$ pair ($v\le Cu$, $w\le Cu^{-1}$, $u\in A_2$) have a finite global dual
  pivotal sum ($\int(Mu)^2u^{-1}\lesssim\int u$), so the test used for (8.4) cannot work for them.
* (8.1)–(8.3), (8.5), (8.6) are invariant under disc automorphisms; $H$-boundedness and (8.4) are not. Do not try to transport
  $H$-bounds by Möbius maps. (The Cayley transfer to $\mathbb R$ is fine for weights supported in a compact subarc: $H$ becomes
  $\frac1\pi\mathcal H$ plus a constant bounded by $\|f\|_{L^1}$.)

## 6. Claims ledger
| id | claim | tag |
|----|-------|-----|
| C1 | (8.1) is necessary: $\sup_z w(z)v(z)\le\|H\|^2_{L^2(w^{-1})\to L^2(v)}$ | [proved] (constructor_A §2) |
| C2 | One-weight case $w=1/v$, $v\in A_2$: (8.1)–(8.6) all hold, explicit constants in $Q=\sup vw$ (and $[v]_{A_2}$ for (8.4)) | [proved] (constructor_A §3) |
| C3 | Separated supports: $H$ bounded, (8.1) and (8.4) hold | [proved] (constructor_A §4) |
| C4 | **Q(8.2), Q(8.3), Q(8.5), Q(8.6) negative:** a single pair $w,v\in L^1(\mathbb T)$ (separated supports, $w$ = smeared atoms $n^{-2}$ of width $4^{-n}e^{-n^3}$ at $2^{-n}$, $v=\chi_{[2,3]}$, via Cayley) with $H$ bounded and all four failing | [proved] (constructor_A §5) |
| C5 | Q-quant negative: one smeared atom of width $\delta$: $\|H\|\le C$, constants in (8.2), (8.3), (8.5), (8.6) $\gtrsim\log\frac1\delta$ | [proved] (constructor_A §5) |
| C5+ | C4 with a.e. positive weights (add $\kappa e^{-1/\mathrm{dist}(t,D)}$ to both) | [proved] (constructor_A §5.1) |
| C5n | Numerics: slope $\frac1{24\pi}$ in $\log\frac1\delta$ for one atom; truncated Cantor pair norms bounded (zeros) | [numerical] (constructor_A §6.5) |
| C6 | LSUT Cantor pair (measures): $H$ bounded, (8.2) fails at a point and $\|H_0\|=\infty$ (Q-meas negative for (8.2), (8.4)) | [proved] (constructor_A §6.2; boundedness via C9) |
| C7 | **Q(8.4) negative** for a.c. weights: truncation + smearing + gluing of the LSUT pair | [proved] (constructor_A §6.3; uses C9) |
| C9 | The LSUT Cantor pair satisfies the full Poisson $A_2$ condition and both testing conditions on all intervals, uniformly over hard truncations; hence it is bounded by the 2014 characterisation (LSSU + Lacey, Duke 163 (2014), no common point masses) | [proved, citing that published theorem] (constructor_A §6.6) |
| C10 | Bounded weights always satisfy (8.4): $\|H_0\|\le\pi\sqrt{\|w\|_\infty\|v\|_\infty}$ | [proved] (constructor_A §6.7) |
| C8 | (8.4) with a.e. positive weights (missing lemma stated in constructor_A §8); any of (8.2)–(8.6) with doubling / $A_\infty$ weights | open question — no claim made |

## Follow-up (2026-12-07 01:01 PT)
Paper FINAL (`paper/green-potential/`, 19 pp.). Constructor B launched on Problem 8.3 of the paper ((8.4) for weights in (R4), via the graded
perturbation U of sketch S3 in `audit_hostile.md`); output `constructor_B.md`.
- 2026-12-07 02:13 PT: constructor B finished (`constructor_B.md`, unaudited): (R4) counterexample (H bounded, ‖H₀‖ = ∞, (8.2), (8.3), (8.5), (8.6) fail)
  by an explicit graded perturbation of the pair of Theorem D; conditional only on the final paper's Prop. 7.3 and Lemma 7.4. Hostile audit
  (`audit_hostile_B.md`) and blind reconstruction (`blind_reconstruction_B.md`) launched.
- 2026-12-07 02:48 PT: hostile audit of constructor B (`audit_hostile_B.md`): VALID WITH FIXES (one wording fix, applied) — (R4) membership, boundedness,
  ‖H₀‖ = ∞, failure of (8.2), (8.3), (8.5), (8.6), the S3 claim and the no-doubling claim all VALID; constants recomputed independently; novelty:
  NEW AS FAR AS WE CAN TELL (272 works citing NTV 1999 screened). Pending: blind reconstruction B.
- 2026-12-07 03:49 PT: blind reconstruction B VALID ⇒ constructor B's (R4) counterexample VERIFIED. Paper v2 to be written and re-audited.

