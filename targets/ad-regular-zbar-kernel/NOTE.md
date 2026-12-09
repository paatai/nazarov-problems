STATUS (2026-12-09 15:17 PT): VERIFIED (hostile + blind), third pass: T_K (z̄/z²) unbounded on every finitely-patterned uniformly SSC Moran set (any pattern sequence; full blind proof); periodic/random Moran sets for every kernel of the span; touching Moran sets and OSC self-similar sets (bounded iff in a line) at outline level. See AUDIT.md.

# N053 (catalogue P094-Q1): AD-regular purely unrectifiable measure with bounded \(\bar z/z^2\) singular integral?

Status: **STILL OPEN** (re-checked 2026-12-09, see §5). STATUS (2026-12-08 21:47 PT): VERIFIED (hostile + blind level 3) — second pass: no
self-similar SSC set (not in a line) supports a bounded z̄/z² operator, for any similarities; the same for every non-zero kernel in
span{K, K̄, 1/z, 1/z̄}, hence every k_t (AUDIT.md). N053 PARTIAL (modest); open: non-self-similar AD-regular sets. This note was written by
constructor A (first pass) and is to be locked/edited by the coordinator.

## 1. Statement and source

Kernel \(K(z)=\bar z/z^2=e^{-3i\theta}/r\) (\(z=re^{i\theta}\)); \(T_\mu f(z)=\int K(z-\xi)f(\xi)\,d\mu(\xi)\).

**Source.** B. Jaye, F. Nazarov, *Three revolutions in the kernel are worse than one*, IMRN 2018, no. 23, 7305–7317,
arXiv:1307.3678. Location: §1 (Introduction), paragraph right after Theorem 1.1, p. 2 of the arXiv PDF
(local TeX: `data/src/P094/ThreerotationsJulyPV.tex`, lines 130–132). Verbatim:

> **Theorem 1.1.** There exists a 1-dimensional purely unrectifiable probability measure \(\mu\) with the property that
> \(\|T_{\mu}(1)\|_{L^{\infty}(\mathbb{C}\backslash \supp(\mu))}<\infty.\)
>
> In other words, the kernel \(K\) in (1.1) fails to satisfy property (\*). At this point, we would also like to mention
> Huovinen's thesis work [Huo1], regarding the kernel function \(K(z)\) from (1.1). It is proved that if
> \(\liminf_{r\rightarrow0}\frac{\mu(B(z,r))}{r}\in (0,\infty)\) \(\mu\)-a.e. (essentially the AD-regularity of \(\mu\)), then the
> \(\mu\)-almost everywhere existence of \(T_{\mu}(1)\) in the sense of principal value implies that \(\mu\) is rectifiable.
> [...] Unfortunately the measure in Theorem 1.1 does not satisfy the AD-regularity condition. In view of Huovinen's work it
> would be of interest to construct an AD-regular measure supported on an unrectifiable set for which the conclusion of
> Theorem 1.1 holds. We have not been able to construct such a measure (yet).

In [JN], "1-dimensional" means \(\mathcal H^1(\supp\mu)<\infty\) and \(\mu(B(z,r))\le Cr\); property (\*): for every
1-dimensional \(\mu\), \(\|T_\mu1\|_{L^\infty(\mathbb C\setminus\supp\mu)}<\infty\Rightarrow\mu\) rectifiable; the
\(L^\infty\) condition is equivalent to \(L^2(\mu)\)-boundedness of \(T_\mu\) (Nazarov–Treil–Volberg).

**Problem.** Is there an AD-regular (\(r/C\le\mu(B(z,r))\le Cr\), \(z\in\supp\mu\), \(0<r<\diam\supp\mu\)) measure \(\mu\) on
\(\mathbb C\) with purely unrectifiable support such that \(T_\mu\) is bounded on \(L^2(\mu)\)? A negative answer is a
David–Semmes-type theorem for this single kernel.

Reformulations used below (elementary):
- \(K(e^{i\alpha}w)=e^{-3i\alpha}K(w)\), \(K(\bar w)=\overline{K(w)}\), \(K(\lambda w)=K(w)/\lambda\) (\(\lambda>0\)). Hence
  \(T_\mu\) bounded \(\iff\) the real kernels \(\cos(3\theta-\beta)/r\) are bounded for all \(\beta\) (uniformly)
  \(\iff\) bounded for \(\beta=0,\pi/2\). Since \(\cos3\theta=4\cos^3\theta-3\cos\theta\),
  \(\Re K=4k_{-3/4}\) with \(k_t=(\Re z)^3/|z|^4+t\Re z/|z|^2\), and \(\Im K\) is \(4k_{-3/4}\) composed with a rotation by
  \(\pi/2\) (up to sign). So the question is about the **pair** (all rotations) of \(k_{-3/4}\), not only \(k_{-3/4}\).

## 2. Known results (exact ranges)

| kernel / class | result | reference |
|---|---|---|
| \(1/z\), \(\Re z/|z|^2\) | \(L^2\)-bdd \(\Rightarrow\) rectifiable (linear growth); UR for AD-regular | David–Léger (Ann. Math. 1999); Mattila–Melnikov–Verdera (1996) |
| \(k_0=(\Re z)^k/|z|^{k+1}\), \(k\) odd | rectifiable | Chousionis–Mateu–Prat–Tolsa, Adv. Math. 231 (2012) |
| \(k_t\), \(t\in(-\infty,-2]\cup(0,\infty)\) | rectifiable (permutations \(\ge0\)) | Chunaev, J. Geom. Anal. 27 (2017) |
| \(k_t\), \(t\in(-2,-\sqrt2)\) | rectifiable; AD-reg \(\iff\) UR | Chunaev–Mateu–Tolsa, J. Anal. Math. 138 (2019), arXiv:1607.07663 |
| \(k_t\), \(t\in(-t_0,0)\), some \(t_0\in(0,3/4)\) | \(T_{k_t}\) bdd \(\Rightarrow\) Cauchy bdd; AD-reg \(\iff\) UR | Chunaev–Mateu–Tolsa, Math. Z. 294 (2020), arXiv:1803.02854 |
| \(k_{-1}=-xy^2/|z|^4\) | **AD-regular** purely unrectifiable counterexample (p.v. exist a.e.) | Huovinen, PAMS 129 (2001) |
| \(k_{-3/4}\), indeed \(\bar z/z^2\) | purely unrectifiable counterexample, **not AD-regular**; p.v. fail a.e. | Jaye–Nazarov (this source) |
| \(\bar z/z^2\), positive lower density | p.v. exist a.e. \(\Rightarrow\) rectifiable | Huovinen, thesis (1997) |

So \(t=-3/4\) lies in the unresolved window \([-\sqrt2,-t_0]\); inside the window, \(t=-1\) is known to *fail* even for
AD-regular measures (real kernel \(k_{-1}\) alone).

## 3. Methods and why they stop

**Symmetrization (curvature) method.** For odd real \(k\): \(p_k(z_1,z_2,z_3)=\sum_{\text{cyc}}k(z_1-z_2)k(z_1-z_3)\), and
(Melnikov–Verdera, general form CMPT Lemma 3.3) \(\|T_{k,\varepsilon}1\|_{L^2(\mu)}^2=\frac13p_{k,\varepsilon}(\mu)+O(C_*^2\mu(\mathbb C))\)
for \(C_*\)-linear-growth \(\mu\). For \(k_\infty=\Re(1/z)\): \(p=\frac14c^2\) (Menger curvature). If \(p_k\ge0\) and
\(p_k\gtrsim c^2\) on enough triangles, Léger's theorem applies (CMPT, Chunaev).

**CMT 2019 (\(t<-\sqrt2\)).** Sharp pointwise bound \(p_{\kappa_2}\le2p_{\kappa_1}\) (\(\kappa_1=\Re z/|z|^2\),
\(\kappa_2=(\Re z)^3/|z|^4\)), hence \(\|T_{\kappa_2}1\|\le\sqrt2\|T_{\kappa_1}1\|+C\), hence by the triangle inequality
\(\|T_{k_t}1\|\ge(|t|-\sqrt2)\|T_{\kappa_1}1\|-C\): Cauchy control for \(|t|>\sqrt2\). The threshold is exactly
\(\sqrt{\text{sharp constant }2}\).

**CMT 2020 (\(|t|<t_0\)).** Main Lemma \(p_{\kappa_1}(\mu)\le t_0^{-2}p_{\kappa_2}(\mu)+cC_*^2\mu(\mathbb C)\) for all
linear-growth \(\mu\) (corona decomposition on the David–Mattila lattice, Lipschitz graphs with controlled slope,
packing of top cubes), then the triangle inequality gives Cauchy control for \(|t|<t_0\).

**Why both stop before \(t=-3/4\).** Both prove *Cauchy control* \(\|T_{\kappa_1,\varepsilon}1\|_{L^2(\mu)}\le A\|T_{k_t,\varepsilon}1\|_{L^2(\mu)}+B\sqrt{\mu(\mathbb C)}\)
for **all** linear-growth \(\mu\). At \(t=-3/4\) this inequality is false: the Jaye–Nazarov measure has \(T_{k_{-3/4}}\)
bounded (real part of a bounded complex operator) and is purely unrectifiable, so \(\|T_{\kappa_1,\varepsilon}1\|\to\infty\)
(David–Léger). Hence: *no improvement of the constants in these two schemes can reach \(t=-3/4\)*; any rectifiability
proof for \(\bar z/z^2\) must use the lower AD bound in an essential way. (CMT already note this: "It is clear from (D)
that necessarily \(t_0\in(0,3/4)\)", Math. Z. paper, arXiv:1803.02854, TeX source line ~339, where (D) is the
Jaye–Nazarov example.)

**Jaye–Nazarov construction.** Key fact: \(m_2|_{B(z,r)}\) is reflectionless for \(K\): \(\int_{B(z,r)}K(\omega-\xi)\,dm_2(\xi)=0\)
for \(\omega\in B(z,r)\) (Laurent expansion on circles, Lemma 3.1). Construction: \(1/r_n\) discs of radius \(r_n\) with
density \(1/r_n\) (mass \(r_n\) each); each disc is replaced by \(r_n/r_{n+1}\) discs of radius \(r_{n+1}\) centred in a
square packing of side \(\sqrt{\pi r_nr_{n+1}}\); errors at step \(n\) are \(O(\sqrt{s_n})\), \(s_n=4\sqrt{r_n/r_{n-1}}\),
summable by super-fast decay of \(r_n\). Lower density at intermediate scales \(\rho\in(\sqrt{r_nr_{n+1}},r_n)\) is
\(\approx\rho/r_n\to0\): the 2-dimensional template is the reason it is not AD-regular. Principal values fail a.e. (§8).

## 4. First observations of constructor A (details in `constructor_A.md`)
- Complex symmetrization: \(p_K(z_1,z_2,z_3):=\sum_{\text{vertices}}\Re[K(z_1-z_2)\overline{K(z_1-z_3)}]
  =\frac{|u_1+u_2+u_3|^2-2}{2R^2}=-\frac{c^2}{2}(1+8\cos A\cos B\cos C)\), where \(R\) is the circumradius and \(u_j\) the unit
  vectors from the circumcentre to the vertices. So \(-c^2\le p_K\le\frac72c^2\); \(p_K>0\) on sufficiently obtuse
  triangles, \(<0\) on fat ones (\(-c^2\) for equilateral). It is invariant under all rigid motions and reflections.
- For self-similar sets with the strong separation condition (any rotations), \(T_\mu\) is \(L^2(\mu)\)-bounded iff the
  "permutation energy per scale" \(J_0\) vanishes; \(J_0\ge0\) always, so no intermediate-value shortcut.
  For rotation-free IFS this is equivalent to the vanishing of all fixed-point integrals
  \(\int_{E\setminus E_w}K(x_w-y)\,d\mu(y)\). The direction "some integral \(\ne0\) ⇒ unbounded" is a theorem of
  Chousionis–Mattila (Crelle 2014, arXiv:1012.2281, Thm "unb"). Their Remark after it already notes unboundedness of
  \(z^3/|z|^4=\overline{K}\) on simple 1-dimensional self-similar sets (Sierpiński-type gasket). The converse (Livšic)
  is new here.
- The four-corner Cantor set nearly balances \(K\) (\(J_K/J_C\approx0.003\)) but is unbounded: the corner integral is
  \(-0.002604204(1+i)\) with a rigorous error \(\le1.1\cdot10^{-5}\).
- The union of three lines through a point at mutual angles \(60^\circ\) is a non-flat AD-regular reflectionless measure
  for \(K\). So the flat-rigidity route (Jaye–Nazarov JEMS 2019, Prop. 3.3) is not available as stated. The
  triangular line lattice is also reflectionless, but it is not of linear growth.
- Side result for the window problem: a uniform ellipse with \(q=(a-b)/(a+b)\) has \(K\)-field equal to \(q\) times
  its Cauchy field inside, so it is reflectionless for the real kernel \(k_t\) exactly when \(t=-3/4-q/4\), i.e. for
  all \(t\in(-1,-1/2)\). Conjecturally, Jaye–Nazarov's construction then works for this whole interval of \(t\)
  (non-AD-regular).

## 5. Openness re-check (2026-12-09; previous check 2026-12-06)
- OpenAlex `cites:W1799961048` (this paper): 16 works; newest arXiv:2605.17680 (2026-05, Heisenberg group, kernels
  \(|z|^{\alpha/2}/\|\cdot\|^{\alpha+1}\); gives an AD-regular purely unrectifiable set in \(\mathbb H\) for a different
  kernel; not about \(\bar z/z^2\)). No work dated after 2026-12-06.
- OpenAlex `cites:` CMT Math. Z. (W2792371421): 4; CMT J. Anal. Math. (W2496232743): 9; Chunaev JGA (W2266869407): 7.
  Newest relevant: Lanzani–Pramanik 2021/2022 (symmetrization of Cauchy-like kernels), arXiv:2605.17680. None constructs an
  AD-regular example for \(\bar z/z^2\) or closes the window \([-\sqrt2,-t_0]\).
- arXiv API (sorted by date): `abs:"purely unrectifiable" AND abs:"singular integral"` (newest 2022-10, Jaye–Vempati);
  `abs:"AD-regular" AND abs:"purely unrectifiable"` (newest 2022-11, unrelated); `abs:"Huovinen"` (newest 2021-03);
  `au:Chunaev` (no relevant new entries); `abs:"reflectionless"` (only physics/integrable systems after 2026-11).
  Conclusion: **still open**.

## 6. Plan (constructor A)
1. Prove the complex symmetrization identity and the Melnikov–Verdera identity for the complex kernel.
2. Self-similar sets: reduce boundedness to \(J_0=0\) (energy per scale), relate to a (twisted) coboundary/Livšic
   condition; compute \(J_0^K/J_0^{\rm Cauchy}\) numerically over several families (three-corner, four-corner, rotated
   and hexagonal IFS) to see whether it can approach 0.
3. Classify reflectionless "star" measures (weighted unions of lines/rays through a point).
4. Isolate the smallest missing lemma for each direction.

## 7. Claim ledger (summary; full ledger in `constructor_A.md` §10; nothing here is audited)
| claim | label |
|---|---|
| complex permutation identity \(p_K=-\frac{c^2}2(1+8\cos A\cos B\cos C)\), range \([-c^2,\frac72c^2)\) | [proved] |
| Melnikov–Verdera identity for \(K\) | [proved] |
| no linear-growth Cauchy control at \(t=-3/4\) (known in substance to CMT) | [proved, cited] |
| ellipse template reflectionless for \(k_t\) iff \(t=-\frac34-\frac q4\in(-1,-\frac12)\) | [proved] |
| JN construction with ellipses ⇒ non-AD-regular counterexamples for all \(t\in(-1,-\frac12)\) | [conjecture] |
| SSC self-similar: bounded iff \(J_0=0\); \(J_0\ge0\); untwisted: iff all CM fixed-point integrals vanish | [proved, cited T(1), CM, Livšic] |
| reflectionless line stars = line or equal-weight 60° three-star; triangular lattice reflectionless | [proved] |
| \(T_K\) unbounded on the four-corner set | [proved, computer-assisted + CM] |
| \(J_K/J_C\ge0.0027\) on all tested self-similar sets | [numerical] |
| ML+: some non-collinear SSC IFS has \(J_0^K=0\) (would give a positive answer) | [conjecture] |
| ML−: AD-regular \(K\)-reflectionless ⇒ line or 60° star (with a BWGL step, a negative answer) | [conjecture] |
