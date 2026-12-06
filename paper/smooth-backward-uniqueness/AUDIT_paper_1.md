# Paper audit 1 — `paper/smooth-backward-uniqueness/main.tex`

## Verdict: PASS WITH MINOR REVISIONS

Audited version: `main.tex` (670 lines, md5 `aff93d69fd2257ce995347348cdfdbf4`) and `main.pdf` (15 pp.), 6 Dec 2026. All line numbers refer to `main.tex`.

I found no mathematical error. Everything listed below is correct as stated:

- Theorem A, including the critical point: derivative bounds obtained without ever inverting \(A\).
- Corollaries B, B′ and C, and Theorem L.
- The Section 6 statements.
- The numerical constants.

Four revisions are required. All are textual: none changes a statement or a proof.

- R1 corrects a misquoted hypothesis.
- R2 removes an unsupported sentence.
- R3 and R4 concern credit.

R4 is the most substantive. The proof of Theorem L is the classical Fourier-transform argument for backward uniqueness of Lyubič and Agmon–Nirenberg. For injective \(A\), Theorem L follows from their theorem after a one-line substitution. The paper says that the cited classical results all rely on log-convexity and a symmetric principal part, and that Theorem L is new; both statements must be corrected. This leaves the main contribution (Theorem A and Corollaries B, B′, C) untouched, so I classify R4 as minor.

---

## Required revisions

### R1. Abstract, l. 44: hypothesis of [NZ, Theorem 1.3] misquoted

The abstract says: "Nazarov and Zumbrun proved that bounded solutions are smooth and decay exponentially when \(\mathcal G\) is smooth, \(\mathcal G(0)=0\) and \(\sup\|D\mathcal G\|\le\frac14\)".

This omits NZ's third hypothesis, \(\sup\|D^l\mathcal G\|<\infty\) for all \(l\). The hypothesis appears in `data/src/P134/main.tex` l. 437–440 and in the paper's own (1.2), l. 59–61.

**Fix:** "… when \(\mathcal G\) is smooth with bounded derivatives, \(\mathcal G(0)=0\) and \(\sup\|D\mathcal G\|\le\frac14\) …".

### R2. l. 80: "These nonlinearities are not smooth;" is not established for the second construction

The companion paper does not prove this for its Theorem 1.2:

- Its l. 145: "We do not study the regularity of the nonlinearities in Theorem 1.2".
- Its l. 861, on whether backward uniqueness can fail for \(C^1\) nonlinearities: "We have not studied this question for the transport solutions of Theorem 1.2 either".

What is established:

- **First construction.** For [Iv, Theorem 1.1], no continuous nonlinearity admitting the curve is differentiable at the origin [Iv, Proposition 7.4]. This is already stated at l. 80.
- **Second construction.** All solutions of [Iv, Theorem 1.2] carry the amplitude factor \(e^{-\Theta(t)}=(1-t/t')^{1/\mu}\). See companion l. 395, Theorem 5.5 (case (a)) and Theorem 5.11 (case (c)); case (b) follows by transport of structure. So these solutions vanish only to finite order at \(t'\). By [NZ, Theorem 1.3], or by Proposition 6.1(a), no \(\mathcal G\) satisfying (1.2) admits them; this is the argument of Remark 6.2.

**Fix:** replace the sentence by, for example: "For the first construction, no continuous nonlinearity for which the constructed curve is a solution is differentiable at the origin [Iv, Proposition 7.4]; the solutions of the second construction vanish only to finite order at the extinction time, so no \(\mathcal G\) satisfying (1.2) admits them (Remark 6.2)."

Remark 6.2 (l. 564–566) mentions only [Iv, Theorem 5.5]. One clause extending it to cases (b) and (c) of [Iv, Theorem 1.2] would support the new sentence.

### R3. l. 144 and l. 159: incomplete credit for known special cases of Theorem L

Both places credit only two special cases:

- \(L=0\), from [NZ, §3].
- \(A\ge0\) injective, from [Iv, Theorem 1.3(c)].

Two further cases are already known: \(A\) with closed range, and \(A\le0\). [Iv, Theorem 1.3(a),(b)] gives backward uniqueness for every \(\mathcal G\) with Lipschitz constant \(<1\), so in particular for \(\mathcal G=L\) with \(\|L\|<1\). By companion l. 119, it does so without assuming bounded solutions.

l. 80 and l. 599 mention these results, but only for the Question, not as special cases of Theorem L.

**Fix:** add "and for \(A\) with closed range or \(A\le0\) it follows from [Iv, Theorem 1.3(a),(b)]" at l. 144, and the same cases at l. 159.

### R4. l. 157, l. 159, l. 144, l. 152 (and l. 155): attribution of Theorem L and of analyticity in time without a semigroup

**(a) The l. 157 description of [AN1] is inaccurate.** l. 157 says that [LM, AN1, AN2, BT, Gh, Ku, ESS] "use logarithmic convexity or related arguments and need a symmetric principal part that is regular in time". That is not true of [AN1].

[AN1], Chapter III, §8 ("Finite Cauchy problem"), proves backward uniqueness for \(\frac1i u'-\mathcal A u=0\) on \([0,T]\) with \(u(T)=0\):

- \(\mathcal A\) is a closed operator with no symmetry assumption.
- The only hypothesis is that \(R(\lambda;\mathcal A)\) is \(O(e^{a\operatorname{Im}\lambda})\) on one arc going to \(\infty\) inside a closed angle in the open upper half-plane.
- The proof extends \(u\) by zero, takes its Fourier transform, applies Phragmén–Lindelöf between the real axis and the arc, and concludes with Paley–Wiener. This is exactly the scheme of Steps 2–5 of the proof of Theorem L.
- [AN1] credits the result to Yu. I. Lyubič, *Conditions for the uniqueness of the solution to Cauchy's abstract problem*, Dokl. Akad. Nauk SSSR 130 (1960), 969–972; English transl. Soviet Math. Dokl. 1 (1960), 110–113.
- [AN1] notes that the result also holds for weak solutions.

I checked this in the 1961 Courant Institute report version of [AN1], where it is Theorem 3.1 of §8. The author should check the theorem number in the CPAM version.

**(b) For injective \(A\), Theorem L follows from this theorem directly.**

- Put \(v:=Ae\). Then \(\frac1i v'=\mathcal A v\) with \(\mathcal A:=i(I-L)A^{-1}\), a closed operator with domain \(\operatorname{Ran}A\).
- Its resolvent is \(R(\lambda;\mathcal A)=iA\,(I-L+i\lambda A)^{-1}\).
- By Step 3 (l. 505–516), this resolvent has norm \(\le\|A\|/\delta\) on the ray \(\arg\lambda=\phi_1\), which lies in the open upper half-plane.
- Mollify in \(t\); this is allowed because the equation is autonomous, and the mollified \(v\) takes values in \(\operatorname{Ran}A\). Lyubič's theorem then gives \(v=0\) before the extinction time, hence \(e=0\).
- The non-injective case reduces to the injective one: eliminate the \(\ker A\) component by the Schur complement of \(I-L\) with respect to \(\ker A\), which is invertible because \(\|L\|<1\).

So Theorem L is an application of a classical theorem. Its new ingredient is the resolvent bound of Step 3, valid for every bounded self-adjoint \(A\) and every non-self-adjoint \(L\) with \(\|L\|<1\).

**(c) Required changes:**

- Correct the sentence at l. 157.
- At l. 144 ("we use a Fourier–Laplace transform instead") and l. 152, say that the argument follows Lyubič and Agmon–Nirenberg [AN1, Ch. III, §8].
- At l. 159, replace the claim that Theorem L is new by, for example: "Theorem L is an application of the method of Lyubič and Agmon–Nirenberg [Ly, AN1]; the point is the resolvent bound of Step 3, valid for every bounded self-adjoint \(A\), and we include a self-contained proof that also covers non-injective \(A\)."
- Add [Ly] to the bibliography.
- Optionally, add "following Lyubič and Agmon–Nirenberg" after "by a Fourier–Laplace transform argument" in the abstract (l. 44).

**(d) Analyticity in time (l. 155).** [AN1, Ch. IV, §12] (Theorem 4.4 of the report version) proves interior analyticity in \(t\) for \(\frac1i u'-\mathcal A u=f\) with \(f\) analytic. It requires only that \(R(\lambda;\mathcal A)\) exist, with sub-exponential growth, in a double sector \(|\arg(\pm\lambda)|<\alpha\); no semigroup is needed.

With \(v=Ax\) and \(x=-(I-L)^{-1}v'\), this already gives the qualitative analyticity in Theorem A for linear \(\mathcal G=L\) and injective \(A\). l. 155 should say so in one sentence, next to [Pa], [KM] and [FY].

This does not affect the novelty of Theorem A, which lies in three things:

- nonlinear \(\mathcal G\);
- a radius and constants independent of \(A\);
- non-injective \(A\).

---

## Optional suggestions (not required)

- **O1 (l. 70).** Drop "lines 1785–1786 of its source file"; a line number in a source file is not a usual citation locator. "Second paragraph of Section 5 of [NZ] (p. 18 of arXiv:2203.14862v1)" suffices.
- **O2 (l. 104).** Two small points:
  - "so one can take \(Q=40\)": add "(by (1.5) with \(C_{\mathcal G}=0\), letting \(\rho\to\infty\))".
  - In the scaling sentence, state \(\lambda>0\). The letter \(\lambda\) is also used later for spectral values (l. 505).
- **O3 (Remark 3.4, l. 404–410).** Credit the diagonal example of [NZ, Remark 2.4], which already shows that \(t^{-k}\) cannot be improved for fixed \(k\). The new content is the sharpness of \(k!\) and of the radius.
- **O4 (l. 64).** NZ §4 cites "[PZ1, Z1]" for the "further reductions" (NZ TeX l. 1743–1744). Add K. Zumbrun, *Invariant manifolds for a class of degenerate evolution equations and structure of kinetic shock layers*, Springer Proc. Math. Stat. 237 (2018), 691–714, next to [PZ].
- **O5 (Remark 3.6, l. 421).** "Theorem A and its corollaries hold for that \(\gamma\)": for Corollary C, also replace \(\frac14\) by \(\gamma\) in the condition \(\ell_0<\frac14\) and in \(r_1\), and the constant 48 changes accordingly. Say so.
- **O6 ([Pa], l. 660–661).** Add the publisher and place: Springer-Verlag, New York, 1983.
- **O7 (Remark 5.2, l. 530).** The proof needs less than a double sector. Since \(\hat w\) is bounded on the real axis, a bound for \((I+i\zeta A-L)^{-1}\) on one ray in the open upper half-plane suffices, as in [AN1, §8].
- **O8 (l. 60, l. 181).** NZ's (1.2) says "for all \(k\)", and the paper reads this as \(l\ge2\). That is the natural reading: NZ's constants depend on \(D^j\mathcal G\) for \(j\ge1\) only, and NZ's proof uses \(\|\mathcal G(z)\|\le\|z\|/4\), not boundedness of \(\mathcal G\). A footnote would preempt a reader who reads "for all \(k\)" as including \(k=0\). Under that reading, the cut-off \(\widetilde{\mathcal G}=Lz+\varphi\mathcal N\) in Corollary C, which is unbounded if \(L\ne0\), would need a bounded variant.

---

## Detailed checks

### 1. Mathematics

**1.1 [NZ, Theorem 1.3] and its hypotheses (l. 59–62, Theorem 2.1 at l. 178–182, l. 104).**

- **Checked in the TeX.** I compared `data/src/P134/main.tex` l. 435–440 and l. 481–493 with the paper:
  - Hypotheses: \(A\) constant, bounded and self-adjoint; \(\mathcal G\in C^\infty\) with \(\mathcal G(0)=0\), \(\sup\|D\mathcal G\|\le\frac14\) and \(\sup\|D^k\mathcal G\|<\infty\) for all \(k\); \(x\) a weak \(L^2_{loc}\) solution in \(L^\infty\).
  - Conclusions: \(C^\infty\) regularity and exponential decay with all derivatives. The bound \(Ct^{-k}\) for \(0<t<1\) holds with \(C=C(\|A\|,\|x\|_\infty,k,\sup\|D^j\mathcal G\|,\ j\le k+1)\).
  - Theorem 2.1, l. 62 and l. 104 state all of this correctly.
- **Remark 1.2.** [NZ, Remark 1.2] (any \(\gamma<1\), with only a sketch in a footnote) is reported correctly at l. 62.
- **Qualitative use only.** Theorem 2.1 is used only through Lemma 2.2:
  - (a) values in a closed ball almost everywhere implies values in the ball everywhere, by continuity;
  - (b) the equation holds pointwise and may be differentiated;
  - (c) every \(z_k\) is bounded on \([t_0,\infty)\), tends to 0, and has exponentially small \(L^2\) tails.

  Hence \(Q\) does not depend on \(A\), as claimed.

**1.2 The derivative recursion; \(A\) is never inverted (Lemma 2.3, (2.2)–(2.3), Lemmas 2.4–2.6).**

- **Lemma 2.3 (Faà di Bruno).** Proved by comparing Taylor expansions. The multilinear replacement error is \(o(|h|^k)\), and coefficients are unique by l. 175. Correct.
- **Remainders.** For \(l\ge2\) we have \(\max a_i\le k-1\), so \(R_k\) involves only \(z_1,\dots,z_{k-1}\).
- **Lemma 2.4.** I re-derived it:
  - the Riccati comparison \(F'\le -gF^2+f\) with \(g=\mu/(\|Az\|^2+\delta)\), including both cases of the dichotomy;
  - the Cauchy–Schwarz step \((t-t'')^2\le\int g\int g^{-1}\);
  - the tail \(F(T)\to0\).

  No sign of \(A\) is used.
- **Lemma 2.5.** The identity \(F'=2\langle Az_{k+1},z_k\rangle\) uses only that \(A\) is self-adjoint. \(Az_{k+1}\) is then replaced by the right-hand side of (2.3). Only \(\langle D\mathcal G(x)z,z\rangle\le\gamma\|z\|^2\) is used, so \(D\mathcal G\) need not be self-adjoint. The hypotheses of Lemma 2.4 follow from Lemma 2.2(c) and from the global bounds on \(D^l\mathcal G\) used after (2.3).
- **The critical point is correct.** The term \(\int\|Az_k\|^2\) is controlled by the equation at the previous level, \(Az_k=-(I-D\mathcal G)z_{k-1}+R_{k-1}\). So \(A\) is never inverted, and the coercive term controls the components in \(\ker A\).
- **Lemma 2.6.** Correct.

**1.3 The induction (Section 3).**

- **Starting bounds.** (3.1) holds as an identity. The pointwise bound (3.2) follows from Lemma 2.6. \((H_1)\) holds.
- **Lemma 3.1.** Correct: the largest entry is at least \(j/l\), and deleting the \(i\)-th entry is injective.
- **Lemma 3.2.** Checked:
  - exponent bookkeeping: \((a_*-1)+\sum_{i\ne *}(a_i-\frac12)=j-1-\frac{l-1}2\);
  - the factor estimated in \(L^2\) has the largest index, at most \(j-1\); the others have index at most \(j/2\), so (3.2) applies to them;
  - Minkowski's inequality;
  - \(\sum_{l\ge2}l^3\theta^{l-1}\le9.9717\,\theta\) for \(\theta\le\frac1{16}\), with the closed form checked.
- **Lemma 3.3.** I re-derived the equivalences for (Q2) and (Q3). (Q4) follows from \(12800\zeta^2=87353.7>256\cdot\frac{16}9=455.1\).
- **\(k=2\) (§3.3, l. 360–377).**
  - \(N<\infty\) because \(\iota_2\) is non-increasing and by Lemma 2.2(c).
  - The circularity (the pointwise bound for \(z_1\) needs \(\iota_2\)) is closed by \((1-\gamma)^2N^2\le\alpha N+\beta\). This is legitimate because \(N<\infty\).
  - First term: \(\alpha/(1-\gamma)^2\le\varepsilon KQ/8\), by (Q4).
  - Second term: \(\sqrt\beta/(1-\gamma)=\sqrt2\,\varepsilon K^2\le\varepsilon KQ/8\), since \(8\sqrt2\cdot\frac53=18.86<40\).
  - Hence \(N\le b_2\).
- **\(k\ge3\) (§3.4, l. 379–392).**
  - I re-derived (3.5), using \(k^2(k-1)!^2=k!^2\).
  - Lemma 3.2 applies, because \(\lfloor k/2\rfloor+1\le k-1\) for \(k\ge3\).
  - I re-derived the monotonicity of \((k/(k-1))^{2k-1}\) and \((k/(k-1))^{2k-3}\) from the two series at l. 386.
  - \(b_{k-1}/b_k\le4/Q\).
  - The bracket \(e^2[2\eta^2+32((1+\gamma)^2+\eta^2)/Q^2]\) increases in \(\gamma\), in \(\eta\) and in \(1/Q\). At \(\gamma=\frac14\), \(\eta=\frac18\), \(Q=40\) it equals 0.46412, which is less than \(9/16=0.5625\).
- **Conclusion (§3.5).**
  - The bounds are uniform in \(t_0\), so one may let \(t_0\downarrow0\).
  - Analyticity holds on \(|h|\le t/(4Q)\): there \(\sigma\ge\frac{159}{160}t\), and the Taylor remainder is at most \(M2^{-n}\).

**1.4 Constants.** I re-ran `code/check_constants.py` in `/tmp`; it needs mpmath. The output is identical to `code/check_constants_output.txt` and ends with "All checks passed." Its values agree with my hand computations:

- \(\zeta(3/2)=2.612375\);
- series value 9.97167;
- final bracket 0.464125;
- \(12800\zeta^2=87353.66\);
- \(8\sqrt2\cdot5/3=18.86\);
- \(\frac14\cdot\frac{160}{159}=0.2516\);
- the Corollary C arithmetic.

**1.5 Real-analyticity, the identity theorem, weak versus strong solutions, "agree a.e."**

- The definition of real-analytic \(\mathcal H\)-valued functions (l. 175) is correct.
- Lemma 4.1 is correct: the set \(Z\) is open, closed and nonempty.
- Weak solutions are replaced by their \(C^\infty\) representatives (Theorem 2.1).
- "Agree a.e. on \((t',\infty)\)" becomes "agree everywhere there" by continuity, in the proof of Corollary B (l. 435).
- Values in a closed ball almost everywhere implies values in it everywhere (Lemma 2.2(a)).
- Weak solutions are invariant under time translation (l. 175).

**1.6 Corollaries B and B′ (proofs at l. 434–440).**

- \(T_*<\infty\) because the solutions decay.
- The infimum argument and the time-shifted solutions \(y_i\) with values in \(\overline B\) are correct.
- The identity theorem is applied on \((0,\infty)\) to the shifted functions, and then \(t_0\downarrow T_*\).
- B′ needs (1.4) only near the common tail, as stated.

**1.7 Corollary C and Remarks 4.2–4.3 (l. 442–474).**

- **The cut-off.**
  - A function \(\chi\) with \(|\chi'|\le\frac12\) exists, because \([1,4]\) has length \(3>2\).
  - \(\|D\varphi\|\le2/r_1\).
  - \(\|D\widetilde{\mathcal G}\|\le\ell_0+8C_{\mathcal G}\rho^{-2}r_1+4C_{\mathcal G}\rho^{-2}r_1\le\frac14\).
  - \(\widetilde{\mathcal G}\) is globally \(C^\infty\): two open sets cover \(\mathcal H\), using \(2r_1<r_0\) after the adjustment at l. 443.
  - All derivatives of order at least 2 are bounded.
  - \(\widetilde{\mathcal G}=\mathcal G_0\) on the open ball of radius \(r_1\).
- **Staying in the ball.** This is a hypothesis (\(\operatorname{ess\,sup}\|x_i\|<r_1\)), not a conclusion. It is stated as such in Corollary C, in Remark 4.2 and in §7 ("Large solutions", l. 605).
- **Bilinear model.** \(C_{\mathcal G}=\|B\|\), \(\rho=1\), \(\ell_0=0\), so \(r_1=1/(48\|B\|)\). Non-symmetric \(B\) is allowed.
- **Remark 4.3.** The count \(m!/(m-l)!\) and the bound \(\binom ml\le2^m\) are correct.
- **Boltzmann reduction.** It is attributed to [NZ, §4] and explicitly "not re-examined" (l. 134), which is correct. NZ's own wording is in NZ TeX l. 1724–1745.

**1.8 Remarks 3.4–3.6.**

- **Remark 3.4.** Checked:
  - the maximizer \(s=t/k\);
  - \(k!\le e\sqrt k\,(k/e)^k\);
  - the lower bound for \(x_0\equiv1\) and the radius \(t\);
  - "optimal up to \(C^kk^{O(1)}\)".
- **Remark 3.5.** Cauchy estimates with \(\rho=R/e\), and the polarization constant \(l^l/l!\le e^l\), are correct.
- **Remark 3.6.** The places where \(\gamma\le\frac14\) is used are listed correctly. For Corollary C, see O5.

**1.9 Theorem L (l. 476–531).**

- **Lemma 5.1.** Phragmén–Lindelöf in a sector of opening less than \(\pi\) with exponential growth, via \(F e^{-\epsilon z^\alpha}\) with \(1<\alpha<\pi/\omega\). Correct.
- **Step 1 (localization).** \(Aw\) is absolutely continuous with compact support. \(f=\psi'Ae\) is continuous and supported in \([a,2a]\).
- **Step 2 (transform).** The transforms are weakly entire. The integration by parts is valid. The growth bounds (5.3) hold for \(\operatorname{Im}\zeta\ge0\), using \(\operatorname{supp}w\subseteq[a,t']\).
- **Step 3 (resolvent bound).**
  - \(|1+i\mu e^{i\phi}|^2=1-2\mu\sin\phi+\mu^2\ge\cos^2\phi\).
  - The inverse of a normal operator has norm equal to the reciprocal of the distance from 0 to the spectrum.
  - The Neumann series gives \((|\cos\phi|-\ell)^{-1}\le\delta^{-1}\) on \(S_\delta\), for any sign of \(A\) and non-self-adjoint \(L\).
- **Step 4 (upper half-plane).** The boundary rays of \(\Sigma\) lie in \(S_\delta\). The growth on \(\Sigma\) is \(e^{(t'-2a)|\zeta|}\). Phragmén–Lindelöf is applied to the scalar functions \(\langle V,h\rangle\).
- **Step 5 (Liouville).** \(\hat W=V\); the splitting \(W_\pm\); Liouville plus Plancherel; a countable dense set of \(h\). Correct.
- **Other points.** The complexification preserves \(\|L\|\) (l. 488). Unbounded \(e\) is allowed. [NZ] is not used.

The proof is correct; see R4 for its attribution.

**1.10 Section 6 (l. 533–596).**

- **Proposition 6.1.**
  - \(t_*>0\).
  - (a) Flat extinction: all derivatives vanish on \((t_*,\infty)\), then use the Taylor remainder.
  - (b) Follows from Corollary B′, with \(T_*\le T<t_*\).
  - (c) \(P(t)=\int_0^1D\mathcal G(x_2+\theta e)\,d\theta\) is \(C^\infty\) by differentiation under the integral sign, has \(\|P\|\le\gamma\), and is not self-adjoint in general.
- **Remark 6.2.** The amplitude \((1-t/t')^{256/\gamma_0^2}=(1-t/t')^{1/\mu}\) with \(\mu=\gamma_0^2/256\) matches the companion's Theorem 5.5. Extinction is of finite order, so the conclusion holds.
- **Proposition 6.4.**
  - (i) The reduction is correct; the proof of 6.1(c) does not use \(x_1\ne x_2\).
  - (ii) If \(P\) were constant on \((t_*-\delta,t_*)\), the equation with constant \(P_0\) would hold on \((t_*-\delta,\infty)\), since both sides vanish after \(t_*\). Theorem L then gives a contradiction.
- **Remark 6.5.**
  - (a) The logical direction is correct.
  - (b) The hypothesis \(\int\|P'\|<\infty\) of [Iv, Lemma 6.5] holds on \([t_0,t']\).
  - (c) Miller's examples, written in the form \((Ax)'=-x-M(t)x\) as in [Iv, §1.4], and Osgood sharpness from [DP1], are cited correctly.
  - (d) Correct.

### 2. Consistency with the verified record (`targets/smooth-backward-uniqueness/AUDIT.md`)

- **Same statements.** Theorem A, Corollaries B, B′ and C, Theorem L, and Propositions 6.1 and 6.4 match the statements that were audited and blindly reconstructed.
- **Required fix applied.** The record's fix, "optimal up to \(C^kk^{O(1)}\)", is implemented at l. 104 and in Remark 3.4 (l. 409).
- **The \(\gamma\) caveat.** It is stated at l. 62, at l. 161 and in Remark 3.6:
  - every result that depends on [NZ] is proved under (1.2) with \(\frac14\);
  - the range \(\frac14<\gamma<1\) rests on NZ's sketch;
  - Theorem L, which does not use [NZ], holds for every \(\|L\|<1\).
- **Open status.** The general smooth case is stated as open in the abstract, at l. 80, at l. 146–147, in Problem 6.3, and in §7 (l. 599).
- **No other overclaiming.** Apart from l. 80 (R2) and the novelty of Theorem L (R4), I found none.

### 3. Quotation, attribution, novelty, bibliography

- **The quotation (l. 71–73).** It is verbatim against `data/src/P134/main.tex` l. 1785–1786 and `data/pdf/P134.pdf` (arXiv v1, 22 pp., p. 18). Its location, the second paragraph of Section 5, is correct. The paragraph after it, with the Lipschitz question, is summarized correctly at l. 80.
- **NZ numbering.** I checked in the TeX: Remarks 1.1 and 1.2, Theorem 1.3, Lemma 2.1, Corollary 2.2, Lemma 3.5, Remark 3.6, §3, §4 and §5.
- **Companion numbering.** I checked against a compile of `paper/backward-uniqueness/main.tex`: Theorems 1.1, 1.2, 1.3(a)–(d) and 5.5, Proposition 7.4, Lemma 6.5, Corollary 6.7, §1.4 and §7.3.
- **Special cases credited, and missing.**
  - Credited correctly: \(L=0\) from [NZ, §3] (Lemma 3.5 and Remark 3.6 there), and \(A\ge0\) injective from [Iv, Theorem 1.3(c)].
  - Missing: closed range and \(A\le0\) (R3); the theorem of Lyubič–Agmon–Nirenberg (R4(a)–(c)); [AN1, Ch. IV] for the linear case of Theorem A (R4(d)).
- **Novelty.**
  - Citing works of [NZ], re-checked on 6 Dec 2026: OpenAlex (work W4293193617: cited_by_count 0, and a `cites:` filter query returns 0) and Crossref (is-referenced-by-count 0).
  - Searches for analyticity in time or backward uniqueness for \(\frac{d}{dt}(Ax)=-x+\mathcal G(x)\) found nothing beyond [NZ] and the companion.
  - I found no prior result containing Theorem A or Corollaries B, B′, C, which concern nonlinear \(\mathcal G\).
- **Bibliography.**
  - Spot-checked with no errors: [NZ] (KRM 15 (2022), no. 4, 729–752, DOI 10.3934/krm.2022012, arXiv:2203.14862), [AN1] (CPAM 16 (1963), 121–239) and [DP1] (JMPA 84 (2005), 471–491).
  - [MZ] and [PZ] agree with NZ's bibliography.
  - [Pa] lacks its publisher (O6); [Ly] must be added (R4); [Z1] is suggested (O4).

### 4. Writing rules and compilation

- **Authorship.** The sole author is Paata Ivanisvili (l. 38, and the PDF Author field).
- **Acknowledgment.** The mandated one-sentence acknowledgment (l. 608) is the only mention of the tools used, in both the TeX and the PDF text. It is the last line of text before the references. The PDF Creator and Producer fields are empty.
- **Compilation.** I compiled a copy in `/tmp`: 15 pages, no warnings, no undefined references, no overfull or underfull boxes. The pdftotext output is identical to that of the shipped `main.pdf`.

---

## Re-review of the revision

### Final verdict: PASS

Revised version: `main.tex` (677 lines, md5 `0889e701ab1c2731b65bf4085c5af603`) and `main.pdf` (16 pp., md5 `65124772bad531376d4419b53af88080`), checked against `REVISIONS.md`. In this section, line numbers refer to the revised `main.tex`.

All four required revisions are implemented correctly, and the reviser is right about the [AN1] locator. I compared the revised source with the audited one: every changed line is listed in `REVISIONS.md`, and there are no unreported changes. I found no new error in any changed passage. No further revision is required.

### Required revisions

- **R1 (abstract, l. 44): done.** The abstract now reads "when \(\mathcal G\) is smooth with bounded derivatives, \(\mathcal G(0)=0\) and \(\sup\|D\mathcal G\|\le\frac14\)". It also credits the Fourier–Laplace transform method to Lyubič and to Agmon and Nirenberg.
- **R2 (l. 80 and Remark 6.2): done.**
  - l. 80 now claims only what is proved. For [Iv, Theorem 1.1], no continuous nonlinearity is differentiable at the origin [Iv, Proposition 7.4]. The solutions for [Iv, Theorem 1.2] vanish only to finite order at the extinction time, so no \(\mathcal G\) satisfying (1.2) admits them (Remark 6.2).
  - Remark 6.2 (l. 565) now covers all three cases of [Iv, Theorem 1.2]. I checked the companion's numbering on a compiled copy of it.
    - Case (a): [Iv, Theorem 5.5] gives \(\|x(t)\|=\frac{\sqrt3}2\varepsilon(1-t/t')^{256/\gamma_0^2}\).
    - Case (b): [Iv, Corollary 5.6] (`cor:transfer`) gives \(\|\hat x(t)\|=\|x(t/\eta)\|\).
    - Case (c): the proof of [Iv, Theorem 5.11] gives the stated lower bound. Take \(\Theta_2=\infty\) in its profile bounds. Then \(\|x(t)\|^2=\|\mathcal S X(\Theta(t))\|^2\ge\frac12\|X(\Theta(t))\|^2\ge\frac12 b_0^2\delta K_4e^{-2\Theta(t)}\), and \(e^{-\Theta(t)}=(1-t/t')^{1/\mu}\). So one can take \(c=b_0(\delta K_4/2)^{1/2}\).
  - The conclusion, by Proposition 6.1(a) with \(x_2=0\) or by [NZ, Theorem 1.3], is correct.
- **R3 (l. 144 and l. 159): done.**
  - l. 144 now credits [Iv, Theorem 1.3(a),(b)] for \(A\) with closed range or \(A\le0\). It correctly adds that these results hold for every \(\mathcal G\) with Lipschitz constant less than \(1\) and do not need bounded solutions (companion l. 119).
  - l. 159 lists all four known special cases: \(L=0\), \(A\) with closed range, \(A\le0\), and \(A\ge0\) injective. The last is the companion's Theorem 1.3(c).
- **R4 (l. 44, 144, 152, 155, 157, 159 and 477): done.**
  - The method is credited to Lyubič [Ly] and to Agmon and Nirenberg [AN1, §1] at l. 44, 144, 152 and 477.
  - l. 157 no longer groups [AN1] with the log-convexity papers. It describes Lyubič's theorem accurately:
    - the operator is closed, with no symmetry assumed;
    - the resolvent satisfies a growth condition along a curve to infinity inside a closed angle in the open upper half-plane;
    - the proof uses the Fourier transform, Phragmén–Lindelöf and Paley–Wiener.
  - The deduction for injective \(A\) at l. 144 is correct.
    - The resolvent formula holds: \(v=Aw\) solves \((\lambda-\mathcal A)v=y\) if and only if \((I-L+i\lambda A)w=iy\).
    - \(\mathcal A=i(I-L)A^{-1}\) is closed, because \(A^{-1}\) is closed and \(I-L\) is boundedly invertible.
    - The rays with \(0<\phi<\pi\) and \(|\cos\phi|>\|L\|\) lie in the double sector of Step 3.
    - So [AN1, Theorem 1.1] applies with \(a=0\) after mollification in time.
    - My Schur-complement reduction for non-injective \(A\) is not reproduced. That is acceptable, because the paper's own proof covers non-injective \(A\).
  - l. 155 adds [AN1, Chapter IV, Theorem 4.4] for interior analyticity in time. The description is accurate: a resolvent growth condition in a double sector, \(C^1\) solutions, and \(f\) analytic. So is the consequence for linear \(\mathcal G\) and injective \(A\), via \(v=Ax\) and \(x=-(I-L)^{-1}v'\).
  - The novelty claim (l. 159) now rests on Theorem A and Corollaries B, B′ and C. Theorem L is described as "an application of the method of Lyubič and Agmon–Nirenberg" that "is new, if at all, only in the generality stated". This is accurate.

### The [AN1] locator

The reviser is right. In the journal version, Comm. Pure Appl. Math. 16 (1963), 121–239:

- Lyubič's theorem is Theorem 1.1 in Chapter I, §1 ("Finite Cauchy problem"). There Agmon and Nirenberg note that it "is essentially the same as a result of Yu. I. Lyubič" and "holds also for weak solutions".
- The analyticity result is Theorem 4.4 in Chapter IV ("Regularity of solutions"), §12 ("Sufficient conditions").

My locator "Ch. III, §8, Theorem 3.1" used the numbering of the 1961 Courant Institute report, which the audit said it had checked. The paper's citations [AN1, §1], [AN1, Theorem 1.1] and [AN1, Chapter IV, Theorem 4.4] are accurate.

The new [Ly] entry is also correct: Dokl. Akad. Nauk SSSR 130 (1960), no. 5, 969–972; English translation in Soviet Math. Dokl. 1 (1960), 110–113. It agrees with the reference list of [AN1] and with the table of contents of that issue of the Doklady.

### Other changed passages

- **Lemma 5.1 (l. 484): correct.** The audited proof chose \(R_0\) with \(|F_\epsilon|\le M\) outside a disc, which fails when \(M=0\). The revised proof works with \(M+\eta\) and therefore covers \(M=0\), a case that occurs in the proof of Theorem L.
  - Since \(F_\epsilon\to0\) at infinity in \(\Sigma\), for each \(\eta>0\) there is an \(R_0\) with \(|F_\epsilon|\le M+\eta\) on \(\Sigma\cap\{|z|\ge R_0\}\).
  - For \(R\ge R_0\), the maximum principle on \(\Sigma\cap\{|z|<R\}\) gives the same bound inside.
  - Letting \(\eta\to0\) pointwise and then \(\epsilon\to0\) gives \(|F|\le M\).
- **Footnote at l. 182 (O8): correct.**
  - \(\pi_R\) is smooth, since it is the identity on the ball of radius \(R\).
  - \(D\pi_R(z)\) is self-adjoint with eigenvalues \(h'(\|z\|)\) and \(h(\|z\|)/\|z\|\). Both lie in \([0,1]\), because \(h(r)\le r\) for \(r\ge R\). Hence \(\|D\pi_R\|\le1\).
  - The higher derivatives are bounded. Where \(h\) is constant, \(z/\|z\|\) is homogeneous of degree \(0\); the remaining annulus is bounded and stays away from \(0\).
  - So \(\mathcal G\circ\pi_R\) is bounded, satisfies (1.2) by the chain rule, and agrees with \(\mathcal G\) on the values of \(x\).
  - The statement that NZ's constants depend only on \(D^j\mathcal G\) for \(1\le j\le k+1\) matches [NZ, Theorem 1.3].
- **[Z1] (l. 64 and bibliography): correct.** Springer Proc. Math. Stat. 237 (2018), 691–714, and arXiv:1612.06489 agree with the publisher's record and with the arXiv listing.
- **[Pa]: correct.** Applied Mathematical Sciences 44, Springer-Verlag, New York, 1983.
- **Other optional items: all correct.**
  - O2 (l. 104): \(\lambda>0\) is now stated, and \(Q=40\) is justified by letting \(\rho\to\infty\) in (1.5).
  - O3 (l. 409): the observation that \(t^{-k}\) cannot be improved is credited to [NZ, Remark 2.4].
  - O5 (l. 421): in Corollary C, \(\frac14\) becomes \(\gamma\) and \(48\) becomes \(12/\gamma\). This is right, since \(r_1=\gamma/(12\|B\|)\) when \(\ell_0=0\).
  - O7 (l. 530): a bound on one ray suffices. Lemma 5.1 applies in the two sectors between the real axis and the ray, because \(\|V(\zeta)\|\le\|w\|_{L^1}\) on the real axis.
  - O1 was declined: the source-line locator at l. 70 is kept because the project brief asks for it. This is the author's choice, not an error.

### Compilation and writing rules

- **Compilation.** I compiled a copy in `/tmp` with three runs: 16 pages, no warnings, no undefined references or citations, and no overfull or underfull boxes. The pdftotext output is identical to that of the shipped `main.pdf`, whose md5 matches `REVISIONS.md`. [Ly] is [13] and [Z1] is [21].
- **Script.** Re-run on a copy, `code/check_constants.py` prints "All checks passed". Its output is identical to `code/check_constants_output.txt`.
- **Writing rules.** The sole author is still Paata Ivanisvili. The acknowledgment (l. 608) is unchanged and is still the only mention of the tools used.
