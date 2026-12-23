Curated by Paata Ivanisvili

# Paper audit 1 of `paper/bumps-for-measures` (problem N019)

22 December 2026. Start 03:15 PT, FINAL VERSION 04:05 PT. The report of the second audit was not opened.

**Audited file:** `main.tex`, md5 `0defab31ca602c30a0960071da03ed80` (18 pages, 33 references), the same at the start and at the end of the audit. `main.pdf` (md5 `aa2fa58ca255d966ca89b72a02d7e532`) has the same text as a new build.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 11.**

* Every proof in Sections 2–8 was read and re-derived twice, line by line. All proofs are complete and correct, also those that only the writer had checked (table in Section 3).
* Theorem 1.2 answers the source question in the form of the precise restatement on the sheet N019. The paper does not claim more than it proves.
* The credits are fair after the fixes 1, 2 and 7. Fix 1 adds a preprint of 19 December 2026 that the draft does not mention.
* No earlier bump condition for \(T_\mu\) with singular measures was found.
* **Extra:** the open point (2) of Section 8.3 (exact condition for \(p\ne2\)) has a short answer, with the same proof as Proposition 7.2. It is in a separate optional diff with a complete proof and needs a second check.

**Files in `code_audit1/`**

| File | Content |
|---|---|
| `fixes.diff` | the 11 minor points (15 replacements); `patch -p1` in the paper folder |
| `optional_1_all_exponents.diff` | after `fixes.diff`: Proposition 7.2 for all \(1<p<\infty\); removes open point (2). **New, needs a second check** |
| `optional_2_main_result.diff` | after `optional_1`: Proposition 7.2 and Proposition 7.1(b) for \(p=2\) as Theorem 1.2 in Section 1.3, abstract adapted (the suggestion in `STATUS.md`). No new mathematics |
| `optional_2_without_1.diff` | the same, directly after `fixes.diff`, if `optional_1` is not used |
| `optional_3_one_condition.diff` | after any of these: a remark with one condition that contains both \(K_\varepsilon<\infty\) and the Orlicz bumps. **New, needs a second check** |
| `check_statements.py`, `output_check_statements.txt` | numerical sanity checks |

All combinations (fixes; fixes+1+2+3; fixes+2w+3; fixes+1+3; fixes+3) were applied to a copy and compiled: 18 pages, no errors, no warnings, no overfull or underfull boxes.

## 2. Does the main theorem answer the question?

The source (NRTV, §5.2, p. 22) asks how one can bump general measures. The quotation in Section 1.1 agrees word for word with the arXiv PDF. The sheet asks for a condition that (i) is defined for all pairs of measures, (ii) is stronger than \(A_2\), (iii) implies the boundedness of \(T_\mu\) (uniform bounds for smooth truncations) for every Calderón–Zygmund operator, (iv) for densities leads back to an Orlicz bump condition of the source.

* (i)–(iii): Theorem 1.2(a) and the first sentence of (b); also Theorem 1.1(a).
* (iv): Theorem 1.2(b) says that (1.8) *contains* (1.2). This is weaker than "reduces to", but it is what the sheet records, and the paper says "contains". Good.
* The paper says that the question does not fix the notion of a bump. Good.
* The extra statements of the paper compared with the sheet (Sections 7, 8, Theorem 1.3 for all \(p\), Theorem 1.4(a) for all \(\nu\)) are all proved in the paper.

## 3. Proofs, statement by statement

"New" = not checked twice before this audit, according to `STATUS.md`. For all of them: **proof complete and correct.**

| Statement | New | Points checked |
|---|---|---|
| Section 1.3, (1.5) | yes | \(\lvert\log a\rvert+\lvert\log b\rvert\le\lvert\log ab\rvert+2\log^+\max\{a,b\}\) in the three cases; both directions |
| Lemma 2.1 | | \(-2/3=-1+1/3\) gives the nesting; one \(k\) for all coordinates |
| Lemma 2.2 | yes | a point of \(U\) lies in at least \(m\) cubes strictly inside \(Q\), its own class cube included |
| Lemma 2.3, (2.1), (2.2), Lemma 2.4 | | maximal cubes; \(\lVert f^*\rVert_p<\infty\) is used and noted |
| Lemma 2.5, all \(p\) | yes | tree \(\mathcal G\), unique parents, \(\mu(E_R')\ge\frac12\mu(R)\), \(h_R\) constant on the children, \(\mathrm{ch}(R)\subset\mathcal F_1\), exponents in Hölder |
| Lemma 3.1 | | factor \(2^{n+3}\); uniform continuity; comparison of \(k_\delta\) and \(K_\delta\) for \(\lvert x-y\rvert\ge2\delta\) and \(<2\delta\); Schur |
| Section 3.2, 3.3, Theorem 1.3 | | \(B_\kappa\to B\); \(Q^\sharp\); \(\lvert R_Q\rvert\le18^n\lvert Q\rvert\) if \(\ell(Q)>\kappa\); at most three generations otherwise; the hypotheses of Lerner's theorem hold for \(T_\delta\), \(f_\kappa\) |
| Remark 3.2 | yes | with \(g=\mathbf 1_{B_r}\lvert h\rvert^{q-2}h\); Rahm states his theorems for two locally finite measures and \(0\le\alpha<n\), so \(\alpha=0\) is allowed |
| Section 4, Theorem 1.1(a) | | at most \(2.89X_m+2\le5X_m\) levels; \(80\cdot2^{-m}LX_m\le160L2^{-m\varepsilon/(1+\varepsilon)}\) |
| Lemmas 5.1–5.3, Theorem 1.2 | | no doubling used; \(\Lambda_Q\ge1/C_A\); \(D\le16\sup\) |
| Theorem 1.4(a), general \(\nu\) | yes | \(\nu(\{0\})=0\) is needed and assumed; Fatou |
| Theorem 1.4(b), (c), (d), Theorem 1.1(b) | | monotonicity of \(\psi=1/\theta_{k(t)}\); every integer is taken \(n\) times; claim \(\sum\eta_k^{1/2}<\infty\) |
| Section 6.3, singular measures | | case \(X>4Y\) |
| Section 6.3, densities | yes | \(\langle\nu\rangle_Q\le2/r\) in both cases; \(\Phi(t)\ge ct\log t\) |
| Example 6.1, both parts | yes | \(\ell(Q)\ge c\,8^k\) if two pieces are met; \(\theta^2\le1\) |
| Example 6.2 | | |
| Example 6.3 | yes | constants on intervals of length \(4^{2-k}\); no common zero of \(\cos2\pi\theta\), \(\cos8\pi\theta\); lower bound \((1-a)^k\) |
| Remark 6.4 | yes | correct for images of measures under dilations; wording: fix 9 |
| Proposition 7.3 | yes | \(i(F)\) strictly increasing along the principal cubes; \(\langle\nu\rangle_Q\) varies by a factor \(<2^p\) in \(\mathcal C_F\); weights \(\rho_i\); \(\nu\)-measure \(2^{p+1-q}\nu(P)\); factor \(2^{-s-j}\), sum over \(j\ge-1\), \(s\ge0\) |
| Proposition 7.1(a), (b) | yes | (7.6) needs \(r\ge1\), that is \(p\le2\), and \(\psi\ge1\); \(\tilde\psi\) is monotone on both sides of 1; the three cases \(b>M\), \(1\le b\le M\), \(b<1\); adjoint for \(p\ge2\) |
| Proposition 7.2 | yes | \(\psi\) from \(\theta\); in the counterexample \(\langle\nu\rangle_Q\le1\) and \(\langle\mu\rangle_Q\le2^{kn}\), so the maximum is at most \(2^{kn}\) |
| Remark 7.4 | yes | splitting of \(\mathcal S\) and passage to maximal cubes; Pavlov uses his condition (1) only in his (23), for principal cubes and for cubes of the family (his pp. 8–10), and \(\lambda_R\in(0,\infty)\) only there; zeros of the weights can be removed by a small perturbation, because the family is finite. The remark depends on an unrefereed preprint, and the paper says so |
| Proposition 8.1 | yes | \(C_{T_{\mathcal S}}\le C(n)\); gluing \(\sum2^{-j}T_{\mathcal S_j}\); \((\mu\times\nu)(\{x=y\})=0\) without common atoms |
| Corollary 8.2 | yes | |
| Cantor measure, Section 8.1 | yes | \(\sigma(I)=\frac95(\frac29)^k\), product \(\frac95\), at most 12 intervals \(I\) for one \(P_I\), Carleson constant 18 |
| Proposition 8.3 and the consequence for Theorem 1.1 | yes | probability \(\frac14\) for \(x\ne y\); \(K_\delta(x,x)=0\); \(N+N+4N\) |
| Section 8.3, (1) | yes | for (1.8) use \(\Lambda_Q(\mu)\to\infty\) at \(\mu_{\rm sing}\)-almost every point and \(\Lambda_Q(\nu)\ge1/C_A\); the display needs "no common atoms": fix 10 |

## 4. Minor points (all in `fixes.diff`)

Each old text occurs exactly once in `main.tex`. "→" means "replace by".

**1. A new preprint on general measures is missing (Section 1.4, "General measures").** J. Li, C.-Y. Shen, A. Volberg and B. D. Wick, *Two-weight T1 theorem for the Riesz transform*, arXiv:2612.32079v1 (19 December 2026, 66 pages, unrefereed), Theorem 1.1: for arbitrary positive Radon measures, also with common point masses, the \(L^2\) bound for the vector of the Riesz transforms is equivalent to two testing conditions on cubes. It contains no bump condition, so it does not affect the novelty.
`under a pivotal condition.` → the same, followed by
`For the vector of the Riesz transforms, a characterization by two testing conditions was recently announced by Li, Shen, Volberg and Wick \cite{LSVW} (unrefereed preprint).`
New item before `\bibitem{Li}`:
`\bibitem{LSVW} J.~Li, C.-Y.~Shen, A.~Volberg, and B.~D.~Wick, \emph{Two-weight {$T1$} theorem for the {R}iesz transform}, unrefereed preprint (2026), arXiv:2612.32079.`

**2. Credit to Zhou (Section 1.4, "Orlicz bumps").** In Section 8 of arXiv:2610.35949v2 he proves the two auxiliary estimates and outlines the remaining changes for all finite Young functions and all \(1<p<\infty\). The companion paper says this; this paper does not.
`Recently Zhou \cite{Zh} proved the conjecture for $p=2$ and a class of doubling Young functions, and Pavlov \cite{Pa} proved it for all Young functions and all $1<p<\infty$; both papers are unrefereed preprints.` → `Recently Zhou \cite{Zh} proved the conjecture for $p=2$ and a class of doubling Young functions, and in the last section of his paper he outlined an argument for all Young functions and all $1<p<\infty$. Pavlov \cite{Pa} gave a proof in this generality. Both papers are unrefereed preprints.`
In the bibliography: `arXiv:2610.35949.` → `arXiv:2610.35949v2.`

**3. Consequence of Wu's theorem (Section 1.4).** Wu (Theorems 1.5, 1.10) disproves an *estimate*: his pairs of weights are bounded with bounded inverses, and only the quotient of the norm and the characteristics tends to infinity. So directly only the estimate in Theorem 1.2(a) fails for the sum. A single pair would need a gluing argument, which is not in the paper.
`the product $\Lambda_Q(\mu)\Lambda_Q(\nu)$ in \eqref{eq:joint} cannot be replaced by the sum $\Lambda_Q(\mu)+\Lambda_Q(\nu)$.` → `the estimate in Theorem~\ref{thm:joint}(a) fails if the product $\Lambda_Q(\mu)\Lambda_Q(\nu)$ in \eqref{eq:joint} is replaced by the sum $\Lambda_Q(\mu)+\Lambda_Q(\nu)$.`

**4. Abstract.** "The known bump conditions use Orlicz norms" contradicts the later sentence on Rahm, Spencer and Lerner, whose bumps use averages. `The known bump conditions` → `The classical bump conditions`.

**5. Relation to the operator \(v^{1/2}Tw^{1/2}\) (Sections 1.1, 1.2).** The truncations do not see a multiplication operator in \(T\) (example: \(T=\) identity, \(K=0\)). So "this is the boundedness of" holds only formally, as the source says, and "part (a) contains the theorem of [NRTV]" needs one more line.
Section 1.1: `this is the boundedness of $f\mapsto v^{1/2}\,T(w^{1/2}f)$` → `this is, at least formally, the boundedness of $f\mapsto v^{1/2}\,T(w^{1/2}f)$`.
Section 1.2, after `uniformly in $\delta>0$.` add: `If $p=2$, $\mu=w\,dx$, $\nu=v\,dx$ and \eqref{eq:A2} holds, this implies that $f\mapsto v^{1/2}\,T(w^{1/2}f)$ is bounded in $L^2(\R^n)$. Indeed, the truncated operators are uniformly bounded in $L^2(\R^n)$ (Lemma~\ref{lem:truncated}), $T$ is the sum of a weak limit of them and of the multiplication by a bounded function, and $vw$ is bounded by \eqref{eq:A2}.`
(Checked: a bounded operator with \(\langle SF,G\rangle=0\) for all \(F,G\) with supports at positive distance is the multiplication by a bounded function; \(vw\le\sup_Q\langle v\rangle_Q\langle w\rangle_Q\) almost everywhere.)

**6. Definition of a Calderón–Zygmund operator (Section 1.2).** \(Tf\) is defined only almost everywhere. `and $x\notin\supp f$, and` → `and almost all $x\notin\supp f$, and`.

**7. Credit to Nazarov (Section 1.4, "Doubling measures").** Kakaroumpas and Treil write that they extend a result of an unpublished manuscript of Nazarov (\(p=2\)) to all \(p\).
`(Kakaroumpas and Treil \cite[Theorem~1.4]{KT})` → `(Kakaroumpas and Treil \cite[Theorem~1.4]{KT}, who extended an unpublished result of Nazarov)`.

**8. "What is new".** Testing theorems also give bounds for \(T_\mu\) and singular measures. `the bounds for $T_\mu$ and measures with a singular part;` → `the sufficient conditions of bump type for $T_\mu$ and measures with a singular part;`.

**9. Remark 6.4.** The word "dilations" is ambiguous. For images of measures under \(x\mapsto rx\) the averages are multiplied by \(r^{-n}\); for densities \(w(x/r)\) the averages, and hence \(\psi(\langle\mu\rangle_Q)\), do not change. The argument uses the first meaning (\(\delta_0\) is fixed).
`Condition \eqref{eq:A2} is invariant under dilations, but the bumps $\psi(\ave\mu_Q)$ are not. This cannot be avoided.` → `If $\mu$ and $\nu$ are replaced by their images under a dilation $x\mapsto rx$, then the supremum in \eqref{eq:A2} is only multiplied by $r^{-2n}$. The bumps $\psi(\ave\mu_Q)$ do not behave in this way. This cannot be avoided.`
`If $\Lambda$ is invariant under dilations,` → `If $\Lambda$ is invariant under these dilations of measures and cubes,`

**10. Section 8.3, (1).** Corollary 8.2 needs that there are no common atoms, and without this the display is false (\(\mu=\nu=\delta_0\): all \(T_\mu\) are 0).
`a pair for which all Calder\'on--Zygmund operators` → `a pair without common atoms for which all Calder\'on--Zygmund operators`.

**11. Section 8.3, (1), a pointer.** Treil and Volberg write in the introduction of [TV] that it would be very interesting to find a simple sufficient condition that is also necessary for all Calderón–Zygmund operators. This is the open point (1).
`there is a gap.` → `there is a gap. Treil and Volberg \cite[\S1]{TV} ask for a simple sufficient condition that is also necessary for the boundedness of all Calder\'on--Zygmund operators.`

## 5. Optional additions

**5.1. The exact condition for all exponents (`optional_1_all_exponents.diff`; answers open point (2)).** Let \(1<p<\infty\), let \(\theta\ge1\) be nondecreasing, and let \(a_Q=\langle\mu\rangle_Q^{p-1}\langle\nu\rangle_Q\) if \(p\le2\), \(a_Q=\langle\nu\rangle_Q^{p'-1}\langle\mu\rangle_Q\) if \(p>2\). Then \(\int_1^\infty\frac{dt}{t\theta(t)}<\infty\) if and only if for all \(\mu,\nu\) with \(\sup_Qa_Q\theta(\max\{\langle\mu\rangle_Q,\langle\nu\rangle_Q\})<\infty\) all \(T_\mu\) are bounded from \(L^p(\mu)\) to \(L^p(\nu)\).
*Proof.* By duality let \(p\le2\), and let \(\kappa=(p-1)/2\).
*Sufficiency.* Put \(\psi=\theta\) on \((1,\infty)\) and \(\psi(t)=\min\{\theta(t^{-\kappa}),t^{-\kappa}\}\) on \((0,1]\). Then \(\psi\) satisfies (7.1). With \(a=\langle\mu\rangle_Q\), \(b=\langle\nu\rangle_Q\) and the supremum \(M\) we have \(a^{p-1}b\,\psi(a)\le\max\{M,1\}\): for \(a>1\), and for \(a\le1\), \(b\ge a^{-\kappa}\), because \(\psi(a)\le\theta(\max\{a,b\})\); for \(a\le1\), \(b<a^{-\kappa}\), because \(a^{p-1}=a^{2\kappa}\). So \(M_1<\infty\), and Proposition 7.1(b) applies.
*Necessity.* Let the integral diverge. Take \(\mu=\delta_0\), \(\eta_k=1/\theta(2^{kn})\), \(\nu=\sum_{k\ge1}2^{-knp}\eta_k\delta_{2^{-k}e_1}\). If \(k\) is the least index with \(2^{-k}e_1\in Q\ni0\), then \(\lvert Q\rvert>2^{-kn}\) and \(\nu(Q)\le2\cdot2^{-knp}\eta_k\). So \(\langle\mu\rangle_Q\le2^{kn}\), \(\langle\nu\rangle_Q\le2\le2^{kn}\), \(a_Q\le2\eta_k\), and the condition holds with the constant 2. But \(\int\lvert x\rvert^{-np}d\nu=\sum_k\eta_k=\infty\), so the first Riesz transform is not bounded. ∎
For \(p=2\) this is Proposition 7.2. It rests on Proposition 7.1(b), which I checked.

**5.2. The exact condition as a theorem in Section 1.3 (`optional_2_…diff`).** I agree with the suggestion in `STATUS.md`. Section 7 is correct, and "a function \(\theta\) of the larger average is a bump if and only if \(\int_1^\infty\frac{dt}{t\theta(t)}<\infty\)" is the best answer of the paper to the question. The diff only moves statements and adapts the abstract, "What is new", Section 1.5 and the cross-references.

**5.3. One condition that contains both (`optional_3_one_condition.diff`).** The paper says that neither \(K_\varepsilon<\infty\) nor the Orlicz condition contains the other. But all proofs use the conditions only for the cubes of one sparse family. So it is enough that every cube satisfies one of the two conditions \(\langle\mu\rangle_Q\langle\nu\rangle_Q\theta(\max\{\langle\mu\rangle_Q,\langle\nu\rangle_Q\})\le C\) and \(\langle\mu\rangle_Q\langle\nu\rangle_Q\Lambda_Q(\mu)\Lambda_Q(\nu)\le C\). The new remark (before Remark 7.4) contains the proof. If it is used with `optional_2_without_1.diff`, write "Theorem" for "Proposition" before `\ref{thm:theta}` in this remark.

## 6. Citations, compared with the originals

| Reference | What was compared | Result |
|---|---|---|
| [NRTV], arXiv:1202.2406 | quotation, p. 22; Lemma 1.1 and Theorem 1.2; convex \(\Phi\) without further regularity; smooth truncations | correct |
| [LT] | Theorem 5.1 (vector kernels, no common atoms), Proposition 2.12, Theorem 3.4 | correct |
| [Le16] | Theorem 3.1, definition of the operators, half-open cubes, \(\eta=1/(2\cdot3^n)\) | correct |
| [Le13], [NTV99], [LSUd], [Tr], [HHL] | roles; Theorem 1.11 of [LSUd], Theorem 1.2 of [HHL] | correct |
| [Li] | Theorem 5.5, Remark 5.7; for \(p=2\) the quotients are those in (1.7) | correct |
| [CURV], [NRV] | separated and one-sided conjectures | correct |
| [La] | Theorem D | correct |
| [TV], [LS] | the number \(\mu(Q)^{-1}\int_QM(\mathbf 1_Q\mu)\); setting; remark on necessity | correct; fix 11 |
| [Le22] | Proposition 3.2, Theorem 4.1 (\(\psi(t)\lesssim e^{\sqrt t}\) for \(t\ge1\)), (6.4), Sections 3, 5, 6 | correct |
| [RS] | Theorem 1.2, \(\sum\psi(2^k)^{-1/p}<\infty\) | correct |
| [Ra] | quotation (§1), example (§2), Theorems 1.2, 1.3, Conjecture 2.1 for \(\alpha=0\) | correct |
| [Zh], [Pa], [Wu] | Theorems 2.5, 2.6, Remark 7.2, Section 8 of [Zh]; all of [Pa]; Theorems 1.5, 1.10 of [Wu] | fixes 2, 3 |
| [LSSU], [L14], [Hy], [NTV10] | testing, tails, pivotal condition, common atoms (abstracts and introductions) | correct |
| [LSU] | §1 (doubling, [NTV10]); §10: \(s_j^k=(\frac13)^k(\frac23)^k\), bounded for the zeros of the Hilbert transform of \(\omega\), unbounded for the third measure | correct |
| [LW] | Theorem 1.4; doubling measures are included | correct |
| [ASU], arXiv v5 | Theorem 2; corrigendum | correct |
| [KT] | Theorem 1.4 | correct; fix 7 |
| [ALSU], arXiv v6 | §7.3, Theorem 54, Remark 55 | correct |
| [Tk] | question 496561, 22 June 2025, no answers; factorization with a sketch for \(L^2\) | correct |
| [Pe], [Zy] | not opened (standard) | plausible |
| [Sep] | title and theorem on averages in the present draft (md5 `5aabd6bdb5c04a1f14b0740294e820e6`) | correct |

Titles, volumes, issues, pages, years and DOIs of all journal references agree with Crossref. All 33 items are cited, and no citation is undefined.

## 7. Novelty

Searches on 22 December 2026: arXiv (about 25 queries: bump conditions and measures, general or singular measures and two-weight problems, sparse domination and measures, entropy bumps, direct comparison bumps, and all 38 papers in classical analysis since January 2025 with "two-weight" in the abstract), Crossref, zbMATH, HAL, DataCite with Zenodo, the papers that cite [NRTV] and [Le22] in a citation index, web.

* No earlier bump condition for \(T_\mu\) and measures with a singular part, no earlier version of Theorem 1.2, and no exact condition for functions of the averages were found.
* The closest results are those the paper quotes: [Ra] (sparse operators, \(p<q\), general measures), [Le22, Theorem 4.1] and [Le22, (6.4)]. Lerner's Theorem 4.1 does not give Proposition 7.2 even for weights, because it loses a factor for averages below 1 (example: \(\theta(t)=\log t\,(\log\log t)^{3/2}\) for large \(t\)).
* Not relevant after a look: Cen (arXiv:2611.22097), Conde-Alonso, Monti and Rizzo (arXiv:2610.08211), Li, Shen, Sawyer and Wick (arXiv:2610.16123), Bortz, Moen and Olivo (arXiv:2603.05382, Riesz potentials), two notes of He on fractional operators (Zenodo, December 2026).
* Not accessible: A. Volberg, *A bump theorem for weighted embeddings and maximal operator* (2017). Title and keywords point to Orlicz bumps for weights and the maximal operator.

## 8. House style

* Author line and `pdfauthor`: exactly "Curated by Paata Ivanisvili". One unnumbered Acknowledgments subsection with the disclosure sentence, which occurs exactly once.
* No other product, company or assistant names, no e-mail addresses, no internal words (audit, target, sheet).
* Three runs of `pdflatex`: no warnings. No undefined references.
* Novelty is claimed with "as far as we know".

## 9. Numerical checks (not part of any proof)

`check_statements.py`: (1) Proposition 7.3 for \(p=1.5,2,3\): for given \(\mu\) and \(\mathcal S\) the extremal \(\nu\) is computed exactly; the quotient of the two sides stays below 0.6, 0.9 and 3.1 up to depth 15. (2) The inequality for \(\tilde\psi\) in Proposition 7.1(b): 200000 random pairs, no violation. (3) Lemmas 2.1, 2.2. (4) The point masses in Theorems 1.1(b), 1.4(d); the Cantor pair. (5) Lemma 2.5 for \(p=2\). (6) The extension in 5.1 for \(p=1.25,1.5,1.8\).

## 10. md5

| File | md5 |
|---|---|
| `main.tex` (audited, unchanged) | `0defab31ca602c30a0960071da03ed80` |
| `main.tex` after `fixes.diff` | `23ae83fabc807a3d4945ca78ec462fea` |
| `code_audit1/fixes.diff` | `3623e488265890ee7b463c24867d1374` |
| `code_audit1/optional_1_all_exponents.diff` | `77d2767f3c54f02a0f476804d4fc7e06` |
| `code_audit1/optional_2_main_result.diff` | `65873fd43c697c8aea45239c171fbe4c` |
| `code_audit1/optional_2_without_1.diff` | `48f217bd1e81e0209d4d1fe34e9b14d3` |
| `code_audit1/optional_3_one_condition.diff` | `0a9a3b93abe676cd3b17dfe916dac9f2` |
| `code_audit1/check_statements.py` | `90d0e6bca2f2109c06ca100e9c034408` |
