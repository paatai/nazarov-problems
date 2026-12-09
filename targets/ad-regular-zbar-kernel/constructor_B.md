# N053 (P094-Q1) — Constructor B, second pass

**Version 3 (03:40 UTC).** Version 1: §0–§6. Version 2 added:
* Corollary B′ extended to all finite linear groups (§4), and the kernels \(\bar z^n/z^{n+1}\) (Remark 4.2);
* an alternative proof of Lemma 3.8 (Remark 3.9);
* a bounded-cocycle criterion for arbitrary groups (§6);
* numerics (§7), including a set where all first-level tests for \(K\) vanish;
* a literature check, including Chousionis–Urbański 2015 (§8);
* the claims ledger (§9).

Version 3 adds:
* **Theorem B∞** (§6): the finiteness assumption on the linear group is removed. It uses a twisted Livšic regularity
  step and spiral cones.
* Rotation averaging (Proposition 6.3) and Corollary 6.4: every non-zero kernel in
  \(\operatorname{span}\{K,\bar K,C,\bar C\}\) is unbounded on every non-collinear SSC self-similar 1-set.

Kernel \(K(z)=\bar z/z^2=e^{-3i\theta}/r\), \(C(z)=1/z\). Question (NOTE.md §1): is there an AD-regular, purely unrectifiable
\(\mu\) on \(\mathbb C\) with \(T_K\) bounded on \(L^2(\mu)\)? Labels: **[proved]** (full argument here, unaudited),
**[proved, cited X]** (complete modulo the cited published theorem X, whose hypotheses are checked here), **[sketch]**,
**[conjecture]**, **[numerical]**, **[failed]**. Code: `code_B/` (each `.py` writes the `.txt` of the same name).

## 0. Outcome

**Theorem B and Theorem B∞ ([proved, cited CM Thm 2.3 + Cotlar's inequality]).** Let \(E\subset\mathbb C\) be the
attractor of an iterated function system of similarities \(S_j(z)=r_jL_jz+b_j\) (\(L_j\in O(2)\), \(0<r_j<1\),
\(j=1,\dots,m\)) with the strong separation condition (SSC) and \(\sum_j r_j=1\). Assume that \(E\) is not contained in a
line. Then for every AD-regular measure \(\mu'\) with \(\operatorname{supp}\mu'=E\), \(T_K\) is unbounded on
\(L^2(\mu')\).
* **Finite linear group** (Theorem B, §3): every rotation angle is a rational multiple of \(\pi\); reflections are
  allowed. Here there is moreover a word \(w\) with \(L_w\in\{\text{rotations by }(2\pi/3)\mathbb Z\}\) whose
  Chousionis–Mattila fixed-point integral \(\Phi(w)\) is non-zero, and \(\|T^*_K1\|_{L^2(\mathcal H^1|_E)}=\infty\).
* **Any linear group** (Theorem B∞, §6), irrational rotations included. Bounded \(T_K\) would give bounded twisted
  cylinder sums. A Livšic-type argument would then give a Lipschitz solution of a twisted cohomological equation, and
  hence the same identity between two infinite cones as in the finite case.

This covers all three classes asked for in the task:
* homotheties \(z\mapsto r_jz+b_j\);
* rotations in \((2\pi/3)\mathbb Z\), which leave \(K\) invariant;
* reflections, which conjugate \(K\).

It also covers the "twisted" IFS of Remark 5.3 in `constructor_A.md`, with rotations by odd multiples of \(\pi/3\).
These are *not* invisible to the CM test: words with an even number of such rotations are tested, and that suffices.
Finally it covers irrational rotations. The only self-similar class left open is OSC with touching cells (§6).

**Corollary B′ ([proved, cited CM]) and Corollary 6.4 ([proved, cited CM + Mattila–Melnikov–Verdera]).** For finite
linear groups, every real kernel
\(k=\Re(aK+bC)\) with \((a,b)\in\mathbb C^2\setminus\{0\}\) is unbounded on \(L^2(\mu')\) (§4).
* Infinite groups are handled by rotation averaging (Proposition 6.3). Boundedness of \(T_k\) passes to every rotated
  kernel \(k\circ R_\theta\), and averaging over \(\theta\) isolates the Fourier modes \(K,\bar K,C,\bar C\). The modes
  \(C,\bar C\) are excluded by Mattila–Melnikov–Verdera, and \(K,\bar K\) by Theorem B∞.
* So on every non-collinear SSC self-similar 1-set, every non-zero
  \(k\in\operatorname{span}_{\mathbb C}\{K,\bar K,C,\bar C\}\) is unbounded (Corollary 6.4).
* This includes all of Chunaev–Mateu–Tolsa's \(k_t=(\Re z)^3/|z|^4+t\Re z/|z|^2\), \(t\in\mathbb R\): in particular the
  whole open window \([-\sqrt2,-t_0]\), the value \(t=-3/4\) of this problem, and Huovinen's \(t=-1\).
* Huovinen's AD-regular example for \(k_{-1}\) therefore cannot be an SSC self-similar set. This is consistent with his
  construction, which uses super-fast varying subdivision numbers \(m_k\).

(Version 1 stated Corollary B′ for homotheties only; §4 and §6 give the extensions.)

**What is new compared with Chousionis–Mattila (CM) and Chousionis–Urbański (CU), §8.** CM's Theorem 2.3 and CU's
Theorem 4.1 are *criteria*: for a rotation-free IFS, a non-zero fixed-point integral \(\Phi(w)\) implies unboundedness.
They verify this hypothesis only in examples (CM Remark 2.5: \(z^3/|z|^4=\overline K\) on a Sierpiński-type gasket).
CU show that the kernels meeting the criterion are open and dense, and that for real-analytic kernels on rotation-free
separated sets principal values diverge a.e. Neither result gives \(L^2\)-unboundedness of a *given* kernel on a whole
class of sets. New here:
1. The criterion holds for \(K\), and for every \(\Re(aK+bC)\), on every set of the class (Theorem B, Corollary B′),
   by a rigidity argument: cone measures, bianalytic continuation, \(\partial_{\bar z}^2K=-\pi\partial_z\delta_0\).
2. Twisted, reflected and finite-rotation IFS are included. The extension of the criterion itself is routine (Lemma 2.1).
3. Arbitrary rotations (Theorem B∞). The ingredients are a twisted Livšic regularity step, spiral cones, and rotation
   averaging (Proposition 6.3) for the other kernels of the span.
4. An explicit sector witness (Proposition 5.1).
5. A skew-shift lemma showing that symmetric "twisted" layouts are often just similar copies of rotation-free sets
   (Lemma 7.1).

**Numerics (Aim 2, §7, [numerical]).** Families scanned: hexagonal layouts (6 or 7 maps of ratio 1/6 or 1/7), triangular
layouts, an alternating \(\pm\alpha\) hexagon, hexagonal reflections, and a rotated four-corner set. Angles were multiples
of \(\pi/12\) plus three irrational angles.
* In the hexagonal and triangular twisted families the smallest energy ratio is \(J_0^K/J_0^C\approx0.0147\) (7 maps,
  all rotation angles \(\equiv\pi/6\) mod \(\pi/3\)).
* For rotations by odd multiples of \(\pi/3\) the minimum there is \(0.0194\). That set is a similar copy of the
  rotation-free 7-map set (Lemma 7.1). Among layouts where Lemma 7.1 does not remove the twist, the minimum is \(0.0795\)
  (the triangle).
* The four-corner layout rotated by \(\pi\) is the four-corner set itself (Lemma 7.1), with ratio \(0.0032\). Rotated by
  \(\pi/3\) it gives \(0.174\).
* At irrational angles (infinite group, now covered by Theorem B∞) the values are \(\ge0.0149\) in the 7-map families and
  \(0.05\)–\(0.31\) in the other hexagonal and triangular ones. In the rotated four-corner family they come down to
  \(0.0035\) (at \(\alpha=0.01\sqrt2\) rad), continuously approaching the rotation-free value \(0.0032\) (§7.3).
* Rotations by \(\pi/6\) lower the ratio of the hexagonal and triangular layouts by up to 25%. This contradicts A's
  remark that adding rotations always increases it.
* No family shows exact vanishing, and none can: Theorem B∞ together with A's Theorem 5.1(d) gives \(J_0^K>0\) for
  every SSC similarity IFS. The symmetries of these families only identify parameter values (Lemma 7.1).
* Theorem B is genuinely non-constructive. On the rotation-free hexagon-plus-centre set with centre ratio
  \(r_0^*\approx0.17642\), all seven first-level CM integrals for \(K\) vanish (one by symmetry, six at \(r_0^*\)). The
  length-2 word 02 still has \(|\Phi_K|=0.102\), against an error bound of \(1.4\cdot10^{-5}\) (§7.1(b)). Similarly,
  on the four-corner set the real kernel \(k_{t_*}\), \(t_*\approx-0.7472\), passes all four vertex tests, while the
  word 14 certifies unboundedness (§7.1).

**Remaining gap.**
* Within self-similar sets, only the OSC case with touching cells remains. CM's criterion, Proposition 6.1 and the
  positive separation \(\delta_J\) all use SSC.
* Beyond that lie non-self-similar AD-regular sets, which is the actual problem. The proof uses exact repetition of the
  geometry at every scale: the cone identity of §3 compares two *infinite* self-similar cones. So it does not transfer
  to Moran-type sets with varying patterns, where JN-type cancellation would have to be excluded scale by scale.

**Mechanism (no sign/sector argument needed).**
1. CM's theorem, whose proof works verbatim for the complex kernel and for any similarity IFS provided the tested word
   acts trivially on \(K\), gives \(\Phi(w)=0\) for every such word (Lemma 2.1).
2. From these vanishing conditions alone: for two words \(J,J'\) whose maps are positive homotheties, the renormalised
   fields \(G_J,G_{J'}\) of the two infinite self-similar **cones** \(\nu_J,\nu_{J'}\) (which both extend \(\mu\)) differ by
   a constant on \(E\) (Lemmas 3.2–3.3).
3. \(G_J-G_{J'}\) is the restriction of a **bianalytic** function \(a(z)+\bar z\,b(z)\) (Lemma 3.4), because
   \(\partial_{\bar z}^2K=0\) off \(0\). A real-analytic function that is constant on a non-collinear self-similar set is
   constant near it (Taylor expansion + self-similarity, Lemma 3.5), hence on the connected complement of the cones
   (Lemma 3.6).
4. Applying \(\partial_{\bar z}^2\) in the sense of distributions, with \(\partial_{\bar z}^2K=-\pi\,\partial_z\delta_0\)
   (Lemma 3.7), gives \(\partial_z(\nu_J-\nu_{J'})=0\), so \(\nu_J=\nu_{J'}\). This is false: see Lemma 3.8 (exposed
   centre) or Remark 3.9 (any two distinct centres, via a commutator translation).
5. For an infinite group (Theorem B∞), item 1 is replaced as follows. Proposition 6.1 shows that bounded \(T_K\) gives
   bounded twisted cylinder sums. Their Cesàro limit solves \(h=F+\epsilon_{x_1}(h\circ\sigma)\), and Livšic's argument
   makes the solution Lipschitz. This yields \(G_J=h(v_J)-h\) on \(E\) for every word \(J\) whose linear part is a
   rotation. The cone measures of such spiral words are still positive, because the phases cancel. Items 3–4 then apply
   verbatim, and the commutator translations \(a_J^n\tau\) fill a line or the plane.

**Explicit witnesses (§5, [proved, cited CM]).** If \(\operatorname{conv}E\) has a vertex \(v\) of interior angle
\(\le\pi/3\) fixed by a map acting trivially on \(K\) (e.g. every rotation-free IFS with a triangular hull), then already
the vertex word has \(\Phi\ne0\) (sector sign of \(K\)).

---

## 1. Setting and notation

* IFS \(\mathcal S=\{S_1,\dots,S_m\}\), \(m\ge2\), \(S_j(z)=r_jL_jz+b_j\), \(L_jz=\omega_jz\) or \(L_jz=\omega_j\bar z\),
  \(|\omega_j|=1\), \(0<r_j<1\), \(\sum r_j=1\). Words \(w=w_1\cdots w_n\); \(S_w=S_{w_1}\circ\dots\circ S_{w_n}\),
  \(r_w=\prod r_{w_i}\), \(L_w=L_{w_1}\cdots L_{w_n}\), \(E_w=S_w(E)\); \(uv\) = concatenation, \(u^N\) = \(N\)-fold
  power. \(G=\langle L_1,\dots,L_m\rangle\subset O(2)\).
* SSC: \(E_i\cap E_j=\emptyset\) (\(i\ne j\)). Then the coding map \(\pi:\{1..m\}^{\mathbb N}\to E\) is a homeomorphism, so
  \(E\) is totally disconnected; \(0<\mathcal H^1(E)<\infty\); \(\mu:=\mathcal H^1|_E/\mathcal H^1(E)\) is the self-similar
  measure with weights \(r_j\), i.e. \(\mu|_{E_w}=r_w(S_w)_*\mu\) for every word \(w\); \(\mu\) is AD-regular (Hutchinson
  1981; Schief 1994; stated in CM p. 5). \(\delta_w:=\operatorname{dist}(E_w,E\setminus E_w)>0\) (SSC, compactness).
* Any AD-regular \(\mu'\) with support \(E\) satisfies \(C^{-1}\mu\le\mu'\le C\mu\); writing \(\mu'=f\mu\),
  \(\|T_{\mu'}g\|_{L^2(\mu')}\asymp\|T_\mu(fg)\|_{L^2(\mu)}\) and \(\|g\|_{L^2(\mu')}\asymp\|fg\|_{L^2(\mu)}\), so
  \(T\) is bounded on \(L^2(\mu')\) iff it is bounded on \(L^2(\mu)\). We work with \(\mu\) from now on.
* **Twist.** For \(L\in O(2)\) put \(\epsilon_L(\zeta)=\omega^{-3}\zeta\) if \(Lz=\omega z\), and
  \(\epsilon_L(\zeta)=\omega^{-3}\bar\zeta\) if \(Lz=\omega\bar z\). Then \(K(Lz)=\epsilon_L(K(z))\) (direct check:
  \(K(\omega z)=\bar\omega\bar z/(\omega^2z^2)=\omega^{-3}K(z)\); \(K(\omega\bar z)=\omega^{-3}z/\bar z^2=\omega^{-3}\overline{K(z)}\)),
  \(\epsilon_{LL'}=\epsilon_L\circ\epsilon_{L'}\), and \(\epsilon_L\) is an \(\mathbb R\)-linear isometry of \(\mathbb C\).
  With \(\epsilon_w:=\epsilon_{L_w}\):
  \[K(S_wa-S_wb)=r_w^{-1}\,\epsilon_w\big(K(a-b)\big).\tag{1.1}\]
  \(W_0:=\{w:\epsilon_w=\mathrm{id}\}=\{w: L_w \text{ is a rotation by an angle in }(2\pi/3)\mathbb Z\}\). Positive
  homotheties (\(L_w=\mathrm{id}\)) are in \(W_0\).
* **Change of variables (CV).** For a word \(u\), a Borel \(A\subset E\) and \(a\in\mathbb C\) with
  \(\operatorname{dist}(a,A)>0\):
  \(\int_{S_u(A)}K(S_ua-y)\,d\mu(y)=\epsilon_u\big(\int_AK(a-y')\,d\mu(y')\big)\).
  (Use \(\mu|_{E_u}=r_u(S_u)_*\mu\) and (1.1).)
* Fixed point \(x_w\) of \(S_w\) (\(w\) non-empty); **CM integral** \(\Phi(w):=\int_{E\setminus E_w}K(x_w-y)\,d\mu(y)\).
* **Kernel smoothness.** For \(w_1,w_2\ne0\):
  \(K(w_1)-K(w_2)=\overline{(w_1-w_2)}/w_1^2+\bar w_2(w_2-w_1)(w_2+w_1)/(w_1^2w_2^2)\), hence
  \[|K(w_1)-K(w_2)|\le 3|w_1-w_2|/\min(|w_1|,|w_2|)^2.\tag{1.2}\]

## 2. The Chousionis–Mattila criterion and its extension

**CM, Theorem 2.3** (V. Chousionis, P. Mattila, *Singular integrals on self-similar sets and removability for Lipschitz
harmonic functions in Heisenberg groups*, J. Reine Angew. Math. 691 (2014) 29–60; arXiv:1012.2281, Theorem 2.3, p. 6 of the
arXiv PDF). Setting: \((G,d)\) a complete separable metric group with isometric left translations and dilations
\(\delta_r\) (\(\mathbb C\) with \(\delta_rz=rz\) qualifies); IFS \(S_i=\tau_{q_i}\circ\delta_{r_i}\) (in \(\mathbb C\):
\(S_i(z)=r_iz+q_i\), \(r_i\in(0,1)\)); \(C\) a *separated* (= SSC) \(s\)-dimensional self-similar set; an
\(s\)-homogeneous kernel \(K_\Omega(x,y)=\Omega(x^{-1}y)/d(x,y)^s\), \(\Omega\) real-valued, continuous (off \(0\)) and
\(\Omega\circ\delta_r=\Omega\). *Statement:* if for some fixed point \(x\), \(\{x\}=\bigcap_kS_{w^k}(C)\), one has
\(\int_{C\setminus C_w}K_\Omega(x,y)\,d\mathcal H^sy\ne0\), then \(T^*_{K_\Omega}\) is unbounded in
\(L^2(\mathcal H^s\lfloor C)\), and \(\|T^*_{K_\Omega}(1)\|_{L^\infty(\mathcal H^s\lfloor C)}=\infty\).
(CM's Remark 2.5 notes that this makes \(z^3/|z|^4=\overline K\) unbounded on "many simple" self-similar sets, e.g. a
Sierpiński-type gasket.) The proof (pp. 6–9) also gives \(\int(T^*_C1)^2d\mu>M^2\mu(C)/2\) for every \(M\), i.e.
\(\|T^*1\|_{L^2}=\infty\).

**Lemma 2.1 (CM′) [proved, cited CM].** Let \(\mathcal S\) be any SSC IFS of similarities of \(\mathbb C\) with
\(\sum r_j=1\) (rotations and reflections allowed). If \(w\in W_0\) and \(\Phi(w)\ne0\), then \(\|T_K^*1\|_{L^2(\mu)}=\infty\);
hence \(\sup_\varepsilon\|T_{K,\varepsilon}\|_{L^2(\mu)\to L^2(\mu)}=\infty\). For a real kernel \(k\) with
\(k(S_ja-S_jb)=r_j^{-1}k(a-b)\) for all \(j\) (e.g. \(k=\Re(aK+bC)\) and all \(L_j=\mathrm{id}\)) the same holds with
\(\int_{E\setminus E_w}k(x_w-y)\,d\mu\ne0\) for any word \(w\) (this case is CM verbatim when \(L_j=\mathrm{id}\)).

*Proof.* We run CM's proof (pp. 6–9) and record what each step uses.
(a) *Linear growth along the periodic orbit.* By (CV) with \(\epsilon_{w^k}=\mathrm{id}\) and \(S_{w^k}x_w=x_w\):
\(\int_{E_{w^k}\setminus E_{w^{k+1}}}K(x_w-y)\,d\mu=\Phi(w)\) for all \(k\), so \(\int_{E\setminus E_{w^n}}K(x_w-y)\,d\mu=n\Phi(w)\),
of modulus \(>M\) for \(n\) large. (CM use (homome) here; we need \(w\in W_0\).)
(b) *Continuity.* \(p\mapsto\int_{E\setminus E_{w^n}}K(p-y)\,d\mu\) is continuous near \(x_w\), so there is \(n'>n\) with
\(\big|\int_{E\setminus E_{w^n}}K(p-y)\,d\mu\big|>M\) on \(E_{w^{n'}}\).
(c) *Transport to the cylinders \(C_{k,i}=S_{v}(E)\) of the splitting.* By (CV),
\(\int_{S_v(E)\setminus S_v(E_{w^n})}K(p-y)\,d\mu=\epsilon_v\big(\int_{E\setminus E_{w^n}}K(S_v^{-1}p-y)\,d\mu\big)\), and
\(\epsilon_v\) preserves the modulus. So \(|\cdot|>M\) for \(p\in S_v(E_{w^{n'}})\). CM need only this lower bound (they
use (homome) to get equality of real values; the modulus suffices because the cylindrical maximal operator
\(T^*_C1(p)=\sup|\int_{C_w\setminus C_v}K(p,y)\,d\mu|\) involves only moduli).
(d) *Measure count* \(\mu(\{T^*_C1>M\})>\mu(E)/2\): purely combinatorial, uses only \(\mu|_{E_v}=r_v(S_v)_*\mu\).
(e) *Lemma 2.4 of CM* (\(T^*_C1\le2T^*1+A_C\)): uses only \(|K(z)|\le1/|z|\), AD-regularity and the separation
\(\operatorname{dist}(C_v,C\setminus C_v)\ge\alpha_C\operatorname{diam}C_v\) (their (2.?) "disj", proved for SSC by
the same scaling argument, which is unaffected by rotations/reflections).
Hence \(\int(T_K^*1)^2d\mu=\infty\). Finally, if \(\sup_\varepsilon\|T_{K,\varepsilon}\|<\infty\), Cotlar's inequality for
standard Calderón–Zygmund kernels and measures of linear growth (Nazarov–Treil–Volberg, IMRN 1998; see Tolsa's book
*Analytic capacity, the Cauchy transform, and non-homogeneous Calderón–Zygmund theory*, Ch. 2) would make \(T^*_K\) bounded
on \(L^2(\mu)\), contradicting \(\|T^*_K1\|_{L^2}=\infty\) (\(1\in L^2(\mu)\)). The real-kernel statement is identical. ∎

## 3. Theorem B: proof

Throughout §3 assume the hypotheses of Theorem B and, **for contradiction**, that \(T_K\) is bounded on \(L^2(\mu)\).
By Lemma 2.1:
\[\Phi(w)=0\qquad\text{for every } w\in W_0.\tag{3.0}\]

### Step 0. Two homothety words, one fixing an exposed point

\(P:=\operatorname{conv}E\) is a compact convex set, not a segment. A point \(v\in P\) is *exposed* (by a unit vector
\(e\)) if \(\langle v,e\rangle>\langle p,e\rangle\) for all \(p\in P\setminus\{v\}\). Exposed points exist (a point of
\(P\) farthest from any fixed point is exposed) and belong to \(E\) (they are extreme points of \(\operatorname{conv}E\)).
Since \(S_j(E)\subset E\), \(S_j(P)=\operatorname{conv}S_j(E)\subset P\).

**Lemma 3.0 [proved].** If \(G\) is finite, some exposed point \(v^*\) of \(P\) is the fixed point of some word \(u\).

*Proof.* Let \(v_0\) be exposed by \(e_0\). Given \(v_i\) exposed by \(e_i\), let \(j_{i+1}\) be the index with
\(v_i\in E_{j_{i+1}}\) (unique by SSC), \(v_{i+1}:=S_{j_{i+1}}^{-1}v_i\in E\) and \(e_{i+1}:=L_{j_{i+1}}^{-1}e_i\). For
\(p\in P\setminus\{v_{i+1}\}\): \(S_{j_{i+1}}p\in P\setminus\{v_i\}\), so
\(0>\langle S_{j_{i+1}}p-S_{j_{i+1}}v_{i+1},e_i\rangle=r_{j_{i+1}}\langle p-v_{i+1},e_{i+1}\rangle\); thus \(v_{i+1}\) is
exposed by \(e_{i+1}\). All \(e_i\) lie in the finite orbit \(G e_0\), so \(e_a=e_b\) for some \(a<b\); an exposing
direction determines the exposed point, so \(v_a=v_b=S_{j_{a+1}}\cdots S_{j_b}v_b\). Take \(v^*=v_a\),
\(u=j_{a+1}\cdots j_b\). ∎

Put \(J:=u^{|G|}\). Then \(L_J=L_u^{|G|}=\mathrm{id}\), so \(S_J(z)=v^*+r_J(z-v^*)\) is a positive homothety centred at
\(v_J:=v^*\), and \(J\in W_0\). Let \(j\) be the first-level index with \(v^*\in E_j\), pick \(k\ne j\), and put
\(J':=k^{|G|}\): a positive homothety centred at \(v_{J'}:=x_k\in E_k\), so \(v_{J'}\ne v_J\). (For homothety IFS one can
simply take two first-level maps fixing two vertices of \(P\).)

From now on \(J\) denotes either of \(J,J'\) when a statement concerns one homothety word; \(S_J\) is a positive homothety
with centre \(v_J\) and ratio \(r_J\).

### Step 1. Block fields and the cone fields \(G_J\)

\(F_J(q):=\int_{E\setminus E_J}K(q-y)\,d\mu(y)\) for \(q\in\mathbb C\setminus(E\setminus E_J)\). By (1.2) and
\(\mu(E)=1\), \(|F_J(q)-F_J(q')|\le3\delta_J^{-2}|q-q'|\) for \(q,q'\in E_J\); and \(F_J(v_J)=\Phi(J)\).

**Lemma 3.1 (block decomposition) [proved].** For every word \(u\) (possibly empty) and \(M\ge1\), with
\(p_M:=S_u(x_{J^Mu})\) (so \(S_J^Mp_M=x_{J^Mu}\), \(p_M\in E_u\)):
\[\Phi(J^Mu)=\sum_{l=1}^MF_J(S_J^lp_M)+\int_{E\setminus E_u}K(p_M-y)\,d\mu(y).\]

*Proof.* \(E\setminus E_{J^Mu}=\bigsqcup_{m=0}^{M-1}S_{J^m}(E\setminus E_J)\sqcup S_{J^M}(E\setminus E_u)\). Put
\(x=x_{J^Mu}=S_J^Mp_M\). By (CV) with \(\epsilon_{J^m}=\mathrm{id}\):
\(\int_{S_{J^m}(E\setminus E_J)}K(x-y)\,d\mu=F_J(S_J^{-m}x)=F_J(S_J^{M-m}p_M)\) (\(m<M\)), and
\(\int_{S_{J^M}(E\setminus E_u)}K(x-y)\,d\mu=\int_{E\setminus E_u}K(p_M-y)\,d\mu\). Re-index \(l=M-m\). ∎

Define, for \(q\in E\),
\[G_J(q):=\sum_{l=1}^\infty\big[F_J(S_J^lq)-\Phi(J)\big].\]
The \(l\)-th term is at most \(3\delta_J^{-2}r_J^l\operatorname{diam}E\) in modulus, so the series converges uniformly and
\(G_J\in C(E)\).

**Lemma 3.2 [proved].** Under (3.0): for every \(u\in W_0\) (including \(u=\emptyset\)),
\[G_J(S_uv_J)=-\int_{E\setminus E_u}K(S_uv_J-y)\,d\mu(y).\]

*Proof.* \(J^Mu\in W_0\), so Lemma 3.1 and (3.0) (also \(\Phi(J)=0\)) give
\(0=\sum_{l=1}^M[F_J(S_J^lp_M)-\Phi(J)]+\int_{E\setminus E_u}K(p_M-y)\,d\mu\). As \(M\to\infty\),
\(x_{J^Mu}\in S_J^M(E)\to v_J\), so \(p_M\to S_uv_J\in E_u\). The partial sums converge uniformly on \(E\) to the continuous
\(G_J\), and \(q\mapsto\int_{E\setminus E_u}K(q-y)\,d\mu\) is continuous on \(E_u\) (by (1.2)). ∎

**Lemma 3.3 (the two cone fields differ by a constant on \(E\)) [proved].** Under (3.0) and \(G\) finite,
\(G_J-G_{J'}\equiv-G_{J'}(v_J)\) on \(E\).

*Proof.* Let \(u\in W_0\), \(N\ge1\). Then \(uJ'^N\in W_0\), and Lemma 3.2 gives
\(G_J(S_uS_{J'}^Nv_J)=-\int_{E\setminus E_{uJ'^N}}K(S_uS_{J'}^Nv_J-y)\,d\mu\). Split
\(E\setminus E_{uJ'^N}=(E\setminus E_u)\sqcup S_u(E\setminus E_{J'^N})\). By (CV) (\(\epsilon_u=\mathrm{id}\)) and then
\(E\setminus E_{J'^N}=\bigsqcup_{n<N}S_{J'^n}(E\setminus E_{J'})\) with (CV) again,
\[\int_{S_u(E\setminus E_{J'^N})}K(S_uS_{J'}^Nv_J-y)\,d\mu=\sum_{l=1}^NF_{J'}(S_{J'}^lv_J)=\sum_{l=1}^N\big[F_{J'}(S_{J'}^lv_J)-\Phi(J')\big]\xrightarrow[N\to\infty]{}G_{J'}(v_J).\]
Letting \(N\to\infty\) (\(S_uS_{J'}^Nv_J\to S_uv_{J'}\)) yields
\(G_J(S_uv_{J'})=-\int_{E\setminus E_u}K(S_uv_{J'}-y)\,d\mu-G_{J'}(v_J)\), while Lemma 3.2 for \(J'\) gives
\(G_{J'}(S_uv_{J'})=-\int_{E\setminus E_u}K(S_uv_{J'}-y)\,d\mu\). Subtracting:
\(G_J-G_{J'}=-G_{J'}(v_J)\) on \(\{S_uv_{J'}:u\in W_0\}\). This set is dense in \(E\): \(\epsilon\) maps words onto the
finite group \(\epsilon(G)\), so for any word \(w\) there is a word \(t\) with \(\epsilon_t=\epsilon_w^{-1}\); then
\(wt\in W_0\) and \(S_{wt}v_{J'}\in E_w\). Both sides are continuous. ∎

*Remark.* Lemmas 3.1–3.3 are the concrete form of Livšic's theorem (the cylinder field is a coboundary,
\(F=g-g\circ\sigma\) with \(g=-G_J+\)const); we do not need Livšic's theorem itself.

### Step 2. The cones and the bianalytic extension

Put \(\mu_0:=\mu|_{E\setminus E_J}\) and define the **cone measure**
\[\nu_J:=\sum_{m\in\mathbb Z}r_J^m\,(S_J^m)_*\mu_0\qquad(S_J^{m}:=(S_J^{-1})^{|m|}\text{ for }m<0).\]

**Lemma 3.4 [proved].**
(a) \(\nu_J|_E=\mu\); \(\operatorname{supp}\nu_J=C_J\cup\{v_J\}\), \(C_J:=\bigcup_{n\ge0}S_J^{-n}(E)\);
\(\nu_J(B(v_J,\rho))\le c_J\rho\) for all \(\rho>0\).
(b) \(C_J^{\rm ext}:=C_J\setminus E=\bigsqcup_{m\ge1}S_J^{-m}(E\setminus E_J)\) is closed, locally a finite union of
similar copies of compact subsets of \(E\), and \(\operatorname{dist}(C_J^{\rm ext},E)\ge\delta_J\).
(c) For \(z\in\mathbb C\setminus C_J^{\rm ext}\) and \(M\ge1\):
\(\sum_{l=1}^MF_J(S_J^lz)=\int_{S_J^{-M}(E)\setminus E}K(z-y)\,d\nu_J(y)\).
(d) \(\tilde G_J(z):=\int_{C_J^{\rm ext}}[K(z-y)-K(v_J-y)]\,d\nu_J(y)\) converges absolutely and locally uniformly on
\(U_J:=\mathbb C\setminus C_J^{\rm ext}\), equals \(G_J\) on \(E\), and is **bianalytic** on \(U_J\):
\(\tilde G_J=A_J(z)+\bar z\,B_J(z)\) with \(A_J,B_J\) holomorphic on \(U_J\). Moreover \(\tilde G_J\in L^1_{\rm loc}(\mathbb C)\)
(the integral converges absolutely for a.e. \(z\in\mathbb C\)).

*Proof.* (a) \(\mu=\mu_0+\mu|_{E_J}=\mu_0+r_J(S_J)_*\mu\); iterating,
\(\mu=\sum_{m=0}^{n-1}r_J^m(S_J^m)_*\mu_0+r_J^n(S_J^n)_*\mu\), and the last term has mass \(r_J^n\to0\). The pieces with
\(m<0\) lie in \(C_J^{\rm ext}\), disjoint from \(E\) by (b). The \(m\)-th piece lies in the annulus
\(c_1r_J^m\le|y-v_J|\le c_2r_J^m\) (\(c_1=\operatorname{dist}(v_J,E\setminus E_J)>0\), \(c_2=\operatorname{diam}E\)) and has
mass \(\le r_J^m\); summing over \(m\) with \(c_1r_J^m\le\rho\) gives \(\nu_J(B(v_J,\rho))\le\rho/(c_1(1-r_J))\).
(b) \(S_J^{-m}(E\setminus E_J)\cap E=S_J^{-m}\big((E\setminus E_J)\cap E_{J^m}\big)=\emptyset\) and its distance to
\(E=S_J^{-m}(E_{J^m})\) is \(r_J^{-m}\operatorname{dist}(E\setminus E_J,E_{J^m})\ge\delta_J\). The \(m\)-th piece lies
outside \(B(v_J,c_1r_J^{-m})\), so the union is locally finite, hence closed.
(c) \(\nu_J|_{S_J^{-l}(E\setminus E_J)}=r_J^{-l}(S_J^{-l})_*\mu_0\) and \(K(S_J^{-l}a-S_J^{-l}b)=r_J^lK(a-b)\), so
\(\int_{S_J^{-l}(E\setminus E_J)}K(z-y)\,d\nu_J=\int_{E\setminus E_J}K(S_J^lz-y')\,d\mu(y')=F_J(S_J^lz)\); and
\(\bigsqcup_{l=1}^MS_J^{-l}(E\setminus E_J)=S_J^{-M}(E)\setminus E\).
(d) Let \(Q\subset U_J\) be compact, \(d_Q=\operatorname{dist}(Q,C_J^{\rm ext})>0\), \(R_Q=\max_Q|z-v_J|\). For
\(|y-v_J|\ge2R_Q\), (1.2) gives \(|K(z-y)-K(v_J-y)|\le12R_Q|y-v_J|^{-2}\); otherwise the integrand is
\(\le d_Q^{-1}+\delta_J^{-1}\). With (a), \(\int_{|y-v_J|\ge2R_Q}|y-v_J|^{-2}d\nu_J<\infty\) (dyadic shells). For
\(z\in E\), (c) applied to \(z\) and to \(v_J\) (where \(F_J(S_J^lv_J)=\Phi(J)\)) shows that the integral over
\(S_J^{-M}(E)\setminus E\) equals \(\sum_{l\le M}[F_J(S_J^lz)-\Phi(J)]\), whence \(\tilde G_J=G_J\) on \(E\). Bianalyticity:
\[K(z-y)-K(v-y)=\bar z\Big[\tfrac1{(z-y)^2}-\tfrac1{(v-y)^2}\Big]+\frac{\bar z-\bar v}{(v-y)^2}-\bar y\Big[\tfrac1{(z-y)^2}-\tfrac1{(v-y)^2}\Big]\]
(\(v=v_J\)); each bracket is \(O(|y|^{-2})\) uniformly on \(Q\), so
\(B_J(z)=\int[\frac1{(z-y)^2}-\frac1{(v-y)^2}]d\nu_J+\int\frac{d\nu_J}{(v-y)^2}\) and
\(A_J(z)=-\int\bar y[\frac1{(z-y)^2}-\frac1{(v-y)^2}]d\nu_J-\bar v\int\frac{d\nu_J}{(v-y)^2}\) (integrals over
\(C_J^{\rm ext}\)) are locally uniform limits of holomorphic functions, hence holomorphic. Local integrability: for
\(|z|\le R\), split \(y\) at \(|y-v_J|=4R+4|v_J|\); the near part is \(\le\int|z-y|^{-1}d\nu_J+\delta_J^{-1}\nu_J(\dots)\)
and \(\int_{|z|\le R}|z-y|^{-1}dA(z)\le2\pi R\); the far part is bounded as above. ∎

### Step 3. Rigidity: constant on \(E\) ⇒ constant on the complement of the cones

**Lemma 3.5 (Taylor rigidity on self-similar sets) [proved].** Let \(E\) be the attractor of any IFS of similarities, not
contained in a line, and let \(f\) be real-analytic (real or complex valued) on an open \(U\supset E\) with
\(f|_E\equiv0\). Then \(f\equiv0\) on a neighbourhood of \(E\), hence on every connected component of \(U\) that meets
\(E\).

*Proof.* Fix \(x\in E\) with coding \(x_1x_2\dots\); \(w_n=x_1\cdots x_n\), \(x=S_{w_n}y_n\) with
\(y_n\in E\), and \(S_{w_n}y-x=r_{w_n}L_{w_n}(y-y_n)\). If \(f\not\equiv0\) near \(x\), its Taylor series at \(x\) has a
lowest non-zero homogeneous part \(P_d\) (\(d\ge1\) since \(f(x)=0\)):
\(|f(x+h)-P_d(h)|\le C|h|^{d+1}\) for \(|h|\le\eta\). For \(y\in E\) and \(n\) large,
\(0=f(S_{w_n}y)=r_{w_n}^dP_d(L_{w_n}(y-y_n))+O(r_{w_n}^{d+1})\), so \(|P_d(L_{w_n}(y-y_n))|\le C'r_{w_n}\). Along a
subsequence \(y_n\to y_*\in E\), \(L_{w_n}\to L_*\): \(P_d(L_*(y-y_*))=0\) for all \(y\in E\). The zero set of the non-zero
homogeneous polynomial \(h\mapsto P_d(L_*h)\) (take its real or imaginary part, whichever is non-zero) is \(\{0\}\) or a
union of at most \(d\) lines through \(0\). So \(E\subset y_*+\ell_1\cup\dots\cup\ell_q\). Take \(y\in E\setminus\{y_*\}\);
it lies on exactly one of these lines, \(\ell\), at distance \(\rho>0\) from the others. A cell \(E_w\ni y\) of diameter
\(<\rho\) lies in \(E\cap B(y,\rho)\subset y_*+\ell\), so \(E=S_w^{-1}(E_w)\) lies in a line: contradiction. ∎

**Lemma 3.6 (connectivity) [proved, cited dimension theory].** Let \(A\subset\mathbb C\) be closed and a countable union
of compact totally disconnected sets. Then \(\mathbb C\setminus A\) is connected.

*Proof.* Compact totally disconnected metric spaces are 0-dimensional; by the sum theorem (Hurewicz–Wallman,
*Dimension Theory*, 1941, Thm II.2: a separable metric space that is a countable union of closed 0-dimensional subsets
is 0-dimensional) \(\dim A=0\); and \(\mathbb R^n\) is not separated by any subset of dimension \(\le n-2\)
(Hurewicz–Wallman, Ch. IV, Cor. to Thm IV.4). *Alternative proof (for our \(A\)):* \(A\) is purely 1-unrectifiable with
locally finite \(\mathcal H^1\); by the Besicovitch–Federer projection theorem two directions \(\theta,\theta'\) exist in
which \(A\cap\bar B(0,R)\) projects to a null set, so a.e. line in these directions misses \(A\cap\bar B(0,R)\), and any two
points of \(B(0,R/4)\setminus A\) can be joined inside \(B(0,R)\setminus A\) by short segments plus pieces of two such lines. ∎

Apply this to \(A:=C_J^{\rm ext}\cup C_{J'}^{\rm ext}\): by Lemma 3.4(b) it is closed and a countable union of similar
copies of compact subsets of the totally disconnected \(E\). Put \(V:=\mathbb C\setminus A\supset E\) (connected, and
\(A\) has zero area since it has \(\sigma\)-finite \(\mathcal H^1\) measure). Let
\[H:=\tilde G_J-\tilde G_{J'}\quad\text{on }V.\]
\(H\) is bianalytic, hence real-analytic, on \(V\), and \(H\equiv c:=-G_{J'}(v_J)\) on \(E\) (Lemmas 3.3, 3.4(d)). By
Lemma 3.5, \(H-c\equiv0\) near \(E\); since \(V\) is connected, \(H\equiv c\) on \(V\), i.e. **a.e. on \(\mathbb C\)**.

### Step 4. \(\partial_{\bar z}^2\) recovers the measure

**Lemma 3.7 [proved].** \(\partial_{\bar z}^2K=-\pi\,\partial_z\delta_0\) in \(\mathcal D'(\mathbb C)\); i.e.
\(\int K(z-y)\,\partial_{\bar z}^2\varphi(z)\,dA(z)=\pi\,\partial_z\varphi(y)\) for \(\varphi\in C_c^\infty\), \(y\in\mathbb C\).
(Similarly \(\partial_{\bar z}^2C=\pi\,\partial_{\bar z}\delta_0\).)

*Proof.* \(g=\bar z/z\) is bounded and homogeneous of degree 0; its distributional derivatives equal the pointwise ones
(the boundary terms on \(|z|=\epsilon\) are \(O(\epsilon)\)): \(\partial_zg=-\bar z/z^2=-K\), \(\partial_{\bar z}g=1/z\).
Since \(\partial_{\bar z}(1/z)=\pi\delta_0\), \(\partial^2_{\bar z}K=-\partial_z\partial^2_{\bar z}g=-\pi\partial_z\delta_0\).
Then \(\langle K,\partial_{\bar z}^2\varphi\rangle=\langle\partial_{\bar z}^2K,\varphi\rangle=\pi\partial_z\varphi(0)\). ∎

Let \(\sigma:=\nu_J-\nu_{J'}\) (both restrict to \(\mu\) on \(E\), so \(\sigma=\nu_J|_{C^{\rm ext}_J}-\nu_{J'}|_{C^{\rm ext}_{J'}}\);
\(|\sigma|(B(0,\rho))\lesssim1+\rho\)), and let \(\tilde H:=\tilde G_J-\tilde G_{J'}\in L^1_{\rm loc}(\mathbb C)\) (Lemma
3.4(d)); \(\tilde H=H=c\) a.e. For \(\varphi\in C_c^\infty\), Fubini (the double integral converges absolutely by the
estimates in Lemma 3.4(d)) and \(\int\partial_{\bar z}^2\varphi\,dA=0\) give
\[0=c\int\partial_{\bar z}^2\varphi\,dA=\int\tilde H\,\partial_{\bar z}^2\varphi\,dA
=\int\Big(\int K(z-y)\partial_{\bar z}^2\varphi(z)\,dA(z)\Big)d\sigma(y)=\pi\int\partial_z\varphi\,d\sigma .\]
So \(\partial_z\sigma=0\) in \(\mathcal D'\). By hypoellipticity of \(\partial_z\) (Weyl's lemma), \(\sigma=h\,dA\) with
\(h\) smooth; \(|\sigma|\) is concentrated on the Lebesgue-null set \(A\), so \(\sigma=0\), i.e. \(\nu_J=\nu_{J'}\).

### Step 5. The two cones are different

**Lemma 3.8 [proved].** \(\nu_J\ne\nu_{J'}\).

*Proof.* If equal, the supports \(C_J\cup\{v_J\}\) and \(C_{J'}\cup\{v_{J'}\}\) coincide, hence so do their closed convex
hulls. \(\operatorname{conv}C_J=\bigcup_nS_J^{-n}(P)=v_J+\bigcup_nr_J^{-n}(P-v_J)=v_J+\mathbb R_+(P-v_J)\) (an increasing union of
convex sets; \(0\in P-v_J\)). Let \(e\) expose \(v_J=v^*\). Then \(v_J+\mathbb R_+(P-v_J)\subset\{\langle\cdot-v_J,e\rangle\le0\}\).
But \(q_t:=v_{J'}+t(v_J-v_{J'})\in v_{J'}+\mathbb R_+(P-v_{J'})\) for all \(t\ge0\), and
\(\langle q_t-v_J,e\rangle=(t-1)\langle v_J-v_{J'},e\rangle>0\) for \(t>1\), since \(v_J\) is the unique maximiser of
\(\langle\cdot,e\rangle\) on \(P\ni v_{J'}\). ∎

Steps 3–5 contradict each other, so (3.0) fails: some \(w\in W_0\) has \(\Phi(w)\ne0\), and by Lemma 2.1 \(T_K\) is
unbounded. This proves Theorem B. ∎

**Remark 3.9 (Lemma 3.8 without exposed points) [proved].** Let \(J,J'\) be any two words with \(S_J,S_{J'}\) positive
homotheties and \(v_J\ne v_{J'}\), for instance \(J=j^{|G|}\), \(J'=k^{|G|}\) with \(j\ne k\). Then \(\nu_J\ne\nu_{J'}\). So
Lemma 3.0 and the convex-hull argument can be dropped.

*Proof.* From the definition, \((S_J)_*\nu_J=r_J^{-1}\nu_J\). Suppose \(\nu:=\nu_J=\nu_{J'}\).
1. The commutator \(h=S_JS_{J'}S_J^{-1}S_{J'}^{-1}\) is the translation by \(\tau=(1-r_J)(1-r_{J'})(v_J-v_{J'})\ne0\)
   (direct computation with \(v_{J'}=0\)), and \(h_*\nu=\nu\). Likewise \(S_J^nhS_J^{-n}\), the translation by
   \(r_J^n\tau\), preserves \(\nu\).
2. These translations generate a dense subgroup of \(\mathbb R\tau\). For \(\varphi\in C_c\), the map
   \(t\mapsto\int\varphi(z+t\tau)\,d\nu\) is continuous, so \(\nu\) is invariant under all translations along \(\tau\).
   In coordinates along and across \(\tau\) this means \(\nu=\mathcal L^1\otimes\rho\).
3. Then \(\nu(C_J)=\int\mathcal H^1(C_J\cap\ell_s)\,d\rho(s)=0\), because \(\mathcal H^1(E\cap\ell)=0\) for every line
   (§4) and \(C_J\) is a countable union of similar copies of \(E\). But \(\nu\) is a non-zero measure concentrated on
   \(C_J\). ∎

## 4. Corollary B′ (real kernels, finite linear group)

**Corollary B′ [proved, cited CM].** Assume SSC, \(\sum r_j=1\), \(E\) not in a line, and \(G=\langle L_j\rangle\) finite. Let
\(k=\Re\mathcal K\), \(\mathcal K=aK+bC\), \((a,b)\ne(0,0)\). Then \(T^*_k\) is unbounded on \(L^2(\mu)\), and by Cotlar so
is \(T_k\). (Version 1 assumed \(L_j=\mathrm{id}\).)

*Step 1: the criterion for \(k\).* Put \(W_{\rm id}:=\{w:L_w=\mathrm{id}\}\). For \(w\in W_{\rm id}\),
\(\mathcal K(S_wa-S_wb)=r_w^{-1}\mathcal K(a-b)\), and the same holds for \(k\). We claim: if
\(\int_{E\setminus E_w}k(x_w-y)\,d\mu\ne0\) for some \(w\in W_{\rm id}\), then \(\int(T^*_k1)^2d\mu=\infty\). The proof is
CM's (quoted in Lemma 2.1), with one change.
* Steps (a), (b) are unchanged, since \(w\in W_{\rm id}\). They give
  \(\int_{E\setminus C^1}k(p-y)\,d\mu>M\) on \(C^2\), where \(C^1=E_{w^m}\) and \(C^2=E_{w^{m'}}\).
* In CM's splitting (proof of their Theorem 2.3, cylinders \(C_{k,i}\), captured pieces \(C^2_{k,i}\)) every remaining cylinder \(C_{k,i}=S_v(E)\) gets the captured piece
  \(S_v(C^2)\). The transport to it needs \(k\circ L_v=k\), which fails when \(L_v\ne\mathrm{id}\).
* Fix: for each \(g\in G\) choose a word \(t_g\) with \(L_{t_g}=g^{-1}\). This is possible since \(G\) is finite, so every
  inverse is a positive power. Capture \(S_{vt_{L_v}}(C^2)\) instead. Then \(L_{vt_{L_v}}=\mathrm{id}\), so (CV) gives
  \(\int_{C_{vt}\setminus S_{vt}(C^1)}k(p-y)\,d\mu=\int_{E\setminus C^1}k(S_{vt}^{-1}p-y)\,d\mu>M\) on the captured
  piece. Hence \(T^*_C1>M\) there.
* The captured proportion of every remaining cylinder is at least
  \(\lambda':=\lambda\min_g r_{t_g}>0\), where \(\lambda=\mu(C^2)\). The rest of the cylinder is again a finite disjoint
  union of cylinders. CM's "same generation" bookkeeping is used only to describe these unions, so after \(n\) rounds the
  uncaptured measure is at most \((1-\lambda')^n<\frac12\).
* Step (e) (CM Lemma 2.4) is unchanged.

*Step 2: rigidity.* If \(T_k\) is bounded, Step 1 gives \(\Re\Phi_{\mathcal K}(w)=0\) for all \(w\in W_{\rm id}\). Run §3
with \(W_{\rm id}\) in place of \(W_0\):
* \(J=j^{|G|}\) and \(J'=k^{|G|}\) lie in \(W_{\rm id}\).
* In Lemma 3.3, density of \(\{S_uv_{J'}:u\in W_{\rm id}\}\) follows by choosing \(t\) with \(L_t=L_w^{-1}\).
* Lemma 3.8 is replaced by Remark 3.9.

All identities of §3 are \(\mathbb R\)-linear in the kernel, so their real parts hold: \(\Re H\equiv c\) on \(E\), where
\(H\) is built as in §3 with \(\mathcal K\) in place of \(K\).

*Step 3: from \(\Re H\equiv c\) to \(\sigma=0\).* \(H\) is bianalytic on \(V\) (\(\partial_{\bar z}^2\mathcal K=0\) off
\(0\)), so Lemma 3.5 and connectivity give \(\Re H\equiv c\) on \(V\). Write \(H=c+ih\) with \(h\) real; then
\(\partial_{\bar z}^2h=0\) and, conjugating, \(\partial_z^2h=0\). Writing \(h=\alpha(z)+\bar z\beta(z)\) locally,
\(\partial_z^2h=\alpha''+\bar z\beta''=0\) forces \(\alpha''=\beta''=0\), so \(h=c_0+c_1z+c_2\bar z+c_3|z|^2\) on \(V\)
(one polynomial, by analytic continuation), and \(\partial_{\bar z}^2(c+ih)=0\) on \(\mathbb C\). Lemma 3.7 then gives
\(\pi\int(a\partial_z\varphi-b\partial_{\bar z}\varphi)\,d\sigma=0\) for all test \(\varphi\), i.e.
\((a\partial_z-b\partial_{\bar z})\sigma=0\). If \(|a|\ne|b|\) this operator is elliptic and \(\sigma=0\) as before. If
\(|a|=|b|\ne0\) it is a non-zero multiple of a real directional derivative \(\partial_\nu\), so \(\sigma\) is invariant
under translations in direction \(\nu\): \(\sigma=dt\otimes\tau\) in coordinates \((t,s)\) along/across \(\nu\); as
\(|\sigma|\) is concentrated on \(A\), Fubini gives \(\mathcal H^1(A\cap\{s=s_0\})>0\) for \(|\tau|\)-a.e. \(s_0\) unless
\(\tau=0\). But \(\mathcal H^1(E\cap\ell)=0\) for every line \(\ell\), for any linear group. If not, take a cell-density point
\(x\) of \(E\cap\ell\). Then \(\mu(E\cap S_{x|n}^{-1}\ell)=\mu(E_{x|n}\cap\ell)/r_{x|n}\to1\), and for a limit line
\(\ell_\infty\) of the lines \(S_{x|n}^{-1}\ell\) upper semicontinuity gives \(\mu(E\cap\ell_\infty)=1\). So
\(E\subset\ell_\infty\), which is excluded. The same holds for \(A\). So \(\sigma=0\), contradicting Remark 3.9. (Lemma 3.8
also applies when \(J\) fixes an exposed point, as in Step 0.) ∎

**Remark 4.2 (the kernels \(K_n=\bar z^n/z^{n+1}\)) [proved, same proof].** For every \(n\ge1\), Theorem B and
Corollary B′ (the latter for the real kernels \(\Re(aK_n)\), \(a\ne0\)) hold with \(K_n\) in place of \(K\). The changes
are:
* Twist: \(K_n(\omega z)=\omega^{-(2n+1)}K_n(z)\) and \(K_n(\omega\bar z)=\omega^{-(2n+1)}\overline{K_n(z)}\); the
  finite group, (1.2) (with another constant) and \(|K_n|=1/|z|\) are used as before.
* Fields are polyanalytic of order \(n+1\), hence real-analytic.
* \(\partial_{\bar z}^{n+1}K_n=(-1)^n\pi\,\partial_z^n\delta_0\), since
  \(K_n=\frac{(-1)^n}{n!}\partial_z^n(\bar z^n/z)\) and \(\partial_{\bar z}^{n+1}(\bar z^n/z)=n!\,\pi\delta_0\).
* \(\partial_z^n\) is elliptic, so \(\partial_z^n\sigma=0\) forces \(\sigma=0\).
* In the real case, \(\Re H\equiv c\) gives \(H=c+ih\) with \(\partial_{\bar z}^{n+1}h=\partial_z^{n+1}h=0\). So \(h\) is a
  polynomial of bidegree \(\le(n,n)\), and \(\partial_{\bar z}^{n+1}(c+ih)=0\).

*Several frequencies [sketch].* For \(k=\Re\sum_{n\le N}a_nK_n\) the same steps give \(P(\partial)\sigma=0\) with
\(P=\pi\sum_n(-1)^na_n\partial_z^n\partial_{\bar z}^{N-n}\). The proof closes whenever \(P\) is elliptic, i.e. when
\(\sum_n(-1)^na_n(i\zeta)^n(i\bar\zeta)^{N-n}\ne0\) for real \(\zeta\ne0\); this holds for generic \((a_n)\) and gives
\(|a|\ne|b|\) for \(N=1\). The non-elliptic case needs the Fourier-support argument, which is done only for \(N=1\).

*Remark (scope of the method).* The proof uses about \(K\) only: (i) invariance (1.1) up to isometries of the target
(a finite group of them in §3–§4; arbitrary ones in Theorem B∞), (ii) a constant-coefficient operator \(D\) with \(DK\) = derivative of \(\delta_0\) such that
fields are real-analytic off the support (\(D=\partial_{\bar z}^2\)), (iii) injectivity of the resulting operator on
measures carried by purely unrectifiable sets. For odd kernels \(\Omega(\theta)/r\) with \(\Omega\) a trigonometric
polynomial the same scheme applies with \(D=\partial_{\bar z}^{n}\) [sketch]. It cannot apply to arbitrary continuous
\(\Omega\) (no PDE), which is consistent with CM's open question for general homogeneous kernels.

## 5. Explicit witnesses: the sector criterion

**Proposition 5.1 [proved, cited CM].** Let \(v\) be an exposed point of \(P=\operatorname{conv}E\) and \(J\in W_0\) a word
with \(S_J\) a positive homothety centred at \(v\) (for homothety IFS: any vertex \(v=x_j\), \(J=j\)). If \(E\) lies in a
closed sector with apex \(v\) and opening \(\alpha\le\pi/3\), then \(\Phi(J)\ne0\), so \(T_K\) is unbounded.

*Proof.* Let the sector be \(\{v+\rho e^{i\psi}:\rho\ge0,\ \psi\in[\psi_0,\psi_0+\alpha]\}\). For \(y=v+\rho e^{i\psi}\),
\(K(v-y)=-e^{-3i\psi}/\rho\). With \(e^{i\beta}:=-e^{i(3\psi_0+3\alpha/2)}\),
\(\Re\big(e^{i\beta}K(v-y)\big)=\cos\big(3(\psi-\psi_0)-3\alpha/2\big)/\rho\ge0\) since
\(|3(\psi-\psi_0)-3\alpha/2|\le3\alpha/2\le\pi/2\), with equality only if \(\alpha=\pi/3\) and \(y\) is on a boundary ray.
\(E\setminus E_J\) is relatively open in \(E\), non-empty, at positive distance from \(v\), so
\(\Re(e^{i\beta}\Phi(J))>0\) unless \(\alpha=\pi/3\) and \(E\setminus E_J\subset\ell_1\cup\ell_2\) (the boundary rays). In that case
\(E=\{v\}\cup\bigcup_{k\ge0}S_J^k(E\setminus E_J)\subset\ell_1\cup\ell_2\) (\(S_J\) maps rays from \(v\) into themselves); a small
cell around a point of \(E\cap\ell_1\setminus\{v\}\) then lies in \(\ell_1\), so \(E\) is collinear — excluded. ∎

For homothety IFS, \(P\) is the convex hull of the fixed points \(x_j\) (it is \(S_j\)-invariant since
\(S_j(P)=r_jP+(1-r_j)x_j\subset P\)), every vertex is some \(x_j\), and every triangular hull has an angle \(\le\pi/3\). So
Proposition 5.1 gives an explicit witness (the vertex word) for **all rotation-free IFS with triangular hull**, and for
all with some hull angle \(\le\pi/3\). For hulls with all angles \(>\pi/3\) (four-corner set, regular polygons) Theorem B
is non-constructive: it asserts some \(\Phi(w)\ne0\) without saying which \(w\). For \(K\) on the four-corner set the
vertex word already works, by A's certified computation (\(\Phi(1)\approx-0.0026(1+i)\)). For some real kernels in
Corollary B′ it does not (§7.1).

## 6. Infinite linear groups (Theorem B∞), and what is not covered

If some rotation angle is not in \(\pi\mathbb Q\), the group \(G\) is infinite. Lemma 2.1 still applies to words in
\(W_0\), but \(W_0\) may be trivial: if all maps rotate by the same irrational angle, \(\omega_w^3\ne1\) for all
\(w\ne\emptyset\). The density argument of Lemma 3.3 and Lemma 3.0 can then fail. The replacement is Proposition 6.1:
boundedness is equivalent to bounded twisted cylinder sums. Bounded sums are then turned into a continuous solution of a
twisted cohomological equation (Theorem B∞, Step 2).

**Proposition 6.1 (bounded twisted cylinder sums) [proved, cited CM + Cotlar; the converse cited from A, Thm 5.2
(iii)⇒(i), unaudited].** Let \(\mathcal S\) be any SSC IFS of similarities with \(\sum r_j=1\) (any linear group). For
\(x\in E\) put \(T^{(n)}1(x):=\int_{E\setminus E_{x|n}}K(x-y)\,d\mu(y)\) and \(B:=\sup_{x\in E,\,n\ge0}|T^{(n)}1(x)|\). Then:
* \(T_K\) is bounded on \(L^2(\mu)\) iff \(B<\infty\);
* \(T^{(n)}1(x)=\sum_{k<n}\epsilon_{x|k}\big(F(\sigma^kx)\big)\), where \(F(x)=\int_{E\setminus E_{x_1}}K(x-y)\,d\mu\). This
  is a Birkhoff sum twisted by the cocycle \(\epsilon\).

*Proof.* The formula is (CV) applied to \(E_{x|k}\setminus E_{x|k+1}=S_{x|k}(E\setminus E_{x_{k+1}})\).

If \(B=\infty\):
1. Given \(M\), choose \(x,n\) with \(|T^{(n)}1(x)|>2M\).
2. By continuity on \(E_{x|n}\) there is \(n'>n\) with \(|\int_{E\setminus C^1}K(p-y)\,d\mu|>M\) for \(p\in C^2\), where
   \(C^1=E_{x|n}\) and \(C^2=E_{x|n'}\).
3. CM's splitting, with moduli as in Lemma 2.1(c) (\(|\epsilon_v\zeta|=|\zeta|\)), gives \(\mu\{T^*_C1>M\}>\frac12\).
4. Since \(M\) is arbitrary, \(T^*_C1=\infty\) on a set of measure \(\ge\frac12\). CM's Lemma 2.4 and Cotlar then make
   \(T_K\) unbounded.

If \(B<\infty\): \(|T_\varepsilon1-T^{(n(\varepsilon,x))}1|=O(1)\) by SSC and AD-regularity, so \(T_\varepsilon1\) is
uniformly bounded, and the T(1) theorem applies (A's argument). ∎

*Check of the twist convention [numerical].* `code_B/twisted_sum_identity_check.py` tests the twisted Birkhoff
formula, with \(\epsilon\) as in §1, on a 7-map IFS with irrational rotations and one reflection. The test points have
codings that start with the reflection. At level 5, with \(F(\sigma^kx)\) discretised at level \(5-k\), the formula is
exact, and the discrepancy is \(\le2.7\cdot10^{-13}\) for \(n\le5\).

**Corollary 6.2 (quantitative twisted CM test) [proved].** If \(T_K\) is bounded, then every word \(w\) with \(L_w\) a
rotation by \(\arg\omega_w\) satisfies \(|\Phi(w)|\le(B/\sqrt3)\,|1-\omega_w^{-3}|\).

*Proof.* \(T^{(k|w|)}1(x_w)=\Phi(w)\frac{1-\omega_w^{-3k}}{1-\omega_w^{-3}}\) (A, Remark 5.3), and some \(k\) has
\(|1-\omega_w^{-3k}|\ge\sqrt3\): the multiples of any non-zero angle visit \([2\pi/3,4\pi/3]\) mod \(2\pi\). ∎

So twisted fixed-point tests are not silent, but for an infinite group no single one of them need detect anything.
The next theorem takes another route.

**Theorem B∞ [proved, cited CM + Cotlar through Proposition 6.1].** Theorem B holds without assuming \(G\) finite. If
\(\mathcal S\) is an SSC IFS of similarities of \(\mathbb C\) with \(\sum r_j=1\) whose attractor \(E\) is not contained
in a line, then \(T_K\) is unbounded on \(L^2(\mu')\) for every AD-regular \(\mu'\) with \(\operatorname{supp}\mu'=E\).
Rotations by arbitrary angles and reflections are allowed.

*Proof.* Suppose \(T_K\) is bounded. By Proposition 6.1, \(B<\infty\). Write \(S_n:=T^{(n)}1\),
\((Ug)(x):=\epsilon_{x_1}\big(g(\sigma x)\big)\) and \(\delta:=\min_a\operatorname{dist}(E_a,E\setminus E_a)\). Then
\[S_n=F+U S_{n-1}\quad(S_0=0).\tag{6.1}\]

*Step 1: a bounded solution.* The Cesàro means \(A_N:=N^{-1}\sum_{n=1}^NS_n\) satisfy \(|A_N|\le B\) and
\(A_N=F+\frac{N-1}NUA_{N-1}\).
* \(U\) is the adjoint of \(\varphi\mapsto\sum_jr_j\epsilon_j^{\top}(\varphi\circ S_j)\), a contraction of
  \(L^1(\mu;\mathbb R^2)\) (use \(\mu|_{E_j}=r_j(S_j)_*\mu\)). So \(U\) is weak-* continuous on \(L^\infty(\mu;\mathbb R^2)\).
* Let \(h\) be a weak-* limit point of \((A_N)\). It is also one of \((A_{N-1})\), because
  \(\|A_N-A_{N-1}\|_\infty\le2B/N\).
* Hence \(\|h\|_\infty\le B\) and
\[h=F+Uh\quad\mu\text{-a.e.}\tag{6.2}\]

*Step 2: Livšic regularity — \(h\) agrees a.e. with a Lipschitz \(\tilde h\) satisfying (6.2) everywhere on \(E\).*
* **Backward orbits.** Take symbols \(a=(a_k)_{k\ge1}\) and \(z\in E\); put \(z_0=z\) and \(z_k=S_{a_k}z_{k-1}\). Then
  \(z_k\in E_{a_k}\) and \(\sigma z_k=z_{k-1}\). If (6.2) holds at every \(z_k\), then
  \(h(z_{k-1})=\epsilon_{a_k}^{-1}(h(z_k)-F(z_k))\).
* **Difference formula.** For two such points \(z,z'\) with the same \(a\), and with \(P_k:=\epsilon_{a_k}\circ\cdots\circ\epsilon_{a_1}\)
  (isometries),
  \[h(z)-h(z')=P_n^{-1}\big(h(z_n)-h(z'_n)\big)-\sum_{k=1}^nP_k^{-1}\big(F(z_k)-F(z'_k)\big).\]
  By (1.2), \(F\) is \(3\delta^{-2}\)-Lipschitz on each \(E_a\). Since \(|z_k-z'_k|\le r_{\max}^k|z-z'|\), the sum is at
  most \(c_F|z-z'|\), with \(c_F=3\delta^{-2}r_{\max}/(1-r_{\max})\).
* **Lusin and ergodicity.** By Lusin's theorem, \(h\) is uniformly continuous on a compact \(Q\subset E\) with
  \(\mu(Q)>\frac12\). Let \(\beta=(r_j)^{\otimes\mathbb N}\). The map \(\Theta(a,z)=(\sigma a,S_{a_1}z)\) preserves
  \(\beta\otimes\mu\), because \(\sum_jr_j(S_j)_*\mu=\mu\). It is the inverse of the two-sided Bernoulli shift (past
  \(a\), future = coding of \(z\)), hence ergodic, and \(\Theta^k(a,z)=(\sigma^ka,z_k)\).
* Let \(\Omega_a\) be the set of \(z\) such that (6.2) holds at every \(z_k\) and \((z_k)\) visits \(Q\) with frequency
  \(\mu(Q)>\frac12\). By Birkhoff's theorem, \(\Theta\)-invariance of null sets and Fubini, \(\mu(\Omega_a)=1\) for
  \(\beta\)-a.e. \(a\). Fix such an \(a\).
* For \(z,z'\in\Omega_a\) there are infinitely many common \(n\) with \(z_n,z'_n\in Q\). Along them
  \(h(z_n)-h(z'_n)\to0\), since \(|z_n-z'_n|\to0\). So \(|h(z)-h(z')|\le c_F|z-z'|\) on the dense set \(\Omega_a\).
* Let \(\tilde h\) be the Lipschitz extension. Both sides of \(\tilde h=F+U\tilde h\) are continuous on \(E\), because
  the first-level cells are clopen. They agree a.e. (\(\mu(\sigma^{-1}N)=\sum_jr_j\mu(N)\)), hence everywhere.

*Step 3: spiral cone fields.* Let \(J\) be a word with \(L_J\) a rotation, \(L_Jz=\omega_Jz\). Write
\(S_J(z)=v_J+a_J(z-v_J)\) with \(a_J=r_J\omega_J\); then \(\epsilon_J\) is multiplication by \(\chi_J:=\omega_J^{-3}\).
* Iterating (6.2) \(|J|\) times on \(E_J\) gives \(\tilde h(x)=F_J(x)+\chi_J\tilde h(S_J^{-1}x)\), with \(F_J\) as in §3
  (Proposition 6.1's formula). At \(v_J\): \(\tilde h(v_J)=\Phi(J)+\chi_J\tilde h(v_J)\).
* By induction, \(\tilde h(S_J^mz)-\tilde h(v_J)=\sum_{l=1}^m\chi_J^{m-l}[F_J(S_J^lz)-\Phi(J)]+\chi_J^m(\tilde h(z)-\tilde h(v_J))\).
* Multiply by \(\chi_J^{-m}\) and let \(m\to\infty\); continuity of \(\tilde h\) at \(v_J\) and \(|\chi_J|=1\) give, for
  \(z\in E\),
\[G_J(z):=\sum_{l\ge1}\chi_J^{-l}\big[F_J(S_J^lz)-\Phi(J)\big]=\tilde h(v_J)-\tilde h(z).\tag{6.3}\]
  The series converges absolutely, with terms \(\le3\delta_J^{-2}r_J^l\operatorname{diam}E\). For \(J\in W_0\) this is
  the \(G_J\) of §3.
* Define \(\nu_J:=\sum_{m\in\mathbb Z}r_J^m(S_J^m)_*\mu_0\) exactly as in §3. Lemma 3.4 holds verbatim, with (c) read as
  \(\sum_{l\le M}\chi_J^{-l}F_J(S_J^lz)=\int_{S_J^{-M}(E)\setminus E}K(z-y)\,d\nu_J\), so that \(\tilde G_J=G_J\) on \(E\).
* The reason is \(K(S_J^{-l}a-S_J^{-l}b)=r_J^l\omega_J^{3l}K(a-b)=r_J^l\chi_J^{-l}K(a-b)\). The phase picked up on the
  \(l\)-th spiralling shell is exactly \(\chi_J^{-l}\), so (c) holds with the same *positive* measure \(\nu_J\), with no
  phases. The annulus and distance estimates of Lemma 3.4 use only \(|S_J^mz-v_J|=r_J^m|z-v_J|\).

*Step 4: conclusion.* Take \(J=j^2\) and \(J'=k^2\) with \(j\ne k\). Then \(L_J\) and \(L_{J'}\) are rotations, and
\(v_J=x_j\ne x_k=v_{J'}\).
* By (6.3), \(G_J-G_{J'}\equiv\tilde h(v_J)-\tilde h(v_{J'})\) on \(E\). This replaces Lemma 3.3.
* Steps 3–4 of §3 apply verbatim: Lemma 3.5 holds for any IFS, and Lemmas 3.6–3.7 do not involve the maps. They give
  \(\nu:=\nu_J=\nu_{J'}\).
* Remark 3.9 for rotating words: \(S_JS_{J'}S_J^{-1}S_{J'}^{-1}\) is the translation by
  \(\tau=(1-a_J)(1-a_{J'})(v_J-v_{J'})\ne0\), by the same computation. It preserves \(\nu\), and so does its conjugate by
  \(S_J^n\), the translation by \(a_J^n\tau\) (\(n\in\mathbb Z\)).
* The closed subgroup \(\Gamma\subset\mathbb C\) generated by these vectors contains non-zero elements tending to 0, so
  its identity component \(V\) is a non-zero subspace, and \(a_JV=V\) because \(a_J\Gamma=\Gamma\).
* If \(\omega_J\ne\pm1\), then \(V=\mathbb C\). So \(\nu\) is translation invariant, \(\nu=c\,\mathcal L^2\), and \(c=0\)
  because \(\nu\) is carried by the Lebesgue-null set \(C_J\); but \(\nu\ne0\).
* If \(\omega_J=\pm1\), then \(V=\mathbb R\tau\), and part 3 of Remark 3.9 applies (\(\mathcal H^1(E\cap\ell)=0\) for
  every line, §4 Step 3; that argument uses no assumption on \(G\)).

This is a contradiction. ∎

*Remarks.*
* Step 2 is the measurable Livšic argument for expanding maps, carried out for an isometric twist. Lemmas 3.1–3.3 are
  its explicit form for finite \(G\). Theorem B adds a concrete witness: a word \(w\in W_0\) with \(\Phi(w)\ne0\).
* Combined with A's Theorem 5.1(d) (stated there for all SSC similarity IFS; the direction used, \(J_0=0\Rightarrow\)
  bounded, is unaudited), Theorem B∞ gives \(J_0^K>0\) on every such set.
* Remark 4.2 carries over: the same proof gives Theorem B∞ for \(K_n=\bar z^n/z^{n+1}\) [proved, same proof]. The twist
  becomes \(\omega^{-(2n+1)}\), and Step 4 uses \(\partial_{\bar z}^{n+1}K_n=(-1)^n\pi\partial_z^n\delta_0\).

**Proposition 6.3 (rotation averaging) [proved, cited Mattila–Melnikov–Verdera 1996].** Let \(\mathcal S\) be SSC
with \(\sum r_j=1\), \(E\) not in a line, and \(G\) infinite. Let \(k=aK+bC+c\bar K+d\bar C\) with
\(a,b,c,d\in\mathbb C\). If \(T_k\) is bounded on \(L^2(\mu)\), then \(T_{bC}\), \(T_{d\bar C}\), \(T_{aK}\) and
\(T_{c\bar K}\) are bounded. Hence \(b=d=0\), and if \((a,c)\ne0\) then \(T_K\) is bounded, which is impossible by
Theorem B∞. So \(T_k\) is unbounded unless \(k=0\).

*Proof.* Let \(A:=\sup_\varepsilon\|T_{k,\varepsilon}\|\).
1. *Transport.* For a word \(w\), \(f\in L^2(\mu)\) and \(g=f\circ S_w^{-1}\) on \(E_w\), the relations
   \(\mu|_{E_w}=r_w(S_w)_*\mu\) and \(k(r_wL_wu)=r_w^{-1}k(L_wu)\) give
   \(T_{k,\varepsilon}(g1_{E_w})(S_wx)=T_{k\circ L_w,\varepsilon/r_w}f(x)\) for \(x\in E\). Also
   \(\|g1_{E_w}\|^2=r_w\|f\|^2\). Hence \(\|T_{k\circ L_w,\varepsilon'}\|\le A\) for all words \(w\) and all
   \(\varepsilon'>0\).
2. *Closure.* For fixed \(\varepsilon\), \(L\mapsto T_{k\circ L,\varepsilon}\) is norm-continuous. By Schur's test,
   since \(|k(Lu)-k(L'u)|\le c_k\|L-L'\||u|^{-1}\) and \(\sup_x\int_{|x-y|>\varepsilon}|x-y|^{-1}d\mu(y)<\infty\). The
   closure of \(\{L_w\}\) is a closed subsemigroup of the compact group \(O(2)\), hence a group, and it is infinite. So it
   contains \(SO(2)\), and \(\|T_{k\circ R_\theta,\varepsilon}\|\le A\) for all \(\theta\) and \(\varepsilon\), where
   \(R_\theta z=e^{i\theta}z\).
3. *Averaging.* \(k\circ R_\theta=ae^{-3i\theta}K+be^{-i\theta}C+ce^{3i\theta}\bar K+de^{i\theta}\bar C\). Integrating
   \(T_{k\circ R_\theta,\varepsilon}\) against \(e^{i\theta}d\theta/2\pi\) gives \(T_{bC,\varepsilon}\), with norm at
   most \(A\). Likewise \(e^{-i\theta}\), \(e^{3i\theta}\) and \(e^{-3i\theta}\) isolate \(d\bar C\), \(aK\) and
   \(c\bar K\).
4. *Cauchy part.* If \(b\ne0\), the Cauchy transform is bounded on the AD-regular \(\mu\). Then \(E\) is uniformly
   rectifiable (Mattila–Melnikov–Verdera, Ann. of Math. 1996), so it lies in a rectifiable curve.
5. This contradicts pure unrectifiability. A rectifiable curve is covered, up to an \(\mathcal H^1\)-null set, by
   countably many embedded \(C^1\) arcs. So suppose \(\mathcal H^1(E\cap\Gamma)>0\) for such an arc \(\Gamma\), and take
   a cell-density point \(x\) of \(E\cap\Gamma\) (martingale convergence).
   * Then \(\mu(E\cap S_{x|n}^{-1}\Gamma)=\mu(E_{x|n}\cap\Gamma)/r_{x|n}\to1\).
   * The curves \(S_{x|n}^{-1}\Gamma\) converge on compact sets to a line \(\ell_\infty\) (along a subsequence).
   * Upper semicontinuity of \(\mu\) on closed sets gives \(\mu(E\cap\ell_\infty)=1\), so \(E\subset\ell_\infty\).
   * \(\bar C\) is handled the same way, and \(T_{\bar K}f=\overline{T_K\bar f}\). ∎

**Corollary 6.4 [proved, cited CM + Mattila–Melnikov–Verdera].** Let \(\mathcal S\) be any SSC IFS of similarities with \(\sum r_j=1\) and non-collinear
attractor, with any linear group. Then every non-zero \(k\in\operatorname{span}_{\mathbb C}\{K,\bar K,C,\bar C\}\) is
unbounded on \(L^2(\mu')\). This includes every real kernel \(\Re(aK+bC)\ne0\), and so every CMT kernel \(k_t\).

*Proof.* If \(G\) is infinite, use Proposition 6.3. If \(G\) is finite and \(T_k\) is bounded, then so are
\(T_{\Re k}=\frac12(T_k+T_{\bar k})\) and \(T_{\Im k}\), with \(T_{\bar k}f=\overline{T_k\bar f}\). Both \(\Re k\) and
\(\Im k\) have the form \(\Re(\alpha K+\beta C)\), so both vanish by Corollary B′. ∎

**What is not covered (self-similar case).**
1. **OSC with touching cells** (similarity dimension 1, cells meeting at points). CM's theorem, Proposition 6.1 and the
   positive separation \(\delta_J\) are unavailable.
2. **Non-self-similar** constructions: Moran sets with varying patterns, random sets, JN-type constructions with bounded
   scale gaps. This is the actual problem. The proof shows where self-similarity enters: exact repetition of the
   geometry at all scales turns the bounded-field condition into an exact identity between two infinite cones.

## 7. Numerics (Aim 2)

**Method.**
* Energy per scale \(J^{(L)}=3(Q_L-Q_{L-1})\) as in A (`code_A/ss_energy.py`), reimplemented in `code_B/ssc_tools.py`
  with reflections. It uses only \(\mu|_{E_w}=r_w(S_w)_*\mu\) and \(p_K(S\cdot)=r^{-2}p_K\), and the latter holds for all
  similarities: \(p_K=-\frac{c^2}2(1+8\cos A\cos B\cos C)\) depends only on the triangle up to similarity, mirror images
  included. So the method is valid for twisted and reflected IFS.
* Richardson extrapolation with factor equal to the common ratio. We report \(J_K/J_C\), where \(J_C\) is the Cauchy
  (Menger curvature) energy; it is positive for non-collinear sets.
* The scans use as base point the fixed point of \(S_1\), as A does.

### 7.1 Four-corner set: vertex tests versus real kernels [numerical, rigorous discretisation bounds]

Script `fourcorner_kt.py` (output `.txt`). Corners \(\pm1\pm i\), ratio 1/4, level 8, base point 0, so the
discretisation keeps the \(D_4\) symmetry. Error bounds come from (1.2).
* \(\Phi_K(1)=-0.0026042(1+i)\) and \(\Phi_C(1)=0.2313367(1-i)\), with error \(\le6.6\cdot10^{-6}\); the other corners
  follow by symmetry.
* For \(k=\Re(aK+bC)\), the four vertex tests are 4 real linear conditions on \((a,b)\in\mathbb C^2\cong\mathbb R^4\).
  Their rank is 2: the singular values are \(0.463,0.463\) and twice \(<10^{-16}\), and the rank deficiency is exact by
  symmetry. So a **2-dimensional space of real kernels passes all four vertex tests**.
* Restricted to that space, the twelve length-2 tests have singular values \(1.83\cdot10^{-2}\) (twice). Every unit
  \((a,b)\) in the space therefore has a length-2 word with \(|\Phi_k|\ge5.3\cdot10^{-3}\), against an error
  \(\le4.6\cdot10^{-5}\). Each such kernel is certified unbounded by Step 1 of §4.
* Example: \(k_{t_*}\), \(t_*=-0.747186\). The vertex-1 integral vanishes at \(t_*\), and the symmetries \(z\mapsto-z\)
  and \(z\mapsto-\bar z\) make all four vanish. Word 14 has \(\Phi=2.287\cdot10^{-3}\) (bound \(4.5\cdot10^{-6}\)). The
  uncertainty of \(t_*\) (\(\lesssim10^{-5}\)) moves this by \(<10^{-5}\).

**(b) A rotation-free set on which every first-level test for \(K\) itself vanishes [numerical, rigorous bounds].**
Script `h7_all_vertex_tests.py` (output `.txt`), level 6, base point 0.
* The family H7\((r_0)\) has six maps \(z\mapsto r_1z+(1-r_1)\zeta^k\) (\(\zeta=e^{i\pi/3}\)) and a centre map
  \(z\mapsto r_0z\), with \(6r_1+r_0=1\). SSC holds for \(0<r_1<1/6\), since \(E\subset\bar{\mathbb D}\) and
  \(2r_1,\ r_0+r_1<1-r_1\).
* The centre integral \(\Phi(6)\) vanishes for every \(r_0\): with \(\zeta E=E\) and \(K(\zeta y)=-K(y)\),
  \(\int K(-y)\,d\mu=-\int K(-y)\,d\mu\).
* The vertex integrals are real (reflection symmetry) and satisfy \(\Phi(k)=\zeta^{-3k}\Phi(0)=(-1)^k\Phi(0)\).
* \(\Phi(0)\) increases through 0 (slope \(\approx1.0\)) at \(r_0^*=0.176417\pm5\cdot10^{-6}\) (\(r_1^*=0.137264\)). At
  \(r_0^*\) all seven first-level CM tests vanish.
* Nevertheless \(\Phi(02)=-0.10223\) (bound \(1.4\cdot10^{-5}\)) and \(\Phi(06)=-0.05240\) (bound
  \(1.5\cdot10^{-5}\)); both are stable under the \(r_0\)-uncertainty.
* Theorem B predicts exactly this. The hull angles here are \(2\pi/3>\pi/3\), so Proposition 5.1 says nothing. The
  energy ratio at \(r_0^*\) is \(J_K/J_C\approx0.006\) (levels 4–5: 0.0048, 0.0059, not yet converged).

Sector and vertex tests are therefore not sufficient in general, even for \(K\); the rigidity argument of §3–§4 is
needed.

### 7.2 The skew-shift lemma

**Lemma 7.1 [proved].** Let \(n\ge2\), \(\zeta=e^{2\pi i/n}\) and \(V=\{v_0\zeta^k\}_{k\in\mathbb Z/n}\), optionally with
the centre \(0\) added. Let \(0<|a|<1\) and consider the homogeneous IFS \(S_v(z)=az+(1-a)v\), \(v\in V\), in which all
maps have the same linear part. Let \(E(a)\) be its attractor and \(\mu_a\) its natural measure (uniform Bernoulli).
Then \(E(a\zeta)=c\,E(a)\) and \(\mu_{a\zeta}=(z\mapsto cz)_*\mu_a\), where \(c=(1-a\zeta)/(1-a)\).

*Proof.* \(\pi_a(w)=\sum_{j\ge1}a^{j-1}(1-a)v_{w_j}\) and \(\zeta^{j-1}v_k=v_{k+j-1}\). Hence
\(\pi_{a\zeta}(w)=c\,\pi_a(Tw)\), where \((Tw)_j=w_j+j-1\pmod n\) and the centre letter is fixed. \(T\) is a bijection
that acts in each coordinate by a permutation of the alphabet, so it preserves the uniform Bernoulli measure. ∎

*Check.* `skew_shift_check.txt` covers layouts with 6, 7, 3 and 4 maps; the level-\(L\) points agree up to
\(8\cdot10^{-16}\). Also \(J_C(\mathrm{H6},\pi/3)/J_C(\mathrm{H6},0)=0.80646\), against \(|c|^{-2}=25/31=0.80645\).

*Consequences.*
* (a) In such families \(J_K/J_C\) is \((2\pi/n)\)-periodic in \(\alpha=\arg a\). It is even in \(\alpha\) when \(V\) is
  symmetric under a reflection.
* (b) The hexagonal layouts twisted by \(\pi/3,\pi,5\pi/3\) (\(n=6\)), and the four-corner layout twisted by \(\pi\)
  (\(n=4\)), are similar copies of rotation-free sets. Being "twisted" is a property of the IFS presentation, not of the
  set. For the triangle (\(n=3\)), \(\pi/3\equiv\pi\equiv-\pi/3\) is a twist that this lemma does not remove.
* (c) For H7\((\alpha,\beta)\), with the centre map rotated by \(\beta\), the attractor is unchanged under
  \(\beta\mapsto\beta+\pi/3\) (the attractor is invariant under rotation by \(\zeta\)). The shift
  \((\alpha,\beta)\mapsto(\alpha+\pi/3,\beta+\pi/3)\) gives a similar copy.

### 7.3 Results [numerical]

Scripts `twisted_scan.py` (one parameter), `twisted_scan2.py` (H7\((\alpha,\beta)\)) and `sq4_small_angle.py`. Angles
are \(\alpha\in(\pi/12)\mathbb Z\), plus the irrational angles \(1\) rad, \(\sqrt2\) rad and \((3-\sqrt5)\pi\). Each row
gives the minimum of the extrapolated \(J_K/J_C\) over the sampled angles, the value at the odd multiples of \(\pi/3\),
and the values at the three irrational angles.

| family (maps, ratio, levels) | min over sampled \(\alpha\) | \(\alpha\in\{\pi/3,\pi,5\pi/3\}\) | \(\alpha=1,\ \sqrt2,\ (3-\sqrt5)\pi\) |
|---|---|---|---|
| H6 hexagon (6, 1/6, \(L\le5\)) | 0.2721 (\(\alpha\equiv\pi/6\) mod \(\pi/3\)) | 0.2923 (\(=\alpha=0\)) | 0.2919, 0.2761, 0.2794 |
| H7 hexagon + centre (7, 1/7, \(L\le5\)) | **0.01467** (\(\alpha\equiv\pi/6\) mod \(\pi/3\)) | 0.01936 (\(=\alpha=0\)) | 0.01927, 0.01562, 0.01639 |
| H7\((\alpha,\beta)\) (\(L\le4\); minimiser rechecked at \(L=5\)) | 0.01467 (\(\alpha\equiv\beta\equiv\pi/6\)) | — | 0.01491 \((\pi/6,\sqrt2)\), 0.01852 \((1,(3-\sqrt5)\pi)\) |
| T3 triangle (3, 1/3, \(L\le8\)) | 0.0509 (\(\alpha=(3-\sqrt5)\pi\)); 0.0518 on the grid | 0.0795 | 0.0792, 0.0640, 0.0509 |
| H6alt, \(\pm\alpha\) alternating (6, 1/6, \(L\le5\)) | 0.2619 (\(\alpha=\pi/2\)) | 0.3056 (\(\pi/3\)), 0.2923 (\(\pi\)) | 0.3066, 0.2690, 0.2911 |
| H6refl, \(z\mapsto e^{i\alpha}\bar z\) about each vertex (6, 1/6, \(L\le5\)) | 0.2781 | 0.2969 | 0.2966, 0.2846, 0.2781 |
| Sq4 four corners rotated by \(\alpha\) (4, 1/4, \(L\le7\)) | 0.00316 (\(\alpha\equiv0\) mod \(\pi/2\)) | 0.1739 (\(\pi/3\)); 0.00316 (\(\pi\), the four-corner set) | 0.1831, 0.0416, 0.2006 |
| Sq4 at small irrational \(\alpha\) (\(L\le7\)) | 0.00353 (\(0.01\sqrt2\)); 0.0121 (\(0.05\sqrt2\)); 0.0487 (\(0.1\sqrt3\)) | — | — |

Reliability of the numbers:
* Extrapolation changes the ratios by at most 0.1% (H6 families), 0.6% (T3), 1.2% (H7) and 5.4% (Sq4).
* The last two levels of \(J_K\) differ by at most 0.8%, 1.3%, 7.2% and 17.7% respectively.
* The small Sq4 ratios near 0.003 are therefore uncertain at the 10% level (A's level-7 value 0.00299, our extrapolated
  0.00316). The H7 values are good to about 2%, the others to better than 1%.

*Summary of the table.*
* Minimum over the hexagonal and triangular twisted families: **0.0147**, for 7 maps of ratio 1/7 with all rotations
  \(\equiv\pi/6\) mod \(\pi/3\). The group there is \(\mathbb Z_{12}\), so Theorem B applies.
* For rotations by odd multiples of \(\pi/3\) in these families: 0.0194. That is H7, a similar copy of the rotation-free
  H7. The minimum among layouts not reducible by Lemma 7.1 is 0.0795 (the triangle).
* In the four-corner layout, rotation by \(\pi\) gives 0.0032, but that set is the four-corner set itself
  (Lemma 7.1, \(n=4\)).
* Rotations lowered the ratio below the rotation-free value of the same layout in every hexagonal and triangular family,
  by up to 25%: H7 \(0.0194\to0.0147\), T3 \(0.0594\to0.0509\), H6 \(0.292\to0.272\), H6alt \(0.292\to0.262\). They did
  not lower it in the four-corner family. This **corrects** A's remark (Remark 5.3) that "adding rotations always
  increased \(J_K/J_C\)": that holds for the rotations A tried, not in general.
* At irrational angles in the infinite-group families (H6, H7, H7\((\alpha,\beta)\), T3, H6alt, Sq4) the smallest
  value is 0.0035, continuously approaching the four-corner value 0.0032. These families are covered by Theorem B∞;
  the numbers give the size of \(J_0^K\), not its sign. H6refl has linear group \(\{\mathrm{id},L\}\),
  \(Lz=e^{i\alpha}\bar z\), of order 2 for every \(\alpha\), so Theorem B covers that whole family.

### 7.4 Can a symmetry force exact vanishing?

No.
* **Every SSC similarity IFS [proved, cited A Thm 5.1(d), unaudited].** Theorem B∞ (§6) gives unboundedness for every
  linear group, irrational angles included. A's Theorem 5.1(d) then gives \(J_0^K>0\).
* **Symmetries.** The symmetries in these families are rotation by \(2\pi/n\), conjugation, Lemma 7.1 and the
  \(\beta\)-periodicity. They only identify parameter values and leave the ratio unchanged.
* **Continuity in the angle [sketch].** In any family \(\alpha\mapsto\mathcal S_\alpha\) of SSC IFS with uniform
  separation, \(J_0^K\) depends continuously on \(\alpha\):
  * replace the cutoff in \(J_\delta\) by a continuous one; the integrand on symbolic triples is then continuous in
    \((\alpha,\xi,\eta,\zeta)\);
  * A's Theorem 5.1(a) bounds \(|J_\delta-J_0|\) uniformly in \(\alpha\).

  Before Theorem B∞ this showed only that the set of angles with \(T_K\) bounded is a closed nowhere dense set of
  irrational angles. Theorem B∞ shows the set is empty, as the numerics suggested: the ratio is \(\ge0.0035\)
  wherever sampled and varies smoothly. Continuity (still only [sketch]) together with \(J_0>0\) would give a
  positive minimum of \(J_0^K/J_0^C\) over each compact family. The numerics estimate that minimum but do not certify
  it.

## 8. Literature check (what is known, what is new)

Searches used OpenAlex (`cites:` lists, title/abstract search) and the arXiv API. Sources were read in
`/tmp` only; nothing was copied into the repository.

* **CM** (Chousionis–Mattila, J. Reine Angew. Math. 691 (2014) 29–60, arXiv:1012.2281).
  * Theorem 2.3 (p. 6): the fixed-point criterion in metric groups with dilations. It is rotation-free
    (\(S_i=\tau_{q_i}\circ\delta_{r_i}\)), needs a separated set, and assumes \(\Omega\) real and continuous.
  * Remark 2.5: \(z^3/|z|^4\) is unbounded on Sierpiński-type gaskets.
  * OpenAlex lists 19 citing works. Judging by title and abstract, all but one concern Heisenberg or Carnot groups; the
    exception is Dong–Lau–Wu, Trans. AMS 2016, on univalence of Cauchy transforms of self-similar measures. None
    concerns \(L^2\)-boundedness of a fixed planar kernel on a class of self-similar sets.
* **CU** (Chousionis–Urbański, *Homogeneous kernels and self similar sets*, Indiana Univ. Math. J. 64 (2015),
  arXiv:1309.6242; numbering below is the arXiv version's).
  * Theorems 3.3, 3.5, 3.6: \(k=\Omega(x)/|x|^s\) with \(\Omega\) real, real-analytic, homogeneous of degree 0, on
    rotation-free separated (Thm 3.6: strongly separated) self-similar sets. Symbolic principal values diverge a.e., and
    the maximal operator is unbounded on \(L^\infty\), tested on a cone indicator \(g\).
  * The proof shows that the block field \(f=\int_{C\setminus C_1}k(\cdot-y)\,d\mu\) is not identically zero (Łojasiewicz
    plus Mattila's rigidity theorem), then uses Birkhoff's ergodic theorem.
  * Theorem 4.1: CM's criterion under the OSC, with \(T^*1=\infty\) a.e.; still rotation-free.
  * Proposition 5.1 and Corollary 5.2: for a fixed set, the kernels satisfying the criterion are open and dense.
  * These results apply to \(\Re K\) and \(\Im K\) (real-analytic), but **none gives \(L^2\)-unboundedness for a given
    kernel**. \(L^\infty\)-unboundedness of \(T^*\) also holds for the Hilbert transform on a segment
    (\(T^*1_{[0,1/2]}\) has a logarithmic singularity at \(1/2\)), so it is no obstruction to \(L^2\)-boundedness. We know
    no theorem "\(L^2\)-bounded ⇒ principal values exist a.e." for odd kernels on AD-regular measures, so CU's
    principal-value result does not imply Theorem B.
  * "\(f\not\equiv0\)" is much weaker than what is needed: by Lemmas 3.1–3.3 and A's Theorem 5.2, \(L^2\)-boundedness
    is equivalent to \(f\) (our \(F\)) being a coboundary.
  * OpenAlex lists 3 citing works: Dong–Lau–Wu 2016, a 2014 Carnot-group removability paper, and a 2021 survey on
    rectifiability.
* **Chousionis**, Publ. Mat. 53 (2009): Sierpiński gaskets of dimension \(<1\) carrying \(L^2\)-bounded kernels whose
  principal values diverge. Different dimension.
* **Chousionis's thesis** (Helsinki 2008, *Boundedness and convergence of singular integrals on fractal type sets*,
  hdl 10138/21228). Only the abstract was read. It collects three papers: the gasket paper above; directed porosity of
  conformal IFS limit sets and weak convergence of truncations (Ann. Acad. Sci. Fenn. 2009); and boundedness for
  measures separated by Lipschitz graphs (Bull. LMS 2009). None of them concerns unboundedness of a fixed kernel on
  1-dimensional self-similar sets.
* **Chousionis–Mattila**, book chapter *Singular integrals on self-similar subsets of metric groups* (Birkhäuser
  2013). Judging by the abstract, a survey of the self-similar results in Euclidean and Heisenberg groups.
* **Rectifiability results for the kernel family** (NOTE.md §2): Chousionis–Mateu–Prat–Tolsa (Adv. Math. 2012),
  Chunaev (JGA 2017), Chunaev–Mateu–Tolsa (J. Anal. Math. 2019; Math. Z. 2020). These are curvature and permutation
  methods for general measures and leave the window \(t\in[-\sqrt2,-t_0]\) open. Huovinen (PAMS 2001) gives the
  AD-regular example for \(t=-1\); by Corollary 6.4 it is not an SSC self-similar set.
* **Other related work.** Jaye–Nazarov (IMRN 2018) is the source of the problem; their measure is not AD-regular.
  Jaye–Vempati (PAMS 2024) treat even kernels on \((d-2)\)-dimensional sets, a different setting.
* **New here, as far as these searches show.**
  * Theorem B and Corollary B′: \(L^2\)-unboundedness of every kernel \(\Re(aK+bC)\) on *every* SSC self-similar
    1-set with finite linear group.
  * Theorem B∞, Proposition 6.3 and Corollary 6.4: the same for every SSC similarity IFS, any linear group, and every
    non-zero kernel in \(\operatorname{span}_{\mathbb C}\{K,\bar K,C,\bar C\}\).
  * The ingredients: a twisted Livšic step, spiral cones, and rotation averaging. The averaging trick reduces any
    kernel in the span to its Fourier modes, and may be folklore; we found no statement of it.
  * The method: cone measures, bianalytic continuation, \(\partial_{\bar z}^2K=-\pi\partial_z\delta_0\), and the
    commutator argument of Remark 3.9.
  * The twisted and complex extension of the criterion (Lemma 2.1, routine), Proposition 6.1 and Corollary 6.2.
  * The extension to \(\bar z^n/z^{n+1}\) (Remark 4.2).
  * The skew-shift Lemma 7.1, and two examples where all first-level tests fail: the four-corner set for a real kernel,
    and a hexagon-plus-centre set for \(K\) itself.

  The searches are not exhaustive. Citation lists in OpenAlex are incomplete, and only titles and abstracts of citing
  works were read.

## 9. Claims ledger

| # | claim | label | where |
|---|---|---|---|
| 1 | CM′: \(w\in W_0\), \(\Phi(w)\ne0\) ⇒ \(\|T^*_K1\|_{L^2}=\infty\), any SSC similarity IFS | [proved, cited CM Thm 2.3 + Cotlar] | Lemma 2.1 |
| 2 | Finite \(G\) ⇒ an exposed point of \(\operatorname{conv}E\) is fixed by a word | [proved] | Lemma 3.0 |
| 3 | Block decomposition; cone fields \(G_J,G_{J'}\) differ by a constant on \(E\) if all \(\Phi(w)=0\), \(w\in W_0\) | [proved] | Lemmas 3.1–3.3 |
| 4 | Cone measure \(\nu_J\); bianalytic extension \(\tilde G_J\in L^1_{\rm loc}\) | [proved] | Lemma 3.4 |
| 5 | Real-analytic \(f\) vanishing on a non-collinear self-similar set vanishes near it | [proved] | Lemma 3.5 |
| 6 | Complement of a countable union of compact totally disconnected sets is connected | [proved, cited Hurewicz–Wallman] | Lemma 3.6 |
| 7 | \(\partial_{\bar z}^2K=-\pi\partial_z\delta_0\) | [proved] | Lemma 3.7 |
| 8 | \(\nu_J\ne\nu_{J'}\) (exposed-point version; commutator version for any two centres) | [proved] | Lemma 3.8, Remark 3.9 |
| 9 | **Theorem B**: SSC, \(\sum r_j=1\), non-collinear, finite linear group ⇒ \(T_K\) unbounded on every AD-regular \(\mu'\) with support \(E\) | [proved, cited CM + Cotlar], unaudited | §0, §3 |
| 10 | **Corollary B′**: same class, every \(\Re(aK+bC)\ne0\) unbounded (includes all \(k_t\)) | [proved, cited CM]; finite-group capture step new, unaudited | §4 |
| 11 | Huovinen's \(k_{-1}\) example is not an SSC finite-group self-similar set | [proved] (from 10) | §0 |
| 12a | Theorem B and Corollary B′ for \(K_n=\bar z^n/z^{n+1}\), every \(n\ge1\) (and \(\Re(aK_n)\)) | [proved, same proof], unaudited | Remark 4.2 |
| 12b | Several frequencies \(\Re\sum a_nK_n\): elliptic case closes, non-elliptic case open for \(N\ge2\) | [sketch] | Remark 4.2 |
| 13 | Sector criterion: hull angle \(\le\pi/3\) at a fixed vertex ⇒ \(\Phi\ne0\) | [proved, cited CM] | Prop. 5.1 |
| 14 | Any SSC IFS: \(T_K\) bounded ⟺ twisted cylinder sums uniformly bounded (twist convention checked to \(3\cdot10^{-13}\)) | [proved, cited CM + Cotlar; ⇐ cited A Thm 5.2] | Prop. 6.1 |
| 15 | Bounded ⇒ \(|\Phi(w)|\le(B/\sqrt3)|1-\omega_w^{-3}|\) | [proved] | Cor. 6.2 |
| 16 | Infinite group: \(|\Phi(w)|/|1-\omega_w^{-3}|\) unbounded along near-trivial twists | [conjecture]; no longer needed | — |
| 16a | Bounded \(T_K\) ⇒ bounded measurable solution of \(h=F+\epsilon_{x_1}(h\circ\sigma)\) (Cesàro, weak-*) | [proved] | Thm B∞ Step 1 |
| 16b | Twisted Livšic regularity: that solution is a.e. equal to a Lipschitz solution | [proved] | Thm B∞ Step 2 |
| 16c | Spiral cones: \(G_J=\tilde h(v_J)-\tilde h\) on \(E\) for every \(J\) with \(L_J\) a rotation; \(\nu_J\) positive; Lemma 3.4 verbatim | [proved] | Thm B∞ Step 3 |
| 16d | Commutator argument for spiral words (translations \(a_J^n\tau\) generate a line or the plane) | [proved] | Thm B∞ Step 4 |
| 16e | **Theorem B∞**: SSC, \(\sum r_j=1\), non-collinear, *any* linear group ⇒ \(T_K\) unbounded (also \(K_n\)) | [proved, cited CM + Cotlar via Prop. 6.1], unaudited | §6 |
| 16f | Rotation averaging: infinite \(G\), \(T_k\) bounded ⇒ each Fourier mode bounded; \(C\)-modes excluded | [proved, cited Mattila–Melnikov–Verdera] | Prop. 6.3 |
| 16g | **Corollary 6.4**: every SSC non-collinear self-similar 1-set, every non-zero \(k\in\operatorname{span}\{K,\bar K,C,\bar C\}\) unbounded | [proved, cited CM + MMV via 10, 16e, 16f], unaudited | §6 |
| 17 | Four-corner set: a 2-dimensional space of real kernels passes all vertex tests; length-2 words certify all of them | [numerical, rigorous error bounds] | §7.1 |
| 17b | Rotation-free hexagon + centre, \(r_0^*=0.176417\): all 7 first-level CM tests for \(K\) vanish, \(|\Phi_K(02)|=0.102\) | [numerical, rigorous error bounds] | §7.1(b) |
| 18 | Skew-shift lemma: \(E(a\zeta)=cE(a)\) | [proved], checked to \(10^{-15}\) | Lemma 7.1 |
| 19 | Hexagonal/triangular twisted families: min \(J_K/J_C=0.0147\) (H7, \(\pi/6\)); odd multiples of \(\pi/3\): 0.0194 (0.0032 for the four-corner layout rotated by \(\pi\), which is the four-corner set); irrational angles \(\ge0.0035\); no zero | [numerical] | §7.3 |
| 20 | Every SSC similarity IFS (all scanned families included): \(J_0^K>0\), so no symmetry forces vanishing | [proved, cited 16e + A Thm 5.1(d), unaudited] | §7.4 |
| 21 | \(J_0\) continuous in the angle | [sketch] | §7.4 |
| 22 | \(T_K\) unbounded on every SSC self-similar 1-set (conjecture in version 2) | [proved] = 16e | §6 |
| 23 | Novelty relative to CM and CU (criterion vs verification; \(L^\infty\) and p.v. vs \(L^2\)) | literature check, not exhaustive | §8 |
| 24 | OSC self-similar sets with touching cells | open | §6 |
| 25 | The open problem (non-self-similar AD-regular sets) | not addressed | §6 |
