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
