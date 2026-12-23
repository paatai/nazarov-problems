# Revisions — paper/boundary-doubling-cones (problem N099)

## Revision 1 (2026-12-08)

- **Base:** revision 0 (commit 29dad358), 13 pp.
  - `main.tex` md5 306c8c68d86b2753c0f0ac86295a2d9d.
  - `main.pdf` md5 876896eea68214efafd912d762515f38.
- **Audits addressed:**
  - `AUDIT_paper_1.md` (md5 7227abea9efc117827030af164dc6bdf): PASS WITH FIXES, with required fixes R1–R3 and
    optional suggestions O1–O7.
  - `AUDIT_paper_2.md` (md5 5f46983e10eb8fd27ea7283310b495fe): PASS WITH FIXES, with required fix R1 and optional
    suggestions O1–O7.
  - Below, "A1-R2" means required fix R2 of audit 1, "A2-O3" means optional suggestion O3 of audit 2, and so on.
- **Result:** revision 1, still 13 pp.
  - `main.tex` md5 9800061bec7e0d5c7fbe40650ff6d6fa.
  - `main.pdf` md5 c0be8608f4726804882aa667bca79605.
- **Scope of the changes.**
  - No statement of a theorem, proposition, lemma, corollary or problem was changed.
  - `code/` is unchanged.
  - The author line and the acknowledgment line are unchanged.
- **Line numbers.**
  - Every edit stays within one source line, so lines 1–569 keep their numbers.
  - The new bibliography entry adds three lines (new l. 570–572); old line n ≥ 570 is new line n + 3.
- **All required fixes are applied:** A1-R1, A1-R2 = A2-R1, and A1-R3 together with its consistency edits.
- **Optional suggestions adopted:** A1-O3–O7 and A2-O1–O7. A2-O6 is adopted only in part.
- **Not adopted:** A1-O1 (superseded by A2-O3) and A1-O2 (only its l. 144 wording is used); see the end of this file.

### Deviations from the auditors' exact texts
1. **A1-R1.** Remark 4.9 was turned into a complete argument, as the task allows, instead of being labelled a sketch.
   - It uses the text of A2-O3, which supplies the same missing step as A1-O1.
   - I added one clause, "since $\tau'$ may be any number in $(\tau^*(t),1)$", which makes the passage from τ′ to τ*(t)
     explicit.
2. **A1-R2 = A2-R1.** The two auditors' paragraphs are merged into one, so the result differs from each of them. The
   provenance of each phrase is listed in item 2 below.
3. **A2-O2.** The parenthetical reads "(only under those for which $\beta\log s$ is a period of $\psi$)". The auditor's
   "(only under those with $\beta\log s\in2\pi\Z$)" is false when ψ has a period 2π/n with n ≥ 2, for example
   ψ = cos 3θ (see item 9).
4. **A1-O3 = A2-O1.** I used A1-O3's text, which is also the alternative offered in A2-O1. I did not use A2-O1's
   unified d ≥ 2 sentence.
5. **A1-O5 = A2-O5.** The volume number is printed as `\textbf{299}`, the format of the [AIM] entry
   ("Princeton Math. Ser. \textbf{48}").
6. **A2-O6.** Only the Kenig–Zhao survey is cited, with the printed label [KZ2]. The existing Kenig–Zhao entry
   (Trans. Amer. Math. Soc. 2025) is relabelled [KZ1], keeping its citation key, so the in-text citations print
   "[KZ1, §3]" and "[KZ1, Theorem 1.6]". Li's extended abstract is not cited (see "Not adopted").

All other adopted texts are verbatim: A1-R3 (a) and (b), A2-O4 (which contains A1-O4), and the clause requested by
A1-O7.

---

### 1. A1-R1 (with A2-O3): Remark 4.9 — l. 358 → l. 358

**Resolution.** A2-O3 supplies the missing tangent-plane step, which I verified (see the notes below). The remark is
now a complete argument, so the sketch label of A1-R1 is not needed; A1-O1 says the label can be dropped once the
missing step is supplied. The rest of l. 358 is unchanged.

Old:
```latex
then the tangent planes at $x_0$ and $x_1$ lie in the double cone of aperture $\arctan\tau'$ around $e^\perp$; since $\nu$ and $e$ both point into $\Omega$, $|\nu(x_i)-e|\le\tau'$, and therefore $|\nu(x_0)-\nu(x_1)|\le2\tau^*(t)$.
```
New:
```latex
then the tangent planes at $x_0$ and $x_1$ lie in the double cone of aperture $\arctan\tau'$ around $e^\perp$ (every secant of the graph lies in this closed double cone, and at a point of differentiability the tangent plane consists of limits of secant directions); since $\nu$ and $e$ both point into $\Omega$, $|\nu(x_i)-e|\le\tau'$, and therefore, since $\tau'$ may be any number in $(\tau^*(t),1)$, $|\nu(x_0)-\nu(x_1)|\le2\tau^*(t)$.
```

**Verification.**
- **Secants.** Suppose Ω ∩ B(x₀,17t) = Θ({y ∈ B(0,17t) : y_d > φ(y′)}), where Θ is an isometry, φ is τ′-Lipschitz, and
  e is the image of e_d under the linear part of Θ. Then any two points P, Q of ∂Ω ∩ B(x₀,17t) satisfy
  |(P−Q)·e| ≤ τ′|(P−Q) − ((P−Q)·e)e|. So every secant lies in the closed double cone Γ of aperture arctan τ′ around
  e^⊥.
- **Tangent planes.** Let x_i = (z′, f(z′)) with f differentiable at z′. Then
  (w′, ∇f(z′)·w′) = lim_{s↓0} s⁻¹[(z′+sw′, f(z′+sw′)) − x_i]. Since x_i ∈ B(x₀,17t), for small s the point
  (z′+sw′, f(z′+sw′)) lies on ∂Ω ∩ B(x₀,17t). Γ is closed and invariant under scaling, so the tangent plane lies in Γ.
- **The angle.** Let θ be the angle between ν and e. The vector v = e − (e·ν)ν lies in ν^⊥, with v·e = sin²θ and
  |v − (v·e)e| = |sin θ cos θ|. Hence |tan θ| ≤ τ′.
  - "Both point into Ω" fixes the sign: x_i + v ∉ Ω whenever v·e < −τ′|v − (v·e)e|.
  - Then |ν − e| = 2 sin(θ/2) ≤ τ′.
- **The added clause.** For x₀ ∈ ∂Ω ∩ ¼B and t ≤ ρ₀, τ_Ω(x₀,t) ≤ τ*(t) < 1/64. By the definition of τ_Ω, the set
  ∂Ω ∩ B(x₀,17t) is in Lip(τ′) for every τ′ ∈ (τ*(t),1).
- **Other steps.** Both audits checked the remaining steps (the cap estimate 2(1+L²), |x₀−x₁| ≤ 16t < 17t, and the
  C^{1,Dini} conclusion), and I re-checked them.
- **Use.** The remark is still used only in credit statements, never in a proof.

### 2. A1-R2 = A2-R1: proof of Theorem C, "Quasiconformality" — l. 462 → l. 462

Old:
```latex
\emph{Quasiconformality.} The function $\tilde F$ is absolutely continuous on almost every horizontal line (these lie in one half-plane) and on every vertical segment (it is absolutely continuous on each side of $\R$ and continuous across). For a square $Q$, $\int_{Q\setminus\R}|D\tilde F|^2\le K_L\int_{Q\setminus\R}J_{\tilde F}=K_L|\tilde F(Q\setminus\R)|<\infty$, by conformality on $\Hp$ and since $\mathcal R$ preserves area. Hence $\tilde F\in W^{1,2}_{\rm loc}(\C)$
```
New:
```latex
\emph{Quasiconformality.} For a square $Q$, $\int_{Q\setminus\R}|D\tilde F|^2\le K_L\int_{Q\setminus\R}J_{\tilde F}=K_L|\tilde F(Q\setminus\R)|<\infty$, by conformality on $\Hp$ and since $\mathcal R$ preserves area. The function $\tilde F$ is continuous on $\C$ and locally Lipschitz on $\C\setminus\R$; in particular, it is absolutely continuous on compact segments of every horizontal line other than $\R$. By the bound above and Fubini's theorem, $\partial_2\tilde F$ is integrable on almost every vertical segment in $Q$; on such a segment $\tilde F$ is therefore absolutely continuous on the closed parts above and below $\R$, since it is continuous up to $\R$, and so on the whole segment. Hence $\tilde F\in W^{1,2}_{\rm loc}(\C)$
```
The sentence then continues unchanged: "is $K_L$-quasiconformal, and therefore …".

**Provenance of the merged text.**
- **From audit 1:**
  - The order, with the area estimate first, so that the vertical step can refer back to it.
  - "absolutely continuous on compact segments of every horizontal line other than $\R$".
  - "By the bound above and Fubini's theorem".
  - "since it is continuous up to $\R$".
- **From audit 2:**
  - "continuous on $\C$ and locally Lipschitz on $\C\setminus\R$".
  - "$\partial_2\tilde F$ is integrable on almost every vertical segment". I used audit 2's ∂₂ rather than audit 1's
    ∂_y, because y denotes points of the target plane in §7.
  - "therefore absolutely continuous on the closed parts above and below $\R$".
- **My connecting words:** "in particular," and "and so on the whole segment", the latter to avoid "hence … Hence".

**Check.**
- On Q \ ℝ, |∂₂F̃| ≤ |DF̃| ∈ L², so ∂₂F̃ ∈ L¹(Q). By Tonelli's theorem, it is integrable on almost every vertical
  segment. For almost every such segment, the a.e. derivative along the segment is ∂₂F̃.
- A function that is locally absolutely continuous on [−b,0), has an integrable derivative there, and is continuous at
  0 is absolutely continuous on [−b,0]; the same holds on [0,b].
- The area estimate uses only a.e. differentiability on Q \ ℝ and the area formula, so the argument is not circular.

### 3. A1-R3: §9, Problem 2, and consistency

**(a) l. 514 → l. 514** (verbatim auditor text). Old:
```latex
The following statement, whose two extreme cases are known, isolates what our methods lack.
```
New:
```latex
The following statement has two special cases treated above.
```

**(b) l. 520 → l. 520, last two sentences** (verbatim auditor text). Old:
```latex
Heuristically, neither proof extends: the proof of Proposition~\ref{prop:onescale} uses star-shapedness with respect to a point slightly inside the domain, which fails near the vertex of a nonconvex cone, and the proof of Proposition~\ref{prop:vertex} uses exact separation of variables. This is a heuristic, not a proof that the problem is hard.
```
New:
```latex
The proof of Proposition~\ref{prop:onescale} may extend. If $\Theta(T)=\{y_d>F(y')\}$, then $\{y\in B(a\rho e_d,\sigma):y_d>F(y')\}$ is star-shaped with respect to $a\rho e_d$ as soon as $F(y')-y'\cdot\nabla F(y')<a\rho$ for almost every $y'$ with $|y'|<\sigma$; and since $y'\cdot\nabla g(y')=g(y')$ almost everywhere, $|F(y')-y'\cdot\nabla F(y')|\le C_L\beta|y'|$ almost everywhere when $\beta\sqrt{1+L^2}\le1/2$, where $L$ bounds the Lipschitz constants of the cones in $\mathcal T$ and $C_L$ depends only on $L$. We have not written out the details.
```

I re-derived both claims of the new text.
- **Star-shapedness.** Along almost every ray, which suffices by Fubini's theorem in polar coordinates,
  χ(t) = (F(ty′) − aρ)/t is nondecreasing on (0,1]. This gives F(ty′) ≤ tF(y′) + (1−t)aρ, which extends to all y′ by
  continuity.
- **The bound.** Euler's identity gives F − Y′·∇F = b − y′·∇b − e·∇B with |e| ≤ 4β√(1+L²)|y′| and |y′| ≤ 2|Y′|. Hence
  C_L = 2√(1+L²)(4L+4) works; audit 1 gives the slightly larger 2√(1+L²)(4L+6). The text says only that C_L depends on
  L alone.
- **Not done.** The extension of Proposition 4.3 to Problem 2 itself is not written out; it is being done separately.

**(c) Consistency, l. 144 → l. 144** (wording of A1-O2). Old:
```latex
Section~\ref{sec:open} states a missing lemma and the constraints that our results impose on a counterexample.
```
New:
```latex
Section~\ref{sec:open} states open problems and the constraints that our results impose on a counterexample.
```

**Other places checked and left unchanged.**
- Abstract, last sentence (l. 46): "We state a conical almost monotonicity problem that would extend these results." It
  neither calls Problem 2 a missing lemma nor says the methods cannot reach it.
- l. 132: "which we cannot control (Problem~\ref{prob:ML2})" concerns Problem 3. A1-O2 notes that Problem 3 is not
  affected.
- l. 147: "Section~\ref{sec:open} discusses the open problem" refers to (Q), as does the title of §9.
- In `STATUS.md`, the label entry for the removed heuristic, flagged item 3 and the Problems row of the results table
  are updated.

### 4. A1-O3 = A2-O1: proof of Corollary B, circular cones for d = 2 — l. 408 → l. 408

Old:
```latex
for $d=2$, (a) applies with $\omega_0=0$ on $[0,2)$.
```
New:
```latex
for $d=2$, (a) applies with $\omega_0=0$ on $[0,2)$ and $\omega_0(2)=2|a|$.
```
Check: for d = 2, S⁰ = {±1} and |∇g(1) − ∇g(−1)| = 2|a|. The function ω₀ is nondecreasing, and
∫₀² ω₀(u) du/u = 0.

### 5. A1-O4 = A2-O4: proof of Lemma 2.6 — l. 215 → l. 215

I used A2-O4's text, which spells out A1-O4's "by the subharmonicity in Lemma 2.4". Old:
```latex
and by Lemma~\ref{lem:subh} (with $U=B(0,32)$), $|g|\le c_A:=(e^{5A}/|B(0,8)|)^{1/2}$ on $T\cap B(0,24)$.
```
New:
```latex
and by the sub-mean-value inequality for the subharmonic function of Lemma~\ref{lem:subh} (with $U=B(0,32)$) on the balls $B(z,8)$, $|z|<24$, $|g|\le c_A:=(e^{5A}/|B(0,8)|)^{1/2}$ on $T\cap B(0,24)$.
```
Check: B(z,8) ⊂ B(0,32) for |z| < 24, so g(z)² ≤ H_g(0,32)/|B(0,8)| ≤ e^{5A}/|B(0,8)|.

### 6. A1-O5 = A2-O5: bibliography [Po] — l. 574 → l. 577

Old:
```latex
Ch.~Pommerenke, \emph{Boundary Behaviour of Conformal Maps}, Grundlehren der mathematischen Wissenschaften, Springer, Berlin, 1992,
```
New:
```latex
Ch.~Pommerenke, \emph{Boundary Behaviour of Conformal Maps}, Grundlehren der mathematischen Wissenschaften \textbf{299}, Springer, Berlin, 1992,
```
The rest of the entry, including the DOI, is unchanged. The volume number was confirmed in zbMATH Open
(Zbl 0762.30001: "Grundlehren der Mathematischen Wissenschaften. 299", 1992). The Crossref record of the DOI gives no
volume.

### 7. A1-O6: [GT, Theorem 2.14 and (2.34)] — re-checked, text unchanged (l. 284)

I re-checked the citation in a scan of the book, kept in /tmp only.
- Theorem 2.14 (p. 26) is the solvability of the classical Dirichlet problem for continuous data when all boundary
  points are regular.
- The display numbered (2.34) (p. 27, the end of §2.8, just before the heading of §2.9 "Capacity") is the barrier
  w(x) = R^{2−n} − |x−y|^{2−n} (n ≥ 3), log(|x−y|/R) (n = 2), under the exterior sphere condition.

The citation "[GT, Theorem 2.14 and (2.34)]" is therefore correct and is kept. This agrees with audit 2, §B, and
`STATUS.md`, item 5.

### 8. A1-O7: "Constraints on a counterexample" — l. 536 → l. 536

Old:
```latex
and $N_h(x_0,\cdot)$ is nondecreasing on $(0,3\rho/8)$ by \cite[Lemma~2.3]{CZ}.
```
New:
```latex
and $N_h(x_0,\cdot)$ is nondecreasing on $(0,3\rho/8)$ by \cite[Lemma~2.3]{CZ}, applied to the convex, hence Lipschitz, domain $\Omega\cap B(p,\rho)$.
```
I checked this against the statement of [CZ, Lemma 2.3] in the arXiv v1 source, kept in /tmp only.
- The lemma reads: Ω a Lipschitz domain, x ∈ Ω̄, Ω ∩ B(x,2R) star-shaped with respect to x, u ∈ C(Ω̄) harmonic in
  Ω ∩ B(x,2R) with u = 0 on ∂Ω ∩ B(x,2R); then N_u(x,s) ≤ N_u(x,r) for 0 < s < r < R.
- Apply it with the domain Ω ∩ B(p,ρ), with x = x₀ and 2R = 3ρ/4. Then B(x₀,3ρ/4) ⊂ B(p,ρ), and
  Ω ∩ B(x₀,3ρ/4) is convex, hence star-shaped with respect to x₀.

### 9. A2-O2: text after Proposition D — l. 132 → l. 132 (corrected)

Old:
```latex
For $\beta\ne0$ and nonconstant $\psi$ it is not invariant under the dilations $y\mapsto sy$, and Proposition~\ref{prop:vertex} is not available at its vertex.
```
New:
```latex
For $\beta\ne0$ and nonconstant $\psi$ it is not invariant under all dilations $y\mapsto sy$ (only under those for which $\beta\log s$ is a period of $\psi$), and Proposition~\ref{prop:vertex} is not available at its vertex.
```
**Why the auditor's parenthetical was changed.**
- sT = {y₃ > s g(y′/s)} and s g(y′/s) = |y′| ψ(θ − β log|y′| + β log s). Hence sT = T exactly when β log s is a period
  of ψ.
- For ψ = cos 3θ, the dilation with β log s = 2π/3 leaves T invariant, so "(only under those with β log s ∈ 2πℤ)"
  would be false.
- The periods of a nonconstant continuous 2π-periodic ψ form a discrete group, so T is still not invariant under all
  dilations, as the sentence says.

### 10. A2-O3: Remark 4.9

Adopted verbatim inside item 1, where it resolves A1-R1.

### 11. A2-O6 (in part): Kenig–Zhao survey — l. 139 → l. 139; bibliography l. 567 → l. 567, new l. 570–572

**l. 139**, end of the paragraph "Earlier work". Old:
```latex
these come from the compactness step.
```
New:
```latex
these come from the compactness step. For a recent survey of interior and boundary unique continuation see \cite{KZ2}.
```
I placed the sentence at the end of the paragraph rather than right after the sentence on [FF], so that "These
results concern a single point" still refers to [KL] and [FF].

**l. 567**, relabelling. Old:
```latex
\bibitem[KZ]{KZ}
```
New:
```latex
\bibitem[KZ1]{KZ}
```

**New l. 570–572**, inserted after old l. 569:
```latex
\bibitem[KZ2]{KZ2}
C.~Kenig and Z.~Zhao, \emph{Interior and boundary unique continuation}, La Matematica \textbf{5} (2026), no.~2, Paper No.~34, \href{https://doi.org/10.1007/s44007-026-00218-9}{doi:10.1007/s44007-026-00218-9}.

```
I checked the Crossref record of doi:10.1007/s44007-026-00218-9.
- It gives the title, the authors C. E. Kenig and Z. Zhao, La Matematica 5 (2026), issue 2, article number 34, and
  online publication on 2026-04-30.
- Its abstract begins "In this expository article we describe classical interior unique continuation results, and
  boundary unique continuation results, for elliptic equations."

### 12. A2-O7: `STATUS.md`, structure list

"§6 (pp. 9–10)" now reads "§6 (pp. 9–11)". In revision 1, §6 again ends a few lines into p. 11. All page ranges were
re-derived from the new PDF and are otherwise unchanged.

---

### Suggestions not adopted
- **A1-O1** (blow-up and Arzelà–Ascoli argument for Remark 4.9): superseded by A2-O3, which supplies the same missing
  step with a shorter secant argument (item 1).
- **A1-O2** (write out the extension of Proposition 4.3 to Problem 2, or delete Problem 2): the extension is being
  written separately, and Problem 2 stays as stated. Only the suggested l. 144 wording "states open problems" is
  adopted (item 3(c)).
- **A2-O6, first half** (cite Z. Li, arXiv:2305.00612, "as another single-point result"): not another result.
  - It is a 7-page extended abstract (Extended Abstracts 2021/2022, Trends in Mathematics, 2024, pp. 125–131,
    doi:10.1007/978-3-031-48579-4_13).
  - Its Dirichlet boundary results are those of [KL], which the paper already cites; I checked this in its arXiv v1
    source.

### Build and checks (revision 1)
- **Build.** I built `main.tex` in a fresh directory under /tmp with four passes of
  `nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` (wrapped in `timeout 600`). Each pass had
  exit status 0.
  - The final log has no warnings; the only match for "warning" is the description line of the `infwarerr` package.
  - There are no undefined references or citations and no over- or underfull boxes. `rerunfilecheck` reports
    `main.out` unchanged.
  - Only `main.pdf` was copied back.
- **Reproducibility.** A second four-pass build in another /tmp directory gives a PDF of the same size (443922 bytes).
  It is byte-identical after masking /CreationDate, /ModDate and /ID.
- **PDF.** 13 pages, letter size.
  - `pdfinfo`: Title is the paper title, Author is "Curated by Paata Ivanisvili", and Subject, Keywords, Creator and
    Producer are empty.
  - The author line (l. 41) and `pdfauthor` (l. 5) are unchanged.
  - The acknowledgment line (l. 539) is unchanged and remains the only mention of software tools.
  - The section-to-page map is unchanged.
- **`code/`.** `constants_check.py` (md5 35e6280ae780de647a356df71af5eafc) was rerun on a copy in /tmp (Python 3.12,
  one thread, `nice -n 10`). The output is byte-identical to `code/constants_check_output.txt`
  (md5 7f9aff7989f2554a7d965c3684b2569b).
- **Sources.** All third-party sources consulted for this revision were kept in /tmp only: the [CZ] source, the
  [GT] scan, the arXiv source of Li's extended abstract, and the Crossref, arXiv and zbMATH records.

---

## Version 2, revision 1

- **Date:** 2026-12-09.
- **Base:** version 2 (commit b7df0563), 22 pp.
  - `main.tex` md5 44561ad7b87ee5e028187219172e07c3.
  - `main.pdf` md5 566d5337b04a5246301d9a16e2586f61.
- **Audits addressed:**
  - `AUDIT_paper_1_v2.md` (md5 58d4f13cc2314db4f06b1be1f671581a): PASS WITH FIXES, with required fix R1 and optional
    suggestions O1–O5.
  - `AUDIT_paper_2_v2.md` (md5 7dc63568c0a2014c85d5dac1d28acb67): PASS WITH FIXES, with required fixes R1, R2 and
    optional suggestions O1–O9.
  - In this section, "A1-R1" means required fix R1 of `AUDIT_paper_1_v2.md`, "A2-O4" means optional suggestion O4 of
    `AUDIT_paper_2_v2.md`, and so on. (In the section "Revision 1" above, the same labels refer to the version-1 audits.)
- **Result:** version 2, revision 1, still 22 pp.
  - `main.tex` md5 e1ffcea020c515360c462c42a796fa00.
  - `main.pdf` md5 c3157a38172092712c46212567e50904.
- **Scope of the changes.**
  - No statement of a theorem, proposition, lemma, corollary or problem was changed. The heading of Problem 2 is
    unchanged.
  - No number changed: the 79 `\newlabel` numbers in `main.aux` are those of version 2. The only page change is the
    label of Remark G.5 (p. 20 → p. 21).
  - `code/` is unchanged; both scripts were rerun.
  - The author line (l. 47), `pdfauthor` (l. 5) and the acknowledgment line (l. 864) are unchanged.
- **Line numbers.** Every edit stays within one source line, and no line was added or removed, so old line n is new
  line n for every n. A2-O7 cites l. 125; the sentence is on l. 126. A2-O6 and A2-O9 cite no line; their paragraphs
  are on l. 744 and l. 753.
- **Required fixes, all applied with the auditors' exact texts:** A1-R1 (l. 197), A2-R1 (l. 52 and l. 74), A2-R2
  (l. 818).
- **Optional suggestions adopted:** A1-O1 = A2-O3 (l. 217), A1-O2 (l. 636), A1-O3 in part = A2-O5 in part (l. 52),
  A2-O4 (l. 831), A2-O6 (l. 744), A2-O7 (l. 126), A2-O8 (`STATUS.md`) and A2-O9 (l. 753).
- **Not adopted:** the rest of A1-O3 and of A2-O5; A1-O4, A1-O5, A2-O1 and A2-O2. See "Suggestions not adopted" at
  the end of this section.

### Deviations from the auditors' exact texts
1. **Required fixes: none.** A1-R1, A2-R1 and A2-R2 use the auditors' new texts verbatim; the line breaks of the
   audit files became single spaces.
2. **A1-O1 = A2-O3.** I used A1-O1's wording. A2-O3's wording ends with "… only through the inequality
   [ZZ, (3.16)] at nearby boundary points", which would separate the inequality from the relative clause that follows
   it ("which in our notation is an upper bound for the one-sided Euler defect").
3. **A1-O3 = A2-O5** are adopted only in part: the sentence on the proof of Theorem A is deleted (A1-O3's first
   deletion, A2-O5's first example). For the rest, see "Suggestions not adopted".
4. **A2-O4** is applied at l. 831 only, with the auditor's wording. The audit also names the heading of Problem 2 but
   gives no text for it. The heading ("answered by Theorem F") is unchanged: it belongs to the problem environment,
   and it now directly follows the qualifying sentence.
5. **A2-O6 and A2-O9** give no exact text; the wording is mine.

All other adopted texts are verbatim: A1-O2 and A2-O7.

### 1. A1-R1: the paragraph after Corollary F.1 — l. 197 → l. 197

Old:
```latex
The cones $T_j$ may vary with $j$, and the maps $\Theta_j$ need not converge to a linear map, so $\Omega$ need not have a tangent cone at $p$.
```
New:
```latex
The cones $T_j$ and the maps $\Theta_j$ may vary with $j$.
```
The second sentence of l. 197, "The last theorem gives uniformity over $p$ for stratified domains
(Definition~\ref{def:DC}).", is unchanged.

**Check.** The new sentence makes no claim about tangent cones, and no proof refers to the removed clause. The
auditor's reason also shows that the clause about linear maps was false: each representation holds on the whole ball
B(p, 17·2^{−j}), so, with p = 0, |Θ_j(y) − y| ≤ β_j|y| and Θ_j → id locally uniformly when β_j → 0.

### 2. A2-R1: the abstract and §1.1 present Theorem G as a consequence of Theorem F

**(a) Abstract, l. 52 → l. 52.** Old:
```latex
As a consequence, the doubling index is bounded for stratified domains that are Dini-close in this sense, at every point of every stratum, to domains that are star-shaped with respect to nearby interior points;
```
New:
```latex
Iterating the one-sided Euler defect criterion behind this inequality, we show that the doubling index is bounded for stratified domains that are Dini-close in this sense, at every point of every stratum, to domains that are star-shaped with respect to nearby interior points;
```

**(b) §1.1, last paragraph, l. 74 → l. 74.** Old:
```latex
We then prove a conical almost monotonicity inequality for bi-Lipschitz perturbations of cones (Theorem~\ref{thm:F}) and use it to treat stratified domains that are Dini-close, at every point of every stratum, to domains that are star-shaped with respect to nearby interior points (Theorem~\ref{thm:G}).
```
New:
```latex
We then prove a conical almost monotonicity inequality for bi-Lipschitz perturbations of cones (Theorem~\ref{thm:F}), and, by iterating the one-sided Euler defect criterion on which it rests (Theorem~\ref{thm:E}), we treat stratified domains that are Dini-close, at every point of every stratum, to domains that are star-shaped with respect to nearby interior points (Theorem~\ref{thm:G}).
```

**Check.**
- The proof of Theorem G (§9.6) uses Corollary 9.5, which iterates Theorem E, together with Lemma 9.9 and Lemmas
  2.1–2.3. Remark G.1 and Corollaries G.2–G.4 use Lemmas 9.1, 9.11 and 9.12. None of them uses Theorem F or Lemmas
  9.6–9.7; only Remark G.5 [sketch] mentions those lemmas.
- In the abstract the new sentence follows "The key estimate is a bound, uniform up to the vertex, for the one-sided
  Euler defect $F-y'\cdot\nabla F$ of the perturbed cone.". That sentence introduces the defect to which "the
  one-sided Euler defect criterion" and "in this sense" refer.
- Other places checked and left unchanged:
  - l. 176: "… which is what the next two theorems need";
  - l. 213 in §1.4: "Theorem G follows the scheme of Theorem A, … the iteration of Theorem E …";
  - l. 197 and l. 837: "uniformity over/in p for stratified domains", which refer to Definition 1.4.

### 3. A1-O3 (in part) = A2-O5 (in part): shorter abstract — l. 52 → l. 52

The sentence on the proof of Theorem A is deleted (A1-O3's first deletion; A2-O5's "condensing the sentence on the
proof of Theorem A"). Old:
```latex
Examples are the circular cones of every aperture, their complements, and their products with Euclidean spaces. The proof combines the monotonicity of the doubling index at the vertex of an exact cone, the almost monotonicity lemma of Logunov, Malinnikova, Nadirashvili and Nazarov at a single scale with an explicit constant, and a compactness argument at the intermediate scales. We then prove
```
New:
```latex
Examples are the circular cones of every aperture, their complements, and their products with Euclidean spaces. We then prove
```

**Result.**
- With items 2(a) and 3, the abstract has 344 words, against 377 in version 2 and about 260 in version 1. Words are
  counted as whitespace-separated tokens of the source between `\begin{abstract}` and `\end{abstract}`.
- All main results are still named:
  - Theorem A with Corollary B: cones Dini-flat off the spine; circular cones, their complements and their products;
  - Theorem F;
  - Theorem G with Corollaries G.2–G.4;
  - in the last sentence, Theorem C, Theorem 6.3, Corollary 4.8 and Proposition D.
- The method of Theorem A is still described in §1.4.

### 4. A1-O1 = A2-O3: credit to [ZZ] in §1.4 — l. 217 → l. 217

Old:
```latex
their proofs use the quasiconvexity of the domain at the base point only through the inequality \cite[(3.16)]{ZZ}
```
New:
```latex
their proofs use the quasiconvexity of the domain, centred at the boundary points near the base point, only through the inequality \cite[(3.16)]{ZZ}
```
**Check.** Both audits read [ZZ, proof of Lemma 3.3] the same way: (3.16), (x₀ − 0)·n ≥ −tω(t), comes from the
quasiconvexity centred at boundary points x₀ near the base point 0. Remark 9.2 describes (3.16) in the same terms. The
credit itself is unchanged.

### 5. A1-O2: proof of Theorem E, smoothing step — l. 636 → l. 636

Old:
```latex
For $|w'-z'|<\delta$ we have $|F_n(w')-z_d|<\Lambda\delta$,
```
New:
```latex
For $|w'-z'|<\delta$ we have $|F_n(w')-z_d|\le\Lambda\delta$,
```
**Check.** z ∈ Γ_n, so z_d = F_n(z′) and |F_n(w′) − z_d| ≤ Λ|w′ − z′|. The strict inequality fails for
Λ = Lip F = 0. The argument needs only a bound below the half-height 2(Λ+1)δ of the cylinder V.

### 6. A2-O4: §10, the sentence before Problem 2 — l. 831 → l. 831

Old:
```latex
The following problem is answered by Theorem~\ref{thm:F}; we state it in its original form.
```
New:
```latex
The following problem is answered by Theorem~\ref{thm:F} for families whose Lipschitz constants are bounded by a common $L$, as in its example; we state it in its original form.
```
**Check.**
- The auditor's family {g_n} ∪ {0}, with g_n(y′) = n⁻¹|y′| sin(n²θ) in d = 3, is compact for locally uniform
  convergence. But Lip g_n = n, since |∇g_n|² = n⁻² sin²(n²θ) + n² cos²(n²θ).
- §1.3 (l. 183) and the paragraph after Problem 2 (l. 837) already carry this qualification.

### 7. A2-O6: proof of Theorem G, Case 2 — l. 744 → l. 744

Old:
```latex
for $c_2s/2\le t\le2s$, because $|q-q_1|=4\lambda$. By \eqref{eq:smallscales},
```
New:
```latex
for $c_2s/2\le t\le2s$, because $|q-q_1|=4\lambda$; in particular $N_h(q,r)\le\Psi_j$ for $c_2s<r\le2s$. By \eqref{eq:smallscales},
```
**Check.**
- (c₂s, 2s] ⊂ [c₂s/2, 2s], the range of Lemma 9.9 with c = 2c₂ and λ = s/4.
- Together with (9.10) for r ≤ c₂s and Lemma 2.3 for 2s < r ≤ r_j, this covers every r ≤ r_j.
- The final bound M_j ≤ max{M_{j+1}, Λ_ηA_j, Λ_ηΨ_j, 3M_{j+1}} contains Ψ_j, because Λ_η ≥ 1.

### 8. A2-O7: η_D ≥ 0 — l. 126 → l. 126

Old:
```latex
for every $\delta>0$, so $\eta_D(p,t)\ge0$.
```
New:
```latex
for every $\delta>0$, and letting $\delta\to0$ gives $\eta_D(p,t)\ge0$.
```
**Check.** Take admissible coordinates and δ ≤ 4t. Then ess sup_{|w′|<4t} E_F ≥ ess sup_{|w′|<δ} E_F ≥ −2δ Lip F.
Letting δ → 0 gives ess sup_{|w′|<4t} E_F ≥ 0, so the infimum η_D(p,t) is ≥ 0.

### 9. A2-O9: numbering in §9.7 — l. 753 → l. 753

Old (beginning of the line):
```latex
In the proofs of Remark~\ref{rem:GA} and Corollaries~\ref{cor:twist}--\ref{cor:curvi}, (H) holds with $x=0$
```
New:
```latex
The items numbered G.1--G.5 below continue the numbering of Theorem~\ref{thm:G}; Lemmas~\ref{lem:nearest} and~\ref{lem:fan} and Remark~\ref{rem:scopeG} are numbered within the section. In the proofs of Remark~\ref{rem:GA} and Corollaries~\ref{cor:twist}--\ref{cor:curvi}, (H) holds with $x=0$
```
The references print "Lemmas 9.11 and 9.12 and Remark 9.13".

### 10. A2-R2: Remark 9.13, the reading of [ZZ, Definition 1.1] — l. 818 → l. 818

Old:
```latex
The results for convex domains \cite{AEK} and quasiconvex domains \cite{ZZ} apply only if, at each boundary point, the boundary lies above a hyperplane through that point up to $o(|y'|)$ \cite[Definition~1.1]{ZZ}; this fails at points of a reentrant edge, for instance for $g(y')=-|y_1|$ in Corollary~\ref{cor:polypert}, or at a reentrant corner in Corollary~\ref{cor:curvi}. For convex profiles these results may apply.
```
New:
```latex
The results for convex domains \cite{AEK} and quasiconvex domains \cite{ZZ} apply only if, at each boundary point, the boundary lies above a hyperplane through that point up to $|y'|\,\omega(|y'|)$, where $\omega(0+)=0$ and $\omega$ does not depend on the point \cite[Definition~1.1]{ZZ}. This fails at points of a reentrant edge, for instance for $g(y')=-|y_1|$ in Corollary~\ref{cor:polypert}, and at a reentrant corner in Corollary~\ref{cor:curvi}. Since $\omega$ does not depend on the point, the condition passes, with $\omega\equiv0$, to the blow-up limits of $\Omega$ at $0$. Every boundary point of these limits other than the vertex then has a local supporting hyperplane, so the limits are convex. Hence the condition fails whenever the profile is not convex, for instance if $\psi+\psi''<0$ somewhere in Corollary~\ref{cor:twist}. For convex profiles these results may apply.
```
The first part of l. 818, up to "… then $\Omega$ coincides near $0$ with no cone.", is unchanged.

**Check.** [ZZ, Definition 1.1], which audit 2 checked in the arXiv source, requires φ(x′) ≥ −|x′|ω(|x′|) for
|x′| < r₀, with ω and r₀ the same at all boundary points. I re-derived the three steps of the new text.
- **Blow-up.** Rescaling Ω about 0 by λ → 0 turns ω(|x′|) into ω(λ|x′|) → 0 locally uniformly, and r₀ into
  r₀/λ → ∞. The frames converge along subsequences.
- **Convexity.** A hyperplane that supports {y_d > g₀(y′)} locally at a boundary point cannot be vertical, so g₀ has
  an affine minorant touching it there. A continuous function on a segment with such a minorant at every interior
  point is convex: at an interior maximum of g₀ minus a chord, the minorant has slope 0, so the set of maximum points
  is open and closed. Hence g₀ is convex on every line that avoids 0 and, by continuity, convex.
- **The profiles.**
  - The blow-up limit at 0 is {y_d > g(y′) + ∇φ(0)·y′} in Corollary G.3 and T itself in Corollary G.4.
  - In Corollary G.2 it is {y₃ > |y′|ψ(θ − ϑ₀)}, where ϑ₀ = lim_{r→0} ϑ(r) exists because ∫₀ μ(s) ds/s < ∞.
  - The function |y′|ψ(θ) is convex if and only if ψ + ψ″ ≥ 0, since its Hessian at y′ ≠ 0 is
    ((ψ + ψ″)(θ)/|y′|) e_θ ⊗ e_θ.

The scope sentence after Theorem G is unchanged (l. 206: "Under the qualifications stated in Remark 9.13, … and for
nonconvex profiles not by the results for convex or quasiconvex domains."). The remark now supports it.

### 11. A2-O8: `STATUS.md` (part "Version 2")

**(a) Remark 10.1 labelled "hostile only"** ("Version 2: new results and their verification sources", last bullets).
Old:
```
- **Still open:** Problems 1, 3 and 4 (§10). New Remark 10.1 gives a polynomial bound at the vertex of a log-spiral cone when
  b_β = max(βψ′)₊ ≤ 1/32 (hostile audit, observation O2), and says that this does not answer Problem 3.
```
New:
```
- **Still open:** Problems 1, 3 and 4 (§10). New Remark 10.1 (**hostile only**: it rests on the hostile audit's observation O2,
  which is not in the coordinator's verified list; both version-2 paper audits checked it) gives a polynomial bound at the vertex
  of a log-spiral cone when b_β = max(βψ′)₊ ≤ 1/32, and says that this does not answer Problem 3.
```

**(b) md5 of `targets/boundary-doubling-lipschitz/AUDIT.md`.** The value 28fbfe078bdaf442100427a8885ee531 given by
audit 2 was rechecked. Old:
```
- `AUDIT.md`, "Coordinator's verdict, second pass (15:48 PT)". Its verdict is VERIFIED for Theorem F, Corollary F.1 and
```
New:
```
- `AUDIT.md` (md5 28fbfe078bdaf442100427a8885ee531, checked 2026-12-09), "Coordinator's verdict, second pass (15:48 PT)". Its
  verdict is VERIFIED for Theorem F, Corollary F.1 and
```

**(c) The verdicts of both version-2 audits** are in the new part "Version 2: paper audits and revision 1" at the end
of `STATUS.md` (no old text). It begins:
```
- `AUDIT_paper_1_v2.md` (md5 58d4f13cc2314db4f06b1be1f671581a): **PASS WITH FIXES**, with required fix R1 and optional suggestions
  O1–O5.
- `AUDIT_paper_2_v2.md` (md5 7dc63568c0a2014c85d5dac1d28acb67): **PASS WITH FIXES**, with required fixes R1, R2 and optional
  suggestions O1–O9.
```

**Other `STATUS.md` updates** (part "Version 2"; the version-1 part is unchanged):
- "Version 2: files": revision 1 with the new md5s and 22 pp., including the build note on the overfull box.
- "Version 2: status": the status line "Version 2, revision 1 — awaiting confirmation by both paper auditors".
- The §9 page range is now "pp. 14–21". It was "pp. 14–20", but Remark G.5 is on p. 21 in both revisions.
- The qualification of "Problem 2 is answered positively", as in item 6.
- A "Dependence" bullet for Theorem G and a revised first sentence of "Version 2", as in item 2.
- A sentence under fix 5 (S-i), as in item 10.
- A note in the numbering map, and short notes on flagged items 1, 2, 3 and 5.

### Suggestions not adopted
- **A1-O3, second and third items.**
  - The third item (replace "As a consequence, …" by "We also prove that …") is superseded by A2-R1, whose required
    text was used.
  - The second item (delete "The key estimate is a bound, uniform up to the vertex, for the one-sided Euler defect
    $F-y'\cdot\nabla F$ of the perturbed cone.") is not adopted. This sentence is the only place where the abstract
    introduces the one-sided Euler defect, and A2-R1's text refers to it ("the one-sided Euler defect criterion",
    "Dini-close in this sense").
- **A2-O5, second example** (condense the final "We also record …" sentence): each of its four clauses names a result
  (Theorem C, Theorem 6.3, Corollary 4.8, Proposition D), so condensing it would hide results.
- **A1-O4** (in Remark 9.13, "φ not linear" instead of "φ not affine on any nonempty open set"): it strengthens a
  correct claim rather than correcting it. As worded, it fails when {y′ : (y′, f(y′)) ∈ B} is disconnected: φ can be
  linear on the component containing 0 and affine, but not linear, on another, so that ∂Ω ∩ B lies in two hyperplanes.
- **A1-O5** (add "the cones $T_j$ converge, and $\Omega$ has a tangent cone at $p$" after Corollary F.1): a new claim
  whose proof is not in the paper; A1-R1 alone removes the false statement.
- **A2-O1** (state η_Ω(q,t) ≤ 8.39(1+L²)β^L_Ω(q,t) after Corollary F.1): a new quantitative statement. The sentences
  at l. 197 and l. 837 that it targets speak of stratified domains in the sense of Definition 1.4 and are correct as
  they stand.
- **A2-O2** (Corollary G.4(ii): ρ_p ≤ |p′|/8 instead of ≤ |p′|/4): the stated bound is true and is the one used
  afterwards (it gives ϱ ≥ (3/4)|p′|); the sharper bound adds nothing.

### Build and checks (version 2, revision 1)
- **Build.** I built `main.tex` in a fresh directory under /tmp with four passes of
  `timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`. Each pass had exit status 0.
  - The final log has no undefined references or citations, no multiply defined labels, no LaTeX warnings and no
    underfull boxes, and `rerunfilecheck` requests no rerun.
  - It has one overfull box, below the 10pt threshold:
    `Overfull \vbox (3.21811pt too high) has occurred while \output is active`, on p. 1. Version 2 had none.
  - Cause, from `\tracingpages`: after the shorter abstract, the quotation in §1.1 ends exactly at the foot of p. 1
    (natural height 613.704pt against the goal 613.740pt). amsart places the first-page footnotes (subject
    classification, keywords) after the depth of the last text line, about 3.25pt.
  - The only effect is that these footnotes sit 3.2pt lower. Avoiding it would need padding the abstract again or a
    manual page adjustment, so I left it.
  - Only `main.pdf` was copied back.
- **Reproducibility.** A second four-pass build in another /tmp directory gives a PDF of the same size (545820 bytes).
  It is identical after masking /CreationDate, /ModDate and /ID (masked md5 5de7cf73bd7bea7c4910cb5db572c9bd).
- **PDF.** 22 pages, letter size.
  - `pdfinfo`: Title is the paper title, Author is "Curated by Paata Ivanisvili", and Subject, Keywords, Creator and
    Producer are empty.
  - The PDF text has no "??".
  - The section-to-page map is that of version 2: §9 on pp. 14–21, §10 on pp. 21–22.
- **Numbering.** A build of version 2 in /tmp has the same 79 labels with the same numbers; only the page of Remark G.5
  changes (20 → 21). That build has no overfull boxes.
- **`code/`.** Both scripts were rerun on copies in /tmp (Python 3.12.3, standard library, one core, `nice -n 10`):
  - `constants_check.py` (md5 35e6280ae780de647a356df71af5eafc): output byte-identical to
    `code/constants_check_output.txt` (md5 7f9aff7989f2554a7d965c3684b2569b);
  - `constants_check_v2.py` (md5 35b529fd5a655fafd859c8babcaa4f50): output byte-identical to
    `code/constants_check_v2_output.txt` (md5 6ecc950a8234b7c62d496f73fbb2f0b4).
  - No change touches a constant.
- **Names.** I searched `main.tex`, the PDF text, `code/`, `STATUS.md` and this section for company, lab and product
  names and for e-mail addresses. The only hit is the acknowledgment line (l. 864, unchanged), as in version 2.
- **Sources.** No third-party source was downloaded for this revision. For the reading of [ZZ, Definition 1.1] I relied
  on audit 2's check of the arXiv source.

## Version 3.1 (02:28 PT, 22 December 2026): the general question is answered in the negative; the paper stays FINAL

Reason: list `outdated_N099.md` of the recorder of N099 (22 December 2026, 02:13 PT); `targets/lipschitz-cone-nodal-count/AUDIT.md` and `targets/boundary-doubling-modulus/AUDIT.md`; sheet N099.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 3.1, 22 December 2026}`
2. Abstract, second sentence.
   - Old: `We do not answer this question; for general Lipschitz domains in dimension $d\ge3$ it remains open, even for $C^1$ domains.`
   - New: `This paper answers the question for special classes of domains only. In general it has been answered since, in the negative, for every dimension $d\ge3$ and already for $C^1$ domains (see the note in Section~\ref{sec:open}).`
3. Section 1, paragraph after the quotation.
   - Old: `We do not answer it: for general Lipschitz domains in dimension $d\ge3$ it remains open, even for $C^1$ domains (\S\ref{subsec:scope}).`
   - New: `We do not answer it in general: when this paper was written it was open for Lipschitz domains in dimension $d\ge3$, even for $C^1$ domains (\S\ref{subsec:scope}). It has been answered since, in the negative, for every $d\ge3$ \cite{N099}; see the note in Section~\ref{sec:open}.`
4. Section 1.5, first sentence.
   - Old: `nor for Lipschitz domains with small constant; we have no counterexample.`
   - New: `nor for Lipschitz domains with small constant. Counterexamples for every $d\ge3$, also with $C^1$ boundary and with arbitrarily small Lipschitz constant, have been found since \cite{N099}; see the note in Section~\ref{sec:open}.`
5. Section 1.5, sentence on a quantitative bound.
   - Old: `with $\Phi_{d,L}$ independent of $\Omega$ and $h$, not even for $d=2$ (Problem~\ref{prob:quant}).`
   - New: `with $\Phi_{d,L}$ independent of $\Omega$ and $h$, not even for $d=2$ (Problem~\ref{prob:quant}); for $d\ge3$ there is none, by the counterexamples just mentioned.`
6. Section 11, dated note after Problem 1.
   - Old: `In particular, is this so when $\partial\Omega\cap B$ is the graph of a $C^1$ function, or when $L$ is small?
\end{problem}`
   - New: `In particular, is this so when $\partial\Omega\cap B$ is the graph of a $C^1$ function, or when $L$ is small?
\end{problem}

\emph{Note added in version~3.1 (December 2026).} The answer is no in all these cases \cite[Theorem~1]{N099}. For every $d\ge3$ and $\eps>0$ there are a function $f\in C^1(\R^{d-1})$ with $f(0)=0$, $\nabla f(0)=0$ and $\sup|\nabla f|\le\eps$, and a harmonic function $h\not\equiv0$ in $\{y:|y|<1,\ y_d>f(y')\}$, continuous on the closure and zero on the graph of $f$, such that $N_h(0,r)\to\infty$ as $r\to0$. So $h$ vanishes to infinite order at $0$: strong unique continuation at boundary points fails for $C^1$ domains. This also answers a question of Gallegos \cite[``Further questions'']{Gal23}. On the other hand, the index is bounded for some moduli of continuity $\omega$ of the normal that are not Dini, for example if $\omega(r)\le\eps_0/\log(1/r)$ for small $r$, with a small absolute constant $\eps_0>0$ \cite[Theorem~2(b)]{N099}. The theorems of this paper are not affected.`
7. Problem 4, last sentence.
   - Old: `We do not know the answer even for $d=2$.`
   - New: `We do not know the answer even for $d=2$. (For $d\ge3$ it is no, by the note after Problem~\ref{prob:Q}.)`
8. Bibliography, new entry [Gal].
   - Old: `\bibitem[GGK]{GGK}`
   - New: `\bibitem[Gal]{Gal23}
J.~M.~Gallegos, \emph{Size of the zero set of solutions of elliptic PDEs near the boundary of Lipschitz domains with small Lipschitz constant}, Calc. Var. Partial Differential Equations \textbf{62} (2023), no.~4, Paper No.~113; arXiv:2201.12307.

\bibitem[GGK]{GGK}`
9. Bibliography, new entry [N099].
   - Old: `\bibitem[Po]{Po}`
   - New: `\bibitem[N099]{N099}
Curated by Paata Ivanisvili, \emph{Is the boundary doubling index uniformly bounded in Lipschitz domains?}, problem sheet N099 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[Po]{Po}`
10. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` f00430fd700fb6cca83158fa5b4c5b5f, `main.pdf` 091a52ce1bd85c2f9a300dd7262da36a. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; one underfull page, as in version 3; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 3.2 (20:49 PT, 22 December 2026): the quantitative problem (Problem 4) is answered

1. First page, version line.
   - Old: `\date{Version 3.1, 22 December 2026}`
   - New: `\date{Version 3.2, 22 December 2026}`
2. Section 1.5, sentence on a quantitative bound.
   - Old: `We do not address the existence of a bound $S(h)\le\Phi_{d,L}(\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ R/64\le r<R/16\})$ with $\Phi_{d,L}$ independent of $\Omega$ and $h$, not even for $d=2$ (Problem~\ref{prob:quant}); for $d\ge3$ there is none, by the counterexamples just mentioned.`
   - New: `We do not address the existence of a bound $S(h)\le\Phi_{d,L}(\sup\{N_h(x_0,r):x_0\in\partial\Omega\cap\frac14B,\ R/64\le r<R/16\})$ with $\Phi_{d,L}$ independent of $\Omega$ and $h$; see Problem~\ref{prob:quant} and the note after it.`
3. Problem 4 and the text after it.
   - Old: `We do not know the answer even for $d=2$. (For $d\ge3$ it is no, by the note after Problem~\ref{prob:Q}.)
\end{problem}`
   - New: `\end{problem}

When this paper was written, we did not know the answer even for $d=2$. \emph{Note added in version~3.2 (22 December 2026).} For $d\ge3$ the answer is no, by the note after Problem~\ref{prob:Q}. For $d=2$ it is yes if $L\le1$: then $\Phi(t)=C(1+t)$ with an absolute constant $C$ is possible. For $d=2$ and $L\ge1200$ it is no. For $d=2$ and every $L$ the bound holds, with $\Phi(t)=C_L(1+t)$, if the condition $R/64\le r<R/16$ is replaced by $c_LR\le r<R/16$, where $c_L>0$ depends only on $L$ \cite[Proposition~8.1]{BDC}.`
4. Bibliography, new entry.
   - Old: `\bibitem[Ke]{Ke}`
   - New: `\bibitem[Iv]{BDC}
Curated by Paata Ivanisvili, \emph{The doubling index at the boundary of $C^1$ domains}, companion paper, December 2026.

\bibitem[Ke]{Ke}`

No theorem, proof or number of a statement changed.

md5: `main.tex` 6a06b3a2979bb4945eb6dcba6319ec85, `main.pdf` d61e77bbbc38e042a92daa1dea46e497. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull boxes; one underfull page, as before; only `main.tex` and `main.pdf` were copied here. 36 pages.
