Curated by Paata Ivanisvili

# Hostile audit A: `targets/zygmund-union-2/constructor_A.md` (problem N132, Nazarov's union question)

Audited file: `constructor_A.md`, md5 16c6827c3ee398acfdde822c8d8754cb. Started 22 December 2026, 05:09 PT.
**Final version**, 22 December 2026, 05:36 PT.

Read: `constructor_A.md` and `code_A/` completely; the sheet of N132; `paper/zygmund-union/main.tex` (Sections 1–3 and 8, all statements
that are used); Nazarov's source file (Algebra i Analiz 5 (1993), lines 2916–2960 and 3639–4262) and his 1995 preprint `logp.tex` completely; item (6b)
of the sheet N127 and its audit record. The files `blind_*` of the target were not opened. The companion note `NOTE_below_half.md` (md5
b7c532ca13a018acf85956aa10a87166), which appeared during this audit, is not part of the audited claims and was not audited; nothing from it should be
recorded without a check of its own.

## 1. Verdicts

**Overall: VALID WITH FIXES** (F1–F5 below, all minor and fully specified; F6 is optional). No claim of `constructor_A.md` is wrong.

| Claim | Verdict |
|---|---|
| Theorem 1 (μ(E) > 1 − 1/J, constant depending only on J, R, μ(E)) | **VALID** |
| Corollary 2 (small-ball form) | **VALID** |
| Lemma 4.1 (counting step) | **VALID**; a shorter proof with the same bound is in 3.1 |
| Proposition 4.2 (expansion step with almost full intersections) | **VALID** |
| Proposition 3 (sharpness of the threshold) | **VALID WITH FIXES**: (a)–(c) are correct; its title and the sentence about it in the status paragraph are too strong (F1) |
| Proposition 4 (separated unions in the cube model) | **VALID** |
| Section 8 (bearing on the question) | **VALID** (one precision, F3) |
| Proposed sheet text (Section 11) | acceptable after F2–F4; the wording I accept is in Section 5 |

Fatal gaps: none. Major: none. Minor: F1–F6.

**Novelty.** Theorem 1 for J ≥ 2 and Corollary 2: *new as far as I can tell*, and elementary once stated. The Hilbert-space inequality behind Lemma
4.1 is standard and has to be called so (F2). J = 1 is Nazarov's theorem.

## 2. Required fixes (all minor)

**F1 (wording, status paragraph and title of Proposition 3).** "The threshold 1 − 1/J is the best possible for the properties of the pieces that the
proof uses" is not correct as it stands. The proof of Theorem 1 uses one more property of the pieces: L²_Λ is invariant under translations (the
functions f(· + kt) in Proposition 4.2). The spaces H_j of Proposition 3 are not invariant under translations of 𝕋 (for J = 2 and s = 1/8 the
projection of u(·+s), u = σ_1e_γ, onto H_1 has norm² about 0.25, `code_audit_A/check_model.txt`). Correct: "for the two properties used in the
counting step (orthogonality and uniform equidistribution)", as Section 6 and Section 11 say. There is a better formulation, in which the pieces *are*
spectral subspaces, see 3.4: on the group 𝕋 × ℤ/J the counting step holds with the same proof, and there the threshold 1 − 1/J is sharp for unions of
J spectra with R ≤ R. So no argument for the counting step that works on every compact abelian group (in particular, none that does not use that ℤ is
torsion free) can go below 1 − 1/J.

**F2 (credit, Section 9 and Lemma 4.1).** The step from the pieces to the sum is the standard inequality ‖A‖ ≤ Σ_j ‖A_jj‖ for a positive semidefinite
block operator A = (A_jk), applied to the compression of χ_{𝕋∖E'}: R. A. Horn, C. R. Johnson, *Topics in Matrix Analysis* (1991), Section 3.5, Problem
22 (p. 217) for two blocks; K. M. R. Audenaert, Linear Algebra Appl. 413 (2006), 155–176 (arXiv:math/0505680), inequality (5), for d blocks and
operators. In a neighbouring union problem the same criterion is in the literature: J. J. F. Fournier, Colloq. Math. 51 (1987), 119–129, Section 1,
item 5 (p. 124): E ∪ F is a Λ(2)-set if c(E)^{−2} + c(F)^{−2} > 1 for the Λ(2)-constants. In the table of Section 9, Lemma 4.1 should be called a
combination of Nazarov's count with this standard inequality.

**F3 (precision, end of Section 7 and of the sheet text).** "a family of counterexamples … built from digit sets in {0,…,n−1}^r": this is proved for
the cube model on 𝕋^r, and for digit maps Σ_j k_jN_j whose N_j grow fast enough, depending on the set. For a fixed base (N_j = b^j) Proposition 4
does not apply directly. Say "in the cube model, for fixed n and R" (a family of unions with C(E,·) → ∞ and μ(E) bounded below).

**F4 (notation on the sheet).** The letter F_{R,J} is already used on the sheet for the function of item (ii) (translates), and G_{R,K}, H_{q_0},
F^{arc}_{R,k} are used too. Use another letter, for example M_{R,J}.

**F5 (reference).** Drury's note: C. R. Acad. Sci. Paris Sér. A-B **271** (1970), A162–A163 (correct otherwise; checked). Kovrizhkin,
arXiv:math/0212129, Theorem 2: quoted correctly (checked in the source file); published in Contemp. Math. **320** (2003), 249–257.

**F6 (optional).** Replace the averaging over roots of unity by the two-line argument of 3.1, and the proof of Proposition 3 by 3.4.

## 3. Verification

### 3.1 Lemma 4.1

*Constructor's proof.* Checked line by line: V = ⊕V_j, f ⊥ V gives g_j ⊥ V_j because the g_j are the components of f in mutually orthogonal spaces and
V_j ⊂ L²_{Λ_j}; the identity Σ_s|f_s|² = JΣ_j|g_j|² needs 0 < |j−k| < J, true for j ≠ k in {1,…,J}; f_s ∈ L²_Λ and ‖f_s‖ = ‖f‖; the trivial bound
∫_{E'}|f_s|² ≤ ‖f‖² is used for s = 1,…,J−1 only. The count: Q_j has the matrix χ̂_{E'}(λ'−λ) off the diagonal, ‖Q_j‖²_HS ≤ R(m' − m'²), and at most
‖Q_j‖²_HS/η² eigenvalues exceed η in absolute value. For an infinite Λ_j the operator is compact and nothing changes. Correct.

*Independent proof with the same bound.* Let f ⊥ V, f = Σ_j g_j. On the complement E'' = 𝕋∖E', by (4.1), ∫_{E''}|g_j|² ≤ (1 − m' + η)‖g_j‖². By the
Cauchy–Schwarz inequality |f|² ≤ JΣ_j|g_j|², so ∫_{E''}|f|² ≤ J(1 − m' + η)‖f‖² and ∫_{E'}|f|² ≥ (Jm' − J + 1 − Jη)‖f‖². ∎

*General form.* If ∫_{E'}|g|² ≥ c_j‖g‖² on L²_{Λ_j} ⊖ V_j with dim V_j < ∞, then by Minkowski and Cauchy–Schwarz ‖f‖_{L²(E'')} ≤ Σ_j(1−c_j)^{1/2}‖g_j‖
≤ (Σ_j(1−c_j))^{1/2}‖f‖, so ∫_{E'}|f|² ≥ (1 − Σ_j(1−c_j))‖f‖² off ⊕V_j. The pieces need not be of the same kind.

### 3.2 Proposition 4.2

Compared with the proof of Proposition 3.4 of the paper and with Nazarov's text.
- *n ≥ 1, ν_0 < 1/(2n).* Yes, since m(1−μ_*) < 1 and m − m_0 < 1.
- *Existence of σ.* ψ is continuous, ψ(0) = 0 and ∫_0^1ψ = m_i(1−m_i) ≥ m(1−μ_*) ≥ 1/n > ν_0 for m_i ∈ [m, μ_*); so ψ reaches ν_0. Then 0 < σ < 1 and
  τ = σ/n ≤ 1.
- *Measure of G_t.* For 1 ≤ k ≤ n and t < τ: kt < σ, μ(G∖(G−kt)) = ψ(kt) < ν_0; the n sets together remove less than nν_0 = (m−m_0)/2. Hence μ(G_t) >
  m − (m−m_0)/2 = (m+m_0)/2, and (N2) is used only for one set of measure (m+m_0)/2 ∈ (m_0, 1).
- *Linear algebra.* n + 1 > N ≥ dim V, so the n + 1 functions f(·+kt) ∈ L²_Λ have a normalized combination g ⊥ V. This is the only place where the
  translation invariance of L²_Λ is used. The coefficients may depend on t in any way: the class EP^n_loc asks for no measurability in t (Nazarov,
  lines 2916–2927, 3879–3885).
- *G_t + kt ⊂ G* and ∫_{G_t}|f(·+kt)|² = ∫_{G_t+kt}|f|² ≤ ∫_G|f|². Yes.
- *Nazarov's Corollary 3.5′* (lines 3889–3900). Hypotheses: f ∈ EP^n_loc(τ,κ) ∩ L²(𝕋), τ ≤ 1, μ(Ẽ) < 1, ν = μ(Ẽ∖(Ẽ+nτ)) > 0, ∫_{𝕋∖Ẽ}|f|² ≤ κ̃². All
  are verified with Ẽ = 𝕋∖G; ν = ψ(nτ) = ψ(σ) = ν_0 exactly. κ, κ̃ > 0 is guaranteed by η > 0. The quotation agrees with the source.
- *Iteration.* The gain per step is ≥ ν_0/2 as long as m_i < μ_*, so at most L steps; W ≥ 1; the limit η → 0 is taken for a fixed number of steps ≤ L.
  Correct.

### 3.3 Theorem 1 and Corollary 2

- *Disjointness.* The sets Γ_j need not be disjoint. The proof passes to Λ_j = (Λ∩Γ_j)∖(Γ_1∪…∪Γ_{j−1}), and R(Λ_j) ≤ R(Γ_j) because R is monotone.
  Empty Λ_j do no harm.
- *(N1).* μ(𝕋∖E) ≤ 1/(4J²(1+R)) gives C(E,Λ) ≤ 2 (Lemma 2.2(b): ‖f‖_4² ≤ J(1+R)^{1/2}‖f‖²; checked).
- *(N2).* With θ = (Jm−J+1)/4 and m_0 = (m+1−1/J)/2 one has Jm_0−J+1 = 2θ; for m' ≥ m_0 and η = θ/J, Lemma 4.1 gives the lower bound θ and dim V ≤
  JR/(4η²) = J³R/(4θ²). K = 1/θ ≥ 4 ≥ 1. Correct.
- *Uniformity.* n, ν_0, W, L are functions of (m, m_0, μ_*, N, K), hence of (J, R, m). Neither the pair of spectra nor E enters. The passage from μ(E)
  ≥ m to μ(E) = m is monotonicity in E.
- *Infinite Λ and general f ∈ L²_Λ.* No approximation by polynomials is made or needed: the count is a statement on the Hilbert space L²_Λ, and
  Corollary 3.5′ is a statement on L²(𝕋).
- *J = 1.* Threshold 0, m_0 = m/2: this is Nazarov's proof.
- *Corollary 2.* Correct; the converse (small-ball form ⇒ Theorem 1, with E∩{|f| ≥ δ‖f‖} of measure ≥ μ(E) − 1 + 1/J − ε) is immediate, so the word
  "equivalently" in the sheet text is justified.

*Attempts to break it.* (i) Translates Λ_2 = Λ_1 + s, for which the multiplicity of the union is unbounded: in the tests with μ(E) ≥ 0.52 the smallest
eigenvalue of the compression of χ_E was 0.16, and the count of Lemma 4.1 held. (ii) J = 2, m ↓ 1/2: θ → 0 and the bound blows up, consistent with
"nothing is claimed about the growth". (iii) E adapted to the bottom eigenvector: no violation. (iv) Spectra with R = 0 (one point) and Λ_j = ∅:
trivial.

### 3.4 Proposition 3

(a)–(c) are correct as stated. A shorter proof: g ∈ L²_Γ with Γ ⊂ Jℤ is 1/J-periodic, so ⟨σ_jg, σ_lh⟩ = Σ_{p<J} e^{2πi(j−l)p/J} ∫_0^{1/J} g h̄ = 0 for
j ≠ l, and the injectivity in (c) is obvious.

*What the example is.* The map x ↦ (Jx mod 1, ⌊Jx⌋) is an isomorphism of measure spaces 𝕋 → 𝕋 × ℤ/J. It carries σ_j to the character p ↦ e^{2πijp/J}
of ℤ/J, and σ_jL²_Γ to the spectral subspace L²_{Γ'×{j}}(𝕋×ℤ/J), Γ' = Γ/J. In the dual group ℤ × ℤ/J the sets Γ'×{j} satisfy R(Γ'×{j}) = R(Γ), and
Lemma 4.1 holds on every compact abelian group with the same proof (Parseval and orthogonality only). For the union Γ'×ℤ/J the functions g(y)1_{p=0}
vanish on 𝕋×{1,…,J−1}, a set of measure 1 − 1/J. So on 𝕋 × ℤ/J the counting hypothesis is true for each piece and all sets, true for unions of J
spectra with R ≤ R for sets of measure > 1 − 1/J, and false at measure exactly 1 − 1/J, although all the spaces are translation invariant. An
extension of Lemma 4.1 to smaller sets on 𝕋 must therefore use that ℤ is torsion free.

*What the example is not:* evidence for a negative answer on 𝕋. (On 𝕋×ℤ/J Zygmund's theorem already fails for the single finite spectrum {0}×ℤ/J: the
function 1_{p=0} has spectrum in it and vanishes on a set of measure 1 − 1/J.)

### 3.5 Proposition 4

- *Item (6b) of N127* is quoted with its exact hypotheses: F ⊂ {0,…,n−1}^r, n ≥ 2, distinct points differ in at least κr coordinates, ‖f‖_2 = 1, 0 < ε
  ≤ 1.
- *Exponent, derived again.* β = 1/(2(n−1)); P(|f| ≤ ε) ≤ 2·3^kε^β + 2e^{−κk}λ_4^4 for every k ≤ r. With 3^k ≤ ε^{−β/2} < 3^{k+1} the sum is at most
  2ε^{β/2} + 2e^κλ_4^4ε^γ, γ = κβ/(2 log 3) = κ/(4(n−1)log 3) ≤ β/2, hence ≤ 8λ_4^4ε^γ; if k > r, take all variables. Correct.
- *λ_4(F)^4 ≤ 4(1+R).* Correct in ℤ^r (the computation of Lemma 2.2 of the paper in several variables).
- *Second statement.* ε = (p/(64(1+R)))^{1/γ} gives P(|f| ≤ ε) ≤ p/2. Correct.
- Precision F3 for the consequence.

### 3.6 Section 8

Checked: quasi-independent sets have R ≤ 2 and dissociate sets R ≤ 1 (by hand, and exhaustively for small sets); the lower bound for
Σ_rρ_12(r)|χ̂_E(r)|² (the map f ↦ g is injective on the subspace, and ‖Xg‖ ≥ (m−η−ε)(‖g‖²+‖h‖²)/(2‖h‖) ≥ (m−η−ε)‖g‖); the use of Theorem 1.7(b) of the
paper; the form of the condition (c) of that theorem at m = 1/2; the implication from N127 (i). "R ≤ 2" cannot be improved for quasi-independent sets
({1,3,5}).

## 4. Literature

*Question of the task: is Theorem 1 known?* I found no statement of this kind. Searched on 22 December 2026: arXiv (17 queries, API), OpenAlex (works
citing Nazarov's paper and related papers), zbMATH, Crossref, DataCite/Zenodo, HAL, two further preprint archives (full-text index and search pages),
and the web. Consulted for this purpose (completely or in the relevant parts):
- F. L. Nazarov, 1993 paper, §3.4: the question itself (lines 3778–3784); §3.5: fibres with bounded cross multiplicity on ℝ. His 1995 preprint: one
  spectrum with R < ∞ throughout; the "Main lemma" needs Σ_{i≠j}|χ̂_{E'}(m_i−m_j)|² ≤ (n+1)μ(E')²/4, which fails for unions with unbounded
  multiplicity.
- O. Kovrizhkin, arXiv:math/0212129 (source file read; Contemp. Math. 320 (2003), 249–257), J. Math. Anal. Appl. 288 (2003), 606–633, and his thesis
  (2000): one lacunary spectrum, thickened to intervals.
- M. Saucedo, S. Tikhonov, *A Logvinenko–Sereda theorem for lacunary spectra*, arXiv:2603.21950 (J. Geom. Anal. 2026): one (strong) Zygmund spectrum
  on ℝ_+.
- The literature on "strictly 2-associated" sets (Zygmund; Bonami 1970; Mikheev 1975; López–Ross; Fournier 1987; Hare 1986, 1988): unions of finitely
  many sets are allowed, the constants depend on E. Fournier 1987, Section 1, item 5 is the closest precedent for the criterion Σ(1−c_j) < 1 (for the
  union problem of Λ(2)-sets).
- Ph. Jaming, C. Saba, survey arXiv:2311.17714; A. Limani, lecture notes arXiv:2604.24900: nothing on uniform constants for unions.
- Mockenhaupt–Schlag (majorant property) and Bourgain (Λ(p)-sets) concern norms of functions with thin spectra, not local estimates on sets E.

| Claim | Novelty |
|---|---|
| Theorem 1, J ≥ 2; Corollary 2 | new as far as I can tell; elementary |
| Theorem 1, J = 1 | Nazarov 1993, Theorem 3.6 (with a better bound there) |
| Lemma 4.1 | combination of Nazarov's count with the standard inequality ‖A‖ ≤ Σ_j‖A_jj‖ (F2) |
| Proposition 4.2 | variant of Nazarov's expansion step, as the constructor says |
| Proposition 3 | elementary example |
| Proposition 4 | corollary of item (6b) of N127 |

## 5. Wording that I accept for the sheet

```latex
(x) \textbf{Sets of measure larger than $1/2$.} \emph{Theorem.} For $J,R\in\N$ there is a function
$M_{R,J}\colon(1-1/J,1]\to[1,\infty)$ such that $C(E,\Lambda)\le M_{R,J}(\mu(E))$ whenever
$\Lambda\subset\Gamma_1\cup\dots\cup\Gamma_J$, $R(\Gamma_j)\le R$ for all $j$, and $\mu(E)>1-1/J$. For $J=1$ this is a qualitative form of
Nazarov's theorem. For $J=2$ it gives, for all $\Lambda_1,\Lambda_2$ with $R(\Lambda_i)\le R$ and all $E$ with $\mu(E)>1/2$, a bound that
depends only on $R$ and $\mu(E)$; equivalently, for every $\varepsilon>0$ there is $\delta=\delta(R,\varepsilon)>0$ such that
$\mu\{|f|<\delta\|f\|_2\}<\frac12+\varepsilon$ for all such $\Lambda_1,\Lambda_2$ and all $f$ with
$\operatorname{spec}f\subset\Lambda_1\cup\Lambda_2$. So Nazarov's question is now exactly the case $\mu(E)\le1/2$, which remains open.

\emph{Proof in brief.} Write $f=\sum_jg_j$ with spectra in pairwise disjoint sets $\Lambda_j\subset\Gamma_j$. By Nazarov's Hilbert--Schmidt
count, $\int_{\mathbb T\setminus E}|g_j|^2\le(1-\mu(E)+\eta)\|g_j\|^2$ off a subspace of dimension at most $R/(4\eta^2)$. By the
Cauchy--Schwarz inequality $\int_{\mathbb T\setminus E}|f|^2\le J\sum_j\int_{\mathbb T\setminus E}|g_j|^2$ (this is the standard bound
$\|A\|\le\sum_j\|A_{jj}\|$ for positive block operators), so $\int_E|f|^2\ge(J\mu(E)-J+1-J\eta)\|f\|^2$ off a subspace of dimension at most
$JR/(4\eta^2)$, uniformly in $E$ and in the spectra. Nazarov's expansion step, with the shift chosen so that the intersections of translates
keep almost all of the measure of the current set, then gives the theorem. This counting step cannot be extended to sets of measure
$1-1/J$ without using that $\Z$ is torsion free: on $\mathbb T\times\Z/J$, where it holds with the same proof, the $J$ spectra
$\Gamma\times\{j\}$ with $R(\Gamma)\le R$ satisfy the same hypotheses, and the functions $g(x)\mathbf 1_{\{p=0\}}$ with $\operatorname{spec}g\subset\Gamma$ have spectrum in their union and vanish on a
set of measure $1-1/J$.

(xi) \emph{Cube model.} Let $\Lambda_1,\Lambda_2\subset\{0,\dots,n-1\}^r$ with $R(\Lambda_1),R(\Lambda_2)\le R$ (differences in $\Z^r$), and
suppose that any two distinct points of $\Lambda_1\cup\Lambda_2$ differ in at least $\kappa r$ coordinates. Then, for $0<\varepsilon\le1$ and
$f=\sum_kc_kz^k$ on $\mathbb T^r$ with $\|f\|_2=1$ and spectrum in $\Lambda_1\cup\Lambda_2$, $\P(|f|\le\varepsilon)\le32(1+R)\varepsilon^\gamma$ with
$\gamma=\kappa/(4(n-1)\log3)$ (from item (6b) of N127). So for fixed $n$, $R$ and $p>0$, unions in this model whose constants on sets $E$ with
$\P(E)\ge p$ are arbitrarily large must contain pairs of distinct points with arbitrarily small relative Hamming distance.
```
The version with the functions σ_j on 𝕋 (Section 11 of the constructor) is equally acceptable for the remark on the threshold, with the words "for the
two properties of the pieces used in the counting step".

## 6. Own tests (`code_audit_A/`, evidence only)

- `check_counting.py` (216 configurations, J = 2, 3, 4, R = 1, 2, 3; random spectra, translates, and sets E adapted to the bottom eigenvector): the
  general form min spec T ≥ 1 − Σ_j(1 − min spec T_jj) and the count of Lemma 4.1 hold in all cases.
- `check_model.py` (Proposition 3, J = 2,…,6): orthogonality, the sum formula, the isomorphism with 𝕋 × ℤ/J, failure of translation invariance on 𝕋,
  and a control (without Γ ⊂ Jℤ the spaces are not orthogonal).
- `check_expansion.py`: the measure-theoretic part of Proposition 4.2 in exact arithmetic on unions of cells.
- `check_sets_and_cube.py`: R ≤ 2 for quasi-independent and R ≤ 1 for dissociate sets (exhaustive), λ_4^4 ≤ 4(1+R) in ℤ^r, and the choice of k in item
  (6b).
