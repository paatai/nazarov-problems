# Blind reconstruction (level 1): Schwartz-convergent interpolation formula for supercritical pairs

Curated by Paata Ivanisvili

- **Role and level.** Blind reconstructor, **level 1** (only the statement of the claim was supplied).
- **Material consulted.** `targets/ROLES.md`; `problems/N163-schwartz-convergent-interpolation-formula-for-su/problem.tex`; the TeX source of A. Kulikov, F. Nazarov, M. Sodin, *Fourier uniqueness and non-uniqueness pairs*, arXiv:2306.14013, in `data/src/P138/` (cited as [KNS]); G. Cassese, J. P. G. Ramos, *On the regularity of Fourier interpolation formulas*, arXiv:2503.15733 (read from a scratch copy in `/tmp`, cited as [CR]); the literature on splitting of exact sequences of Fréchet spaces (Vogt, Vogt–Wagner, Meise–Vogt); Jaffard's lemma; Beurling's sampling theorem. No other file of `targets/schwartz-interpolation/` was opened.
- **Verdict (details in §7): INCONCLUSIVE (missing step), level 1.**
  - Proved here: the reductions; the equivalence of the claim with property (DN) of the quotient \(E/T(\mathcal S)\); two sufficient criteria (a two-level projection criterion and a Fredholm criterion), each with a complete proof; an exact, uniformly localized in-band reconstruction lemma for arbitrary separated nodes; an explicit candidate approximate inverse \(A\) with an exact algebraic error identity.
  - Shown here, as a sketch but in detail: the analytic estimates for this \(A\) reduce to a global (SG-type) pseudodifferential calculus. The mechanism is that at high level \(\sigma\) both the aliasing errors and the cross term between the two phase-space regions are damped by factors \(\kappa^{-\sigma}\) with \(\kappa>1\).
  - Not proved: an Egorov-type lemma for the power-type changes of variables \(x\mapsto|x|^p\) and \(\xi\mapsto|\xi|^q\) (Lemma E, §4.7), and the routine but unwritten bookkeeping of compact remainders, including a localized "essential" form of the KNS trace inequality. Together these are Lemma M (§6). If Lemma M holds, the claim follows by the Fredholm criterion.

---

## 1. Setting and conventions

\(\widehat f(\xi)=\int f(x)e^{-2\pi i x\xi}\,dx\), \(1<p,q<\infty\), \(1/p+1/q=1\). The sequences \(\Lambda=(\lambda_j)\) and \(M=(\mu_j)\) are increasing, two-sided and tend to \(\pm\infty\). The pair is *supercritical* if
\[
\limsup_{|j|\to\infty}|\lambda_j|^{p-1}(\lambda_{j+1}-\lambda_j)<\tfrac12,\qquad \limsup_{|j|\to\infty}|\mu_j|^{q-1}(\mu_{j+1}-\mu_j)<\tfrac12 .
\]
A pair is *separated* if \(\lambda_{j+1}-\lambda_j\ge c(1+\min(|\lambda_j|,|\lambda_{j+1}|))^{1-p}\), and similarly for \(M\) with \(q\) [KNS, Def. of \(p\)-separated sequences].

**Spaces.** For \(s>0\) let
\[
\|f\|_{s}^2:=\int(1+|x|)^{2ps}|f(x)|^2\,dx+\int(1+|\xi|)^{2qs}|\widehat f(\xi)|^2\,d\xi,\qquad H_s:=\{f\in L^2:\|f\|_s<\infty\}.
\]
This is KNS's \(\mathcal H_{s,p,q}\). Their definition reads "\(f\in H_{qs},\ \widehat f\in H_{ps}\)", which agrees with the norm above. The norm they then display, \(\|f\|_{H_{ps}}^2+\|\widehat f\|^2_{H_{qs}}\), has \(p\) and \(q\) swapped. The proofs in [KNS] (the lower bound, ending with \(\int|f|^2\max(K,|x|)^{2ps}+\int|\widehat f|^2\max(K,|\xi|)^{2qs}\), and the upper bound, which multiplies by \((1+|\upsilon|)^{2sp}\)) use the version above, which also matches the sampling weights.

Let \(\ell_s:=\ell^2(\Lambda\sqcup M;w_s)\) with \(w_s(\lambda)=(1+|\lambda|)^{(2s-1)p+1}\) and \(w_s(\mu)=(1+|\mu|)^{(2s-1)q+1}\). Let \(E:=\bigcap_s\ell_s\) with the norms \(\|x\|_s\), and \(Tf:=((f(\lambda))_\lambda,(\widehat f(\mu))_\mu)\). Put \(X_s:=T(H_s)\) and \(s_*:=1/\min(p,q)\).

**(F1)** \(\mathcal S=\bigcap_sH_s\), and the norms \(\|\cdot\|_s\) (\(s\to\infty\)) define the topology of \(\mathcal S\). Indeed \(Q^{\max(p,q)s}\subset H_s\subset Q^{\min(p,q)s}\) for the isotropic Shubin spaces \(Q^r\) (norm \(\|\langle x\rangle^r f\|+\|\langle D\rangle^rf\|\)), and \(\mathcal S=\bigcap_rQ^r\) topologically (Shubin, *Pseudodifferential operators and spectral theory*, §25). Also \(\mathcal S\cong s\), the space of rapidly decreasing sequences, via Hermite coefficients (Reed–Simon I, Thm. V.13).

---

## 2. Reductions (complete proofs)

**Lemma 2.1 (sub-pairs).** Let \(\Lambda'\subset\Lambda\) and \(M'\subset M\) have polynomially bounded counting functions. If the claim (with continuity of synthesis) holds for \((\Lambda',M')\), it holds for \((\Lambda,M)\).

*Proof.*
1. Let \(R':E(\Lambda',M')\to\mathcal S\) be the continuous synthesis map, \(R'x=\sum x_\gamma a'_\gamma\). Let \(\rho:E(\Lambda,M)\to E(\Lambda',M')\) be restriction; it is continuous because the weights are the same.
2. Put \(a_\gamma:=a'_\gamma\) for \(\gamma\in\Lambda'\sqcup M'\) and \(a_\gamma:=0\) otherwise. Then \(x\mapsto\sum x_\gamma a_\gamma=R'(\rho x)\) is continuous, and \(f=R'(T'f)=\sum f(\lambda)a_\lambda+\sum\widehat f(\mu)b_\mu\).
3. Absolute convergence. For a continuous seminorm \(\pi\) on \(\mathcal S\), continuity of \(R'\) gives \(\pi(a_\gamma)=\pi(R'\delta_\gamma)\le C\|\delta_\gamma\|_{s}=Cw_s(\gamma)^{1/2}\) for some \(s\). Hence \(\sum|x_\gamma|\pi(a_\gamma)\le C\|x\|_t(\sum_\gamma w_s(\gamma)/w_t(\gamma))^{1/2}<\infty\) for \(t\) large, by polynomial counting. \(\square\)

**Lemma 2.2 (separation).** Every supercritical pair contains a separated supercritical sub-pair [KNS, Claim "separation", §2]. Separated sequences have polynomial counting: \(\#\Lambda\cap[-R,R]\le C(1+R)^p\) and \(\#M\cap[-R,R]\le C(1+R)^q\), because consecutive points in \([-R,R]\) are at least \(c(1+R)^{1-p}\) apart.

*Consequence.* By Lemmas 2.1 and 2.2 we may and do assume from now on that \((\Lambda,M)\) is **separated** and supercritical.

**Facts from [KNS]** (separated supercritical pair, \(s\ge s_*\)):
- **(K1)** Theorem 2 ("stable uniqueness"): \(c_s\|f\|_s^2\le\|Tf\|_s^2\le C_s\|f\|_s^2\) for \(f\in\mathcal H\) (the middle term may be infinite).
- **(K2)** The remark after Theorem 2: if \(f\in\mathcal H\) and \(Tf\in\ell_s\), then \(f\in H_s\). Hence \(X_s\cap\ell_t=X_t\) for \(t\ge s\ge s_*\).
- **(K3)** Corollary 1: if \(f\in\mathcal H\) and \(Tf\in E\), then \(f\in\mathcal S\). Hence \(X_s\cap E=T(\mathcal S)\).
- **(K4)** Uniqueness: \(T\) is injective on \(\mathcal H\).

**Lemma 2.3 (structure).**
- (a) \(E\) is a nuclear Fréchet–Hilbert Köthe echelon space. Nuclearity follows from the Grothendieck–Pietsch criterion (Meise–Vogt, Prop. 28.16): \(\sum_\gamma w_s/w_t<\infty\) for \(t>s+\frac12\), by Lemma 2.2. \(E\) has (DN), because \(w_{(s_0+t)/2}=(w_{s_0}w_t)^{1/2}\) and Cauchy–Schwarz gives \(\|x\|_{(s_0+t)/2}^2\le\|x\|_{s_0}\|x\|_t\).
- (b) \(T:\mathcal S\to E\) is a topological isomorphism onto the closed subspace \(T(\mathcal S)=E\cap X_{s_*}\). This follows from (K1) at every level, (F1) and (K3): \(X_s\) is closed in \(\ell_s\) by (K1).
- (c) Let \(Q:=E/T(\mathcal S)\). It is a Fréchet–Hilbert space with quotient norms \(q_s([x])=\operatorname{dist}_{\ell_s}(x,X_s)\), since \(T(\mathcal S)\) is dense in \(X_s\). For \(s\ge s_*\), \(q_s\) is a norm, by (K3).

**Proposition 2.4 (equivalent forms).** For a separated supercritical pair the following are equivalent:
1. the claim (Schwartz \(a_\lambda,b_\mu\), reproduction with absolute convergence in \(\mathcal S\), and continuity of \(x\mapsto\sum x_\gamma a_\gamma\) from \(E\) to \(\mathcal S\));
2. \(T\) has a continuous linear left inverse \(R:E\to\mathcal S\);
3. \(T(\mathcal S)\) is complemented in \(E\).

*Proof.*
- (1)⇒(2): take \(R\) to be the synthesis map.
- (2)⇒(3): \(TR\) is a continuous projection onto \(T(\mathcal S)\).
- (3)⇒(2): \(R:=T^{-1}P\).
- (2)⇒(1): \(a_\gamma:=R\delta_\gamma\). Absolute convergence holds as in Lemma 2.1, and \(Rx=\sum x_\gamma R\delta_\gamma\) because finitely supported sequences are dense in \(E\). \(\square\)

This is also [CR, Cor. 4.2].

---

## 3. Abstract criteria

### 3.1 The (DN) criterion

The properties used are:
- (DN): \(\exists p\ \forall k\ \exists K,C:\ \|\cdot\|_k^2\le C\|\cdot\|_p\|\cdot\|_K\).
- (\(\Omega\)): \(\forall p\ \exists q\ \forall k\ \exists\theta\in(0,1),C:\ \|\cdot\|_q^{*}\le C(\|\cdot\|_p^{*})^{1-\theta}(\|\cdot\|_k^{*})^{\theta}\) (dual norms).

**Theorem 3.1 (splitting theorem).** If \(0\to F\to G\to Q\to0\) is an exact sequence of Fréchet–Hilbert spaces, \(Q\) has (DN) and \(F\) has (\(\Omega\)), then the sequence splits.
- References: Meise–Vogt, *Introduction to Functional Analysis* (Oxford 1997), Thm. 30.1; D. Vogt, *Interpolation of nuclear operators and a splitting theorem for exact sequences of Fréchet spaces*, Thm. 3.4.
- Nuclear case: D. Vogt, M. J. Wagner, *Charakterisierung der Quotientenräume von \(s\) und eine Vermutung von Martineau*, Studia Math. 67 (1980) 225–240.
- Survey: D. Vogt, *Operators between Fréchet spaces*, Thms. 6.1, 6.2, 6.4. Thm. 6.4 states that a nuclear Fréchet space has (DN) iff it is isomorphic to a subspace of \(s\).

\(\mathcal S\cong s\) has (\(\Omega\)) (Meise–Vogt §29: power series spaces of infinite type have (DN) and (\(\Omega\))).

**Corollary 3.2.** \(T(\mathcal S)\) is complemented in \(E\) if and only if \(Q=E/T(\mathcal S)\) has (DN).

*Proof.* (⇐) Apply Theorem 3.1 to \(0\to\mathcal S\xrightarrow{T}E\to Q\to0\). (⇒) \(Q\) is then isomorphic to a closed subspace of \(E\); (DN) passes to subspaces, and \(E\) has (DN) by Lemma 2.3(a). \(\square\)

### 3.2 Two-level projection criterion (complete proof)

**Proposition 3.3.** Assume there is \(s_0\ge s_*\) such that for every \(t\ge s_0\) there is a bounded projection \(\Pi_t\) of \(\ell_t\) onto \(X_t\) which extends to a bounded operator \(\widetilde\Pi_t\) on \(\ell_{s_0}\). Then \(Q\) has (DN), and hence the claim holds.

*Proof.*
1. Let \(t\ge s_0\) and \(s=(s_0+t)/2\). Then \(\widetilde\Pi_t=\mathrm{id}\) on \(X_{s_0}\), since \(X_t\) is dense in \(X_{s_0}\).
2. For \(x\in E\) put \(y=x-\Pi_tx\). Since \(\Pi_tx\in X_t\subset X_s\), we get \(q_s([x])\le\|y\|_s\le\|y\|_{s_0}^{1/2}\|y\|_t^{1/2}\) by log-convexity of the weights.
3. For every \(z\in X_t\), \(y=(I-\Pi_t)(x-z)\), so \(\|y\|_t\le(1+\|\Pi_t\|)q_t([x])\).
4. For every \(z\in X_{s_0}\), \(y=(I-\widetilde\Pi_t)(x-z)\), so \(\|y\|_{s_0}\le(1+\|\widetilde\Pi_t\|)q_{s_0}([x])\).
5. Hence \(q_s^2\le C_tq_{s_0}q_t\). Given \(k>s_0\), choose \(t=2k-s_0\); for \(k\le s_0\) the inequality is trivial. This is (DN) with \(p=s_0\). Conclude by Corollary 3.2. \(\square\)

For the orthogonal projection \(P_t\) this amounts to "downward boundedness": \(P_t\) extends boundedly to \(\ell_{s_0}\) for one fixed \(s_0\) and all \(t\). I could not prove this directly.

### 3.3 Fredholm criterion (complete proof; no splitting theory)

**Proposition 3.4.** Let \(s_*\le s_1<s_2<\dots\to\infty\). Let \(A:E\to\mathcal S\) be linear, and for every \(k\) let it extend to a bounded operator \(A_k:\ell_{s_k}\to H_{s_k}\) such that \(B_k:=A_kT\in B(H_{s_k})\) is Fredholm of index \(0\). For example, \(B_k=I+S_k+K_k\) with \(\|S_k\|<1\) and \(K_k\) compact. Then \(T\) has a continuous left inverse \(R:E\to\mathcal S\), so the claim holds.

*Proof.*
1. *Consistency.* \(A_l=A_k\) on \(\ell_{s_l}\) for \(l>k\), since both are continuous there and agree on the dense subspace \(E\). Hence \(B_l=B_k|_{H_{s_l}}\), and \(A:E\to\mathcal S\) is continuous.
2. *Kernels.* \(N_l=\ker B_l=N_k\cap H_{s_l}\subset N_k=\ker B_k\). The kernels are finite-dimensional and decreasing, so they stabilise: \(N_k=N\) for \(k\ge k_0\). Then \(N\subset\bigcap_kH_{s_k}=\mathcal S\). Let \(d=\dim N\); then \(\operatorname{codim}\operatorname{ran}B_k=d\) for \(k\ge k_0\).
3. *Finite-rank correction.*
   - \(T\) is injective (K4), so the coordinate functionals \(f\mapsto(Tf)_\gamma\) separate points of \(N\). Choose \(\gamma_1,\dots,\gamma_d\) whose functionals restrict to a basis of \(N^*\).
   - \(\operatorname{ran}B_{k_0}\) is closed of finite codimension and \(\mathcal S\) is dense in \(H_{s_{k_0}}\). Choose \(w_1,\dots,w_d\in\mathcal S\) spanning a complement \(W\) of \(\operatorname{ran}B_{k_0}\).
   - Put \(A'x:=Ax+\sum_ix_{\gamma_i}w_i\) and \(B'_k:=A'_kT=B_k+\text{(finite rank)}\).
4. *Injectivity.* Let \(B'_kf=0\) with \(k\ge k_0\). Then \(B_kf=-\sum(Tf)_{\gamma_i}w_i\). The left side lies in \(\operatorname{ran}B_k\subset\operatorname{ran}B_{k_0}\) and the right side lies in \(W\), so both vanish. Thus \(f\in N\) and \((Tf)_{\gamma_i}=0\) for all \(i\), which gives \(f=0\).
5. *Inversion.* \(B'_k\) is Fredholm of index \(0\) and injective, hence invertible on \(H_{s_k}\). The inverses are consistent because \(B'_l=B'_k|_{H_{s_l}}\). So \((B')^{-1}\) is a continuous automorphism of \(\mathcal S\).
6. Set \(R:=(B')^{-1}A'\). Then \(RTf=f\). \(\square\)

### 3.4 Why frames at every level are not enough; what is special here

For \(\mathcal D([0,2\pi])\) and Fourier coefficients one has two-sided frame bounds at every level, yet the range is not complemented: the quotient is \(\omega=\mathbb C^{\mathbb N}\), which has no continuous norm and hence no (DN).

In that example the regularising property fails: a function in \(H^s_0\) whose Fourier coefficients decay faster need not be in \(H^t_0\), because the boundary conditions intervene. Here (K2) does hold, so the quotient norms \(q_s\) are norms and the quotient spectrum is injective. I know of no abstract principle that upgrades "frames at every level + (K2)" to (DN).

My attempts to obtain (DN) directly, for instance by estimating \(P_t\) on \(\ell_{s_0}\), or the Gram/Jaffard route applied to the whole system, failed. The Gram approach fails because the \(\Lambda\)–\(M\) block of the Gram matrix is of Fourier type, not localized. So a genuinely analytic input is needed. §4 proposes one.

---

## 4. Analytic mechanism: exact in-band reconstruction plus high-level suppression of aliasing

### 4.1 Phase-space picture

Fix \(a<1\) such that \(|\lambda_j|^{p-1}(\lambda_{j+1}-\lambda_j)\le a/2\) and \(|\mu_j|^{q-1}(\mu_{j+1}-\mu_j)\le a/2\) for \(|j|\ge j_0\). Fix \(a<a'<1\) and constants
\[
1<c_{00}<c_0<c_1<c_2<c_3<1/a,\qquad b_i:=c_ia'/2 .
\]

- **Nyquist regions.** Near \(x\), the \(\Lambda\)-gaps are about \(\frac a2|x|^{1-p}\), so \(\Lambda\) resolves frequencies \(|\xi|<|x|^{p-1}/a\): this is the "\(\Lambda\)-region". Symmetrically, \(M\) resolves \(|x|<|\xi|^{q-1}/a\): the "\(M\)-region".
- **Covering.** \(a^q<1\) implies that the two regions cover a neighbourhood of infinity in phase space. Even the shrunken regions \(\{|\xi|<c_{00}|x|^{p-1}\}\) and \(\{|x|<c_{00}|\xi|^{q-1}\}\) cover it, since \(c_{00}^p>1\).
- **Aliasing.** Sampling on \(\Lambda\) aliases frequencies above the \(\Lambda\)-region down into it. In \(H_\sigma\), content at \((x,\xi)\) with \(|\xi|\ge c_1|x|^{p-1}\) carries weight \(\gtrsim c_1^{2q\sigma}|x|^{2p\sigma}\). Content placed by a reconstruction at frequencies \(\le c_0|x|^{p-1}\) carries weight \(\lesssim c_0^{2q\sigma}|x|^{2p\sigma}\). Hence aliasing errors are damped by \((c_0/c_1)^{q\sigma}\to0\) as \(\sigma\to\infty\). This is the only place where high levels help, and it is why the argument is not a "frame-at-each-level" argument.
- **Why exactness matters.** An approximate in-band scheme makes same-band errors. These are not damped, and near the critical curve they can be amplified by up to \(c^{q\sigma}\). So the in-band reconstruction must be *exact*.

**Coordinates.**
- Let \(N_\Lambda\) be smooth, odd and strictly increasing, with \(N_\Lambda(x)=\frac{2}{pa'}\operatorname{sign}(x)|x|^p\) for \(|x|\ge1\), so that \(N_\Lambda'(x)=\frac2{a'}|x|^{p-1}\) there.
- Put \(U:=N_\Lambda(\Lambda)\). For large \(|j|\),
  - \(u_{j+1}-u_j\le\frac2{a'}\max(|\lambda_j|,|\lambda_{j+1}|)^{p-1}(\lambda_{j+1}-\lambda_j)\);
  - \(u_{j+1}-u_j\ge\frac2{a'}\min(|\lambda_j|,|\lambda_{j+1}|)^{p-1}(\lambda_{j+1}-\lambda_j)\).
- Hence \(U\) is uniformly discrete (by separation) and \(\limsup(u_{j+1}-u_j)\le a/a'<1\), so the lower Beurling density satisfies \(D^-(U)\ge a'/a>c_3a'=2b_3\).
- The unitary \(V_\Lambda:L^2(dx)\to L^2(du)\) is \((V_\Lambda f)(u)=f(N_\Lambda^{-1}u)\,((N_\Lambda^{-1})'(u))^{1/2}\), so that \(f(\lambda)=(V_\Lambda f)(N_\Lambda\lambda)\,N_\Lambda'(\lambda)^{1/2}\).
- A \(u\)-frequency \(\eta\) corresponds to the local \(x\)-frequency \(\eta N_\Lambda'(x)\). The \(u\)-band \(|\eta|\le b_i\) therefore corresponds to \(|\xi|\le c_i|x|^{p-1}\).
- On the Fourier side we use \(N_M\) (with \(q\)), \(V_M\) and \(v=N_M(\xi)\). A \(v\)-band \(|\zeta|\le b_i\) corresponds to \(|x|\le c_i|\xi|^{q-1}\).

**Phase-space multipliers.**
- For a symbol \(\chi\) on the line: \(\Theta_\Lambda[\chi]:=V_\Lambda^{-1}\chi(D_u)V_\Lambda\) and \(\Theta_M[\chi]:=\mathcal F^{-1}V_M^{-1}\chi(D_v)V_M\mathcal F\).
- Fix even \(\theta^0,\theta\in C_c^\infty\) with values in \([0,1]\):
  - \(\theta^0=1\) on \([-b_{00},b_{00}]\) and \(\operatorname{supp}\theta^0\subset(-b_0,b_0)\);
  - \(\theta=1\) on \([-b_1,b_1]\) and \(\operatorname{supp}\theta\subset(-b_2,b_2)\).
- Write \(\Theta^0_\Lambda=\Theta_\Lambda[\theta^0]\) and \(\Theta_\Lambda=\Theta_\Lambda[\theta]\), and define \(\Theta^0_M,\Theta_M\) likewise.
- Since \(\theta=1\) on \(\operatorname{supp}\theta^0\), we have exactly \(\Theta^0_\Lambda\Theta_\Lambda=\Theta^0_\Lambda\) and \(\Theta^0_M\Theta_M=\Theta^0_M\).

### 4.2 Exact, uniformly localized in-band reconstruction (complete proof, modulo two cited theorems)

Let \(PW_B=\{F\in L^2:\operatorname{supp}\widehat F\subset[-B,B]\}\).

- **Beurling's sampling theorem.** If \(U\) is uniformly discrete and \(D^-(U)>2B\), then \(\sum_{u\in U}|F(u)|^2\ge \mathsf A\|F\|_2^2\) for all \(F\in PW_B\). References: A. Beurling, *Collected Works* vol. 2 (1989), "Balayage of Fourier–Stieltjes transforms" and "Interpolation for an interval in \(\mathbb R^1\)"; H. J. Landau, Acta Math. 117 (1967).
- **Jaffard's lemma.** Let \(\mathcal J_r=\{(A_{kl})_{k,l\in\mathbb Z}:\sup|A_{kl}|(1+|k-l|)^r<\infty\}\), \(r>1\). If \(A\in\mathcal J_r\) is invertible on \(\ell^2(\mathbb Z)\), then \(A^{-1}\in\mathcal J_r\). Reference: S. Jaffard, Ann. Inst. H. Poincaré Anal. Non Linéaire 7 (1990) 461–476, Prop. 3. Hence \(\mathcal J_\infty=\bigcap_r\mathcal J_r\) is inverse-closed.

**Lemma 4.2.** Let \(U\) be uniformly discrete with \(D^-(U)>2B\), and let \(0<b<B\). There are \(G_u\in PW_B\cap\mathcal S\) (\(u\in U\)) with
\[
\sup_{u\in U}\sup_{v}(1+|v-u|)^n|G_u^{(j)}(v)|<\infty\quad(\forall n,j),\qquad F=\sum_{u\in U}F(u)G_u\quad(\forall F\in PW_b),
\]
the series converging absolutely and uniformly. Consequently, for every \(\rho\), \(y\mapsto\sum y_uG_u\) is bounded from \(\ell^2(U,\langle u\rangle^{2\rho})\) to \(\{F:\langle v\rangle^\rho F^{(j)}\in L^2\ \forall j\}\), by Schur's test and Peetre's inequality. It also maps rapidly decreasing sequences continuously into \(\mathcal S\).

*Proof.*
1. *Choices.* Fix \(b<b'<B\) and \(D\ge\max(B+b',2b')\). Take \(\vartheta\in C_c^\infty(-B,B)\) with \(\vartheta=1\) on \([-b',b']\). Take \(\vartheta_1\in C_c^\infty(-b',b')\), even, with values in \([0,1]\) and \(\vartheta_1=1\) on \([-b,b]\).
2. *Synthesis map.* For \(c\in\ell^2(\mathbb Z)\) put \(F_c:=\frac1D\sum_kc_k\check\vartheta(\cdot-k/D)\in PW_B\); this is bounded.
   - By Poisson summation, \(F_{(G(k/D))_k}=G\) for every \(G\in PW_{b'}\), because \(D-b'\ge B\).
   - Also \(\|G\|_2^2=\frac1D\sum|G(k/D)|^2\) for \(G\in PW_{b'}\).
3. *The matrix \(\Theta\).* Define \((\Theta c)_k:=(\vartheta_1(D)F_c)(k/D)\).
   - Then \(\Theta_{kl}=\frac1D\check\vartheta_1((k-l)/D)\), a symmetric Toeplitz matrix in \(\mathcal J_\infty\).
   - Its symbol is \(\sum_m\vartheta_1(D(\tau+m))\in[0,1]\), the supports being disjoint since \(D\ge2b'\). So \(0\le\Theta\le I\).
   - \(F_{\Theta c}=\vartheta_1(D)F_c\in PW_{b'}\).
4. *The matrix \(\mathbb M\).* Define \(\mathbb M:\ell^2(\mathbb Z)\to\ell^2(U)\) by \((\mathbb Mc)_u=F_c(u)\).
   - \(\mathbb M\) is bounded, and \(\mathbb M^*\mathbb M\in\mathcal J_\infty\) because \(U\) is uniformly discrete and \(\check\vartheta\in\mathcal S\).
   - Let \(\mathcal N:=\Theta\mathbb M^*\mathbb M\Theta+(I-\Theta)^2\in\mathcal J_\infty\).
5. *Invertibility.* By Beurling's theorem applied to \(F_{\Theta c}\in PW_{B}\),
\[
\langle\mathcal Nc,c\rangle=\|\mathbb M\Theta c\|^2+\|(I-\Theta)c\|^2\ge \tfrac{\mathsf A}{D}\|\Theta c\|^2+\|(I-\Theta)c\|^2\ge\tfrac12\min(\tfrac{\mathsf A}D,1)\|c\|^2 .
\]
   So \(\mathcal N\) is invertible, and \(\mathcal N^{-1}\in\mathcal J_\infty\) by Jaffard's lemma.
6. *Reconstruction.* For \(F\in PW_b\) and \(c=(F(k/D))_k\) we have \(F_c=F\), \(\Theta c=c\) and \(\mathbb Mc=(F(u))_u\). Hence \(\mathcal Nc=\Theta\mathbb M^*(F(u))_u\), that is, \(c=\mathbb L(F(u))_u\) with \(\mathbb L:=\mathcal N^{-1}\Theta\mathbb M^*\) and \(|\mathbb L_{ku}|\le C_n(1+|k/D-u|)^{-n}\).
7. *Conclusion.* Put \(G_u:=\frac1D\sum_k\mathbb L_{ku}\check\vartheta(\cdot-k/D)\). These have the stated localization, and \(F=F_c=\sum_uF(u)G_u\). \(\square\)

**In-band reconstruction operators.**
- Apply Lemma 4.2 with \(U=N_\Lambda(\Lambda)\), \(b=b_2\), \(B=b_3\); this is admissible because \(D^-(U)>2b_3\). Put
\[
R_\Lambda y:=V_\Lambda^{-1}\Bigl(\sum_\lambda y_\lambda N'_\Lambda(\lambda)^{-1/2}G_{N_\Lambda(\lambda)}\Bigr).
\]
- *Exactness:* if \(V_\Lambda f\in PW_{b_2}\), then \(R_\Lambda T_\Lambda f=f\).
- Define \(R_M\) symmetrically on the Fourier side. It is exact if \(V_M\widehat f\in PW_{b_2}\).
- \(R_\Lambda\) and \(R_M\) map rapidly decreasing data continuously into \(\mathcal S\). Here \(V_\Lambda^{\pm1}\) preserve Schwartz functions, because \(N_\Lambda^{\pm1}\) are smooth with polynomially bounded derivatives and \(N_\Lambda'>0\).

### 4.3 The candidate approximate inverse and its exact error identity (complete)

Put \(S_\Lambda:=\Theta^0_\Lambda R_\Lambda\) and \(S_M:=\Theta^0_MR_M\), and for \(x=(x_\Lambda,x_M)\in E\) define
\[
Ax:=S_Mx_M+S_\Lambda\bigl(x_\Lambda-T_\Lambda S_Mx_M\bigr).
\]
\(A:E\to\mathcal S\) is continuous, as a composition of the continuous maps \(R_\Lambda,R_M:E(\cdot)\to\mathcal S\), the multipliers on \(\mathcal S\), and \(T\).

Define the aliasing operators
\[
\mathcal A_\Lambda:=\Theta^0_\Lambda R_\Lambda T_\Lambda(I-\Theta_\Lambda),\qquad \mathcal A_M:=\Theta^0_MR_MT_M(I-\Theta_M).
\]

- *First identity.* Since \(V_\Lambda\Theta_\Lambda f=\theta(D_u)V_\Lambda f\in PW_{b_2}\), exactness gives \(R_\Lambda T_\Lambda\Theta_\Lambda f=\Theta_\Lambda f\). With \(\Theta^0_\Lambda\Theta_\Lambda=\Theta^0_\Lambda\) this yields
\[
S_\Lambda T_\Lambda=\Theta^0_\Lambda+\mathcal A_\Lambda,\qquad S_MT_M=\Theta^0_M+\mathcal A_M .
\]
- *Second identity.* Substituting,
\[
AT=I-(I-\Theta^0_\Lambda)(I-\Theta^0_M)+\mathcal E,\qquad
\mathcal E:=(I-\Theta^0_\Lambda)\mathcal A_M+\mathcal A_\Lambda\,(I-\Theta^0_M-\mathcal A_M).\tag{4.1}
\]

### 4.4 Conditional conclusion (complete)

Suppose that for a sequence \(\sigma=s_k\to\infty\) the following hold on \(H_\sigma\):
- \(A\) extends boundedly \(\ell_\sigma\to H_\sigma\);
- \((I-\Theta^0_\Lambda)(I-\Theta^0_M)\) is compact;
- \(\|\mathcal E\|_{\mathrm{ess}}<1\).

Then \(AT=I+S+K\) with \(\|S\|<1\) and \(K\) compact, which is Fredholm of index \(0\). Proposition 3.4 then yields the claim.

By (4.1),
\[
\|\mathcal E\|_{\mathrm{ess}}\le\|I-\Theta^0_\Lambda\|_{\mathrm{ess}}\|\mathcal A_M\|_{\mathrm{ess}}+\|\mathcal A_\Lambda\|_{\mathrm{ess}}\bigl(\|I-\Theta^0_M\|_{\mathrm{ess}}+\|\mathcal A_M\|_{\mathrm{ess}}\bigr).
\]
So it suffices to have **Lemma M** (§6).

### 4.5 The aliasing estimate (M3): main-term computation

The computation below is done for integer \(m:=q\sigma\); for such \(\sigma\), \(p\sigma=(p-1)m\). Write \(\omega_\sigma(u):=(1+|N_\Lambda^{-1}u|)^{2p\sigma}\approx(\tfrac{pa'}2|u|)^{2\sigma}\). Then
\[
\|\langle x\rangle^{p\sigma}f\|_{L^2(dx)}=\|\omega_\sigma^{1/2}V_\Lambda f\|_{L^2(du)},\qquad
\textstyle\sum_\lambda w_\sigma(\lambda)|f(\lambda)|^2\approx\frac2{a'}\sum_{u\in U}\omega_\sigma(u)|V_\Lambda f(u)|^2 .
\]
Below, "\(\approx\)" and "\(\lesssim\)" hide factors \(1+o(1)\) as \(|x|\to\infty\), which do not affect essential norms, together with remainders that are compact on \(H_\sigma\). These remainders come from commutators of slowly varying weights with multipliers, from lower-order chain-rule terms, and from localization errors.

1. *Trace inequality.* KNS's trace inequality (the claim labelled `trace-claim-general`), localized as in their upper-bound proof, is applied in \(u\)-coordinates to \(G:=(I-\theta)(D_u)V_\Lambda f\), whose spectrum lies in \(|\eta|\ge b_1\). Let \(0<\delta'\le\min\text{gap}(U)\). Then
\[
\textstyle\sum_u\omega_\sigma(u)|G(u)|^2\lesssim\frac{C}{\delta'}\bigl[\|\omega_\sigma^{1/2}G\|^2+\delta'^{2m}\|\omega_\sigma^{1/2}G^{(m)}\|^2\bigr].
\]
2. *High-pass Bernstein inequality.* Since \(\widehat G\) vanishes on \([-b_1,b_1]\), \(\|\omega_\sigma^{1/2}G\|\lesssim(2\pi b_1)^{-m}\|\omega_\sigma^{1/2}G^{(m)}\|\).
3. *Chain rule.* \(\omega_\sigma^{1/2}\partial_u^m V_\Lambda f\approx(a'/2)^m V_\Lambda(\partial_x^mf)\), because \(\omega_\sigma^{1/2}N_\Lambda'^{-m}\approx(a'/2)^m\) by the identity \(p\sigma=(p-1)m\). Hence \(\|\omega_\sigma^{1/2}G^{(m)}\|\lesssim(\pi a')^m\||\xi|^{q\sigma}\widehat f\|\).
4. *Input estimate.* Combining 1–3,
\[
\|T_\Lambda(I-\Theta_\Lambda)f\|_{\ell_\sigma(\Lambda)}\lesssim C\delta'^{-1/2}\bigl[c_1^{-q\sigma}+(\pi a'\delta')^{q\sigma}\bigr]\|f\|_{\sigma}.
\]
5. *Output estimate.* For \(h=V_\Lambda^{-1}H\) with \(\widehat H\subset[-b_0,b_0]\), the band-limited Bernstein inequality and the chain rule give \(\||\xi|^{q\sigma}\widehat h\|\lesssim c_0^{q\sigma}\|\langle x\rangle^{p\sigma}h\|\). With Lemma 4.2 this yields
\[
\|\Theta^0_\Lambda R_\Lambda y\|_\sigma\lesssim C(1+c_0^{q\sigma})\|y\|_{\ell_\sigma(\Lambda)} .
\]
6. *Product.* Hence \(\|\mathcal A_\Lambda\|_{\mathrm{ess},H_\sigma}\le C'\bigl[(c_0/c_1)^{q\sigma}+(c_0\pi a'\delta')^{q\sigma}\bigr]\), which tends to \(0\) once \(\delta'<1/(c_0\pi a')\). The same holds for \(\mathcal A_M\).
7. *\(\sigma\)-independence of the constants.* \(C\) is KNS's absolute constant (for fixed \(\delta'\)). The localization constants of Lemma 4.2 enter only through the behaviour at infinity, where the weights are locally constant up to \(1+o(1)\).

The bookkeeping of the remainders in steps 1–3 and 5 has not been written out in full.

---

## 5. What is proved, unconditionally

1. Reduction to separated pairs; nuclearity; closed range; equivalence of the claim with complementedness of \(T(\mathcal S)\) in \(E\), and with (DN) of the quotient (§2, Cor. 3.2).
2. Two sufficient criteria with complete proofs: the two-level projection criterion (Prop. 3.3) and the Fredholm criterion (Prop. 3.4).
3. An exact, uniformly Schwartz-localized reconstruction formula for \(u\)-band-limited data on an arbitrary uniformly discrete set of density \(>2B\) (Lemma 4.2). This gives exact in-band reconstructions \(R_\Lambda\) and \(R_M\) for every separated supercritical pair.
4. A candidate \(A:E\to\mathcal S\) with the exact identity (4.1), and the conditional theorem: Lemma M implies the claim (§4.4).
5. The main-term computation for (M3) (§4.5).

No special case beyond those of [CR] (Theorem 1.3, small exponents; perturbed Radchenko–Viazovska nodes) is fully proved here.

---

## 6. The smallest missing step

**Lemma M (microlocal estimates; not proved).** For all sufficiently large \(\sigma\) in a sequence tending to infinity, with \(\kappa>1\) and \(C_0,C_1\) independent of \(\sigma\):
- **(M0)** \(\Theta^0_\Lambda,\Theta_\Lambda,\Theta^0_M,\Theta_M\) are bounded on \(H_\sigma\), and \(R_\Lambda,R_M\) are bounded \(\ell_\sigma\to H_\sigma\).
- **(M1)** \(\|I-\Theta^0_\Lambda\|_{\mathrm{ess},H_\sigma}+\|I-\Theta^0_M\|_{\mathrm{ess},H_\sigma}\le C_0\).
- **(M2)** \((I-\Theta^0_\Lambda)(I-\Theta^0_M)\) is compact on \(H_\sigma\).
- **(M3)** \(\|\mathcal A_\Lambda\|_{\mathrm{ess},H_\sigma}+\|\mathcal A_M\|_{\mathrm{ess},H_\sigma}\le C_1\kappa^{-\sigma}\).

**Why Lemma M should hold.**
- \(\Theta^0_\Lambda\) should be a pseudodifferential operator of the SG class \(S(1,g)\), with \(g=dx^2/\langle x\rangle^2+d\xi^2/\langle\xi\rangle^2\). Its principal symbol would be \(\theta^0(a'\xi/(2|x|^{p-1}))\), modulo \(\mathrm{Op}\,S(\langle x\rangle^{-1}\langle\xi\rangle^{-1},g)\).
- Similarly \(\Theta^0_M\) should have principal symbol \(\theta^0(a'x/(2|\xi|^{q-1}))\).
- Given this, (M1) follows from the essential-norm formula in the Weyl–Hörmander calculus, since \(H_\sigma\) is the Sobolev space attached to the weight \(\langle x\rangle^{p\sigma}+\langle\xi\rangle^{q\sigma}\).
- (M2) follows because the product symbol \((1-\theta^0_\Lambda)(1-\theta^0_M)\) vanishes off a compact set, using \(c_{00}^p>1\). Operators of order \(\langle x\rangle^{-1}\langle\xi\rangle^{-1}\) are compact on \(H_\sigma\).
- (M3) is §4.5.

**The step I could not verify.** The power-type change of variables \(x\mapsto|x|^p\) is not an SG diffeomorphism. So the claim that \(\Theta^0_\Lambda\) lies in this calculus is an Egorov-type statement that has to be proved. It is plausible, since in the relevant region \(|\xi|\approx|x|^{p-1}\) the Planck function \(\langle x\rangle^{-1}\langle\xi\rangle^{-1}\approx|x|^{-p}\to0\), but I did not prove it. (M2), the interaction between the two coordinate systems, is the genuinely new point.

**Equivalent abstract forms of the missing step.** Any of the following would also suffice:
- the downward boundedness of Prop. 3.3;
- an operator \(A\) as in Prop. 3.4;
- (DN) for \(E/T(\mathcal S)\).

---

## 7. Verdict

**INCONCLUSIVE (missing step) — level 1.**

The reductions, the abstract criteria, the in-band lemma and the algebraic construction are proved. The proof of the claim is complete *modulo Lemma M* (§6), whose only genuinely non-routine part is the microlocal partition property (M2), together with the \(\sigma\)-uniform essential-norm bounds (M1) and (M3) for the multipliers defined in the power-type coordinates. I found no evidence against the claim; the mechanism of §4.1 suggests that it is true.

*(Version 1. This file is updated incrementally; see below for later additions.)*
