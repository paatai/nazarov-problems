Curated by Paata Ivanisvili

# AUDIT_paper_1 — `paper/almost-intertwiners-singular/main.tex` (N013), auditor 1

Object: `main.tex`, md5 d0117cdd08a26747b1792b7209e00f81 (checked before, during and after the audit), 676 lines, 14 pages; `main.pdf` (md5 ecd292e127fff00f135a4e0ad2976c80) has the same text as a fresh compilation (three runs, no warnings, no overfull or underfull boxes).
Audit: 21 December 2026, 16:25–16:56 PT (first version with the verdict table: 16:46 PT). `main.tex` was not edited; no git command that writes was used; the other auditor's file was not opened. For context I had read `STATUS.md`, the target's `AUDIT.md`, the hostile audit and the blind reconstruction (the source of Sections 3–5).
The estimates below were then derived again from the definitions, line by line.

## 1. Overall verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 7 (F1–F7 in Section 3).

I found no error in any theorem, lemma or displayed estimate, and no gap in a proof. The theorem of Bessonov, the conjecture of Kapustin and the passage of Nazarov–Volberg are quoted correctly; all three sources were opened (Nazarov–Volberg in the authors' preprint). The fixes concern credits (F1), one sentence whose proof is
missing (F2), three small precisions (F3–F5), the version of a quoted source (F6) and two titles (F7). They consist of ten replacements; each old text occurs exactly once in the source, and the patched file compiles to 14 pages without warnings
(`patch -p1 < code_audit1/fixes.diff` inside the paper folder, tested on a copy).

## 2. Verdict for every numbered statement

| Statement | Verdict | Comment |
|---|---|---|
| Theorem A (quoted) | CORRECT | Bessonov, Theorem 1; stated there for every s-regular summation method |
| Conjecture (quoted), (1.2) | CORRECT | verbatim from Bessonov–Kapustin, p. 2; Kapustin's Conjecture 1.2 is described correctly |
| Theorem 1, (1.3) | CORRECT | sign and constant −9/(2π) also confirmed numerically on three scales |
| Theorem 2 | CORRECT | every r ≥ 4 with one measure; all N, not only a subsequence, in the direction of the future |
| Text after Theorem 2 (C-symmetry) | CORRECT | (CXC)U−U(CXC) = CU^{−1}(UX−XU)U^{−1}C checked |
| Theorem B (quoted), (1.4) | CORRECT | Bessonov–Kapustin, Theorem, part 1), same hypotheses |
| Corollary 3 | CORRECT | the three spans are contained in the first one, so one contradiction is enough |
| Section 1.4, formula with the Fejér kernel | CORRECT | sign, factor \bar z and error 2‖X‖/N checked |
| Section 1.5 | CORRECT | I know no answer to the four questions |
| (2.1)–(2.3) | CORRECT | |
| (3.1)–(3.4) | CORRECT | all four consequences follow from (3.3) as printed |
| Theorem 4 (a), (b), (c), (d) | CORRECT | Section 4 |
| (3.9)–(3.14) | CORRECT | constants 5m+2, 12, 2^{−j} confirmed |
| Lemma 3.1 | CORRECT | |
| (3.15)–(3.19) | CORRECT | (3.19) holds for every N ≥ T_1 |
| Lemma 3.2 | CORRECT | |
| Lemma 3.3 | CORRECT | |
| Lemma 4.1 (a), (b), (c), (4.1), (4.2) | CORRECT | also in exact rational arithmetic |
| Section 4.3, first paragraph | CORRECT | Im α^± = ±9/(4π) |
| Remark 4.2 | CORRECT | not audited before; the rank is exactly six (F4) |
| Lemma 5.1 (a), (b), (c), (5.1), (5.2) | CORRECT | wording in (c): F5 |
| Remark 5.2 | CORRECT | |
| Proposition A.1 (a)–(d), (A.1) | CORRECT | credits: F1 |
| Sentence after Proposition A.1 | TRUE, PROOF MISSING | F2 |
| Abstract, introduction | CORRECT | nothing beyond the theorems is claimed; F3, F6 |

## 3. Fixes (exact replacement text)

**F1 (MINOR). Appendix A, first paragraph, line 585, and bibliography, line 660: credits.** (i) The mutual singularity in Proposition A.1(a) is already in Kapustin 2005: assertion 4) of the main theorem says that the restrictions of the singular parts of μ and ν to {φ ≠ 0} and {ψ ≠ 0}
are mutually singular. (ii) Kapustin, *Cauchy-type integrals and singular measures*, Lemma 5.1: "Assume that the spectral measures of unitary operators U_1, U_2 are mutually singular. Then for any bounded operator X, the Cesàro means of the operators U_2^nXU_1^{−n} tend to the zero operator
in the weak operator topology." Its proof (a subsequence with a non-zero limit gives a non-zero intertwiner) is the argument of the paper for part (c). Bessonov and Kapustin quote this lemma on p. 3; the paper does not cite it.
```latex
% old
The singularity in part (a) of the following proposition is the case of one term in \cite[Theorem~6.1]{K11}. The convergence in part (c) is \cite[Theorem~7.1]{K11}, which is deduced there from the case of mutually singular spectral measures \cite[Theorem~5.1]{K11}.
% new
The singularity in part (a) of the following proposition follows from assertion~4) of the main theorem of \cite{K05}; it is also the case of one term in \cite[Theorem~6.1]{K11}. The convergence in part (c) is \cite[Theorem~7.1]{K11}, which is deduced there from the case of mutually singular spectral measures \cite[Theorem~5.1]{K11}. In that case the averages tend to zero for every bounded operator $X$, by \cite[Lemma~5.1]{K13}; the proof of (c) below uses the same argument.
```
```latex
% old
English transl., Funct. Anal. Appl. \textbf{46} (2012), no.~2, 100--109.
% new
English transl., Funct. Anal. Appl. \textbf{46} (2012), no.~2, 100--109.

\bibitem{K13}
V.~V.~Kapustin, \emph{Cauchy-type integrals and singular measures}, Algebra i Analiz \textbf{24} (2012), no.~5, 72--93 (Russian); English transl., St. Petersburg Math. J. \textbf{24} (2013), no.~5, 743--757.
```

**F2 (MINOR). Sentence after Proposition A.1, line 604.** Part (d) describes T only on the vectors f(U_1)g_1. The sentence "X is the sum of an exact intertwiner and a two-weight Cauchy transform" also needs that T vanishes on the orthogonal complement of these vectors. This is true. P_1 commutes with
U_1 and P_1g_1 = g_1, so V = T(I−P_1) has the commutator (·,(I−P_1)g_1)g_2 = 0; moreover V = E_2(𝕋∖S)VE_1(S), hence V = E_2(𝕋∖S)E_2(S)V = 0. The same argument applies to (I−P_2)T.
```latex
% old
So $X$ is the sum of an exact intertwiner and a two-weight Cauchy transform between mutually singular measures.
% new
The operator $T$ vanishes on the orthogonal complement of $\{f(U_1)g_1\colon f\in L^2(\mu_1)\}$, and its range is contained in $\{g(U_2)g_2\colon g\in L^2(\mu_2)\}$. Indeed, let $P_1$ and $P_2$ be the orthogonal projections onto these two reducing subspaces. By (b), $T(I-P_1)$ and $(I-P_2)T$ are exact intertwiners, and they vanish by the argument at the end of the proof of (c). So $X$ is the sum of an exact intertwiner and a two-weight Cauchy transform between mutually singular measures.
```

**F3 (MINOR). Section 1.2, line 68.** The paragraph is about singular U_1 and U_2, so the example has to have a singular U_2. It has: a perturbation of finite rank does not change the absolutely continuous part (up to unitary equivalence), and the abstract of Kapustin 2012 speaks of pairs of operators with singular spectral measures.
```latex
% old
there is a unitary operator $U_2$, a perturbation of $U_1$ of rank two, such that
% new
there is a singular unitary operator $U_2$, a perturbation of $U_1$ of rank two, such that
```

**F4 (MINOR). Remark 4.2, lines 473 and 481.** (V_2−V_1)W = 2is Q(AV_1−V_1A)Q with invertible Q, W and s ≠ 0, so the rank is that of AV_1−V_1A, which is six.
```latex
% old
such that $\rank(V_2-V_1)\le6$ and the Ces\`aro means
% new
such that $\rank(V_2-V_1)=6$ and the Ces\`aro means
```
```latex
% old
so that $\rank(V_2-V_1)\le6$. Moreover,
% new
so that $\rank(V_2-V_1)=6$, since $Q$ and $W$ are invertible. Moreover,
```

**F5 (MINOR). Proof of Lemma 5.1(c), line 550.** "Let Nℓ > Q. Then ℓ|a−b| ≤ 1" reads as if the second fact followed from the first one. It follows from ℓ ≤ ℓ^{(n)}.
```latex
% old
Let $N\ell>Q$. Then $\ell|a-b|\le1$ for $a,b\in D^{(n)}$, and the inequality
% new
Let $N\ell>Q$. Since $\ell\le\ell^{(n)}$, we have $\ell|a-b|\le1$ for $a,b\in D^{(n)}$, and the inequality
```

**F6 (MINOR). Section 1.2, line 74.** The quotation and "Section 7, item 1" were taken from the authors' preprint; the journal version was not available. The paper says for the other sources which version is used, and it should do so here.
```latex
% old
and the numbering of the Russian originals of \cite{K11} and \cite{K12}.)
% new
and the numbering of the Russian originals of \cite{K11} and \cite{K12}. The quotation from \cite{NV} and its place follow the authors' preprint of that paper.)
```

**F7 (MINOR). Bibliography, lines 654 and 660.** Titles of the published translations (publishers' data).
```latex
% old
\emph{Averaged wave operators on the singular spectrum}, Funktsional.
% new
\emph{Averaged wave operators on singular spectrum}, Funktsional.
```
```latex
% old
\emph{Boundary values of Cauchy-type integrals}, Algebra
% new
\emph{Boundary values of Cauchy type integrals}, Algebra
```

## 4. Re-derivation of Sections 3–5 and of the appendix

* **(3.4).** L_kη_k ≤ 2^{−k}ℓ_{k−1}/(cL_k) gives the first two bounds (Σ_{k>j}2^{−k} = 2^{−j}, ℓ_{k−1} ≤ ℓ_j, L_k ≥ L_j). L_j⁴ℓ_j/w_j = L_j⁴η_j² ≤ 4^{−j}ℓ_{j−1}²/c². With w_k ≤ 1 ≤ L_k this gives s_j ≤ ℓ_j²Σ_{k>j}4^{−k} ≤ ℓ_j². The scales can be chosen one after the other, because L_j depends on 𝔟_1,…,𝔟_j only.
* **(3.9), exact cancellation.** β_i(γ_i'−γ_i) = (β_{i,j}+η_jB)η_jΔG + u_i'η_jΔG + β_iu_i, error ≤ t_j·2η_jL_j + 2t_j ≤ 3t_j. In δ(ω')−δ(ω) the digits before j cancel, the jth term is η_j²(Δ_j(b)−Δ_j(a)) − η_jΣβ_{i,j}ΔG (β_{i,j} is the same at ω and ω'), and the later digits give at most 2(m+1)t_j. The terms
  β_{i,j}η_jΔG cancel exactly; the rest is η_j²κ_j(a,b) with the error (3m+2m+2)t_j.
* **(3.10).** |u| ≤ 2ℓ_j²+(2L_jℓ_j)² ≤ 6L_j²ℓ_j²; y = u/(iℓ_j(a−b)) has |y| ≤ 6L_j³ℓ_j ≤ 6/(4c²) < 1/2.
* **(a), no atoms and singularity.** (3.10) gives ζ(ω) ≠ ζ(ω'), so ζ is a homeomorphism onto ζ(Ω), and points have mass at most 2^{−j} for every j. Covering: w_j^{−1} intervals of length 2Σ_{k≥j}L_kℓ_k ≤ (8/3)4^{−j}w_j, so |θ(Ω)| ≤ (8/3)4^{−j} for every j. P has full support, so supp μ = ζ(Ω).
* **(3.11).** 12L_j⁴ℓ_j/w_j ≤ 12·4^{−j}/c²; the second term is at most (10m+4)/(20m+20)·2^{−j} ≤ 2^{−j−1}. The sum is below 2^{−j}. Hence ‖R‖ ≤ ‖R‖_{HS} ≤ 1/2.
* **Boundedness.** The event {ω_k = ω'_k, k < j} has probability w_j, which gives (3.12). Zero column sums give X_j𝔼_{j−1} = 0, zero row sums give 𝔼_{j−1}X_j = 0 (the factor e^{−iθ_j} depends on the first j−1 digits only). So X_j = Π_jX_jΠ_j, the sum converges strongly and ‖X‖ ≤ Λ+1/2.
* **Commutator and rank.** X^{(n)} → X strongly, X^{(n)}U−UX^{(n)} → κ in L²(P×P). The expansion (3.14) has m+2 terms. Lemma 3.2: κ is continuous and open sets have positive measure, so vanishing of all p×p minors almost everywhere means everywhere; the rescaled kernel tends to κ_𝔟 on the points that differ in
  the jth digit only, with the error (5m+2)t_jw_j/ℓ_j ≤ 2^{−j}. Lemma 3.3: Σu_kv_k+Σg_kh_k with two linearly independent families has rank r.
* **(3.15)–(3.17).** With z = ζ(ω), z' = ζ(ω') the kernel of U^{−n}X_jU^n is Ξ_j(z/z')^n; so n > 0 (future) belongs to e_j(+nℓ_j). τ_j(−n) = τ_j(n). First bound: |e_j(x)| ≤ 2L_j²|x|, which uses e_j(0) = 0. Second bound: |y| ≥ ℓ_j/L_j−2ℓ_j² ≥ ℓ_j/(2L_j) since 4L_jℓ_j ≤ 1, and |e^{iy}−1| ≥ 2|y|/π.
* **(3.18), (3.19).** T_{j+1} ≥ 2^{j}/ℓ_j². For k > j(N): |a_k| ≤ 2L_k²T_kℓ_k = 2^{−k}. For k < j = j(N): |a_k| ≤ 4π2^jL_j⁴ℓ_j/ℓ_k ≤ (4π/c²)2^{−j}. So every N ≥ T_1 is covered, also in the passage from one scale to the next. This is what Theorem 2 needs.
* **(c), (d).** For fixed q the averages of the compact operator R+X_1+…+X_q tend to 0 (Wiener); no uniformity in q is used. c_j(f,g) → (U^{−1}f,g). Density and the bounds Λ+1, Λ give all f, g. In (d): 1−∏x_k ≤ Σ(1−x_k), 1−cos t ≤ t²/2, error 2ρ²ℓ_j²Λ + 2L_j²ℓ_j → 0.
* **Section 4.** (a+5)(b−5)−(b−5)(b+5) = (a−b)(b−5). Row sums −(a−5)+a−5 = 0, column sums −(b−5)+b−5 = 0. κ_* = −(BG+Δ)⊗1+B⊗G+1⊗Δ with two linearly independent triples. M_*(a,b)−M_*(b,a) = −(a−b)σ(a)σ(b), so e_*(−x)−e_*(x) = −i(S²)'(x), and −(i/ρ)(−i)S(ρ)² = −S(ρ)²/ρ;
  S(π/6)² = 3/4, S(π/3) = 0. ℓ_j = π/(6N_j) makes both ρ/ℓ_j = N_j and 2N_j integers.
* **Remark 4.2.** W = 2Q−I; QV_1−V_1Q = Q(V_1Q^{−1}−Q^{−1}V_1)Q = is Q(AV_1−V_1A)Q; (X^*U−UX^*) = U(XU−UX)^*U; the adjoint of the first limit in (1.3) is −(9/(2π))U. The first order term has norm 2|s|·9/(2π), the rest is O(s²).
* **Lemma 5.1.** κ = (a−b)(\bar v(a)v(b)+1/(n−1)); v(−cot φ) = e^{−2iφ}; removing the diagonal n/(n−1) of the kernel subtracts I/(n−1); eigenvalues 1−1/(n−1), 0, −1/(n−1). The residue of e^{−ixb}(b−i)^{−2} at i is −ixe^{x}. In (c) the case Nℓ ≤ Q uses F = 0 on [0,∞), the case Nℓ > Q uses the counting bound
  ν^{(n)}(I) ≤ |I|/π+1/n. The supremum is over all N and all ℓ ≤ ℓ^{(n)}, and ℓ_j ≤ ℓ^{(j+1)} because ℓ_j|a| ≤ L_jℓ_j ≤ 1/c.
* **Theorem 2.** |a_j^+(N)| ≤ mean of |F_{j+1}|² + 1/j → 0 uniformly in N, and j(N) → ∞. Past: h(1) = 0.3233…, h(2) = 0.3809….
* **Appendix.** (a) chord ≤ |I|/2; μ_1∧μ_2 is both singular and absolutely continuous. (c) weak compactness of balls (separable spaces), uniform in q; q = −1 and q = −N give the two averaged wave operators. (d) Φ_{zh}−Φ_{ξh} = Φ_{(z−ξ)h}; χ_2 is real, so Φ_{χ_1χ_2} = Φ(χ_1f,χ_2g).

## 5. Numerical checks (own programs in `code_audit1/`, output in `results.txt`; evidence only)

X and κ were computed from the definitions of Section 3 with 330 digits, with scales that satisfy (3.3).

| Check | Result |
|---|---|
| Four-point block, three scales (9.1·10^{−11}, 4.8·10^{−32}, 8.1·10^{−76}; 64 points) | ((A^−−A^+)z,1) = −1.4323944881, −1.4323944878, −1.4323944878 at N_1, N_2, N_3 (−9/(2π) = −1.4323944878); at 2N_j at most 1.1·10^{−10}; ‖X‖ = 5.1352314 = ‖M_*‖; rank of κ exactly 3 |
| Bounds in (3.9), (3.10), (3.11) | satisfied, far from equality |
| (3.7) for (z,1), both signs, 40 values of N from T_1 to 400/ℓ_2 | error at most 1.6·10^{−8}; for random functions of the first digit and 60 values of N ≥ T_2 at most 1.7·10^{−18} |
| (3.15) for single n of both signs | difference below 10^{−309} |
| Section 5, blocks with 2, 3, 4 points, 30 values of N | (3.7) holds with error 1.1·10^{−5}; rank of κ exactly 4 |
| Section 5, one scale, n = 4,…,512 | largest future average on a grid with Nℓ ≤ 3000: between 0.67/n and 0.90/n; past at Nℓ = 1, 2: 0.3224, 0.3796 for n = 512 (h: 0.3233, 0.3809) |
| Lemma 5.1(c), n = 4,…,512, three values of ℓ ≤ ℓ^{(n)} | largest mean on a grid with Nℓ ≤ 400: between 0.37/n and 1.01/n (the limit for N → ∞ is 1/n) |
| Remark 4.2 on two scales | limit of the means of A confirmed; the remainder is O(s²) |
| Fejér formula of Section 1.4; symmetry after Theorem 2 | confirmed on random matrices |

The remark in `STATUS.md` that a single block of Section 5 has a kernel of rank three is right: b·v(b) = b+i+i·v(b). So rank four comes only from the gluing. This is no answer to question (3).

## 6. Quotations and citations

| Source | Opened | Result |
|---|---|---|
| Bessonov, arXiv:1106.5203v1 | yes (source text) | Theorem 1 (pp. 2–3): singular U_1, U_2, bounded A, rank(AU_1−U_2A) ≤ 2, then W_+(α)−W_−(α) → 0 weakly for every s-regular method. Quoted correctly. Lemmas 4 and 5 are the formula used in Section 1.4; the numbers are right (one counter for all statements) |
| Bessonov–Kapustin, arXiv:1504.03820v1 | yes (source text, page numbers from the PDF) | Conjecture p. 2 verbatim; "the question is open for rank three and higher" p. 3; "if one of the weak averaged wave operators …" p. 2; reduction to L²(μ) pp. 2–3; Theorem, part 1) and the question on spans p. 4; rank two p. 5; Rajchman measures p. 4. All right |
| Kapustin 2010, Zap. Nauchn. Sem. POMI 376 | yes (page images) | Conjecture 1.2 (p. 51): one operator U, finite rank "or of trace class, etc.", Abel means; Theorems 5.1, 6.1, 7.1 (pp. 57, 60, 61). Used correctly |
| Kapustin 2012 | yes (Russian original) | Main Theorem, p. 25: rank(U_*−U) = 2, the Abel means of U^nU_*^{−n} have no weak limit. The paper uses the adjoint sequence and Cesàro means; both are equivalent |
| Kapustin 2005 | yes (translation) | Main theorem as described; assertion 4) gives F1 |
| Kapustin 2013 (not cited) | yes (translation) | Lemma 5.1, see F1 |
| Nazarov–Volberg 2002 | yes (authors' preprint, archived copy) | Section 7 "Concluding remarks", item 1, pp. 28–29. The quotation is verbatim; the next sentences say that the question "leads again to two-weight Hilbert transform". The journal version was not available (F6) |
| Hardy; Wiener; Lacey; Lacey–Sawyer–Shen–Uriarte-Tuero; Hytönen | bibliographic data only | data right; Chapter VII of Hardy is "Tauberian theorems for power series" |

**Novelty.** Web searches in English and Russian, arXiv listings and the lists of works that cite the papers of Kapustin and Bessonov: nothing on rank ≥ 3 after 2015. I also opened Kapustin, *Commutators on L²-spaces* (Publ. Inst. Math. (Beograd) 97 (2015)); it treats the half-sum of the two averages, not their difference. Theorems 1 and 2
and Corollary 3 are new as far as I can tell.

## 7. Writing

* Author line, PDF author field and the sentence of the Acknowledgments subsection are exactly as prescribed; no other mention of tools, names or addresses.
* All 11 entries are cited, no undefined references, no undefined symbols, no repeated words. Title and abstract are accurate.
* Optional, not in the diff: the paragraph "Thus the situation for singular operators …" in Section 1.3 repeats Section 1.2 and the two theorems. It can stay as a summary, or it can be deleted without other changes.
* After F1 the list has 12 entries, and the numbers of the last four change; `STATUS.md` should be adapted.

## 8. Files

`code_audit1/fixes.diff` (all replacements of Section 3); `exact_blocks.py`, `multiscale.py`, `all_times.py`, `general_vectors.py`, `one_sided.py`, `misc_checks.py`, `remark42.py`; `results.txt` (their output).
