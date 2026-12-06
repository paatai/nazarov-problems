# Paper audit #1: `paper/nodal-variance/main.tex`

## VERDICT: PASS WITH MINOR REVISIONS

**Paper.** "An $n^{7/2}$ bound for the variance of the number of nodal domains of random spherical harmonics", by Paata Ivanisvili, 12 pages.

**Audited files.**
- `main.tex`: sha256 `88924b5ed1d8a51d…`, 62 912 bytes, mtime 2026-12-06 10:17 UTC.
- `main.pdf`: sha256 `669fb3b33e07d9f1…`.

`AUDIT_paper_2.md` was not read. No git command with side effects was run.

**Summary.** No mathematical error was found.
- Every statement and proof was checked line by line.
- Every explicit constant was re-derived by hand and re-computed with independent code (§6 below).
- The theorem states exactly what is proved, and the quotation is verbatim.
- All post-audit fixes are incorporated.
- The references are accurate (checked against Crossref and arXiv).
- The writing rules are met, and the paper compiles cleanly.

The revisions below concern the wording of two "limits of the method" sentences, the precision of one literature sentence, three numerical misprints in the evidence section, the provenance of two "independent" numerical claims, and cosmetics. None of them affects a proof.

### Minor revisions (list)

1. **Overstated "limit of the method" (line 94 in §1.4; line 474 in Remark 8.1).**
   - *What is proved:* the paper's own majorant satisfies $V(n)\ge\frac1{2\pi}\nu^4\int_{-1}^1|P_n|\ge cn^{7/2}$.
   - *What is claimed:* "any argument that bounds the pivotal kernel termwise stops at the exponent $\frac72$" and "every argument that bounds $|J(\xi)J(\eta)K|$ termwise is limited to the exponent $\frac72$". This says more.
   - *The gap:* a lower bound for the exact termwise quantity $\int_0^1\iint|K|\cdot(\text{true pivotal two-point density})$ would need a lower bound on the density of pairs of pivotal critical points. The paper does not prove one.
   - *Suggested wording:* "The termwise majorant $V(n)$ is itself $\ge cn^{7/2}$, so this argument cannot give an exponent below $\frac72$; we expect the same for any bound that discards the signs of $J(\xi)J(\eta)K$."
2. **Literature sentence (line 94).** The sentence reads: "For fields with integrable correlations the variance is of volume order [BMM25], and a central limit theorem holds [BMM24]."
   - [BMM25, Theorem 3] gives $\operatorname{Var}N(R)=\sigma^2R^d+o(R^d)$ with $\sigma^2\ge0$. Strict positivity of $\sigma^2$ is their Question 1 and is known only for a restricted class. Their abstract does say "of volume order", loosely.
   - [BMM24] assumes "sufficient decay of correlations (e.g. the Bargmann–Fock field)". This is stronger than integrability (abstract checked on arXiv).
   - Suggested wording: "…the variance is $\sigma^2R^d+o(R^d)$ with an explicit $\sigma^2\ge0$ [BMM25, Theorem 3], and under faster decay of correlations a central limit theorem with volume-order scaling holds [BMM24]."
3. **Definition of $N$: abstract vs. §1.1.**
   - The abstract (line 47) says "Let $N(f_n)$ be the number of nodal domains".
   - §1.1 (line 55) defines $N(f_n)$ as the number of nodal *curves*, so that there are $N+1$ domains.
   - This is harmless: the variance is the same, and line 80 says "The same bounds hold for the number of nodal domains". But the abstract should match §1.1, for example: "Let $N(f_n)$ be the number of nodal lines of …; the number of nodal domains is $N(f_n)+1$."
4. **Framing of the quotation (line 57).** The lead-in says "The first paragraph of the introduction … describes what is known about the variance. We quote it…".
   - The quoted text is a verbatim *excerpt*: the 3rd–6th sentences of that paragraph. The first two sentences and the end of the paragraph are omitted, and the displayed formulas are set inline.
   - Suggested wording: "We quote the following passage from it (displayed formulas set inline, citation labels adapted)."
   - The words themselves are verbatim; see §2.2.
5. **Numerical misprint: plane-wave minimum (line 484).** The paper says "$\min s_\infty$ is $2.665\cdot10^{-6}$ on $[1,5]$".
   - In fact $s_\infty$ is increasing on $[1,5]$, and $s_\infty(1)=2.6425\cdot10^{-6}$ (50-digit mpmath).
   - Consistently, $s_n(1)\to2.6425\cdot10^{-6}$: the values are $2.6396\cdot10^{-6}$ for $n=100$, $2.6423\cdot10^{-6}$ for $n=400$, and $2.6425\cdot10^{-6}$ for $n=6400$.
   - The value $2.665\cdot10^{-6}$ is a grid artefact: in `targets/nodal-variance/code_A/nondeg_output_double.txt`, the first grid point lies slightly above $\rho=1$.
   - Replace it with $2.64\cdot10^{-6}$. This also removes an apparent inconsistency with "about $2.645\cdot10^{-6}$ for large $n$" two sentences earlier (that figure is fine as "about"; the exact large-$n$ value is $2.6425\cdot10^{-6}$).
6. **Numerical misprint: table (line 493).**
   - $V(5)/5^{7/2}=1.0704$, not 1.071. My quadrature converges to 1.07041 at three resolutions, and the constructor's own 80-digit run (`code_A/nondeg_mp_output.txt`) gives 1.0705. The value 1.071 comes from the less accurate double-precision run (1.0711).
   - Optional: line 486 gives $V(7)/7^4=0.264$, but the computed value is $0.26345$, which rounds to $0.263$.
7. **Provenance of the "independent" numerics (lines 486 and 498).** Two claims are affected:
   - "an independent computation reproduced the values for $n=3,10,20$";
   - "An independent implementation on the same grid size gave $\operatorname{Var}N/n^2=0.115\pm0.004,\ 0.124\pm0.006$ and $0.137\pm0.011$ at $n=20,40,80$".

   Neither appears in the project record (`targets/nodal-variance/`). The hostile audit's independent quadrature covered $n=3,10,40$ (`audit_hostile.md` §6.2), and its Monte Carlo covered only $n=6,10$. The only traces I found are scratch files on this VM, outside the repository:
   - `/tmp/nv_check/vcheck2.py`: computes $V$ for $n=3,10,20$.
   - `/tmp/nv_check/mc.py` with `mc20.txt`, `mc40.txt`, `mc80.txt`: these give $0.1147\pm0.0036$, $0.1240\pm0.0056$ and $0.1374\pm0.0112$.

   These numbers match the paper, and my own quadrature reproduces $V(20)/20^{7/2}=0.2990$. Archive these scripts and outputs with the project, or cite `audit_hostile.md` for $n=3,10,40$.
8. **Notation clash (line 109 vs. line 292).**
   - In (2.1), $\operatorname{Cov}(\cdot,\cdot)$ is the $3\times3$ cross-covariance: $B=\operatorname{Cov}(U_X(p),U_X(q))$.
   - In Proposition 5.2, $\Sigma_t:=\operatorname{Cov}(U_X(p),U_{X^t}(q))$ is the $6\times6$ covariance matrix of the concatenated vector.
   - Write, e.g., "$\Sigma_t$, the covariance matrix of the 6-vector $(U_X(p),U_{X^t}(q))$".
9. **Cosmetic (compilation).** The §3 title (line 132) triggers two hyperref warnings ("Token not allowed in a PDF string … removing `math shift'"). Use `\texorpdfstring{$N$}{N}`.
10. **Optional: Remark 3.7 (line 214).** The justification "because every closed curve separates" for $J\in\{-2,0,2\}$ is terse. The operative reason is the following: each saddle surgery is a band move that is compatible with the co-orientation of $\{f=0\}$ (the sign of $f$). On an orientable surface such a move either splits one curve or merges two, so it changes the count by exactly $\pm1$. The remark is explicitly not used, so this is optional.

---

## 1. Mathematics, checked line by line

### 1.1 §2: setting and standing facts F1–F6

- **(2.1).** $A=MM^T$, $B=M(p)M(q)^T$ and $S=A-B^TA^{-1}B$, with $\det\Sigma_1=\det A\cdot s_n$. (ND) is equivalent to $s_n>0$ on $(0,\pi\nu)$, which needs $D\ge6$ ✓.
- **F1.** $k''(0)=-P_n'(1)/\nu^2=-\frac12$, so $A=\operatorname{diag}(1,\frac12,\frac12)$ ✓. I also confirmed this numerically from the 3-D geometry.
- **F2.** The trace identity $\operatorname{tr}\nabla^2f=-f$ ✓.
  - Rotation multipliers $e^{2i\varphi},e^{3i\varphi},e^{i\varphi},e^{4i\varphi}$, hence $(a,b)$ is independent of $U_X(p)$ ✓.
  - Bochner with $\operatorname{Ric}=\nu^{-2}$: $\int|\nabla^2g|^2=(1-\nu^{-2})\int g^2$ ✓. Together with $|\nabla^2f|^2=f^2/2+2(a^2+b^2)$ this gives $\sigma_n^2=\frac18-\frac1{4\nu^2}$ ✓.
- **F3.** Antipodal parity ✓.
- **F4.** The first index of the eigenvalue $n(n+1)$ is $1+3+\dots+(2n-1)+1=n^2+1$. Courant then gives $\le n^2+1$ domains, so $N\le n^2$ and $\operatorname{Var}N\le n^4$ ✓.
- **F5.** $O(3)$-equivariance; $SO(3)$ acts irreducibly over $\mathbb R$ on $\mathcal H_n$ ✓.
- **F6.** $0$-homogeneity ✓.

### 1.2 §3: the discriminant and the BV structure of $N$

- **Lemma 3.1.**
  - $\Delta$ is the image of a rank-$(D-3)$ vector bundle over $\mathbb S^2$, hence closed and Lebesgue-null ✓.
  - Implicit function theorem: $\nabla c=Y(p(\xi))$ with $|Y|^2=K(p,p)=1$ ✓.
  - The compactness argument excluding other critical zeros ✓.
- **Lemma 3.2 (area formula).**
  - $(\sqrt2e_1Y,\sqrt2e_2Y,Y,b_j)$ is orthonormal by F1 ✓.
  - The block form of $DF$ and the Schur complement give $J_F=2|\det\nabla^2f_\xi(p)|$ ✓.
  - $F(p,\cdot)$ is an isometry onto $L_p$ ✓.
- **Corollary 3.3.** $|\det\nabla^2f_\xi|\le C_n|\xi|^2$, together with homogeneity ✓.
- **Lemma 3.4.** By (ND), $\mathcal W_2$ is a rank-$(D-6)$ bundle over the 4-manifold $\Omega$, so it has dimension $D-2$ and its image is $\mathcal H^{D-1}$-null ✓.
- **Lemma 3.5 (isotopy, with boundary).** The vector field $W$ is tangent to $\partial M$. The Hadamard-lemma argument ($h=rF$, so $u'=ru$) is correct ✓.
- **Lemma 3.6 (jumps).**
  - The Morse model at the antipodal pair: $g=f_{\xi_0}/k_0$ is even, and its Hessian is traceless and non-degenerate, hence indefinite ✓.
  - Hyperbola endpoints $(\pm a,\pm b)$ with $a=\sqrt{(\delta^2-\kappa)/2}$ and $b=\sqrt{(\delta^2+\kappa)/2}$ ✓.
  - The outside isotopy preserves the eight endpoint curves ✓.
  - Swapping the perfect matching on 4 vertices of a 2-regular multigraph changes the cycle count by at most one. Two swaps give $|J|\le2$ ✓.
  - The sign rule makes $J\mathbf v$ well defined ✓.
- **Lemma 3.8 (BV).**
  - Gauss–Green on the boxes $\mathcal U_\pm$ with outer normals $\mp\mathbf v$ ✓.
  - The cut-off removing $\Delta_{\rm sing}$: $\int|\nabla\varphi_\delta|\le\sum(2/r_i)\omega_D(2r_i)^D=2^{D+1}\omega_D\sum r_i^{D-1}<2^{D+1}\omega_D\delta$ ✓.
  - Dominated convergence ✓, and the mass bound ✓.

### 1.3 §4: the variance identity

- **Heat equation.** $\partial_tg_t=\partial_a\partial_bg_t$ for the Mehler kernel ✓.
- **Decay.** The exponent is $\ge(|x|^2+|y|^2)/(2(1+t))$, since $a^2-2tab+b^2\ge(1-t)(a^2+b^2)$ ✓. This justifies differentiating under the integral ✓.
- **Integration by parts.** Uses Lemma 3.8 with a cut-off $\chi_R$, the growth $|\nabla N|(B_R)\le C_nR^{D-1}$, and Fubini ✓. Since $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=K(p(\xi),p(\eta))$, the integrand is independent of the choice of $p(\xi)$ ✓.
- **Mehler.** $\Phi=\sum t^k\|\Pi_kN\|^2$, so $\Phi'\ge0$, and $\int_0^1\Phi'=\Phi(1)-\Phi(0)=\operatorname{Var}N$ ✓.
- **Proposition 4.3.**
  - $\Pi_2N=\frac12\sum m_{ij}(x_ix_j-\delta_{ij})$ ✓.
  - $m$ commutes with the irreducible $\varrho$, so $m=cI$, and $\operatorname{tr}m=0$ by $0$-homogeneity ✓.
  - Odd chaoses vanish by evenness ✓.
  - The credit to [GMPPS25, Corollary 2.18] is exact (see §3).

### 1.4 §5: the two-point bound and Theorem 1.1(iii)

- **Lemma 5.1.** Linear coarea with Jacobian $\sqrt{\det TT^*}$, plus continuity in $y$ and a monotone class argument ✓.
- **Proposition 5.2.**
  - $\sum_{C_0(\xi)}\sum_{C_0(\eta)}|K|=4|K(p(\xi),p(\eta))|$ ✓.
  - Two applications of (3.1) give the factor 4 ✓, and $\sqrt{\det TT^*}=\det A=\frac14$ ✓. The total constant is $\frac14\cdot4\cdot\frac14=\frac14$ ✓.
  - $\Sigma_t=t\Sigma_1+(1-t)(A\oplus A)>0$ for $t<1$ ✓.
- **Lemma 5.3.**
  - Conditioning shrinks covariance (PSD order); conditional means are 0 ✓.
  - $\mathbb E|Z|^4=(\operatorname{tr}C)^2+2\operatorname{tr}C^2\le8\sigma^4$ ✓. Cauchy–Schwarz and $\sigma_n^2\le\frac18$ then give $\le\frac18$ ✓.
- **Lemma 5.4.**
  - The Schur complement gives $\det\Sigma_t=\det A\det((1-t^2)A+t^2S)$ ✓.
  - Minkowski's inequality, with the proof via $\prod(1+\mu_i)^{1/3}\ge1+\prod\mu_i^{1/3}$ (Hölder) ✓.
  - $\frac{d}{dt}\frac{t}{\alpha\sqrt{\alpha+(\beta-\alpha)t^2}}=(\alpha+(\beta-\alpha)t^2)^{-3/2}$ ✓.
  - Result: $(\det A)^{-5/6}s^{-1/6}=2^{5/3}s^{-1/6}$ ✓.
- **Assembly.**
  - $\operatorname{Var}N\le4\int\!\!\iint|K|\gamma_t=\int\!\!\iint|K|p_t\le\frac{1}{8(2\pi)^3}\iint|K|\cdot2^{5/3}s_n^{-1/6}$ ✓.
  - $\iint F(d)\,dA\,dA=8\pi^2\nu^4\int_0^\pi F(\nu\theta)\sin\theta\,d\theta$, so $\frac{2^{5/3}}{64\pi^3}\cdot8\pi^2=\frac{2^{5/3}}{8\pi}$, matching (1.1) ✓.
  - Finiteness: the integrand is $O(\theta^{-2/3})$ at both ends (Corollary 6.5 and the symmetry) ✓.

### 1.5 §6: uniform non-degeneracy

- **Lemma 6.1 (block structure).**
  - $s_n=\det G_4\cdot(1-g^2)$ with $g=2\tilde q=P_n'(\cos\theta)/P_n'(1)$.
  - **Independently verified:** I built the $6\times6$ covariance directly from the 3-D geometry, with the frame at $q$ deliberately rotated by $0.37$ rad, in 60-digit arithmetic. Its determinant ratio agrees with the block formula to full working precision for $n\in\{3,4,7,20,100\}$ and $\rho\in\{0.01,0.3,2,5,11\}$. I also confirmed $s_n(\pi\nu-\rho)=s_n(\rho)$.
- **Lemma 6.2.** $1-g^2\ge\rho^2/21$ on $(0,\sqrt6]$. The numerical minimum ratio is $2.7187$, at $n=3$, $\rho=\sqrt6$ (the paper says 2.72) ✓.
- **Lemma 6.3.** $D_4(n)=(\lambda-2)^2(\lambda-6)/(512\lambda^3)$, and $D_4(3)=25/36864=(5/192)^2$ exactly ✓. $D_4$ is increasing in $n$ ✓.
- **Lemma 6.4.**
  - The divided-difference map is triangular with determinant $\rho^{-4}$, so $\det G_4=\rho^8V(\rho)^2$ and $V(0)=\sqrt{D_4}/12$ ✓.
  - Hermite–Genocchi: $\int_{\Sigma_2}\tau_2=\frac16$ and $\int_{\Sigma_3}(\tau_2+\tau_3)=\frac1{12}$ ✓.
  - The wedge-product perturbation gives $\frac{\rho}{48\sqrt2}+\frac{\rho}{72\sqrt2}=\frac{5\rho}{144\sqrt2}$ ✓.
  - This is $\le\sqrt{D_4(3)}/24$ if and only if $\rho\le\sqrt2/32=0.044194$, and $\rho_1=0.0441$ is below that ✓.
- **Corollary 6.5.** $c_1=D_4(3)/(576\cdot21)=25/445906944=5.6066\cdot10^{-8}$ ✓. The numerical minimum of $s_n/(c_1\rho^{10})$ is $17.49$ (the paper says 17.5) ✓.
- **Lemma 6.6 (far range).**
  - Sonin energy: $E'=-u'^2Q'/Q^2\ge0$ on $(0,\frac\pi2]$ ✓. Wallis gives $E(\frac\pi2)\le2/(\pi(n-1))$ in both parity cases ✓.
  - $a=\nu/((n-1)\rho)\le\sqrt{20}/(3\rho)$, with $\sqrt{20}/3=1.4907120$ ✓.
  - $|k'|\le\sqrt a\,(\sqrt{81/80}+\pi/80)=\sqrt a\,(1.006231+0.039270)\le1.0456\sqrt a$ ✓.
  - $|k''|\le|k|+\frac{\pi}{2\rho}|k'|\le1.04106\sqrt a$ ✓, and $|\tilde q|=|k'|/(\nu\sin\theta)\le0.04106\sqrt a$ ✓.
  - $\beta=\|A^{-1/2}BA^{-1/2}\|_F^2=k^2+4k'^2+4k''^2+4\tilde q^2$ ✓.
  - Coefficient: $1+4(1.0456^2+1.0411^2+0.0411^2)=9.71543\le9.7155$, and $9.7155\times1.490712=14.483\le14.49$ ✓.
  - $\prod(1-\mu_i)\ge1-\sum\mu_i$ ✓.
  - Numerically, $\max\rho\beta=5.000$ on $[40,\pi\nu/2]$ for $n\in[26,199]\cup\{300,500,1000,3000\}$, and $\min s_n=0.2206\ge0.1594$ there ✓.
- **Lemma 6.7.** The spectral-symbol argument: $G$ is entire, and at $\varphi=\frac\pi2+iy$ the term $e^{\rho\sinh y}$ dominates $O(e^y)$ ✓.
- **Lemma 6.8.** Mehler–Heine [Sz75, Theorem 8.1.1] and Weierstrass give convergence of $k,k',k''$; also $\nu\sin(\rho/\nu)\to\rho$, so $\tilde q$ converges ✓.
- **Proposition 6.9.** Correct. It is correctly flagged as non-effective.

### 1.6 §7: Theorem 1.1(i) and (ii)

The paper uses the symmetric form $\frac{2^{5/3}}{4\pi}\nu^4\int_0^{\pi/2}$ and splits the integral at $\rho_1$ and $R$ (lines 455–461).
- **Piece $\rho\le\rho_1$.** $\nu^4\int_0^{\rho_1/\nu}(c_1\nu^{10}\theta^{10})^{-1/6}\theta\,d\theta=3c_1^{-1/6}\rho_1^{1/3}\nu^2=17.132\,\nu^2\le17.2\,\nu^2$ ✓.
- **Piece $[\rho_1,R]$.** At most $c(R)^{-1/6}R^2\nu^2/2$ ✓.
- **Piece $[R,\pi\nu/2]$.**
  - $s_n^{-1/6}\le4^{1/6}(1-14.49/R)^{-1/6}$ ✓.
  - Cauchy–Schwarz with $\int_0^1P_n^2=\frac1{2n+1}$ gives $\int_0^1|P_n|\le(2n+1)^{-1/2}$ ✓.
  - $\nu^4/\sqrt{2n+1}\le(n+\frac12)^{7/2}/\sqrt2$ ✓, and $\frac{2^{5/3}}{4\pi}\cdot\frac{4^{1/6}}{\sqrt2}=\frac1{\pi\sqrt2}$ ✓.
- **Constants.**
  - $R=40$: $(1-14.49/40)^{-1/6}=1.077850<1.078$, and $1.078/(\pi\sqrt2)=0.242635\le0.2427$ ✓.
  - For $n<n_0$, $n^4\le n_0^{1/2}n^{7/2}$ ✓.
  - Letting $n\to\infty$ and then $R\to\infty$ gives the $\limsup$ constant $1/(\pi\sqrt2)=0.225079$ ✓.

### 1.7 §8: remarks

- **Remark 8.1.** The lower bound $V(n)\ge\frac{2^{5/3}2^{1/3}}{8\pi}\nu^4\int|P_n|=\frac1{2\pi}\nu^4\int|P_n|$ ✓.
- **The limit constant.** $\frac1{2\pi}(\frac2\pi)^{3/2}\int_0^\pi\sqrt{\sin\theta}\,d\theta=0.193722$ ✓. Derivation: Laplace–Heine [Sz75, Theorem 8.21.13], the average of $|\cos|$ is $2/\pi$, and $s_n\to\frac14$ in the far range. The inference "every termwise argument …" is overstated; see revision 1.
- **Remark 8.2.** Correct.

---

## 2. Theorem vs. proof; the quotation

### 2.1 The theorem states exactly what is proved

- **(i)** "absolute $C$, every $n\ge1$". Proved in §7: $n\ge n_0$ via (iii) and Proposition 6.9 with $R=40$; $n<n_0$ via F4. The non-effectiveness of $C$ is stated (line 80 and the abstract) ✓.
- **(ii)** $\limsup\le1/(\pi\sqrt2)$ ✓.
- **(iii)** Hypotheses $n\ge3$ and (ND), stated as non-degeneracy of the 6-vector for $q\ne\pm p$, which is equivalent to $s_n>0$ on $(0,\pi\nu)$. The bound (1.1) is exactly what §5 gives, and finiteness is proved. "There is an absolute $n_0$ such that (ND) holds for $n\ge n_0$" is Proposition 6.9 ✓.
- "The same bounds hold for the number of nodal domains": domains $=N+1$ ✓.
- The numerics are labelled "evidence only" throughout ✓.
- Nothing stronger than what is proved is claimed, apart from the heuristic sentences in revision 1.

### 2.2 The quotation (lines 59–61)

- Compared word for word with `data/src/P127/variance-final-June2020.tex`, lines 163–177 (the NS20 arXiv source).
- Verbatim from "A beautiful Bogomolny-Schmit heuristics" to "The purpose of this paper is to prove the lower bound." It starts and ends at sentence boundaries.
- The two displayed formulas are set inline, and the labels [BS] and [NS1, Remark 1.2] are adapted to \cite{BS02} and \cite[Remark 1.2]{NS09}, as the lead-in says ✓.
- Only the lead-in "the first paragraph … We quote it" should say "passage" (revision 4).
- Related claims, checked in `data/src/P040/main.tex`:
  - [NS09, Theorem 1.1] (concentration) ✓.
  - [NS09, Remark 1.2] ($c(\varepsilon)\simeq\varepsilon^{15}$) ✓.
  - [NS09, Remark 1.3] (prediction of order $n^2$) ✓.

---

## 3. References

| Key | Checked against | Result |
|---|---|---|
| BMM22 | Crossref 10.2140/pmp.2022.3.105; arXiv 1908.10708 (PDF) | ✓ PMP 3(1) 105–144. "Variance at least of order $R^3$ for the RPW at certain levels" matches the abstract. "The exponent $4-2/15$ is also quoted for spherical harmonics" matches the text: "Var$(N_{LS}(D_R,0))<cR^{4-2/15}$ in the case of random spherical harmonics". |
| BMM24 | Crossref 10.1214/23-aop1672; arXiv 2205.09085 | ✓ AoP 52(3) 882–922. The content claim needs qualifying (revision 2). |
| BMM25 | Crossref 10.1214/23-AIHP1430; arXiv 2303.07823; local TeX | ✓ AIHP 61(1) 713–745. Theorem 2 is the variance formula (the derivative of $t\mapsto\mathbb E[NN^t]$ against pivotal measures). Theorem 4 is $\operatorname{Var}\le cR^d\int_{\Lambda_{2R}}\widetilde K$. Corollary 2 is $R^{(3d+1)/2}$ for monochromatic waves. "$R^{7/2}$ improves $R^{4-1/8}$ [pri20]" and the credit to H. Vanneuville (acknowledgments) are both as cited. |
| BMR20 | Crossref 10.1214/20-aop1438; arXiv 1811.08169 | ✓ AoP 48(6) 2845–2893. |
| BS02 | Crossref 10.1103/PhysRevLett.88.114102 | ✓ PRL 88(11) 114102. |
| dB05 | arXiv math/0502036 | ✓ C. de Boor, "Divided differences", Surv. Approx. Theory 1 (2005) 46–69. |
| GMPPS25 | arXiv 2512.17076 (full HTML) | ✓ Authors Gass, Marinucci, Peccati, Pistolato, Stecconi; title correct. **Corollary 2.18:** if $L$ is an irreducible real representation of a compact group and $E$ is $L$-invariant, $0$-homogeneous and in $L^2$, then $E[1]=E[2]=0$. This is exactly what is used (lines 91, 263). GMPPS gives chaos cancellations, not upper bounds, for Betti numbers, so it does not conflict with "no bound better than $n^{4-2/15}$". |
| HPA95 | Crossref 10.1214/aop/1176988392 | ✓ AoP 23(1) 400–419. |
| LP26 | Crossref 10.1214/25-AIHP1574; arXiv 2012.10302 | ✓ Crossref author "Lakshmi Priya M.E."; journal title "Concentration for the nodal component count of Gaussian Laplace eigenfunctions" (the arXiv title omits "the"); AIHP 62(3) 1926–1968 (2026). |
| McA26 | arXiv 2601.04002 (full HTML) | ✓ Author and title correct. The paraphrase "the covariance formula of [BMR20] is proved on general manifolds … may offer a route to limit theorems … on manifolds" matches §2.5 ("Further extensions"). |
| NS09 | Crossref 10.1353/ajm.0.0070; local TeX P040 | ✓ AJM 131(5) 1337–1357. |
| NS20 | Crossref 10.1063/5.0018588; arXiv 2006.07730; local TeX P127 | ✓ JMP 61(12) 123302. |
| AT07, Cha14, CH53, EG92, Fed69, Jan97, Mil63, Sz75 | Standard monographs | ✓ Bibliographic data standard. Cited loci used appropriately: Federer §3.2 / Evans–Gariepy Ch. 3 (area formula); Courant–Hilbert Ch. VI §6; Milnor Lemma 2.2; Szegő Theorem 8.1.1, §4.24 and Theorem 8.21.13. |

All 20 cited keys are used, and every `\cite` resolves; there are no undefined citations in the log.

---

## 4. Post-audit fixes and writing rules

The post-audit fixes (`constructor_A.md`, "Post-audit fixes") are all incorporated:

| Fix | Where | Status |
|---|---|---|
| Correct BMM statement | Line 83: [BMM25, Theorem 4] with $\widetilde K$ and $\Lambda_{2R}$; Corollary 2; Theorem 2 for the derivative identity (line 85) | ✓ |
| Topological covariance formula credited to Beliaev–Muirhead–Rivera | Line 85 ("deduced from the covariance formula … of Beliaev, Muirhead and Rivera [BMR20]"); line 87 | ✓ |
| Proposition C cited as known (arXiv:2512.17076) | Line 91 and line 263 ([GMPPS25, Corollary 2.18]); the proof is kept "for completeness" | ✓ |
| $C$ non-effective | Abstract; line 80; proof of Proposition 6.9 ("This choice is not effective") | ✓ |
| Neutral framing as a spherical adaptation | Abstract ("The proof adapts to the sphere the method…"); line 91 ("an expert will regard Theorem 1.1 as the expected outcome … Our contribution is a complete proof in this setting"). No "not a transcription", "novel" or "first". | ✓ |

The hostile audit's optional recommendations R1–R3 are also in:
- R1: $J\in\{-2,0,2\}$ is Remark 3.7.
- R2: Remark 4.2 states the classical identity in interpolation form, $\operatorname{Var}F=\int_0^1\mathbb E\langle\nabla F(X),\nabla F(X^t)\rangle dt$. This is equivalent to the semigroup form via $t=e^{-s}$.
- R3: the conditional status of $V(n)$ for $n<n_0$ is in Theorem 1.1(iii) and line 80.

The hostile audit's Fixes 1–4 coincide with the five rows of the table above.

Writing rules:
- The only author is `\author{Paata Ivanisvili}`; the PDF metadata author is the same, and creator and producer are blank. There is no address, email or `\thanks`.
- Company or product names appear in exactly one place, the acknowledgment line "This work was done with Grok Bot and Cursor agents." This was checked in the TeX and in pdftotext output of the PDF.

---

## 5. Compilation

- Command: `cp -r paper/nodal-variance /tmp/audit1_compile/`, then `latexmk -pdf main.tex`.
- Result: success, **12 pages**.
- No errors, no undefined references or citations, and no overfull or underfull boxes.
- Only two warnings, both cosmetic: hyperref "math shift" from the §3 title at line 132 (revision 9).
- The compiled copy's `main.tex` is byte-identical to the repository version, and the pdftotext output of the rebuilt PDF is identical to that of the shipped `main.pdf`.

---

## 6. Independent numerics (auditor #1)

The scripts are in `/tmp/audit1/`: `indep_sn.py`, `lemma_consts.py`, `vn_table.py`, `vn_conv.py`, `rpw_check.py` and `xref.py`.

**How $s_n$ is computed.** Directly from the $6\times6$ geometric covariance; this is independent of Lemma 6.1.

**How $V(n)$ is computed.**
- I use the symmetric form $2\int_0^{\pi/2}$.
- Near part: substitute $\theta=\theta_aw^3$ with $\theta_a=3/\nu$, use 80–240 Gauss–Legendre nodes, and evaluate in mpmath with adaptive precision of $30+12\log_{10}(1/\rho)$ digits.
- Far part: composite 8-point Gauss–Legendre with $\max(2000,40n)$ panels, in double precision.
- Convergence was checked for $n=5$ and $n=7$.

| Quantity | Paper | Auditor #1 | |
|---|---|---|---|
| $D_4(3)$; $c_1$ | $25/36864$; $25/445906944$ | exact match | ✓ |
| $\sqrt2/32$ vs. $\rho_1$ | $\ge0.0441$ | $0.044194$ | ✓ |
| $3c_1^{-1/6}\rho_1^{1/3}$ (line 457) | $\le17.2$ | $17.132$ | ✓ |
| Lemma 6.2: min ratio | 2.72 | 2.7187 | ✓ |
| Corollary 6.5: min ratio | 17.5 | 17.494 | ✓ |
| Lemma 6.6: coefficient; $\times\sqrt{20}/3$ | 9.7155; 14.49 | 9.71543; 14.483 | ✓ |
| Lemma 6.6: $\max\rho\beta$ | 5.0 | 5.000 | ✓ |
| §7: $(1-14.49/40)^{-1/6}$; $1.078/(\pi\sqrt2)$ | $<1.078$; $\le0.2427$ | 1.077850; 0.242635 | ✓ |
| Limit constant (Remark 8.1) | 0.1937 | 0.193722 | ✓ |
| (ND): $\min s_n/\min(\rho,1)^{10}$ on $[0.0441,3]$, for $n=3$, $10$, large | $8.11\cdot10^{-7}$; $2.38\cdot10^{-6}$; ≈$2.645\cdot10^{-6}$ | $8.11\cdot10^{-7}$; $2.382\cdot10^{-6}$; $2.645\cdot10^{-6}$ ($n=800$) | ✓ |
| (ND): $\min s_n$ on $[3,\pi\nu/2]$, same $n$ | 0.0102; 0.0212; ≈0.0227 | 0.01024; 0.02125; 0.02266 | ✓ |
| Plane wave: $\min s_\infty$ on $[1,5]$, $[5,20]$, $[20,60]$, $[60,200]$ | $2.665\cdot10^{-6}$; 0.136; 0.213; 0.237 | **$2.6425\cdot10^{-6}$**; 0.1361; 0.2128; 0.2369 | revision 5 |
| $V(n)/n^{7/2}$ for $n=3,5,10,20,40,80,160$ | 2.487, **1.071**, 0.483, 0.299, 0.234, 0.210, 0.200 | 2.4867, **1.0704**, 0.4832, 0.2990, 0.2341, 0.2099, 0.2004 | revision 6 for $n=5$ |
| $V(3)$ | ≈116 | 116.29 | ✓ |
| $V(n)/n^4$ for $n=4,6,7,8,9$ | 0.748, 0.343, 0.264, 0.213, 0.178 | 0.7479, 0.3427, 0.26345, 0.2127, 0.1779 | ✓ ($n=7$ borderline) |
| Monte Carlo table vs. `code_A/mc_run.log` | 8 rows, plus the $20n\times40n$ row | all match after rounding; error bars $\widehat{\rm Var}\sqrt{2/(M-1)}$ reproduce | ✓ |

I did not recompute the table entries for $n=320$, $640$ and $1280$. They are consistent with the computed trend and with the limit 0.1937.

---

## Re-review of revised version

### VERDICT: PASS

**Revised files.**
- `main.tex`: sha256 `1b1fcfadb248b8a6…`, 64 801 bytes, mtime 2026-12-06 11:11 UTC.
- `REVISIONS.md`, and the 14 files in `code/`.

`AUDIT_paper_2.md` was not read. No git write command was run; only `git status`, `log`, `show`, `ls-files` and `check-ignore`.

**Summary.**
- All nine required revisions, and the optional item 10, are addressed correctly.
- No new error was found in the changed passages. The proofs are unchanged apart from rewording.
- Every number in the revised §8 matches the archived outputs in `code/`. Those I re-computed with my own code also match.
- Three archived scripts were re-run on a copy, and each reproduces its archived output exactly.
- A temporary copy compiles to 12 pages with no warnings.
- One packaging point remains: `code/mc_run.log` is git-ignored, and commit `ef14cfe` (11:33 UTC) left it out. It concerns the repository, not the paper text, and does not affect the verdict.

**Incident during this re-review.** A compile command meant for a copy in `/tmp` ran in `paper/nodal-variance/` instead. `rsync` is not installed, so the `&&` chain stopped before its `cd`, and the commands after it ran in the repository directory.
- They deleted and rebuilt `main.pdf` in place and wrote six build files: `main.aux`, `main.fdb_latexmk`, `main.fls`, `main.log`, `main.out` and `latexmk_stdout.txt`. I deleted those six files again.
- `main.pdf` is now my rebuild of the unchanged revised `main.tex`. It has 12 pages, and once the CreationDate, ModDate and trailer `/ID` fields are masked it is byte-identical to a clean build in `/tmp`. Commit `ef14cfe` (11:33 UTC, not made by me) contains this rebuilt file (sha256 `04e2fbe69c5615b7…`).
- The author's own build of the revised version was never committed, and no copy survives outside the other auditor's directories, which I did not open. It therefore could not be restored byte for byte. Its content should be identical; rebuild if the original timestamps matter.
- Nothing else was touched; `code/` still has its 11:09 mtime.

### Item-by-item check of my revisions

| # | Requested change | Revised text | Status |
|---|---|---|---|
| 1 | Overstated "limit of the method" | §1.4: the majorant $V(n)\ge cn^{7/2}$, so "the chain of estimates used here … cannot give an exponent below $\frac72$"; the same is expected for every bound that discards the signs of the kernel, "but we have not proved this". Remark 8.1 adds: "This concerns the majorants only: a lower bound of order $n^{7/2}$ for the first quantity in the chain … would require a lower bound for the density of pairs of pivotal critical points." | ✓ |
| 2 | BMM25/BMM24 sentence | $\operatorname{Var}N(R)=\sigma^2R^d+o(R^d)$ with $\sigma^2\ge0$ [BMM25, Theorem 3], positivity known only for a restricted class; a CLT with volume-order normalization when the moving-average kernel decays with exponent $>9d$ [BMM24]. Checked against the sources: BMM25 Theorem 3 assumes $K\in L^1$. BMM24 Assumption 1.1(3) is $\max_{\lvert\alpha\rvert\le2}\lvert\partial^\alpha q(x)\rvert\le c\lvert x\rvert^{-\beta}$ with $\beta>9d$, for $f=q*W$, and their Theorem 1.2 is the CLT. | ✓ |
| 3 | Abstract vs. §1.1 | "the number of nodal lines (connected components of the zero set) …; the number of nodal domains is $N(f_n)+1$". | ✓ |
| 4 | Framing of the quotation | "We quote an excerpt (its third to sixth sentences, arXiv version), with displayed formulas set inline and citation labels adapted". Re-counted in the source: the excerpt is sentences 3–6. | ✓ |
| 5 | Plane-wave minimum | "$2.643\cdot10^{-6}$ on $[1,5]$ (attained at $\rho=1$)", and for large $n$ "tends to $s_\infty(1)\approx2.643\cdot10^{-6}$". The exact value is $s_\infty(1)=2.6425138\cdot10^{-6}$. | ✓ |
| 6 | $V(5)/5^{7/2}$; optional $V(7)/7^4$ | 1.070; 0.263. | ✓ |
| 7 | Provenance of the "independent" numerics | §8 names the script behind each number. All scripts are in `code/` with their outputs and seeds; see "Provenance" below. | ✓ (see the packaging note) |
| 8 | `Cov` notation | A convention is stated at line 109: $\operatorname{Cov}U$ and $\operatorname{Cov}(U,V)$. Proposition 5.2 now says "$\Sigma_t$ … is the covariance matrix of the six-dimensional vector". Every other use (F1, (2.1), Lemma 6.1(a), Lemma 6.4) follows the convention. | ✓ |
| 9 | `\texorpdfstring` | The §3 title is fixed, and the hyperref warnings are gone. | ✓ |
| 10 | Optional: Remark 3.7 | Uses the band-move argument as suggested; it is correct. | ✓ |

**Provenance (item 7).**
- These files are byte-identical to the originals in `targets/nodal-variance/code_A/`: `nondeg_mp.py`, `v_small.py`, `legendre_tools.py`, `mc_variance.py`, their outputs, and `mc_run.log`. The one exception is a docstring wording change in `nondeg_mp.py`, which `REVISIONS.md` declares.
- `v_quadrature.py` takes $s_n$ from `nondeg_checks.py`, which has its own recurrences and determinant, and uses nothing from `legendre_tools.py`. "Independently written" is therefore accurate. Its largest relative difference from `nondeg_mp.py`/`v_small.py` is $4.0\cdot10^{-5}$ (at $n=5$), within the stated $10^{-4}$.
- `mc_domains.py` (union-find across the seam) and `mc_variance.py` (sparse connected components) are different implementations. `mc_domains_output.txt` matches the scratch results I found in round 1 (same variances and error bars).
- **Packaging note (non-blocking).** `code/mc_run.log`, the raw output behind the main Monte Carlo table, matches the pattern `*.log` in the repository's `.gitignore`, as `git check-ignore` confirms. Commit `ef14cfe` added the other 13 files of `code/` but not this one, although §8 says the outputs are in `code/`. Force-add it with `git add -f`, or rename it (e.g. to `mc_run_output.txt`) and update `mc_run_commands.txt`.

### Numbers in the revised §8

| Claim in the paper | Archived output | Independent check (auditor #1) | |
|---|---|---|---|
| $\min s_n/\min(\rho,1)^{10}$ on $[0.0441,3]$, at $\rho=1$: $8.10\cdot10^{-7}$ ($n=3$), $2.38\cdot10^{-6}$ ($n=10$) | $8.1035\cdot10^{-7}$, $2.3795\cdot10^{-6}$; at $\rho=1$ for all 34 tested $n$ | $s_3(1)=8.103486\cdot10^{-7}$, $s_{10}(1)=2.379525\cdot10^{-6}$ | ✓ |
| $\min s_n$ on $[3,\pi\nu/2]$, at $\rho=3$: 0.0102, 0.0212, ≈0.0227 | 0.01024, 0.02125, 0.02266 ($n=800$) | 0.010237, 0.021247, 0.022664 | ✓ |
| $\min s_n/(c_1\rho^{10})\approx17.5$ on $[10^{-4},\rho_1]$ | 17.494 ($n=3$, $\rho=\rho_1$) | 17.4935 | ✓ |
| Lemma 6.2: ≈2.72; Lemma 6.6: $\max\rho\beta\approx5.0$ | 2.7187; 5.0 | round 1: 2.7187; 5.000 | ✓ |
| Plane wave: $2.643\cdot10^{-6}$, 0.136, 0.213, 0.237 | $2.6425\cdot10^{-6}$, 0.13605, 0.21277, 0.23694 | round 1: $2.6425\cdot10^{-6}$, 0.1361, 0.2128, 0.2369 | ✓ |
| Table of $V(n)/n^{7/2}$ (10 values); $V(3)\approx116$ | `v_quadrature_output.txt` | round 1 ($n\le160$): same to the printed digits | ✓ |
| $V(n)/n^4=0.748$, 0.343, 0.263, 0.213, 0.178 | 0.74785, 0.34274, 0.26346, 0.21266, 0.17787 | round 1: agrees | ✓ |
| Independent Monte Carlo: $0.115\pm0.004$, $0.124\pm0.006$, $0.137\pm0.011$ | $0.1147\pm0.0036$, $0.1240\pm0.0055$, $0.1374\pm0.0112$ | — | ✓ |
| §1.4: $\operatorname{Var}N/n^2$ "roughly between 0.11 and 0.14" | table: 0.115–0.131; independent runs: 0.115–0.137 | — | ✓ |

**Correction to my round-1 table (§6).** Three entries in my auditor column were grid values near $\rho=1$, not exact minima: $8.11\cdot10^{-7}$ ($n=3$), $2.382\cdot10^{-6}$ ($n=10$) and $2.645\cdot10^{-6}$ ($n=800$). The exact minima, all attained at $\rho=1$, are $8.1035\cdot10^{-7}$, $2.3795\cdot10^{-6}$ and $2.6425\cdot10^{-6}$. The original paper's "$8.11\cdot10^{-7}$" was therefore also a small misprint, and the revised "$8.10\cdot10^{-7}$" is correct.

### Re-runs of archived scripts

All runs used a copy of `code/` in `/tmp`.

| Script | Run time | Result |
|---|---|---|
| `v_quadrature.py` (also exercises $s_n$ from `nondeg_checks.py`) | 37 s | identical to `v_quadrature_output.txt` (15 lines) |
| `mc_domains.py 20 2000 11` | 61 s | identical to line 1 of `mc_domains_output.txt` |
| `nondeg_checks.py` | 2 min 21 s | identical to `nondeg_checks_output.txt` (51 lines) |

### New-error check

I compared the revised `main.tex` with the version audited in round 1 (word diff). I re-checked every changed passage, including those made in response to the second report.
- **Proofs.** They are unchanged apart from rewording, and each reworded statement still matches its proof.
- **Lemma 6.6, "non-empty only for $n\ge25$".** $40\le\pi\nu/2$ holds iff $n(n+1)\ge6400/\pi^2\approx648.5$, i.e. iff $n\ge25$. ✓
- **New citation.** §1.3 and Proposition 4.3 now also cite [GMPPS25, Corollary 2.19], on Betti numbers of nodal sets of random spherical harmonics. I verified this corollary in round 1. ✓
- **Removed Remark 8.2.** It was merged into §1.4. No reference to it dangles: the log has no undefined references, and both `Remark~\ref` calls point to `rem:limit`. ✓
- **§8 grid description.** It matches `nondeg_checks.py`: 400 log-spaced points on $[0.0441,3]$; on $[3,\pi\nu/2]$ more than $5L$ intervals, where $L=\pi\nu/2-3$ is the length of that interval, so the mesh is below 0.2; at least 40 digits; golden-section refinement. ✓
- **Transposed Monte Carlo table.** Its values are unchanged and agree with `mc_run.log`. ✓
- **Writing rules.** The author is "Paata Ivanisvili" only, in both `\author` and `pdfauthor`. The only company names are in "This work was done with Grok Bot and Cursor agents." ✓

No new error was found.

**Optional nits (not required).**
- §1.4: "To go further one has to exploit cancellations in this kernel" is slightly stronger than the preceding "we have not proved this". "One would have to" would match it.
- §8 says the script "substitutes $\theta=u^3$ near the endpoints". In fact `v_quadrature.py` folds the integral onto $[0,\pi/2]$ using $\theta\mapsto\pi-\theta$ (valid by Lemma 6.1(c)) and substitutes only near $\theta=0$. The two are equivalent, but the wording could say so.

### Compilation

- `main.tex` was copied alone to `/tmp/audit1_rr/compile/nodal-variance/` and built with `latexmk -pdf`: 3 passes, success, **12 pages**.
- There are no warnings of any kind (the two round-1 hyperref warnings are gone), no undefined references or citations, and no overfull or underfull boxes.
- PDF metadata: the paper's title, author "Paata Ivanisvili", and empty creator and producer fields.

### Final verdict: PASS

All required revisions are made correctly, no new error was introduced, the archived scripts reproduce the reported numbers, and the paper compiles cleanly. To complete the code archive in the repository, `code/mc_run.log` still has to be committed (see the packaging note).
