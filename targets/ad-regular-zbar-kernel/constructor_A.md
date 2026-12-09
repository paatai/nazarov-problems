# N053 (P094-Q1) — Constructor A, first pass

Question. Is there a 1-dimensional AD-regular measure \(\mu\) on \(\mathbb C\) with purely unrectifiable support such that
the singular integral operator with kernel \(K(z)=\bar z/z^2\) is bounded on \(L^2(\mu)\)? (Source, quote and known results:
`NOTE.md`.)

Labels: **[proved]** = complete argument written here (pending audit); **[proved, cited]** = complete modulo the cited
theorem; **[sketch]** = argument with gaps named; **[conjecture]**; **[numerical]** = floating-point evidence only;
**[failed]** = route tried and abandoned, with the reason. Scripts and outputs are in `code_A/` (each `.py` writes the
`.txt` of the same name).

## 0. Outcome in one paragraph

The question is not settled. What this pass establishes:
1. An exact formula for the complex permutation \(p_K\) (§2). It is negative on every non-obtuse triangle and positive
   only on sufficiently obtuse ones.
2. A complete criterion for separated self-similar sets: \(T_K\) is bounded iff an energy per scale \(J_0\) vanishes.
   \(J_0\ge0\) always. For rotation-free IFS, vanishing of \(J_0\) is equivalent to vanishing of all Chousionis–Mattila
   fixed-point integrals (Livšic) (§5).
3. A computer-assisted proof that \(T_K\) is unbounded on the four-corner Cantor set. This set nearly balances: its
   energy ratio is \(J_K/J_C\approx0.003\) (§7).
4. A classification of reflectionless line stars: the only ones are a single line and three lines at \(60^\circ\) with
   equal weights. In addition, the triangular line lattice is reflectionless (§6).
5. A side result for the real kernels \(k_t\): uniform ellipses are reflectionless exactly for
   \(t=-3/4-q/4\in(-1,-1/2)\). This suggests the Jaye–Nazarov mechanism works on a whole interval of \(t\) (§4).

No candidate with \(J_0^K=0\) was found. Over every tested family and the optimiser, the smallest value of
\(J_K/J_C\) was \(0.0028\). The missing lemmas are in §9.

## 1. Conventions

- \(K(z)=\bar z/z^2=e^{-3i\theta}/r\), \(C(z)=1/z\). For \(\lambda=\rho\omega\) (\(\rho>0,|\omega|=1\)):
  \(K(\lambda w)=\rho^{-1}\omega^{-3}K(w)\); \(K(\bar w)=\overline{K(w)}\); \(K=\bar z^3/|z|^4=\overline{z^3/|z|^4}\);
  \(K(\zeta)=-\partial_\zeta(\bar\zeta/\zeta)\).
- \(T_\varepsilon f(x)=\int_{|x-y|>\varepsilon}K(x-y)f(y)\,d\mu(y)\). "\(T\) bounded" means
  \(\sup_\varepsilon\|T_\varepsilon\|_{L^2(\mu)\to L^2(\mu)}<\infty\).
- Vertex sum for a (complex) kernel \(k\): \(p_k(z_1,z_2,z_3)=\sum_{i}\Re\big[k(z_i-z_j)\overline{k(z_i-z_l)}\big]\), one
  term per vertex \(i\) (\(\{j,l\}\) the other two). Menger curvature \(c=1/R\). With this normalisation
  \(p_C=c^2/2\) (Melnikov).
- \(k_t(z)=(\Re z)^3/|z|^4+t\,\Re z/|z|^2=\tfrac14\Re K+(t+\tfrac34)\Re C\), since \(\cos^3\theta=\frac34\cos\theta+\frac14\cos3\theta\).

## 2. The complex symmetrization identity

**Proposition 2.1 [proved].** Let \(z_1,z_2,z_3\) be distinct points. Let \(O\) be the circumcentre, \(R\) the
circumradius, \(u_j=(z_j-O)/R\), \(H\) the orthocentre and \(A,B,C\) the angles. Then
\[
p_K(z_1,z_2,z_3)=\frac{|u_1+u_2+u_3|^2-2}{2R^2}=\frac{|OH|^2-2R^2}{2R^4}=-\frac{c^2}{2}\,(1+8\cos A\cos B\cos C),
\]
and \(p_K=0\) for collinear points.

*Proof.* \(K(\omega w)=\omega^{-3}K(w)\) for \(|\omega|=1\). So each product \(K(z_i-z_j)\overline{K(z_i-z_l)}\) is invariant
under \(z\mapsto\omega z+b\). Under \(z\mapsto\bar z\) it is conjugated. It is homogeneous of degree \(-2\). Hence we may
take \(O=0\), \(R=1\), \(z_j=u_j\) with \(\bar u_j=1/u_j\). Then the vertex sum is a rational function of
\(u_1,u_2,u_3\), and the identity \(\sum_i\Re[\dots]=(|u_1+u_2+u_3|^2-2)/2\) is a rational identity. It is verified
symbolically in `code_A/perm_symbolic.py`: residual \(0\). The same script gives Melnikov's \(p_C=1/2\). Further,
\(|\sum u_j|^2=3+2\sum\cos2A=1-8\cos A\cos B\cos C\), and \(OH=\sum(z_j-O)\) (Euler).

Collinear case: on a line, \(K(z_i-z_j)\overline{K(z_i-z_l)}=1/(s_{ij}s_{il})\) with signed distances. For positions
\(0<a<b\) the sum is \(\frac1{ab}-\frac1{a(b-a)}+\frac1{b(b-a)}=0\). A numerical check over \(10^5\) random triangles
gives maximal relative error \(1.6\cdot10^{-6}\) (`perm_identity.txt`). ∎

**Corollary 2.2 [proved].**
- (a) \(-c^2\le p_K<\frac72c^2\), with \(p_K=-c^2\) iff the triangle is equilateral. \(p_K/c^2\to\frac72\) as one angle
  tends to \(\pi\), because \(\cos A\cos B\cos C\in(-1,\frac18]\).
- (b) \(p_K\le-\frac{c^2}{2}\) on every non-obtuse triangle. \(p_K\ge\frac32c^2\) if the largest angle is at least
  \(3\pi/4\): then \(\cos B\cos C\ge\cos(B+C)\ge\frac{\sqrt2}{2}\), so \(\cos A\cos B\cos C\le-\frac12\).
- (c) \(p_K>0\) iff \(\cos A\cos B\cos C<-\frac18\).
- (d) \(p_K/p_C=|\sum u_j|^2-2\in[-2,7)\).
- (e) \(p_K\) depends only on the shape of the triangle (rigid motions and reflections).
- (f) For the rotated real kernels \(\Re(e^{i\beta}K)\), \(p_{\Re(e^{i\beta}K)}=\frac12p_K+\frac12\Re(e^{2i\beta}q_K)\),
  where \(q_K=\sum_iK(z_i-z_j)K(z_i-z_l)\). So the average over \(\beta\) is \(\frac12p_K\) (numerical check
  \(5\cdot10^{-15}\)).

*Comment.* The complex permutation is "Cauchy-like" on flat triangles (\(p_K\approx\frac72c^2=7p_C\)) and negative on
fat ones. This is the same sign pattern Chunaev–Mateu–Tolsa (CMT) face for \(k_t\), \(t\in(-2,0)\). Here it is
rotation-free and explicit. On nearly flat triangles, both \(p_K\) and \(16\,p_{k_{-3/4}}\) are positive: for height
\(10^{-3}\), \(p_K/c^2\in[3.498,3.5]\) and \(16\,p_{k_{-3/4}}/c^2\in[1.25,2.25]\) (`flat_real.txt`) [numerical]. The
difficulty is entirely in fat triangles.

## 3. Melnikov–Verdera identity for the complex kernel

**Proposition 3.1 [proved].** Let \(\mu\) be finite with \(\mu(B(x,r))\le C_*r\). Put
\(P_\varepsilon(\mu)=\iiint_{\text{all sides}>\varepsilon}p_K\,d\mu^3\). Then
\[
\|T_\varepsilon1\|_{L^2(\mu)}^2=\tfrac13P_\varepsilon(\mu)+R_\varepsilon,\qquad |R_\varepsilon|\le8C_*^2\mu(\mathbb C).
\]

*Proof.* \(\|T_\varepsilon1\|^2=\iiint_{|x-y|>\varepsilon,|x-z|>\varepsilon}K(x-y)\overline{K(x-z)}\,d\mu^3\).

On triples with all sides \(>\varepsilon\), average over the choice of the distinguished vertex. The total is real, so
this gives \(\frac13P_\varepsilon\).

The rest \(R_\varepsilon\) lives on \(|y-z|\le\varepsilon<|x-y|,|x-z|\). There \(|x-y|<2|x-z|\), so the integrand is
bounded by \(2|x-y|^{-2}\). Also \(\int_{|x-y|>\varepsilon}|x-y|^{-2}d\mu(x)\le4C_*/\varepsilon\) (dyadic annuli). Hence
\(|R_\varepsilon|\le\iint_{|y-z|\le\varepsilon}8C_*\varepsilon^{-1}\le8C_*^2\mu(\mathbb C)\). ∎

## 4. Why perturbative (Cauchy-control) schemes cannot reach \(t=-3/4\); elliptic templates

**Proposition 4.1 [proved, cited: Jaye–Nazarov Thm 1.1; Nazarov–Treil–Volberg; David–Léger].** No constant \(A\)
satisfies
\[
c^2(\nu)\le A\Big(\sup_\varepsilon\|T_{k,\varepsilon}1\|_{L^2(\nu)}^2+\nu(\mathbb C)\Big)
\]
for all finite \(\nu\) with linear growth constant \(\le C_{JN}\). This holds for \(k=K\), for \(k=k_{-3/4}\), and for
any rotation of \(k_{-3/4}\).

*Proof.* Let \(\mu\) be the Jaye–Nazarov measure: purely unrectifiable, linear growth, and
\(\|T_\mu1\|_{L^\infty(\mathbb C\setminus\operatorname{supp}\mu)}<\infty\). By NTV, \(T_K\) is \(L^2(\mu)\)-bounded. Then
\(T_{\Re K}=\frac12(T_K+T_{\bar K})\) is bounded too, since \(T_{\bar K}f=\overline{T_K\bar f}\).

If the inequality held, \(c^2(\mu)<\infty\), and David–Léger would make \(\mu\) rectifiable. Contradiction. ∎

Both CMT schemes prove exactly such an inequality for all linear-growth measures: the pointwise comparison in J. Anal.
Math. 2019, and the corona Main Lemma in Math. Z. 2020. So no sharpening of their constants reaches \(t=-3/4\). CMT
themselves state "necessarily \(t_0\in(0,3/4)\)" (Math. Z. version, arXiv:1803.02854, TeX source line ~339). So 4.1 is
known in substance; it is recorded only to fix the logic. Any rectifiability proof for \(\bar z/z^2\) must use the lower
AD bound.

**Lemma 4.2 (elliptic templates) [proved].** Let \(E=\{x^2/a^2+y^2/b^2<1\}\), \(q=(a-b)/(a+b)\), and \(m_E=m_2|_E\). For
\(z\in E\):
\[
\int_E\frac{dm_2(w)}{z-w}=\pi(\bar z-qz),\qquad \int_EK(z-w)\,dm_2(w)=q\,\pi(\bar z-qz).
\]
Consequently the \(k_t\)-field of \(m_E\) inside \(E\) equals \(\pi(1-q)\big(t+\frac34+\frac q4\big)x\). So \(m_E\) is
reflectionless for \(k_t\) iff \(t=-\frac34-\frac q4\). As \(b/a\) ranges over \((0,\infty)\), this covers exactly
\(t\in(-1,-\frac12)\). For the complex kernel \(K\), only the disc (\(q=0\)) is reflectionless, as Jaye–Nazarov use.

*Proof.* Let \(c^2=a^2-b^2\). The Schwarz function of \(\partial E\) is
\(S(z)=\big((a^2+b^2)z-2ab\sqrt{z^2-c^2}\big)/c^2=qz+ab/z+O(z^{-3})\).

Cauchy transform. Write \(\mathcal C(z)=\int_E\frac{dm_2(w)}{z-w}\); then \(\partial_{\bar z}\mathcal C=\pi\) in \(E\), so
\(\mathcal C=\pi\bar z+h\) with \(h\) holomorphic. Continuity across \(\partial E\) (where \(\bar z=S(z)\)) and decay at
\(\infty\) force \(h=-\pi qz\). The exterior function is \(\pi(S-qz)=\pi ab/z+\dots\).

\(K\)-transform. Use \(K(\zeta)=-\partial_\zeta(\bar\zeta/\zeta)\):
\(\int_EK(z-w)\,dm_2(w)=-\partial_z\big[\bar z\,\mathcal C(z)-\mathcal C_1(z)\big]\), with
\(\mathcal C_1=\int_E\frac{\bar w\,dm_2(w)}{z-w}\). Then \(\partial_{\bar z}\mathcal C_1=\pi\bar z\) in \(E\), and the
same argument with \(S^2=q^2z^2+\text{const}+O(z^{-2})\) gives \(\mathcal C_1=\frac\pi2(\bar z^2-q^2z^2-\kappa)\) in
\(E\). Hence the field is \(-[\bar z(-\pi q)-(-\pi q^2z)]=\pi q(\bar z-qz)\).

The \(k_t\) formula follows from \(k_t=\frac14\Re K+(t+\frac34)\Re C\). ∎

Numerical confirmation: exact 1-D polar reduction, the field is linear to \(10^{-15}\), and the \(t\)-values match
\(-\frac34-\frac q4\) for \(b/a\in\{0.2,\dots,5\}\) (`ellipse_template.txt`).

**Conjecture 4.3 [conjecture; sketch].** For every \(t\in(-1,-\frac12)\), Jaye–Nazarov's construction with the disc
template replaced by \(m_E\) yields a 1-dimensional purely unrectifiable measure with \(T_{k_t}\) bounded on
\(L^2(\mu)\). Here \(E\) is the ellipse with \(q=-4t-3\), at fixed orientation, and the small copies are centred on a
lattice adapted to \(E\).

*Sketch.* JN's estimates use only (i) the reflectionless template, (ii) kernel smoothness, and (iii) super-fast decay of
the radii. None of these uses the disc's rotational symmetry. Gap: the boundary-layer estimate (JN §6) has to be redone
for an ellipse.

If true, linear-growth rectifiability fails on \([-1,-\frac12)\): Huovinen covers \(t=-1\). That would force
\(t_0\le\frac12\) in CMT 2020 and leave the linear-growth question open only on \([-\sqrt2,-1)\cup[-\frac12,-t_0]\).
It also says nothing about the AD-regular question. Endpoint remark: the degenerate ellipses \(q\to\pm1\) give
\(t\to-1\) and \(t\to-\frac12\). \(k_{-1}=-xy^2/|z|^4\) vanishes on both axes, and \(k_{-1/2}=x(x^2-y^2)/(2|z|^4)\)
vanishes on \(x=0\) and on \(y=\pm x\).

## 5. Self-similar sets: an exact criterion

**Setting.** \(S_j(z)=\rho_j\omega_jz+b_j\) or \(\rho_j\omega_j\bar z+b_j\) for \(j=1..m\), with \(\sum\rho_j=1\) and the
strong separation condition (SSC). \(E\) is the attractor and \(\mu\) the self-similar measure with weights \(\rho_j\)
(\(=\mathcal H^1|_E/\mathcal H^1(E)\)), which is AD-regular. Further notation:
- \(\delta_0=\min_{i\ne j}\operatorname{dist}(E_i,E_j)\);
- \(\mathcal S\) = triples not contained in one first-level cell;
- \(J_\delta=\iiint_{\mathcal S,\ \text{sides}>\delta}p_K\,d\mu^3\) and \(J_0=\lim_{\delta\to0}J_\delta\).

**Theorem 5.1 [proved, cited: T(1) theorem on spaces of homogeneous type (David–Journé, Christ)].**
- (a) \(|p_K|\le14/\delta_0^2\) on \(\mathcal S\), and \(|J_\delta-J_0|\le42C_*\delta/\delta_0^2\).
- (b) \(P_\varepsilon(\mu)=\sum_w\rho_wJ_{\varepsilon/\rho_w}\), summing over all finite words with \(J_\delta=0\) for
  \(\delta\ge\operatorname{diam}E\).
- (c) \(\|T_\varepsilon1\|_{L^2(\mu)}^2=\frac{J_0}{3}N(\varepsilon)+O(1)\), where
  \(N(\varepsilon)=\sum_{\rho_w>\varepsilon/\operatorname{diam}E}\rho_w\asymp\log\frac1\varepsilon\).
- (d) \(J_0\ge0\), and \(T_K\) is bounded on \(L^2(\mu)\) iff \(J_0=0\).

*Proof.*

(a) On \(\mathcal S\), by the law of sines \(c\le2/\delta_0\). Combined with \(|p_K|\le\frac72c^2\) this gives the first
bound. \(J_0-J_\delta\) lives on 2+1 split triples with two points within \(\delta\); their measure is at most
\(3C_*\delta\).

(b) Use \(\mu|_{E_w}=\rho_w(S_w)_*\mu\) and \(p_K(S_w\cdot)=\rho_w^{-2}p_K\) (Cor. 2.2(e)). Then decompose triples by
their deepest common cell.

(c) Insert \(J_\delta=J_0+e(\delta)\) into (b). Words in one dyadic size class \(\rho_w\in[2^ks,2^{k+1}s)\) form at most
\(D+1\) antichains, \(D=\log2/\log(1/\rho_{\max})\), so they carry total weight \(\le D+1\). With (a) the error sum is
\(O(1)\). Then apply Prop. 3.1.

(d) \(\|T_\varepsilon1\|^2\ge0\) and \(N(\varepsilon)\to\infty\) give \(J_0\ge0\).

If \(T\) is bounded, then (c) forces \(J_0=0\).

Conversely, suppose \(J_0=0\). Then \(\sup_\varepsilon\|T_\varepsilon1\|_{L^2(\mu)}<\infty\). By self-similarity
(\(|T_{\mu|E_w,\varepsilon}1(S_wx)|=|T_{\mu,\varepsilon/\rho_w}1(x)|\)) this gives the testing condition on every cell
\(E_w\). The far part \(\int_{E\setminus E_w}K(\cdot-y)\,d\mu\) has oscillation \(O(\delta_0^{-2})\) on \(E_w\)
(geometric sum over ancestors). So \(T_\varepsilon1\in BMO(\mu)\) uniformly. \(K\) is antisymmetric, so
\(T^t=-T\), and the weak boundedness property holds. The T(1) theorem then gives boundedness. ∎

*Remark.* For \(C\) the same energy is \(J_0^C=\frac12\iiint_{\mathcal S}c^2>0\) unless \(E\) is collinear. This recovers
Mattila–Melnikov–Verdera. For \(K\), positivity of \(J_0\) is automatic; strict positivity is the whole problem.

**Theorem 5.2 (untwisted IFS) [proved, cited: Chousionis–Mattila, Crelle 2014, arXiv:1012.2281, Thm "unb"; Livšic's
theorem].** Assume no reflections and \(\omega_j^3=1\) for all \(j\). Let \(x_w\) be the fixed point of \(S_w\) and
\(\Phi(w)=\int_{E\setminus E_w}K(x_w-y)\,d\mu(y)\). The following are equivalent:
- (i) \(T_K\) bounded;
- (ii) \(\Phi(w)=0\) for every finite word \(w\);
- (iii) \(F(\mathbf x)=\int_{E\setminus E_{x_1}}K(\pi\mathbf x-y)\,d\mu(y)\) is a Hölder coboundary,
  \(F=g-g\circ\sigma\), on the full shift;
- (iv) \(J_0=0\).

*Proof.*

Because \(\omega^3=1\), cell truncations satisfy
\(T^{(n)}1(\pi\mathbf x)=\int_{E\setminus E_{\mathbf x|n}}K(\pi\mathbf x-y)\,d\mu=\sum_{k<n}F(\sigma^k\mathbf x)\). At
the periodic point \(\mathbf x=\overline{w}\) this equals \(\Phi(w)\) when \(n=|w|\).

- (i)⇒(ii) is CM's theorem. They state it for dilation–translation IFS; their proof uses only \(K(S_w\cdot-S_w\cdot)=\rho_w^{-1}K(\cdot-\cdot)\), which holds when \(\omega^3=1\) [sketch for this extension]. Also use \(T\) bounded ⇒ \(T^*\) bounded (Cotlar).
- (ii)⇒(iii) is Livšic's theorem for Hölder \(F\) on the one-sided full shift. \(F\) is Lipschitz in \(\pi\mathbf x\) on each first-level cell, and \(\pi\) is Hölder.
- (iii)⇒(i): \(|T^{(n)}1|\le2\|g\|_\infty\), and \(|T_\varepsilon1-T^{(n(\varepsilon,x))}1|=O(1)\), so \(T_\varepsilon1\) is bounded uniformly in \(L^\infty\). Then use the T(1) theorem.
- (i)⇔(iv) is Thm 5.1. ∎

Novelty: (i)⇒(ii) is CM's; the converse and (iv) appear to be new.

**Remark 5.3 (twisted IFS) [proved].** If \(\omega_w^3\ne1\), then
\(T^{(kn)}1(x_w)=\Phi(w)\frac{1-\omega_w^{-3k}}{1-\omega_w^{-3}}\) stays bounded in \(k\). So the CM fixed-point test
says nothing for such \(w\). IFS whose rotation parts \(\omega_j^3\) generate a torsion-free group evade the
fixed-point test entirely, and for them \(J_0\) is the only criterion. This is where a self-similar positive answer
could hide. Numerically, adding rotations always increased \(J_K/J_C\) (§7).

**Attribution.** CM's Remark after Thm "unb" states that the kernel \(z^3/|z|^4\) is unbounded on "many simple
1-dimensional self-similar sets", e.g. a Sierpiński-type gasket. Since \(z^3/|z|^4=\overline{K}\), this applies to
\(K\). Our three-corner computation (\(J_K/J_C=0.059\)) is consistent with this and adds nothing new there.

## 6. Reflectionless line configurations

**Lemma 6.1 [proved].** Let \(\ell\) be a line carrying arclength measure and \(z\notin\ell\). Then
\(\lim_{R\to\infty}\int_{\ell\cap B(z,R)}K(z-y)\,d\mathcal H^1(y)=-\pi e^{-3i\theta_0}\), where \(\theta_0\) is the
direction of the normal pointing from \(\ell\) to \(z\). On \(\ell\) the principal value is \(0\). The field is constant
on each open half-plane and has modulus \(\pi\).

*Proof.* Take \(\ell=\mathbb R\) and \(z=ih\). Homogeneity removes \(h\), and the field is
\(\int_{\mathbb R}\frac{-(s+i)}{(s-i)^2}ds\). Since \(\frac{s+i}{(s-i)^2}=\frac1{s-i}+\frac{2i}{(s-i)^2}\), this
equals \(-i\pi\), which is \(-\pi e^{-3i\pi/2}\). For general \(\ell\), use \(K(\omega w)=\omega^{-3}K(w)\). Numerical
check: \(-\pi i\) (`checks.txt`). ∎

**Proposition 6.2 [proved].** Let \(n\ge2\) lines pass through \(0\), with directions
\(\varphi_1<\dots<\varphi_n<\varphi_1+\pi\) and weights \(c_k>0\). Their union is reflectionless (p.v. \(T1=0\) on the
support minus \(0\)) iff \(n=3\), the gaps are \(60^\circ\), and \(c_1=c_2=c_3\).

*Proof.* For \(z\in\ell_j\setminus0\), Lemma 6.1 gives \(T1(z)=-\pi i\sum_{k\ne j}s_k(z)w_k\), where
\(w_k=c_ke^{-3i\varphi_k}\) and \(s_k=\operatorname{sign}\sin(\arg z-\varphi_k)\). On the ray at angle \(\varphi_j\) the
condition reads \(\sum_{k<j}w_k=\sum_{k>j}w_k\). Subtracting consecutive conditions gives \(w_{j+1}=-w_j\). The first
condition then forces \(n\) to be odd. Equal moduli give equal weights. \(e^{-3i(\varphi_{k+1}-\varphi_k)}=-1\) with
gaps in \((0,\pi)\) forces gaps of \(\pi/3\), hence \(n\le3\). The converse is a direct check (\(3.6\cdot10^{-15}\),
`checks.txt`). ∎

**Proposition 6.3 (triangular network) [proved].** Take the edge set \(\Gamma\) of the regular triangular tiling with
arclength measure. For non-vertex \(x,x'\in\Gamma\), \(T1(x)-T1(x')=0\); this is a finite sum, since only lines
separating \(x\) and \(x'\) contribute. So \(\Gamma\) is reflectionless in the difference (weak) sense.

*Proof.* Take \(x\in e_a\) and \(x'\in e_b\) on two edges of one cell \(\Delta\). Every other lattice line has \(x,x'\) on
the same side. So \(T1(x)-T1(x')=\pi\big(e^{-3i\theta_a}-e^{-3i\theta_b}\big)\), where \(\theta_a,\theta_b\) are the
inward normals of \(\Delta\). These differ by \(\pm120^\circ\), and \(3\cdot120^\circ\equiv0\). Points on one edge give
\(0\) trivially. Chain through adjacent cells. Numerical check: \(7.7\cdot10^{-14}\) over 2000 random pairs, while the
square lattice gives \(85\) (`lattice_check.txt`). ∎

**Consequences.**
- [proved] The flat-rigidity route (every AD-regular reflectionless measure is flat) is false for \(K\): the 60°
  star is a counterexample. The star is still uniformly rectifiable.
- [proved] \(\Gamma\) has \(\mathcal H^1(\Gamma\cap B(x,r))\asymp r^2/s\) for \(r\gg s\), where \(s\) is the mesh. So
  \(\Gamma\) is not of linear growth. Any rigidity lemma for reflectionless measures of \(K\) must therefore use the
  upper AD bound at large scales, not only local information.

## 7. Numerical experiments on self-similar candidates [numerical]

**Method** (`ss_energy.py`).
- Discretise \(\mu\) at level \(L\) (point masses \(\rho_w\) at \(S_w(x_0)\)).
- Compute \(Q_L=\|T_L1\|^2-\text{(diagonal)}\) and \(J^{(L)}=3(Q_L-Q_{L-1})\). The discrete telescoping
  \(P^{(L)}=P^{(L-1)}+J^{(L)}\) holds to 12 digits (`checks.txt`).
- Extrapolate in \(L\) (Richardson). Report the scale-free ratio \(J_K/J_C\).

**Table 7.1.**

| configuration (SSC IFS) | \(J_K/J_C\) |
|---|---|
| four-corner, ratio 1/4 (= 2×2 grid) | 0.00299 (L=7), extrap. 0.00316 |
| 3×3 grid, ratio 1/9 | 0.00276 |
| 4×4 grid, ratio 1/16 | 0.00453 |
| three-corner equilateral, ratio 1/3 | 0.0593 (L=9) |
| three-corner with 60° / 180° rotations | 0.0794 |
| six corners of a hexagon, ratio 1/6 | 0.292 |
| three-corner + centre | 0.627 |
| lattice points in a disc, R=1 / R=2 | 0.0530 / 0.0342 |

Sources: `ss_energy.txt`, `grid_family.txt`.

**Families** (`scan_fourcorner_L6.txt`, `livsic_and_families.txt`).
- In the four-corner family (aspect \(\lambda\), map rotation \(\alpha\), ratio \(\rho\)), the square is a local
  minimum (0.00316). Rotations push the ratio up to about \(0.2\).
- The five-cell and eight-cell families are minimised at the four-corner endpoint (\(r_c=0.25\) is degenerate:
  nan).

**Optimiser** (`optimize_ifs.py`; `optimize_ifs_m4.txt`, `optimize_ifs_m3.txt`). Nelder–Mead over ratios, rotations and
translations, with separation margin \(0.08\).
- \(m=4\): best is the four-corner start (0.00315), with no improvement. The next best was \(0.0079\), with quarter-turn
  rotations.
- \(m=3\): best \(0.0086\).
- One value \(-0.426\) (ratios \([0.05,0.85,0.10]\)) is an artefact. Richardson assumes error \(\sim m^{-L}\), which
  fails for very unequal ratios, and Thm 5.1(d) proves \(J_0\ge0\).

**Certificate: four-corner set [proved, computer-assisted].** Take the corner \(p_0=1+i\), the fixed point of \(S_1\).
- Value: \(\Phi((1))=-0.002604204(1+i)\), \(|\Phi|=0.0036829\) (`fp_precise.txt`).
- Error bound: discretisation error \(\le\frac34\cdot2\sqrt2\cdot4^{-L}\cdot\frac{3}{1.5^2}\), i.e. \(1.1\cdot10^{-5}\)
  at \(L=9\). This uses \(|\nabla K(w)|\le3/|w|^2\) and \(\operatorname{dist}\ge1.5\). Floating-point error is
  \(\lesssim10^{-12}\).
- Symmetry: the diagonal reflection fixing \(p_0\) maps \(K\) to \(i\overline K\), which forces
  \(\Phi\in e^{i\pi/4}\mathbb R\). The computed value respects this.

Hence \(\Phi\ne0\), and by CM's theorem \(T_K\) is unbounded on the four-corner set (\(\|T^*1\|_\infty=\infty\)). The
imbalance is about 2.7% of the field of one neighbouring cell (0.134). The set nearly balances for \(K\).

**Quantitative reading.** On every self-similar set we tested, \(J_K/J_C\ge0.0027\). So an inequality
\(J_K\ge\kappa J_C\) for SSC self-similar 1-sets would need \(\kappa\le0.0028\), even with a separation constant like
that of the 3×3 grid.

## 8. Failed or abandoned routes

1. **[failed] Intermediate value in a family.** Plan: find a sign change of \(J_0\) along a 1-parameter family of
   self-similar sets. Impossible: \(J_0\ge0\) (Thm 5.1(d)), so zeros are minima. Numerically the minima stay near
   \(0.003\).
2. **[failed, inconclusive] Self-similar JN template.** Plan: approximate the reflectionless \(m_2|_D\) by lattice points
   in a disc (ratio \(1/M\)), hoping \(J_K/J_C\to0\) as \(M\to\infty\). At \(R=1,2\) the ratio is \(0.053,0.034\): it
   decreases but stays far above the four-corner value.
   - Heuristic [sketch]: JN's step error is \(O(s^{1/2})\) with \(s\asymp(r_{n}/r_{n-1})^{1/2}\). A fixed ratio gives a
     fixed nonzero error per scale, hence \(J_0>0\), unless the errors cancel exactly.
   - JN make the errors summable through super-fast scale gaps, and that is precisely what destroys AD-regularity.
   - Not pursued: the cost grows like \(M^{2L}\).
3. **[failed] Extending CMT's perturbative scheme to \(t=-3/4\)** for linear-growth measures: impossible by Prop. 4.1.
   (Extending it for AD-regular measures only was not attempted beyond §2.)
4. **[failed] Flat AD-rigidity** (JN-type "reflectionless + AD-regular ⇒ flat"): false for \(K\) (Prop. 6.2).
5. **[failed] Lower bound via \(p_K\ge0\) on flat triples only.** In BWGL-flat regions \(p_K\approx\frac72c^2>0\)
   (Cor. 2.2). But the fat triples have \(p_K\le-\frac{c^2}2\). Without AD-regular control there is no inequality
   between their masses; Prop. 4.1 shows the global inequality is false for linear growth.

## 9. Missing lemmas (smallest statements that would settle the question)

**ML+ (positive answer) [conjecture: numerically unlikely in the untwisted class].** There is an SSC IFS of
similarities with \(\sum\rho_j=1\), attractor not contained in a line, and \(J_0^K=0\). In the untwisted case
(\(\omega_j^3=1\)) this is equivalent to \(\Phi(w)=0\) for all words \(w\) (Thm 5.2).

Such an \(E\) answers the question positively. It is AD-regular, and purely unrectifiable by Mattila's dichotomy for
self-similar sets of integer dimension with OSC (Ann. Acad. Sci. Fenn. 1982; reference to be checked by the auditor).

Twisted IFS (Remark 5.3) are the only self-similar place where the CM test is silent.

**ML− (negative answer) [conjecture].** *Reflectionless rigidity for \(K\):* every AD-regular measure on \(\mathbb C\)
that is reflectionless for \(K\) (JN's weak sense) is \(c\,\mathcal H^1\) on a line, or the equal-weight 60° three-line
star. ML− plus two further steps would give "AD-regular + \(T_K\) bounded ⇒ uniformly rectifiable":
- JN's compactness principle (tangents of bounded-\(T\) AD-regular measures are reflectionless);
- a David–Semmes BWGL-type theorem for sets that are close to a line or a 60° star in Carleson-most balls [sketch].

Evidence and constraints:
- ML− is false without the upper AD bound (Prop. 6.3, JN).
- It is consistent with every numerical test in §7.
- It contains the self-similar test case **C1 [conjecture]**: \(J_0^K>0\) for every non-collinear SSC self-similar
  1-set.

A weaker, testable intermediate statement is **C2 [conjecture]**: \(J_0^K\ge\kappa(\delta_0/\operatorname{diam},
\rho_{\min})\,J_0^C\) with \(\kappa>0\).

## 10. Claims ledger

| # | claim | label | evidence |
|---|---|---|---|
| 1 | \(p_K=-\frac{c^2}2(1+8\cos A\cos B\cos C)=\frac{\lvert OH\rvert^2-2R^2}{2R^4}\); range \([-c^2,\frac72c^2)\) | [proved] | §2, `perm_symbolic.txt`, `perm_identity.txt` |
| 2 | \(p_K\le-\frac{c^2}2\) on non-obtuse triangles; \(\ge\frac32c^2\) if max angle \(\ge3\pi/4\) | [proved] | Cor. 2.2 |
| 3 | Melnikov–Verdera for complex \(K\), remainder \(\le8C_*^2\mu(\mathbb C)\) | [proved] | Prop. 3.1 |
| 4 | No Cauchy-control inequality for \(K\) or \(k_{-3/4}\) on linear-growth measures (known in substance to CMT) | [proved, cited] | Prop. 4.1 |
| 5 | Ellipse interior fields: \(\mathcal C=\pi(\bar z-qz)\), \(T_K=q\,\mathcal C\); \(m_E\) reflectionless for \(k_t\) iff \(t=-\frac34-\frac q4\in(-1,-\frac12)\) | [proved] | Lemma 4.2, `ellipse_template.txt` |
| 6 | JN construction with elliptic templates gives counterexamples (non-AD-regular) for all \(t\in(-1,-\frac12)\) | [conjecture] | §4.3 sketch |
| 7 | SSC self-similar: \(\|T_\varepsilon1\|^2=\frac{J_0}3N(\varepsilon)+O(1)\); \(J_0\ge0\); bounded iff \(J_0=0\) | [proved, cited T(1)] | Thm 5.1 |
| 8 | Untwisted IFS: bounded iff all CM integrals \(\Phi(w)=0\) iff Hölder coboundary iff \(J_0=0\) (⇒ direction is Chousionis–Mattila) | [proved, cited CM + Livšic]; \(\omega^3=1\) extension [sketch] | Thm 5.2 |
| 9 | Twisted IFS evade the CM fixed-point test | [proved] | Rem. 5.3 |
| 10 | Line field \(=-\pi e^{-3i\theta_0}\), constant on half-planes | [proved] | Lemma 6.1, `checks.txt` |
| 11 | Reflectionless line stars: one line or equal-weight 60° three-star only | [proved] | Prop. 6.2 |
| 12 | Triangular line lattice reflectionless (weak sense); not linear growth | [proved] | Prop. 6.3, `lattice_check.txt` |
| 13 | \(T_K\) unbounded on the four-corner set: \(\Phi=-0.002604204(1+i)\pm1.1\cdot10^{-5}\) | [proved, computer-assisted + CM] | §7, `fp_precise.txt` |
| 14 | \(J_K/J_C\ge0.0027\) on all tested SSC families/optimiser runs; minimum near square-symmetric sets | [numerical] | Table 7.1, `optimize_ifs_m*.txt` |
| 15 | Intermediate-value route | [failed] | \(J_0\ge0\) |
| 16 | Lattice-in-disc (self-similar JN template) drives \(J_K/J_C\to0\) | [failed / inconclusive] | 0.053, 0.034 |
| 17 | Flat AD-rigidity for \(K\) | [failed] (false) | Prop. 6.2 |
| 18 | ML+: exists non-collinear SSC IFS with \(J_0^K=0\) (positive answer) | [conjecture], numerically disfavoured (untwisted) | §9 |
| 19 | ML−: AD-regular \(K\)-reflectionless ⇒ line or 60° star (with BWGL step ⇒ negative answer) | [conjecture] | §9 |
| 20 | C1: \(J_0^K>0\) for every non-collinear SSC self-similar 1-set | [conjecture] | §7, §9 |
