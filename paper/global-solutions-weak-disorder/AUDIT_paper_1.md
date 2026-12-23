Curated by Paata Ivanisvili

# Paper audit 1 — "One force, one solution in weak disorder" (N214), draft 1

22 December 2026, 03:20–03:55 PT (Pacific time).

- Audited file: `main.tex`, md5 88484f9aa789c6062d1587f9d00fdb3f at the start and at the end (760 lines, 19 pages).
- Fixes: `code_audit1/fixes.diff`, md5 a83285ff29648b803fda9ee81ea79bcc (6 hunks; `patch -p1` inside the paper folder; tested on a fresh copy; three runs of pdflatex, 19 pages, no warnings, no overfull or underfull boxes).

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 8.**

All proofs of Sections 2–6 were read line by line, twice, and every step was derived again. They are complete and correct. The MINOR items concern wording, credits and one implicit condition; no theorem changes.

## 1. Issues

Each old text occurs exactly once in `main.tex`.

**M1 (Section 1.1, sense of the conjecture).** The source says only that the solutions "approach each other". The paper proves this from the remote past almost surely, as t → ∞ in probability, and almost surely under a power bound, and it shows that the almost sure version for all sublinear data is false. So the reader should be told at the quotation that the mode of convergence is not specified there.
- Old: `They do not name a class of potentials. The general form,`
- New: `They do not name a class of potentials, and they do not say in which sense the solutions approach each other. The general form,`

**M2 (Section 1.1, scope of the claim).** (a) "Gaussian potentials that are white in time and of finite range in space" is wider than the theorem: the kernel φ has to be non-negative (for φ of any sign only small β is covered, Remark 7.1). (b) The source says that for the weak-disorder case "one needs to consider the parabolic Anderson model, which is discrete in space and continuous in time". The paper works on ℝ^d, and only outlines the lattice case in the L² region; this should be visible at the place where the plan of the source is described.
- Old: `by means of a factorization formula for the partition functions.` + empty line + `We prove the conjecture for Gaussian potentials that are white in time and of finite range in space, for every coupling`
- New: `by means of a factorization formula for the partition functions, in the setting of the parabolic Anderson model on $\Z^d$ (see Remark~\ref{rem:lattice}).` + empty line + `We prove the conjecture on $\R^d$ for Gaussian potentials that are white in time and mollified in space by a non-negative kernel of compact support, for every coupling`

**M3 (Section 1.2, the critical value).** [MSZ16] and [CNN22] assume that φ is smooth and even; here φ is only bounded, measurable, non-negative, of compact support. The facts are true for these φ: let c = E Z_∞. By Fatou's lemma Z_∞ ≥ ∫ Z^{z,k}_{0,0} Z_{k,∞}(z) dz, and both sides have the mean c, so they are equal almost surely; hence E[Z_∞ | F_k] = c Z_k, and k → ∞ gives Z_∞ = c Z_∞. So either Z_∞ = 0 almost surely, or c = 1, and then (Z_T) is uniformly integrable and Z_∞ > 0 almost surely by the 0–1 law used at (3.1). β_c > 0 follows from a second moment. The proofs of the paper use only β < β_c and (3.1), which is proved there.
- Old: `and $0<\beta_c\le\infty$ \cite{MSZ16}, \cite[Section~1.2]{CNN22}.`
- New: `and $0<\beta_c\le\infty$ \cite{MSZ16}, \cite[Section~1.2]{CNN22}; in these papers $\phi$ is smooth and even, which is not needed for these facts.`

**M4 (Section 1.4, Moments).** The theorem of [He26] is stated for a fixed smooth, radial, compactly supported probability density φ.
- Old: `In the present model He \cite[Theorem~1]{He26} (unrefereed preprint) states that`
- New: `In the present model, for smooth and radial $\phi$, He \cite[Theorem~1]{He26} (unrefereed preprint) states that`

**M5 (Section 1.4, credit).** The sentence speaks of small coupling, but [Dun20, Theorem 1.1] gives stationary solutions of the Burgers equation for d < 4 without a restriction on the strength of the noise.
- Old: `\cite{Dun20} for $d=3$, and`
- New: `\cite{Dun20} for $d=3$ and every coupling, and`

**M6 (proof of Lemma 5.3, implicit condition).** Lemma 5.1 is applied to (y_1,t_1) with this D; it needs t_1 − s ≥ 2D. In the case |s| ≥ 4D this holds if D ≥ |t_1|, which can be arranged by the choice of C_1, but is not said.
- Old: `with $C_1$ so large that Lemma~\ref{lem:straight} applies to $(y_1,t_1)$ with this $D$.`
- New: `with $C_1$ so large that $D\ge|t_1|$ and that Lemma~\ref{lem:straight} applies to $(y_1,t_1)$ with this $D$ if $t_1-s\ge2D$; the last condition holds if $|s|\ge4D$.`

**M7 (proof of Lemma 5.3).** Lemma 5.2 has two sets G_1, G_2; only G_1 is defined here.
- Old: `is at most $C(D\la V\ra)^C$. Use Lemma~\ref{lem:compare}.`
- New: `is at most $C(D\la V\ra)^C$. Use the upper bound of Lemma~\ref{lem:compare}, with $G_2=\R^d$.`

**M8 (Section 1.4 and Remark 7.2, missing credit).** The factorization formula for the parabolic Anderson model on ℤ^d, which the source announces ("will be published elsewhere"), has appeared: T. Hurth, K. Khanin, B. Navarro Lameda, arXiv:2605.09377 (May 2026), Theorem 2.4 (small β, |x−y| < (t−s)^σ for every σ < 1, with a polynomial rate). The sheet cites it, the paper does not. It is the closest result to (W2) by the authors of the conjecture and should be cited.
- Old: `were proved in \cite{Kif,Var06,HKNN}, and in our setting in`
- New: `were proved in \cite{Kif,Var06,HKNN}, for the parabolic Anderson model on $\Z^d$ with small $\beta$ in \cite{HKN26b} (unrefereed preprint), and in our setting in`
- Old: `this is the model of \cite{NL20,HKN26}.`
- New: `this is the model of \cite{NL20,HKN26,HKN26b}.`
- Old: `\emph{On global solutions to the semidiscrete stochastic heat equation}, preprint (unrefereed), arXiv:2605.23222 (2026).`
- New: the same, followed by an empty line and `\bibitem{HKN26b} T.~Hurth, K.~Khanin, B.~Navarro Lameda, \emph{A factorization formula for the partition function in the semi-discrete parabolic Anderson model}, preprint (unrefereed), arXiv:2605.09377 (2026).`

## 2. The items that had not been checked twice

1. **Theorem 2 for all 0 < β < β_c (Lemma 6.1, Lemma 6.2, construction of Ψ): proof complete and correct.** The range 0 < β < β_c can stay.
   - Step 1. The formula (6.1) was checked by hand and symbolically. ln(A/B) = −v·x + O(ln⟨x⟩) by (i), ln(P/Q) = y·x + O(ln⟨x⟩) by (4.1). If v is not a positive multiple of y, a unit vector e with v·e < 0 < y·e exists, also for v = −cy. The choice κ = (αζ)^{−1/2} gives the lower bound ¼ min(α,ζ). In the other case the substitution κ' = κα gives the inverse of an expression of the same form. The passage from measures to functions g = ln(1+λF) is a double limit (first λ → ∞ for fixed F ≥ 0 in C_c, then F to two points); it is correct because A, B, P, Q are continuous and positive and all four integrals converge.
   - Step 2. ∫ g_h dν = ∫ h (φ̌∗ν), so the annihilator consists of ν with φ̌∗ν = 0; the Fourier transform of φ̌ is real analytic and not zero, because φ has compact support and φ ≠ 0. J is continuous for uniform convergence. A countable dense set of h suffices since ‖g_h − g_{h'}‖_∞ ≤ ‖φ‖_1 ‖h − h'‖_∞.
   - Step 3. The shift is in L², so the laws are equivalent. It multiplies the weight by exp(ε^{−1}∫g_h(X_r)dr). A_ε depends only on the noise before −1−ε by (ii), Z^{y',0}_{x,−1} only on the noise after −1; so the conditional expectation given the noise outside of (−1−ε,−1) removes Ξ, and the error tends to 0 by dominated convergence. The factor 𝒦_v(0,−1−ε) is bounded from above and below by (i) and cancels in the quotient.
   - Lemma 6.2: Δ^L(t+τ_i) are independent if the gaps exceed L; probability ≤ nε_L + (1−q_0+ε_L)^n. Correct; first n, then L.
   - Construction: the probabilities add up to 2^{−k} + 2·2^{1−k} = 5·2^{−k}, the errors to ½+½+¼+¼ = 3/2. The later choice of Ψ outside of B(0,R_k) is harmless, since 0 ≤ a ≤ 1 gives |Ψ(x)| ≤ |x|. ∇Ψ → 0 because r|a'(r)| ≤ C k^{−2}. Attraction in probability is used for the fixed data f_k and 1 only.
2. **The bound in (i) with one m = m(d) and one C(ω) (Lemma 5.4): proof complete and correct.** The identity for the exponent holds exactly; with D_0 = C_1L^8 and velocities v + O(L^{−2}) all errors are O(1), all parameters are ≤ C(ω)L^9, and m_0 = 2d+5 in (4.1) depends on d only.
3. **Section 7 (outlines).** Consistent with the sheet and plausible in each step. Checked: exponent T^{−(d−2)/8} in L²; E[F_β²𝒪_β] as a two-replica mean; H(λ), the rates ς_i = cosh(λ_i)/d of the difference walk, ∏e^{−2ς_i r}I_0(2ς_i r) ≤ p_{2r}(0), monotonicity of e^{−u}I_0(u); the two-point function of the Poissonian model. They are called outlines and are not used elsewhere. Good as they are.
4. **(vii) as an analogue of [BK18, Conjecture 2, (1)–(3)].** Fair: the three items there are the asymptotic slope of every one-sided minimiser, existence for every slope and end point, and uniqueness (there for almost every end point); [BK18, Section 3] itself passes to polymer measures for positive viscosity.

## 3. Line-by-line check of the rest

| Part | Result |
|---|---|
| (1.1)–(1.3), potential βξ − ½β²R(0) | correct (Itô and Cole–Hopf) |
| (2.1)–(2.10) | correct |
| Lemma 2.1 | complete, correct: removal of noise costs \|J\|^{1/2}; the laws up to t_* differ by C(δr^{−1/2}+δr^{−1}) with r = δ^{1/2}; order ¼ in L^q, then Kolmogorov |
| Prop. 3.1, Steps 1–7 | complete, correct. Used: 1/8 < 2^{−p'} for p' < 3; independence of ζ'_j, of the W⁰-version of ζ''_j and of G_j; ε does not depend on m; Nϱ ≤ 3, 1−e^{−2}−9/30 ≥ ½ |
| (W1) | complete, correct: (3.6) with 2^{d/2}; density ≤ δ^{−d/2} on [0,T]∖J; order of limits T, k, Λ, then δ; recursion g_T ≤ C_δ + ½g_{T/2} |
| Lemma 3.2, (W2) | complete, correct: k ≥ 3 because τ ≥ 4; exponent θ = min{(χ−1)/(2p), ½}; for \|a'\| > 1 the statement is trivial, because the left side is ≤ 2 |
| (W3) | complete, correct: G' = γE𝒪_γ; ρ ≤ 4γG'/G² on [β_1,β']; one good γ in [β,β_1]; isoperimetry; Mehler operator back to β; Fatou |
| Lemma 4.1 | complete, correct: m_0p − 2 > 2d+2; chains of pieces stay in {t−s ≥ 1/j} because this set is convex |
| Prop. 4.2, Steps 1–5 | complete, correct: \|z'−z\|/T_i ≤ 3.42·C_*2^{−i/2}; exponent 2.92·C_*² ≤ 3C_*²; (4.4) by successive conditioning from the earliest block; δ_0 + 4/32 ≤ ¼; coupling with κ = 1/8 has the right marginals and E[G_i²] ≤ 1; constants are chosen in the stated order, and c_3 depends on C_* only, so q and then i_0 can be chosen after it |
| Lemma 4.3 | complete, correct: T/2 in place of T; (T/2)^{−C_0} times the number of lattice points is ≤ CT^{−1}; chain of distances 2^{l+1} with 2K |
| Lemmas 5.1–5.3 | complete, correct (M6, M7) |
| (i), (ii), (5.1), (5.2) | complete, correct |
| (iii), (iv) | complete, correct; μ is locally finite, 𝒦_v(0,t_1)μ(dv) is finite with mass u(0,t_1) |
| (v), (vi) | complete, correct; γ = (3+σ)/4 satisfies 2γ−1 > σ and γ(2−σ) > 1 exactly because σ < 1 |
| (vii) | complete, correct |
| Consequences in Section 1.3 | correct; the passage from (v) to convergence in probability uses the joint stationarity of the profile and of 𝒦_b(·,t)/𝒦_b(0,t) |

Dependence of the parts: Section 5 uses only Lemmas 4.1 and 4.3 on a fixed event; so "for all b, all Ψ, all solutions at once" is justified, also for solutions that anticipate the noise.

`code_audit1/checks.py`, `checks.txt` (evidence only): the coupling bound of Step 4 against exact enumeration for 60 random chains; the constants; (6.1); the shear identities (2.4), (5.2) and the identity in Lemma 5.4; Var ln F ≤ γG' and G² ≤ 4γG'/ρ in a toy model.

## 4. The source question

The quotation of the source (Section 1, "The main conjecture about the asymptotic behavior …") is verbatim. For the class of forcings of the paper:
- "with probability one there exists a unique (up to an additive constant) global solution" for given b: proved, for all b on one event, by (i) and (iv).
- "approach each other … as t → ∞, provided Ψ_1, Ψ_2 are functions of sublinear growth": proved in probability for all sublinear Ψ_i, almost surely from the remote past, almost surely as t → ∞ for power growth; Theorem 2 shows that almost surely as t → ∞ is false in general. The paper says all this in the abstract and in Section 1.3; with M1 it is also said at the quotation.
- The claim "This proves a conjecture … for this class of forcings" in the abstract is justified. Nothing is claimed for forcing correlated in time or for β = β_c; both are listed as open.

The paper does not claim more than the sheet except in the four points of STATUS.md, see Section 2.

## 5. Citations

Checked in the originals: [HKNN] Section 1; [BK18] Section 2 (Conjectures 1 and 2, "also can be proved", the pullback form as the real meaning of the principle), Section 3; [HKN26] quotation, Theorems 2, 3 and the remarks on extensions; arXiv:2605.09377 (M8), Theorem 2.4; [BLM24] Theorem 2.3, Remark 4 (open problem in the full weak disorder regime: answered by (W3)); [CCM20] Theorem 1.3; [CNN22] Section 1.2, Theorem B.1; [MSZ16] Theorems 2.1, 2.2; [JunJ] Corollaries 1.5, 1.6; [JL25] Theorem 2.1, Corollary 2.8; [JL26] Theorem 1, Section 1.3; [JL26b] Section 1.4 and Proposition 1.1; [JN25] Theorem 1.2; [Li26] Theorems 3.1, 3.2; [Ch26] Theorems 1.2, 1.7, Conjecture 1.16; [JKKM26]; [He26] Theorem 1 (the bound p* ≥ 1+2/d does not occur in the text); [He26b]; [Dun20] Theorem 1.1; [Kif] Theorem 2.7 (stationary square integrable data independent of the noise, convergence in probability). All are cited correctly up to M3–M5 and M8. Bibliographic data were compared with the publishers' records where these exist; no error found. Not seen in the original: [Wid63] (the theorem is quoted in the same form in [LZ19]), [Sin] (quoted in the same way in [HKNN]), [NL20] (quoted in the same way in [HKN26]).

All entries are cited, all references are defined, also after the fixes.

## 6. Novelty

About 18 searches on arXiv on 22 December 2026 (uniqueness of global solutions, one force one solution in d ≥ 3, Martin boundary and stochastic heat equation, negative moments in weak disorder, factorization and local limit theorems for continuum polymers, and the recent work of the authors cited) found no text that contains Theorem 1 (ii)–(vii), Theorem 2, or (W2), (W3) for all β < β_c in this model. The sentence "As far as we know … are new" is adequate, and the nearest recent preprints are cited and called unrefereed, except arXiv:2605.09377, see M8.

## 7. House style

Author line and pdfauthor are correct; the disclosure sentence occurs exactly once, in an unnumbered Acknowledgments subsection; no other names of products, companies or assistants, no e-mail addresses, no internal jargon.
