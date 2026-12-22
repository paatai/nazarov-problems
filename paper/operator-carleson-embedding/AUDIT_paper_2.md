Curated by Paata Ivanisvili

# Paper audit 2 of `paper/operator-carleson-embedding` (problem N010)

"Testing conditions for the Carleson embedding of vector-valued Hardy spaces", draft 1, 17 pages. Audit of 22 December 2026, 08:55–09:25 PT.

**Verdict: ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 8.** Every theorem is proved as stated. I read every proof line by line and derived every estimate again. One sentence of a remark is wrong (issue 1); it is used in no proof. The other issues are precision (2–5) and credit (6–8).

- Audited file: `main.tex`, md5 2b9c3c112cbec65a8ec8740cec0f006a (790 lines), the same at the beginning and at the end.
- Patch with all fixes: `code_audit2/fixes.diff` (md5 0f03cb808e9f3c4cd5fd9ac046e2600c), `patch -p1` in the paper folder. Tested: three runs, 17 pages, no warnings, no overfull or underfull boxes.
- `AUDIT_paper_1.md` and `code_audit1/` were not opened.

## 1. The points of the task

- *Definitions of the tests.* The direct test is ∫(dμ f,f) ≤ ‖f‖² for f in a family; the adjoint test is ‖J_μ^*(1_Q x)‖² ≤ A(μ(Q)x,x) for all boxes Q and vectors x, with the norm of H², also if C(μ) = ∞. Both are consistent, and C(μ), A(μ), Int(μ) are all of the same homogeneity in μ. C(μ) is the square of the norm of the embedding, and the paper says this where it matters (Section 1.3).
- *Constants.* log²d belongs to C(μ) against Int(μ), log d to C(μ) against A(μ). Both are right for squares of norms.
- *Every d or a sequence?* All lower bounds hold for every dimension: Theorems 2 and 3 for every d ≥ 2 with c_ε (small d by the unit mass at 0), Theorem 5(b), (c) for every d ≥ 2 with an absolute c, Theorem 7 for every D ≥ 2. Corollary 4(a) is for d ≥ d_0(ε), as stated. For Theorem 6 the proof gives every d ≥ 2, but the statement says only "cannot be replaced by o(log d)" (issue 4).
- *What is claimed as new.* Theorem 1 "not found in print" and elementary; Theorems 2 and 3 "no earlier result like" them; in Theorem 5 the order log²d, the explicit measure and (c); in Theorem 6 the upper bound for H²; for Theorem 7 the paper says that the qualitative part follows quickly from Chalmoukis and Dayan. All this is fair after issues 6–8. The abstract claims nothing beyond the theorems, except for the words "is not sufficient" in the bidisc (issue 5).
- *The open question.* The paper says in the abstract and in Section 1.5 that the question of Nazarov, Treil and Volberg stays open. Right.

## 2. Statement by statement

"Before" = checks of the target (`AUDIT.md` there): 2 = hostile audit and blind reconstruction, 1 = hostile audit only, 0 = new in the paper.

| Statement | Before | Proof in the paper complete and correct? |
|---|---|---|
| Theorem 1, Lemma 2.1 | 2 | yes; constants in (2.2) checked, also for I = 𝕋 |
| Proposition 4.1, Lemmas 4.2, 4.3 | 2 | yes |
| Theorem 2 | 2 | yes |
| Theorem 3 | 2 | yes (issue 2) |
| Corollary 4(a), (b) | 2 | yes |
| Lemma 5.1 | 2 | yes |
| **Remark 5.2** | 0 | **the result exp(Cd²) is right, the count of the vectors is wrong** (issue 1) |
| Theorem 5(a), (c), (d) | 2 | yes |
| **Theorem 5(b) with the constant 10** | 2 (absolute constant) | **yes:** π² + 10⁻³ < 10, by rows l > k and l ≤ k |
| Remark 6.1 | 2 | yes |
| Theorem 6, upper bound; Lemmas 7.1, 7.2; Proposition 7.3 | 2 | yes |
| **Lemma 7.4 and the lower bound in Theorem 6** | 1 | **yes** |
| **Lemma 8.1** | 1 | **yes** |
| Theorem 7, Proposition 8.2 | 2 | yes |
| **Lemma 8.3 (new proof)** | 0 | **yes** |
| **Appendix A** | 1 | **yes** |
| **Text after Theorem 5 (which quantities have the symmetries)** | 0 | **yes** |

### Points checked with most care

- *Lemma 4.3.* W_l ≤ 2π² < 20 everywhere and W_l ≤ 2|I|²/t² at distance t from I; so one matrix G serves all generations, and ∫W ≤ 46|I| ≤ 64|I|. The past enters through the corner (1/(l−j)), l ≥ k > j, which is Hilbert's matrix. For the future ‖B‖ ≤ 2nL⁻²|I| and tr B ≤ 2n|I|; the exponential moment with λ = 2‖B‖ uses −log(1−t) ≤ 1.4t on [0, ½], which is true. Only this step uses that F is fixed. The union bound works because L² ≥ exp(2d^{1−ε/2}) exceeds every power of exp(d^{1−ε}).
- *Lower bound (ii).* Frequencies [n_j/2, 3n_j/2] are disjoint; the error in (4.4) is at most 12nL^{−1/4}; the off-diagonal terms are at most nθH_{l−1} with nθ ≤ 4d^{−ε/16}.
- *Theorem 5(b).* For the transpose the forms decouple over the frequency p; the rows l > k see only the corner j ≤ k, and in the rows l ≤ k one has p − n_j ≥ (15/16)n_k, so r_l^{p−n_j} ≤ exp(−(15/4)16^{k−l}).
- *Section 7.* The normalizations dA(𝔻) = 1, dv = 2ℓ dA, −∂∂̄G = ½δ are consistent with (7.2), (7.3), (7.6) and (7.9); (7.9) was also checked numerically for a point mass. In Lemma 7.2 the constant is right (∫|g|²q⁻¹ℓ dA = 2B), and the point 0 is removable since δ ∉ W^{−1,2}. In Proposition 7.3, h ∈ L²(dv) follows from (7.9) with Taylor polynomials, and h + Πu₁ is orthogonal to u₁ − Πu₁. In the far part |z−w′| ≥ 5|I| in both cases, hence |z−w| ≥ 3|I| and |1−w̄z| ≤ 4|z−w|. The circles in the limit r → 1 are handled by the mean values min(log(1/r), ℓ(w)).
- *Theorem 6, conclusion.* With C(κ) ≤ C log²(d+1)·Aι and ι ≤ CA one gets C(μ) ≤ Cι + C log(d+1)(Aι)^{1/2}.
- *Lemma 8.3.* A determined vertex v satisfies a(v) ≤ a(u) and b(v) ≤ b(u) for every u ∈ V; by (8.1) it is u or an ancestor of u. So the determined vertices form an initial part of a path, #V ≤ 2^{n−k}, and each of the other n−k conditions on a path contains a free digit of its own. Confirmed by enumeration for n = 1, 2.
- *Symmetrization.* The four parts of 1_U go to H²(𝔻²) by conjugation and σ; ν₀ and σ_*ν₀ are both used, as the paper does.
- *Appendix A.* The formula for ∂∂̄(X⁻¹f,f) is right, with ξ and η as printed. The harmonic measure is (4/π)arctan√δ; checked by the map (1+s)/(1−s) onto the quadrant, and by simulation. With δ = (1+log d)⁻² the first term is bounded and the second is 2 log(1+log d) + C.

## 3. Issues (all MINOR), with replacements

Every old text occurs exactly once in `main.tex`. The full texts are in `fixes.diff`.

**1. Remark 5.2: wrong count.** The remark says that (Cd)^{2d} vectors x suffice. But |k°_λ(z)| is as large as e^{d/2}/√2 on |z| ≤ 1−e^{−d} (take |λ| = 1−e^{−d}, z = rλ/|λ|), so x has to be approximated with an error e^{−d/2}/(4d), and one needs about e^{d²} vectors. The bound exp(Cd²) for the number of balls is right, and this is where the d² comes from.
- Old: `… has a Lipschitz constant at most $e^{Cd}$. So $e^{Cd}$ points $\lambda$ and $(Cd)^{2d}$ vectors $x$ suffice.`
- New: `… has a Lipschitz constant at most $e^{Cd}$. Moreover $|k^\circ_\lambda(z)|\le(1-|z|^2)^{-1/2}\le e^{d/2}$ for $|z|\le r$, so the vectors $x$ have to be approximated with an error of at most $e^{-d/2}/(4d)$. So $e^{Cd}$ points $\lambda$ and $(1+8de^{d/2})^{2d}\le e^{Cd^2}$ vectors $x$ suffice.`

**2. Section 5: the number d_0(ε).** In Sections 5.1 and 5.2 d_0(ε) is the number of Proposition 4.1, but the proofs also use, for d ≥ d_0(ε), that log n ≥ (ε/16) log d and that 5^{2d} ≤ exp(exp(d^{1−ε})).
- Old: `Let $d_0(\eps)$ be as in Proposition~\ref{prop:main}. If $d<d_0(\eps)$, let`
- New: `Let $d_0(\eps)$ be as in Proposition~\ref{prop:main}; in this section we replace it, where necessary, by a larger number that depends only on $\eps$. If $d<d_0(\eps)$, let`

**3. Section 1.1: what [NTV] proved.** The counterexample in [NTV] is for averages over dyadic arcs. For Poisson extensions they ask for analogous results (Section 4, question 2), and these are in [NPTV].
- Old: `\cite{NTV} showed that Carleson's theorem does not hold for infinite dimensional $H$` — New: `\cite{NTV} showed in a dyadic model that Carleson's theorem does not hold for infinite dimensional $H$`

**4. Theorem 6: state what is proved.**
- Old: `The factor $\log(d+1)$ cannot be replaced by $o(\log d)$.`
- New: `Conversely, for every $d\ge2$ there is a matrix measure $\mu\ne0$ with $C(\mu)\ge c\log(d+1)\,A(\mu)$.`

**5. Theorem 7: "is not sufficient".** The abstract and Section 1.2 say that the adjoint test on rectangles is not sufficient for the Carleson measures of H²(𝔻²). Theorem 7 gives this only in the quantitative sense. One measure is obtained as follows. Let ν_s be measures as in the theorem with C₂(ν_s) ≥ 4^s. The coefficient of J^*_{ν_s}1 at 0 is ν_s(𝔻²), so ν_s(𝔻²)² ≤ ν_s(𝔻²) ≤ 1. For ν = Σ2^{−s}ν_s and R = Q_I×Q_J: ‖J_ν^*1_R‖ ≤ Σ2^{−s}ν_s(R)^{1/2} ≤ ν(R)^{1/2} by the Cauchy–Schwarz inequality, and C₂(ν) ≥ 2^{−s}·4^s for all s.
- The patch adds this as Remark 8.4 at the end of Section 8 and refers to it after Theorem 7. No number changes.

**6. Credit: bounded potentials and Green's formula.** The proof of Theorem 6 attaches a bounded potential to the measure and uses Green's formula. For scalar measures this is the method of Petermichl, Treil and Wick, Illinois J. Math. 51 (2007), 1249–1263 (their potential is −∫P_z dμ). One sentence at the end of the paragraph on Theorem 6 in Section 1.4, and the entry [PTW].

**7. Section 1.3: the question on antianalytic functions.** [NTV, Section 4, question 3]: "one suspects that a measure can be an embedding measure for analytic vector valued functions but not for antianalytic vector valued functions. What is an example of such a measure?" So they expected a negative answer.
- New: `Nazarov, Treil and Volberg \cite[Section~4, question~3]{NTV} suspected that the embeddings of analytic and of antianalytic functions are not equivalent and asked for an example; see also \cite{NPTV}. Rydhe \cite[Corollary~1.11]{Ry1} found one, with the help of examples of Davidson and Paulsen \cite{DP}.`

**8. Explicit measures and densities of rank one.** Rydhe [Ry2, Theorem 1.3] has an explicit measure for H² with the smaller loss c log d, and writes: "It may still be that Theorem 1.3 is sharp for measures with rank one-valued density function." The measure of Theorem 5(b) is explicit, has the full loss c log²d, and its density has rank one. So it settles this point. (With respect to area measure: replace the circle |z| = r_l by the annulus r_l ≤ |z| ≤ ½(1+r_l). These annuli are disjoint. The lower bound stays, since r^{n_j} ≥ r_l^{n_j} ≥ ¾; in the upper bound for the transpose the exponent 15/4 becomes 15/8, and the constant is π² + 0.04 < 10.)
- One sentence in Section 1.3 and two in Remark 6.1.

## 4. Citations

| Source | Checked | Result |
|---|---|---|
| [NTV] | complete text (authors' TeX file): Theorems 1.1, 1.2, proofs, Section 4 | quotation exact; issues 3 and 7; Appendix A follows their proof |
| [Go] | complete text (author's version) | the weights, the basis e_0,…,e_n and the use of Hilbert's matrix are described correctly |
| [Ry1] | Definition 1.2, Section 1.4, Corollary 1.11 | right; "of an abstract nature" is exact |
| [Ry2] | Propositions 1.1, 1.2, Theorem 1.3 | right; issue 8 |
| [BP] | Theorem 2.4 with the definitions | right. The dyadic analogue of Theorem 6 follows as claimed: ‖S_B‖_mult ≤ 2‖π_{S_B}‖ ≤ C log(d+1)‖S_B‖_SBMO, and ‖S_B‖²_SBMO ≤ C·A·Int |
| [CD] | Introduction, Section 5 | quotation exact |
| [LPR] | Introduction, Section 4.1 | right (tree with two preorder traversals; the open set condition is not necessary) |
| [Ha], [Ma] | abstracts and introductions | right |
| [Ka], [NPTV], [Ch], [Ca], [DP], [Pa], [Tr] | not opened; as cited in the papers above | consistent |
| [Po], [Ga] | not opened; standard theorems, used in the correct form | – |

Journal data of 13 entries compared with Crossref: right.

## 5. Novelty

arXiv (8 queries on 22 December 2026: Carleson embedding with operator-valued, vector-valued, matrix; reproducing kernel thesis; Carleson measures on the bidisc and polydisc) and a web search: no earlier result that contains Theorems 2, 3, 5(b), 5(c) or the upper bound of Theorem 6 for H². The matrix Carleson embedding theorems with matrix weights (Culiuc–Treil and others) are a different problem.

## 6. Style and build

Author line, `pdfauthor` and running head: `Curated by Paata Ivanisvili`. The sentence of the acknowledgment occurs exactly once, in an unnumbered subsection. No other product, company or project names, no e-mail addresses, no internal jargon. 18 entries, all cited; no double or missing labels. Unrefereed preprints are marked. My build of `main.tex` gives the same text as `main.pdf`.

## 7. Numerical checks (evidence only)

`code_audit2/checks.py`, output `checks.txt`: Theorem 5(b) for d ≤ 12 (transpose at most 2.4, μ growing like log²d); (8.1), (8.2) and Lemma 8.3 by enumeration; the harmonic measure; the size of the kernels in Remark 5.2; identity (7.9); the constant for annuli in issue 8.

## 8. For the sheet N010

Theorem 4 of the sheet ("the factor log(d+1) cannot be omitted") can be made precise as in issue 4. Nothing on the sheet is wrong because of this audit. The paper claims nothing that is not on the sheet, except for the constant 10 and the additions of issues 5 and 8.
