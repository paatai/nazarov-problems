# Paper audit 1, version 12 — `paper/reflectionless-products/` (N060)

Curated by Paata Ivanisvili

Audited: version 12 draft, commit 21af638f; `main.tex` md5 f674fc416f46f33d4483db0cb9049c93 (4223 lines), `main.pdf` md5
335171d8604b97236e42e518081b8b0d (131 pp.); compared with version 11 FINAL (commit 21a17d1f) by `git diff 21a17d1f 21af638f -- main.tex`
(saved as `code_audit1_v12/diff_v11_v12.txt`: 308 insertions, 13 deletions). Record used: `targets/reflectionless-products/constructor_N.md`
(65140185…), `audit_hostile_N.md` (3e34aa4e…), `blind_reconstruction_N.md` (b593249c…), `blind_statements_N.md` (c97f3e88…), `AUDIT.md`
(6e2b4e98…, "Coordinator's verdict, fourteenth pass"), `targets/ROLES.md` (75d172d3…); all md5s agree with `STATUS.md`. Not opened:
`AUDIT_paper_2_v12.md`, the other auditor's scratch folder. No git write command was run.

## Verdict: PASS WITH FIXES

There is no mathematical error in Section 19. I re-derived every proof in it line by line (details in §3). The markers are right. The
build is clean and reproduces the committed PDF byte for byte. The Hörmander citation `\cite[\S18.1]{Ho}` is correct. I checked it
against the text of the book.

One sentence is false and must be changed (R1). The remark after Corollary 19.14 (`cor:H1atoms`) says that at a point of A′ that ν
charges on one side only "we have no such reduction". But Theorem 19.12 (`thm:densitywindow`, two-pass) needs mass of ν in (a,a′) and in
(b′,b]. It does not need mass near the point. So it bounds the density of ν_na near every point x with ν((−∞,x))>0 and ν((x,∞))>0,
including one-sided points of A′, for example an endpoint of a bounded gap at which atoms accumulate from the support side. The proof of
Corollary 19.14 then applies at such a point. Only the endpoints of the closed convex hull of supp ν are not covered (proof in §2). The
minimal fix R1 removes the false clause and adds no claim. The recommended alternative O1–O3 states the strengthening with ‡.

## 1. Required fix (exact; the old string occurs exactly once in `main.tex`, checked)

**R1** (the paragraph after Corollary `cor:H1atoms`, line 3913).

Old:
```
At a point of $A'$ that $\nu$ charges on one side only, Theorem~\ref{thm:noSC} gives no bound for the density, and we have no such reduction.
```
New:
```
At a point of $A'$ that $\nu$ charges on one side only, Corollary~\ref{cor:H1atoms} does not apply as stated.
```

R1 is the minimal correction. The recommended alternative is O1 together with O2 and O3 below: replace the same old string by the
strengthening, marked ‡, and update the two places that depend on it. If O1 is used instead of R1, then O2 and O3 are also needed.
Otherwise the (H1-loc) paragraph of Section 20 and §1.13 would be inconsistent with the new sentence.

## 2. Why the clause in R1 is false

Let ν be k-reflectionless and not a single atom, and let x satisfy ν((−∞,x))>0 and ν((x,∞))>0. Choose y<x<z in supp ν, a′∈(y,x) and
b′∈(x,z). By Lemma 19.1(a), choose a good window (a,b] with a<y and b>z. Then ν((a,a′))>0, because (a,a′) is an open neighbourhood of
y∈supp ν. Likewise ν((b′,b])>0. Theorem 19.12 gives ν_na ≤ C m_1 on (a′,b′), which is a neighbourhood of x.

Nothing in the proof of Theorem 19.12 uses mass near x:
- Step 1 uses only Lemma 19.11(d).
- Step 2 is global.
- Step 3 uses only u₁ = F_Ω(a′−δ) > 0 and u₂ = F_Ω(b′+δ) < m_Ω.
- Step 4 is weak convergence.

The proof of Corollary 19.14 needs only such a neighbourhood. So, at every point of A′ other than inf supp ν and sup supp ν, (H1) near
x is equivalent to the local finiteness of the atom–atom energy. This includes the one-sided points of A′ that are endpoints of bounded
gaps, for example the points in the last question of §1.12 when the gap is bounded.

Theorem 19.13 as stated, "bounded near two-sided points", is true but weaker than what Theorem 19.12 gives: the density is locally
bounded on the open interval (inf supp ν, sup supp ν). I do not propose to change the statement of Theorem 19.13 (O1 records the
consequence in the remark). Neither check of the fourteenth pass and neither statement R6(a)/R6(b) of the blind packet stated the
stronger form, so it must carry ‡.

## 3. Checks performed

### (a) Proofs of Section 19 against the verified record

- **Lemma 19.1** (`lem:goodwindow`).
  - The dyadic-shell bound ∑h_{j+1}^{−β}·Mh_j = 2^βM∑h_j^{1−β}, and ν({e}) ≤ Mh → 0.
  - [Ma, Thm 2.12] (D(ν,m₁,x) exists and is finite for m₁-a.e. x) gives the density of good endpoints.
  - (b): domination near a and b by admissibility. Far away, |κ(t,τ)| ≤ β|t|(|τ|/2)^{−1−β}, since |t| ≤ R/2 ≤ |τ|/2. Here κ is that
    of `eq:WOmega`, and the constant term cancels in differences.
  - (W^Ω)′ = −∫ψ(t−τ)dν, since k′ = −ψ off 0.
  - Strict decrease follows from the monotonicity of k on each half-line. ν(ℝ∖[a,b]) > 0 by Theorem F and the standing assumption.
- **Lemma 19.2** (`lem:windowstraddle`).
  - The pairing formula is absolutely convergent (B_Ω ≤ (b−a)^{1−β}m_Ω²).
  - (i) follows from g=1. (ii) follows from g=t and Tonelli, and from g=∫φ, which gives X_Ω(p) = ∫_{(p,b]}(c−W^Ω)dν = Z_Ω(p+) a.e.
  - (iii) Fatou. I checked the indicator limits: 1_{y<p_n<x} → 1_{y<p≤x} for p_n↑p, and → 1_{y≤p<x} for p_n↓p. Z_Ω(p_n) → Z_Ω(p),
    respectively Z_Ω(p+), by dominated convergence.
- **Theorem 19.4** (`thm:windowmin`).
  - Step 2: φ′(0+) = (x−y)^{1−β} − (x−y)^{−β}(T(x)−T(y)). Monotone convergence applies to the decreasing quotients, bounded above by
    φ(1)−φ(0).
  - Step 3: T(x)−T(y) = j^−(x) + μ_T((y,x)) + j^+(y). The atom terms combine via X^−(p) − X(p) = ν({p})∫_{y<p}(p−y)^{−β}dν(y), and
    similarly for X^+. The telescoping μ_T^c((x,b)) + ∑_{x<p<b} j^− + ∑_{x≤p<b} j^+ = T(b−) − T(x) holds.
  - Step 4 cancels exactly by Lemma 19.2(ii).
  - Step 5 (midpoint equality a.e., strict convexity of U_Ω) is correct.
  - The hypothesis ν ≠ 0, not a single atom, is the standing assumption of the section. This is the blind's remark "R1 needs ν ≠ 0", and
    §1.13 records it.
- **Proposition 19.5** (`prop:windowdiscrete`).
  - (a) Strict convexity on K_N, the block-splitting gain δ^{1−β} against the cost O(δ), and the signs of the KKT conditions.
  - (b) The maximum principle at max D: f_s(ρ) < f_s(q) ≤ c.
  - (c) Includes the blind's correction (the uniform hypothesis ∑_{j≤n}(|J_j^{(n)}|−w_j) → 0). I checked:
    - Q_n → Q in measure (the bad set is contained in the excess set plus a pointwise-null set);
    - Helly;
    - R is constant on J_j;
    - the monotonicity of S, including the atom/non-atom comparisons;
    - S∘Q = R off ∪∂J_j;
    - the identification via Theorem 19.4;
    - the limits of the atom particles.
  - The remark after the proposition matches blind R2(c) (`blind_reconstruction_N.md`, l. 56).
- **Theorem 19.8** (`thm:HMwindow`).
  - L is positive definite, since C_{σG} > 0 because λ ≠ 0. The homogeneous system forces η = 0.
  - The ratio monotonicity was recomputed in cases (i)–(iii), including ρ_G strictly between the values at the particles right of i+1
    and those left of i, via the bounds on h(x) for x ≥ b and x ≤ a.
  - The two-row lemma.
  - Base point: η⁰_r = −g(q_{r+1})/(g(q_r)+g(q_{r+1})) and η⁰_{r+1} = g(q_r)/(g(q_r)+g(q_{r+1})). The criterion for η⁰_N > 0 is
    equivalent to g(q_{r+1})/g(q_r) < R(q_N)^{−1}, and the averaging argument proves it.
  - Continuation: both-harmonic case; neighbour of r or r+1, including r = 1 (neighbour G) and r+1 = N.
  - Fix F2 is applied: there is no "reversed list".
- **Theorem 19.9** (`thm:mergewindow`, blind R4 route; `blind_reconstruction_N.md` l. 95–97).
  - λ_ε is admissible for Theorem 19.8. U_ε″ = g_{λ_ε} by Lemma 19.1(b). U_ε′(a+) = −∞ and U_ε′(b−) = +∞.
  - The Hessian equals L. The IFT system is exactly (19.7).
  - A_t is Hausdorff-continuous, so q^ε is continuous at t = 0, and A_0 corresponds to K_{N−1}.
  - The gap derivatives η_{σ+1} − η_σ < 0 for σ, σ+1 ∉ {r, r+1}.
  - J^ε → J uniformly (bound 2ε(b−a)^{1−β}/(1−β)), and the unique minimizers converge.
  - Block merging keeps N ≥ 3.
- **Lemma 19.11** (`lem:windoweq`).
  - (a) Uniqueness by convexity along quantile interpolation (blind R5). I recomputed from scratch the energy change for moving ε from
    an atom w δ_p, with error term ε·o(δ^{1−β}) uniform in ε: both regions |y−p| < 2δ and ≥ 2δ, and the split at η. This matches fix
    F1 (`audit_hostile_N.md` §5).
  - (b) The first variation m_ΩP(x) − ∫P dμ_eq ≥ 0. P is strictly convex across a putative gap, so the support is an interval.
    Q_eq is continuous and strictly increasing, with values in (α,α′).
  - (c) k̂(ξ) = −2iΓ(1−β)cos(πβ/2) sign ξ |ξ|^{β−1}. I checked this via ∫₀^∞u^{−β}sin u du = Γ(1−β)sin(π(1−β)/2).
    - θk̂μ̂ is integrable with compact support.
    - (1−θ)k̂ ∈ S^{β−1} is elliptic.
    - k∗μ_eq = c − W^Ω on (α,α′).
  - (d) Subsequences, uniqueness, and the locally uniform convergence of monotone functions to a continuous limit.
- **Standard partitions.**
  - Excess per atom cell < 2m_n, and ∑ ≤ 2nm_n ≤ 1/n.
  - The splitting into [m_n, 2m_n] is possible, also for the atom cells (|J_j^{(n)}| ≥ w_j ≥ 2m_n).
  - There are at most n+1 runs.
  - Edge case: optional O5.
- **Theorem 19.12** (write-up's run-stretching proof).
  - The choice of δ.
  - U ⊂ (0,m_Ω), and (u′,u″) ⊂ U.
  - ε(h) → 0 follows from Lemma 19.11(d) by contradiction.
  - Step 2: the unit cells of P_n are cells of every intermediate partition, and no merging pair lies inside a run.
  - Step 3: Q(u′) ≤ a′−δ and Q(u″) ≥ b′+δ. The inequality Q_eq(s′) − Q_eq(s) ≤ q_{i_k} − q_{i_1} + 2ε_n. The mass identity
    s′ − s = μ_eq([Q_eq(s), Q_eq(s′)]). Disjointness: different runs in one component are separated by an atom particle.
  - Step 4: the atom cells converge weakly to ν_at|_Ω (the excess → 0, ∑_{j>n}w_j → 0, dominated convergence). Then the portmanteau
    theorem for open G, and outer regularity.
- **Theorem 19.13** (`thm:noSC`). The countability of Y (one rational per empty side), ν_na(Y) = 0, the windows, and Lindelöf.
- **Corollary 19.14** (`cor:H1atoms`). The na⊗na part, the mixed part (≤ 2Cν(I)·2|I|^{1−β}/(1−β)), the diagonal (k(0) = 0), and the
  atom pairs.
- **Corollary 19.15 ‡** (`cor:productnoSC`). Theorem A, m_{d−1}⊗δ_a = 𝓗^{d−1}|_{ℝ^{d−1}×{a}}, and rigid motions: correct.
- **† remarks.**
  - 19.6: T(K) ⊂ K. The joint integration is per F6.
  - 19.10: |(W^Ω)′(s)| ≤ C(dist(s,{a,b})^{−β} + 1), recomputed from the finite upper density by integration by parts. "Only
    detachments" is the audit's §2.10 and §3.
  - 19.16(b): the Frostman bound at a median point, ν_na(I)²/4·|I|^{−β} ≤ X_Ω(p) ≤ sup Z_Ω.
  - 19.16(a) matches blind R6 and R5(c).

### (b) Markers

- **Unmarked (two-pass, per the coordinator's verdict):** Lemmas 19.1 and 19.2, Theorem 19.4, Proposition 19.5, Theorems 19.8 and 19.9,
  Lemma 19.11, Theorems 19.12 and 19.13, Corollary 19.14.
- **†:** Remark 19.6 (N.2); Remark 19.10 (write-up route of N.6′ and N.5′, with \numerical); Remark 19.16(a) (the blind's routes); and
  Remark 19.16(b) (N.4, N.5′, N.11).
- **‡:** Corollary 19.15 and its sentence in §1.10.
- The overview sentence in the first paragraph of §1 (l. 89) and the abstract carry no markers, as in all earlier versions.
- §1.13 "Results added in version 12" agrees with the record:
  - the audit's checks, numerics and fixes F1, F2 and F6 (F3, F4 and F5 concern parts that are not reproduced);
  - the seven blind statements R1–R7, the blind's file list and black boxes (`blind_reconstruction_N.md` l. 19–21), and the R2(c)
    correction;
  - ν ≠ 0;
  - the routes used: R4 for Theorem 19.9, R5 for the uniqueness in Lemma 19.11(a).

### (c) Consistency and stale sentences

- **Singular and mixing questions answered for all measures:**
  - abstract (last two sentences);
  - §1 overview; §1.10; §1.12 (the twelfth-version sentence; the old clause is removed);
  - Remark `rem:gaplawopen`; Section 18 intro;
  - the sentence after Corollary `cor:H1locperiodic` (now vacuous);
  - Section 20: the intro, the (H1-loc) paragraph, the ninth-version paragraph, and the discussion after Problem `prob:mixed`.
- **(H1-loc) open for non-periodic measures:** stated in §1.10, §1.12, `rem:gaplawopen`, Section 18 intro and Section 20. N060 is
  described as partial ("We do not give such a description, and the problem remains open").
- **Stale-sentence scan.**
  - I grepped every occurrence of "singular", "remain(s) open", "We do not know", "thirteen passes" and "question of the singular part".
    No sentence states the singular question as open.
  - The only inaccurate sentence is the one in R1. The (H1-loc) paragraph of Section 20 says "not covered by this reduction". This is
    literally true of Corollary 19.14 as stated, and O2 updates it if O1 is adopted.
  - l. 487 ("ν|_{A′} carries the singular continuous part") is true but now vacuous; optional O6.

### (d) The citation of Hörmander, vol. III

The text of the Classics reprint was found through a web search and read outside the repository; nothing was saved in the repository.
- Its table of contents: Chapter XVIII, "18.1. The Basic Calculus", pp. 65–96, then "18.2. Conormal Distributions", p. 96.
- **Theorem 18.1.24** (quoted there): "If A ∈ Ψ^m is properly supported and elliptic … then one can find B ∈ Ψ^{−m} properly supported such
  that BA − I ∈ Ψ^{−∞}, AB − I ∈ Ψ^{−∞}. One calls B a parametrix for A."
- **Theorem 18.1.16:** the kernel of a(x,D) has wave front set in the conormal bundle of the diagonal. So the kernel is smooth off the
  diagonal, which gives pseudolocality.
- After Definition 18.1.25, with Theorem 18.1.9 (iii)⇔(iv), ellipticity is equivalent to |a| ≥ c|ξ|^m for large |ξ|.
- **Proposition 18.1.22** (properly supported part plus a C^∞ kernel) covers the multiplier a(D) on 𝓔′.

So `\cite[\S18.1]{Ho}` is correct. The italic statement in §19.4 has exactly the right hypotheses: an x-independent symbol in S^m_{1,0},
elliptic, u ∈ 𝓔′. It also follows directly: with b = (1−θ′)/a ∈ S^{−m}, u = b(D)(a(D)u) + r(D)u, where r = θ′ ∈ C_c^∞, and b(D) is
pseudolocal on 𝓢′. The bibliography entry (Classics in Mathematics, 2007, a reprint of the 1994 edition) is consistent. Optional
pinpoint: O4.

### (e) Formalities

- `\title`, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}` and the acknowledgment line
  "This work was done with Grok Bot and Cursor agents." are byte-identical to v11. I compared the grep output against
  `git show 21a17d1f`.
- The acknowledgment sentence occurs once (l. 4100). an AI assistant and an AI assistant are named nowhere else.
- No company or model names: grep for the usual names returned nothing.
- URLs: only `https://doi.org/` (30 occurrences); the arXiv identifier of [NVY] is plain text.
- No `@` outside comments.
- pdfinfo: Title is correct; Author is "Curated by Paata Ivanisvili".

### (f) Clean build

The source is `git show 21af638f:…/main.tex` in the fresh directory `/tmp/refl_v12_audit1_120405`. I ran four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`.
- All four passes exited with 0.
- 0 errors (`^!`).
- 0 warnings: the only match of "warning" is the package line `infwarerr`; the 5 matches of "rerun" are `rerunfilecheck` info lines.
- 0 overfull and 0 underfull boxes.
- No undefined or multiply defined references.
- `pdftotext`: 0 occurrences of `??`.
- 131 pages.
- **md5 335171d8604b97236e42e518081b8b0d, identical to the committed `main.pdf`.**

Scratch builds with the fixes applied: see §5.

## 4. Optional suggestions (exact; each old string occurs exactly once, checked)

**O1** (recommended, instead of R1; with O2 and O3). Replace the old string of R1 by:
```
\newinpaper\ The reduction also holds at a point $x\in A'$ that $\nu$ charges on one side only, provided $\nu((-\infty,x))>0$ and $\nu((x,\infty))>0$. Indeed, Theorem~\ref{thm:densitywindow} needs mass of $\nu$ in $(a,a')$ and in $(b',b]$, not near $x$: for $y<x<z$ in $\supp\nu$, $a'\in(y,x)$, $b'\in(x,z)$ and a good window $(a,b]$ with $a<y$ and $b>z$, it gives $\nu_{\rm na}\le C\,m_1$ on $(a',b')$, and the proof of Corollary~\ref{cor:H1atoms} applies. Only the endpoints of the smallest closed interval that contains $\supp\nu$ are not covered.
```

**O2** (with O1; the (H1-loc) paragraph of Section 20).

Old:
```
; a point of $A'$ that $\nu$ charges on one side only is not covered by this reduction.
```
New:
```
; by \newinpaper\ the remark after Corollary~\ref{cor:H1atoms}, the same holds at every point $x\in A'$ with $\nu((-\infty,x))>0$ and $\nu((x,\infty))>0$, so only the endpoints of the smallest closed interval that contains $\supp\nu$ are not covered.
```

**O3** (with O1; §1.13).

Old:
```
Corollary~\ref{cor:productnoSC}, the consequence in $\R^d$ by Theorem~\ref{thm:A}, and the corresponding sentences in the introduction were added in writing; neither check saw them.
```
New:
```
Corollary~\ref{cor:productnoSC}, the consequence in $\R^d$ by Theorem~\ref{thm:A}, the corresponding sentences in the introduction, and the extension of the reduction of (H1-loc) to points of $A'$ that $\nu$ charges on one side only (after Corollary~\ref{cor:H1atoms}) were added in writing; neither check saw them.
```

**O4** (pinpoint the citation, §19.4).

Old:
```
\cite[\S18.1]{Ho}. \emph{Let
```
New:
```
\cite[\S18.1, Theorems~18.1.16 and~18.1.24]{Ho}. \emph{Let
```

**O5** (standard partitions). If Ω contains no atom and m_n > m_Ω, the single interval (0,m_Ω) can be neither split nor joined to an atom
cell. This is harmless, since only large n matter.

Old:
```
\frac12\min\{n^{-2},w_1,\dots,w_n\}
```
New:
```
\frac12\min\{n^{-2},m_\Omega,w_1,\dots,w_n\}
```

**O6** (l. 487, a pointer).

Old:
```
and $\nu|_{A'}$ carries the singular continuous part of $\nu$ and vanishes if $A'$ is countable
```
New:
```
and $\nu|_{A'}$ carries the singular continuous part of $\nu$, which is zero by Theorem~\ref{thm:noSC}, and vanishes if $A'$ is countable
```

**O7** (§1.11). As written, the last clause reads as a global linear bound, which is not proved.

Old:
```
so the non-atomic mass of $\nu$ in an interval is at most a constant times its length.
```
New:
```
so, near every point that $\nu$ charges on both sides, the non-atomic mass of $\nu$ in an interval is at most a constant times its length.
```

## 5. Scratch builds with the fixes

The script `code_audit1_v12/apply_fixes.py` asserts that each old string occurs exactly once and then applies the fixes:
- variant "required": R1 only, built in `/tmp/refl_v12_audit1_fix_required`;
- variant "optional": O1–O7, built in `/tmp/refl_v12_audit1_fix_optional`.

Each was built with four passes, with the same command and environment as above.

| variant | 4 passes | errors | warnings | over/underfull | undefined refs | `??` | pages | md5 of PDF |
|---|---|---|---|---|---|---|---|---|
| required (R1) | exit 0 ×4 | 0 | 0 | 0 | 0 | 0 | 131 | 240030e8df284e0deaceb240e4e8cac5 |
| optional (O1–O7) | exit 0 ×4 | 0 | 0 | 0 | 0 | 0 | 131 | 8b7e03389d39a600781f014dddea8766 |

In the optional build, the O1 paragraph renders with the (‡) marker, and the citation reads "[Ho, §18.1, Theorems 18.1.16 and 18.1.24]".
These md5s are those of my scratch builds; the writer's final PDF will differ if the wording differs.

## Confirmation of revision 1

**PASS.**

Revision 1 is commit a153e5a7: `main.tex` md5 6af926be8e866a36f2b8d4c1e621c530, `main.pdf` md5 240030e8df284e0deaceb240e4e8cac5, 131 pages.
I checked the working copy and `git show a153e5a7` and found the same md5s. The other auditor's report was not opened.

**The change.** `git diff 21af638f a153e5a7 -- main.tex` changes exactly one line, l. 3913, the paragraph after Corollary
`cor:H1atoms`. The revised `main.tex` is byte-identical (`cmp`) to my scratch copy `/tmp/refl_v12_audit1_fix_required/main.tex`. That copy
is 21af638f with R1 applied verbatim by `code_audit1_v12/apply_fixes.py`. So revision 1 is R1 verbatim and nothing else.
- The false clause is gone: "we have no such reduction" and "gives no bound for the density" each occur 0 times.
- The new sentence, "At a point of $A'$ that $\nu$ charges on one side only, Corollary~\ref{cor:H1atoms} does not apply as stated.", is
  true. In the PDF it reads "Corollary 19.14 does not apply as stated."
- The sentence is consistent with the (H1-loc) paragraph of Section 20 ("not covered by this reduction", which refers to Corollary 19.14 as
  stated).
- Not adopting O1–O3 is acceptable. They were optional. Without them the paper understates what Theorem 19.12 gives at one-sided points
  inside the hull of supp ν, but it states nothing false.

**Build.** The source was `git show a153e5a7:…/main.tex` in the fresh directory `/tmp/refl_v12_audit1_rev1_121850`. I ran four passes of
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`.
- All four passes exited with 0.
- 0 errors.
- 0 warnings: no "warning" line other than the package line `infwarerr`; the "rerun" lines are all `rerunfilecheck` lines.
- 0 overfull and 0 underfull boxes.
- No undefined or multiply defined references.
- `pdftotext`: 0 occurrences of `??`.
- 131 pages; `pdfinfo` Author "Curated by Paata Ivanisvili".
- **md5 240030e8df284e0deaceb240e4e8cac5, identical to the committed `main.pdf`** (and to my earlier scratch R1 build).

**Formalities.** `\title`, `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor` and the acknowledgment sentence are
byte-identical to v11. There are no URLs except doi.org.

**A note on §3(e) of this report.** One line there was reworded after submission for the naming rule. Its meaning is: "the names in the
acknowledgment sentence occur nowhere else in `main.tex`". This was checked, and it remains true for revision 1, since only l. 3913 changed.
