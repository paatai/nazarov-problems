# N006 / P011-Q3 — Are the Green-potential sufficient conditions of NTV (Thm 8.2, 8.3) necessary for the two-weight Hilbert transform?

Status of this note: written by the note-writer (first pass). The claims ledger is at the end; every claim carries a tag.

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
  arXiv:1301.4663): for positive Borel measures $\sigma,\omega$ on $\mathbb R$ without common point masses, $H_\sigma:L^2(\sigma)\to
  L^2(\omega)$ is bounded iff the (half-)Poisson $A_2$ condition and the two testing conditions
  $\int_I|H(\chi_I\sigma)|^2d\omega\le\mathfrak T^2\sigma(I)$, $\int_I|H(\chi_I\omega)|^2d\sigma\le\mathfrak T_*^2\omega(I)$ hold, with
  $\|H_\sigma\|\simeq\sqrt{\mathcal A_2}+\mathfrak T+\mathfrak T_*$. Hytönen (Proc. LMS 117 (2018), arXiv:1312.0843): common point masses.
* Pivotal/energy: NTV's pivotal condition is sufficient (with $A_2$ + testing); Lacey–Sawyer–Uriarte-Tuero (J. Funct. Anal. 263
  (2012), arXiv:1001.4043) show it is **not necessary** with a Cantor-measure example ($\omega$ = Cantor measure, $\sigma$ = point
  masses at the centres of the removed intervals) — to be verified in the source (constructor A).
* Necessity of (8.1): $[H,b_z]$ ($b_z$ a Blaschke factor) is rank one with norm $2\sqrt{w(z)v(z)}$, so $\sup_z w(z)v(z)\le\|H\|^2$
  (classical type of argument from the Toeplitz-product literature; proof in constructor_A.md).
* No later work on (8.2)–(8.6) (273 citing works scanned in the openness check).

## 4. Case split
(a) One-weight case $w=1/v$, $v\in A_2$ (power weights, products, log factors): expected that **all** conditions hold → not
    decisive. Mechanism: (8.2)/(8.3) = Poisson entropy bounds ($|\nabla v|^2/v=\Delta(v\log v)$), $K$ = Jensen gap
    ($|\nabla\log w|^2=-\Delta\log w$), (8.4) = Carleson embedding with $A_\infty$.
(b) Two weights, (8.2)/(8.3): these are Carleson-type sums $\sum_{I\subset I_0}|\nabla v|^2w\,y\,|I|^2$; where $w$ sits in a gap of
    $v$ they dominate the (dual) pivotal sums $\sum_r w(I_r)P(v,I_r)^2$. Candidate: the LSUT Cantor pair. Most tractable.
(c) (8.4), (8.5), (8.6): positive-operator conditions; less clear.
(d) Measures vs absolutely continuous weights: truncate + smooth the Cantor pair (uniform bounds needed), then glue copies.

## 5. Forbidden / false routes
* (8.1) is necessary — it cannot be the failing condition.
* Bounded weights: $G(|v'|^2)=\frac\pi4(P[v^2]-v^2)$, hence $G(|v'|^2w)\le\frac\pi4\|w\|_\infty\|v\|_\infty\,v$ (same for (8.3)).
  A counterexample needs unbounded weights (or a family with $\|w\|_\infty\|v\|_\infty\to\infty$ at bounded $\|H\|$).
* Homogeneous (scale-invariant) pairs such as $w=|x|^a\chi_{x<0}$, $v=x^{-a}\chi_{x>0}$: all conditions reduce to finite angular
  integrals and hold (heuristic check only).
* One point-mass concentration: failure of the Poisson-entropy bound for $v$ forces failure of the dual testing condition
  (heuristic); a Carleson-sum failure over many gaps at all scales is needed.
* (8.1)–(8.3) are invariant under disc automorphisms; $H$-boundedness is not. Do not try to transport $H$-bounds by Möbius maps.

## 6. Claims ledger
| id | claim | tag |
|----|-------|-----|
| C1 | (8.1) is necessary: $\sup_z w(z)v(z)\le\|H\|^2_{L^2(w^{-1})\to L^2(v)}$ | [to prove] |
| C2 | One-weight case $w=1/v$, $v\in A_2$: (8.1)–(8.6) all hold | [to prove] |
| C3 | LSUT Cantor pair (measures): $H$ bounded (cited) and $G(|v'|^2w)(z_0)=\infty$ at a point $z_0$, so (8.2) fails (Q-meas negative) | [to prove] |
| C4 | Absolutely continuous truncations $(w_N,v_N)$ of the Cantor pair: $\sup_N\|H\|<\infty$, (8.2)-constant $\gtrsim N$ (Q-quant negative) | [to prove] |
| C5 | Gluing: a single a.c. pair with $H$ bounded and (8.2) failing; by duality ($H^*=-H$ + rank one) also (8.3) | [to prove] |
| C6 | Status of (8.4), (8.5), (8.6) for the same pairs | [open] |
