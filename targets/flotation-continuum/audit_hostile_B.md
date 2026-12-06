# Hostile audit of constructor B (route R2) — target flotation-continuum (P144-Q2)

## Verdict: VALID WITH FIXES

Theorem B and Corollary B′ of `constructor_B.md` are correct as stated. Their only analytic input is the paper's Lemma 2.3. I
re-checked its proof step by step (§2): it holds, with constants that depend only on the compact $\alpha$-interval. I found no
fatal error. Two sentences are false or mis-worded and must be corrected (F1, F2 in §1). Neither is used in the proofs of
Theorem B or Corollary B′.

**Relation to P144-Q2** (details in §8).
- Proved: there are continuum many affine classes of convex, non-elliptic, non-centrally-symmetric planar bodies $K$ with
  $K^D=\lambda K$. All of them lie on one connected set of solutions that bifurcates from the disc.
- Not proved: continuity in $s$, i.e. a single-valued branch $s\mapsto\alpha(s)$. Also not proved: pairwise non-equivalence
  for distinct $s$.
- Free strengthening (§8.3, my own observation, proof included): normalize each solution to mean radius $1$. The resulting
  set of bodies is connected in the Hausdorff metric, has cardinality continuum, and its members are pairwise affinely
  non-equivalent. What the paper's expectation still lacks is only a continuous parametrization (a path, e.g. by $s$). The
  smallest missing statement is uniqueness of the zero of $E(s,\cdot)$.

Role: hostile auditor, first audit of constructor B. `constructor_A.md` was not read.
Version audited: `constructor_B.md` as of 2026-12-06 06:20 UTC (607 lines: §0 Theorem B and Corollary B′, B1–B23, Lemma (M),
gap list G1–G7, numerics §10).
Sources checked:
- `data/pdf/P144.txt` (journal text);
- pages 97–100 and 104–108 of `data/pdf/P144.pdf`, rendered as images to recover formulas lost in the text extraction;
- `data/pdf/P144_preprint.txt` (its Lemma 2.1 is journal Lemma 2.3).

The paper's notation $\mathcal E(s,\alpha)$ is written $E(s,\alpha)$ below, as in constructor B.

---

## 1. Required fixes (both minor and fully specified)

**F1 (B11, last paragraph, lines 367–369; ledger row B11, line 70).** The sentence "every zero $(s,\alpha)\in\Lambda$ of $E$
satisfies $\lvert\alpha-\alpha_l\rvert\le\frac{2C_E}{\lvert\mu_l'(\alpha_l)\rvert}s^{1/2}$" is false at $s=0$. There
$\varphi_{0,\alpha}=0$ (B9(a)), so $E(0,\alpha)=a_l(F_\alpha(1))=0$ for every $\alpha\in J_0$.
- Replace "every zero $(s,\alpha)\in\Lambda$ of $E$" by "every zero $(s,\alpha)\in\Lambda$ of $E$ with $s>0$". Make the same
  change in the ledger.
- The given proof divides by $s$, so it is then correct.
- The statement is not used in B12–B22. B22 treats $s=0$ separately through $\tilde E=E/s$.

**F2 (§0, Corollary B′, line 40).** "Its closure is $\mathcal C_\infty\cup\{(0,\alpha_l)\}$, so it is a continuum emanating from
the disk." $\mathcal C_\infty$ is connected but not closed, so it is not a continuum (compact connected set).
- Replace by: "Its closure $\mathcal C_\infty\cup\{(0,\alpha_l)\}$ is a continuum, and $(0,\alpha_l)$ corresponds to the disk."
- B22 itself is stated correctly.

**Optional clarifications** (no mathematics changes):
- O1 (B14). Add one line: $A,B\neq\emptyset$ by the intermediate value theorem on each vertical side. The proof does not
  need it, since the contradiction argument also covers empty $A$ or $B$, but it helps the reader.
- O2 (Theorem B(iii)). Say explicitly that the selection $v\mapsto K_{p_v}$ is not claimed to be continuous. Otherwise
  "continuum many pairwise non-equivalent bodies" is easily misread as a continuous family.
- O3 (B16(a)). $D(p)<1/2$, not only $D<1$, because $K^D=\emptyset$ for $D>1/2$ (p. 93) while $K_p^{D(p)}=\cos\alpha\,K_p\neq\emptyset$.
  Numerically $D\approx0.406$ for $l=5$ (§10).
- O4 (Lemma (M), first bullet). Uniqueness alone gives continuity. If for every $s\in(0,s^\dagger]$ the function $E(s,\cdot)$
  has exactly one zero $\alpha^\dagger(s)$ in the compact interval $J^\dagger$ (and B11 gives existence), then
  $\{E=0\}\cap((0,s^\dagger]\times J^\dagger)$ is closed and is the graph of $\alpha^\dagger$. A map into a compact Hausdorff
  space with closed graph is continuous. So the smallest missing lemma is: **$E(s,\cdot)$ has exactly one zero in
  $[\alpha_l-\eta,\alpha_l+\eta]$ for all small $s>0$.** §8.3 shows what this would give.

---

## 2. The paper's Lemma 2.3 (P-L): hypotheses, proof, uniformity

**Statement.** Constructor B's §1.2 matches journal p. 97. The rendered PDF shows absolute-value bars around the left-hand side;
the `.txt` extraction drops them, as B noted. So the bound is two-sided. The last sentence of the proof (p. 100) says the same.

**Proof re-checked** (journal pp. 96–100). Notation: $I=[a_1,a_2]\subset(0,\frac\pi2)$, $\alpha\in I$, $\delta=\delta(\alpha)$,
$\tau:=\pi\Gamma\frac{1+\Gamma}{2\sin\alpha}$.
1. *$t_j(\theta)$ is well defined for star bodies.* This uses connectedness of the interior; B's §1.1 argument is correct.
   For $K[\rho]$ with $\rho>0$ continuous, the interior $\{te(\theta):0\le t<\rho(\theta)\}$ is star-shaped, hence connected.
2. *Claim 2.1.* If $\tau<\cos\alpha$ then $\cos\alpha-\tau\le t_-\le\cos\alpha\le t_+\le\cos\alpha+\tau$.
   - Upper bound: the area excess of $(1+\Gamma)B$ over $B$ in $W^+(\theta,0)$ is $\pi\Gamma(1+\Gamma/2)\le\pi\Gamma(1+\Gamma)$.
     Caps of $(1+\Gamma)B$ with chord $<2\sin\alpha$ have area $<\delta$. Where the chord is $\ge2\sin\alpha$, the area falls at
     rate $\ge2\sin\alpha$.
   - Lower bound: symmetric, with the removed area $<\pi\Gamma$.
   - Since $(1-\Gamma)B\subset K_j\subset(1+\Gamma)B$, monotonicity of the cap area together with uniqueness gives
     $t_-\le t_j(\theta)\le t_+$.
3. *Claim 2.2.* $\alpha_\pm$ are defined by $(1\pm\Gamma)\cos\alpha_\pm=\cos\alpha\mp\tau$. They exist, satisfy
   $0<\alpha_-<\alpha<\alpha_+<\frac\pi2$, and $\alpha_+-\alpha_-\le L\Gamma$. This needs $\cos\alpha-\tau>0$ and
   $(\cos\alpha+\tau)/(1-\Gamma)<1$ with margins, which hold uniformly on $I$ for small $\gamma$.
4. *Inclusion* $((1+\Gamma)B\setminus(1-\Gamma)B)\cap(W^+\triangle C_\alpha)\subset C_{\alpha_+}\setminus C_{\alpha_-}$. Checked
   analytically, as B did. It uses $t>0$ and $\varphi\le\alpha<\frac\pi2$, so that $\cos\varphi\ge0$.
5. *Area identity and the symmetric difference.* The decomposition through $C_\alpha(\theta)$ is a measure identity. Since
   $K_1\triangle K_2\subset(1+\Gamma)B\setminus(1-\Gamma)B$, the boundary effect lives in $C_{\alpha_+}\setminus C_{\alpha_-}$.
6. *Polar areas.* $\mathrm{vol}_2(K\cap C_\alpha(\theta))=\frac12\int_{\theta-\alpha}^{\theta+\alpha}\rho^2$. Expanding with
   $\lvert\rho_1+\rho_2-2\rvert\le2\Gamma$ gives the error $\le\Gamma\lVert\rho_1-\rho_2\rVert_{L^1}$, two-sided. Also
   $\lvert\rho_1^2-\rho_2^2\rvert\le4\lvert\rho_1-\rho_2\rvert$.
7. *Sections.* For a star body, not necessarily convex, squeezed between $(1\pm\Gamma)B$, the 1-dimensional measure of the
   section at level $u$ with $\lvert u-\cos\alpha\rvert\le\tau$ lies between $2\sqrt{(1-\Gamma)^2-u^2}$ and
   $2\sqrt{(1+\Gamma)^2-u^2}$, i.e. in $2\sin\alpha\pm L\Gamma$. Only this measure enters $\frac{d}{dt}\mathrm{vol}_2(K\cap W^+)$
   (Fubini). Non-convexity is harmless.
8. *Elementary inequality.* The PDF reads "$0<b<\frac a2$", which the `.txt` garbles. If $ax-b\lvert x\rvert\le y+z$ with
   $0<b<a/2$ and $z\ge0$, then $x\le\frac ya+\frac{2b}{a^2}\lvert y\rvert+\frac2az$. Verified: if $ax\ge y$, the chain gives
   $ax-y\le\frac12(ax-y)+\frac ba\lvert y\rvert+z$; otherwise $x<y/a$. It is applied with $a=2\sin\alpha$ and $b=L\Gamma<\sin\alpha$.
9. *Min formula.* $\rho_\delta(\theta)=\min_{\cos(\theta'-\theta)>0}t(\theta')/\cos(\theta'-\theta)$.
   - It is valid because $t\ge t_->0$.
   - The minimum is attained: $t$ is continuous, since $\mathrm{vol}_2(K\cap W^+(\theta,t))$ is jointly continuous and strictly
     decreasing in $t$ on $[t_-,t_+]$, and the ratio blows up as $\cos\to0$.
   - The restriction to $\cos(\theta-\theta')\ge t_-/t_+\ge1-L\Gamma$ is legitimate, and it gives
     $\lvert\theta-\theta'\rvert\le L\sqrt\Gamma$.
10. *Division by $c=\cos(\theta-\theta')\in[1-L\Gamma,1]$.* From $t_1-t_2\le Y+Z$ with $Z\ge0$ we get
    $(t_1-t_2)/c\le Y+Z+L\Gamma(\lvert Y\rvert+Z)$, and $\lvert Y\rvert\le\lVert\rho_1-\rho_2\rVert_{L^1}/(2\sin\alpha)$. So the
    extra terms are absorbed. This is a little more careful than the paper's "$1\le 1/\cos\le1+L\Gamma$", but the same.
11. *Shift from $\theta'$ to $\theta$.* All intervals of integration lie within $L\Gamma+L\sqrt\Gamma$ of $\theta\pm\alpha$, so
    they are bounded by $Q_{L\sqrt\Gamma}$ with a larger $L$. Exchanging $\rho_1$ and $\rho_2$ gives the lower bound.

**Uniformity.** Every constant in steps 2–11 depends only on lower bounds for $\sin\alpha$ and $\cos\alpha$ on $I$:
$\sin a_1$ and $\cos a_2$. The radial functions enter only through $\Gamma$. So $\gamma=\gamma(I)$ and $L=L(I)$ as claimed. For
$l=5$, $\cos\alpha_l\approx0.149$, so $\gamma(J_0)$ is roughly $\le0.09$ (step 2). That is irrelevant to an existence proof.

**Use in constructor B.**
- $I=J_0\subset(\frac\pi2-\frac\pi{2l},\frac\pi2)$ is compact.
- In every application $\Gamma\le s+\Gamma_0\le\gamma/2<\gamma$.
- The bodies are $K[\rho]$ with $\rho>0$ continuous.
- B3(a) applies P-L with $\Gamma'\in(\Gamma,\gamma)$ and lets $\Gamma'\downarrow\Gamma$; it uses $\Gamma'\le\sqrt{\Gamma'}$,
  $\lVert f\rVert_{L^1}\le2\pi\lVert f\rVert$ and $Q_\sigma\lvert f\rvert\le4\sigma\lVert f\rVert$. Correct.

I agree with B that there is no error in Lemma 2.3 or in Claims 2.1, 2.2, 4.1 and 4.2.

---

## 3. One ball, uniform constants, joint continuity, and $E$

- **B1.** $\mu_l(\alpha)=-h(\beta)/(l\cos(\beta/l))$ with $\beta=l(\frac\pi2-\alpha)$ uses $l\equiv1\ (4)$. $h'<0$ because
  $2\beta/l\le\pi/5$. $\mu_l'(\alpha_l)=h'(\beta_l)/\cos(\beta_l/l)<0$. All checked; numbers reproduced in §10.
- **B2.**
  - $\lvert\sin mx\rvert<m\lvert\sin x\rvert$ for $m\ge2$ and $\sin x\ne0$ (induction is correct). $\sin(l\alpha_l)=\cos\beta_l>0$.
  - The tail bound uses $m_0=\lceil4/(lc^*\sin a)\rceil$.
  - There is no circularity in shrinking $\eta_1$ afterwards: $m_0$ is computed for the original $\eta_1$ and stays valid on the
    smaller interval.
  - $k=0$: $\alpha/\sin\alpha-\cos\alpha\ge1-\cos\alpha$.
- **B3.**
  - (a): $L_0(2\pi\Gamma'+4L_0\sqrt{\Gamma'})\le L_1\sqrt{\Gamma'}$.
  - (b), (c): $1_\delta=\cos\alpha$ because $t_B\equiv\cos\alpha$.
  - (d): needs $(1-\gamma)^2>2\delta(\alpha_l+\eta_0)/\pi$, which is imposed in §2.2. Then $t_->0$, and
    $t_K<h_K(\theta)\le1+\Gamma$.
  - (e): symmetry of $t_K$.
- **B4.**
  - $\lvert t-1\rvert\le\lvert t^2-1\rvert\le2\lvert\alpha'-\alpha\rvert/\delta_{\min}\le\gamma/8$.
  - $\lVert t^{-1}\rho-1\rVert\le\frac{5\gamma/8}{1-\gamma/8}\le\frac{20}{31}\gamma<\gamma$.
  - $\lVert\rho\rVert\le\frac98$ and $\lvert t^{-1}-1\rvert\le\frac{32}{31}\lvert t-1\rvert$, so the factor $3L_2'$ is correct.
  - The scaling identity $\rho_{t^2\delta}=t(t^{-1}\rho)_\delta$ follows from $t_{tM}=t\,t_M$ at level $t^2\delta$.
  - Subdivision keeps all intermediate angles in $J_0$.
- **B5.**
  - $S_\alpha g=\frac1{\cos\alpha}(g+T_\alpha S^{(2)}_\alpha g)$ is the continuous representative of $S^{(2)}_\alpha g$, and it is a
    two-sided inverse on $C_l'$.
  - $T_\alpha$ preserves evenness, $\frac{2\pi}l$-periodicity and orthogonality to $\cos l\theta$ (self-adjointness).
  - $\mu_k'$ is bounded uniformly in $k$ on $J_0$.
  - $M_S<\infty$ because $\cos\alpha$, $\sin\alpha$ and $c_l$ are bounded below on $J_0$.
  - Continuity in $\alpha$ follows from the four-term expansion.
- **§2.5 constants.** (K1) $2\Gamma_0\le\gamma/2$. (K2) $\kappa\sqrt{2\Gamma_0}\le\kappa\cdot\frac1{4\kappa}$.
  (K3) $\kappa s_0^{3/2}\le\Gamma_0/2$. All correct.
- **B6.**
  - **The ball $X=\{\varphi\in C_l':\lVert\varphi\rVert\le\Gamma_0\}$ is independent of $s$ and $\alpha$.** $\Gamma_0$ depends only
    on $(l,\eta_0)$, through $\gamma$, $L_0$ and $M_S$.
  - (a): $H(s,\alpha,0)=S_\alpha P\mathcal N_\alpha(1+s\cos l\theta,1)$, because $F_\alpha(1)=0$ and $P\cos l\theta=0$.
  - (b): $H(\varphi_1)-H(\varphi_2)=S_\alpha P\mathcal N_\alpha(\rho_1,\rho_2)$, because $(\cos\alpha-T_\alpha)C_l'\subset C_l'$ and
    $P|_{C_l'}=\mathrm{Id}$. The constant is $\kappa\sqrt{s+\Gamma_0}\le\frac14$, uniform.
  - (c): self-map. All correct.
- **B7–B9.**
  - The parametric contraction principle is correct.
  - B8's modulus $\omega$ is uniform in $\varphi\in X$. It uses $\lVert F_\alpha(\rho)\rVert\le L_2\gamma/2$, B4 (needs
    $\lVert\rho-1\rVert\le\gamma/2$, which holds), and B3(b).
  - B9: $\lVert\varphi_{s,\alpha}\rVert\le\frac43\kappa s^{3/2}$, $\varphi_{0,\alpha}=0$, and joint uniform continuity on
    $\Lambda=[0,s_0]\times J_0$. Hausdorff continuity follows from $d_H(K[\rho],K[\rho'])\le\lVert\rho-\rho'\rVert$.
- **B10.**
  - $S_\alpha PF_\alpha(\rho_{s,\alpha})=0$ implies $PF_\alpha(\rho_{s,\alpha})=0$, hence $F_\alpha(\rho_{s,\alpha})=E\cos l\theta$
    with $E=F_\alpha(\rho_{s,\alpha})(0)$.
  - Continuity follows from B4, B3(b) and B9(c).
  - $\lvert E-\mu_l(\alpha)s\rvert\le(L_1+\frac43\kappa L_2)s^{3/2}$ **uniformly on $\Lambda$**.
- **B11.**
  - $m_\eta\ge\frac12\lvert\mu_l'(\alpha_l)\rvert\eta$ by the mean value theorem, using $\mu_l'\le\frac12\mu_l'(\alpha_l)$ on $J_0$.
  - For $0<s\le s_*(\eta)=\min\{s_0,(m_\eta/2C_E)^2\}$: $E(s,\alpha_l-\eta)\ge\frac12m_\eta s>0$ and
    $E(s,\alpha_l+\eta)\le-\frac12m_\eta s<0$. **The signs are correct**: $\mu_l>0$ to the left of $\alpha_l$.
  - The last sentence needs F1.

---

## 4. The crossing lemma

- **Poincaré–Miranda ($n=2$)** is stated correctly with the sign conventions used: $\Phi_1\le0$ on the left side and $\ge0$ on the
  right side; $\Phi_2\le0$ on the bottom and $\ge0$ on the top. The references (Miranda 1940; Kulpa, Amer. Math. Monthly 104
  (1997)) are right.
- **B12** (quasi-components in compact Hausdorff spaces are connected; Šura-Bura). The proof is correct: a finite intersection
  $C'\subset U_1\cup U_2$, and $C'\cap U_1=C'\setminus U_2$ is clopen.
- **B13** (Whyburn separation). The proof is correct: the quasi-component $\mathcal Q(a)$ misses $B$, compactness of $B$ and then
  of $A$, and a finite union of clopen sets.
- **B14.**
  - $M_1=(\{a\}\times[c,d])\cup Z_A$ and $M_2=(\{b\}\times[c,d])\cup Z_B$ are disjoint compact sets. Disjointness uses
    $Z_B\cap(\{a\}\times[c,d])\subset Z_B\cap A=\emptyset$.
  - $g$ is continuous, equal to $-1$ on the left side and $+1$ on the right side.
  - PM applied to $(g,f)$ gives a common zero $z$. Then $z\in Z\subset M_1\cup M_2$, so $\lvert g(z)\rvert=1$, a contradiction.
  - So some connected $C\subset Z$ meets both vertical sides, and $\overline C\subset Z$ is a continuum.
  - **Answer to the question: yes, the zero set contains a continuum meeting both vertical sides.**
- **B15.** $f=-E$ is $<0$ on the bottom side and $>0$ on the top side, by B11. Correct.
- **B21** (boundary bumping) and **B22.**
  - B21's proof via B13 inside $X'=\{d(\cdot,p)\ge\varepsilon\}$ is correct. The clopen set $V\subset\{d>\varepsilon\}$ is open
    in $X$.
  - In B22, $\tilde E=E/s$ (with $\tilde E(0,\cdot)=\mu_l$) is continuous by B10(c).
  - $\tilde E(0,\alpha)=0$ only at $\alpha=\alpha_l$ (B1).
  - The component argument and the projection $(0,s_*]$ are correct.
  - $r(\mathcal C_\infty)\supseteq(0,s_*/2]$.

---

## 5. Each zero gives a convex, non-elliptic solution; which $\delta$

Let $p=(s,\alpha)\in\Lambda$ with $s>0$ and $E(p)=0$. Then $F_\alpha(\rho_p)=0$, i.e. $\rho_{K_\delta}=\cos\alpha\,\rho_{K_p}$.
- **Which $\delta$:** $\delta=\delta(\alpha)=\alpha-\sin\alpha\cos\alpha$, the cut-off area. The density is
  $D(p)=\delta(\alpha)/\mathrm{vol}_2K_p$. The homothety is $K_p^{D(p)}=\cos\alpha\cdot K_p$, i.e. $K_p=\frac1{\cos\alpha}K_p^{D(p)}$,
  the paper's coefficient. Moreover $D(p)\in(0,\frac12)$ (O3).
- **Convexity is inherited.** $K_\delta=\bigcap_\theta W^-(\theta,t_K(\theta))$ is convex. It is bounded, since
  $t_K\le1+\Gamma$, and contains $t_-B$ with $t_->0$ (B3(d)). So it is a convex body with continuous radial function.
  $\cos\alpha\,K_p=K[\cos\alpha\,\rho_p]$ is a compact star body with the same radial function. Two such sets coincide, so
  $K_p=(\cos\alpha)^{-1}K_\delta$ is convex. Correct.
- **Non-elliptic** (B19(a)): an ellipse $A(B)$ would be centred and isotropic, so $A=\lambda U$ by §6, and then $\rho_p$ would be
  constant. But the $l$-th amplitude is $s>0$.
- **Not centrally symmetric** (B19(b)): the centre would be the centroid $0$. Then $\rho_p(\theta+\pi)=\rho_p(\theta)$ would kill the
  odd frequency $l$. Correct.

---

## 6. Affine maps between two $l$-fold symmetric bodies (B17, B23)

**Claim.** Let $K,K'\subset\mathbb R^2$ be compact with nonempty interior, centroids at $0$, and
$\mathcal I(K)=\int_Kyy^{\mathsf T}dy=c\,\mathrm{Id}$, $\mathcal I(K')=c'\,\mathrm{Id}$ with $c,c'>0$ **arbitrary**. If
$A(x)=Mx+b$ maps $K$ onto $K'$, then $b=0$ and $M=\lambda U$ with $\lambda=\lvert\det M\rvert^{1/2}$ and $U\in O(2)$.

*Proof (re-derived).*
- Push-forward of the uniform measure: $\mathrm{cen}(K')=M\,\mathrm{cen}(K)+b$, so $b=0$.
- Change of variables: $\mathcal I(MK)=\lvert\det M\rvert\,M\mathcal I(K)M^{\mathsf T}$. Hence $MM^{\mathsf T}=\kappa'\mathrm{Id}$ with
  $\kappa'=c'/(c\lvert\det M\rvert)>0$.
- Taking determinants gives $\kappa'=\lvert\det M\rvert$, so $U:=M/\sqrt{\kappa'}\in O(2)$. $\square$

As a consistency check, this forces $c'=c\lvert\det M\rvert^2$, matching the scaling $\mathcal I(\lambda K)=\lambda^4\mathcal I(K)$.

**Normalization question.** None is needed, so the issue "is it the same for both bodies?" does not arise. Only the following
are used:
- both inertia matrices are scalar, with possibly different scalars;
- both are taken about the centroid, which is $0$ for both bodies.

The paper's isotropic position (p. 101) also fixes $\lvert\det S\rvert=1$ in the isotropic map. That normalization plays no role
here.

**$l$-fold symmetry implies centred and isotropic (B17(b)), for $l\ge3$.**
- $R=R_{2\pi/l}$ fixes the centroid, and $1$ is not an eigenvalue of $R$, so the centroid is $0$.
- $\mathcal I(K)$ commutes with $R$. Two distinct eigenvalues would give $R$ a real eigenvector, which a rotation by
  $2\pi/l\in(0,\pi)$ does not have.

Correct. B16(c) supplies the hypothesis for every $K_p$.

**Reflections.** B is right that $U$ may be a reflection. But $K_p=\sigma K_p$ with $\sigma(x,y)=(x,-y)$. So a
reflection-dilation maps $K_p$ onto $K_q$ exactly when a rotation-dilation does: replace $U$ by $U\sigma$. The paper's sentence
"the only chance … is to use a combination of rotation and dilation" is therefore true as an existence statement. G4 is an
imprecision, not a gap. $r$ is invariant under both kinds of maps anyway (B18(i): the $l$-th coefficient becomes
$e^{-il\psi}\hat\rho(l)$ or $e^{-il\psi}\overline{\hat\rho(l)}$).

**B23** (within the family, affine equivalence means exact dilation).
- The reflection case reduces to a rotation because $\rho_p$ is even.
- Comparing $l$-th coefficients, $s'/2=\lambda e^{-il\psi}s/2$, forces $e^{-il\psi}=1$. Then $\psi\in\frac{2\pi}l\mathbb Z$ and
  $\rho_q=\frac{s'}s\rho_p$.
- The bound $\lvert s'/s-1\rvert\le\frac{16}3\kappa\max(s,s')^{3/2}$ follows from $1+m\ge1-\gamma/6$.

Correct. §8.3 relies on it.

---

## 7. The invariant $r$ and the final counting

- **Definition and invariance (B18(i)).** $r(K)=A_l(K)/a_0(K)$ is the amplitude of the $l$-th harmonic of $\rho_K$ divided by
  the mean. It is invariant under $x\mapsto\lambda Ux$ with $U\in O(2)$. Correct.
- **Continuity (B18(ii)).** $\lvert r(K)-r(K')\rvert\le\frac{2+r(K')}{a_0(K)}\lVert\rho_K-\rho_{K'}\rVert$. Checked:
  $r-r'=(A-A')/a_0+r'(a_0'-a_0)/a_0$, $\lvert A-A'\rvert\le2\lVert\cdot\rVert$, $\lvert a_0-a_0'\rvert\le\lVert\cdot\rVert$. With
  B9(c), $p\mapsto r(K_p)$ is continuous on $(0,s_0]\times J_0$, hence on $\mathcal C$.
- **Exact formula (B18(iii)).**
  - $\varphi_{s,\alpha}\in C_l'$ is a cosine series in frequencies $kl$, $k\ne1$. So the $l$-th harmonic of $\rho_{s,\alpha}$ is
    exactly $s\cos l\theta$, and $A_l=s$.
  - $a_0=1+m_{s,\alpha}$ with $\lvert m\rvert\le\lVert\varphi\rVert\le\frac43\kappa s^{3/2}\le\frac23\Gamma_0\le\frac\gamma6\le\frac1{24}$.
  - So $r=\frac s{1+m}=s\,(1+O(s^{3/2}))$, and $r\in[\frac{24}{25}s,\frac{24}{23}s]\subset[\frac s2,2s]$. Correct.
- **Counting (B20(iii)).** Pick $p_1\in\mathcal C$ with $s=s_1$ and $p_2\in\mathcal C$ with $s=s_2$; both exist because
  $\mathcal C$ meets both vertical sides. Then
  $$r(K_{p_1})\le\tfrac{24}{23}s_1\le2s_1<5s_1\le\tfrac{s_2}2\le\tfrac{24}{25}s_2\le r(K_{p_2})\qquad(s_2\ge10s_1).$$
  $r(\mathcal C)$ is an interval, being the continuous image of a connected set, so $r(\mathcal C)\supseteq[2s_1,5s_1]$.
  **The inequalities are correct.**
  - B's remark is also right: a ratio $s_2/s_1>25/23$ already gives an interval with nonempty interior.
  - The choice-free selection (the lexicographically least point of the compact set $r^{-1}(v)\cap\mathcal C$) is valid.
  - By B19(c), $v\mapsto[K_{p_v}]$ is injective, so there are continuum many affine classes.

---

## 8. What is and is not proved for P144-Q2

The question (p. 108, verbatim): "It is reasonable to expect that we have actually obtained a continuous in $s$, continuum-sized
family of pairwise affinely non-equivalent bodies here". The precise statement in NOTE §2 allows "or at least a connected set of
solutions".

### 8.1 Proved
The proofs depend on Lemma 2.3, checked in §2, and on Poincaré–Miranda.
- (a) For each $l=4k+1\ge5$ and each $\eta\in(0,\eta_0]$ there is a connected set $\mathcal C_\infty$ of parameters
  $p=(s,\alpha)$ with the following properties.
  - Its $s$-projection is exactly $(0,s_*(\eta)]$, and $\overline{\mathcal C_\infty}=\mathcal C_\infty\cup\{(0,\alpha_l)\}$.
  - Each $K_p$ is a convex, non-elliptic, not centrally symmetric body with $K_p^{D(p)}=\cos\alpha\,K_p$.
  - $p\mapsto\rho_p\in C(\mathbb S^1)$ is continuous, so $p\mapsto K_p$ is continuous in the Hausdorff metric.
- (b) $r$ is continuous on $\mathcal C_\infty$ and takes every value in $(0,s_*/2]$. Different values of $r$ give affinely
  non-equivalent bodies. **So the solutions fall into at least continuum many affine classes**, hence exactly continuum many.
  This goes beyond the paper, which proves only countably many: $s$-values differing by a factor $\ge10$. Novelty against
  later literature is for the literature role to decide.
- (c) For every $s_1<s_2\le s_*$ with $s_2\ge10s_1$ there is a continuum $\mathcal C\subset[s_1,s_2]\times[\alpha_l-\eta,\alpha_l+\eta]$
  of solutions meeting both vertical sides (Theorem B).

### 8.2 Not proved
- (a) **Continuity in $s$.** Neither a single-valued branch $s\mapsto\alpha(s)$ nor a continuous selection $s\mapsto K_s$ is
  proved. A continuum whose $s$-projection is an interval need not admit a continuous section, for example a
  topologist's-sine-type continuum. $\mathcal C$ might also contain vertical segments or several sheets.
- (b) **Pairwise non-equivalence for distinct $s$.** Only distinct values of $r$ are separated. By B23, two solutions are
  equivalent iff one is an exact dilate of the other, $\rho_q=\frac{s_q}{s_p}\rho_p$. R2 cannot rule this out for $s_p\ne s_q$.
- (c) **The selected family is not shown to be continuous.** The pairwise non-equivalent selection $\{K_{p_v}\}$ of Theorem B(iii)
  carries no continuity claim.

Constructor B states (a) and (b) correctly in §0 and §8. There is no overclaim.

### 8.3 A free strengthening (auditor's observation)
This is [proved] from B9, B18, B19 and B23, with the same inputs. It is not yet audited by a second person.

For $p\in\mathcal C_\infty$ put $N(p)=\rho_p/a_0(\rho_p)$, the radial function rescaled to mean $1$, and $\hat K_p=K[N(p)]=K_p/(1+m_p)$.
1. *Each $\hat K_p$ is a solution of the same kind.* $\hat K_p$ is a dilate of $K_p$. Since $(cK)^D=cK^D$, we get
   $\hat K_p^{D(p)}=\cos\alpha\,\hat K_p$. Convexity, non-ellipticity and non-central-symmetry are dilation-invariant.
2. *The family is connected.* $p\mapsto N(p)\in C(\mathbb S^1)$ is continuous, because $a_0\ge1-\gamma/6>0$ is continuous.
   So $\hat{\mathcal K}:=\{\hat K_p:p\in\mathcal C_\infty\}$ is connected in the Hausdorff metric. Its closure contains $B$, since
   $N(p)\to1$ as $s\to0$.
3. *Distinct members are pairwise affinely non-equivalent.* If $\hat K_p$ and $\hat K_q$ are affinely equivalent, so are $K_p$
   and $K_q$ (compose with dilations). By B23, $\rho_q=\frac{s_q}{s_p}\rho_p$, hence $N(q)=N(p)$ and $\hat K_q=\hat K_p$.
4. *Its cardinality is continuum.* $r(\hat K_p)=r(K_p)$ takes every value in $(0,s_*/2]$.

So **$\hat{\mathcal K}$ is a connected, continuum-sized set of pairwise affinely non-equivalent convex non-elliptic bodies, each
homothetic to one of its convex bodies of flotation, accumulating at the disc.** Compared with the paper's expectation, what is
missing is only that this connected set be parametrized continuously, i.e. that it contain a path (for instance one indexed by
$s$).
- By O4, uniqueness of the zero of $E(s,\cdot)$ near $\alpha_l$ for every small $s$ already makes $\alpha(s)$ continuous.
- Then $s\mapsto\hat K_{(s,\alpha(s))}$ is a continuous path whose distinct points are pairwise non-equivalent.
- Injectivity in $s$, which "pairwise non-equivalent for distinct $s$" literally requires, would additionally need, for example,
  strict monotonicity of $r(s)=s/(1+m(s))$. (M), second bullet, gives this.
- The numerics (§10) are consistent with all three statements.

---

## 9. Constructor B's list of gaps in the paper (§9 of B)

| item | auditor's assessment |
|---|---|
| G1 (contraction ball depends on $\alpha$) | Real, cosmetic. The paper states the uniformity ingredients ("$L(\alpha,l)$ stays bounded and $\gamma(\alpha)$ stays separated from 0") and works on "a small closed ball" (p. 106). B6 makes it explicit. |
| G2 (joint continuity in $(s,\alpha)$) | Not a gap in the paper's claims, since the paper only needs continuity in $\alpha$ at fixed $s$. It is needed for Q2. B8 supplies it, correctly. |
| G3 (local scaling bound, $\lVert(t^{-1}\rho)_\delta\rVert\le2$ unproved) | Real, minor. B3(d) and B4 repair it correctly. |
| G4 (reflections) | Imprecision only; see §6. Because $K_s$ is reflection-symmetric, the paper's conclusion holds literally as an existence statement. |
| G5 ("total size" undefined; $s/2\le$ ratio $\le2s$ unproved) | Real, minor. B18(iii) repairs it correctly for both the amplitude and the $L^2$ readings. |
| G6 ("one-parametric family") | Interpretive. The paper literally gives a family indexed by $s$, chosen by the intermediate value theorem, and makes no explicit continuity claim. B is right that no continuity is established, which is exactly Q2. |
| G7 (uniqueness of $t(\theta)$ for non-convex bodies) | Real, minor. B's §1.1 proof is correct. |

---

## 10. Numerical sanity checks [numerical — evidence only, used in no proof]

**Method** ($l=5$, double precision; numpy/scipy). The scratch code is not saved in the repository: this task allows writing only
this file.
- Cap areas use the polar formula $V(\theta,t)=\frac12\int_{\varphi_-}^{\varphi_+}\rho^2-\frac{t^2}2(\tan(\varphi_+-\theta)-\tan(\varphi_--\theta))$.
  The crossing angles $\varphi_\pm$ are found by Newton's method, and $\int\rho^2$ is computed exactly from the cosine series.
- $t(\theta)$ is found by Newton's method with $dV/dt=-$chord, on the fundamental domain $[0,\pi/l]$.
- $\rho_\delta$ is computed by the envelope formula. The boundary point is $te(\theta')+t'e(\theta')^\perp$, with polar angle
  $\theta'+\arctan(t'/t)$, inverted by Newton's method. This is valid when $t+t''>0$, which was checked in every run.
- The corrector is the paper's iteration $\varphi\leftarrow\varphi-S_\alpha PF_\alpha(1+s\cos5\theta+\varphi)$. It uses
  frequencies $\le120$ and 1280 angles, and $E$ is the $\cos5\theta$ coefficient.

**Validation of the flotation map.**
- Polar cap area vs. clipping a 200 000-gon: agreement within $2.7\cdot10^{-10}$.
- Envelope $\rho_\delta$ vs. brute-force $\min_{\theta'}t(\theta')/\cos(\theta'-\theta)$ over 40 000 angles: agreement within
  $4.3\cdot10^{-10}$.
- Disc: $\rho_\delta\equiv\cos\alpha$ to $2\cdot10^{-16}$.

**Results.**

| check | outcome |
|---|---|
| B1/B2 table of B's §10 ($l=5,9,13,21,101$) | reproduced to all printed digits ($\beta_l$, $\alpha_l$, $\mu_l'(\alpha_l)$, which equals the finite difference, $c_l$ attained at $m=2$, $\mu_0$) |
| quasi-differential remainder $\lVert F_\alpha(1+s\cos5\theta)-s\mu_5(\alpha)\cos5\theta\rVert$, $s=0.0025$ to $0.02$ | $\approx0.98s^2$, $1.48s^2$, $2.13s^2$ at $\alpha_l-0.02$, $\alpha_l$, $\alpha_l+0.02$. Consistent with, and better than, the $O(s^{3/2})$ of B3(a) |
| corrector, $s\le0.01$, $\lvert\alpha-\alpha_l\rvert\le0.03$ | converges. Observed contraction factor 0.05–0.46, growing with $s$ and with $\alpha$, because $\mu_{10}(\alpha)\approx0.079,0.048,0.025$ at $\alpha_l-0.03,\alpha_l,\alpha_l+0.03$. $\lVert\varphi_{s,\alpha}\rVert\approx8s^2,\ 20s^2,\ 55\text{–}61s^2$ |
| corrector, $s=0.02$, $\alpha=\alpha_l+0.03$ | **diverges** (contraction factor about $0.69$, then blow-up). This only illustrates that $s_0$ must be small relative to the window $\eta_0$ and to $c_l$, as in §2.5 |
| sign claims of B11 ($\eta=0.03$) | $E(s,\alpha_l-0.03)>0>E(s,\alpha_l+0.03)$ for $s=0.0025,0.005,0.01$ |
| size of $E-\mu_l s$ | at $\alpha_l$: $E(s,\alpha_l)\approx56s^3$, so the $s^2$ term vanishes at frequency $l$. At $\alpha_l\pm0.03$: $\lvert E-\mu_ls\rvert\le1.5s^2$ |
| monotonicity in $\alpha$ (relevant to Lemma (M)) | $E(s,\cdot)$ is strictly decreasing on a 13-point grid of $[\alpha_l-0.03,\alpha_l+0.03]$ for $s=0.0025,0.005,0.01$. Difference quotients divided by $s$ lie in $[-1.74,-1.09]$; compare $\mu_5'(\alpha_l)=-1.6526$ |
| zeros $\alpha^*(s)$ (Brent's method) | $\alpha^*-\alpha_l=2.1445\cdot10^{-4},\ 8.5820\cdot10^{-4},\ 3.4198\cdot10^{-3}$, i.e. $(\alpha^*-\alpha_l)/s^2=34.31,34.33,34.20\approx56/1.65$. This is far inside B11's bound $Cs^{1/2}$ |
| solution bodies at $\alpha^*(s)$ | homothety residual $\max\lvert\cos\alpha\,\rho-\rho_\delta\rvert\le6.4\cdot10^{-11}$. $K$ convex: $\min(\rho^2+2\rho'^2-\rho\rho'')=0.94,0.90,0.84$. $\min(t+t'')>0$. $r/s=1/(1+m)$ with $m\approx0.46s^2$–$0.52s^2$. $D\approx0.4059$–$0.4078$, $\lambda=\cos\alpha^*\approx0.145$–$0.148$ |

These numbers agree with every quantitative claim of constructor B, and they suggest the stronger picture that R2 cannot prove:
a unique zero $\alpha^*(s)=\alpha_l+34.3s^2+\dots$ (for $l=5$), $m=O(s^2)$, and $r$ increasing in $s$. That is evidence for both
bullets of Lemma (M) and for O4, not a proof.

---

## 11. Summary for the coordinator

- Verdict **VALID WITH FIXES**, with F1 and F2 (§1). Each is a one-line edit, and neither affects any proof.
- NOTE ledger: F1 (continuity) = B9 + B10, verified. F2 (affine maps are similarities) = B17, verified with no normalization
  needed (§6). F3 (the invariant) = B18, verified. F4 is proved in the R2 form "continuum many classes on a connected solution
  set" (§8.1). It may be upgraded to "connected continuum-sized set of pairwise non-equivalent bodies" via §8.3, after a second
  check.
- Still open for the full P144-Q2 ("continuous in $s$"): uniqueness of the zero of $E(s,\cdot)$ near $\alpha_l$ for small $s$
  (O4). The numerics support it.
