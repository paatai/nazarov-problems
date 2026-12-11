# Paper audit 1, version 14 — `paper/reflectionless-products/` (N060)

Curated by Paata Ivanisvili

Auditor: paper auditor 1 (v14), 2026-12-11, 14:42–14:55 UTC. No git write command was run. Scratch: `code_audit1_v14/` (`diff_v13_v14.txt`,
`fixes.py`, build directories in `builddir.txt` and `fixbuilddir.txt`). I did not open `AUDIT_paper_2_v14.md` or the other auditor's scratch folder.

**Audited:** commit c7441e3a, `main.tex` md5 6f55c0d7f44a7d14016f5bf877cf6e06, `main.pdf` md5 8b433b0077a1686852a947dbe9928ebe (143 pp.), against v13 FINAL
(commit 27996dac, `main.tex` md5 c942d9e940f65881d2b9a9d24d8ebb3a), via `git diff 27996dac c7441e3a -- paper/reflectionless-products/main.tex` (13 hunks).
**Record used (md5 as listed in STATUS.md, all re-checked):** `targets/ROLES.md` 75d172d3…, `constructor_P.md` f4a811a5…, `audit_hostile_P.md` aa8a79af…,
`blind_reconstruction_P.md` ba86921a…, `blind_statements_P.md` 4d56cc0e…, `AUDIT.md` 23616e44… (coordinator's verdict, sixteenth pass).

## Verdict: PASS WITH FIXES

The mathematics of Section 21 is correct and matches the verified record. The mandatory scope fix F5.1 is applied correctly everywhere. The build is clean
and byte-identical to the committed PDF, and the formalities are unchanged. One marker issue needs fixing: the product-measure sentence of Corollary 21.7
was checked by the hostile audit only, because the blind statements contain no product-measure clause. It is unmarked, and §1.13 says that both checks
confirmed it. Three exact replacements (R1–R3) fix this. They change no mathematics.

## (e) Build

I built in a fresh directory `/tmp/refl_v14_audit1_2464951_1797000155/` with a copy of `main.tex`. Each of the four passes was
`SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex`, and all four exited with 0.
The log has 0 errors (`^!`) and 0 warnings; the only match of "warning" is the package line `infwarerr`. There are 0 overfull or underfull boxes,
0 undefined or multiply defined references and 0 `??` in `pdftotext`. The PDF has 143 pages. Its md5 is **8b433b0077a1686852a947dbe9928ebe**,
identical to the committed `main.pdf`. `pdfinfo` gives Author "Curated by Paata Ivanisvili", the full title, and creation date 2026-12-09 04:40 UTC.

## (d) Formalities

No diff hunk touches lines 1–67 or the end matter. Title (l. 62), `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (l. 64),
`pdfauthor={Curated by Paata Ivanisvili}` (l. 5): unchanged. The acknowledgment "This work was done with Grok Bot and Cursor agents." occurs exactly once
(l. 4479, unnumbered `\subsection*{Acknowledgments}`). There are no URLs other than doi.org links (no `\url`, no other `http`), no e-mail addresses, and no
company or model names apart from the acknowledgment sentence. PASS.

## (a) Proofs of Section 21 against the record

- **Setting.** b is chosen first and then a < x − 1 − M₀; M₀ and m_Ω do not depend on a (hostile §1). By Prop. 20.10, α > a. F = W^Ω − c is continuous and
  strictly decreasing, and U_Ω′ = −F. OK.
- **Lemma 21.1.** (a) P is strictly convex on [a,α]: V_β(·−y) is convex on (−∞,y] for y ≥ α, and U_Ω′ = −F is strictly increasing. Also P(α) = ℓ ≤ P.
  Together these give P′ < 0 on [a,α), and δ_ε > 0. (b) Monotone convergence and μ_eq({α}) = 0 give Π(α) ≤ F(α), and the bound
  μ_eq([α,α+h]) ≤ h^βΠ(α) follows. This matches constructor (4.1)–(4.2), P.4, hostile §§4–5 and blind R1(ii). Correct.
- **Proposition 21.2.**
  - limsup q₁ ≤ α by `lem:windoweq`(d) (uniform convergence on compact subsets, checked).
  - Force balance (21.3): f_i ≤ c for q_i < b, the internal pairs cancel, and k(q_i − q_l) = −(q_l − q_i)^{−β}.
  - Splitting by φ_s: q_l − q_i > ε/2 whenever q_l ≥ α − ε/2. The family {φ_s} is precompact (Arzelà–Ascoli), so the weak convergence is uniform on it.
  - Integrating in t and applying the portmanteau theorem on [a, α − ε/2] gives the contradiction.
  - The uniformity bound max(…) ≤ |R_n(u′) − Q(u′)| + (Q(u′) − α) + |α − q₁| holds.
  - All of this matches constructor P.3 and hostile §4; the "one vanishing straggler" case is covered, because the inequality is per unit mass.
- **Lemma 21.4.** I recomputed the near bound 2s^{1−β}/(1−β), the far bound 2^β(y − c)^{−β}, dominated convergence, and the mirror case c₀ = L₀. Both
  one-sided identities are proved, as the audit noted (§6). Correct.
- **Proposition 21.5.**
  - (i) σ-harmonicity of μ̃ on U: P = ℓ on U gives k∗μ_eq = c − W^Ω a.e. there.
  - (ii) Only the first two paragraphs of the proof of `lem:dirichlet` are used, and they do not use (H1) (hostile §7 re-checked them line by line).
  - (iii) R₀ ≤ Π(α) < ∞ and L₀ < ∞, so Lemma 21.4 gives f_eq = h_O.
  - (iv) I re-derived the Poisson-kernel bounds 2c_βh^{−1}(t−α)^σ(y−α−h)^{−σ} and c_βh^σ(t−α)^σ(y−α−h)^{−1−β}. The data are bounded on (α+h, α+2h) ⊂ (α, α′−h)
    and have restricted growth beyond. Correct.
  - Proposition 21.5 is unmarked, and that is consistent with the rules: the audit checked the proof in full, and the blind proved R2 by its own route
    (Poisson extension plus remainder). The precedent is `thm:onesidedgap` with `rem:blindR3`.
- **Theorem 21.6.**
  - Set-up: u₂ < m_Ω because s₂ ∈ S ∩ (b′+δ, b). C₀ < ∞ by Proposition 21.5. ε₀(h) → 0 follows from Proposition 21.2 by contradiction.
  - Step A: u″ < (u₂+m_Ω)/2 < u₃. The case s = 0 is handled through Q_eq(0) := α.
  - Step B: (1) J ⊂ 𝒰₀ for large n. The argument for cells on both sides of J is the audit's F5.2 bullet. (2) ε₀(2h_k) holds on 𝒰₀ ⊃ J. (3) C_* is replaced
    by C₀; entries below a and x_L = a are allowed. (4) The second alternative uses ν((−∞,a]) = 0.
  - Step C: `lem:atomid` is valid at every atom of (a,b). E_p ⊂ (a,b] for atoms with an empty interval on the right (p + e ≤ b, blind R4). For atoms with an
    empty interval on the left, the Tonelli bound applies. Recomputed: E ≤ 2Σw_p(2min{L,R} + M) + C₀²∬|t−τ|^{−β}, and Σ w_p min{L,R} ≤ 2(b−a)^{1−β}ν(Ω)C₀/(κ_β(1−β)).
  - r = min(x−a, b′−x). The sentence after the proof says that Step B rests on Lemmas 20.4 and 20.5 (F5.3 applied).
  - Matches constructor P.5, hostile §8 and blind R4. Correct.
- **Corollary 21.7.** Single atoms satisfy (H1) since k(0) = 0; otherwise Theorem 21.6 and Corollary 20.9 apply (its "conversely" clause). Correct. See (b)
  for the marker of the product sentence.
- **Corollary 21.8** (the blind's direct proof R5).
  - A single atom is self-similar only if it sits at p = 0, which is excluded. E_ν ⊂ {0}.
  - Theorem T*(i) also applies to the unbounded component (−∞,0); checked: it allows a = −∞. This gives κ > β from ν(D₀) > 0.
  - E(λ^{−j}B) = λ^{−j(2κ−β)}E(B). The near pairs lie in λ^{−j}(λ^{−2},λ]². The far pairs are at distance at least λ^{−j−1}(1 − λ^{−1}).
  - Correct. It does not use Theorem 21.6 or `cor:selfsimline`, as claimed. "So Theorem S holds without (H1)": Theorem S is stated for
    ν ≠ 0, κ > 0, which is never a multiple of δ₀. OK.
- **Remark 21.9.** (a) The general rule is the audit's F5.1 wording, and the list is ‡. (b) I checked all four exceptions against the paper's statements:
  - Converse of `lem:pointwise`: W = 0 on (0,∞), and t₊^{β/2−1}dt violates (H1) (log-divergent, scale-invariant energy).
  - Last line of `lem:HS` ("If ν satisfies (H1), then a = 0"): this measure has a = 1.
  - Remark V(b): ν is general there, W is Lebesgue-a.e. constant, and the measure is not of the form b t₊^{β/2}.
  - `lem:dirichlet` for a general σ-harmonic ν: (a) of that lemma would force O(t^σ) at the gap endpoint 0.

  I found no fifth statement in which (H1) is a hypothesis on a measure that is not k-reflectionless. In every other statement-environment that mentions (H1)
  without "reflectionless", (H1) is either a conclusion or an equivalence (`prop:FE`, `lem:geometric`, `lem:selfsim`, `lem:PLG`), or the
  environment lies in `sec:noH1`, where ν is k-reflectionless.
- **Remark 20.11 (`rem:edge`), rewritten.** It is accurate: the two reduced statements are Propositions 21.5 and 21.2.

## (b) Markers

- **Daggers removed from Lemmas 20.4 and 20.5 and Proposition 20.10: justified.** The hostile audit P re-read all three in full, in the form used (§8,
  "† inputs"). Blind P re-proved Proposition 20.10 completely in R1(i)–(ii): W_ν strictly decreasing on (−∞,x), c₀ > 0, the explicit M₀ bound, α > a, and
  P′ < 0. It re-proved Lemma 20.4 (i) and (ii) and Lemma 20.5 (a)–(d) in R4 Step 2. The coordinator's verdict records this. The v13 sentence in §1.13 about
  these lemmas stays, as history, and the v14 paragraph updates it ("as listed above").
- The markers kept are correct: `rem:blindR3` (Remark 20.7, †), the converse bound in Proposition 20.2(b) (†), the ‡ sentence after Corollary 20.9 (reworded), and the ‡
  list in Remark 21.9(a). Section 21 has no other marker. The audit's numerics are cited with \numerical in §1.13.
- **Issue (requires R1–R3): the product sentence of Corollary 21.7.** "By Theorem A, the second factor of every reflectionless product measure satisfies
  (H1)" is a statement added in pass 16.
  - `blind_statements_P.md` R4 contains no product-measure clause, and `blind_reconstruction_P.md` never mentions product measures or Theorem A. Its only
    matches are the folder name.
  - The hostile audit does state it (§11, l. 210).
  - So by the legend it was checked by one check, and it should carry \onepass. §1.13 currently says "Corollaries 21.7 and 21.8 were confirmed by both
    checks", which is inaccurate for this sentence.
  - The paper's practice since version 8 is uniform: every Theorem A product consequence not seen by both checks is marked (ll. 597, 601, 3486, 4155).
    In v14 the weaker product sentence after Corollary 20.9 is ‡, while the stronger one in Corollary 21.7 is unmarked.
  - The clause "or for the second factor of a reflectionless product measure" in Remark 21.9(a) inherits the qualification through the legend's sentence
    "Statements that rest on marked statements carry the same qualification", so it needs no edit. The abstract carries no markers, as in all versions.

## (c) Consistency and overclaiming

- **No sentence still calls (H1-loc) open.** The only remaining "open" sentence that mentions (H1-loc) is the historical one in the Section 22 intro ("were
  the open questions … after the tenth version"). That intro, §22's (H1-loc) paragraph, `rem:gaplawopen`, §1.9, §1.10, §1.12 and §17 all say
  it is solved (Theorem 21.6, Corollary 21.7). The legitimate open items remain: the full description, growth rates, equality in Theorems T and T* at A′
  gap endpoints, and the two-sided gap law for non-periodic measures.
- **Scope (F5.1).** Every sentence that drops (H1) is restricted to statements where (H1) is assumed for a k-reflectionless measure: abstract, §1.9 (both
  paragraphs), §1.10, §1.12, Remark 21.9, and §22 (l. 4346).
  - The four exceptions are named in §1.9, §1.10 and Remark 21.9(b), and §22 refers to them.
  - The v7 claims "Lemma `lem:dirichlet` holds without (H1)" (ll. 555, 557, `rem:dirichletH1free`) concern k-reflectionless ν (the remark
    uses Prop. FE). Remark 21.9(b) restricts the exception to "a general σ-harmonic measure". Consistent.
  - The abstract's "so it can be dropped from the statements above" refers only to statements about reflectionless measures. OK.
- **No overclaim.** The abstract, §1.10 and §1.12 keep "a full description … remains open". N060 stays PARTIAL, as in the coordinator's verdict. The
  §1.13 account of pass 16 (audit "valid with fixes", the three required fixes applied, the blind's five statements and its isolated packet) matches
  `audit_hostile_P.md`, `blind_statements_P.md`, `blind_reconstruction_P.md` and `AUDIT.md`. The only exception is the product clause, handled by R2.

## Required fixes (exact replacements in `main.tex`)

Each old string occurs **exactly once** (checked by `code_audit1_v14/fixes.py`, which asserts count = 1). The patched copy has `main.tex` md5
03c15c80d060288ca4c334c6a8026f53. I built it in a fresh `/tmp` directory with four passes and the same environment: all passes exit 0, 0 errors,
0 warnings, 0 boxes, no undefined references, no `??`, 143 pp.

**R1** (Corollary 21.7, `cor:H1all`, l. 4289)

old:
```
Every $k$-reflectionless measure $\nu$ satisfies \eqref{eq:H1}. By Theorem~\ref{thm:A}, the second factor of every reflectionless product measure $m_{d-1}\otimes\nu$ satisfies \eqref{eq:H1}.
```
new:
```
Every $k$-reflectionless measure $\nu$ satisfies \eqref{eq:H1}. \onepass\ By Theorem~\ref{thm:A}, the second factor of every reflectionless product measure $m_{d-1}\otimes\nu$ satisfies \eqref{eq:H1}.
```

**R2** (§1.13, "Results added in version 14")

old:
```
Theorem~\ref{thm:H1edge} and Corollaries~\ref{cor:H1all} and~\ref{cor:selfsimH1} were confirmed by both checks.
```
new:
```
Theorem~\ref{thm:H1edge} and Corollaries~\ref{cor:H1all} and~\ref{cor:selfsimH1} were confirmed by both checks, except the statement on product measures in Corollary~\ref{cor:H1all}, which the reconstruction was not given and which was checked by the audit only.
```

**R3** (§1.10, `subsec:eighthresults`, the paragraph on Section 21; same practice as the ‡ product sentence at l. 601 of that subsection)

old:
```
Hence every $k$-reflectionless measure satisfies \eqref{eq:H1}, and so does the second factor of every reflectionless product measure (Corollary~\ref{cor:H1all}).
```
new:
```
Hence every $k$-reflectionless measure satisfies \eqref{eq:H1}, and, \onepass\ by Theorem~\ref{thm:A}, so does the second factor of every reflectionless product measure (Corollary~\ref{cor:H1all}).
```

## Optional remarks (not required; no error)

- O1. §1.5, after Theorem S: "So Theorem S covers … ; it does not cover, for κ ≥ β, restrictions with a density comparable to |t−t₀|^{−γ}". This is now
  vacuous: such measures violate (H1), so by Corollary 21.7 they are not k-reflectionless. It is an understatement, not an overclaim.
- O2. Problem 1 discussion (ll. 1450, 4328): "only under (H1) (`lem:pointwise`)" and "Without (H1), `lem:pointwise` … is not available" describe the proofs, as the
  writer notes (STATUS item 4). A clause "(which every $k$-reflectionless measure satisfies, Corollary~\ref{cor:H1all})" would help readers.
- O3. Abstract: "Some of these measures also satisfy the local integrability condition" is an understatement (STATUS item 5). It is true and harmless.

## Confirmation of revision 1

Checked 2026-12-11, 14:54–14:57 UTC. Commit b5229a82: `main.tex` md5 49d68b493ea3774895ab0252c0a82914, `main.pdf` md5 66a89c0da370f3e2b39c786e0eef054b. Both
files in the working tree are identical to the committed ones. The other auditor's report was not opened. No git write command was run.

**Verdict: PASS.**

- **The five changes, byte for byte.** I took the v14 draft `main.tex` (c7441e3a), applied R1–R3 verbatim with `code_audit1_v14/fixes.py` (each old
  string occurs once), and then applied Fix 1 and Fix 2 as stated in the request (each old string occurs once). The result has md5 49d68b49… and is
  **byte-identical** to the committed `main.tex`. So revision 1 consists of exactly these five replacements and nothing else; `git diff` shows 4 changed
  lines, because R2 and Fix 2 sit in the same paragraph.
- **R1–R3.** Applied verbatim: the \onepass\ marker on the product sentence of Corollary 21.7 (`cor:H1all`), the §1.13 exception, and the §1.10 marker.
- **Fix 1** (the end of the proof of Corollary 21.8, `cor:selfsimH1`): `$E((-1,1))\le E((0,1])<\infty$` is correct. Since ν((−1,0]) = 0,
  E((−1,1)) = E((0,1)). This is at most E((0,1]), with strict inequality when 1 is an atom, so the old equality was wrong in general. The conclusion
  E((−1,1)) < ∞, that is, (H1-loc) at 0 with r = 1, is unchanged.
- **Fix 2** (§1.13, version-14 paragraph): accurate. `blind_reconstruction_P.md` (l. 22) lists `targets/ROLES.md` (the description of its role) among
  the files it read. It reports that it did not open `constructor_N.md`, `constructor_O.md`, `blind_reconstruction_N.md` or `blind_reconstruction_O.md`
  ("allowed, not needed"). These are the write-ups and the blind reconstructions of the fourteenth and fifteenth passes, which "the earlier passes"
  refers to here, in the same sense as the accepted v13 sentence.
- **Clean build.** Fresh `/tmp/refl_v14r1_audit1_1797000882/`, four passes of `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1 nice -n 10 pdflatex
  -interaction=nonstopmode -halt-on-error main.tex`. All passes exit with 0. There are 0 errors and 0 warnings (only the package line `infwarerr`
  matches), 0 overfull or underfull boxes, 0 undefined or multiply defined references, and 0 `??` in `pdftotext`. The PDF has 143 pages and `pdfinfo`
  gives Author "Curated by Paata Ivanisvili". Its md5 is **66a89c0da370f3e2b39c786e0eef054b**, identical to the committed `main.pdf`.
- **Formalities.** Unchanged: no revision-1 change touches the title, author, `pdfauthor`, acknowledgment, URLs or names.
