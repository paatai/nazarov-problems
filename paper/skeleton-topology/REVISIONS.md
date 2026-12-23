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

# Version 2, revision 1

Response to the version-2 audits `AUDIT_paper_1_v2.md` (md5 8eb429378f75c1a99e9d70b7ec0d6f42; R1–R2, O1–O6) and
`AUDIT_paper_2_v2.md` (md5 acd02b004fa41c971ed378f703a8c194; R1–R4, O1–O5). Both audits returned PASS WITH FIXES. "Old l." refers
to the audited version-2 `main.tex` (commit 9ef40f45); "new l." refers to the revised one. Every change was made inside an existing
source line, so old and new line numbers agree. The changed lines are 918, 921, 951, 955, 957, 959, 994, 998, 1014, 1026 and 1042.
Replacing, in these lines, each old text quoted below by the new text reproduces the revised file exactly (checked by a script in
/tmp). The records of the version-1 revision above are unchanged.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited (version 2) | `322fe5a9faf5ce22c354b5c1e39ca9e2`, 1193 | `f34ca6d61c5ec27a098d192ae884146f`, 33 pp. |
| revised (version 2, revision 1) | `dfc8bf41a9472a4df3626cd78c689622`, 1193 | `966be0d2b9fb36ac6de09de354789859`, 33 pp. |

- Four pdflatex passes (pdfTeX, TeX Live 2023), run in /tmp, all exit with code 0. The log has no warnings, no undefined references
  or citations and no overfull or underfull boxes. `pdftotext main.pdf - | grep -c '??'` gives 0. Page 26, which holds the rewritten
  paragraph of §8.3, was rendered to PNG in /tmp and inspected.
- Only `main.pdf` was copied back, so the folder contains no auxiliary files.
- PDF metadata: the Title is unchanged, the Author is "Curated by Paata Ivanisvili", Creator, Producer, Subject and Keywords are
  empty, and there is no XMP stream. The author line `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 49) and `pdfauthor`
  (l. 7) are unchanged.
- The acknowledgment line (l. 1085) is unchanged and is still the only mention of software tools. A grep of `main.tex`, of the PDF
  text and of `code/` finds nothing else that the writing rule of `targets/ROLES.md` excludes.
- The statement of Lemma 8.7 loses one hypothesis, as both audits require (R1). No other statement changed and no number changed:
  the statements of the theorems, propositions and corollaries, the items (C1)–(C6) of Proposition 8.3 and all certified values are
  as before.
- In `code/`, `cert_theta.py` and `cert_theta_W.py` now decide (C4), the marking of (C5) and (C6) exactly, and `cert_theta.txt` was
  regenerated. The certificate gives "RESULT: CERTIFIED". The other files of `code/` are unchanged.

## Required fixes

### R1 of both audits: Lemma 8.7 and Step 1 (zeros of g in the tubes)
Both audits found the same gap and give the same new text for l. 994 and l. 1014. For l. 998 they give two equivalent texts; audit
2's text was used, because it also says why the set is compact and why it contains no zero.

- Old l. 994, new l. 994 (statement of Lemma 8.7).
  - Old: `Let $P_1,\dots,P_N$ be an admissible tube such that $P_1\cup\dots\cup P_N$ contains no zero of $g$ and no critical point of $U$.`
  - New: `Let $P_1,\dots,P_N$ be an admissible tube such that $P_1\cup\dots\cup P_N$ contains no critical point of $U$.`
- Old l. 998, new l. 998 (proof of Lemma 8.7; audit 2's text).
  - Old: `If $t^*=\infty$, the limit set of $\gamma$ would be a nonempty set of critical points in the compact set $P_i$, which contains no zero (Section~\ref{sec:potential}); so $t^*<\infty$ and $\gamma(t^*)\in\partial P_i$.`
  - New: `If $t^*=\infty$, then $\gamma([0,\infty))$ lies in $P_i\cap\{U\ge U(\gamma(0))\}$, since $U$ increases along $\gamma$; this set is compact and contains no zero of $g$, since $U(z)\to-\infty$ as $z$ tends to a zero. So the limit set of $\gamma$ would be a nonempty set of critical points in $P_i$ (Section~\ref{sec:potential}), which is impossible; hence $t^*<\infty$ and $\gamma(t^*)\in\partial P_i$.`
- Old l. 1014, new l. 1014 (Step 1).
  - Old: `So the tube lies in $W^+$, and by (C5) and (C4) it contains no zero of $g$ and no critical point of $U$.`
  - New: `So the tube lies in $W^+$, and by (C5) and (C4) it contains no critical point of $U$.`
- Check. U is continuous with values in [−∞, ∞) and equals −∞ exactly at the zeros of g, so P_i ∩ {U ≥ U(γ(0))} is compact and
  contains no zero; U(γ(0)) is finite because γ starts at a regular point. The limit-set statement of Section 2 holds for compact
  subsets of ℂ ∖ 𝒵_g. Lemma 8.7 is used only in Step 1, where the tubes contain no critical point of U by (C5) and (C4).

### Audit 2 R2: exact test in (C4)
- Code, `code/cert_theta.py`.
  - The floating-point function `seg_dist` (old l. 169–172) is replaced by `seg_dist2` (new l. 169–175), the exact squared distance
    from a point to a segment in `Fraction` arithmetic on the binary64 data, with the projection parameter clamped to [0, 1].
  - In the distance loop (old l. 428–439, new l. 431–444) a polygon fails if `inside_convex(quad, zz)` holds (already exact) or if
    the squared distance is at most (10⁻⁶)² = `Fraction(1, 10 ** 12)`, as the auditor specifies.
  - Exact change:

```diff
--- a/code/cert_theta.py
+++ b/code/cert_theta.py
@@ -166,10 +166,13 @@
     return all(cross(pts[i], pts[(i + 1) % n], p) > 0 for i in range(n))
 
 
-def seg_dist(p, q, z):
-    d = q - p
-    t = max(0.0, min(1.0, ((z - p) * np.conj(d)).real / abs(d) ** 2))
-    return abs(p + t * d - z)
+def seg_dist2(p, q, z):
+    """exact squared distance from z to the segment [p, q] (binary64 data, rational arithmetic)."""
+    (px, py), (qx, qy), (zx, zy) = fr(p), fr(q), fr(z)
+    dx, dy = qx - px, qy - py
+    t = min(Fraction(1), max(Fraction(0), ((zx - px) * dx + (zy - py) * dy) / (dx * dx + dy * dy)))
+    ex, ey = px + t * dx - zx, py + t * dy - zy
+    return ex * ex + ey * ey
 
 
 # ---------------------------------------------------------------- numerical flow
@@ -425,18 +428,20 @@
                     log('    piece %d.%d bad: convex %s gate %s left %s right %s at %.5f%+.5fi, widths %.2e %.2e' % (
                         i, j, fj[0], fj[1], fj[2], fj[3], zb.real, zb.imag, sub[j][4], sub[j][5]))
         pieces.extend(subp)
-    # the initial box P1 and the tube pieces must avoid all known critical points (and their mirror images)
+    # the initial box P1 and the tube pieces must avoid all known critical points (and their mirror images): each centre
+    # lies outside the polygon at distance > 1e-6 > sqrt(2) KR (exact test)
     okc = True
-    dmin = 1e9
+    d2min = None
     for quad in [P1] + pieces:
         for k2, zc_ in crit.items():
             for zz in (zc_, zc_.conjugate()):
                 n_ = len(quad)
-                dq = min(seg_dist(quad[i_], quad[(i_ + 1) % n_], zz) for i_ in range(n_))
-                if inside_convex(quad, zz) or dq < 1e-6:
+                d2 = min(seg_dist2(quad[i_], quad[(i_ + 1) % n_], zz) for i_ in range(n_))
+                if inside_convex(quad, zz) or d2 <= Fraction(1, 10 ** 12):
                     okc = False
-                dmin = min(dmin, dq)
-    log('   min distance from the 10 known critical points to P1 and the tube pieces: %.4f' % dmin)
+                if d2min is None or d2 < d2min:
+                    d2min = d2
+    log('   min distance from the 10 known critical points to P1 and the tube pieces (exact): %.6f' % math.sqrt(d2min))
     check(nbad == 0 and okend and okc, 'tube %s->%s' % (s, tg))
     wid = max(abs(g[1] - g[0]) for g in gates)
     log('   tube: %d pieces, max gate width %.4f, all pieces certified: %s, last gate inside D(%s,%g): %s, no critical point in P1 and pieces: %s' % (
```

  - Deviation, in the output format only: √(min) is printed with `%.6f` instead of `%.4f`, and the label says "(exact)". The output
    shows 0.012750 and 0.042500, the auditor's values, which match the value 0.01275 in the new text.
- Text, old l. 955, new l. 955 (the auditor's text).
  - Old: `The distances between the tubes and the ten points of (C4) are computed in floating point; they exceed $0.012$, far more than the rounding errors and the size of the squares $Q_p$.`
  - New: `That none of the ten points of (C4) lies in a polygon of a tube is decided exactly: the centre $\tilde p$ lies outside the polygon, at distance more than $10^{-6}>\sqrt2\rho_0$ from it, in rational arithmetic on the binary64 data. The smallest distance, $0.01275$, is attained by the rectangles $P_1$ at $s_1$; at $t_1$ and $t_2$ it is $0.0425$.`
  - The last sentence repeats the distances given after Proposition 8.3 (l. 918); it was kept as the auditor wrote it.

### Audit 2 R3, with audit 1 O5: exact marking in (C5)
- Code, `code/cert_theta_W.py`, old l. 15–39, new l. 15–50 (`bbox_mark`, `poly_bbox`, the new `disk_bbox`, and
  `enclosure_pieces`).
  - The enlargement δ = `Fraction(1, 10**9)` is applied in `bbox_mark` to every bounding box: polygons, cone disks, trap disks and
    their mirror images. Before, the polygons were padded by the binary64 number 1e-9 in `poly_bbox`, and the disks not at all.
  - The boxes are exact: `poly_bbox` returns the extreme coordinates of the binary64 vertices as `Fraction`s, `disk_bbox` returns
    centre ± radius in `Fraction`, and the mirror boxes `(a, b, -d, -c)` are exact negations.
  - The index ranges are those the auditor specifies: `i0 = ceil((xmin − δ − X0)·64) − 1` and `i1 = floor((xmax + δ − X0)·64)`, and
    the same for j with origin −Y1. The grid constants `HG = 1/64`, `X0 = 1.5` and `Y1 = 3.5` are exact binary64 numbers, and the
    closed square [X0 + i/64, X0 + (i+1)/64] meets [xmin − δ, xmax + δ] exactly when i0 ≤ i ≤ i1.
  - The frame condition is kept, as audit 2 asks, but as `check(...)` instead of `assert` (audit 1 O5), so it is part of the
    certificate and `python3 -O` cannot skip it. The start of each slice is clamped by `max(i0, 0)`, so that a range that does leave
    the grid cannot wrap around in NumPy.
  - Exact change:

```diff
--- a/code/cert_theta_W.py
+++ b/code/cert_theta_W.py
@@ -12,31 +12,42 @@
 mark = np.zeros((NX, NY), dtype=bool)
 
 
-def bbox_mark(xmin, xmax, ymin, ymax, arr):
-    i0 = int(math.floor((xmin - X0) / HG - 1e-9)); i1 = int(math.floor((xmax - X0) / HG + 1e-9))
-    j0 = int(math.floor((ymin + Y1) / HG - 1e-9)); j1 = int(math.floor((ymax + Y1) / HG + 1e-9))
-    assert 0 < i0 and i1 < NX - 1 and 0 < j0 and j1 < NY - 1, 'enclosure leaves the grid'
-    arr[i0:i1 + 1, j0:j1 + 1] = True
+DELTA = Fraction(1, 10 ** 9)          # enlargement of every bounding box
+FX0, FY1, FHG = Fraction(X0), Fraction(Y1), Fraction(1, 64)
 
 
-def poly_bbox(pts, pad=1e-9):
-    xs = [p.real for p in pts]; ys = [p.imag for p in pts]
-    return min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
+def bbox_mark(xmin, xmax, ymin, ymax, arr):
+    """mark the squares that meet the closed box [xmin - DELTA, xmax + DELTA] x [ymin - DELTA, ymax + DELTA]; exact, in
+    rational arithmetic on the binary64 data."""
+    i0 = math.ceil((xmin - DELTA - FX0) / FHG) - 1; i1 = math.floor((xmax + DELTA - FX0) / FHG)
+    j0 = math.ceil((ymin - DELTA + FY1) / FHG) - 1; j1 = math.floor((ymax + DELTA + FY1) / FHG)
+    check(0 < i0 and i1 < NX - 1 and 0 < j0 and j1 < NY - 1, 'enclosure leaves the grid')
+    arr[max(i0, 0):i1 + 1, max(j0, 0):j1 + 1] = True
+
+
+def poly_bbox(pts):
+    xs = [Fraction(p.real) for p in pts]; ys = [Fraction(p.imag) for p in pts]
+    return min(xs), max(xs), min(ys), max(ys)
+
+
+def disk_bbox(zc, r):
+    cx, cy, rr = Fraction(zc.real), Fraction(zc.imag), Fraction(r)
+    return cx - rr, cx + rr, cy - rr, cy + rr
 
 
 def enclosure_pieces(keys, discs):
-    """list of bounding boxes of all pieces (and mirror images) of the given separatrices and trap disks."""
+    """list of the exact bounding boxes of all pieces (and mirror images) of the given separatrices and trap disks."""
     out = []
     for key in keys:
         sc, ep, kap, A, P1 = CONES[key]
         cK = sc + (A / 2) * ep
         rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
-        out.append((cK.real - rK, cK.real + rK, cK.imag - rK, cK.imag + rK))
+        out.append(disk_bbox(cK, rK))
         out.append(poly_bbox(P1))
         for quad in TUBES[key]:
             out.append(poly_bbox(quad))
     for (zc, r) in discs:
-        out.append((zc.real - r, zc.real + r, zc.imag - r, zc.imag + r))
+        out.append(disk_bbox(zc, r))
     full = []
     for (a, b, c, d) in out:
         full.append((a, b, c, d))
```

  - The marking is unchanged: 4168 marked squares, |W| = 41,024 and 4 further squares in W⁺, as in the exact recomputations of both
    auditors.
- Text, old l. 957, new l. 957 (the auditor's text).
  - Old: `The conversion of bounding boxes to indices uses a margin of $10^{-9}$ side lengths, far more than the floating-point errors, and the enlargement by $10^{-9}$ is a further safety margin.`
  - New: `The enlarged bounding boxes and the indices of the squares that meet them are computed exactly, in rational arithmetic on the binary64 data.`

### Audit 1 R2 = audit 2 R4: exact test of (C6)
- Code, `code/cert_theta_W.py`: audit 1's block, verbatim (compared character by character with `AUDIT_paper_1_v2.md`), replaces old
  l. 176–205, from `x0 = zer['a'].real; ytop = zer['a'].imag + 2 * KR` through the line
  `log('  vertical segment x = %.6f, … (vertical gap to the nearest piece %.4f)' % (x0, not hit, DMIN[0]))`. It occupies new
  l. 187–225; the next line, `log('  Re a = %.6f lies in (m, v) …')`, is kept.
  - It checks that every piece of E_{s₁,v} ∪ E_{s₁,m} is disjoint from the rectangle [Re ã − ρ₀, Re ã + ρ₀] × [0, Im ã + 2ρ₀]: the
    cone disks and the trap disks D_v, D_m by the exact squared distance from the centre to the rectangle, and P₁ and the tube
    pieces, which are strictly convex by the exact test of (C4), by a separating coordinate axis or a separating edge. Every
    comparison is in `Fraction`.
  - Exact change:

```diff
--- a/code/cert_theta_W.py
+++ b/code/cert_theta_W.py
@@ -173,36 +184,45 @@
 log('     m, v, u, conj(u), s1, conj(s1), s2, t1, conj(t1), t2 (each in its uniqueness disk, located by Krawczyk).')
 
 log('\n[6] The segment from Re(a) up to a misses the enclosure of e1')
-x0 = zer['a'].real; ytop = zer['a'].imag + 2 * KR
+x0 = zer['a'].real
+RX0, RX1 = Fraction(x0) - Fraction(KR), Fraction(x0) + Fraction(KR)
+RY0, RY1 = Fraction(0), Fraction(zer['a'].imag) + 2 * Fraction(KR)
+CORNERS = [(RX0, RY0), (RX1, RY0), (RX1, RY1), (RX0, RY1)]
+
+
+def disk_misses_rect(c, r):
+    cx, cy = Fraction(c.real), Fraction(c.imag)
+    dx = max(RX0 - cx, Fraction(0), cx - RX1); dy = max(RY0 - cy, Fraction(0), cy - RY1)
+    return dx * dx + dy * dy > Fraction(r) ** 2
+
+
+def poly_misses_rect(quad):
+    P = [(Fraction(q.real), Fraction(q.imag)) for q in quad]
+    n = len(P)
+    if (max(p[0] for p in P) < RX0 or min(p[0] for p in P) > RX1 or
+            max(p[1] for p in P) < RY0 or min(p[1] for p in P) > RY1):
+        return True
+    sg = 1 if sum(P[k][0] * P[(k + 1) % n][1] - P[(k + 1) % n][0] * P[k][1] for k in range(n)) > 0 else -1
+    for k in range(n):
+        (ax, ay), (bx, by) = P[k], P[(k + 1) % n]
+        if all(sg * ((by - ay) * (x - ax) - (bx - ax) * (y - ay)) > 0 for (x, y) in CORNERS):
+            return True
+    return False
+
+
 hit = False
-DMIN = [1e9]
 for key in CKEYS:
     sc, ep, kap, A, P1 = CONES[key]
-    polys = [P1] + TUBES[key]
     cK = sc + (A / 2) * ep
     rK = math.sqrt((A / 2) ** 2 + (kap * A) ** 2) + 4 * KR
-    if cK.real - rK <= x0 <= cK.real + rK and cK.imag - rK <= ytop:
+    if not disk_misses_rect(cK, rK) or not all(poly_misses_rect(q) for q in [P1] + TUBES[key]):
         hit = True
-    for quad in polys:
-        xs = [q.real for q in quad]
-        if min(xs) - 1e-9 <= x0 <= max(xs) + 1e-9:
-            # intersection of the convex quad with the line x = x0
-            ys = []
-            n = len(quad)
-            for k in range(n):
-                p, q = quad[k], quad[(k + 1) % n]
-                if (p.real - x0) * (q.real - x0) <= 0 and p.real != q.real:
-                    th = (x0 - p.real) / (q.real - p.real)
-                    ys.append(p.imag + th * (q.imag - p.imag))
-            if ys and min(ys) - 1e-9 <= ytop and max(ys) + 1e-9 >= 0:
-                hit = True
-            if ys:
-                DMIN[0] = min(DMIN[0], max(min(ys) - ytop, 0 - max(ys)))
 for (zc, r) in [(crit['v'], TRAP['v']), (crit['m'], TRAP['m'])]:
-    if zc.real - r <= x0 <= zc.real + r:
+    if not disk_misses_rect(zc, r):
         hit = True
 check(not hit, 'segment from Re a to a avoids e1')
-log('  vertical segment x = %.6f, 0 <= y <= Im a: disjoint from all pieces of the e1 enclosure: %s (vertical gap to the nearest piece %.4f)' % (x0, not hit, DMIN[0]))
+log('  rectangle [Re a~ - %g, Re a~ + %g] x [0, Im a~ + %g], which contains the segment from Re a to a: '
+    'disjoint from all pieces of the e1 enclosure (exact test): %s' % (KR, KR, 2 * KR, not hit))
 log('  Re a = %.6f lies in (m, v) = (%.6f, %.6f)' % (x0, crit['m'].real, crit['v'].real))
 
 log('\nALL FAILURES:', FAIL)
```

- Text, old l. 959, new l. 959 (audit 1's text).
  - Old: `\emph{(C6)} is checked in floating point on the binary64 vertices of the pieces, with margins of $10^{-9}$, along the vertical line through $\Re\tilde a$; the pieces that meet this line are at vertical distance more than $0.95$ from the segment, which absorbs the difference between $a$ and $\tilde a$.`
  - New: `\emph{(C6)} is decided exactly, in rational arithmetic on the binary64 data: every piece of $E_{s_1,v}$ and of $E_{s_1,m}$ is disjoint from the rectangle $[\Re\tilde a-\rho_0,\Re\tilde a+\rho_0]\times[0,\Im\tilde a+2\rho_0]$, which contains the segment of (C6), since $|a-\tilde a|\le\rho_0$.`
  - (C1) places a in the closed disk D̄(ã, ρ₀), so |Re a − Re ã| ≤ ρ₀ and Im a ≤ Im ã + ρ₀; hence the segment
    {Re a + iy : 0 ≤ y ≤ Im a} lies in the rectangle.
- Deviation from audit 2. Its R4 offers (a) an exact strip test on bounding boxes, with the text "\emph{(C6)} is checked exactly on
  the bounding boxes of the pieces: every piece whose bounding box meets the strip $|\Re z-\Re\tilde a|\le10^{-9}$ has its bounding
  box above the segment, at vertical distance more than $0.95$.", or (b) a counting argument in Step 7 that makes (C6) unnecessary.
  Audit 1's exact test was used instead: it closes the same gap, and it leaves Step 7 and Proposition 8.3 unchanged. Audit 2's text
  for l. 959 describes the bounding-box test, so audit 1's text was used.

### §8.3, the paragraph on the certification (old l. 921, new l. 921)
This change merges: the change of the last sentence in audit 1 R2 (adding (C6)); the consequences of audit 2 R2 and R3 (the (C4)
test and the (C5) marking are now exact); audit 1 O4(a) ("depends on $g$"); audit 1 O4(b) (how the exit faces are checked); audit 2
O5 (the remaining binary64 steps and their margins); audit 2 O2 (decimal constants, the auditor's sentence verbatim); and the
required statement that every check is rigorous.

- Old: `Every quantity that enters the proof is computed from the exact coefficients $c_k$`
- New: `Every quantity that depends on $g$ is computed from the exact coefficients $c_k$`
- Old: `Strict convexity and orientation of polygons, the inclusion of the exit faces of the cones in the rectangles $P_1$, and the inclusions of squares in disks in (C5) are decided exactly, in rational arithmetic on the binary64 data.`
- New: `Strict convexity and orientation of polygons, the inclusion of the exit faces of the cones in the rectangles $P_1$, the test that the ten points of (C4) lie outside the tubes, the marking of squares and the inclusions of squares in disks in (C5), and (C6) are decided exactly, in rational arithmetic on the binary64 data. For the exit faces, the program checks that the interior of $P_1$ contains the four corners, computed in binary64 arithmetic, of the exit face of the cone with vertex $\tilde s$ enlarged by $3\rho_0$ on each side; since $|s'-\tilde s|\le\sqrt2\rho_0$ for $s'\in Q_s$, the margin $3\rho_0-\sqrt2\rho_0$ is far larger than the rounding errors. The other computations in binary64 arithmetic, namely the order relations in (C1) and the centres and radii of the disks that cover the squares $Q_p$, the cones, the sides of the polygons and the squares in (C5), also carry explicit margins that exceed their rounding errors; these margins are given in (C3) and below. Decimal constants such as $\rho_0=10^{-10}$, $0.1$, $0.08$, $0.04$ and $0.02$ denote, in the program, the binary64 numbers nearest to them; this changes none of the arguments. So every check of the certification is rigorous.`
- Deviation from audit 1 R2. Its new text for this sentence ends "the inclusions of squares in disks in (C5), and (C6) are decided
  exactly, in rational arithmetic on the binary64 data."; the merged sentence also names the (C4) test and the (C5) marking, which
  audit 2 R2 and R3 made exact.
- The margins named in the new sentences are stated in the paper: D_{s,p} has radius (¼A² + κ²A²)^{1/2} + 4ρ₀ in (C3) (l. 907); the
  disks that cover Q_p have radius √2ρ₀(1 + 10⁻⁹), and the order relations hold with margins larger than 10⁻⁹ (l. 951); a side
  [P, Q] is covered by a disk of radius ½|Q − P|(1 + 10⁻⁹) + 10⁻¹³ (l. 955); a square of (C5) by a disk of radius √2h(1 + 10⁻⁹)
  (l. 957). The exit-face check is `cert_theta.py` new l. 346–347: the corners of the exit face enlarged by 3ρ₀ are computed in
  binary64, and each is tested exactly to lie in the interior of P₁.

## Certification rerun
- `cert_theta.py`, which runs `cert_theta_W.py`, was run in a copy of `ballg.py`, `cert_theta.py`, `cert_theta_W.py` and
  `g125_coeffs.txt` in /tmp, as `nice -n 10 timeout 900 python3 cert_theta.py`, single-threaded (`OMP_NUM_THREADS=1`,
  `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1`), on 2026-12-08 PT. Python 3.12.3, python-flint 0.9.0 (Arb, 128 bits), NumPy 2.5.5,
  SciPy 1.18.1.
- Two runs, at 16:53 and 16:59 PT, took 72.8 s and 76.1 s of wall time on one core of a shared machine (load average about 5). Both
  exited with code 0, wrote nothing to stderr and ended with `ALL FAILURES: []` and **`RESULT: CERTIFIED`**. Their outputs are
  byte-identical; the second was copied to `code/cert_theta.txt`. The version-2 code took about 67 s, and "about 70 seconds" in §8.3
  is kept.
- md5: `cert_theta.py` a0978b2b41ba63b1692f31d0573ba3dd (was 37d6dc47e6864a11981a2361d85655f2); `cert_theta_W.py`
  742a10dbab676d0c7601affec252e350 (was db393cba43d1f8821c92798e072d6d32); `cert_theta.txt` a2d4c7905e9a4dc506a61ec79bd15d46 (was
  135a5ecae49039912505a46eb905f076). Unchanged: `ballg.py` a3f381d65e0f7abd5eafbaa7d65ee6ba, `g125_coeffs.txt`
  0dda6dd7caf7f0ee48e6beac6e1f28a5.
- The output differs from the version-2 output in six lines only:
  - l. 29 and 34 (the tubes from s₁): `   min distance from the 10 known critical points to P1 and the tube pieces: 0.0128` becomes `   min distance from the 10 known critical points to P1 and the tube pieces (exact): 0.012750`;
  - l. 39, 44 and 49 (the tubes from t₁ and t₂): the same, with `0.0425` becoming `(exact): 0.042500`;
  - l. 75: `  vertical segment x = 4.465769, 0 <= y <= Im a: disjoint from all pieces of the e1 enclosure: True (vertical gap to the nearest piece 0.9564)` becomes `  rectangle [Re a~ - 1e-10, Re a~ + 1e-10] x [0, Im a~ + 2e-10], which contains the segment from Re a to a: disjoint from all pieces of the e1 enclosure (exact test): True`.
  - Every other line is identical, including all certified bounds, the 8480 segment checks, the 4168 marked squares, W = 41,024
    squares, the 4 squares outside W, the 20,604 box evaluations and the field "time 10s" in l. 68.
- Negative controls, each in its own copy in /tmp, all end with `RESULT: NOT CERTIFIED`, without a crash (73–78 s each):
  - (C4) threshold raised to `d2 <= Fraction(13, 1000) ** 2`, above the smallest distance 0.01275: fails exactly `tube s1->v` and
    `tube s1->m`;
  - (C5) grid cut at `X1 = 8.109375`, so that an enclosure meets the frame: fails `enclosure leaves the grid` (twice) and
    `frame outside W`;
  - (C6) moved to the vertical line through s₁ (`x0 = crit['s1'].real`): fails exactly `segment from Re a to a avoids e1`, as in
    audit 1's test.
- The other scripts of `code/` (`constants.py`, `cert_tilings.py`, `cert_triangular_theta.py`, `numerics/`) do not use the changed
  files and were not rerun; their outputs are unchanged.

## Optional suggestions adopted
- Audit 1 O1 = audit 2 O3 (where the 4 squares of W⁺ ∖ W lie). Old l. 918, new l. 918, audit 1's wording.
  - Old: `the $4$ squares of $W^+$ that are not in $W$ lie there.`
  - New: `the $4$ squares of $W^+$ that are not in $W$ lie there, at distance about $0.3$ to $0.4$ from $s_1$ and $\bar s_1$.`
  - The output (l. 58) gives their centres, x in [5.2266, 5.2578] and y in [−1.0547, 1.0547]; both auditors computed the distances
    0.30 and 0.40 to s₁ or s̄₁.
- Audit 1 O2 (Step 5). Old l. 1026, new l. 1026.
  - Old: `The edge $e_2=(m,v)$ consists of real points, so it is disjoint from the edges of Step~1.`
  - New: `The edge $e_2=(m,v)$ consists of real points and does not contain $t_2$, by (C1), so by Step~1 it is disjoint from the edges of Step~1.`
- Audit 1 O3 (b is real). Old l. 951, new l. 951: after `and $g'\ne0$ on it, since $q<1$.` the sentence
  `Since $\tilde b$ is real, the same symmetry argument shows that $b$ is real.` is inserted.
- Audit 1 O4(a) and O4(b): l. 921, see above.
- Audit 1 O5: `check` instead of `assert` in `bbox_mark`, see audit 2 R3 above.
- Audit 1 O6, and audit 2 §G: in `STATUS.md` (part "Version 2") the sentence "The output has no timing lines" is corrected (l. 68 of
  the output contains "time 10s"), the row of Lemma 8.7 mentions R1, and flag 6 says where the 4 squares lie.
- Audit 2 O2: l. 921, the auditor's sentence verbatim, see above.
- Audit 2 O4 (Step 8). Old l. 1042, new l. 1042.
  - Old: `which are nondegenerate by (C1); this is (S3).`
  - New: `which are nondegenerate by (C1) and symmetry; this is (S3).`
- Audit 2 O5: l. 921, see above.

## Suggestions not adopted
- Audit 2 O1 ((C5): "meet no square that meets ∂𝓡" → "lie in the union of the squares that do not meet ∂𝓡"): it would change the
  statement of Proposition 8.3; the auditor notes that the argument closes by connectivity with the present wording, and the program
  checks the stronger form.
- Audit 2 O3, its wording ("…lie near 5.24 ± 1.0i, where the two separatrices meet, just above s₁"): distinct gradient curves do not
  meet, only their enclosures overlap; audit 1 O1's wording, used instead, makes the same point.
- The alternative in audit 1 R1 and audit 2 R1 (add the zeros a, ā, b to (C4) and to the distance check): not needed after the text
  fix, and it would change (C4).
- Audit 2 R4 (a) and (b): audit 1's exact test was used instead; see (C6) above.
- Audit 2 §G, flag 10 (move Lemma 8.4 and §8.3 to an appendix): a change of structure, not a correction.
- Audit 2 §G, flag 11 (record in `paper/gef-basins` that its Question 12.4 is answered): outside the files this revision may change.
- Neumaier: both audits confirm the year 1990 of [Neu90]; nothing to change.

## Files
- Changed: `main.tex` (11 lines); `main.pdf` (rebuilt); `code/cert_theta.py`, `code/cert_theta_W.py`, `code/cert_theta.txt`
  (regenerated); `STATUS.md`, part "Version 2" only. This section was appended to `REVISIONS.md`.
- Unchanged: the rest of `code/`; the part of `STATUS.md` before "# Version 2"; the earlier sections of `REVISIONS.md`; the audit
  reports and the auditors' scratch folders.
- Kept in /tmp only: the build, the two certification runs and the three negative controls.

# Version 3 (22 December 2026, PT): new version

Version 2 is in the git history: `git show b80cef96:paper/skeleton-topology/main.tex` (md5 dfc8bf41a9472a4df3626cd78c689622, 33 pp.). Version 3 has 44 pp.
Reason: Question 12.5 of Nazarov, Sodin and Volberg, which version 2 left open, is answered, and the second half of Conjecture 1.10 of version 2 (no isthmuses)
is false. Sources and checksums: `STATUS.md`.

## New in version 3 (numbers of version 3)
- Theorem 1.5 (Neumann problem with one point sink), Section 2: Lemma 2.1, Proposition 2.2 (identity), Remark 2.3 (other metrics), Proposition 2.4 (classical form),
  Proposition 2.5 (limits: two sinks, other densities, spherical caps), Remark 2.6 (the constant 1/2 is best possible).
- Theorem 1.6 (every vertex has degree at least two; no bulb without zeros), Section 4.2 and the proof of the last statement in Section 6.
- Theorem 1.7 (isthmuses and vertices of degree two occur), Section 5: Lemmas 5.1–5.3 (persistence), Propositions 5.4 and 5.5 (explicit functions), Lemma 5.6,
  Remark 5.7 (multiply connected domains), Remark 5.8 (a bulb with exactly one zero, computer-assisted; `code/cert_bulb.py`, `code/bulb_one_zero.txt`, `code/cert_bulb.txt`).
- Theorem 1.13 (every finite plane multigraph is a finite subgraph of K), Section 11.
- Abstract, Section 1, Section 12 (open problems) are rewritten.

## Removed from version 2 (numbers of version 2)
- Theorem 1.4(c) (degree one forces a loop saddle), Lemma 3.2(ii), (iii), Proposition 3.3 (zero-free bulbs are trees): replaced by the direct proof of Theorem 1.6 in Section 4.2.
- Question 1.7 and Conjecture 1.10: Question 1.7 is answered (Theorem 1.7); the second half of the conjecture is false; its first half is now part of the question in Section 12(1).
- Theorem 1.8 (conditional exclusion of degree one) and all of Section 7 (class of domains, property (H), vector field criterion, star-shaped bulbs): superseded by Theorem 1.5.
- References [Arn88], [GT01], [Per01].

## Old and new numbers
| Version 2 | Version 3 |
|---|---|
| Definitions 1.1, 1.2, Question 1.3 | the same |
| Theorem 1.4(a), (b) | the same |
| Theorem 1.4(c) | removed (contained in Theorem 1.6) |
| Theorem 1.4(d) | Theorem 1.4(c) |
| Theorem 1.5 (soft realisation) | Theorem 1.8 |
| Theorem 1.6 (families) | Theorem 1.9 |
| Question 1.7 | answered by Theorem 1.7 |
| Theorem 1.8 | superseded by Theorems 1.6 and 1.7 |
| Proposition 1.9 | Proposition 1.10 |
| Conjecture 1.10 | removed; Section 12(1) |
| Theorem 1.11, Corollary 1.12 | the same |
| Section 2 (2.1–2.3) | Section 3 (3.1–3.3) |
| Section 3: Lemma 3.1, Lemma 3.2(i) | Section 4: Lemma 4.1, Lemma 4.2 |
| Section 4 (4.1–4.3) | Section 6 (6.1–6.3) |
| Section 5 (5.1–5.4) | Section 7 (7.1–7.4) |
| Section 6 (6.1–6.8) | Section 8 (8.1–8.8) |
| Section 7 | removed |
| Section 8 (8.1–8.10) | Section 9 (9.1–9.10) |
| Section 9 (numerical evidence) | Section 10 |
| Section 10 (open problems) | Section 12 |

## Text that is taken over from version 2
Copied line by line (checked with a program that compares the two files): Section 3; in Section 4 Lemma 4.1, the proof of Theorem 1.4(a), the paragraph after it, the step (iii) ⇒ (ii) of the
proof of Theorem 1.4(b), and the proof of Theorem 1.4(c); in Section 6 the first paragraph, Lemmas 6.1 and 6.2; Sections 7 and 8; Section 9 except for the edits below; in Section 1 Definition 1.2,
Question 1.3, Theorems 1.8, 1.9, 1.11 and Corollary 1.12.

Edits inside this text:
- Section 1: Definition 1.1 now defines "isthmus"; Theorem 1.4 has lost its old part (c); the last sentence of Proposition 1.10 is new ("In every occurrence of Θ the vertex that corresponds to v is of this kind") and replaces
  the conditional sentence on [Iva1, Question 12.4]; the proof in Section 9 already contained it and is unchanged.
- Section 4: a subsection heading; Lemma 4.2 is Lemma 3.2(i) of version 2 with a last sentence and its proof ("In particular, e_s is an isthmus of K"); the proof of (i) ⇔ (ii) ⇒ (iii) of Theorem 1.4(b) now refers to it.
- Section 6: the proof of the last statement of Theorem 1.6 is inserted before Lemma 6.2; Remark 6.3 is rewritten.
- Section 9: Figure 1(d) is now Figure 1(e) (three places); "Theorem 1.4(d)" is "Theorem 1.4(c)" (one place); two sentences that related Θ to cut edges are deleted.
- Section 10: first paragraph (what the theorems now say about the observations), items (i) and (ii) and the last paragraph shortened. No number is new; all numbers were in version 2.

## Code
- New: `cert_bulb.py`, `bulb_one_zero.txt`, `cert_bulb.txt`.
- `cert_theta.py`, `cert_theta_W.py`, `cert_tilings.py`, `cert_triangular_theta.py`, `constants.py` and the three programs in `numerics/`: only section and theorem numbers in
  comments and docstrings are changed (`git diff b80cef96 -- paper/skeleton-topology/code`). `cert_theta.py` (which uses `cert_theta_W.py`), `cert_tilings.py`, `cert_triangular_theta.py` and `constants.py` were run
  again on 22 December 2026; the outputs agree with the stored ones up to running times. The programs in `numerics/` were not run again.

# Version 3, revision 1 (22 December 2026, 02:45 PT), after the paper audits of version 3
Audited: `main.tex` md5 1e87f2c32cccc4dfd86e42ea29f9a6e8, 44 pp. Now: `main.tex` md5 73f2d6017759727cc1a5d3f179ec8906, 45 pp. No number of a section, statement, equation or figure changed; new are Remark 2.7 and the equations (2.10)–(2.12).

| Request | Place | Change |
|---|---|---|
| Audit 2, 1 | Section 1.8 | "smooth density" → "bounded density" |
| Audit 1, F1; audit 2, 2 | Proposition 2.4, Step 1 | uniform continuity "on compact subsets of D̄∖{a₀}" |
| Audit 1, F2; audit 2, 3 | Remark 2.3 | smoothness of p for infinite sums; (2.6) is linear in the density |
| Audit 1, F3; audit 2, 4 | Remark 5.7 | D is connected; its complement in the sphere is not |
| Audit 1, F4; audit 2, 5 | after Lemma 6.2; Section 12(1) | Lemma 6.2 is used: patches with a cut edge occur with positive probability; the cut edge of Figure 1(d) would be an isthmus |
| Audit 1, F5 | Section 1.4, references | reference [DJY26] |
| Audit 1, F6 | Section 2 (new Remark 2.7), Sections 1.4, 1.10, 12(3) | nonpositive curvature is sufficient; the question in Section 12(3) is replaced by the statement |
| Audit 2, 6 | Section 11.5 | ν(∂Δ) = 0 holds without changing Δ |
| Audit 2, 7 | Section 12(1) | "and Euler's formula" |
| Audit 2, Section 5 (`without_iva3.diff`) | Section 1.4, last sentence; Section 12(4) | the theorem on domains of the sphere is not cited |

Not adopted: the suggestions S1 and S2 of audit 1 (optional, no fix requested). An unused macro was deleted from the preamble.

# Version 3, revision 2 (19:35 PT, 22 December 2026): one credit

1. `main.tex`, line 152 (inserted)
```
A statement of the same kind is known for conditioned Brownian motion. If Brownian motion in a simply connected planar domain of finite area is killed at the boundary and conditioned to end at a given boundary point, then its expected lifetime increases when the starting point moves along a hyperbolic geodesic away from this point \cite[Theorem~2.1 and the remark after it]{GMV93}; there, too, the proof is an inequality for the Taylor coefficients of the derivative of the conformal map.
```
2. `main.tex`, line 1543 (inserted)
```
\bibitem[GMV93]{GMV93}
P.~S. Griffin, T.~R. McConnell and G. Verchota, \emph{Conditioned Brownian motion in simply connected planar domains}, Ann. Inst. H. Poincar\'e Probab. Statist. \textbf{29} (1993), no.~2, 229--249.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `173bb5a2ae4cf56fee2e2131e7e1ff82`, `main.pdf` md5 `1779adb5bca46643b714a15739a4d858`, 45 pages.
