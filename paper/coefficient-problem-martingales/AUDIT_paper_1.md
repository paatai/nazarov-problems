Curated by Paata Ivanisvili

# Paper audit 1: `paper/coefficient-problem-martingales` (N141, N142)

Start: Wednesday 30 December 2026, 12:52 AM PT. End: 30 December 2026, 1:13 AM PT.

## 0. Verdict

**ACCEPT WITH FIXES.** `main.tex` md5 0a95187139530e05add63a7511327c6c.

- I found no error in any theorem, lemma or proof. All steps were derived again; all statements are VALID as printed and agree with the sheets N141 and N142.
- Six changes of wording are necessary (Section 7): 0 fatal, 0 major, 4 minor, 2 cosmetic. They are in the abstract, in Section 1 and in Section 2.2. No formula of a theorem or proof changes.
- One sentence of the introduction ("The last class does not follow from the criterion") is not proved anywhere. For finite families it is false: with a theorem of Junge and Parcet the criterion applies (my derivation, recommendation 1). Nothing else in the paper depends on this sentence.

| Statement | Proof in | Verdict |
|---|---|---|
| Theorem 1 (UMD, Cβ²c^{−4}) | Section 4 | VALID |
| Theorem 2 (all Banach spaces, Cc^{−6} ln(e/ρ)) | Section 10 | VALID |
| Theorem 3 (K-convexity) | Section 10.6 | VALID |
| Corollary 4 (three bounds for L(V)) | Sections 4, 10 | VALID |
| Theorem 5 (criterion (a), (b)) | Section 4 | VALID |
| Proposition 6 (Z reflexive) | Section 4 | VALID |
| Theorem 7 (infinite families) and Remark 5.1 | Section 5 | VALID |
| Theorem 8 (L¹(ν;E), C(T;Y)) | Section 6 | VALID |
| Theorem 9 (lattices) | Section 7 | VALID |
| Theorem 10 (projections of weak type) | Section 8 | VALID (for complex scalars by Section 8, not by Section 2.2: change 4) |
| Theorem 11 (duals of C*-algebras, CD^{15}c^{−6}) | Section 9 | VALID |
| Lemmas 2.1, 3.1, 6.1, 7.1, 7.2, 10.1–10.3, Proposition 9.1 | there | VALID |

## 1. Object

Branch `cursor/nazarov-48h-hunt-3ca5`, commit 288ab1c94 (the folder is unchanged since 9477d62af; also in c817dcbb8). `main.tex` md5 0a95187139530e05add63a7511327c6c (849 lines, version 1.0), `main.pdf` md5 3c4e7bf00f8d590fab798c8e531ea44d (19 pages). The report of the second auditor was not opened. Also read: the companion papers [CP], [CPB], [RED], [HI] (the quoted statements), the sheets N141 and N142, and, for credits and for change 2, texts in `targets/duality-coefficient-problem-7/` (constructor text with part 2, earlier hostile audit).

## 2. Statements against the sheets

| Paper | Sheet | Result |
|---|---|---|
| Lemma 2.1 | N141 (xiii) | same constant c²/32 |
| Theorem 5 | N141 (xiv)(a), (b) | same bounds |
| Theorem 7 | N141 (xiv)(c) | same; the paper gives the powers of b |
| Theorem 1, Theorem 8(b), last bound of Corollary 4 | N141 (xv) | same bounds, same examples |
| Theorem 8(a) | not on the sheet | new item, no conflict |
| Theorem 11 | N141 (xvi)(a) | same: real scalars, z_j = 0, exponents 15 and −6 |
| Theorem 9(b), 9(a) | N141 (xvi)(b), (c) | same |
| Theorem 10 | N141 (xvii)(a) | same: C·D²c^{−4} |
| Theorems 2, 3, Corollary 4 | N141 (xviii) | same |
| Proposition 6 | N142 (xi) | same (every L' > L) |
| classes for the second question | N142 (xii) | same |
| Section 1.5 | "Open" on both sheets | same: the conjecture and the second question stay open; the paper says so |

Items (xvii)(b) and (xix) of the sheet N141 are not in the paper; Section 1.3 quotes the older form of (xix) from [CPB] and [RED], which is correct.

## 3. Proofs, section by section (own derivations, all constants recomputed)

### 3.1 Sections 2–5

| Place | What I derived | Result |
|---|---|---|
| §2.1 | Helly lift with factor ≤ 2, continuity of (1.3) in b, compactness | correct |
| §2.2 | mean of \|cos\| = 2/π; Re is an isometry; β, β_+, κ of the real span | correct; for Theorem 10 it is not a reduction, see 3.2 |
| Lemma 2.1 | y_j > √δ gives c²/√8; E s² ≤ δ²+δ·max y_j² ≤ 2δ²; E s^{1/2} ≥ (δ/2)^{1/2}; symmetrization 2, contraction 2 (Ledoux–Talagrand 4.12, sup of moduli); 4r ≥ c²/4−c²/8; (2/π)^{1/2}/32 = 1/40.1 | correct |
| Lemma 3.1, separation | y_j = τ_jb_j, y ≠ 0, Σa_jb_j = 1, (3.4) | correct |
| walk | drift −2τ_jb_j; W_j²−4A_j²n_j martingale; compensator of Σa_jA_jn_j is t; E r(t) ≤ t because Στ_jA_jz_j is maximal at t = 0; P(σ < Λ) ≤ ¼; norm ≤ 8+2√2 = 10.83 ≤ 11 | correct |
| (3.3) | at most one jump per interval, D-part → 0 in L²(signs), Fatou; factor 4 | correct |
| Theorem 5 | 121A²(4Λ)^θ; E\|ξ\| ≥ (n/3)^{1/2}; (a) 121·4^θ ≤ 484; (b) 121·4^θ/3 ≤ 161.4 ≤ 162; right sides ≥ 1, N ≠ 0 since ‖x_j‖ ≥ c | correct |
| Proposition 6 | closure of the image of the ball is the ball of Z* because Z** = Z; open mapping step; weak* cluster point | correct |
| Theorem 1, last inequality of Corollary 4 | β_+(N) ≤ β(Z), β(X*) = β(X) for exponent 2, coordinates span X* | correct |
| Theorem 7 | (5.1) can be chosen successively; (5.2): D_j, ≤ 2D_j (also for i = 0), 2^{−n}/Λ; ΣA_j² ≤ 2; Σ2^{−n}E‖w_n‖² ≤ 242+8 = 250; (a) 250·8^θ ≤ 2000; (b) 250·8^θ/3 ≤ 667 ≤ 700; replacement of a_j: ½(1+⅓) ≤ 1 | correct |
| Remark 5.1(a) | same numbers with A_j = a_j | correct |

No step of these sections needs a change.

### 3.2 Sections 6–8

| Place | What I derived | Result |
|---|---|---|
| Lemma 6.1 | q ≤ D by E‖Σε_iw_i‖ ≥ max‖w_i‖; adding ty to the family; ψ_δ ≤ (Σ‖f_j‖²)^{1/2} is integrable, so weak compactness; ∫ψ = q; best t; √2 q ≤ √2 D | correct |
| Theorem 8(a) | λ(h > t) ≤ min(s/t, 2D²\|y\|²/t²); (6.2): 4+2 = 6; 6^{3/4}2^{1/4} = 4.56 ≤ 5; A = 5D²; (CA²β_+²c^{−4})² = C(E)D⁸c^{−8} | correct |
| Theorem 8(b) | net, partition of unity, ‖T_k^*x‖ ≥ 5/8; V_k^* = ℓ¹(Y_0^*), β(Y_0^*) = β(Y_0) ≤ β(Y) | correct |
| Lemma 7.1 | points x+d/2 and d/2: Γ(x+d) ≥ 2Γ(x+d/2)−Γ(x)+½κΓ(d) | correct |
| Lemma 7.2, Step 1 | convexity of 𝒬 and 𝒦; μ ≥ 0, α ≤ 0 (cone), λ ≥ 0; μ = 0 impossible; Φ(k+δ) → Φ(k) because ‖·‖_Y ≤ ‖·‖_∞‖1‖_Y | correct |
| Step 2 | \|ℓ\| ∈ ℳ for a norming ℓ by monotony; λ' ∈ ℒ iff ω ≪ λ' and ∫(dω/dλ')²dλ' ≤ 1; both formulas (7.2) | correct |
| Step 3 (i)–(v) | 2/p = 2−θ; Hölder with 2−θ and (2−θ)/(1−θ); Σs_i^{−(1−θ)}n_i^{2−θ} = (n_1+n_2)^{2−θ}; convexity for (iv); two-point inequality for 1 < p ≤ 2 | correct |
| Theorem 9(a) | H² = πD²/2; N_1 ≤ (π/2)^{1/4}D²… ≤ 2D²…; γ ≥ 1/6 | correct; the bound is C(Y)D⁸c^{−4} |
| Theorem 9(b) | \|h_i(t_l)\| ≤ \|h_i(t)\|+δ, ‖s^i‖ ≤ 17/16, 7/8−3/16 = 11/16, 11/17 ≥ ½; V_k is 2-convex with the constant M | correct |
| Theorem 10 | X = annihilator of 𝒮, also for complex scalars (P'² = P'); x_g = 0 gives P'g = 0; 6^{3/4}√2 = 5.42 ≤ 6; (C·36D·6c^{−2})² = CD²c^{−4}; weak* cluster point | correct |

*Remark on complex scalars in Theorem 10.* Section 2.2 says that the complex case follows from the real one "with another absolute constant". For Theorem 10 this is not so: the real space underlying X is not of the form {f ∈ L^∞_ℝ : Pf = f}. Section 8 has the right argument (the seminorm N for real y and the functionals Re x_j in Theorem 5(b)). See change 4 below.

### 3.3 Section 9 (Theorem 11)

| Place | What I derived | Result |
|---|---|---|
| (9.1) | (1/π)∫(1−λ²)^{1/2}(x−λ)^{−1}dλ = x−(x²−1)^{1/2}; g = f/t² ∈ [½,1]; (tg)' = (1−(1−t²)^{1/2})/(t²(1−t²)^{1/2}); g ≤ (1−t²)^{1/2}+\|t\| | correct |
| (9.2) | norm ≤ D on 𝔄_sa, ≤ √2 D on 𝔄; for b = b*: ≤ 2D²(ω_1+ω_2)(b²) = 4D²ψ(b²); Kaplansky | correct, H = 2D |
| Step 1, 2 | operator convexity from resolvents; strong continuity on the ball; k has the sign of t and \|k\| ≤ C_n\|t\|; monotone limit; ψ(k²) ≤ Hψ(k²)^{1/2} | correct |
| Step 3 | f'² ≥ (1−κ)²/(2κ) ≥ 1/(4κ); ψ(e') ≤ 4κH²; 2H²κ^{1/2} = c/(2D) | correct |
| Step 4 | P ≥ κ−t ≥ ¾κ, Q ≥ 8t²/κ, Schur 4t²/(3κ) | correct |
| Step 5 | second-order resolvent identity, linear terms cancel; ‖b‖ ≤ r < 1, so G_λ is bounded and all integrals converge; (i) 1/κ; (ii) Q_λ ≥ 1−r ≥ 4t²/κ, corner ≤ 2/κ; (9.4) needs 4(1+H)κ ≤ 1 | correct |
| Step 6 | r ≥ ½; \|y(a)\| ≤ ‖y‖ ≤ D; 8Dκ ≤ 1; t = τcκ²/(32D) ≤ κ/4; gain 1/128−1/256 = 1/256 | correct |
| end | criterion of [CP], Proposition 5.2 (opened): same statement with M = 1, ball of radius M+1 = 2, 3Λ/κ_0; 3D/κ_0 = 768D³/(c²κ²) = C D^{15}c^{−6} | correct |
| Section 1.2, map x ↦ φ_x | φ_x is complex-linear and self-adjoint, φ_x(b) = Re x(b_{12}) for b = b* | correct |

### 3.4 Section 10 (Theorems 2, 3, Corollary 4)

| Place | What I derived | Result |
|---|---|---|
| Lemma 10.1 | separation, max over v = E‖Σg_jy_jx_j‖; factor 4 in O(b⁰); continuity in b | correct |
| Lemma 10.2 | φ(2) = 16M−8M = 8M, φ(0) = 8M+2 ≤ 10M; drift; Σλ_i = Σ_l(P^l1)_k ≤ S_k/M; 80S_k; stopping argument with 81/162 | correct |
| Lemma 10.3 | Σ_ia_i²w'_{ij} ≤ H_1a_j²; ratio ⅛; (4/3)M = (32/3)H_1; 15/4+32/3 = 14.42 ≤ 15; fixed point gives (i), (ii); (10.5) | correct |
| parameters | ⌈log_2(8/ρ)⌉ ≤ 4+1.4427 ln(1/ρ) ≤ 4 ln(e/ρ); 652·32 = 20864 ≤ e^{10}; ε = 1/(8H_1p) ≤ 1/16 | correct |
| D_{ij}, H_{ij} | 2E‖f_b‖² ≤ 32\|b\|²/c_1²; e² times this is H_0²\|b\|² | correct |
| process | du_i, τ_ii = D_ii/b_i ≥ ½ before T_i; s_j ≤ ε | correct |
| (10.11) | w̄ ~ ε^{1/2}g; r² = 2ε = (1/p)(1/(4H_1)); Nelson; first chaos removed | correct |
| (10.12), budgets | 4e^{−p}; Δ² = e^{−2}π_j; x−π ≤ x^{p/2}π^{1−p/2}; Σ_jS_jπ_j = Σ_{l≥1}(P^lS)_k ≤ S_k; 648+4 = 652 | correct |
| conclusion | q(u_j(∞)) = 0, factor 2a_j; Λ ≤ (4/c_1)(15·1296np)^{1/2}H_1, np ≤ 48 ln²; so C c^{−6} ln(e/ρ) | correct |
| general families, §10.5 | ρ/2, scaling by A ≤ 1; a'_j² ≥ 1/(2m) > 1/(4m) = ρ | correct |
| §10.6 | τ_ii = 1, τ_ij² ≤ w_ij, Ξ = 0; d = 162n; Y_j independent N(0,d); two events of probability ≤ ¼; κ(E*) = κ(E) | correct |

So all proofs are correct as printed. The changes below concern the introduction, credits and wording.

## 4. Quotations and credits (sources opened where possible)

| Quotation | Source opened? | Result |
|---|---|---|
| [CP], Theorem 5, Corollary 6, Proposition 5.2 | yes | numbers and statements correct |
| [CPB], Theorems 1, 2, 8, Corollary 3, Theorem 6 (ℓ²-sum of operators) | yes | correct; Theorem 8 is for both scalar fields |
| [CPB], Proposition 11 | yes | **inaccurate**: it is used there not "for another purpose"; its last statement (L(V) ≤ 16M²/c² for martingale cotype 2) *is* Theorem 5(b) with θ = 0, z_j = 0, up to the constant. Change 3 |
| [RED], equivalence, second question | yes (Theorem 2) | correct |
| [RED], Theorem 8 | yes | stated there for K = ℝ only. Change 6 |
| [HI] | yes (Theorem 1.2: order β^{−4}) | "another proof of a result of [HI]" is right |
| Nazarov: conjecture, "a lot of people now (me among them) believe that it is false", second question | no: the archived page could not be opened from here; compared with the text on the sheets and in the project catalog | agrees; the page numbers 272, 273, 282 are the ones used in all companion papers |
| Lust-Piquard, Theorem 5 | yes (text of the paper) | correct: finite trace, A_j ∈ L²(M,τ), hermitian operators and signs first |
| Johnson, MathOverflow 22587 | yes | correct: equal weights n^{−1/2}, Auerbach system in a space of cotype 2, factor log n from T_2(E*) ≤ C log n C_2(E). Asked by B. Rodgers |
| Talagrand, both papers | abstracts | correct: q > 2 equivalence in [TalQ]; a Banach lattice with the Orlicz property but without cotype 2 in [TalO] |
| Haagerup 1983, Theorem 3.2 | yes | exact, with the constant 1 and two states |
| Ball–Carlen–Lieb, Proposition 3; Nelson; Revuz–Yor VI.1.5, VI.1.6; Ledoux–Talagrand 4.12 | from memory | the statements used are the standard ones |
| Lindenstrauss–Tzafriri 1.b.6, 1.d.4, 1.d.8, 1.f.16; [HNVW] 4.2.7, 4.2.15, 4.3.3, Section 4.2; Pisier 1986, Section 1; Junge; Maurey; Aldous | not opened (book tables of contents: 4.2.c examples, 4.3.a reflexivity) | statements are standard; numbers not verified by me |

## 5. Numbers and code

The paper contains no computation. I recomputed all constants by hand and the decisive ones by machine: (π/2)^{1/4} = 1.1195; 6^{3/4}2^{1/4} = 4.559 ≤ 5; 6^{3/4}2^{1/2} = 5.422 ≤ 6; 32(π/2)^{1/2} = 40.1 ≤ 41; 15/4+32/3 = 14.42 ≤ 15; 652·32 = 20864 ≤ e^{10} = 22026; ⌈log_2(8/ρ)⌉/ln(e/ρ) ≤ 3.83 ≤ 4; 250·8/3 = 667 ≤ 700; 121·4/3 = 161.4 ≤ 162.

## 6. Language and form

- PDF: author "Curated by Paata Ivanisvili", 19 pages, no "??"; the acknowledgments sentence is present and exact; no e-mail address, no other names of companies or products.
- Own build: no warning, no overfull box. All 22 references are cited. No misspelled or doubled words found.
- With the six changes below the text compiles without warnings and still has 19 pages (tested in a private copy; each old text occurs exactly once).

## 7. Necessary changes

**1 (minor). Abstract, line 44.** The C*-algebra case does not come from the criterion ("This gives ..."); Section 1.2 says so itself.
Old:
```latex
This gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$, and for real scalars also for the self-adjoint part of every $C^*$-algebra and for the Banach lattices whose dual has cotype~$2$.
```
New:
```latex
This gives the conjecture for the spaces $C(T;Y)$ with a UMD space $Y$, and for real scalars also for the Banach lattices whose dual has cotype~$2$. For real scalars we also prove it for the self-adjoint part of every $C^*$-algebra, by Bang's method.
```

**2 (minor). Section 1.2, line 174, after Theorem 10.** A negative statement without a proof (there is none in the source text either). For finite families it is false: see recommendation 1 (my derivation from a published theorem). The change is necessary in any case.
Old:
```latex
The last class does not follow from the criterion; here we use Bang's method.
```
New:
```latex
For the last class we use Bang's method instead of the criterion.
```

**3 (minor, credit). Section 1.3, "Tools", line 194.** The purpose in [CPB, Proposition 11] is the same, and its last statement, L(V) ≤ 16M²/c², is the case θ = 0, z_j = 0 of Theorem 5(b) up to the constant.
Old:
```latex
The random walk in Section~\ref{sec:walk} was used in \cite[Proposition~11]{CPB} for another purpose.
```
New:
```latex
The random walk in Section~\ref{sec:walk} is that of \cite[Proposition~11]{CPB}. There it is used for real scalars and $z_j=0$ to prove $L(V)\le16M^2c^{-2}$ if $\|x_j\|\ge c$ for all $j$ and the norm $\|\sum_jy_jx_j\|$ has martingale cotype~$2$ with the constant $M$; up to the constant this is the case $\theta=0$ of Theorem~\ref{thm:crit}(b). New are the use of the lower bound for random signs and the comparison with a power of the Euclidean norm.
```

**4 (minor). Section 2.2, line 218.** For Theorem 10 the implication "real scalars, hence complex scalars" is not what is proved: the real space X is not of the form {f : Pf = f} with real functions. Section 8 has the right argument.
Old:
```latex
\ref{thm:crit}, \ref{thm:inf}, \ref{thm:ct} or~\ref{thm:proj} holds for real scalars, it also holds for complex scalars, with another absolute constant.
```
New:
```latex
\ref{thm:crit}, \ref{thm:inf} or~\ref{thm:ct} holds for real scalars, it also holds for complex scalars, with another absolute constant. (The real space $X$ with the functionals $u_j$ is not of the form considered in Theorem~\ref{thm:proj}; for this theorem see the beginning of Section~\ref{sec:proj}.)
```

**5 (cosmetic). Section 1.1, line 66.** For K = ℂ the equivalence in [RED, Theorem 2(b)] is with sets in ℂ^m.
Old:
```latex
By \cite{RED} the conjecture is equivalent to a statement on convex bodies in $\R^m$ with constants that do not depend on $m$
```
New:
```latex
By \cite{RED} the conjecture for all Banach spaces over $\K$ is equivalent to a statement on absolutely convex sets in $\K^m$ with constants that do not depend on $m$
```

**6 (cosmetic). Section 1.3, line 190.** [RED, Theorem 8] is stated for real bodies only.
Old:
```latex
and $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```
New:
```latex
and, for $\K=\R$, $L(V)\le C(\ln(em))^{C\eps}$ of \cite[Theorem~8]{RED} are better.
```

## 8. Recommendations (optional)

1. *The C*-algebra case from the criterion* (derived by me only; it needs a second reader before it is used). Let J be finite and R as in Theorem 11, ω_j = Rx_j. By Haagerup's inequality there is a normal faithful state φ on a σ-finite corner 𝔑 of 𝔄** that carries all ω_j, with Σ_j|ω_j(a)|² ≤ 8D²φ(a*a+aa*). Let d be its density. Junge and Parcet (Duke Math. J. 141 (2008), 75–122, arXiv:math/0604510, Theorem 1.1(a) with p = ∞, q = 2, r = 4; text opened) prove that the complex interpolation space [𝔑, Δ_2(φ)]_{1/2} has the norm max(‖d^{1/4}a‖_4, ‖ad^{1/4}‖_4) up to an absolute constant. Let N_0(y) be the supremum of |Σ_jy_jω_j(a)| over ‖(d^{1/4}a, ad^{1/4})‖_{L_4(𝔑⊕𝔑)} ≤ 1. Interpolation gives 2^{−1/4}‖Σy_jω_j‖ ≤ N_0(y) ≤ C D^{1/2}‖Σy_jω_j‖^{1/2}|y|^{1/2}, and N_0 is the norm of the dual of a subspace of L_4, so γ(N_0) ≥ 1/6. With N = 2^{1/4}D·N_0, A = CD², θ = ½, Theorem 5(b) gives the bound C D⁸c^{−4} for finite families and all z_j. Theorem 11 has z_j = 0 and c^{−6}, but it contains the infinite families, which this argument does not.
2. Theorem 9(a): the proof gives C(Y)D⁸c^{−4}; this is more precise than C(Y,D)c^{−4}.
3. Quote Garling's own paper for the one-sided constants (D. J. H. Garling, *Random martingale transform inequalities*, in: Probability in Banach spaces 6 (Sandbjerg, 1986), Progr. Probab. 20, Birkhäuser, Boston, 1990, 101–119), next to [HNVW, Section 4.2].
4. Numbers of theorems in [LT79] and [HNVW] were not checked in the books by me (only 1.f.16 by a secondary source); one look into the books is enough.
