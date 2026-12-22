Curated by Paata Ivanisvili

# Paper audit 2 — `paper/centered-lerner-inequality` (problem N023)

- Audited: `main.tex`, md5 `e0f2f53ac5cd7ba731a76cc012db224a` (588 lines, 12 pages), unchanged at the end. `main.pdf` is the PDF of this source (identical text layer).
- Time: 22:27 – 23:05 PT, Monday 21 December 2026. The file of the other auditor was not opened. No git command that writes. One process at a time.

## Verdict: ACCEPT WITH FIXES — FATAL 0, MAJOR 0, MINOR 11

All numbered statements are correct as printed, and their proofs are complete. The issues concern credit, literature and wording. The most important one is **m1**: the introduction lists "the uniformity in K for n = 2" as new, but it follows from Zbarsky's Theorem 1 by a three-line compactness argument.

`code_audit2/fixes.diff` (m1–m10, 19 replacements) and `code_audit2/optional_numbering.diff` (m11, 9 replacements, optional) apply with `patch -p1` in either order, separately or together. All three resulting versions compile with 0 warnings, no overfull or underfull boxes, 12 pages.

## 1. Mathematics, statement by statement

I recomputed every step by hand; only the points where an error would have been possible are recorded. The paper has no computer-assisted step.

**Lemma 2.1.** (a) greedy choice, factor 3: `2r_l + r_i ≤ 3r_i`. (b), (c): constant `3^n 2^p p/(p−1)` recomputed; `f_λ ∈ L¹` because `f ∈ L^p`. (d) at Lebesgue points; `M^i f` is defined because `Mf ∈ L^p`. Constants do not depend on K. Correct.

**Lemma 3.1** (the passage from averages to M). `S_{i+1} = 1_E + ψ∗S_i`. On E one uses `S_{i+1} ≤ S_J ≤ H` and `M^{i+1}1_E = 1`; outside E one uses `S_{i+1} = ψ∗S_i ≤ Hψ∗M^i1_E ≤ HM^{i+1}1_E`, the hypothesis being applied to `u = M^i1_E ≤ 1`. `H ≤ J+1` is finite, so there is no convergence question. Correct. The probabilistic comment after the lemma needs a small change (m4).

**Lemma 4.1** (new form of the proof, not covered by the earlier checks). (4.1): the set `¾z+¼L ⊂ L`, volume `4^{-n}|L|`, `⟨x,θ⟩ ≥ h/2`, so `E⟨X,θ⟩² ≥ 4^{-n-1}h²`. Log-concavity: `(1−t)K_x + tK_{x'} ⊂ K_{(1−t)x+tx'}` and Ball's (5.1) in dimension n(j−1). (4.3): from `f(x/λ) ≥ f(x)^{1/λ}f(0)^{1−1/λ}` one even gets `f ≤ f(0)e^{−q}` for q > 1. Formula `∫q^k e^{−q} = n(n+k−1)!|L|`; (4.4) from k = 0; the second moment bounds from k = 2: lower constant `1/(e² n! 4^{n+1})`, upper constant `e² n (n+1)!`. Comparison with (4.2) gives both inclusions with `a = 2^{n+1}e(n(n+1)!)^{1/2}`, because `n! ≤ n(n+1)!`. `c_1 ≤ a^{-1}`, `c_1 ≤ 1 ≤ C_1`. For j = 1 the level set is K although φ is not continuous. Uniform in K and j. Correct.

**(5.1), Proposition 5.1.** `(x−y)/s ∈ (2/s)K ⊂ c_1√j K` iff `j ≥ 4/(c_1s)²`. n ≥ 3: `ζ(3/2) = 2.61 < 3`; `m ≤ 5/(c_1s)²` because `(c_1s)^{-2} ≥ 1`; the quotient is at least `c_1 2^{-n/2}5^{-(n-2)/2}(c_1s)^{n-2}/(1+3C_1)`. n ≤ 2: the series diverges, m is fixed, the quotient tends to `c_1/C_1`, and the threshold J depends only on n and δ. Monotonicity in N by Lemma 2.1(d). Correct.

**Lemma 5.2, Theorem 3.** The largest radius exists: `{r: A_r1_E(x) ≥ δ}` is non-empty (density 1 > δ), closed in (0,∞) and bounded (|E| < ∞). `|E∩Q_i^*| < δ3^n|Q_i|` because 3r(x_i) > r(x_i). The hypothesis holds for E and each Q_i. (b): `∫pλ^{p−1}|{M^Nf ≥ bλ}|dλ = b^{-p}‖M^Nf‖_p^p`. Theorem 3 with `c_0 = min(c_2/2, 3^{-n})`, since `2^{-γ} ≥ ½`. Best possible exponent for balls: `|{u ≥ c_0Λ^{-γ'}}| = CΛ^{γ'/γ}|B|`, which is `o(Λ)` for γ' < γ. The bound `N ≤ C(n)Λ^{2/n}` is true, but its proof is not written anywhere (m5).

**Lemma 6.1, Theorem 1.** Sublinearity and induction; `C = Σκ^i` depends only on n and p. The assumptions on p are exactly pγ < 1; the factor `c_2^pδ^{-(1−pγ)}/(2·3^n)` tends to infinity as δ → 0. So C = C(n,p), independent of K. Correct for all n ≥ 1.

**Theorem 2, Remark 7.1.** `A_ru ≤ min(1, A_r|·|^{2−n}) ≤ u`. For |x| ≥ 2R: `Mf_R ≤ 2^{n−1}nR²|x|^{-n}`. `2p+n−np = ε`; both integrals in (7.1) are at most `C(n)R^ε`, uniformly for (n−1)/(n−2) ≤ p ≤ n/(n−2), because `∫_1^2 s^{ε−1}ds ≤ 1` and `1/(n(p−1)) ≤ (n−2)/n`. At ε = 0 the numerator is bounded and `‖f_R‖_p^p ≥ nω_n log R`. For p < n/(n−2): `C^p ≥ nω_n(1−R^{-ε})/(εC(n))`. Correct.

**Remark 7.2** (heat maximal function; the case n ≤ 2 was unchecked). `M_Hf` is lower semicontinuous, `f ≤ M_Hf ≤ M_Bf` a.e.; `sup T^j1_E ≤ (4πjt)^{-n/2}δω_n = ω_n(4πj)^{-n/2}` with t = δ^{2/n}; lower bound factor e^{-1} for jt ≥ 1. The covering argument uses only averages over balls, monotonicity and homogeneity. For n ≤ 2 the quotient tends to e^{-1}. "Slightly stronger" is right, because `M_Hf − f ≤ M_Bf − f`. Theorem 2 for M_H with the same functions. Correct for all n.

**Lemma 8.1, Proposition 4(a).** Everywhere versus almost everywhere is handled correctly (`v_G ≥ Mv_G` everywhere because `A_rv_G ≤ v_G` everywhere). Jensen for t^θ, θ = q/p. Correct.

**Proposition 4(b)** (new proof, unchecked before). Step 1: with a(R) ≤ C'R^{2−n} one gets `|{v>λ}∩RK|^γ ≤ C'2^{n−2}|K|^γ/(c_2λ)`, so v lies in weak L^{p_1} and, since v ≤ 1, in L^q for q > p_1. This contradicts q_0 > p_1. Step 2, Case 1: E has density ≥ η in x+ηsK; ‖x‖_K ≤ 1+ηs ≤ 2; ‖(w−x)/(ηs)‖_K ≤ 3/(ηs) = R; `s^{n−2} = 3^{n−2}(ηR)^{2−n}` gives the bracket as printed; N' exists by compactness of RK and depends only on K and R. Case 2: `δ(ηs)^{-n} = η^{-n}`; the three terms of the bound of S_J are each at most a multiple of `η^{−1−2/n}` (exponents checked by computer algebra as well); lower bound `c_3η^{−2}s^{n−2}`; quotient `η^{−1+2/n} = η^{−γ}`. Order of choices: η from C_0, then s from Step 1 with s^n ≤ ½; possible because `R^{n−2}a(R)` is unbounded, but bounded on bounded sets. N does not depend on E. Step 3: `Θ(p_1) = 2^{p_1+1} > 2^{p_1}` and continuity. Correct.

**Proposition 5.** `(t+rK_2)∩ℓK_2 ≠ ∅` forces r ≥ ‖t‖−ℓ; for r ≥ τ the factor is at most `min(1,(ℓ/τ)^k)`; with ϱ = ℓ(1+σ) one gets the printed integral; `(1+σ)^{k−1}min(1,σ^{−kp})` is integrable since kp > k; g(ℓσ) → 0 for each σ > 0. Correct. It gives the failure for all p ≥ d/(d−2) directly.

**Lemma 8.2.** Minimum of a lower semicontinuous function; `ΔU_ε = 2nε`, so the gain is εnr² + O(r³). Isotropy is used with the factor 1/|K|, as defined. Correct.

**Lemma 8.3** (shortened proof, unchecked before). Polar coordinates give the factor `4dλP(ξ_1>λ)`; total mass `2dE(ξ_1)_+² = 1`; second moment `3/(2(d+2))`. Bracket: `dR_*²/4 = 1/400`; Chebyshev at λ = 5/(√D|y|) gives `3D|y|²/(50(d+2))`. `[−b,b] ⊂ [t−√3r, t+√3r]` also for t < 0. `b/|y'| ≥ 0.2/10 = 1/50`. `1−D = 2−d`, and `|y|^{2−d}/|y| = |y|^{−D}`. `0.93(π/6)^{1/2}e^{0.605} = 1.2323`. Correct. Independent numerical values of A_rh(x) from the exact law of |y'| (`code_audit2/checks.py`): between 1.30 and 2.23 for z = 1.1, 1.2, …, 1.5 and n = 30, 10², …, 10⁶; for large n the minimum is 1.32, at z = 1.1.

**Proposition 6.** (i)–(iii) correct; (iii) uses Lemma 8.1(b) with b = μ(R), E = RB. (iv): on |x| = 1 the comparison function is at most `R_*^{n−2}(1+0.2χ) ≤ w`, on |x| = R it is ≤ 0; `(|x|²−1)(|x|+1)^{-n}|x|^{n−2} = (1−|x|^{−2})(1+|x|^{−1})^{−n}`; `P(1.1<|Z|<1.5) = 0.1377`; `0.2·0.6·0.13 = 0.0156 > 0.01`; `2n/R_* = 20n√d = Γ`. Conclusion: `n/β > (n−1)/(n−3)` iff `(n−1)log1.01/logΓ > 2`, true from n = 3019 on. So p_0(K) ≤ (n−1)/(n−3) < q_0(K) for large n, and p_0 and q_0 do differ. Correct.

**Sections 1.2, 1.3, 1.6.** The equivalence of (1.2) and (1.3), the remark on M_{K,λ}, "for balls exactly one exponent", and "the same as the question whether p_0(K) = n/(n−2) only for ellipsoids" are correct. The paper claims more than the sheet only where `STATUS.md` says so (Propositions 4–6, Remarks 7.1, 7.2, best exponent), and these parts have complete proofs.

## 2. Credit and sources

Read: the archived poster of 2013, arXiv:1602.05895, 1807.04399, 1908.08425, 1908.08487, math/0409017, Korry, Kinnunen–Martio (text of an online copy). Read in part: Koosis 1983 (pp. 79–81), Ball (Lecture 5), Lovász–Vempala (Theorem 5.14, authors' version), `paper/mini-observations` (Section 3), arXiv:2601.19272 and 2210.00526 (statements, proof of Lerner's Theorem 1.1), Wang–Yan (statements), arXiv:2609.12440, 2610.10247, 2612.32660 (introductions). Not read: Lerner 2010, Fiorenza 1987. Bibliographic data compared with the DOI records of the publishers where they exist, otherwise with the documents or with later papers.

| citation | result |
|---|---|
| quotation from the poster, Remark 1 | verbatim correct; the original address answers 404, the archived copy exists (m7) |
| [IJN17, Sections 1.1, 2]; Lerner's constant | correct; `b_n = 1/B(n)`, B(n) ≤ 5^n for every norm |
| [IZ, Theorem 1, Section 1], [PL, Theorem 1.1] | correct |
| [Zb, Theorems 1, 3, Remark 2, Question 4] | correct, quotation verbatim; cube and cross-polytope: I verified the condition independently (`E X_1⁴ − 3(E X_1²)² = −2/15`; `24 − 3·4 = 12`; the sum of the pure fourth derivatives of 1/|x| is 42 at e_1 for n = 3) |
| "the converse does not follow" in [IZ, PL, Zb] | correct in all three |
| [Ko, Theorem 1], [MS, Theorem 3.5], [KM, Theorem 2.5, Remark 2.3], Koosis | correct; Koosis: théorème on p. 80 |
| [Ba, (5.1)], [LV, Theorem 5.14], [Four, Proposition 3.1] | correct |
| three preprints of 2026 on norms | exist, titles and authors correct |

Searches on 21 December 2026 (arXiv titles and abstracts, web, lists of works citing [IJN17], [IZ], [PL], [Zb], [Le], [Ko], [MS]) found no earlier or competing proof of Theorem 1 for n ≥ 3, nor of Theorem 3 or Propositions 4(b), 5, 6. Missing related work: see m2, m3.

## 3. Issues and replacement texts

Every old text occurs exactly once in the audited file. The same list is executable: `python3 code_audit2/make_fixes.py both main.tex fixed.tex`.

**m1 (credit, the most important one).** Section 1.4 claims the uniformity in K for n = 2 as new. For K_0 ⊂ K ⊂ (1+η)K_0 one has M_Kf ≥ (1+η)^{-n}M_{K_0}f and M_{K_0}f ≥ (1+η)^{-n}M_Kf. So A(K,p) = inf‖M_Kf‖_p/‖f‖_p is continuous in K; it is invariant under linear maps; modulo linear maps the symmetric convex bodies form a compact space (John, Blaschke). By [Zb, Theorem 1] A(K,p) > 1 for every K ⊂ ℝ², hence min_K A(K,p) > 1. In the same sentence "Theorem 1 for n ≥ 3" is claimed without the exception of p close to 1, which was known (as the paper says itself, with a constant independent of K).

Old: `Theorem~\ref{thm:main} shows this for $n=2$. For $n=1$ there is nothing to show,`
New: `Theorem~\ref{thm:main} shows this for $n=2$. It also follows from his theorem by compactness: if $K_0\subset K\subset(1+\eta)K_0$, then $M_Kf\ge(1+\eta)^{-n}M_{K_0}f$ and $M_{K_0}f\ge(1+\eta)^{-n}M_Kf$. So the best constant in \eqref{eq:lerner} is a continuous function of $K$. It does not change under linear maps, and modulo linear maps the symmetric convex bodies in $\R^n$ form a compact space. For $n=1$ there is nothing to show,`

Old: `the following is new: Theorem~\ref{thm:main} for $n\ge3$, the uniformity in $K$ for $n=2$, Theorem~\ref{thm:sets}, and Propositions~\ref{prop:general}(b), \ref{prop:product} and~\ref{prop:cylinder}.`
New: `the following is new: Theorem~\ref{thm:main} for $n\ge3$ (only exponents close to $1$ were covered before), Theorem~\ref{thm:sets}, and Propositions~\ref{prop:general}(b), \ref{prop:product} and~\ref{prop:cylinder}.`

In the abstract the corresponding clause is then better omitted.
Old: `This is known from work of P\'erez L\'azaro and of Zbarsky, for $n=2$ with a constant that depends on $K$.`
New: `This is known from work of P\'erez L\'azaro and of Zbarsky.`

**m2 (literature).** Related lower bounds are missing: Melas–Nikolidakis–Stavropoulos 2013 (dyadic; cited in the poster and in [IJN17]), Pan–Dong 2022 (uncentered operator, metric measure spaces), Lerner 2026 (restricted reverse weak-type bound, the closest relative of Theorem 3). Both later papers build on [IJN17].

Old: `Sets with a prescribed average of $f$, together with a covering lemma, are used in \cite{IJN17,Zb}.` (end of the paragraph)
New: the same sentence, a blank line, and the paragraph
`\emph{Other maximal operators.} Melas, Nikolidakis and Stavropoulos \cite{MNS} found sharp local lower bounds for dyadic maximal operators. Pan and Dong \cite{PD} extended Lerner's inequality for the uncentered operator to a class of metric measure spaces. Lerner \cite[Theorem~1.1]{Le26} proved that $|\{\mathcal M\one_E>\lambda\}|\ge\bigl(1+c_n\frac{1-\lambda}\lambda\bigr)|E|$ with some $c_n>0$ for $0<\lambda<1$ and all subsets $E$ of a cube $Q$ with $0<|E|\le\lambda|Q|$, where $\mathcal M$ is the uncentered maximal operator over the cubes contained in $Q$. Theorem~\ref{thm:sets} is an estimate of this kind for the iterates of $M_K$.`

Before `\bibitem{LV}` insert
`\bibitem{Le26} A.~K.~Lerner, \emph{On an improved restricted reverse weak-type bound for the maximal operator}, Bull. Lond. Math. Soc. \textbf{58} (2026), no.~6, Paper No.~e70419; arXiv:2601.19272.`
Before `\bibitem{PL}` insert
`\bibitem{MNS} A.~D.~Melas, E.~N.~Nikolidakis and Th.~Stavropoulos, \emph{Sharp local lower $L^p$-bounds for dyadic-like maximal operators}, Proc. Amer. Math. Soc. \textbf{141} (2013), no.~9, 3171--3181.`
`\bibitem{PD} W.-Y.~Pan and X.-H.~Dong, \emph{Lower bounds for uncentered maximal functions on metric measure space}, preprint, 2022, arXiv:2210.00526.`

**m3 (exact citations).** Fiorenza and Koosis are named without a reference, and the note of Wang and Yan on the iterates of the centered operator is missing.

Old: `For $n\le2$ this was observed before by Fiorenza; see \cite[Remark~2.3]{KM}.`
New: `For $n\le2$ this was observed before by Fiorenza \cite{Fi}; see \cite[Remark~2.3]{KM}.`
Old: `who attribute a version for continuous functions in the plane to Koosis.`
New: `who attribute a version for continuous functions in the plane to Koosis \cite[p.~80]{Koo}. For $n\le2$ the limit is the constant $\|f\|_\infty$; see also Wang and Yan \cite{WY}.`

Before `\bibitem{IJN13}` insert
`\bibitem{Fi} A.~Fiorenza, \emph{A note on the spherical maximal function}, Rend. Accad. Sci. Fis. Mat. Napoli (4) \textbf{54} (1987), 77--83.` (not read by me; data as in [KM] and [IJN17])
Before `\bibitem{Ko}` insert
`\bibitem{Koo} P.~Koosis, \emph{La plus petite majorante surharmonique et son rapport avec l'existence des fonctions enti\`eres de type exponentiel jouant le r\^ole de multiplicateurs}, Ann. Inst. Fourier (Grenoble) \textbf{33} (1983), no.~1, 67--107.`
Before `\bibitem{Wu}` insert
`\bibitem{WY} Z.~Wang and D.~Yan, \emph{Iterated Hardy--Littlewood maximal function}, J. Univ. Chinese Acad. Sci. \textbf{35} (2018), no.~4, 433--437.`

**m4 (exact statement).** After Lemma 3.1: ψ is not assumed to be even, and then the walk has steps with density ψ(−·); moreover the lower bound S_J(x)/H holds only for almost every x, because H is an essential supremum.

Old: `The number $S_J(x)$ is the expected number of visits to $E$ at the times $0,1,\dots,J$ of a random walk that starts at $x$ and has independent steps with density $\psi$. The probability of at least one visit is at least $S_J(x)/H$ by the strong Markov property, and for almost every $x$ it is at most $M^J\one_E(x)$.`
New: `If $\psi$ is even, then $S_J(x)$ is the expected number of visits to $E$ at the times $0,1,\dots,J$ of a random walk that starts at $x$ and has independent steps with density $\psi$. For almost every $x$ the probability of at least one visit is at least $S_J(x)/H$, by the strong Markov property, and at most $M^J\one_E(x)$.`

**m5 (complete proof).** After Theorem 3: "the proof gives N ≤ C(n)Λ^{2/n}", but the proof does not record a bound for J(n,δ).

Old: `So the quotient is at least $c_2s^{n-2}=c_2\delta^\gamma$ with some $c_2=c_2(n)>0$.`
New: `So the quotient is at least $c_2s^{n-2}=c_2\delta^\gamma$ with some $c_2=c_2(n)>0$, and $J(n,\delta)=2m\le10\,c_1^{-2}\delta^{-2/n}$.`

**m6 (undefined symbol).** The abstract uses sK without s.

Old: `random walks with steps uniformly distributed in $sK$, and these are compared`
New: `random walks with steps uniformly distributed in a dilate of $K$, and these are compared`

**m7 (source of the question).** The reader cannot check the quotation at the printed address.

Old: `formerly at \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.`
New: `formerly at \url{https://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}; archived copy: \url{https://web.archive.org/web/20150811005626/http://users.math.msu.edu/users/ivanisvi/PaataPoster.pdf}.`

**m8 (numbering of the sources).** The numbers of theorems were taken from the arXiv versions; the paper does not say so.

Old: `\emph{Dimensions one and two.} For $n=1$, Ivanisvili and Zbarsky`
New: `The numbers of theorems and sections in \cite{IJN17,IZ,MS,PL,Zb} are those of the arXiv versions.`, a blank line, and the old text.

**m9 (spelling).** "centre" and "center(ed)" are mixed.

Old: `be an ellipsoid with centre $0$, for example a ball` — New: `be an ellipsoid with center $0$, for example a ball`
Old: `Every $x\in F$ is the centre of a set` — New: `Every $x\in F$ is the center of a set`

**m10 (form).** Lemma 8.1 starts with its list, without hypotheses, and is set with a gap in the first line.

Old: `\begin{lemma}\label{lem:v}` + line break + `\begin{enumerate}` — New: `\begin{lemma}\label{lem:v}` + line break + `Let $K$, $G$, $M$ and $v_G$ be as above.` + line break + `\begin{enumerate}`

**m11 (optional; separate file).** "Proposition 5" (products) and "Proposition 5.1" (local estimate) are different statements, and both are used in Section 8. `optional_numbering.diff` turns the second one into Lemma 5.1: environment `proposition` → `lemma`, label `prop:local` → `lem:local`, six references, and the unused `\newtheorem{proposition}` is deleted. The nine old texts are in `make_fixes.py`.

## 4. Form

Author line, metadata, Acknowledgments subsection: as prescribed. No other mention of tools, companies or addresses. No undefined reference, no overfull or underfull box. Title and abstract are accurate; with m6 the abstract is self-contained. The paper is short, neutral and self-contained; no part is repeated.

## 5. Suggestions without a diff

- After Proposition 6 one could add that p_0(K) > n/(n−2) for these K as well (Proposition 4(b)); then all three inequalities n/(n−2) < p_0(K) ≤ (n−1)/(n−3) < q_0(K) are visible.
- Further related papers, not necessary: W.-Y. Pan, arXiv:2211.15147 (fixed points of uncentered operators, with a survey of the centered case); Colzani and Pérez Lázaro, Colloq. Math. 118 (2010), 379–389 (eigenfunctions of the maximal operator).

## 6. For the coordinator (outside my files)

m1 also applies to the sheet N023 (paragraph "Credit and novelty": "and, for n = 2, a constant that does not depend on K") and to `targets/centered-lerner-inequality/AUDIT.md` ("New as far as we can tell: … the independence of K for n = 2").

## 7. Files

| file | md5 |
|---|---|
| `code_audit2/fixes.diff` | `7682fba757c741f2f02f9bedc1ffbe7c` |
| `code_audit2/optional_numbering.diff` | `b9dfb1a0e63f411a20f0a9b2af998b8d` |
| `code_audit2/make_fixes.py` | `68a50d97a72eb500f0cce215c8b3b794` |
| `code_audit2/checks.py`, `checks_output.txt` | `9ae76e819fbc08f25a44246519f49831`, `a4ca141e835bbc04f786a671f0c2429e` |
