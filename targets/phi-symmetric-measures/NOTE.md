STATUS (2026-12-08 05:34 PT): VERIFIED (hostile audit + blind A) — N059 answered: NO for every d ≥ 2 (honeycomb / three-coset lattices, every admissible φ), YES for d = 1 (complete list, every φ ∈ 𝔉, no growth). Lemma T / Cor. T.2 verified. Blind B (05:48 PT): Lemma 1.5, Lemmas 2.6–2.7, Prop. D, Theorem P VERIFIED.

# Target phi-symmetric-measures — the structure of φ-symmetric measures (catalogue P110-Q4 / problem N059)

Author: Curated by Paata Ivanisvili. Locked note (note-writer, first version 2026-12-08). Catalogue: `catalog/papers/P110.md`;
openness block `catalog/openness/B_riesz.md`, entry "P110-Q4: Structure of φ-symmetric measures" (STILL OPEN). Source TeX:
`data/src/P110/main.tex`. Claim tags: [proved] (pointer to a written proof; "proved" only after audit + blind reconstruction),
[conditional on X], [numerical], [failed], and [to prove] for planned claims. §7 records the status after constructor A
(`constructor_A.md`); nothing there has been audited yet.

## 1. Source

B. Jaye, F. Nazarov, X. Tolsa (below: JNT), *The measures with an associated square function operator bounded in $L^2$*,
Adv. Math. 339 (2018), 60–112; arXiv:1612.04754 (arXiv PDF, 51 pp.; page numbers below refer to it, TeX line numbers to
`data/src/P110/main.tex`).

**Correction to the catalogue.** `catalog/papers/P110.md` locates the question in "§5, p. 15". In the arXiv PDF the section is
**§4 "The structure of φ-symmetric measures"** (p. 15) and its lemmas are numbered **4.1–4.7** (the TeX contains an extra
commented-out section, which shifts the numbering seen in the source). We cite the PDF numbering.

**The cut-off (§1.3 "Statement of results", p. 5, TeX l. 229–231, verbatim):**
> Choose a non-negative non-increasing function $\varphi\in C^{\infty}([0,\infty))$, such that $\operatorname{supp}(\varphi)\subset[0,2)$ and
> $\varphi\equiv 1$ on $[0,1)$.

**Measures (§2.1 "Notation", p. 7, TeX l. 471, verbatim):** "By a measure, we shall always mean a non-negative locally finite
Borel measure." Also "We denote by $\operatorname{supp}(\mu)$ the closed support of $\mu$".

**The definition and the question (§4, p. 15, TeX l. 828–842, verbatim):**
> A measure $\mu$ is called $\varphi$-symmetric if $\int_{\mathbb R^d}(x-y)\varphi\bigl(\frac{|x-y|}{t}\bigr)d\mu(y)=0$ for every
> $x\in\operatorname{supp}(\mu)$ and $t>0$.
>
> We followed Mattila in the nomenclature: A measure is called symmetric if $\int_{B(x,r)}(x-y)\,d\mu(y)=0$ for every
> $x\in\operatorname{supp}(\mu)$ and $r>0$. [...]
>
> The reader may want to keep in mind the following example of a $\varphi$-symmetric measure: For a linear subspace $V$ of
> dimension $k\in\{0,\dots,d\}$, a uniformly discrete set $E$ with $E\cap V=\{0\}$ that is symmetric about each of its points
> (that is, if $x\in E$, and $y\in E$, then $2y-x\in E$), and a non-negative symmetric function $f$ on $E$ (symmetry here means
> that if $x,y\in E$, then $f(x)=f(2y-x)$), form the measure $\mu=\sum_{x\in E}f(x)\mathcal H^k|_{V+x}$. Then $\mu$ is
> $\varphi$-symmetric. Provided that $\varphi$ is reasonably 'non-degenerate', we expect that every $\varphi$-symmetric measure
> (with $0\in\operatorname{supp}(\mu)$) takes the above form, but we do not explore this too much here.

**Unprinted earlier version (TeX l. 865–871, inside a comment environment, not in the PDF).** The same question for Mattila's
symmetric measures: "just for fun we pose the following question: Suppose that $\mu$ is a symmetric measure. Does there exist a
linear subspace $V$ [...] and a uniformly discrete set $E$ that is symmetric about each of its points [...] such that
$\mu=\sum_{x\in E}f(x)\mathcal H^k|_{V+x}$?" A later comment block (TeX l. 905–923) recalls Mattila's doubling-at-infinity lemma for
symmetric measures (Lemma 3.8 of [Mat2]) and Mattila's one-dimensional list (Lemma 3.6 of [Mat2]): $c\mathcal H^1|_L$, a single Dirac mass,
or $\sum_n(a_1\delta_{x+2n\ell}+a_2\delta_{x+(2n-1)\ell})$; it also contains the note "Issue: Doubling sequences of radii not sufficient to obtain
maximal growth, do not know how measure behaves in the meanwhile."

**Openness block** (`catalog/openness/B_riesz.md`, P110-Q4). Status STILL OPEN; most recent confirmation: P. Mattila's survey
arXiv:2112.00540 (TeX l. 2335 of the arXiv source, about symmetric measures in $\mathbb R^n$): "We could not say very much about
them, except that the AD-$m$-regular symmetric measures are flat." Attack assessment: tractability medium for $d=1$, low for
$d\ge2$; suggested angle: $d=1$ first, then $d=2$ under an upper-density bound.

## 2. Precise statements

**Notation.**
- *Admissible* $\varphi$: exactly the JNT class above. For admissible $\varphi$ put $b=b_\varphi:=\inf\{u:\varphi(u)=0\}$. Then
  $b\in(1,2)$ — indeed $b\ge1$ because $\varphi\equiv1$ on $[0,1)$; $b>1$ because $\varphi(1)=1$ by continuity; and $b<2$ because $\varphi$ is
  continuous with $\operatorname{supp}\varphi\subset[0,2)$ compact. Monotonicity gives $\varphi>0$ on $[0,b)$ and $\varphi=0$ on $[b,\infty)$.
- *Wider class* $\mathfrak F$ (robustness class used in the attack): bounded Borel $\varphi:[0,\infty)\to[0,\infty)$ such that for
  some $b\in(0,\infty)$, $\varphi>0$ on $[0,b)$ and $\varphi=0$ on $(b,\infty)$ (no smoothness, no monotonicity, $\varphi(b)$ arbitrary).
  $\mathfrak F$ contains every admissible $\varphi$ and Mattila's $\chi_{[0,1)}$.
- *Measure*: non-negative, locally finite, Borel, on $\mathbb R^d$. **Atoms are allowed** (the source's own example with $k=0$ is
  atomic). **No growth hypothesis** unless stated. JNT's "$\lambda$-power growth" (§4, (4.1), p. 15):
  $\limsup_{R\to\infty}\mu(B(0,R))/R^\lambda<\infty$; "power growth" means this holds for some $\lambda$.
- $H_\mu(x,t):=\int(x-y)\varphi(|x-y|/t)\,d\mu(y)$ (absolutely convergent: $\varphi$ bounded with bounded support, $\mu$ locally finite).
  $\mu$ is *$\varphi$-symmetric* iff $H_\mu(x,t)=0$ for all $x\in S:=\operatorname{supp}\mu$ and all $t>0$.
- *Shell measure*: $\rho_x(A):=\int_{\{y:|x-y|\in A\}}(x-y)\,d\mu(y)$ for bounded Borel $A\subset(0,\infty)$ (an $\mathbb R^d$-valued Radon
  measure on $(0,\infty)$). Then $H_\mu(x,t)=\int_{(0,\infty)}\varphi(r/t)\,d\rho_x(r)$. $x$ is a *symmetric point* (Mattila) iff $\rho_x=0$,
  equivalently $\int_{B(x,r)}(x-y)d\mu(y)=0$ for all $r>0$. $\operatorname{Sym}(\mu)$ denotes the set of symmetric points;
  $\mu$ is *(Mattila-)symmetric* iff $S\subset\operatorname{Sym}(\mu)$.
- *JNT class* $\mathcal J_d$: measures $\mu=\sum_{x\in E}f(x)\mathcal H^k|_{V+x}$ with $V$ a $k$-dimensional linear subspace,
  $k\in\{0,\dots,d\}$; $E$ uniformly discrete ($\inf_{x\ne y\in E}|x-y|>0$) with $E\cap V=\{0\}$ and $2y-x\in E$ for all $x,y\in E$;
  $f:E\to[0,\infty)$ with $f(x)=f(2y-x)$ for all $x,y\in E$. **Interpretation fixed:** $f$ may vanish (so the support is
  $\bigcup_{f(x)>0}(V+x)$); "$0\in\operatorname{supp}\mu$" then means $f(0)>0$; $\mathcal H^0$ is counting measure.

**Statement $Q(d,\varphi)$ (the JNT expectation).** Every $\varphi$-symmetric measure $\mu$ on $\mathbb R^d$ with $0\in\operatorname{supp}\mu$
belongs to $\mathcal J_d$. ("Reasonably non-degenerate" is not defined in the source. We read it as "for every admissible $\varphi$":
a positive answer must hold for each admissible $\varphi$, and a negative answer must hold for all admissible $\varphi$, or at least
for a natural sub-class.)

**Main target T1 ($d=1$).** Determine *all* $\varphi$-symmetric measures on $\mathbb R$ for every admissible $\varphi$ (and, for
robustness, every $\varphi\in\mathfrak F$), and prove that the list is complete. Expected list: (i) $c\delta_p$; (ii) $c\,m_1$; (iii)
$\sum_{n\in\mathbb Z}w_n\delta_{p+nh}$ with $h>0$, $w_n>0$, $w_{n+2}=w_n$. **T1-W:** which weakenings of the hypotheses
("every $x\in S$", "every $t>0$", smoothness and shape of $\varphi$) keep the classification?

**Secondary target T2 ($d\ge2$).** Genuinely new partial classifications: discrete measures; measures with an open piece of
support; measures with an upper-density bound; non-discrete planar measures for smooth $\varphi$; lattice-supported measures;
or a counterexample to $Q(d,\varphi)$.

## 3. Known results (exact statements; hypotheses checked)

Constants in JNT §4: $\tau=1000\sqrt d$, $C_\tau>\tau^d$; $R$ is a *doubling scale* if
$\mathcal I_\mu(B(0,\tau R))\le C_\tau\,\mathcal I_\mu(B(0,R))$, where $\mathcal I_\mu(B(x,r)):=\int\varphi(|x-y|/r)\,d\mu(y)$. All of K1–K7
assume $\varphi$ admissible.

- **K1 (JNT Lemma 4.1).** If $\mu$ has $\lambda$-power growth and $C_\tau>\tau^\lambda$, then for every $R>0$ there is a doubling scale $R'>R$.
- **K2 (JNT Lemma 4.2, Mattila–Preiss formula).** $\mu$ $\varphi$-symmetric, $0,x\in\operatorname{supp}\mu$, $R>|x|$ doubling:
  $\sup_{r\in[R,2R]}\bigl|x+\mathcal I_\mu(B(0,r))^{-1}\int\frac yr\varphi'(\frac{|y|}r)\langle\frac y{|y|},x\rangle d\mu(y)\bigr|\le C_\tau C|x|^2/R$.
  (Proof uses only Taylor's formula for $\psi(x)=\varphi(|x|)\in C_0^\infty(B(0,2))$, $\varphi$-symmetry at $0$ and at $x$, and the doubling
  property of $R$; **no growth hypothesis**.)
- **K3 (JNT Lemma 4.3, growth lemma).** $\mu$ $\varphi$-symmetric, $0\in\operatorname{supp}\mu$, $x_1,\dots,x_k$ a maximal linearly
  independent subset of $\operatorname{supp}\mu$, $R>\max|x_j|$ doubling:
  $\sup_{r\in[R,2R]}|k-r\frac{d}{dr}\mathcal I_\mu(B(0,r))/\mathcal I_\mu(B(0,r))|\le C(C_\tau,x_1,\dots,x_k)/R$. (No growth hypothesis.)
- **K4 (JNT Lemma 4.4, maximal growth at infinity).** $\mu$ $\varphi$-symmetric, $0\in\operatorname{supp}\mu$, $k=\dim\operatorname{span}\operatorname{supp}\mu$:
  for every $\varepsilon>0$, $\liminf_{R\to\infty}\mathcal I_\mu(B(0,R))/R^{k-\varepsilon}=+\infty$. **The proof (TeX l. 1003–1028) uses no growth
  hypothesis:** at each $R\ge R_0$ either $R$ is non-doubling ($\mathcal I(\tau R)\ge C_\tau\mathcal I(R)\ge\tau^{k-\varepsilon/2}\mathcal I(R)$) or
  doubling (K3 gives $\mathcal I(2R)\ge2^{k-\varepsilon/2}\mathcal I(R)$); iterate. Checked line by line by constructor A.
- **K5 (JNT Lemma 4.5, propagation of non-flatness).** Not used.
- **K6 (JNT Lemma 4.6, flat alternative).** If $\mu$ is $\varphi$-symmetric **with power growth** and $\operatorname{supp}\mu\subset L$, an
  $n$-plane, then $\mu=c_L\mathcal H^n|_L$ or $\operatorname{supp}\mu$ is $(n-1)$-rectifiable. The proof (TeX l. 1085–1127) shows more: with
  $w(z)=\int_0^\infty e^{-\pi z^2t^2}[\varphi(1/t)-\varphi(2/t)]\frac{dt}t$ and $v(z)=zw(z)$, the function $u=v*\mu$ is real-analytic on $L$
  and vanishes on $\operatorname{supp}\mu$; either $u\equiv0$ and then $\mu=c\,m_n$ (Fourier argument, uses temperedness), or
  $\operatorname{supp}\mu\subset u^{-1}(0)$ with $u\not\equiv0$. Power growth is used twice (convergence/analyticity of $u$, temperedness).
- **K7 (JNT Prop. 4.7).** Structure theorem under power growth and a non-flatness assumption; not used.
- **K8 (Jaye–Nazarov, arXiv:1604.02014 = catalogue P108, §"The description of smoothly reflectionless measures", Prop.
  "description"; checked in `data/src/P108/main.tex` l. 514–571).** A measure is *smoothly reflectionless* if $\psi*\mu$ is constant on
  $\operatorname{supp}\mu$ for every compactly supported odd Lipschitz $\psi$ (not only radial ones). Such measures are exactly $\mathcal J_d$.
  This is a much stronger hypothesis than $\varphi$-symmetry (all odd kernels).
- **K9 (P. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, 1995, §20.5–20.9, pp. 283–285).** Def. 20.5
  (symmetric measures). Text after 20.5, verbatim: the obvious examples in $\mathbb R^2$ are $cL^2$, $c\mathcal H^1\llcorner L$, and
  $\sum_m(a\mathcal H^1\llcorner(L+2mv)+b\mathcal H^1\llcorner(L+(2m+1)v))$; "It was shown by Mattila [16] that in $\mathbb R^2$ there are no
  other continuous (i.e. measures $\nu$ with $\nu(\{x\})=0$ for $x\in\mathbb R^2$) symmetric measures. The corresponding result in
  $\mathbb R^n$ is not known, nor is the characterization of discrete symmetric measures in $\mathbb R^2$ (in $\mathbb R^1$ this is an
  exercise)." Lemma 20.6: for $x\in\operatorname{supp}\nu$, symmetric point $\iff$ shell condition $\iff$
  $\int(y-x)\psi(|y-x|)d\nu(y)=0$ for all bounded Borel $\psi$ with bounded support. Theorem 20.9 (Mattila–Preiss): symmetric with
  $cr^s\le\nu(B(x,r))\le Cr^s$ on the support $\Rightarrow$ $s\in\mathbb Z$ and $\nu=c\mathcal H^s\llcorner V$.
  ([16] = P. Mattila, *Cauchy singular integrals and rectifiability in measures of the plane*, Adv. Math. 115 (1995) 1–34. The
  original was not accessible; see K10.)
- **K10 (Mattila 1995 as restated by M. Villa, Rev. Mat. Iberoam. 37 (2021), arXiv:1906.10866, introduction, verbatim).**
  "Mattila showed that any symmetric locally finite Borel measure on $\mathbb C$ is either discrete or continuous. In the latter case,
  it is either the 2-dimensional Lebesgue measure (up to a multiplicative constant) or a countable sum of 1-dimensional Hausdorff
  measures restricted to equidistant affine lines." **Status: secondary source only;** consistent with K9 and with Mattila's survey
  arXiv:2112.00540.
- **K11 (Mattila–Preiss 1995, J. London Math. Soc. 52; Vihtilä 1996, Proc. AMS 124).** Integer dimension and flatness of
  AD-regular symmetric measures and of measures with bounded Riesz transforms (cited from JNT §1, p. 3, and from Ruiz de Villa–Tolsa,
  Indiana Univ. Math. J. 2010; not re-verified in the originals; context only).
- **K12 (other kernels).** Huovinen 1997 (kernels $z^k/|z|^{k+1}$, $k$ odd; the symmetric measures include stars of rays and a hexagonal
  net of lines); Villa 2021 ($\Omega$-symmetric AD-regular planar measures, $\Omega$ near the identity); Jaye–Merchán. Different kernels; not
  directly applicable.
- **K13 (Titchmarsh convolution theorem / theorem of supports; L. Hörmander, ALPDO I, Thm 4.3.3).** For $u,v\in\mathcal E'(\mathbb R^n)$,
  $\operatorname{ch}\operatorname{supp}(u*v)=\operatorname{ch}\operatorname{supp}u+\operatorname{ch}\operatorname{supp}v$.
- **K14 (Lebesgue–Besicovitch differentiation; Mattila's book Thm 2.12, with Rudin RCA 7.15).** For a Radon measure
  $\mu=f\,m_d+\mu_s$ ($\mu_s\perp m_d$): $\lim_{r\to0}\mu(B(x,r))/(\omega_dr^d)=f(x)$ for $m_d$-a.e. $x$ and $=\infty$ for $\mu_s$-a.e. $x$.

**Converse direction** (every $\mu\in\mathcal J_d$ is $\varphi$-symmetric): stated in JNT without proof; it holds for every $\varphi\in\mathfrak F$
(reproved in `constructor_A.md` §0, Fact 0.3).

## 4. Case split / sub-questions

T1 ($d=1$, all admissible $\varphi$; also $\varphi\in\mathfrak F$):
- T1.1 $S$ bounded on one side $\Rightarrow$ point mass.
- T1.2 $S\ne\mathbb R$, $|S|\ge2$ $\Rightarrow$ lattice $p+h\mathbb Z$ with 2-periodic weights (propagation of gaps).
- T1.3 $S=\mathbb R$ $\Rightarrow$ $c\,m_1$, **without** a growth hypothesis (so no Fourier transform).
- T1.4 Converse. T1-W: (a) the class of $\varphi$; (b) $\mu$-a.e. $x$ / a dense set of $t$; (c) $t\in(0,T]$ only; (d) a single $t$;
  (e) $t\ge T$ only.

T2 ($d\ge2$):
- T2.1 Isolated points: does $\varphi$-symmetry at an isolated point of $S$ imply Mattila symmetry there? (needs a substitute for
  inverting a multiplicative convolution, see F1).
- T2.2 Is every discrete $\varphi$-symmetric measure in $\mathcal J_d$? (search: crystallographic configurations whose site stabilisers
  fix no non-zero vector.)
- T2.3 Open pieces of support / full support $\Rightarrow$ Lebesgue, without growth hypotheses.
- T2.4 Upper density $\liminf\mu(B(0,R))/R^s<\infty$ with $s<2$ $\Rightarrow$ $S$ in a line $\Rightarrow$ T1.
- T2.5 Non-discrete planar measures for smooth $\varphi$ under power growth: $\varphi$-symmetric $\Rightarrow$ Mattila-symmetric? Then K10.
- T2.6 Lattice-supported measures. T2.7 Power growth of $\varphi$-symmetric measures (needed for K6).

## 5. Forbidden / false routes

- **F1 (single-point inversion).** At one point $x$ the condition $H_\mu(x,\cdot)\equiv0$ is a multiplicative convolution
  $\int\varphi(r/t)\,d\rho_x(r)=0$. By itself it does **not** force $\rho_x=0$ when $0\in\operatorname{supp}\rho_x$: in logarithmic variables
  ($r=e^s$, $t=e^\tau$) it reads $\sigma*\check k\equiv0$ with $\check k(w)=\varphi(e^{-w})$, and for admissible $\varphi$ the function
  $\sigma(s)=\operatorname{Re}e^{\lambda s}$ solves it as soon as $\operatorname{Re}\lambda>0$ and $\lambda$ is a zero of the entire function
  $L(\lambda)=\int\check k'(u)e^{-\lambda u}du$ (integrate by parts; $\check k'$ has compact support). $L$ has infinitely many zeros; whether
  some lie in $\operatorname{Re}\lambda>0$ depends on $\varphi$ (they do when, e.g., $\check k'$ is even about its centre and some zero is off
  the imaginary axis). Arguments must use several points of $S$, or a gap of $\rho_x$ at $0$ (where Titchmarsh applies, K13).
- **F2.** Using K1, K6, K7 (or Fourier transforms of $\mu$) without proving power growth / temperedness first.
- **F3.** "Discrete $\varphi$-symmetric $\Rightarrow$ $S$ is symmetric about each of its points": false for $d\ge2$ (see §7, honeycomb).
- **F4.** Making the $t$-quantifier local: a measure whose support is $bT$-separated satisfies $H_\mu(x,t)=0$ for all $t\le T$ with
  arbitrary weights, so no small-scale version of the problem can be right.
- **F5.** Wiener–Tauberian arguments on the multiplicative group, to pass from one cut-off to all cut-offs (e.g. to $\chi_{[0,1)}$),
  would need the Mellin transform of the kernel to have no zeros on the relevant line. That is not known for general admissible $\varphi$,
  so we do not use this route. (For discrete measures the passage is done instead by Lemma T, which needs no zero-free condition.)

## 6. Claims ledger (initial, before the attack)

- C1 [to prove] T1: for every $\varphi\in\mathfrak F$ (in particular every admissible $\varphi$) the $\varphi$-symmetric measures on $\mathbb R$ are
  exactly (i)–(iii) of §2; no growth hypothesis.
- C2 [to prove] T1-W: the weakenings (a)–(d); (e) is open.
- C3 [to prove] Lemma T (local-to-global): if $H_\mu(x,t)=0$ for all $t$ and $\rho_x=0$ near $r=0$, then $\rho_x\equiv0$. Hence isolated
  points of $S$ are symmetric points, and for discrete measures $\varphi$-symmetry is independent of $\varphi$ and equals Mattila symmetry.
- C4 [to prove or disprove] $Q(2,\varphi)$ for discrete measures.
- C5 [to prove] Open pieces of support carry a constant multiple of Lebesgue measure (no growth hypothesis).
- C6 [to prove] Upper density with $s<2$ $\Rightarrow$ $\mu\in\mathcal J_d$ (via K4 and T1).
- C7 [to prove] Product lemma: $\nu\otimes\mathcal H^k|_V$ is $\varphi$-symmetric iff $\nu$ is $\tilde\varphi$-symmetric, $\tilde\varphi\in\mathfrak F$.
- C8 [to prove] $d=2$, admissible $\varphi$, power growth: $\varphi$-symmetric $\Rightarrow$ Mattila-symmetric.
- C9 [conditional on K10] $d=2$, power growth: non-atomic $\varphi$-symmetric measures are in $\mathcal J_2$.
- C10 [open] Power growth of $\varphi$-symmetric measures in $\mathbb R^d$, $d\ge2$.

## 7. Status after constructor A (2026-12-08; not yet audited, not yet blind-reconstructed)

Pointers are to `constructor_A.md`.
- C1: written proof, §1 (Theorem 1). **The JNT expectation holds in $d=1$** for every $\varphi\in\mathfrak F$, with no growth hypothesis.
- C2: written, §1.6: (a) $\mathfrak F$ suffices; (b) $\mu$-a.e. $x$ and a dense set of $t$ suffice for continuous $\varphi$; (c) complete
  classification of the small-scale version ($t\le T$): one more family (all $bT$-separated configurations); (d) a single $t$ does not
  suffice; (e) large scales only: **open** (§1.6(e) explains why both steps of the $d=1$ proof use small scales).
- C3: written, §2.1 (Lemma T, Corollaries T.1–T.2).
- C4: **disproved** (§2.2): the honeycomb $A_2\cup(A_2+v)$, and more generally the triangular lattice $A_2+\mathbb Zv$ with arbitrary
  weights on the three cosets of $A_2$, are $\varphi$-symmetric for every $\varphi$ (indeed Mattila-symmetric) and are not in $\mathcal J_2$
  unless the weights are equal or exactly two of them vanish. Products with $\mathbb Z^{d-2}$ (discrete) or $\mathcal H^{d-2}$
  (non-discrete) give counterexamples in every $d\ge3$. So $Q(d,\varphi)$ is false for every $d\ge2$ and every admissible $\varphi$, and
  the unprinted Mattila-version question is false as well.
- C5: written, Lemma 1.5 (§1.5, §2.3). C6: written, §2.4 (Proposition D; the threshold $s<2$ is sharp, by the honeycomb), with
  Corollary D$'$ (AD-regular $\Rightarrow$ flat). C7: written, §2.5.
- Additional: Lemma 2.2 (bounded support $\Rightarrow$ point mass, any $d$); Lemmas 2.6–2.7 (half-space, segment).
- C8: written, §3 (Theorem P), under a **weaker** hypothesis than planned: Gaussian growth $\log\mu(B(0,R))=O(R^2)$ suffices. JNT's
  Fourier step (which needs temperedness) is replaced by a dilation/differentiation argument. A doubly exponential growth version is
  sketched only. C9: §3.3, [conditional on K9–K10].
- C10: open, in the form (M1) "a growth bound for $\varphi$-symmetric planar measures"; it is the main missing lemma for $d=2$ (§4). The
  other main gaps are (M2), the classification of discrete symmetric planar measures (Mattila's open problem; now known to contain
  non-$\mathcal J$ examples), and (M3), non-discrete measures for $d\ge3$. Corrected conjecture Q$'(d)$: $\mu=\nu\otimes\mathcal H^k|_V$ with $\nu$
  discrete symmetric. True for $d=1$; true for $d=2$ under Gaussian growth [conditional on K9–K10].
