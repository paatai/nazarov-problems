# Paper audit 1 — paper/packing-cantor-sums

Audited: `main.tex` md5 28eb6ace73920c8d8b934be1f24f0318, `main.pdf` md5 6a02727ace0f07527c1ceabfdb3d13c8 (revision 0, 14 pp.).
Started 2026-12-08 15:12 UTC. Scratch files are in `code_audit1/`. Third-party PDFs were kept in `/tmp` only. `AUDIT_paper_2.md`
was not read.

**Verdict: PASS WITH FIXES.** No proof has a mathematical error. Every result stated as proved is either verified (hostile
audit plus blind reconstruction) or fully proved in the paper. There are two required textual fixes (R1, R2 in §G):

- R1 is one sentence of §1.5 that is false as written for d_a + d_b ≥ 1.
- R2 is a miscount in the description of the numerics in Appendix A.

Optional improvements are listed as O1–O8.

## A. Formal checks

### A.1 Build and md5 (task item 7)
- `main.tex` was copied to `/tmp/audit1_build/` and built with four `pdflatex` passes (pdfTeX 3.141592653-2.6-1.40.25,
  TeX Live 2023/Debian). Every pass exited with code 0.
- The final log has no warnings, no undefined references, no multiply defined labels and no over- or underfull boxes. The only
  lines matching "warning" or "rerun" are package banners (`infwarerr`, `rerunfilecheck`) and "File `main.out' has not changed".
- 14 pages, 420758 bytes, the same size as the repository PDF.
- I rebuilt with `SOURCE_DATE_EPOCH=1796742242` (2026-12-08 15:04:02 UTC, the CreationDate of the repository PDF) and
  `FORCE_SOURCE_DATE=1`. The rebuilt PDF has md5 6a02727ace0f07527c1ceabfdb3d13c8, identical to the repository file and to
  STATUS.md. **PASS.**
- The removal switch was also tested in `/tmp/audit1_nofixed/`: with `\fixedpairfalse` the build takes four clean passes,
  gives 11 pp., and has no warnings and no undefined references, as STATUS.md says.

### A.2 Author line and acknowledgment (task item 6)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 53) and `pdfauthor={Curated by Paata Ivanisvili}` (line 5).
- `pdfinfo` gives Author "Curated by Paata Ivanisvili"; Creator and Producer are empty, and there is no XMP stream. The title
  page and the even-page running heads print "Curated by Paata Ivanisvili", not capitalized, with no affiliation, address or
  e-mail.
- The acknowledgment is line 659, in the unnumbered subsection "Acknowledgments". It is character for character the sentence
  required by the task: the md5 of line 659 (newline removed) and the md5 of the required sentence are both
  0084edea2352a0044a70c8f461a3b4b6.
- A case-insensitive search for the two names in that sentence finds exactly one line in `main.tex` and one in the PDF text,
  namely this line. A case-insensitive search for other company, lab and product names over `main.tex`, the PDF text,
  `STATUS.md` and `code/` finds nothing (the only hits for "ai" are the formula a^i). The required sentence is not reproduced in
  this report, to respect the writing rule of `targets/ROLES.md`. **PASS.**

### A.3 The quoted question (task item 3)
- I compared the quotation character by character with `data/src/P058/main.tex` lines 1110–1118 (arXiv:0905.3850v1). The only
  changes are:
  - `\mh` → `\cH`. NPS line 68 defines `\mh` as `\mathcal{H}`, so the rendered text is identical.
  - `\cite{Eroglu2007}` → `\cite{Er}`. The paper says that the citation label was adapted.
- Location: `data/pdf/P058.txt` (the text of the arXiv v1 PDF) puts the paragraph on p. 19. §5 "Remarks and open questions"
  starts on p. 18 (TeX line 1073). Page 1 of the PDF carries "arXiv:0905.3850v1 [math.CA] 23 May 2009". **PASS.**
- I checked the other NPS pointers in the same source:
  - p. 2 (TeX 182–188): Peres–Shmerkin, dim_H(C_a+λC_b) = min(d_a+d_b,1) for irrational θ and λ ≠ 0.
  - p. 5 (TeX 310–313): the dimension drop for rational θ and d_a+d_b ≤ 1, "See [9] for a proof", where [9] is Peres–Shmerkin.
  - §2.1 (TeX 352–356): η is Ahlfors-regular.
  - Theorem 1.1 (TeX 229–235): D(ν^λ) = min(d_a+d_b,1) for all λ ≠ 0 when log b/log a is irrational. NPS write 0<a,b<1
    there; the paper's restriction to (0,1/2) is harmless.
  - The closed-ball correlation integral (TeX 204–209).

  All are as cited.
- Scope: the abstract, §1.6 and §7 all say that the fixed irrational pair, in particular every explicit pair, remains open.
  **PASS.**

## B. The mathematics, line by line (task items 1 and 2)

### B.1 Preliminaries (§2)
- (F1)–(F3) are correct.
  - In (F1), |τ| ≤ a/(1−a) < 1 gives (1−2a)a^J ≤ |A| ≤ a^J.
  - In (F2), with j_0 = ⌈log(1/t)/ℓ_a⌉ we have P(J ≥ j_0) = (a^{j_0})^{d_a} ≤ t^{d_a}. Since a^{j_0} > at, also
    P ≥ (at)^{d_a} = ½t^{d_a}.
  - In (F3), |h_b| ∈ [1−2b, 1], and |∂_b h_b| ≤ 1/(1−b) + (1−b)/(1−b)² = 2/(1−b). Termwise differentiation is justified.
- The identity C_{ν^λ}(r) = P(|A+λB| ≤ r) is correct: the difference of two independent fair bits has the law of ε_j.
- The packing measure is defined as in Mattila §5.10, with diameters 2r_i ≤ δ. For s > 1, P^s_δ(F) ≤ δ^{s−1}(diam F + δ),
  so 𝒫^s ≡ 0 on ℝ.
- Lemma 2.3 is correct.
  - The reduction to ν*(G) ≤ L·P^s_δ(G) for all G ⊂ F and δ > 0 is valid, by countable subadditivity of ν* and monotonicity
    of P^s_0.
  - The Vitali covering theorem for Radon measures gives disjoint balls with ν*(G∖∪B_i) = 0, and then
    ν*(G) ≤ Σν(B_i) < LΣ(2r_i)^s ≤ L·P^s_δ(G).
  - The finite Borel measure ν on ℝ is Radon, so the theorem applies.
- Lemma 2.4 is correct. Disjoint closed balls of diameters in (2^{−l−1}, 2^{−l}] have centres more than 2^{−l−1} apart, so
  at most N_{l+1}(F) of them occur. The geometric tail then tends to 0.

### B.2 Section 3
- **Proposition 3.1** is correct with the constant 4^{1+s}.
  - The interval I^a_u + I^b_v has length ≤ r, contains x, and so lies in B(x,r).
  - ν(B(x,r)) ≥ 2^{−n−k} > (ar/2)^{d_a}(br/2)^{d_b} = ¼(r/2)^s.
  - Hence Σ(2r_i)^s < 4^{1+s}Σν(B_i) ≤ 4^{1+s} for δ ≤ 1.
- **Proposition B** is correct.
  - 𝒫^1(F) ≤ P^1_0(F) ≤ Leb(U) for every bounded open U ⊃ F (balls of diameter < dist(F, ℝ∖U) stay in U), and
    inf Leb(U) = Leb(F) for compact F.
  - Leb = ℋ^1 on ℝ.
  - Eroğlu's Theorem 2.13, checked on arXiv:math/0610891v1, requires only homogeneous Cantor sets with convex hull [0,1] and
    orientation-preserving maps. It has no dimension or θ hypothesis and gives ℋ^{d_a+d_b}(C_a+C_b) = 0. On the line
    d_a+d_b = 1 this is ℋ^1 = 0.
- **Proposition 3.2** is correct, and it is cited for exactly what [PS] and [Fa] prove.
  - ρ = a^p = b^q, and F is the attractor of the 2^{p+q} maps x ↦ ρx + t_{u,v}.
  - [Fa] §3, Example 2, gives dim_H F = lower box dimension = upper box dimension for every self-similar set in ℝⁿ, with
    no separation condition. I checked this on the journal PDF; the open set condition enters only afterwards, for
    0 < ℋ^s < ∞.
  - [PS], as reported in [NPS, p. 5], gives dim_H F < d_a+d_b for rational θ and d_a+d_b ≤ 1.
  - Lemma 2.4 concludes the proof.
- **Remark 3.4** is correct and makes Proposition 3.2 unconditional, for every value of d_a+d_b.
  - t_{1^p,0^q} = 1−a^p = 1−ρ = 1−b^q = t_{0^p,1^q}.
  - Hence at most 2^{p+q}−1 maps are distinct, and the upper box dimension is ≤ log(2^{p+q}−1)/log(1/ρ) < d_a+d_b.

### B.3 Section 4
- **Lemma 4.1**, with the hypothesis ν ≠ 0 as required by blind V3, is correct.
  - h is Borel, and Fatou gives ∫h dν ≤ M′.
  - Chebyshev gives ν(G) ≥ ν(ℝ)/2, with Θ^s_* < 2^{1−s}M′/ν(ℝ) = L on G.
  - Lemma 2.3 then gives 𝒫^s(supp ν) ≥ ν(ℝ)/(2L) = 2^{s−2}ν(ℝ)²/M′.
  - The convention "+∞ if M = 0" is consistent: M′ may be taken arbitrarily small.
  - (ii) is the contrapositive of (i).
- The transfer bounds (4.2) are correct, by monotonicity of C_ν.
- The overlap bounds (4.3) are correct.
  - k(n) satisfies ba^n < b^{k(n)} ≤ a^n, so η(Q) ∈ (½a^{ns}, a^{ns}].
  - The rectangles meeting Π^{−1}B(Π(p),a^n) are exactly those counted by M_n(p), and their projections lie in B(Π(p),3a^n).
  - Integrating against η gives a^{−ns}C_ν(a^n) ≤ ∫M_n dη ≤ 2a^{−ns}C_ν(3a^n).
- **Lemma 4.4** is correct, with the constant 2^s c/L.
  - η(limsup{M_n ≤ L}) ≥ limsup η{M_n ≤ L} ≥ c.
  - On that event, Θ^s_* ≤ 2^{−s}L.
  - Θ^s_*(ν,·) is Borel: r ↦ ν(B(x,r)) is right-continuous, so the lower limit may be taken over rational r.
  - Lemma 2.3, applied with every L′ > 2^{−s}L, gives the constant.

### B.4 Section 5: Theorem 5.1 and Theorem A
- **The inclusion.** b^mC_b = f_{b,0^m}(C_b) ⊂ C_b, so supp ν_b = C_a + b^mC_b ⊂ C_a + C_b (§2.1 and the start of §5).
- **Lemma 5.3 (transversality in b) holds for every pair of digit sequences with K < ∞.**
  - φ′ = b^{m+K−1}[(m+K)h_b + b∂_b h_b].
  - |h_b| ≥ 1−2b ≥ c_1, and b|∂_b h_b| ≤ 2b/(1−b) ≤ 2.
  - (m+K)c_1 ≥ 4 makes the bracket have the sign of ε′_K, with modulus ≥ (m+K)c_1/2.
  - Since |h_b| ≤ 1 and 1/b ≥ 2, b^{m+K−1} ≥ 2|b^mB_b|. Together these give |φ′| ≥ c_1(m+K)|b^mB_b|.
  - The event K = ∞ (B_b ≡ 0) has probability 0.
  - Remark 5.7 correctly explains why the factor b^m is needed (ε′ ≡ 1 gives B_b ≡ 1).
- **Lemma 5.4** is correct.
  - |A| − r ≥ |A|/2 and |A| + r ≤ 3|A|/2 on S.
  - The mean value theorem gives Leb(S) ≤ 4r/(c_1(m+K)|A|).
  - Since c_1 ≤ |h_b| ≤ 1, S ⊂ T_K(A).
- **Lemma 5.5** is correct.
  - N ∈ [N_0, N_1], and the sum is ≤ (N_1+1)/N_0.
  - Both cases give C_4. In the second case (N_1+1)/m < (log C_3 + mℓ_1 + log 2 + ℓ_2)/(mℓ_2) = C_4 exactly.
  - The strict inequality ℓ_1 > ℓ_2 is never used (O4).
- **The part Φ_1** is correct.
  - |A| < 2r and |A + b^mB_b| ≤ r give a^J < 2r/(1−2a) and c_1b^{m+K} < 3r.
  - Independence of A and B_b for fixed b, and (F2), apply.
  - Bases ≥ 1 and exponents ≤ 1 give the bound 6|I|/((1−2a)c_1b_1^m).
- **The part Φ_2** is correct.
  - Conditioning on K = k has probability 2^{−k−1}.
  - For each b ∈ T_k(A), 2^{−k} = (b^k)^{d_b} and b^k ≤ C_2|A|. Hence 2^{−k}r^{−s(b)} ≤ r^{−d_a}(C_2|A|/r)^{d_+}, using
    C_2|A|/r ≥ 2C_2 ≥ 1.
  - The ε-average is controlled through J ≤ j_r and the geometric sum with ratio a^{−(1−σ_+)} > 1.
  - It gives ≤ r^{d_a}/(2(1−2a)(1−a^{1−σ_+})), hence Φ_2 ≤ C_2^{d_+}C_4/(c_1(1−2a)(1−a^{1−σ_+})).
  - The constant (5.6) is the sum of the two bounds.
- **Constants recomputed independently** (`code_audit1/constants_check.py`):
  - C_4 = 1.7164, 1.5023, 1.1595, 5.2695 for ([0.1,0.2],7), ([0.3,0.4],21), ([0.45,0.49],200), ([0.001,0.25],8).
  - C_{a,I,m} = 1.2512·10^7 for a = 0.1, I = [0.1,0.2], m = 7. The Φ_1 term is 1.25·10^7 and the Φ_2 term is 1.19·10^4.
- **Tonelli and measurability** are correct.
  - (b,ε,ε′) ↦ A + b^mB_b is continuous on I × (product spaces), so the integrand of Φ is Borel.
  - b ↦ C_{ν_b}(r) is upper semicontinuous: the closed condition, continuity and reverse Fatou give this.
  - F_i is Borel, and Fatou gives ∫ liminf F_i ≤ C_{a,I,m}.
  - Lemma 4.1(i) applies to the probability measure ν_b, since the lower limit along 2^{−i} dominates the full lower limit.
- **Theorem A(i)** is correct.
  - b* < ½.
  - I_j = [b*/j, (1−1/j)b*] with m_j = ⌈4/(1−2(1−1/j)b*)⌉ satisfies the hypotheses of Theorem 5.1, and the I_j cover (0,b*).
- **Theorem A(ii)** is correct, with the measurability fix of blind V4.
  - (a,b) ↦ C_{ν^{(m)}_{a,b}}(r) is upper semicontinuous on the open set D, so Ψ_m and Z are Borel.
  - D∖Z avoids the exceptional set, by Lemma 4.1(i).
  - The section Z_a lies in ∪_j{b ∈ I_j : Ψ_{m_j}(a,b) = ∞}, which is null by Theorem 5.1.
  - Tonelli on the Borel set Z gives Leb²(Z) = 0.
- **Remark 5.8** is correct, given the cited projection theorem.
  - C_a + λC_b is similar to the projection of C_a × C_b in direction (1,λ).
  - ℋ^s(C_a × C_b) > 0 by Ahlfors regularity [NPS, §2.1], and s < 1.
  - Invariance holds in both directions: a(C_a+λC_b) ⊂ C_a + aλC_b and λC_b ⊂ (λ/b)C_b. Conversely, C_a + λC_b is a union of
    two translates of a(C_a + (λ/a)C_b), and of two translates of C_a + λbC_b.
  - The last sentence, that a full-measure invariant set need not contain 1, is correct.

### B.5 Section 6
- **Lemma 6.1** is correct, including C_R and the support statement, which is restricted to λ > 0 as blind E1 requires.
  - Each of the events (J=j, K=k, σ, σ′) has probability 2^{−j−k}/16.
  - On it, A = σ(1−a)a^j + a^{j+1}A_1, and the analogous formula holds for B, with A_1, B_1 independent of the event.
  - **Same signs.** The contribution is ≤ r^s/(2(1−2a)(1−2b)).
  - **Opposite signs.** Here A + B = σa^j[X̃ − λỸ] in law, using the symmetry (A_1,B_1) ↦ (−A_1,−B_1). The terms with a^j < 2r
    force (1−2b)b^k < 3r and contribute ≤ 3r^s/(1−2b).
  - **Weights.** 2^{−j−k} = (a^j)^s λ_{jk}^{d_b}.
  - **Support.** λ ≥ X̃ − ρ ≥ 1−2a−ρ and (1−2b)λ ≤ 1+ρ.
- **Lemma 6.2** is correct.
  - (a) follows from Tonelli and Ỹ ≥ 1−2b.
  - (b) λ ∈ [¼, 9/4], since ρ/(2(1−b)) ≤ ρ ≤ ¼.
    - X̃ − λỸ = (1−b)(λ_*−λ) + aA_1 + λbB_1.
    - (F2) with t = ρ/(4a) ≤ 1 and with t = ρ/(4λb) ≤ 1 gives the factors 4^{−d_a}ρ^{d_a} ≥ ¼ρ^{d_a} and
      (4λ)^{−d_b}ρ^{d_b} ≥ (1/9)ρ^{d_b}. Hence g ≥ 1/36.
  - (c) At λ = λ_* the first term vanishes, and the rescaling by a gives C_{ν^{λ′}}(ρ/a).
- **Proposition 6.3** is correct, with k ≥ 0 in N(r) as the hostile audit and E3 require.
  - λ_{jk} ≥ ¼ gives λ^{d_b} ≥ ¼, and 8·4·36 = 1152.
- **Proposition 6.4** is correct, with α irrational and j_1 ≥ 1 as the hostile audit and E4 require.
  - **Step 1.**
    - |λ_{jk} − λ_*| ≤ λ_*(e^t − 1) ≤ 2te^{1/2} ≤ 4t.
    - λ_{jk} < 2e^{1/2} < 4, while k ≤ −1 and j ≥ 1 would give λ_{jk} ≥ 1/(ab) > 4.
  - **Step 2.**
    - β(α) = ∞ gives infinitely many q with ‖qα‖ ≤ e^{−2Iℓ_a q}.
    - Density of the orbit gives j_1 ≥ 1.
    - t_i ≤ ℓ_b(I+1)e^{−2Iℓ_a q} ≤ a^{n_0}e^{−Iℓ_a q}/8 ≤ ρ_i/8.
    - r/a^{j^{(i)}} = ρ_i ≤ ρ_* ≤ ¼ gives a^{j^{(i)}} ≥ 2r.
    - Hence N(a^n) ≥ I+1.
  - The integer called I clashes with the interval I of §5, which also appears in §6.4 (O5).
- **The paragraph after Proposition 6.4** is correct.
  - For rational α, Remark 3.4 and Lemma 4.1(ii) give the conclusion.
  - {β = ∞} = ∩_{M,Q}∪_{q≥Q}{‖qα‖ < e^{−Mq}} is a G_δ containing ℚ, hence dense, and it is null by Borel–Cantelli.
  - The step "intersect with the irrationals (a dense G_δ) and apply Baire" is left implicit (O6).
  - Pulling back by the diffeomorphism b ↦ ℓ_a/ℓ_b gives the claim, and limsup r^{−s}C_ν(r) = ∞ follows from Proposition 6.4.
- **§6.4** is correct.
  - Corollary 6.6 follows from (6.5), (4.2) and Lemma 4.1(i).
  - The identity (6.7) follows from Tonelli.
  - (ML-E) ⇒ (ML): if 𝓔 ≥ M near 0, then I^{(δ)} ≥ sM log(u_0/δ).
  - A negative answer ⇒ (ML-E) fails, by Lemma 4.1(ii).
  - [NPS, Theorem 1.1] ⇒ 𝓔(r) = r^{o(1)}.
  - The averaged bound ∫_I I^{(δ)} db ≤ 2|I| + C_{a,I,m} log(1/(2δ)) holds: ∫_{1/2}^∞ su^{−s−1} du = 2^s ≤ 2, and (5.2)
    covers u ≤ ½.
- **Remark 6.8** is correct.
  - |log x − log y| ≤ 4|x − y| on [¼,∞).
  - The counted j satisfy ‖jα − x_*‖ ≤ C_5a^{n−j′} with C_5 = 2/(ℓ_b(1−b)).
  - The recursion d_{i+1} ≥ d_i + (c_α/(2C_5))a^{−d_i} gives O(1 + log* n) counted indices, with a constant depending on
    (a, b, α).
  - The remark states correctly that this does not prove (ML).

### B.6 Statements in §1 and §7
- §1.2 is correct. Finiteness comes from Proposition 3.1, 𝒫^s ≡ 0 for s > 1 from §2.3, and the three bullet points follow from
  Propositions B and 3.2.
- §1.3 matches Theorem A, Proposition B and Theorem 5.1.
- **§1.5, line 132, is false as written (R1).** It says: "the projection theorem gives 𝒫^s(C_a+λC_b) > 0 for almost every λ > 0
  and every pair (Remark 5.8)".
  - Remark 5.8 and the projection theorem of [PSS] require s < 1 (0 < t < 1).
  - For s > 1 the claim is false, since 𝒫^s vanishes on every subset of ℝ (§2.3).
  - For s = 1 the cited theorem does not apply.
  - The sentence needs "with s < 1". Nothing else in the paper depends on the sentence.
- §1.4 has two imprecise phrases, which are optional fixes O2 and O3:
  - "g(λ,·) has a spike" should be "g(·,ρ) has a spike", as in the paragraph after Lemma 6.2.
  - The sum is over k ≥ 0 and the j with a^j ≥ 2r, not over all j, k ≥ 0.
- §7 is correct.
  - The claim after Problem 1 that 𝒫^s = 0 forces Θ^s_* = ∞ ν-a.e. holds: otherwise {Θ^s_* < L} is a Borel set of positive
    measure for some L, contradicting Lemma 2.3.
  - r^{−s}C_ν(r) = r^{o(1)} follows from [NPS, Theorem 1.1].
  - For the numerical sentence see §F (O1).

### B.7 Coverage: every result stated as proved (task item 2)
The constructor's numbering differs from the paper's. In the left column, "as X" gives the result's number in `AUDIT.md`.

| Paper | Hostile audit + blind | This audit |
|---|---|---|
| Prop. 3.1 | hostile (as Prop. 2.1) + V1 | proof and 4^{1+s} checked |
| Prop. B | hostile (as Prop. 3.1) + V2 | checked; [Er, Thm 2.13] read |
| Prop. 3.2 | hostile; conditional on [PS], [Fa] | citations exact; Remark 3.4 proves it outright |
| Lemmas 2.3, 2.4; Remark 3.4 | standard / hostile (exact overlap) | fully proved in the paper |
| Lemma 4.1 (ν ≠ 0) | hostile + V3 | checked, constant 2^{s−2}ν(ℝ)²/M |
| Lemma 4.4, (4.2), (4.3) | hostile (as Lemma 4.2) | checked, constant 2^s c/L |
| Thm 5.1, Lemmas 5.3–5.5 | hostile (as Thm A, every constant) + V4 | checked; constants recomputed |
| Thm A(i), (ii) | hostile (as Cor. A) + V4 (measurability fix) | checked; fix is in the paper |
| Remarks 5.7, 5.8 | not separately verified | fully proved (5.8 given [PSS]) |
| Lemma 6.1 (λ > 0), Lemma 6.2 | hostile + E1, E2 | checked |
| Prop. 6.3 (k ≥ 0), Prop. 6.4 (α ∉ ℚ, j_1 ≥ 1) | hostile (with fixes) + E3, E4 | checked; fixes are in the paper |
| Paragraph after Prop. 6.4 | not separately verified | fully proved except the implicit Baire step (O6) |
| Cor. 6.6, (6.7), (ML-E), averaged bound | hostile (ML/ML-E reduction) | fully proved |
| Remark 6.8 | not separately verified | fully proved |

## C. The flagged items of STATUS.md

1. **Remark 3.4** is fully proved (B.2).
2. **Lemmas 2.3 and 2.4** are fully proved (B.1). Lemma 2.3 uses only the Vitali theorem for Radon measures.
3. **Constants of Lemmas 4.1 and 4.4.** Both are proved: 2^{s−2}ν(ℝ)²/M and 2^s c/L (B.3).
4. **Theorem A(ii)** is fully proved: Borel Ψ_m, Borel Z, and Tonelli on the plane (B.4).
5. **Remark 5.8** is fully proved, given the cited projection theorem. That theorem was checked through [Ma04, §2] and the
   zbMATH review of [PSS] (§E).
6. **The paragraph after Proposition 6.4** is correct. One Baire step is implicit (O6, optional).
7. **§6.4** is fully proved (B.5).
8. **Remark 6.8** is fully proved, and it correctly says that it controls only the visits to the window around λ_*.
9. **Text written by the writer** (§1.2, §1.4, §1.6, §7) is correct apart from the optional wording in §1.4 (O2, O3). The
   false sentence R1 is in §1.5, which is not on this list.
10. **Appendix A.** Every number was checked against `code/` (§F). The numbers are right; one sentence miscounts the pairs
    (R2), and one phrase is loose (O8).
11. **Literature pointers.** They are now checked against the sources, except [PSS] (closed access) and the book [Ma] (§E).

## D. Credits (task item 4)
- The abstract and §1.5 say that Theorem A is new as far as the authors can tell, and that its proof is a routine combination
  of the transversality method of Peres–Solomyak [PSo] (1998) and the packing-measure argument of Peres–Simon–Solomyak [PSS]
  (2000). This matches the hostile audit and the task.
- §1.5 says that the subset C_a + b^mC_b is the device of [PSo, §2]. This is accurate; see §E.
- Proposition B is presented as an immediate consequence of Eroğlu's theorem, not stated elsewhere as far as the authors know.
- §6 is described as new as far as the authors can tell, and elementary.
- [Or] (arXiv:1212.4813v1) is described accurately:
  - the maps x/4, (x+1)/4, (x+u)/4, with u = Σ4^{−λ_j} and λ_j ∈ {3^{3^j}, 3^{3^j}+1};
  - dim_H = log 3/log 4, via a theorem of Hochman;
  - 𝒫^t(K) = 0, through infinite lower densities;
  - the answer to Question 2.3 of the Peres–Solomyak survey.
- Proposition 6.4 is fairly called a weaker analogue of Orponen's mechanism.
- The only nuance is that Orponen's Question 1 concerns self-similar sets K ⊂ ℝ, whereas the paper omits "in ℝ" (O7). **PASS.**

## E. Bibliography (task item 5)

**Metadata.** `code_audit1/crossref_check.py` (output in `crossref_check_output.txt`) compares all nine DOIs with Crossref.
- Title, authors, journal, volume, issue, pages and year agree for [Er], [Fa], [NPS], [Or], [PS], [PSS] and [PSo].
- [Ma04]: Crossref has no issue number. The journal PDF header reads "Publ. Mat. 48 (2004), 3–48", and the DOI suffix 48104
  encodes vol. 48, no. 1, as cited.
- [TT]: Crossref lists the pages as "679-679", an error in the deposit. zbMATH (Zbl 0537.28003) gives 679–699, as cited.
- [Ma] (book, no DOI) is cited correctly as Cambridge Studies in Advanced Mathematics 44, 1995.

**Content pointers.** The open-access AMS PDFs were blocked by a bot check; I obtained them from the Internet Archive and kept
them in `/tmp/pa1_lit/`.
- **[PSo, §2]** is correct. §2 ("Absolutely continuous convolutions and proof of Theorem 1.1") contains:
  - Lemma 2.2, the derivative bound |φ′(λ)| ≥ ½kδ_Iλ^{k−1} for pairs with |ω∧τ| = k ≥ N_I;
  - in the proof of Theorem 1.1(a), the sentence "we need to restrict the measure μ to a fixed cylinder set W of the order N_I
    given by (17)", with support K + Π_λ(W) ⊂ K + C_λ.

  The parameter is the contraction ratio λ. This is exactly the device described in §1.5. The paper's Lemma 5.3,
  |φ′| ≥ c_1(m+K)|b^mB_b|, is the analogue of Lemma 2.2.
- **[Fa]** is correct. §3, Example 2, proves dim_H F = lower and upper box dimension for every self-similar set in ℝⁿ, without
  the open set condition (see B.2).
- **[TT]** is correct. It introduces packing measure, and Theorem 5.4 is the density theorem. Its lower half,
  φ-p(E) ≥ μ(E)·inf_{x∈E} limsup_{r→0} φ(2r)/μ(B_r(x)), is Lemma 2.3, in the same diameter normalization. The "cf." is apt.
- **[PSS]**: the PDF is closed access and was not read. The paper's description agrees with two sources:
  - Mattila's survey [Ma04, §2, p. 16]: "Peres, Simon and Solomyak have shown … that M^*_s can be replaced by s-dimensional
    packing measure", in the Corollary for H^s(A) > 0, 0 < s < m.
  - The zbMATH review Zbl 0963.28008, retrieved through the zbMATH Open API: for 1/5 < r < 1/3, the set of sums Σa_n r^n with
    a_n ∈ {0,1,u} has zero Hausdorff and positive finite packing measure for almost every u in a nonempty interval, and the
    packing result comes "from a general complement to Marstrand's projection theorem … for an arbitrary Borel set".

  The paper says "They deduced, for instance, …". Strictly, only the packing half is deduced from the projection theorem; the
  wording is acceptable.
- **[Ma]**: the book was not accessible.
  - Theorem 6.11 as the density theorem for packing measure is corroborated by an independent citation of
    "[Mattila 1995, Theorem 6.11]" for that theorem, in Proc. Amer. Math. Soc. (2014), doi:10.1090/S0002-9939-2014-11962-9.
  - Theorem 2.8 (Vitali for Radon measures) and §5.10 (packing measure) are not checked. They agree with the numbering used by
    the hostile and blind audits.
  - The paper proves Lemma 2.3 itself, so nothing depends on these numbers.
- [Er] Theorem 2.13, [Or], [Ma04] §2 and the [NPS] pointers were read in the sources (A.3, B.2, D). [PS] is cited only through
  [NPS, pp. 2, 5], and those pages say what the paper says.

## F. Appendix A and the numerical sentence of §7

**Reproduction.**
- The code md5s match STATUS.md for all nine files.
- I re-ran five scripts in `/tmp/pa1_code`: `derivative_check.py`, `phi_check.py crosscheck`, `corr.py irr1 rat1 near irr3`,
  `bb.py near 1 24` and `bb.py irr3 1 22`. All five outputs are byte-identical to the repository files.
- The heavy runs (`bb.py` irr1/irr5/irr6, `ld.py`, `phi_check.py theoremA`, `phi_deep.py`, `transv_*`) were not re-run. Their
  quoted numbers were checked against the output files.

**Table 1.**
- **Rows from `bb.py`.** Each range is the minimum lower bracket and maximum upper bracket over the listed radii, excluding
  r < 10^{−27} as stated:

  | Pair | Range | Minimum at | Maximum at |
  |---|---|---|---|
  | (0.05,0.07) | [0.5599, 0.9579] | n=11 | n=1 |
  | (0.1,0.13) | [0.6417, 1.1202] | n=20 | n=25 |
  | (0.1,0.2) | [0.7912, 1.1842] | n=5 | n=8 |
  | (0.15,0.2) | [0.9052, 1.2505] | n=10 | n=12 |

- **Rows from `corr.py`.** (0.15,0.27): 1.1608 to [1.5572,1.5886]. (0.01,0.1): 0.9174 to [2.1309,2.2523], and [1.9073,2.4796]
  at n=10. (1/9,1/3): 0.9458 to [3.3990,3.7032]. The critical pair: 1.2398 to [3.2596,3.4154].
- **The θ and s columns** were recomputed (`constants_check.py`), and b*(0.2) = 0.29597.
- **Cross-checks.**
  - At (0.1,0.13) and r = 10^{−9}, `corr.py` gives [1.0612,1.0694] and `bb.py` gives [1.0647,1.0659].
  - The `phi_check` crosscheck brackets contain the `bb.py` brackets for n ≤ 11, at the printed precision.
  - The `corr.py` and `bb.py` brackets intersect at every common radius for irr1, irr3 and near.
- **Text after the table.**
  - For (0.1,0.13), the maxima are at n = 1, 9, 17, 25, and log a/log b = 1.1286.
  - For (0.01,0.1001), the bracket at n=4 is [1.1527,1.1595], and the range for 5 ≤ n ≤ 24 is [0.8368,1.0821].
  - The rational and critical pairs increase monotonically.
- **R2.** The sentence "For the four irrational pairs with s<0.8" is a miscount. Table 1 lists five irrational pairs with
  s < 0.8; the fifth, (0.01,0.1001) with θ = 0.49978 and s = 0.4517, is discussed separately later in the same paragraph.
- **O8.** "first follow those of the rational pair … up to the bracket [1.1527,1.1595] at n=4" is loose. The two pairs agree
  within 0.01 for n ≤ 3, but at n=4 the rational pair has 1.2390.
- **§7 (line 615).** Over the first four pairs the values lie in [0.5599,1.2505] ⊂ [0.55,1.26], and the smallest radii are
  2.92·10^{−12}, 10^{−20}, 9.54·10^{−27} and 10^{−27}. So the sentence is true. With the indefinite article it is also true of
  the fifth pair, whose range is [0.8368,1.1595], down to 1.02·10^{−24}. Aligning it with R2 is optional (O1).

**Local densities.** All figures match `ld_*_output.txt`:
- (0.1,0.13): 1.5469, 0.4579, 0.3241.
- (0.15,0.2): 2.4434; medians 0.4391–0.7433; 0.003·300 = 1 point.
- (1/9,1/3): 0.5189 → 3.6325, 132.85, 67.3%.
- The critical pair: 0.5080 → 2.3849.

**Theorem 5.1 numerics.**
- c_1 = 0.6, σ_+ = 0.7317 and C_{a,I,m} = 1.2512·10^7 were recomputed.
- From `phi_check.py theoremA`: [5.317,5.485] at r = 10^{−2}; [107.350,107.922] at r = 10^{−11}; |I|·mean = 10.79.
- From `phi_deep.py`: 90.847 at 10^{−6}; 106.18–107.48 for 10^{−13} ≤ r ≤ 10^{−10}; 189.91 at b = 0.10140, r = 10^{−10}.

**Transversality and counting.**
- `derivative_check.py`:
  - It computes |φ′|/(c_1(m+K)|b^mB_b|) as |bracket|/(b·c_1(m+K)|h_b|), with m = ⌈4/c_1⌉ = 7, 21, 8, 200, 2000.
  - It uses 20000 sequences (5000 for the last interval) and grids of 4001 points.
  - The minimum ratio is 7.0000, with no sign changes.
- `transv_check.py`:
  - It ran 4000 trials per configuration, one third adversarial; A is built greedily from 80 digits.
  - Cases tested: 11913, 10436, 11975 and 0. Maximum ratios: 0.0662, 0.0501, 0.0709.
  - In the third configuration 100 sequences were flagged; `transv_flags.py` shows that all 100 have only exactly-zero
    increments.
- Lemma 5.5 sums: maxima 0.5699, 0.3980, 0.1481, 1.7101. My own brute force over Λ ∈ [0,400] in steps of 0.01 reproduces all
  four, against C_4 as above.

The appendix correctly says that the computations are evidence only, and no statement depends on them.

## G. Verdict and fixes

**PASS WITH FIXES.** Each fix gives the exact text in `main.tex` and its replacement. Line numbers refer to the audited file
(md5 28eb6ace…).

Every quoted original string occurs exactly once in `main.tex`. I applied all of R1, R2 and O1–O8 to a copy in
`/tmp/audit1_fixed/`, and the copy builds in four clean passes to 14 pp. with no warnings.

### Required

**R1** — line 132 (§1.5 "Relation to earlier work", second paragraph, third sentence). Replace

`Applied to $F=C_a\times C_b$, the projection theorem gives $\cP^s(C_a+\lambda C_b)>0$ for almost every $\lambda>0$ and every pair (Remark~\ref{rem:lambda}); the question concerns the single value $\lambda=1$.`

by

`Applied to $F=C_a\times C_b$, the projection theorem gives $\cP^s(C_a+\lambda C_b)>0$ for almost every $\lambda>0$ and every pair with $s<1$ (Remark~\ref{rem:lambda}); the question concerns the single value $\lambda=1$.`

The reason is that [PSS] needs 0 < t < 1, and Remark 5.8 assumes s < 1. For s > 1, 𝒫^s ≡ 0 on ℝ, so the sentence as written
is false.

**R2** — line 645 (Appendix A, first sentence of the paragraph after Table 1). Replace

`For the four irrational pairs with $s<0.8$, the values stay in a bounded range, without visible trend, over all computed radii.`

by

`For the first four pairs of Table~\ref{tab:corr}, which are irrational with $s<0.8$, the values stay in a bounded range, without visible trend, over all computed radii.`

The reason is that Table 1 has five irrational pairs with s < 0.8. The fifth, (0.01,0.1001), is treated separately in the same
paragraph.

### Optional
- **O1** (line 615, §7): replace `for four irrational pairs with $s<0.8$,` by
  `for the first four pairs of Table~\ref{tab:corr}, which are irrational with $s<0.8$,`.
- **O2** (line 126, §1.4): replace
  `The function $g(\lambda,\cdot)$ has a spike of height at least $\frac1{36}$ when $\lambda$ is very close to $\lambda_*=(1-a)/(1-b)$`
  by
  `For small $\rho>0$ the function $g(\cdot,\rho)$ has a spike of height at least $\frac1{36}$ and width of order $\rho$ at $\lambda_*=(1-a)/(1-b)$`.
- **O3** (line 126, §1.4): replace `a weighted sum, over $j,k\ge0$, of normalized cross-correlations` by
  `a weighted sum, over $k\ge0$ and the $j\ge0$ with $a^j\ge2r$, of normalized cross-correlations`.
- **O4** (line 357, §5.2): replace `so that $\ell_1>\ell_2>\log2$` by `so that $\ell_1\ge\ell_2>\log2$`. The interval I is not
  required to be nondegenerate, and the strict inequality is not used.
- **O5** (lines 534–538, Step 2 of the proof of Proposition 6.4): rename the integer `$I$` to `$H$` in every occurrence in
  Step 2. That means `Fix an integer $I\ge1$`, the exponents `2I\ell_aq` and `I\ell_aq`, `8(I+1)\ell_b`, `n=j_1+Iq+n_0`,
  `0\le i\le I`, `(I+1)e^{-2I\ell_aq}`, `a^{(I-i)q+n_0}`, `The $I+1$ indices`, `N(a^n)\ge I+1`, `(I+1)/1152` and
  `Since $I$ is arbitrary`. The reason is that I denotes the interval [b_1,b_2] in §5 and in §6.4.
- **O6** (line 541): replace `it is null by the Borel--Cantelli lemma; and $b\mapsto\ell_a/\ell_b$` by
  `it is null by the Borel--Cantelli lemma; its intersection with the irrationals is again a dense $G_\delta$, by Baire's theorem; and $b\mapsto\ell_a/\ell_b$`.
- **O7** (line 134, §1.5): replace `whether every self-similar set of Hausdorff dimension $t\in(0,1)$` by
  `whether every self-similar set in $\R$ of Hausdorff dimension $t\in(0,1)$`.
- **O8** (line 645, Appendix A): replace
  `the values first follow those of the rational pair $(0.01,0.1)$, up to the bracket $[1.1527,1.1595]$ at $n=4$, and then stay`
  by
  `the values first follow those of the rational pair $(0.01,0.1)$, within $0.01$ for $n\le3$, reach the bracket $[1.1527,1.1595]$ at $n=4$ (against $1.2390$ for the rational pair), and then stay`.

Finished 2026-12-08 (about 1.5 h). Scratch files in `code_audit1/`:
- `crossref_check.py` and its output;
- `constants_check.py` and its output.

## Re-review of revision 1

**Verdict: PASS.** Revision 1 is `main.tex` md5 798c03a416d40d40a05c5cda0304e672 (699 lines) and `main.pdf` md5
8d8248f7ee2871610428f4fa04581902 (15 pp.). It applies both of my required fixes correctly. The other auditor's additions
are accurate, and nothing else changed. I re-reviewed on 2026-12-08 around 16:00 UTC; I read `REVISIONS.md` but still not
`AUDIT_paper_2.md`. Third-party PDFs were again kept in `/tmp` only.

### Scope of the changes
`git diff 86a49a7 -- paper/packing-cantor-sums/main.tex` shows 5 insertions and 2 deletions. The audited copy in 86a49a7 has
md5 28eb6ace…. The changes are:
- line 132 (§1.5): fix 1, the Peres–Solomyak Theorem 1.1(a) sentence, the Peres–Simon–Solomyak contraction-ratio sentence
  citing [So23, §§4.1, 5], and the replacement of the "did not find in those papers" sentence;
- line 645 (Appendix A): fix 2;
- three new lines 690–692: the bibliography entry [So23].

Nothing else changed: no other statement, proof, constant, label or environment, nor the preamble, author line, abstract or
acknowledgment. The label numbering is therefore unchanged. The extra page comes from the added text.

### My two fixes
- **Fix 1 (R1).** The sentence now reads "for almost every $\lambda>0$ and every pair with $d_a+d_b<1$
  (Remark~\ref{rem:lambda})". Since §1.2 fixes s = d_a + d_b throughout, this is exactly my "with $s<1$", and more explicit.
  It agrees with Remark 5.8 and with the s < 1 hypothesis of [PSS]. Correct, and at least as precise.
- **Fix 2 (R2).** The appendix now reads "For the first four pairs of Table~\ref{tab:corr}, which are irrational with $s<0.8$,
  …", verbatim. Correct.

### The other auditor's additions
- **[So23] bibliographic data.** Crossref gives "Notes on the Transversality Method for Iterated Function Systems—A Survey",
  Boris Solomyak, *Mathematical and Computational Applications* 28, issue 3, article 65, published 2023-05-04 (MDPI, CC BY
  4.0), doi:10.3390/mca28030065.
  - The entry matches in author, title, journal abbreviation, volume, year, issue, article number and DOI.
  - It is placed alphabetically, between [PSo] and [TT].
- **[PSo, Theorem 1.1(a)]**, checked on the journal PDF:
  - Theorem 1.1(a) is for compact K ⊂ ℝ and an interval J on which {C_λ} satisfies strong separation. For a.e. λ ∈ J with
    dim_H K + dim_H C_λ < 1, it gives dim_H(K + C_λ) = dim_H K + dim_H C_λ.
  - Their K_λ = (1−λ){Σa_nλ^n : a_n ∈ {0,1}} (their (1)) is the paper's C_λ, and strong separation holds exactly for λ < ½,
    so J = (0,½) is allowed.
  - In "Example: The Cantor sets K_λ" (Figure 1) they state that Theorem 1.1(a) gives dim_H(K_γ+K_λ) = dim_H K_γ + dim_H K_λ
    for a.e. point on each horizontal (and vertical) line of the region where the dimensions sum to less than 1.
  - So the paper's sentence is correct, including the quantifiers ("for every compact K … almost every b"), the consequence
    for K = C_a with b ∈ (0, b*(a)), and "as they note in their discussion of the sets K_γ+K_λ".
- **[PSS] with the contraction ratio as the parameter**, checked on the open-access PDF of [So23]:
  - §4.1 defines Λ_λ = {Σa_nλ^n : a_n ∈ {0,1,3}} with λ "the contraction coefficient", s_λ = log 3/|log λ|, and the
    subcritical range λ ∈ (¼,⅓). It says: "It was shown by Y. Peres, K. Simon, and the author [29] … that for Lebesgue-a.e.
    λ in this range the Hausdorff measure is zero, whereas the packing measure is positive and finite."
  - §4.2 defines the families {x ↦ λx + d_j}, with λ the parameter and similarity dimension log m/(−log λ), and the
    transversality condition for them.
  - §5 says that in [29] "under the transversality condition in the 'subcritical' parameter region, the packing measure of
    the attractor in its dimension is positive and finite for almost every parameter".
  - The survey's [29] is [PSS] (Israel J. Math. 117 (2000), 353–379).
  - The publisher's abstract of [PSS] adds that this behaviour "is typical in various families of self-similar sets".
  - The paper's sentence is a faithful summary. The family and the definition of transversality are in §4.2 rather than in
    the cited §§4.1 and 5; this is harmless.
- **The replaced "not found" claim.** The new sentence ("As in the families of \cite{PSS} just mentioned, the exponent
  $s(b)=d_a+d_b$ varies with the parameter; here this is handled by …") is accurate, given the preceding sentence. The three
  places it names are where §5 handles the varying exponent: the localization in Lemma 5.4, the identity 2^{−k} = b^{kd_b} in
  §5.3, and Lemma 5.5.
  - The remaining novelty claim ("we found no earlier statement on the packing measure of C_a+C_b for almost every pair") is
    consistent with both additions. [PSo] concerns dimension, and [PSS] concerns homogeneous self-similar families, which
    C_a + C_b with b varying is not.

### Build and records
- **Build.** A `/tmp` copy (`/tmp/audit1_rev1/`) built in four `pdflatex` passes, each with exit code 0. The log has no
  warnings, no undefined references and no over- or underfull boxes. The result has 15 pp. and the same size as the
  repository PDF (422821 bytes).
  - With `SOURCE_DATE_EPOCH=1796745015` (2026-12-08 15:50:15 UTC, the PDF's CreationDate) and `FORCE_SOURCE_DATE=1`, the md5
    is 8d8248f7ee2871610428f4fa04581902, identical to the repository PDF.
  - The `\fixedpairfalse` variant builds cleanly to 11 pp.
- **Records.**
  - STATUS.md lists `main.tex` 798c03a416d40d40a05c5cda0304e672 (699 lines) and `main.pdf` 8d8248f7ee2871610428f4fa04581902,
    15 pp. Both match the files, and the line count matches too.
  - The md5 recorded for this report before this section (48225d1cc789482812d8305d39eadece) also matches.
- **Author line and acknowledgment.** Both are unchanged; the required acknowledgment sentence is still the only such
  mention in the source and the PDF text.

**Re-review verdict: PASS.**
