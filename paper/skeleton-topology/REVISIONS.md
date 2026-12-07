# Revisions — paper/skeleton-topology

Response to `AUDIT_paper_1.md` (R1–R8, O1–O6) and `AUDIT_paper_2.md` (R1–R6, O1–O6). Both audits returned PASS WITH MINOR
REVISIONS. "Old l." refers to the audited `main.tex`; "new l." refers to the revised one. Every change was made inside an
existing source line, so old and new line numbers agree.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited | `11120c1960adbe76502c982479e2b253`, 971 | `f76aa724740349c7c589cdb956309b3a`, 25 pp. |
| revised | `d61296e397c14a767cc92e4972ea05ec`, 971 | `16e0ddf2c1b32644e2eeed12c7da96ab`, 25 pp. |

- Three pdflatex passes, run in /tmp, give no warnings, no overfull or underfull boxes and no undefined references or citations
  (`main.log`).
- `pdftotext main.pdf - | grep -c '??'` gives 0.
- Auxiliary files: the build ran in /tmp and only `main.pdf` was copied back, so the folder contains no auxiliary files.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator and Producer are empty, and there is
  no XMP stream. The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 48) is unchanged.
- The acknowledgment line is unchanged and is still the last line before the bibliography (old l. 875, new l. 875). A grep of
  `main.tex` and of the PDF text finds nothing else that the writing rule of `targets/ROLES.md` excludes.
- The only changed statement is that of Lemma 6.7, which gains the hypothesis that p₁, …, p_k are pairwise incongruent modulo Λ
  (audit 1, R8). No statement of a theorem, proposition, corollary or question changed. The other changes are in proofs, in
  Remark 4.3, in the remark after Definition 7.1 and in notation.
- No computed value changed, so the certificates were not rerun and `code/` is unchanged.
- The page count is unchanged.

## Audit 1

**R1 (proof of Proposition 3.3).**
- Old l. 353, new l. 353. The sentence "Every edge of $K$ at $m\in\Omega$ lies in $\overline\Omega$, since $J_s\cap K=\{s\}$,
  so $\deg(m)=\deg_H(m)=1$." is replaced by the auditor's text: "Every ascending separatrix that starts at $m\in\Omega$ lies in
  $\Omega$, because $\Omega$ is invariant; it belongs either to an edge of $K$ contained in $\Omega$ or, if it is
  $\sigma_{\rm in}$, to the edge $\sigma_{\rm in}\cup\{s\}$ of $H$. Hence $\deg(m)=\deg_H(m)=1$."
- Check. The leaf m ≠ s lies in (K ∩ Ω̄) ∖ {s} ⊂ Ω, since J ∩ K = {s} (Lemma 3.2(i)).
  - A separatrix σ that starts at m meets the open set Ω near m, so σ ⊂ Ω by the invariance shown in Lemma 3.2(i).
  - Its saddle t lies in K ∩ Ω̄. If t ≠ s, then t ∈ Ω, the other ascending separatrix of t also lies in Ω, and e_t ⊂ Ω. If
    t = s, then σ = σ_in.
  - So the separatrices that start at m correspond to the darts of H at m. The old sentence failed for m = m_in, since the half
    σ_out of the edge e_s at m_in lies outside Ω̄.

**R2 (Remark 4.3).**
- Old l. 377, new l. 377: "a finite plane multigraph $\Gamma_0$ such that" becomes "a finite plane multigraph $\Gamma_0$ without
  isolated vertices such that" (the auditor's first fix).
- Check. An occurrence of the enlarged configuration Γ maps Γ onto the graph of a patch. Because Γ₀ has no isolated vertices, it
  maps Γ₀ onto a finite union of closed edges of K with the vertices on them, that is, onto a finite subgraph of K in the sense of
  the remark, equivalent to Γ₀. So the argument of the remark is correct as written.

**R3 (one symbol for a set and a field; the same point as audit 2, R6).**
- The set ⋃_{a∈F} closure(B_g(a)) is renamed $\mathcal B_g$ (for "basins"). $X_g$ and $X_f$ now denote only the vector fields.
  - Audit 1 proposed 𝒳_g and audit 2 proposed W_g. 𝒳_g differs from the field X_g only in the font, and W already denotes the
    wheels W_N and auxiliary sets in several proofs.
  - Renamed at l. 124, 128, 382, 385 (second occurrence), 391, 408 (first occurrence), 415, 456, 465, 471 and 473. This is the
    union of the two audits' lists; audit 1's list omits l. 408. The set also occurs in the new text of l. 461 (twice) and l. 500
    (once); see R5 and R6.
- Check. Every remaining X_g or X_f is a vector field: l. 385 (first occurrence), 408, 410, 423, 426, 430, 433, 439, 445, 447 and
  461.

**R4 (ν₂; the same point as audit 2, R2).**
- Old l. 442, new l. 442: "Finally, the constants $\nu_1$ and $\nu_2$ in the proof of Theorem~\ref{thm:soft} below are chosen,
  and then $\eps$." becomes "Finally, the constant $\nu_1$ in the proof of Theorem~\ref{thm:soft} below is chosen, and then
  $\eps$." ν₂ occurs nowhere else.

**R5 (the Gronwall estimate used outside N′; the same point as audit 2, R3).**
- The two audits propose different repairs. The revision uses one argument: audit 2's main fix, which is audit 1's alternative
  fix (η < 1/4, a point at distance 4η, and a compact neighbourhood of the orbit on which X_f → X_g in C¹).
  - Audit 1's main fix, which weakens Lemma 5.2(c) to distance η, is then not needed.
  - The statement of Lemma 5.2(c), "more than $2\eta$" (old l. 456, new l. 456), and its use in the proof of Corollary 5.4
    (l. 481) are unchanged.
- Step 1, old l. 415, new l. 415.
  - "Choose $\eta\in(0,\frac12)$" becomes "Choose $\eta\in(0,\frac14)$".
  - "the curve $\delta_j(s)$ contains a point $y_{s,j}$ with $\dist(y_{s,j},X_g)>3\eta$" becomes "the curve $\delta_j(s)$
    contains a point at distance more than $4\eta$ from $\mathcal B_g$".
  - Added at the end of the step: "For such $s$ and $j$ let $y_{s,j}$ be the first point of $\delta_j(s)$, starting from $s$, at
    distance $4\eta$ from $\mathcal B_g$. The arc of $\delta_j(s)$ from $s$ to $y_{s,j}$ lies in the closed
    $4\eta$-neighbourhood of $\mathcal B_g$, hence in $D(0,R_0+1)$, and contains no zero of $g$."
  - Check. 𝓑_g is a compact subset of D(0,R₀), and 4η < 1. The point y_{s,j} exists because the distance to 𝓑_g is continuous
    along δ_j(s), vanishes at s and exceeds 4η somewhere. The arc is a compact part of the gradient curve δ_j(s), so it contains
    no zero.
- Proof of Lemma 5.2(b), (c), old l. 461, new l. 461. The text from "The forward $g$-orbit of $p_{s,j}$ enters" to the end of the
  proof is replaced by:
  - "The forward $g$-orbit of $p_{s,j}$ reaches, in finite time, a point $z_1\in\intr D_a\setminus\{a\}$ in case~(b), and the
    point $y_{s,j}$ in case~(c) (the arc of $\delta_j(s)$ from $s$ to $p_{s,j}$ lies in $Q_s\subset D(s,\eta)$, at distance less
    than $\eta$ from $\mathcal B_g$)."
  - "Let $A$ be its arc from $p_{s,j}$ to $z_1$, respectively to $y_{s,j}$. It is compact, contains no zero of $g$, and lies in
    $D(0,R_0+1)$, in case~(b) because $\delta_j(s)\subset B_g(a)$ and in case~(c) by Step~1; so it has a compact neighbourhood
    $N''\subset D(0,R_0+1)\setminus\cZ_g$, on which $X_f\to X_g$ in $C^1$."
  - "By \eqref{eq:gronwall}, applied on $N''$, for $f$ close to $g$ the forward $f$-orbit of $p$ passes within any prescribed
    distance of the endpoint of $A$. So in case~(b) it enters $D_a$, and then terminates at $a(f)$ by (Z); in case~(c) it passes
    within $\eta$ of $y_{s,j}$, hence through a point at distance more than $3\eta$ from $\mathcal B_g$."
- Check.
  - The convergence X_f → X_g in C¹ holds on every compact subset of D(0,R₀+1) without zeros of g (l. 408), and X_g is
    Lipschitz on the compact set N″.
  - A lies in the interior of N″, so (5.1) keeps the f-orbit of p close to A, hence in N″, until the g-orbit reaches the end of A.
  - The parenthesis shows that y_{s,j} comes after p_{s,j} on δ_j(s), since dist(y_{s,j}, 𝓑_g) = 4η.
  - The compact neighbourhood is used in case (b) as well, so there is no need to check that the f-orbit stays in N′ until it
    enters D_a.

**R6 (p_∞ lies on the face containing ∞; the same point as audit 2, R4).**
- The revision follows audit 1's fix: a point p_∞ of maximal modulus, and a ray. Audit 2's main fix (the arcs λ_l are cut edges)
  is not used. Its alternative fix, a final radial segment, is part of the construction of λ₀ below.
- Connectors, old l. 498, new l. 498.
  - λ₀ now ends at "a point $p_\infty$ with $|p_\infty|>R$, whose interior is disjoint from
    $\Gamma'\cup\lambda_1\cup\dots\cup\lambda_k$ and such that $|z|<|p_\infty|$ for all
    $z\in\Gamma'\cup\lambda_0\cup\dots\cup\lambda_k$ other than $p_\infty$".
  - After the existence argument for λ₁, …, λ_k, one sentence constructs λ₀: "For $\lambda_0$, start at a point of a circle
    $\partial D_m$, not a point $c_d$, on the boundary of the unbounded component of the complement of
    $\Gamma'\cup\lambda_1\cup\dots\cup\lambda_k$, found in the same way; run inside this component until the first point on a
    circle $\{|z|=R_1\}$, where $R_1>R$ and $\Gamma'\cup\lambda_1\cup\dots\cup\lambda_k\subset D(0,R_1)$, and then radially
    outward."
- The homeomorphism, old l. 500, new l. 500: ", namely the face that contains $\infty$, and similarly for $\Gamma_f^+$." becomes
  ". The ray $\{tp_\infty:t>1\}$ meets neither $\Gamma_g^+$ nor $\Gamma_f^+$, because $\Gamma_g\subset\mathcal B_g$ and
  $\Gamma_f\subset\overline{U_\eta}$ (Lemma~\ref{lem:basins}) lie in $D(0,R)$, the added arcs inside the disks $D_m$ lie in
  $D(0,R)$, and $|z|<|p_\infty|$ for all $z\ne p_\infty$ in $\lambda_0\cup\dots\cup\lambda_k$. So this face is the face that
  contains $\infty$, and similarly for $\Gamma_f^+$."
- Check.
  - By Lemma 5.3 each basin B_f(a(f)) lies in U_η, so Γ_f lies in the closure of U_η, within η of 𝓑_g ⊂ D(0,R₀). The disks D_m
    have radius less than η and centres on 𝓑_g, and R = R₀ + 2.
  - The ray together with ∞ is connected, misses Γ_g^+ and accumulates at p_∞. So p_∞ lies on the boundary of the face that
    contains ∞, and this is the only face at p_∞, since p_∞ has degree one. The same holds for Γ_f^+.
  - λ₀ is still compact and disjoint from Γ_g, and ν₁ is still chosen after all the arcs λ_l, so the rest of the proof is
    unchanged.

**R7 (proof of Proposition 6.6).**
- Old l. 631, new l. 631: "The function $\varphi$ is strictly concave on $[0,\infty)$, and" becomes "The series converges for
  $0\le\beta<\pi\sqrt3/2$, an interval that contains $[0,b_0]$, and $\varphi$ is strictly concave there, since
  $\varphi''(\beta)=-2\tanh\beta/\cosh^2\beta-16\sum_{n\ge1}n^2d_n\sinh(2n\beta)<0$ for $\beta>0$; and". This is the auditor's
  text, with sech²β written as 1/cosh²β.
- Check.
  - d_n = pⁿ/(1 − (−p)ⁿ) ≍ pⁿ with p = e^{−π√3}, and sinh(2nβ) ≍ e^{2nβ}. So the series and its termwise second derivative
    converge locally uniformly on [0, π√3/2), and π√3/2 ≈ 2.72.
  - (tanh β)″ = −2 tanh β/cosh²β and (sinh 2nβ)″ = 4n² sinh 2nβ; the linear term drops out.
  - φ is used only on the segment [e, h], where 0 ≤ β ≤ b₀ = π/(2√3) ≈ 0.907, so the use is in range.

**R8 (Lemma 6.7).**
- Old l. 642, new l. 642: "if $p_1,\dots,p_k\in\C$ satisfy" becomes "if $p_1,\dots,p_k\in\C$ are pairwise incongruent modulo
  $\Lambda$ and satisfy".
- The lemma has one application, in the paragraph that introduces g_△ before Proposition 6.8, with p₁ = p, p₂ = −p and
  p = c(1+τ)/6. Old l. 656, new l. 656, which began "By Lemma~\ref{lem:quasi},", now begins "Since $2p=c(1+\tau)/3\notin\Lambda$,
  the points $p$ and $-p$ are incongruent modulo $\Lambda$, so by Lemma~\ref{lem:quasi},".
- Check. (1+τ)/3 ∉ ℤ + τℤ, since 1 and τ are linearly independent over ℝ and 1/3 ∉ ℤ. The script `code/cert_tilings.py` cites the
  lemma only for the formula η_Λ(λ) = (π/A) λ̄, which is unchanged.

**Optional suggestions.**
- O1 (Lemma 6.2, "If in addition $e$ is a saddle"): not applied. The lemma is correct as stated. Dropping the hypothesis, or
  remarking that it is automatic, would add a claim with a new proof (via [Iva1, Lemma 2.1(c)]) that the paper does not need.
- O2 ($\bar A$ for the mirror image): applied. Old l. 570, new l. 570: "the reflection $\bar A$ of $A$" becomes "the reflection
  $A^*=\{\bar z:z\in A\}$ of $A$", and "$A\cup\bar A\cup(0,t_3)$" becomes "$A\cup A^*\cup(0,t_3)$". A bar over a set now always
  denotes its closure.
- O3 (θ, η, κ and A with several meanings): not applied. Each meaning is introduced where it is used, and no two meanings of one
  symbol occur in the same proof. Renaming would touch many lines in §§5–8 without changing any content.
- O4 (certificates): not applied.
  - The auditor states that the rounding effects are at most about 10⁻¹², against margins of 0.76, 1.07 and 3.40, so no certified
    inequality changes. Item (a) concerns only the wording of an informational output line.
  - `code/` may be modified only if a computed value must be regenerated, and none must.
- O5 (l. 351): applied. Old l. 351, new l. 351: "as in the proof of part~(c)" becomes "as in the proof of
  Theorem~\ref{thm:structure}(c)".
- O6 (DOI of [Hat25]): not applied.
  - No entry of the bibliography carries a DOI, and the entry identifies the article without one.
  - The DOI metadata record of doi:10.4171/JST/569 (fetched into /tmp only) confirms the entry as it stands: L. Hatcher, "A hot spots
    theorem for the mixed eigenvalue problem with small Dirichlet region", Journal of Spectral Theory 15 (2025), issue 3, pages
    1367–1382. This also confirms the issue number, which the auditor had not confirmed.

## Audit 2

- **R1 (the remark after Definition 7.1).** Old l. 694 (cited as l. 693), new l. 694.
  - "this follows from $\Psi(z)=z-a_0+o(|z-a_0|)$." becomes "this follows from $\Psi(z)=z-a_0+o(|z-a_0|)$ and
    $D\Psi(z)=I+o(1)$ as $z\to a_0$: for small $\eps$ the argument of $\Psi(a_0+\eps e^{it})$ has $t$-derivative $1+o(1)$, so it
    is strictly increasing, and the Jordan curve $\Psi(\partial D(a_0,\eps))$ meets every ray from $0$, in particular each of the
    two rays bounding $\Sigma(A)$, exactly once; hence it bounds a domain that is star-shaped with respect to $0$."
  - This is the auditor's text with one extension, the last clause. It gives the connectivity of D ∩ D(a₀,ε), which Ψ maps onto
    the intersection of Σ(A) with that star-shaped domain, a union of radial segments.
  - Check. Ψ is C¹ with DΨ(a₀) = I (Definition 7.1), so DΨ(z) = I + o(1). With Ψ(a₀ + εe^{it}) = εe^{it} + o(ε) and
    ∂_tΨ(a₀ + εe^{it}) = DΨ·(iεe^{it}) = iεe^{it} + o(ε), the t-derivative of the argument is Im(∂_tΨ/Ψ) = 1 + o(1). So the
    argument increases strictly, by 2π over one turn. The image curve meets each ray once, and D ∩ ∂D(a₀,ε) is an arc whose
    parameter interval has length θ/(1+o(1)), that is, an arc of length (θ+o(1))ε.
- **R2 (ν₂).** The same point as audit 1, R4; see there.
- **R3 (the Gronwall estimate used outside N′).** The same point as audit 1, R5; see there.
  - The revision is this audit's fix: η < 1/4, the first point y_{s,j} at distance 4η, and a compact neighbourhood
    N″ ⊂ D(0,R₀+1) ∖ 𝒵_g.
  - N″ is taken around the arc of the g-orbit from p_{s,j} to its endpoint, and it is used in both cases (b) and (c).
- **R4 (p_∞ lies on the face containing ∞).** The same point as audit 1, R6; see there.
- **R5 (proof of Lemma 2.3).** Old l. 282, new l. 282: "meets the two components of $D(p,\rho)\setminus e$" becomes "meets one
  of the two components of $D(p,\rho)\setminus e$". For small ρ each of the two components lies in a single face, so the
  conclusion "it is one of the faces on the two sides of $e$" follows.
- **R6 (one symbol for a set and a field).** The same point as audit 1, R3; see there. This audit's list of occurrences, which
  includes l. 408, was followed. The name is 𝓑_g rather than W_g, because W already denotes the wheels W_N and other sets.
- **Optional suggestions.**
  - O1 (admissibility of Θ): applied. Old l. 843 (cited as l. 845), new l. 843.
    - "It is admissible, and it has no cut edge since each of its edges lies on a cycle." becomes "It is admissible: (T1) is
      clear, the two faces bounded by two edges are Jordan domains, and the third marked face is simply connected, because the
      closed disk bounded by the two outer edges from $m$ to $v$ meets the triangle only at $m$. It has no cut edge since each of
      its edges lies on a cycle."
    - This is the auditor's sentence, with the two faces bounded by two edges added and "the theta" spelled out, since the paper
      does not use that word.
    - Check. The third face is the open triangle minus that closed disk. Its complement in the sphere is connected, because the
      disk meets the triangle at m, so the face is simply connected.
  - O2 (l. 830): applied. Old l. 830, new l. 830: "which is the case $\ell(m)\ge1$" becomes "which gives $\deg(m)-M(m)\ge1$
    whenever $\ell(m)\ge1$" (the auditor's wording). Checked against [Iva1, Lemma 7.5(iii)] in `paper/gef-basins/main.tex`.
  - O3 (Step 1 of the proof of Proposition 7.6): applied. Old l. 787, new l. 787: "These segments cut a small disk around $p$
    into two parts" becomes "These segments cut a disk $\{|\zeta|<r\}$ around $p$, with $r$ so small that the disk does not meet
    the shortened polygonal arc, into two parts". Such a disk misses the endpoints of the shortened arc on the two segments, so it
    meets the Jordan curve Z only in two radii.
  - O4 (DLMF locator): applied. Old l. 588, new l. 588: "\cite[20.2.5]{DLMF}" becomes "\cite[\S20.2(iv)]{DLMF}" for the zeros of
    θ₁, which §20.2(iv) of the DLMF states.
  - O5 (`code/constants.txt`): not applied. The extra lines are harmless, as the auditor says, and regenerating the file changes
    no value. `code/` may be modified only if a computed value must be regenerated.
  - O6 (`STATUS.md` l. 13): applied. The sentence now reads "The only acknowledgment line is the required last line before the
    bibliography."

## Files
- Changed: `main.tex`; `main.pdf` (recompiled); `STATUS.md` (the md5 line, the acknowledgment sentence, the six table rows and
  the section on the items beyond the verified list, the row of Theorem 1.5, the Status section, and one line appended to the
  Audits log). New: `REVISIONS.md`.
- Unchanged: `code/`.
- Kept in /tmp only: the DOI metadata record of [Hat25].
