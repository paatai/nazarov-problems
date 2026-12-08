# Paper audit 1: `paper/sat-composition/main.tex` / `main.pdf`

**Status: PASS WITH FIXES.** The mathematics is correct and complete; I found no gap in any proof. Two statements outside the
proofs are false as written: the arc criterion in the abstract, and one sentence of §1.3. A third (a §1.3 bullet) needs the
qualifier J ≠ T. One relevant prior paper is not cited. A few presentation points need fixing. None of the fixes changes a
theorem, a proof or the scope.

Audited object: `main.tex` (md5 `65669d12a39c74b719f36a23dee34baa`) and `main.pdf` (md5 `475212468dabf716fd115f04d8a0c28e`),
13 pages; both md5 values match `STATUS.md`. Scope fixed by `targets/sat-composition/AUDIT.md` (coordinator verdict VERIFIED;
fixes R1–R4 and the rotation exclusion S4). Numbering is that of the compiled PDF. Line numbers refer to `main.tex`. The exact
replacement texts are in the code blocks below each table; they are LaTeX, to be pasted as they are.

## Required fixes

### Mathematical

| # | Location | Problem | Replacement |
|---|---|---|---|
| M1 | Abstract (line 48), the sentence beginning "As consequences we obtain, for maps that extend continuously to an open set V of the circle on which they are unimodular, the criterion …" | Two hypotheses of Corollary 8.3 are missing: "not a rotation" and "modulus less than 1 a.e. off V". Without them the criterion is false. Counterexamples: φ(z) = −z with V = T (Remark 8.4(a)). Also φ(z) = (z − 1/2)/(1 − z/2) with V = {e^{it} : cos t < 1/2}: there the modulus of φ′(e^{it}) is (3/4)/(5/4 − cos t) < 1, but C_φ is not SAT because φ is inner (Corollary 8.6). This is an R1 omission. | block M1 |
| M2 | §1.3, after Theorem B (line 112): "Whether $C_\varphi$ is SAT depends only on $E$ and on $\beta$ restricted to $E$." | False as written. The identity and z ↦ −z both have E = T and β ≡ 1, but only the identity is SAT. Theorem B, which this sentence summarizes, excludes the identity. | block M2 |
| M3 | §1.3, first bullet (line 116): "(take $V$ the interior of the arc $J$)" | If J = T is allowed, the weakened statement fails: φ(z) = −z satisfies the derivative bound on T and is not SAT. Under NS's hypothesis sup over D of the modulus of φ′ < 1, J = T cannot occur, but under the weakened bound it can. Remark 8.4(b) correctly assumes J ≠ T. | block M3 |

Block M1 (replaces the part of the sentence before the semicolon; the rest of the sentence, from "and, for inner functions",
is unchanged):
```latex
As consequences we obtain, for maps other than rotations that extend continuously to an open set $V$ of the circle on which they are unimodular and that have radial limits of modulus less than $1$ almost everywhere off $V$, the criterion $|\varphi'|\le1$ on $V$, which sharpens a sufficient condition of Nazarov and Shapiro;
```
Block M2:
```latex
For $\varphi$ other than the identity, whether $C_\varphi$ is SAT depends only on $E$ and on $\beta$ restricted to $E$.
```
Block M3:
```latex
(take $V$ the interior of the arc $J\ne\T$)
```

### Scope

No required fix. N167 SOLVED is supported by Theorems A and B. No rate is claimed: the abstract ends with "No rate of
convergence is obtained." and rates are Problem 1. Corollary 8.2, inequality (8.7), the non-SAT property of inner maps and the
method behind the "if" half of Corollary 8.3 are credited to Nazarov–Shapiro, and the novelty claims are hedged. **The LMMN
hedge must stay as it is** (§1.5: "we could read only its abstract"; the end of Remark 7.2). I could not obtain the full text
either (Details, §3).

### Citation

| # | Location | Problem | Replacement |
|---|---|---|---|
| C1 | §1.2 (line 74); Remark 7.2 (line 369); bibliography | Uncited prior work on exactly the question of Remark 7.2: M. Salehi Sarvestani, *Toeplitzness of weighted composition operators*, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8, doi:10.30495/MACA.2020.679850 (the DOI resolves; I read the full text). Its Propositions 3.1 and 3.2 are the weighted versions of [NS, Propositions 3.1, 3.2]. If the modulus of φ is < 1 a.e., the weighted operator is SAT with symbol 0. If φ(0) = 0, φ ≠ id, the weight ≢ 0 and the operator is SAT, then the modulus of φ is < 1 a.e. So it contains the case φ(0) = 0 of Remark 7.2. Its Theorem 3.3 is about adjoints. It has nothing for φ(0) ≠ 0, so the novelty claims are unaffected. | blocks C1(i)–(iii) |
| C2 | §1.2, fourth bullet (line 72): `\cite[p.~15]{NS}` | The paper gives [NS] page numbers from the 2005 preprint, and says so in the other two places: line 58 ("p. 2 of the authors' preprint dated December 1, 2005") and line 405 ("pp. 17–18 of the preprint"). It does not say so here. The published article occupies pp. 193–210, so "p. 15" cannot be found there. | block C2 |

Block C1(i), line 74, replaces "and weighted composition operators on Banach spaces of holomorphic functions \cite{LMMN}.":
```latex
and weighted composition operators on $H^2$ \cite{Sa} and on Banach spaces of holomorphic functions \cite{LMMN}.
```
Block C1(ii), Remark 7.2, inserted before "We do not know whether this remark is contained in \cite{LMMN}.":
```latex
For $\varphi(0)=0$ the equivalence also follows from \cite[Propositions~3.1 and~3.2]{Sa} together with Corollary~\ref{cor:origin}.
```
Block C1(iii), bibliography, after the item [Ru] (then update "Eighteen items" in `STATUS.md`):
```latex
\bibitem[Sa]{Sa}
M. Salehi Sarvestani, \emph{Toeplitzness of weighted composition operators}, Math. Anal. Contemp. Appl. \textbf{2} (2020), no.~1, 1--8. \doi{10.30495/MACA.2020.679850}
```
Block C2:
```latex
\cite[p.~15 of the preprint]{NS}
```

### Presentation

| # | Location | Problem | Replacement |
|---|---|---|---|
| P1 | §1.2 (line 74): "We use two lemmas from \cite{WAT}, but not its main theorem." | Inaccurate. The main theorem of [WAT] is invoked after Corollary 8.10 ("although $T_n\to0$ in the weak operator topology \cite{WAT}"). [WAT, §2.2, (2.1), Remark 5.6, Examples 7.2(b) and 7.5] are also cited. The intended, true, statement is about the proofs of Theorems A and B. | block P1 |
| P2 | Problem 1 (line 497): "… can decay arbitrarily slowly." | Stated without justification. It is true, and one line proves it. | block P2 |

Block P1:
```latex
The proofs of Theorems~\ref{thm:A} and~\ref{thm:B} use two lemmas from \cite{WAT}, whose short proofs we recall, but not its main theorem; the latter is used only in the illustration after Corollary~\ref{cor:infinite}.
```
Block P2 (replaces "can decay arbitrarily slowly."):
```latex
can decay arbitrarily slowly: if $\varphi=zu$ with $u$ outer and $|u|<1$ a.e.\ on $\T$, then $T_n1=u^n$ and $\|T_n1\|^2=\int_\T|u|^{2n}\dd m$, where $|u|$ on $\T$ can be prescribed.
```

### Recommended, not required

- O1. Remark 8.4(c) (line 405), "Excising small arcs around these points, one is in the situation of that proof." The
  argument is correct but is a sketch. The proof in [NS] treats one arc, and V may have infinitely many components.
  Suggested replacement:
  ```latex
  Keeping finitely many components of $V$ and compact subarcs of them that cover $V$ up to a set of small measure, and excising small arcs around these points, one is in the situation of that proof; its input \cite[Proposition~2.3]{NS} applies, since $\varphi$ is not a rotation and $|\varphi|<1$ a.e.\ off $V$.
  ```
- O2. Example 8.11 (line 486), "because $\sin x+\cos x\le\sqrt2<\pi/2$". The use of cos x ≥ 0 is implicit here. Suggested:
  ```latex
  because $\sin x+\cos x\le\sqrt2<\pi/2\le\frac\pi2(1+\cos x)$
  ```
- O3. Problem 2 (line 501), "our proof uses the Hilbert space structure only through Lemma 3.2 and the Cauchy–Schwarz
  inequality in Lemma 4.2". Lemma 3.3 also uses an H² result ([NS, Theorem 2.2]). Suggested:
  ```latex
  our proof uses the Hilbert space structure mainly through Lemma~\ref{lem:dual}, Lemma~\ref{lem:SATzero} (via \cite[Theorem~2.2]{NS}) and the Cauchy--Schwarz inequality in Lemma~\ref{lem:CC}
  ```
- O4. §1.1 (line 56), "If the sequence converges only in the weak operator topology, $T$ is ... (WAT)". The word "only"
  suggests that SAT operators are not WAT, which is false (SAT implies WAT). Suggested: delete "only".
- O5. (F1) (line 141), `\cite[Theorem~6.39]{ABR}`. In [ABR], Theorem 6.39 is the nontangential limit theorem for Poisson
  integrals of L¹ functions. A bounded holomorphic function is such a Poisson integral by [ABR, Theorem 6.13]. Suggested:
  `\cite[Theorems~6.13 and~6.39]{ABR}`.

## Details

### 1. Proofs (brief, item 1)

I read every proof line by line. All are complete and correct. Points checked in particular:

- **Lemma 3.1** (T_n f = P₊(ψⁿ(f∘φ))): coefficientwise identity S^{*n}u = P₊(ζ̄ⁿu); the boundary function of φⁿ(f∘φ) is the
  product; the identity for ‖T_n1‖² follows from the coefficients of ψⁿ being those of φⁿ shifted by n. Correct.
- **Lemma 3.2** (duality) and **Lemma 3.3** (SAT ⟺ T_n → 0 strongly, for φ ≠ id). Lemma 3.3 uses [NS, Theorem 2.2] exactly
  as stated there: every C_φ is "MWAT", and the asymptotic symbol is 0 except for the identity (preprint p. 8).
- **Lemma 4.1**: (a), (b) and (d) are elementary. (c): the Carleson constant 1 + √2 is correct, since |γ′| ≤ √2 and the circle
  |z| = 1 − h meets a box of side ℓ only if ℓ ≥ h. Then (F4) applies.
- **Lemma 4.2 (Cauchy–Carleson)**:
  - Step 1 (piecewise affine contour): only finitely many gaps of K are longer than 2(1 − s), so V ∖ K_s is a finite union
    of intervals on which u_s = 1 − d_K is affine.
  - Step 2 (index argument): checked in all cases. For V ≠ T each component (a, b) gives a closed path, because u_s = 1 − h
    at a and b. Inside V we have u_s > 1 − h, so the outer path meets the circle |z| = 1 − h only at the endpoints of
    components. "Pinched" configurations, where gaps of K shorter than 2h merge components of V, are covered by
    Lemma 4.1(d) and Step 1.
  - For V = T the cycle is the outer closed curve plus the clockwise circle. At λ = 0 the cycle runs along arcs of the
    circle |z| = 1 − h, each once in each direction, so its index is 0.
  - Continuity of the index in λ: z_λ and z_λ′ depend affinely on λ on each interval of Step 1, and |z − α| ≥ dist(α, Q_s) > 0.
  - Q_s ⊂ Ω̄ ∩ {|z| ≤ s} ⊂ U, including the points (1 − h)e^{it} with d_K(t) = h, which are limits of points of Ω.
  - Step 3: the orientation and the factor 2πi are correct, and dominated convergence applies (bounds M‖p‖_∞ and √2M‖p‖_∞).
  - **Uniformity in n**: σ and C_σ depend only on (K, h). The functions F = ψⁿz^j (Proposition 5.2) and F = Gⁿz^{−j−1}
    (Proposition 6.2) vary with n but are bounded by 2^{|j|+1} on Ω̄ ∩ 𝔻, and the bound ∫|ψ|^{2n} dσ (resp. ∫|G|^{2n} dσ)
    tends to 0 by dominated convergence (σ is finite and carried by Ω̄ ∩ 𝔻, where |ψ| < 1, resp. |G| < 1).
- **Lemma 5.1 and Proposition 5.2 (β > 1)**: |z − ζ₁| ≤ ρ/2 + ρ/4 < ρ. F = φⁿz^{j−n} is holomorphic on {1/4 < |z| < 1}. The
  radial limit of F on K comes from (F1). The density step uses |ψ| ≤ 1. Correct.
- **Lemma 6.1 and Proposition 6.2 (β < 1)**:
  - ω_j is Borel (supremum over a countable dense set; β is lower semicontinuous), finite, and decreasing, with limit 0 on
    E_fin by Lemma 2.4 with M = 3.
  - Egorov gives K, and h = 1/(4j). The two inequalities |z − ζ₀| ≤ 2(1 − |z|) < 3(1 − |z|) and |z − ζ₀| ≤ 2h < 1/j are
    exactly what is needed.
  - In 6.2: |φ| > |z| ≥ 1/2 on Ω̄ ∩ 𝔻, so G = z/φ is holomorphic near Ω̄ ∩ 𝔻 with |G| < 1, and its radial limit is ψ̄ on
    K ⊂ E. Correct.
- **Theorem A**:
  - Approximating O_> by a finite union of closed arcs, the Lebesgue-number covering by the boxes of Lemma 5.1, and the
    choice of η and K are correct.
  - The identity 1_{E∩O_>} = 1_{A₀} − 1_{A₀∖E} + 1_{(E∩O_>)∖A₀} is correct, and the three-term estimate gives lim sup ≤ 2ε.
  - The use of the critical set (Lemma 2.3, "not a rotation") is in the right place.
- **Theorem B**: all equivalences are proved, and the rotation case is handled separately. (b)⟺(c) uses Lemma 2.3.
  (c)⟹(d) and (c)⟹(e) use (F2). (d)⟹(c) and (e)⟹(c) are direct estimates of J on the radius. The limit m(E ∩ O_>) for
  non-rotations follows from Theorem A with f = 1.
- **Lemmas 2.2–2.4**: correct. They are [WAT, Lemmas 2.2 and 4.1] with the proofs recalled, plus Lemma 2.4, which is a
  correct elementary expansion.
- **Corollaries**:
  - Corollary 8.2: the inequality β ≥ 1 + (1 − |φ′(0)|)/(1 + |φ′(0)|) is proved in the text from (2.1).
  - Corollary 8.3: reflection (BEYOND 8); then V ⊂ E, m(E ∖ V) = 0, and an open set is null only if it is empty.
  - Corollary 8.6, Proposition 8.8 and Corollary 8.10: correct.
  - R1 ("not a rotation" where needed): present in Theorem A, Remarks 7.1 and 7.2, and Corollaries 8.2, 8.3 and 8.6. For
    Corollary 8.10 the hypothesis forces "not a rotation", and the proof says so. In the abstract it is present for the
    limit formula and the inner functions, but **missing for the arc criterion (fix M1)**.
  - R2: Corollary 8.3 is stated precisely; Remark 8.4(b) states that the literal converse of [NS, Theorem 3.4] is false and
    proves it.
  - R3: Example 8.11(iii) credits the w = 2 case correctly. [NS, Theorem 3.4] as stated does not cover it (numerically for
    w ∈ (w*, 2]; rigorously, its hypothesis fails at w = 2). Its proof does cover all w ≤ 2.
  - R4: numerics are labelled "numerically" or "evidence only"; see §6.
  - S4: Theorem A excludes rotations; Theorem B excludes only the identity and treats rotations.

### 2. The nine BEYOND items of `STATUS.md`

| # | Item | Verdict |
|---|---|---|
| 1 | Remark 7.1: T_{ψⁿ}^*T_{ψⁿ} → T_{1_{E∩O_>}} strongly, hence T_n^*T_n → C_φ^*T_{1_{E∩O_>}}C_φ strongly (φ not a rotation) | Correct. Theorem A gives P₊(ψⁿu) = 1_{E∩O_>}ψⁿu + o(1) in L². Multiplying by ψ̄ⁿ, which has modulus ≤ 1 and modulus 1 on E, gives ψ̄ⁿP₊(ψⁿu) = 1_{E∩O_>}u + o(1). Then apply P₊. Strong convergence survives multiplication on the left by C_φ^* and on the right by C_φ. |
| 2 | Remark 7.2: for u ∈ H^∞ ∖ {0} and φ ≠ id, M_uC_φ is SAT ⟺ C_φ is SAT | Correct. Rotations: ωⁿu does not converge. Non-rotations: limit formula with g = u(f∘φ). Non-SAT direction: v_{n+1} = ψv_n gives v = ψv, and the moduli are 1_{E∩O_>} times the modulus of u a.e. (an L² limit). Since u ≠ 0 a.e. ([Du, Theorem 2.2]), ψ = 1 on a set of positive measure, hence φ = id. **Needs citation C1** (the case φ(0) = 0 is in Salehi Sarvestani 2020). |
| 3 | The literal converse of [NS, Theorem 3.4] is false (Remark 8.4(b), Example 8.11(iii)) | Correct and rigorous. χ = cos²t on (−π/2, π/2), 0 elsewhere: χ′ is absolutely continuous (χ′ = −sin 2t, continuous, vanishing at ±π/2) and χ″ has bounded variation, so χ̂(k) = O(k⁻³). Hence H and H′ have absolutely convergent coefficient series, so φ_w and φ_w′ are continuous on the closed disc, and the sup over 𝔻 of the modulus of φ_w′ equals its max over T. That max is at least sup_V β = w/2. For w = 2: SAT by (i), and the norm is ≥ 1. All other hypotheses of [NS, Theorem 3.4] hold with J = E₀ (which is not T). |
| 4 | Remark 8.4(c): finitely many points with modulus of φ′ = 1 on each compact subarc of V; NS's method then applies | Correct. q = zφ′/φ is holomorphic near V and equals the modulus of φ′ on V, because by (F2) and (8.1) φ′(ζ) = β(ζ)ζ̄φ(ζ). If q = 1 on a set with an accumulation point in V, then q ≡ 1, so φ = cz, and by unimodularity on V φ is a rotation. I checked NS's proof (preprint pp. 16–18). The derivative bound is used only through max over J₁ of the modulus of θ′ in van der Corput's lemma (J₁ compact, m(J ∖ J₁) < ε/4). The other inputs are J₃ = T ∖ J, where the modulus of φ is < 1 a.e., and [NS, Proposition 2.3] (WAT), which holds for open V. The written sentence is a sketch; recommended O1. |
| 5 | Example 8.9: (a) S_c, value arccos(1 − c)/π for c < 2 and 1 for c ≥ 2, larger than arccos(e^{−c})/π; (b) b_r², the formula and r² − (3r² − 1)/(2r) = (1 − r)²(2r + 1)/(2r) > 0 | Correct. (a) uses [WAT, Example 7.2(b)] (β = 2c/(2 − 2cos t), β(1) = ∞). The set {cos t > 1 − c} has measure arccos(1 − c)/π, and e^{−c} > 1 − c gives the comparison. (b) The derivative formula 2(1 − r²)/(1 − 2r cos t + r²) and the algebraic identity are correct. If (3r² − 1)/(2r) < −1, that is r < 1/3, the set is all of T. Grid check in `code_audit1/` (6-digit agreement for c = 0.3, 1, 1.7, 2.5 and r = 0.2, 0.5, 0.8). |
| 6 | Example 8.11: substitution θ = τ − x, decomposition of cos²(θ + x)/(1 − sin θ), antiderivative, closed form (8.12) | Correct. I re-derived the decomposition (cos(θ + x) = cos θ cos x − sin θ sin x, cos²θ = (1 − sin θ)(1 + sin θ)) and differentiated the antiderivative. The derivative of sin²x cos θ/(1 − sin θ) is sin²x/(1 − sin θ). The derivative of sin 2x (sin θ + log(1 − sin θ)) is −sin 2x sin θ cos θ/(1 − sin θ). Evaluating at θ = ±π/2 − x gives (8.12). Quadrature agrees to 1·10⁻¹⁵. g < π: the displayed identity 4 sin²(x/2)[…] is correct, and the final inequality uses (π/2)(1 + cos x) ≥ π/2 (recommended O2). The value min g = g(π/2) = 4 − π is labelled numerical, and my grid agrees. |
| 7 | Lemma 8.5 (partial-sum Littlewood) | Correct. (F − F_N)∘ω = ω^{N+1}(R∘ω) vanishes to order N + 1 at 0, so the first N + 1 coefficients agree; then Littlewood subordination applies to F_N. The application gives (8.7), which is [NS, (17)], because the norms of φⁿ and τⁿ are both 1. |
| 8 | Corollary 8.3, reflection via a continuous logarithm | Correct. D ∩ 𝔻̄ is convex and φ ≠ 0 on it, so φ has a continuous logarithm L there, holomorphic inside, with Re L = 0 on D ∩ T. Schwarz reflection [Ru, Theorem 11.14] applies to iL after a Möbius map, since Im(iL) = Re L → 0 at the boundary segment. |
| 9 | Corollary 8.10 illustration: Blaschke product B of [WAT, Example 7.5], β ≡ ∞, so O_> = T and the norm of T_nf tends to the norm of f∘B for every f, although T_n → 0 weakly | Correct given [WAT, Example 7.5] (β ≡ ∞) and the main theorem of [WAT] (B is not a rotation). This is the one place where the main theorem of [WAT] is used (fix P1). |

Other statements beyond the verified list that I checked:
- §1.3: "Since β ≥ (1 − |φ(0)|)/(1 + |φ(0)|), condition (c) can hold with m(E) > 0 only if φ(0) ≠ 0." True: if φ(0) = 0 and φ is
  not a rotation, Corollary 8.2 gives β > 1 everywhere. The sentence "Whether C_φ is SAT depends only on E and β|_E" needs
  the qualifier of fix M2.
- §1.4 heuristic (local frequency n(β − 1)): labelled heuristic.
- Example 8.11(ii): "this limit equals 1/2 for all sufficiently large w" follows from min g > 0 (continuity and positivity of
  g on [0, π], with g(0) = g(π) = π). The threshold 2π/(4 − π) ≈ 7.32 is labelled numerical.
- Problem 1: "can decay arbitrarily slowly" is true but unproved (fix P2). The claim "for automorphisms … appear to decay like
  n^{−1/2}" is labelled as an observation.

### 3. Scope, credits, and the LMMN question (brief, item 3)

- **Scope**: N167 SOLVED (STATUS line 12) is supported by Theorems A and B. Rates are open (abstract; Problem 1).
- **Credits to Nazarov–Shapiro**, all checked against the preprint `data/pdf/P044.txt`:
  - Corollary 8.2 = [NS, Propositions 3.1 and 3.2] (preprint p. 12).
  - Non-SAT for inner maps = [NS, Theorem 3.3] (p. 13).
  - (8.7) = [NS, (17)] (p. 13; NS derive it from Littlewood's subordination theorem, as the paper says).
  - The "if" half of Corollary 8.3 by the method of [NS, proof of Theorem 3.4] (pp. 16–18).
  - The novelty claim for arccos|φ(0)|/π is safe as hedged. NS prove only inf_n of the tail sums > 0, via
    (22): σ_n > d/(2α²) with α² > 2A/d, where the constant A from (20) is not explicit (pp. 14–15).
- **Novelty hedges**: "As far as we can tell" (Theorems A, B) and "new as far as we know" (value of the limit; "only if" half
  of Corollary 8.3). Appropriate.
- **LMMN (Complex Var. Elliptic Equ. 69 (2024), no. 7, 1195–1213; online 13 April 2023; doi:10.1080/17476933.2023.2196417)**.
  I could not obtain the full text:
  - Crossref record: no abstract or full text.
  - OpenAlex: closed access, "no repository full text".
  - The Åbo Akademi University research portal: metadata only.
  - arXiv: no preprint under any of the four authors (author searches for Miihkinen, Norrbo, and Lindström with Mleczko)
    or under title keywords.
  - The open 2023 doctoral thesis of D. Norrbo (Åbo Akademi): by its abstract, it contains three other articles (integral
    operators on Bergman spaces, weighted composition operators on BMOA, spectra of multiplication operators), not this one.
  - The publisher's full text is paywalled.

  The abstract claims "a function-theoretic characterization of uniformly asymptotically Toeplitzness and mean weakly
  asymptotically Toeplitzness for weighted composition operators" and says only "We also investigate strong and weak
  asymptotic Toeplitzness". So I cannot say whether the article contains the characterization. Since the abstract
  announces characterizations only for the uniform and mean-weak notions, a full SAT characterization there is unlikely, but
  a partial or overlapping SAT result cannot be excluded. **The hedge must stay.** The current wording is accurate (§1.5:
  "we could read only its abstract, …"; Remark 7.2: "We do not know whether this remark is contained in [LMMN]"; Problem 2
  refers to its setting).
- **Salehi Sarvestani 2020** (found during this audit; fix C1). It is the nearest published result to Remark 7.2: the weighted
  analogues of [NS, Propositions 3.1, 3.2] and of [NS, Theorem 4.2]. It contains nothing for φ(0) ≠ 0 or for the
  arc/angular-derivative setting, so the novelty statements of §1.5 stand.

### 4. References (brief, item 4)

All 18 entries exist, and their bibliographic data is correct. No reference is invented. DOIs were resolved on Crossref; the
titles, authors, volumes, issues and pages match.

| Entry | Check | Cited statements |
|---|---|---|
| [ABR] 2nd ed., GTM 137, 2001, doi ok | Book read (author-hosted PDF, /tmp only) | 1.17 = continuity of P[f] up to the sphere for continuous f: correct. Theorem 6.39 = nontangential limits of P[f], f ∈ L¹: correct, with 6.13 needed for (F1) (O5). |
| [BH] TAMS 273 (1982), no. 2, 621–630, doi ok | Crossref (first page 621; pages 621–630 as in NS's list) | The definition (strong convergence) is quoted as in NS p. 2 ("Barría and Halmos called an operator T on H² asymptotically Toeplitz if … converges strongly") and Sh2 p. 136. |
| [CL] CVEE 59 (2014), no. 10, 1351–1362, doi ok | arXiv:1308.2214v1 (/tmp) | Theorem 1.3: "Suppose φ is a non-identity automorphism of D. Then C_φ and C_φ^* are not SAT." Matches §1.2. CL attribute the adjoint part to [CN]. |
| [CM] 1995 | Three independent citing papers | Theorem 2.44 = Julia–Carathéodory: correct. |
| [CN] JMAA 408 (2013), no. 2, 541–546, doi ok | Crossref; content as reported in CL | Cited only as treating adjoints: correct. |
| [DLMF] §18.12 | Formula re-derived | The generating function of Laguerre polynomials with α = −1 gives the coefficients of S_cⁿ = e^{−nc} exp(2nc·z/(z − 1)) as e^{−nc}L_k^{(−1)}(2nc). |
| [Du] Pure Appl. Math. 38, 1970 | Citing paper (Theorem 9.3 on p. 175) | Theorem 9.3 = Carleson's embedding theorem: correct. Theorem 2.2 (log of the modulus is integrable for f ≢ 0 in N): consistent with STATUS's corroboration; not re-checked in the book. |
| [Fo] 2nd ed., 1999 | Several independent sources | Theorem 2.33 = Egoroff: correct. |
| [LMMN] | Crossref (see §3) | Only the abstract is cited, and correctly described. |
| [Lö] Math. Ann. 89 (1923), 103–121, doi ok | Crossref | Löwner's lemma (attribution; the paper gives a self-contained proof). |
| [LP] Ann. ENS (3) 42 (1925), 143–191, doi ok | Crossref | Lusin–Privalov uniqueness theorem (attribution; standard). |
| [NS] CVEE 52 (2007), no. 2–3, 193–210, doi ok | Preprint text (21 pp., dated 1 Dec 2005) | Checked: outline quote, p. 2, verbatim; §2 Remark (c), p. 7; Theorem 2.2, p. 8; Proposition 2.3, p. 10; Propositions 3.1 and 3.2, p. 12; Theorem 3.3 and (16)–(17), p. 13; the sup-norm convention and Theorem 3.4, p. 15; the J₁ choice and van der Corput, pp. 17–18; §4 adjoints, pp. 19–20. Page numbers are the preprint's (fix C2 for the one place where this is not said). |
| [Po] Grundlehren 299, 1992, doi ok | Citing paper ("Proposition 4.15 on p. 85", Loewner's lemma) | Correct. |
| [Pr] 2nd ed., 1956 | Not checked (book unavailable) | Attribution of sawtooth regions and uniqueness: standard. |
| [Ru] 3rd ed., 1987 | Standard numbering | Theorem 10.35 = global Cauchy theorem; Theorem 11.14 = Schwarz reflection. Correct. |
| [Sh1] Universitext, 1993, doi ok | Citing papers | Ch. 1 Littlewood subordination; Ch. 4 angular derivative / Julia–Carathéodory. Correct. |
| [Sh2] Contemp. Math. 525 (2010), 117–139, doi ok | Author-hosted offprint (published pagination) | p. 136: definition "the operator sequence (S^{*n}TS^n) converges strongly (i.e., pointwise)". p. 137: the quoted sentence, verbatim. Correct. |
| [WAT] companion preprint | `paper/wat-conjecture/main.tex` | §2.2, (2.1), Lemma 2.2, Lemma 4.1, Lemma 5.1, Remark 5.6, Example 7.2(b), Example 7.5 and the main theorem: all exist and say what is cited. |

Missing reference: Salehi Sarvestani 2020 (fix C1). The DOI 10.30495/MACA.2020.679850 is not in Crossref, but it resolves
through the DOI handle system to the journal's article page.

### 5. Hygiene (brief, item 5)

- Author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; PDF Author "Curated by Paata Ivanisvili"; no
  `\address`, `\email` or affiliation. PDF Title is the paper's title; Creator and Producer are empty.
- The final acknowledgment (§ Acknowledgments, line 558) is exactly the required sentence.
- No other company or AI-lab names occur in the paper. The bibliography's publisher names are standard bibliographic data.
- Compilation: copy in /tmp, three pdflatex passes. The log has no warnings, no undefined references or citations, and no
  overfull or underfull boxes. 13 pages.
- md5 of `main.tex` and `main.pdf` match `STATUS.md` (rechecked at the end of the audit).
- Third-party sources were downloaded to /tmp only. `code_audit1/` is 16 KB, single-threaded and writes only to stdout
  (its output was saved with a shell redirection).

### 6. Numerics (Appendix A; R4)

- I reran `sat_check.py`, `outer_check.py`, `sup_scan.py`, `closed_form_check.py` and `outer_prediction_grid.py` with
  `OMP_NUM_THREADS=1`. All outputs are identical to the stored ones (about 6 s).
- Appendix wording against the outputs:
  - Outer maps at n = 4096: S_n minus the prediction is between 0.99·10⁻³ and 1.82·10⁻³, stated as "between 1.0·10⁻³ and
    1.8·10⁻³".
  - S_n minus the off-E mass agrees with the prediction within 7·10⁻⁵, stated as "about 10⁻⁴".
  - The thresholds w = 2 and w = 2.2 are reported with their off-E masses.
  - Nothing is overstated, and the appendix says the numerics are evidence only and not used in proofs.
- Independent checks (`code_audit1/audit1_checks.py`, output `audit1_checks_out.txt`, 2 s):
  - The closed form (8.12) agrees with direct quadrature to 1.1·10⁻¹⁵. g < π on a grid of 2·10⁵ points, min g = 4 − π at
    π/2, and 2π/(4 − π) = 7.3196.
  - The measures in Example 8.9 and Corollary 8.6(b) agree with a grid to 6 digits.
  - FFT tail sums for b_r² and for τ with τ(0) = r² (r = 0.5, 0.8; n up to 4096) approach m(O_>) and arccos|a|/π, and
    (8.7) holds at every n.
  - The counterexample in fix M1, φ = (z − 1/2)/(1 − z/2): max over V of the modulus of φ′ is 0.99999, yet the tail sums
    tend to 1/3 (0.33341 at n = 4096). So C_φ is not SAT, while the abstract's criterion as worded would predict SAT.

## Re-review of revision 1

**Verdict: PASS.** All my required fixes (M1–M3, C1–C2, P1–P2) are correctly applied. The other changes introduce no
error, and no theorem, proof, constant or numbering changed otherwise. No required fix remains.

Re-reviewed object:
- `main.tex` md5 b915598a2a34448d87d7437b828d565f and `main.pdf` md5 ae3de05d31f734c07575ce03a264667a, 13 pp. These match
  the revision 1 values in `STATUS.md` (lines 21 and 258–259) and in `REVISIONS.md`.
- I read `REVISIONS.md`, `STATUS.md` and the revised paper. I did not read `AUDIT_paper_2.md`.

Method: a word-level diff of the revised `main.tex` against my /tmp copy of revision 0 (md5 65669d12a39c74b719f36a23dee34baa).
It shows 16 changed places, every one listed in `REVISIONS.md`. Nothing else in the file changed; in particular the author
line and the required sentence in the acknowledgments are untouched.

### My required fixes
| Fix | Location in revision 1 | Result |
|---|---|---|
| M1 | Abstract (line 48) | Block M1 verbatim; the rest of the sentence is unchanged and reads correctly. |
| M2 | §1.3, after Theorem B (line 112) | Block M2 verbatim. |
| M3 | §1.3, first bullet (line 116) | Block M3 verbatim. |
| C1(i) | §1.2, last sentence (line 74) | Verbatim. |
| C1(ii) | Remark 7.2 (line 369) | Merged with the other audit's sentence. Correct (see below). |
| C1(iii) | Bibliography, [Sa] between [Ru] and [Sh1] | Verbatim, and the data are correct (see below). Cited at lines 74 and 369; `STATUS.md` now says nineteen items. |
| C2 | §1.2, fourth bullet (line 72) | Verbatim. |
| P1 | §1.2 (line 74) | Verbatim, and still accurate: every other citation of [WAT] is unchanged. Apart from the sentence in §1.2 that reports what [WAT] proves, each refers to a lemma, an equation, a remark, an example or §2.2 of [WAT]. The main theorem is used only at line 467, after Corollary 8.10. |
| P2 | §9, Problem 1 (line 497) | Merged with the other audit's text. Correct (see below). |

### The two merged texts
- **Remark 7.2.** I checked the new sentence against the full text of [Sa] (/tmp only):
  - [Sa, Proposition 3.1]: the weighted operator is SAT with symbol 0 when φ has modulus less than 1 a.e. on 𝕋.
  - [Sa, Proposition 3.2]: if φ ≠ z, φ(0) = 0, the weight is not identically 0 and the operator is SAT, then φ has modulus
    less than 1 a.e.
  - In the remark's setting (u not identically 0, φ not the identity), these two propositions give exactly the two cases
    credited.
  - The closing clause is true. For non-rotations, Corollary 8.2 gives that C_φ is SAT if and only if m(E) = 0. For
    rotations ωz with ω ≠ 1, neither W nor C_φ is SAT.
  - Replacing my repeated citation by "these propositions" is fine.
- **Problem 1.** The example is φ = zG with G outer, G of modulus e^{−h} on 𝕋, and 0 < h ≤ 1 a.e.
  - φ maps 𝔻 into 𝔻 with φ(0) = 0 and has modulus less than 1 a.e. on 𝕋. So φ is not a rotation and m(E) = 0, and
    Corollary 8.2 gives the limit 0.
  - Since ψ = G on 𝕋, T_n1 = Gⁿ, and the squared norm of T_n1 is the integral of e^{−2nh}, which is at least
    e^{−2} m{h < 1/n}.
  - By choosing the distribution of h, one can make the measure of {h < 1/n} tend to 0 as slowly as desired.
  - Every step is correct, and with the lower bound the claim is now proved, which is what P2 asked for. My u is the
    other audit's G, so the closing clause fits.

### Other changes
- **"Introduction" locator (line 58).** The preprint (`data/pdf/P044.txt`) has an unnumbered heading "Introduction" on
  p. 1, and the quoted outline paragraph is on p. 2. Its Section 1 is on uniform asymptotic Toeplitzness. So the new
  locator is correct and the old "§1" was wrong; my audit of revision 0 had not caught this.
- **Lemma 8.5 as Littlewood's inequality (line 408).** This matches the proof of Theorem 3.3 in the preprint (p. 13): "A
  corollary of Littlewood's Subordination Theorem [11, Theorem 215, page 168] now asserts that …". There [11] is
  Littlewood's *Lectures on the Theory of Functions* (1944).
  - The preprint prints the inequality with both sums running up to the exponent n.
  - Lemma 8.5 holds for every N. The proof of Corollary 8.6(c) (line 432) applies it with F = τⁿ and N = n − 1, which
    gives (8.7) exactly.
  - The lemma's statement and proof are unchanged. No error.
- **The [Sa] bibitem.**
  - The DOI 10.30495/MACA.2020.679850 is registered with mEDRA, not with Crossref (doi.org agency lookup).
  - Its record gives the author Massoud Salehi Sarvestani, the title "Toeplitzness of weighted composition operators", the
    journal *Mathematical Analysis and its Contemporary Applications*, volume 2, issue 1, April 2020.
  - The article's own header gives pp. 1–8 and the same DOI.
  - The bibitem "M. Salehi Sarvestani, …, Math. Anal. Contemp. Appl. 2 (2020), no. 1, 1–8" is correct, and its alphabetical
    place is right.
- **Wording-level optional items.**
  - My O2 (line 486) is correct: there 0 < x ≤ π/2, so cos x ≥ 0 and (π/2)(1 + cos x) ≥ π/2.
  - My O3 (line 501) describes the proof correctly: Lemma 3.3 rests on [NS, Theorem 2.2].
  - My O4 (line 56) matches the definition of WAT in [NS].
  - My O5 (line 141) is correct: [ABR, Theorem 6.13(b)] says that the Poisson integral maps L^p onto h^p for
    1 < p ≤ ∞, so bounded harmonic functions are Poisson integrals of L^∞ functions, and Theorem 6.39 then gives the
    nontangential limits.
  - The other audit's O2 (proof of Corollary 8.3, line 397) is correct: φ is continuous on 𝔻 ∪ V and unimodular on V, so
    its radial limit exists and is unimodular there, and V ⊂ E.
  - The other audit's O3 (Remark 8.4(c), line 405) labels the sketch accurately.
  - Not taking my O1 is acceptable, now that Remark 8.4(c) is labelled as a sketch.
- **No other change.**
  - No theorem, lemma or corollary statement, constant or numerical value changed.
  - Inside proofs, only wording changed (Corollary 8.3 and the sketch in Remark 8.4(c)), and one inequality chain was
    extended by a true step (Example 8.11, my O2).
  - In the `.aux` files of both builds all 53 labels keep their numbers. Only the pages of §3 (4 to 5) and Appendix A (11
    to 12) moved, because of the added text.

### Build
- I compiled `main.tex` in /tmp with three pdflatex passes: no errors, no LaTeX or package warnings, no undefined
  references or citations, no overfull or underfull boxes, and `main.out` unchanged on the last pass.
- The result has 13 letter-size pages and 19 bibliography items. The PDF Title is "Strongly asymptotically Toeplitz
  composition operators", the Author is "Curated by Paata Ivanisvili", and Creator and Producer are empty.
- The md5 of the /tmp PDF differs from that of `main.pdf` because the PDF embeds its build time. The extracted text of the
  two files is identical, so `main.pdf` is built from this `main.tex`.
