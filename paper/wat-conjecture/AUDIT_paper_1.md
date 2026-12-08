# Paper audit 1 — `paper/wat-conjecture/main.tex` (12 pp.)

**STATUS: COMPLETE — VERDICT: PASS WITH FIXES** (paper auditor 1, 2026-12-08).
No mathematical error and no scope problem. Twelve required fixes, all local text edits: six citation fixes and six
presentation fixes, one of which removes the only compile warnings. N166 (WAT conjecture) and N228 (Shapiro's question)
remain SOLVED as stated, for every non-rotation.

Audited version: `main.tex` md5 c045b9bd289e06dec322ae5cc7604024, `main.pdf` md5 d29c7ab1d52c2e3bf102b13ecca8d554 (both match
`STATUS.md`). Scope fixed by `targets/wat-conjecture/AUDIT.md` (coordinator's verdict VERIFIED: λ₀ = ψ_*(m|_E) ≪ m for every
non-rotation). The paper was not edited. This audit wrote only this file and `code_audit1/` (two small files).

## Required fixes

Line numbers refer to `main.tex`. Inside table cells `\|` stands for `|` (Markdown escaping).

### Mathematical
None. Every proof in the paper was checked line by line and is complete and correct (details in §A and §B below).

### Scope
None. The claims match `targets/wat-conjecture/AUDIT.md`; rates are stated as open, novelty is hedged ("As far as we can
tell"), and the known cases of Nazarov–Shapiro are credited (details in §C).

### Citation
| ID | Location | Problem | Exact replacement text |
|---|---|---|---|
| C-1 | l. 91 (§1.2), first sentence after "proved the following." | [NS, §2, Remark (c)] says only that nontrivial rotations are not WAT. It does not say that the identity is WAT with symbol 1. | Replace `Rotations other than the identity are not WAT, and the identity is WAT with symbol $1$ \cite[\S2, Remark~(c)]{NS}.` by `Rotations other than the identity are not WAT \cite[\S2, Remark~(c)]{NS}; the identity is trivially WAT with symbol $1$, since $S^{*n}S^n=I$.` |
| C-2 | l. 91 (§1.2) and l. 286 (Remark 4.6(a)) | [NS, Proposition 2.3] assumes \|φ\| = 1 on an open *subset* V of the circle, not an arc. The paper says "open arc" twice. The argument of Remark 4.6(a) is pointwise and works for any open set. | l. 91: replace `The conjecture holds when $\|\varphi\|=1$ only on an open arc $V$ across which $\varphi$ continues analytically, up to a null set \cite[Proposition~2.3]{NS},` by `The conjecture holds when $\|\varphi\|=1$ on an open set $V\subset\T$ across which $\varphi$ continues analytically and $\|\varphi\|<1$ a.e.\ on $\T\setminus V$ \cite[Proposition~2.3]{NS},`. l. 286: replace `continues analytically across an open arc $V\subset\T$` by `continues analytically across an open set $V\subset\T$`. |
| C-3 | l. 91 (§1.2), l. 363 (Remark 5.6), l. 411 (Example 7.2(a)) | The formula \widehat{φ^n}(n) = φ′(0)^n is attributed to [NS, Proposition 2.1] three times. It does not appear there; it follows in one line from φ^n = z^n(φ/z)^n. | l. 91: replace `then $C_\varphi$ is WAT with symbol $0$; here $\wh{\varphi^n}(n)=\varphi'(0)^n$ \cite[Proposition~2.1]{NS}.` by `then $C_\varphi$ is WAT with symbol $0$ \cite[Proposition~2.1]{NS}; here $\wh{\varphi^n}(n)=\varphi'(0)^n$, since $\varphi^n=z^n(\varphi/z)^n$.` l. 363: replace `compare \cite[Proposition~2.1]{NS}, where $\wh{\varphi^n}(n)=\varphi'(0)^n$.` by `compare \cite[Proposition~2.1]{NS}; here $\wh{\varphi^n}(n)=g(0)^n=\varphi'(0)^n$.` l. 411: replace `here $c_n=\varphi'(0)^n$ \cite[Proposition~2.1]{NS}.` by `here $c_n=\varphi'(0)^n$, since $\varphi^n=z^n(\varphi/z)^n$.` |
| C-4 | l. 91 (§1.2), sentence on [Sh07] | "in particular" claims that the averaged-squares statement follows from the main result of [Sh07]. Shayya [Shy, §1] describes [Sh07] as proving (C, α) convergence to 0 of the diagonals for every α > 0, which does not imply that averages of squares tend to 0 (example: (−1)^n). Shayya credits the averaged-squares statement, his (2), to [NS]. It is the Wiener step in the proof of [NS, Theorem 2.2]. [AK19, (1.2)] credits it to [Sh07]. | Replace `` Shapiro \cite{Sh07} showed that every composition operator is mean asymptotically Toeplitz in a stronger sense; in particular, for a non-rotation, the Ces\`aro means of $\|\wh{\varphi^n}(n-k)\|^2$ tend to $0$ (see \cite[(1.2)]{AK19}). `` by `` Shapiro \cite{Sh07} showed that every composition operator is mean asymptotically Toeplitz in a stronger sense; for a non-rotation the diagonals tend to $0$ in the Ces\`aro $(C,\alpha)$ sense for every $\alpha>0$ (see \cite[\S1]{Shy}). The Ces\`aro means of $\|\wh{\varphi^n}(n-k)\|^2$ also tend to $0$ for a non-rotation, by Wiener's theorem as in the proof of \cite[Theorem~2.2]{NS} (see \cite[(2)]{Shy} and \cite[(1.2)]{AK19}). `` (the double backticks only delimit the code span, because the text contains a backtick). |
| C-5 | l. 146, (F5), final parenthesis | "The references treat functions on an interval" holds only for [Fo, Exercise 2.44] (Lusin, f : [a, b] → C). [Fo, Theorem 2.33] (Egorov) holds on any finite measure space. | Replace `(The references treat functions on an interval; the circle case follows` by `(Theorem~2.33 of \cite{Fo} holds on any finite measure space; Exercise~2.44 treats functions on an interval, and the circle case follows`. |
| C-6 | l. 91 and l. 118, [Sh10, p. 137] | Not verified by this audit: the chapter is closed access and no archived copy exists. `targets/wat-conjecture/audit_hostile.md` §6.1 quotes p. 137 verbatim but does not record where its text came from, and `STATUS.md` lists it as unchecked. | Either check the quotation against p. 137 of the chapter and record that in `STATUS.md`, or make two edits. l. 91: replace `Shapiro restated the conjecture as open in \cite[p.~137]{Sh10}; his notes \cite{Sh12} list it as an open problem` by `Shapiro's notes \cite{Sh12} list the conjecture as an open problem`. l. 118: replace `and \cite{Sh10,Sh12,AK19} describe the problem as open` by `and \cite{Sh12,AK19} describe the problem as open`. |

### Presentation
| ID | Location | Problem | Exact replacement text |
|---|---|---|---|
| P-1 | l. 506 | Three hyperref warnings ("Token not allowed in a PDF string", math shift and subscript). These are the only warnings in the build, and `STATUS.md` does not mention them. | Replace `\subsection*{The family $S_w$}` by `\subsection*{The family \texorpdfstring{$S_w$}{S\_w}}`. Tested in a /tmp copy: three pdflatex passes, zero warnings, still 12 pages. Afterwards update the build line and the md5 sums in `STATUS.md`. |
| P-2 | l. 312, proof of Lemma 5.2 | "the principal power on {−ε < arg w < α + ε}" is continuous only if α + ε < π, and the paper does not say why that holds. It does hold, because α = π − arccos(δ/2) ≤ π − arccos(1/4) ≈ 1.8235 < 2π/3 for δ ≤ 1/2, so α + ε < 3α/2 < π (checked in `code_audit1/`). The principal branch is not needed in any case. | Replace `with the principal power on $\{-\eps<\arg w<\alpha+\eps\}$` by `with the branch $w^{\pi/\alpha}=\|w\|^{\pi/\alpha}e^{i\pi\arg w/\alpha}$, $-\eps<\arg w<\alpha+\eps$,`. |
| P-3 | l. 435, Example 7.5 | "This is a Blaschke product:" is followed by an argument that proves only that B is inner (\|B\| = 1 a.e.). The claim is true, but that argument does not prove it, and only innerness and the zero set are used. | Replace `This is a Blaschke product: writing` by `This is an inner function: writing`. |
| P-4 | l. 353, Remark 5.5(i) | "a bound for each such arc of the source circle": Theorem 5.4(a) is stated for compact sets K ⊂ O_>, not for arcs. | Replace `it is a bound for each such arc of the source circle.` by `it is a bound for each such compact subset of the source circle.` |
| P-5 | l. 118, §1.4 | "our Section 3 only recalls it" contradicts §1.3, which lists Proposition 3.3 (in Section 3) as a result of the paper. | Replace `The reduction to absolute continuity is due to Nazarov and Shapiro \cite{NS}, and our Section~\ref{sec:reduction} only recalls it.` by `The reduction to absolute continuity is due to Nazarov and Shapiro \cite{NS}; Lemma~\ref{lem:NS} and Corollary~\ref{cor:NS} only recall it.` |
| P-6 | l. 474, §9 "Rates" | "Proposition 7.1 shows that slow decay comes from the closed set {β ≤ 1}" overstates the result. Proposition 7.1 shows only that decay is exponential when that set is empty; any localization of slow decay at the set is heuristic. | Replace `Proposition~\ref{prop:exp} shows that slow decay comes from the closed set $\{\beta\le1\}$,` by `By Proposition~\ref{prop:exp}, the decay is exponential unless the closed set $\{\beta\le1\}$ is nonempty,`. |

### Optional suggestions (not required)
- O-1 (l. 469): Gessel's weight ψ clashes with ψ = ζ̄φ. Write `the case $H\equiv1$, $R=\varphi$ of ... which reads $[x^n]\,H(f)/(1-xR'(f))=[t^n]\,H(t)R(t)^n$` (Gessel writes ψ for H).
- O-2 (l. 510): next to "max_{|z|=0.8}|G| = 0.736 (computed)", add the rigorous bound
  `$\max_{|z|=0.8}|G|\le\prod_j\frac{s_j+0.8^{2^j}}{1+s_j0.8^{2^j}}<0.768$` (j = 2, 3, 4; the maximum of |M_s(u)| on |u| = r is
  (s + r)/(1 + sr)). Together with the maximum principle for G/z on the annulus, this proves |G(z)| < |z| there.
- O-3 (l. 416): "So slow decay can only come from the closed set {β≤1}" could follow the wording of P-6.
- O-4 (l. 478, open question 3): "[Shy, AK18, AK19] have constants depending only on φ(0)": verified for [Shy] (his (3))
  and for [AK19, (1.4)]. For [AK18] only the abstract was accessible, and it is silent on this. Citing `\cite[(3)]{Shy}, \cite[(1.4)]{AK19}` would be safer.
- O-5 (l. 312): the Möbius map is called T, which differs from the circle 𝕋 only typographically.
- O-6 `STATUS.md`: after the fixes, update the md5 sums and the build line. The theorem numbers listed there as "not checked
  against the books" are now supported by the evidence in §D below.

## A. Main chain (checked line by line)
- (2.1), the Schwarz-type bound 1 − |g(z)| ≥ (1 − |z|)(1 − |a|)/(1 + |a||z|): correct.
- Lemma 2.2. Lower semicontinuity of β in neighbourhood form, so O_> is open. E_fin ⊂ E by (F2), E_fin is F_σ, φ′ is Borel
  on E_fin, and E ⊂ E_fin ∪ (E ∩ O_>). All correct.
- Reduction (Lemma 3.1, Corollary 3.2, Proposition 3.3). The off-E part tends to 0 by bounded convergence, since |ψ| < 1 a.e.
  off E. The E-part is \widehat{λ_g} at −n. The WOT step uses uniform boundedness of S^{*n}C_φS^n and density of polynomials.
  For the Rajchman argument, λ_k ≪ λ₀ with density in L¹(λ₀) (a conditional expectation of ζ^k), and the band of measures
  absolutely continuous with respect to a Rajchman measure consists of Rajchman measures. All four equivalences of
  Proposition 3.3 hold, including the weighted L¹(m) forms.
- Finite part (Section 4).
  - Julia–Carathéodory is used in the unrestricted lim-inf form (F2), with nontangential limits of the difference quotient
    and of φ′, and φ′(ζ) = β ζ̄ φ(ζ).
  - Lemma 4.1: G = zφ′ − φ has nontangential limit (β − 1)φ(ζ) on E_fin. If {β = 1} had positive measure, Lusin–Privalov
    (F3) would give G ≡ 0, so (φ/z)′ ≡ 0 and φ = cz with |c| = 1 (|c| < 1 is impossible, since then E = ∅).
  - Lemma 4.2 (relative differentiability via Lusin and Egorov): the ω_j are Borel and Ω(h) → 0; the points
    z = (1 − h)ζ lie in Γ₃(ζ₀), and 2h/π ≤ |ζ − ζ₀| ≤ h. Correct.
  - Lemma 4.4 (lower-Lipschitz criterion): the K_j are closed and the inverse is j-Lipschitz. A subset of the circle of
    chordal diameter d ≤ 1 lies in an arc of normalized length arcsin(d/2)/π ≤ d/4 (since arcsin x ≤ πx/2), so the outer
    measure is at most πjη/2. Correct.
  - |ψ′| = |β − 1| in the relative sense. Theorem 4.5 is correct.
- β > 1 part (Section 5).
  - Lemma 5.1: lens G = D ∩ D(ζ₀, δ) with δ ≤ 1/2 and |φ(z)| < |z| on G.
  - Lemma 5.2: explicit conformal map. The two half-planes give a sector of opening α < π. The power map is injective
    because ε < α/2, and it avoids the pole −i of the Cayley map. h is injective on W, and κ > 0 gives approach within Γ₂.
    The branch wording is P-2.
  - Lemma 5.3 (local Löwner): Step 1 via harmonic measure and (F1); Step 2 goes from open sets to Borel sets by outer
    regularity. Correct.
  - Theorem 5.4 claims only the per-compact-set bound ψ_*(m|_{E∩K}) ≤ C_K m and does not claim "locally bounded density".
    Remark 5.5(i) correctly shows that target-side local boundedness fails. Its formula for dβ/dθ is correct, and κ = 2/√3
    for a = 1/2.
  - Remark 5.6 (case φ(0) = 0): correct, apart from the citation C-3.
- Theorem A: λ₀ ≤ ψ_*(m|_{E_fin}) + ψ_*(m|_{E∩O_>}) ≪ m, then Riemann–Lebesgue and Proposition 3.3.
- Corollary B: handles the unimodular constants (integrals vanish for n ≥ 1) and gives exactly the non-rotations. It fails
  for ωz with ω ≠ 1 (integrals ω^n), and also for the identity (integrals 1). The paper's reading of Nazarov's question,
  which excludes only the identity and is negative for ωz, ω ≠ 1, is correct.

## B. The 13 BEYOND items of `STATUS.md`
1. Weighted L¹ forms (Theorem A(a), Lemma 3.1, Proposition 3.3(iii)–(iv)): correct; λ_g ≪ λ₀ for every g ∈ L¹(m).
2. Proposition 6.2: index νn − k; critical set {β = ν}, null by Lusin–Privalov applied to
   zφ′ − νφ = z^{ν+1}(φ/z^ν)′ unless φ = cz^ν. Lens part: c(1 − |z|) ≥ 1 − |z|^ν for c > ν. Correct.
3. Proposition 7.1: compactness and lower semicontinuity give J ≥ c > 1 on an annulus, so |[z^{n−k}]φ^n| ≤ r^k q^n with
   q = (1 − c(1 − r))/r < 1, and λ₀ ≤ Cm by Theorem 5.4 with K = T. Correct.
4. Example 7.2(b): β = 2w/|1 − ζ|² ≥ w/2 off 1. β(1) = ∞ via 1 − e^{−x} ≥ (1 − e^{−1})min(x, 1). The threshold is w = 2,
   {β ≤ 1} = {−1} at w = 2, and β = 1 at ±i for w = 1. Correct.
5. Proposition 7.3: no divisibility needed; |1 − G_k| ≤ 3(1 − a_k)/(1 − |z|) gives local uniform convergence;
   β ≥ sup_k N_k(1 − a_k)/(1 + a_k). Correct.
6. Remark 7.4: nτ_K ≤ 2 sup_k N_k(1 − a_k) for n < N_{K+1} (using Σ 2^{K+1−k} ≤ 2). Correct.
7. Example 7.5: β ≥ 2^{k−1}/k², so β ≡ ∞ and E_fin = ∅. Theorem 5.4 with K = T gives λ₀ ≤ Cm, and τ_K ≥ 1/(K + 1) gives
   |c_n| ≤ exp(−n/(2 log₂(2n))) (using log₂(2n) ≥ K + 1 and n/2 < 2^K). Correct. Innerness is proved by Jensen's
   inequality; the wording is P-3. B is in fact the canonical Blaschke product of its zeros, since
   M_s(z^N) = ∏_{a^N = s}(|a|/a)(a − z)/(1 − āz) and Σ_k 2^k(1 − s_k^{2^{−k}}) ≤ Σ_k 1/(k² − 1) < ∞.
8. Remark 4.6, the written proofs:
   - (a) the Lipschitz bound along the radius, correct (citation C-2);
   - (b) the Nevanlinna-class case, via (F1) and (F3) applied to a quotient of bounded functions, correct;
   - (c) β ≤ 8Σ(ζ) (from 1 − ∏x_n ≤ Σ(1 − x_n), 1 − |b| ≤ 1 − |b|², and |1 − z̄_n rζ| ≥ |ζ − z_n|/2), and ∫Σ^a dm < ∞
     for a < 1/2, correct.
9. Proposition 8.1:
   - (a) Schwarz lemma at the fixed point of F_w = wφ, which is not an automorphism;
   - (b) residue at the simple pole z(w);
   - (c) Herglotz representation with σ = λ̄₀ + ρ, where ρ ≪ m (h ≥ 0, ∫h dm = m(T∖E));
   - (d) σ is Rajchman iff c_n → 0, and σ ≪ m iff λ₀ ≪ m. If Θ were inner, {Θ = 1} would be null, P[σ] → 0 a.e., and σ
     would be singular by [ABR, 6.39 and 6.42], which is impossible for a nonzero σ ≪ m.
   All correct.
10. Lemma 4.4, the covering constant d/4: correct (see §A).
11. Lemma 5.2, the explicit construction: correct, with the branch wording fixed by P-2.
12. §9 (Shayya, d = 1). This is now checked against [Shy] itself, p. 3638 (not only the [AK19] abstract): the formulation
    in the paper is exactly Shayya's. In d = 1 a Helson–Lowdenslager half-space (0 ∉ S; ξ ≠ 0 implies ξ ∈ S or −ξ ∈ S;
    S + S ⊂ S) is Z_{>0} or Z_{<0}. The exponent (n − k)ν = νn − νk is covered by Proposition 6.2. For a unimodular
    constant the integrals vanish for n ≠ k, and f̂(0) ≠ 0 excludes cz^ν. Correct. The example φ_t(z) = z(z + t)/(1 + tz)
    gives c_n = t^n. Correct.
13. Appendix A, the explanation of the bounded densities of B_K. |B_K| ≤ |G| holds since s₂, s₃, s₄ = 3/4, 8/9, 15/16 and
    the other factors have modulus at most 1. The bound |G(z)| < |z| on 0.8 ≤ |z| < 1 follows from the maximum principle
    for G/z. My grid maximum on |z| = 0.8 is 0.73600, the rigorous bound is 0.76743, and both are below 0.8.
    No result depends on this item.

## C. Scope
- The paper claims exactly what `AUDIT.md` verifies: Theorem A gives λ₀ ≪ m and all diagonals tend to 0 for every
  non-rotation; Corollary B covers exactly the non-rotations. The abstract and title match.
- Rates are open: "Theorem A gives no rate of decay", "We do not prove these rates", "In general no rate of decay is
  obtained".
- Novelty is hedged ("As far as we can tell ... in a search of the works citing [NS] we found none ..."). The reduction is
  credited to [NS], and the case φ(0) = 0 of Theorem 5.4 is credited to Löwner's lemma.
- The known cases of Nazarov–Shapiro are credited in §1.2 (Proposition 2.1, Theorem 2.2, Proposition 2.3, Corollary 2.4,
  Proposition 3.1); see C-1 to C-3 for precision.
- Strong asymptotic Toeplitzness and d ≥ 2 are explicitly not claimed.

## D. References (checked against the sources; downloads in /tmp only)
- All 14 DOIs resolve to the cited works, with the stated journal, volume, year and pages.
- [NS], preprint of 1 Dec 2005 (`data/pdf/P044.txt`):
  - Both quotations are verbatim: the conjecture on p. 8, the sufficient condition on p. 10.
  - Remark (c), Proposition 2.1, Theorem 2.2 (MWAT; symbol 0 except for the identity), Proposition 2.3, Corollary 2.4 and
    Proposition 3.1 have the content stated, except for C-1, C-2 and C-3. NS Remark (b) mentions symbol 1 for the identity
    operator.
  - The Wiener step in the proof of Theorem 2.2 gives lim (2N+1)^{−1} Σ_{|n|≤N} |\widehat{νψ^{−1}}(n)|² = 0, which is the
    averaged-squares statement of C-4.
- [Na] (archived copy of 28 Aug 2008), problem 10: the quotation is verbatim.
- [BH]: defines (strongly) asymptotic Toeplitz operators; the weak variant is from [NS]. "Following Barría and Halmos" is
  acceptable.
- [Shy] (archived copy of the published article): conjecture on p. 3638, estimates (2) and (3), and the description of
  [Sh07] (see C-4 and item 12 of §B).
- [Sh07]: not accessible (the publisher site blocks scripted access); the paper's description is consistent with [Shy]
  and [AK19], apart from the "in particular" (C-4).
- [Sh10, p. 137]: not accessible (C-6).
- [Sh12] (notes dated February 9, 2012): "Open Problem [2, page 8]: If ϕ is not a rotation, do the diagonals of [Cϕ]
  converge to zero?". d_n(ϕ) = O(1/√n) is proved for ϕ = exp((z+1)/(z−1)) = S₁ by van der Corput's lemmas. Both claims
  match the paper.
- [AK19] (arXiv 1909.06634): the abstract, (1.1), (1.2), (1.4) (constant depending only on φ(0)) and the quotation on p. 2
  are verbatim.
- [AK18]: the abstract on the publisher page confirms block averages decaying like (log N log₂N ⋯ log_q N)^{−1}, uniformly
  in k.
- [Ge], (2.1.4): [x^n] ψ(f)/(1 − xR′(f)) = [t^n] ψ(t)R(t)^n for f = xR(f), as stated; the case ψ ≡ 1, R = φ is
  Proposition 8.1(b).
- [DLMF] 18.12.13: (1 − z)^{−α−1} exp(xz/(z − 1)) = Σ L_n^{(α)}(x) z^n; with α = −1 this is the formula of Appendix A.
- Book theorem numbers:
  - [ABR], against the authors' free PDF of the 2nd edition: 1.17, Theorem 6.13(b), Corollary 6.15, Theorem 6.39 and
    Theorem 6.42 are all correct.
  - [CM] Theorem 2.44 is the Julia–Carathéodory theorem with the unrestricted lim inf, as in (F2). Several citing works
    agree, one quoting the full statement.
  - [Sh93]: Ch. 1 is "Littlewood's theorem" and Ch. 4 is "The angular derivative" (Julia–Carathéodory "proved fully"), by
    the published review MR 94k:47049.
  - [Po] Proposition 4.15 (p. 85) is Löwner's lemma, as cited in two works, one co-authored by the book's author.
  - [Fo] 2nd ed.: Theorem 2.33 (p. 62) is Egoroff's theorem (µ(X) < ∞) and Exercise 2.44 (p. 64) is Lusin's theorem on
    [a, b], per course notes and solution sets quoting both statements (hence C-5).
  - [CL] p. 146 (Chapter 8, pp. 144–166): Privalov's uniqueness theorem for angular limits, as cited in three independent
    works.
  - [Ka] Ch. I §2 contains the Riemann–Lebesgue lemma, per course notes following the book.
  - None of the books themselves could be downloaded. I did not inspect the books. The numbers rest on the agreement of
    independent sources, which I consider sufficient, so no neutral wording is needed.
- Bibliographic data of [LP], [Lö], [Cl] and [CMR] match their DOIs. [Pr] matches zbMATH 0073.06501 (2nd ed., 1956,
  Hochschulbücher für Mathematik 25), and [Sa] matches zbMATH 1148.47001 (Málaga, 2007, pp. 85–136).

## E. Numerics (Appendix A)
Every number in Appendix A matches the shipped outputs in `code/`:
- Table 1 and the off-diagonal bound 2.7·10⁻¹⁴ < 3·10⁻¹⁴.
- |c_n| < 4.1·10⁻¹⁶ for the two maps with β > 1.
- Aliasing r^N between 5.5·10⁻¹⁵ and 5.9·10⁻¹⁵: N is a power of 2 that is at least 32n.
- The Laguerre values, and FFT agreement within 3.8·10⁻¹⁵.
- The density extremes of B_K (1.9391 to 1.4370; minimum 0.4701 to 0.6601) and histogram agreement within 0.2%.
- The ratio 0.7383, and the identity of Proposition 7.3 to within 9.1·10⁻¹¹ of the bound.
- Random-zero histogram maxima 2.842 to 3.598.
- The automorphism windows 1.1770 to 1.3111, against the limit 2/√(2κ) = 1.31607.
- The Clark check 4.43·10⁻¹⁰ < 5·10⁻¹⁰, and max|Θ| = 0.7573.

`code_audit1/audit1_checks.py` (single-threaded, under 1 s) recomputes several of these independently, with output in
`code_audit1/audit1_checks_out.txt`:
- max|G| = 0.73600 and the rigorous bound 0.76743;
- the lens angle 1.8235 for δ = 1/2;
- κ = 1.154701;
- all quoted |c_n| for S_w from exact rational sums of L_n^{(−1)} (for example 1.123·10⁻¹⁴⁶ at w = 3, n = 800), with
  n^{1/3}|c_n| = 0.5635 to 0.5636 at w = 2.

## F. Mechanical checks and hygiene
- The md5 sums of `main.tex` and `main.pdf` match `STATUS.md`.
- Compiled in a /tmp copy with three pdflatex passes:
  - exit 0, 12 pages, no errors;
  - no undefined references or citations, no overfull boxes;
  - three underfull boxes in the bibliography (badness 1117, 2035, 1242);
  - the text of the rebuilt PDF equals the shipped text;
  - the only warnings are the three hyperref warnings of P-1.
- PDF metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty. The author line is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, rendered exactly so, with no affiliation, address or e-mail.
- The acknowledgment is an unnumbered subsection "Acknowledgments" whose single sentence is, character for character, the
  prescribed one. It is not repeated here because of the writing rule of `targets/ROLES.md`.
- Hygiene search (a list of company, product and AI-lab names, run on `main.tex`, the PDF text, `STATUS.md` and `code/`):
  the only hits are the two names in the prescribed acknowledgment sentence. Institutions in citations (a university, two
  university presses, a standards institute) are bibliographic and fine.

## Re-review of revision 1

**VERDICT: PASS** (paper auditor 1, 2026-12-08). All twelve of my required fixes are applied correctly or settled, and no
required fix remains. The other changes introduce no error, no theorem or constant changed, and the build is clean.

Reviewed version: `main.tex` md5 6513adb26ac2bb355ad99d88e55bae03 and `main.pdf` md5 24e420ded2d86535b487fb813b14fa59, as
listed in `REVISIONS.md`. I compared it with the audited version (c045b9bd289e06dec322ae5cc7604024) by a word-level diff.
Exactly 15 lines differ: 91, 118, 146, 286, 312, 353, 363, 411, 413, 416, 435, 469, 474, 482 and 506. Every change is one
of the 19 items of `REVISIONS.md`, and there are no other changes. `AUDIT_paper_2.md` was not read. The paper was not edited.

### My twelve required fixes
| ID | Location (revision 1) | Result |
|---|---|---|
| C-1 | l. 91 | Applied verbatim. |
| C-2 | l. 91, l. 286 | Applied verbatim at both places. |
| C-3 | l. 91, l. 363, l. 411 | Applied; l. 411 uses the other audit's variant (accepted, see below). |
| C-4 | l. 91 | Applied as a merged text; the new claim was checked (see below). |
| C-5 | l. 146 | Applied verbatim. |
| C-6 | l. 91, l. 118 | Settled by verification; I confirmed the quotation myself (see below). |
| P-1 | l. 506 | Applied verbatim; the three hyperref warnings are gone. |
| P-2 | l. 312 | Applied verbatim. |
| P-3 | l. 435 | Settled differently: "Blaschke product" is kept and is now proved (see below). |
| P-4 | l. 353 | Applied verbatim. |
| P-5 | l. 118 | Applied verbatim; it compiles to "Lemma 3.1 and Corollary 3.2 only recall it". |
| P-6 | l. 474 | Applied verbatim. |

Notes on the four items that are not verbatim:
- C-3 at l. 411 reads "here $c_n=\varphi'(0)^n$, since $\varphi^n=z^n(\varphi/z)^n$; compare [NS, Proposition 2.1]". The
  formula now comes with its one-line reason, and "compare" points to the related result without attributing the formula to
  it. That is what C-3 asked for.
- C-4. The merged sentence adds that "for every α > 0 the (C, α) means of S^{*n}C_φS^n converge in the strong operator
  topology". This is a corollary of the main result of [Sh07], as described in its zbMATH review (Zbl 1119.47023). The
  review says that every composition operator is (C, α)-asymptotically Toeplitz for α > 0, where A-asymptotically Toeplitz
  means that A transforms (S^{*n}TS^n) into a strongly convergent sequence. The second clause, that for a non-rotation the diagonals tend to 0 in the
  (C, α) sense, is [Shy, §1] ("converges to zero in the Cesàro (C, α) sense for any α > 0"). The sentence attributes both
  claims to [Sh07] and cites [Shy, §1] only as a pointer, which is correct.
  - "In particular" is gone.
  - The mean-square statement is credited to the proof of [NS, Theorem 2.2], with [Shy, (2)] and [AK19, (1.2)] as pointers,
    as C-4 asked.
  - Leaving out my words "by Wiener's theorem" is fine, since the preceding (unchanged) sentence says that this proof uses
    Wiener's theorem.
- C-6. I read p. 137 in a copy of the publisher's offprint that was already in /tmp on this machine (262,165 bytes, md5
  b7e17c9209ce80122f121f2ba4e88aa1). I could not download it myself: the author's current web pages return 404 or a bot
  check, and the web archive did not keep the PDF. Five facts establish that the copy is genuine:
  - its internal title `conm10366.dvi` matches the DOI 10.1090/conm/525/10366;
  - it has 23 pages, the published pagination 117–139;
  - every page carries the footer "This is a free offprint provided to the author by the publisher";
  - the author's archived page for this chapter (16 August 2011) links a ".pdf file (262KB)";
  - p. 137 (PDF page 21) has the running head with page number 137.

  That page reads: "I conjecture that in this result the requirement that ϕ fix the origin can be dropped, i.e., that every
  composition operator not induced by a (non-identity) rotation is weakly asymptotically Toeplitz, with "weak asymptotic
  symbol" equal to zero. This proble, too, appears to be open." The typo "proble" is in the original. So "Shapiro restated
  the conjecture as open in [Sh10, p. 137]" (l. 91) and "[Sh10, Sh12, AK19] describe the problem as open" (l. 118) are
  correct, and the check is recorded in `STATUS.md`.
- P-3. The added sentence is "The singular inner factor of B is also that of R_K = B/P_K, since P_K is a finite Blaschke
  product, so its value at 0 has modulus at least R_K(0); since R_K(0) → 1, this factor is trivial." The proof is correct:
  1. P_K = ∏_{2≤k≤K} M_{s_k}(z^{2^k}) is a finite Blaschke product: each factor has 2^k simple zeros, at the 2^k-th roots of
     s_k, and modulus 1 on 𝕋.
  2. B is inner by the preceding Jensen argument, so R_K = B/P_K is in H^∞ with |R_K| = 1 a.e., hence inner. By uniqueness
     of the canonical factorization, R_K has the same singular inner factor S_μ as B, since P_K has none.
  3. Write R_K = c·B_K′·S_μ with |c| = 1, where B_K′ is the Blaschke product of the zeros of R_K, so that |B_K′(0)| ≤ 1.
     Then |S_μ(0)| ≥ R_K(0) = ∏_{k>K} s_k.
  4. This holds for every K, and R_K(0) → 1, so e^{−μ(𝕋)} = |S_μ(0)| = 1 and μ = 0.

  "Its value at 0" refers to the singular factor; that is clear in context. The change "Its zeros" → "The zeros of B" is
  needed after the inserted sentence. My alternative wording ("an inner function") is no longer needed.

### The other changes
- l. 413 (the other audit's optional fix: β(ζ) < ∞ before (F2) is used). At ζ ∈ 𝕋 ∖ {1}, S_w continues analytically with
  |S_w(ζ)| = 1, so the pointwise argument of Remark 4.6(a), with V = 𝕋 ∖ {1}, gives β(ζ) ≤ max|S_w′| < ∞, the maximum being
  over the segment [rζ, ζ]. Correct.
- l. 416 (my O-3) and l. 474 (P-6): "the decay is exponential unless the closed set {β ≤ 1} is nonempty" restates
  Proposition 7.1 (if that set is empty, then β > 1 on all of 𝕋), and no converse is claimed. Correct.
- l. 469 (my O-1). I checked again against arXiv:1609.05988 that Gessel's (2.1.4) reads
  [x^n] ψ(f)/(1 − xR′(f)) = [t^n] ψ(t)R(t)^n. So the renaming to H and "(Gessel writes ψ for H)" are accurate. With H ≡ 1,
  R = φ and f = z(w), it is Proposition 8.1(b). Correct.
- l. 482 (the other audit's optional fix: the change of variables in Shayya's conjecture for d = 1). If the half-space is
  ℤ_{>0}, then g(x) = f(−x) has ĝ = 0 on ℤ_{<0}. The substitution x = −y turns ∫_E f(x)^n e^{−2πi(n−k)νx} dx into
  ∫_{−E} g(y)^n e^{−2πi(n−k)(−ν)y} dy, so ν is replaced by −ν ≥ 1, as the new text says. Correct; the old text did not
  mention the change of sign of ν.
- l. 286 (C-2) widens the case of Remark 4.6(a) from an open arc to an open set. The proof of that case is pointwise and
  covers it.

### No theorem or constant changed
- The 16 theorem, lemma, proposition and corollary environments are character for character identical to the audited
  version.
- All labels are identical and compile to the same numbers. The only layout change is that §8 now starts on p. 10 instead of
  p. 9; the paper still has 12 pages.
- No number was removed. The numbers added are citation locators (§1, (2), Theorem 2.2, Theorem 2.33, Exercise 2.44) and
  the 0s and 1s of the new wording (|φ| < 1 on 𝕋 ∖ V, α > 0, "tend to 0", g(0), R_K(0) → 1).
- No citation was removed. Added: [NS] once, [Shy] twice and [Fo] once.

### Build, records and hygiene
- Three pdflatex passes on a /tmp copy of `main.tex` (md5 6513adb26ac2bb355ad99d88e55bae03):
  - exit 0 and 12 pages;
  - zero LaTeX, package or class warnings (the three hyperref warnings of P-1 are gone);
  - zero undefined references and zero overfull boxes;
  - the same three underfull boxes in bibliography entries as before (badness 1117, 2035, 1242), as `STATUS.md` says.
- The text of my PDF (pdftotext -layout) is identical to that of the committed `main.pdf`.
- `STATUS.md` records `main.tex` md5 6513adb26ac2bb355ad99d88e55bae03 and `main.pdf` md5 24e420ded2d86535b487fb813b14fa59.
  Both match the files. Its build line, its records of C-6 and of the Example 7.5 proof, and its statement on book theorem
  numbers agree with what I found; this completes my O-6.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, with no address, e-mail or thanks. PDF Author is
  "Curated by Paata Ivanisvili"; Creator and Producer are empty.
- The acknowledgment block is unchanged from the audited version.
- A search of the 15 changed lines for a list of company, product and AI-lab names found nothing.
- My optional suggestions O-2, O-4 and O-5 were not taken. That is acceptable: none of them was required.

## Confirmation of revision 2

**VERDICT: PASS** (paper auditor 1, 2026-12-08). The paper was not edited, and `AUDIT_paper_2.md` was not read.

- **Changes.** `git diff f95166f -- paper/wat-conjecture/main.tex` shows a single changed line, l. 312 in the proof of
  Lemma 5.2, with exactly the three edits listed in `REVISIONS.md`:
  - "and" became "and, since $\eps\pi/\alpha<\pi/2$,";
  - "$[0,\infty)$" became "$[0,\infty)\cup\{-i\}$", at both places.

  Nothing else changed. The rendered text differs from revision 1 only in this paragraph, and all labels and page numbers
  are as in revision 1.
- **The amended argument is correct.**
  - The rest of the sector is {−ε < arg w < 0} ∪ {α ≤ arg w < α + ε}. On it, the power map gives arguments in
    (−επ/α, 0) ∪ [π, π + επ/α).
  - Since ε < α/2, επ/α < π/2, so no image point has argument −π/2 or 3π/2. The image therefore avoids the negative imaginary
    axis, in particular the pole −i of C(s) = (s − i)/(s + i), and it lies in the closed lower half-plane minus [0, ∞).
  - On that set minus {−i}, C is holomorphic. It satisfies |C(s)| > 1 where Im s < 0, and it maps (−∞, 0) onto the open
    upper semicircle, which is disjoint from I = C((0, ∞)), the open lower semicircle.
  - So h is finite-valued, holomorphic and injective on W, as stated. Revision 1 left in −i, where C has a pole; the new
    wording removes that gap.
- **Build.** I ran three pdflatex passes on a /tmp copy of `main.tex` (md5 cca3860f5ae7031871596cc5811f6983):
  - exit 0 and 12 pages;
  - zero warnings, zero undefined references and zero overfull boxes;
  - only the three pre-existing underfull boxes in bibliography entries (badness 1117, 2035, 1242).

  The text of my PDF is identical to that of the committed `main.pdf`.
- **Records.** The revision-2 md5 values in `STATUS.md` (section "Status") and in `REVISIONS.md` are `main.tex`
  cca3860f5ae7031871596cc5811f6983 and `main.pdf` 899052b98d2a2cdb37ce8d7ff8375924. Both match the files. One non-blocking
  point remains: the "Paper:" item near the top of `STATUS.md` still says "revision 1" and gives the revision-1 md5 values, so
  it should be updated to revision 2.
