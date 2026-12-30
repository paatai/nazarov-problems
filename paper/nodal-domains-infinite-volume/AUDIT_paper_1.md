Curated by Paata Ivanisvili

**VERDICT: ACCEPT WITH FIXES** (no fatal, no major issue; 6 minor, 3 cosmetic).
Paper: `paper/nodal-domains-infinite-volume/main.tex`, version 1.0, md5 04cfc7fefdf6b0af82b340e45736a625 (11 pages). Also read: `paper/nodal-domains-bounded`, version 1.1, md5 9a2af15d5f1b4d989304ac23441bd12c, and the sections of the new sheet (md5 82603058c8a035b62509b29a5fc701f5) that belong to this paper. Audit of Tuesday 29 December 2026, 21:38–21:56 PT. The report `n093_AUDIT_paper_2.md` was not opened.

## 1. All statements

| Statement | Verdict | What I did |
|---|---|---|
| Theorem 1.1 (any m ≥ 2) | VALID | derived again; all constants (Section 4(a)) |
| Theorem 1.2 (isotropic, k ≥ 0, k → 0) | VALID | derived again; order of the choices checked |
| Consequences after Theorem 1.2 (no universal rate; diagonal argument) | VALID | |
| Theorem 1.3 (after Duminil-Copin et al.) | VALID | their Theorem 1.1 read: ℓ_c(d) > 0 for the sets {f ≥ ℓ}, d ≥ 3 |
| **Proposition 1.4** (Alexander's Theorem 2.2 is false as printed) | **VALID** | compared with the journal text word for word; Section 3 |
| Lemma 2.1, Lemma 2.2, facts (i), (ii), Lemma 2.3 | VALID | (ii) is Nadler's Theorem 5.6 (statement confirmed from two papers that quote it) |
| Lemmas 3.1, 3.2, 3.3; (3.2)–(3.4) | VALID | 3.3 also by program |
| Lemma 4.1, Lemma 4.2, Remark 4.3 | VALID | two independent proofs of 4.2 |
| **Lemma 5.1** (two scales) | **VALID** (F1: name r in the statement) | Section 4(b); program |
| Lemmas 5.2, 5.3, 5.4 | VALID | 4τ/(1−8τ) = 1/10 at τ = 1/48 |
| (6.1), (6.2), Lemma 6.1, choice of the scales | VALID | Section 4(c) |
| Lemma 7.1, Remark 7.2 | VALID | |
| Section 8: with the reflections there is no gap | VALID | proof of Gandolfi–Keane–Russo followed step by step for open sets {ψ > a} |
| Section 8: consequences for Theorem 3.4 of Alexander | VALID, add F5 | |
| Section 1.4 (literature) | VALID WITH FIXES (F2, F6) | sources compared, Section 6 |
| Older paper, the five changes of version 1.1 | VALID | Section 5 |
| New sheet, Theorems C, D, E and the remark on Theorem 2.2 | VALID; same fixes F3, F4, F5 | agrees with the paper |

Formal points: author line, pdfauthor and the acknowledgment sentence are correct; no other names of products, no e-mail address; both papers compile without warnings and without undefined references.

## 2. Issues (line numbers of main.tex)

**F1 (minor), Lemma 5.1, l. 282, and Lemma 5.4, l. 326.** K and n_0 depend also on r: the small squares have side r, and a field with range r has every larger range too, so r is not determined by the law of N. (In Section 6 r = ℓ_{j−2}, so nothing changes there.) In both lemmas replace `which depend only on $a$ and on the law of $N$` by
```latex
which depend only on $a$, on $r$ and on the law of $N$
```

**F2 (minor, credit), Section 1.4, l. 110.** The sheet quotes a remark of Beliaev, the paper does not. After `for which $\vol(G_0)$ is infinite with positive probability.` add
```latex
Beliaev \cite[\S4.3]{Bel} writes, without details, that some symmetry is necessary for the expected similarity of planar nodal domains and critical percolation clusters: ``without it there are obvious counterexamples''.
```
and in the references
```latex
\bibitem[Bel23]{Bel} D.~Beliaev, \emph{Smooth Gaussian fields and percolation}, Probab.\ Surv.\ \textbf{20} (2023), 897--937.
```

**F3 (minor), Section 1.2, l. 100, and the same words on the sheet.** Alexander does not apply the theorem of Gandolfi, Keane and Russo; he says that its proof goes through. Replace the first sentence by
```latex
The proof in \cite{Al} refers to the proof of a theorem of Gandolfi, Keane and Russo \cite{GKR}, who assume in addition that the law is invariant under the reflections in the two axes.
```

**F4 (minor, but strongly recommended), Section 8, after l. 426.** A paper that contradicts a printed theorem should give the simplest example first; it can be checked in three lines, and property (2.1) holds for it by a lemma of the same article. Insert before the proof of Proposition 1.4:
```latex
\emph{The simplest example.} Let $g$ be a copy of the process of Lemma~\ref{lem:xi}, and let $\psi_0(t_1,t_2)=g(t_1-t_2)$. This is a stationary Gaussian field with real-analytic paths. Horizontal and vertical translations of $\psi_0$ are translations of $g$, and $g$ is mixing; so $\psi_0$ is ergodic in each coordinate. Its covariance $e^{-(t_1-t_2)^2}$ is positive, so $\psi_0$ has the FKG property by Pitt's theorem \cite{Pit}. By \cite[Lemma~3.3]{Al} a stationary $C^1$ Gaussian field without property (2.1) is almost surely constant; so $\psi_0$ has property (2.1). Almost surely $g$ takes every real value, and then every level set $\{\psi_0=a\}$ contains a straight line. This contradicts the printed statement. The field of Proposition~\ref{prop:alex} is less degenerate: it depends on both variables, and $(\psi,\nabla\psi)$ has a nondegenerate law at every point.

The theorem of \cite{GKR} needs the reflections for the same reason. Let $\eta(l)$, $l\in\Z$, be independent, equal to $1$ with probability $p\in(0,1)$ and to $0$ otherwise, and let $\omega(i,j)=\eta(i-j)$ for $(i,j)\in\Z^2$. The law of $\omega$ is invariant and ergodic under horizontal and under vertical translations, and it has the FKG property. If $\eta(l)=\eta(l+1)=1$, then the sites with $i-j\in\{l,l+1\}$ are occupied and form a connected set. So almost surely there are infinitely many infinite occupied clusters. In \cite[p.~1148]{GKR} it is asked whether one of the hypotheses can be omitted; the reflections are not discussed there.

```
**F5 (minor), Section 8, l. 444.** Say which results of the article depend on Theorem 2.2. After `But the proof in \cite{Al} is an application of Theorem~2.2 there.` add
```latex
This is the only place in \cite{Al} where Theorem~2.2 is used. The other results of that paper, in particular Lemma~2.6, Proposition~2.7 and Theorems~2.3 and~3.10, do not depend on it.
```

**F6 (minor), Section 1.4, l. 110.** After `So the condition $k(x)\to0$ cannot be weakened to a condition on all directions but one.` one step is missing (from an unbounded nodal domain to an unbounded level line), and the reader should be warned of a common quotation. Add
```latex
(By ergodicity, by the symmetry of the law under $F\mapsto-F$ and by Lemma~\ref{lem:top}, $\{F=0\}$ has almost surely an unbounded component.) In particular $k(x)\to0$ cannot be replaced by the ergodicity of $F$ under the translations of $\R^2$. The theorem is sometimes quoted in this form, for instance in \cite[\S1.2]{BMW} and \cite[\S1.1]{MV}; the results of these papers are not affected.
```

**Cosmetic.**
- C1, l. 307 (proof of Lemma 5.3): give the reason. Replace `The set $S$ meets the half-axis` by `If $0\notin S$, then a half-axis that starts at $0$ leaves the bounded component of $\R^2\setminus S$ that contains $0$. So $S$ meets the half-axis`.
- C2, end of Section 5.3: the condition diam S_0 < nr in Case 1 is superfluous. Shorter: "Case 1: S contains no bad large square" (then S_0 is covered by finitely many bad small squares, whatever its diameter), and "Case 2: S contains a bad large square Q'. Let S' be the union of S_0, of Q' and of finitely many squares of 𝒮 that connect S_0 with Q'; then diam S' ≥ nr."
- C3, l. 426: add the page, `Theorem~2.2 of \cite{Al} (p.~1656) reads`; Theorem 3.4 is on p. 1667.

## 3. Alexander's Theorem 2.2: what exactly is wrong

*Wording of the journal* (Ann. Probab. 24 (1996), pp. 1656, 1665–1667; read in full). "Suppose ψ is a stationary C¹ random field on ℝ², ergodic in each coordinate, with the FKG property and property (2.1). Then ψ has bounded level lines." The definitions (p. 1656): *ergodic in each coordinate* = "ergodic with respect to horizontal and vertical translation separately"; *FKG property* for all finite-dimensional laws; *(2.1)* "for each fixed a ∈ ℝ, with probability 1, there is no critical point at level a"; *bounded level lines* = almost surely, for every a, every component of {ψ = a} is bounded. The only standing assumption of Section 2 is that ψ is continuous and stationary. No reflection occurs. The paper quotes all this correctly.

*The statement is false.* ψ_0(t) = g(t_1−t_2) (F4) and the field ψ of Proposition 1.4 satisfy every hypothesis. I checked for ψ: covariance e^{−(t_1−t_2)²/2}(1+¼cos((t_1+t_2)/√2)) > 0; it tends to 0 when one variable is fixed; variances 5/4, 5/2, 1/4 of F_0, ∂_sF_0, ∂_yF_0, all covariances 0; the lines {s = s_±} exist almost surely for all levels at once.

*The wrong step* is one sentence of the proof (p. 1665): "the proof of the main theorem of [12] goes through essentially unchanged to show that, with probability 1, every square R ⊂ ℝ² is encircled by {ψ > a}". The theorem of [12] = Gandolfi–Keane–Russo has the hypothesis (A.1), invariance also under axis reflections. Its proof uses them several times: to compare the paths from the bottom of a strip to the right and to the left part of its top, and the paths that pass a box on the right and on the left (p. 1154); then the paths to the right and to the left part of the axis, and those above and below a point (p. 1156). For ψ_0 the first comparison fails already: an occupied path from the bottom of a wide strip can end only in the right part of the top.

*With the two reflections the theorem is correct.* I followed both parts of the proof for open sets {ψ > a}: the strip lemma needs P(ψ(0) < a) > 0 and FKG; the multiple ergodic lemma holds for real translations, because by FKG the correlations have a sign; the path arguments are topological. The rest of Alexander's proof (all levels at once, the level a_c) does not use reflections.

*Which later results are concerned?* Only Theorem 3.4 (k ≥ 0, k → 0) and the sentences of the abstract on the FKG property and on nonnegative covariances. Theorem 3.4 is not refuted, but its proof is complete only if the law is invariant under the reflections in two orthogonal axes. Theorems 2.3 and 3.10, Lemma 2.6, Proposition 2.7, Remark 2.10 and Conjecture 3.11 are independent of Theorem 2.2. I found no published correction (short search).

## 4. The points that decide the validity (own derivation)

**(a) Theorem 1.1.** E A(0) ≤ 2γ+2dγ = 2mγ, so P{A(0) > √γ} ≤ 2m√γ; the density of ξ_0(0) is below ½, so P{|ξ_0(0)| ≤ 2√γ} ≤ 2√γ; together ε. On the slab |F| ≥ √γ−|s|Q > 0. For (b): the three parts of F−β_jΦ are at most (1+1+2)β_j/16. Φ ≤ −1 on the whole boundary of the box, for |s| = 1 even Φ ≤ −1−d. The event (3.4) contains only processes in s, so p_j does not depend on any L_i; T_j is chosen with p_{j+1}, and L_j with T_j. Correct for d = 1 as well. The field is stationary and ergodic under ℝ^m, but for m = 2 not under the translations in y.

**(b) Lemma 5.1.**
1. *K does not depend on n.* π_1(K) concerns N on a square of side r, π_2(K) concerns aH on the unit square. K is fixed by π_1(K) ≤ π* and 9π_2(K) ≤ π*/2. Then (n+2)²8^M π_1^{M/9} ≤ (n+2)²2^{−n/4}, which is below π*/2 for n ≥ 1181. So n_0 is even an absolute number.
2. *D = 4.* A chain of M ≤ n squares that starts at a square meeting Q stays within the distance Mr ≤ nr of Q, and so do the neighbours of Q. For the index distance 4 the sets have distance ≥ 3nr−2nr = nr. N has range r ≤ nr, H(·/(nr)) has range nr, and both are independent of each other. All large squares have the same probability to be very bad, because the grid of small squares is invariant under translations by nr.
3. *Case 2.* For x ∈ Q∩S': a bad large square within the distance nr/4 of x has index distance ≤ 1 from Q (otherwise the distance would be ≥ nr). If there is none, a continuum in S' from x to the distance nr/4 is covered by bad small squares, and L touching squares reach at most the distance Lr, so L ≥ n/4. The chain starts at a square that contains x ∈ Q. The same S' then serves in Lemma 5.3 for the large squares.
4. *Lemma 5.3.* A covering chain from a square with first index i ≥ 0 to one with first index ≤ 0 has at least i+1 squares; the sum is 2(π+Σ8^iτ^{i+1}) ≤ 4τ/(1−8τ).
5. *The complement of 𝒜.* V_0 is open, so it contains the interior of every small square that it meets; hence infinite volume.

**(c) Section 6.** K_j, n_j, p_j depend on ℓ_0, …, ℓ_{j−2}. At step j the numbers with the index j+1 are known (they depend on ℓ_0, …, ℓ_{j−1}), so T_j, then R_j, then ℓ_j can be chosen. (6.2) is an event of N_j, which does not contain ℓ_j. Markov: E sup|S_j−S_j(0)| ≤ ΓR_j/ℓ_j ≤ 2p_j, so P{S_j ≥ K_j on B(0,R_j)} ≥ 4p_j−2p_j. The factor ½ from (6.2) gives p_j.

**(d) Lemma 2.3.** ∂V is connected by unicoherence of the sphere; its finite points are zeros of f; it is not {∞} alone because V ≠ ℝ²; boundary bumping gives the unbounded component.

## 5. `paper/nodal-domains-bounded`, version 1.1

The diff against the version in the repository (md5 c6df25ab…) consists of exactly the five announced changes. All are correct: Theorem 1.1 of the new paper is quoted correctly in 1.1-1; 1.1-2 agrees with Section 3 above; 1.1-3 is true, because Theorem 4 there assumes no symmetry; both new references are right. I read the proof of Theorem 4 (Section 7): it uses Severo's uniqueness theorem and a square-root trick with a continuity argument, not Theorems 2.2 or 3.4 of Alexander. Lemma 2.6, Proposition 2.7 and Remark 2.10 of Alexander, which the paper does use, come before Theorem 2.2 in the logic and need no FKG property. So the claim of REVISIONS.md, "no statement and no proof is changed", is correct, and Remark 4.3 of the new paper is a valid second proof.
Optional, in 1.1-2, so that the reader sees what happens for other fields: replace `So it is complete for fields whose law is invariant under the reflections in two orthogonal axes; see \cite[Section~8]{NDV}.` by
```latex
So it is complete for fields whose law is invariant under the reflections in two orthogonal axes. For other fields the theorem is not refuted, but the general result from which it is derived there is false without this invariance; see \cite[Section~8]{NDV}.
```

## 6. Sources

Opened and compared: Alexander 1996 and Gandolfi–Keane–Russo 1988 (journal text); Nazarov–Sodin (quotation, (ρ1)–(ρ4), Appendix B); Duminil-Copin et al. (Theorem 1.1, Conjecture 1.10, Theorem 1.11; the erratum repairs one auxiliary proposition, Theorem 1.1 stays); Beliaev–Muirhead–Wigman (§1.2, Theorem 1.5); Muirhead (additive fields, Theorem 1.5 with C² paths); Muirhead–Severo (Theorem 1.4); Muirhead–Vanneuville (Theorem 1.11); Köhler-Schindler–Tassion (Theorem 1; Comment 1 allows level lines of random fields); Carstens (Corollary 1); Beliaev's survey (§4.3). All are quoted correctly, except for F2 and F3. Not opened: Rivera 2021 (HAL page not accessible; its theorem is quoted as Theorem 1.11 in Duminil-Copin et al.), Nadler, Pitt, Azaïs–Wschebor, Beffara–Gayet, Rivera–Vanneuville.

## 7. Programs (`n093_paper_audit_1_code/percolation_check.py`, output beside it; no proof)

18,300 random configurations (n = 4, 5, 8, 12, 16): the deterministic claim in the proof of Lemma 5.1, "𝒜 occurs ⇒ 𝒜* for the bad small squares or 𝒜* for the very bad large squares", has no counterexample; both cases occur often. Lemma 5.3 with independent marks: simulated values 0.039, 0.116, 0.186 against the bounds 0.043, 0.158, 0.333. Lemma 3.3: |F−β_jΦ|/β_j ≤ 0.214 < ¼. The authors' `check_constants.py` runs and gives the values stated.

## 8. New sheet

Theorems C, D, E and the remark on Theorem 2.2 agree with the paper. F3 applies to the sentence "The proof applies the theorem of Gandolfi, Keane and Russo". Add to the remark: "The simplest counterexample is $\psi(t_1,t_2)=g(t_1-t_2)$ with one stationary Gaussian process $g$ with covariance $e^{-(s-t)^2}$; property (2.1) holds for it by \cite[Lemma~3.3]{Ale96}." The sentence "It has not been checked by a second reader" can now be replaced by "It was checked by a second reader against the text of the journal."

## 9. Optional improvements

1. After Lemma 5.1: the lemma holds with 1−η in place of 4/5 for every η > 0 (choose π* smaller).
2. After Theorem 1.2: as vol(G_0) ≤ π diam(G_0)², the diameter has the same slow tail, P{diam(G_0) > R} ≥ ω(πR²) for large R.
3. Section 7: give a reference for Fernique's theorem (C. R. Acad. Sci. Paris 270 (1970), 1698–1699).

## 10. Not checked

The proof of the theorem of Duminil-Copin et al., Severo's theorem, and the parts of the sheet and of the older paper that do not concern the infinite-volume paper. My search for older remarks on the missing hypothesis was short.
