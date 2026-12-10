# Paper audit 1, version 6: `paper/reflectionless-products/` (N060)

Auditor: paper auditor 1 (sixth version).

**Audited files**
* `main.tex`, md5 `75687543f9021192f3158b7f7343d3bc` (commit `3579d589`, 2,613 lines).
* `main.pdf`, md5 `a8ac31079f5dcae30f5a81e14b99e198` (72 pages).
* `STATUS.md`, top section "Version 6" (file md5 `3e543d51c9e57313ac4ea716c47bb300`).
* The ten new files of `code/`. Their md5s agree with STATUS and with the source files in `code_F/`, `code_hostile_F/`,
  `code_blind_F/` and `code_blind_F2/`, byte for byte.

**Compared with**
* Version 5 FINAL: `git show 148e3a06:paper/reflectionless-products/main.tex`, md5 `ce1c6aa0f39aae3e04a93f6739b1ef55`. I read the
  whole diff between `148e3a06` and `3579d589`.
* The sixth-pass records in `targets/reflectionless-products/`, with md5s rechecked and equal to those listed in STATUS:
  * `constructor_F.md` (`4c3d5e23…`)
  * `audit_hostile_F.md` (`959e59e1…`)
  * `blind_statements_F.md` (`c433c9a7…`)
  * `blind_reconstruction_F.md` (`73ec1a28…`)
  * `blind_statements_F2.md` (`09e8765a…`)
  * `blind_reconstruction_F2.md` (`5cfbf7c3…`)
  * `AUDIT.md` (`67253bdd…`): "Coordinator's verdict, sixth pass" and "Coordinator's addendum".
* For the new references:
  * the Crossref records of `10.1016/j.anihpc.2016.10.004` and `10.5186/aasfm.2015.4055`;
  * the arXiv records of 1607.08660 and 1502.01483;
  * the text of arXiv:1502.01483v2.

  All downloads went to `/tmp` only.

**Rules followed**
* I did not open the other auditor's report or folder.
* I ran no git write command.
* Following the owner directive, I pursued no constants and made no computation beyond reproduction.

**Scripts** (in `code_audit1_v6/`)
* `argmin_psi_over_q.py`, with `argmin_psi_over_q_output.txt`. Item (q) says that min_r Ψ(r)/Q(r) is attained at r = g, but the
  stored outputs print only the minimum. This script reruns `check_window.py` and part A of `check_hostile_F.py` from the unchanged
  files in `code/`, adding one line in each that records where the minimum is attained. Nothing else is changed or added.
* `check_fixes.py`, with `check_fixes_output.txt`. It checks and applies the replacements proposed below and builds the result.
* I reran the five new scripts single-threaded in a fresh `/tmp` copy of `code/`. These reruns are not stored.

Line numbers refer to the audited `main.tex`, and the numbers of results to the fresh build.

## Verdict: PASS WITH FIXES

The mathematics of §1.8 and Section 13 is correct. So are the version 5 passages revised because of it, and every claim that a
version 5 statement is "vacuous" or "superseded". The verification record agrees with the sixth-pass records, and the markers
agree with that record. The hostile-audit fixes F1–F4 are applied. The two new references are correct in every detail. The build
is clean and byte-reproducible. All five new scripts reproduce their stored outputs.

I found no fatal, serious or moderate problem. The three required fixes are minor:

* **RF1** corrects a statement about what a constant depends on, in the §1.8 summary of the gap bound. For an atom at p ≠ 0, the
  constant C₁ involves the field value of the translated measure, not c.
* **RF2** corrects what the margins quoted for `check_window_thmJ.py` are margins of. They belong to a signed inequality, which here is
  stronger than Lemma 13.2(b).
* **RF3** gives the blind reconstruction's access disclosure in the scope the blind itself stated.

## Required fixes (all minor)

**How the replacements were checked.** `check_fixes.py` verified that each Old string occurs exactly once in `main.tex` and that no
New string occurs there. It applied RF1–RF3 in order to a copy of `main.tex`, then added the optional replacements O1–O4 on top. It
built the unpatched file, the copy with RF1–RF3, and the copy with all replacements, each with four pdflatex passes in a fresh
`/tmp` directory. Each of the three builds gave: 0 errors, 0 warnings, 0 undefined references, 0 overfull or underfull boxes, no
`??` in the text, 72 pages, author "Curated by Paata Ivanisvili", and the acknowledgment sentence exactly once.

**RF1 (mathematics, dependence of a constant; §1.8, line 477).**

*The claim.* The summary of Remark 13.10 says that for an atom of weight w at p, "C₁ depends only on β, c and ν outside
[p−½,p+½]". By the convention of §1.8 (line 439), c is the value of the field of ν on its support.

*Why it fails.* Remark 13.10 is stated and proved for an atom at 0, and an atom at p is reduced to that case by a translation. A
translation changes the field constant:

  W_{ν(·+p)}(t) = W_ν(t+p) + κ(p),  where κ(p) = ∫[k(−τ)1_{|τ|>1} − k(p−τ)1_{|τ−p|>1}]dν(τ).

So the constant of Remark 13.10 for this atom is |c+κ(p)| + C_F(ν(·+p)). When |p| > ½, κ(p) involves ν on [p−½,p+½] ∩ {|τ|>1}. When
|p| > 1, this includes the term w·k(−p) of the atom itself.

*Example.* The measure of Theorem C with δ = ¼ has c = 0 (`check_window_output.txt`). The translate that moves its atom 5/4 to 0 has
field value W(0) = b·k(−½) = −2^β·b ≠ 0 on its support. So for this atom the constant is 2^β·b + C_F(ν(·+p)), not
|c| + C_F(ν(·+p)).

*Supporting evidence.* The paper itself relies on this effect: item (q) and Remark 13.12 test translates of measures of Theorem C,
"for which c ≠ 0".

*What is correct.* The sentence is correct for |p| ≤ ½. Remark 13.10 itself, for an atom at 0, is correct.

- Old: `and $C_1$ depends only on $\beta$, $c$ and $\nu$ outside $[p-\frac12,p+\frac12]$ (Remark~\ref{rem:gapbound})`
- New: `and $C_1$ depends only on $\beta$, on $\nu$ outside $[p-\frac12,p+\frac12]$ and on the value on the support of the field of the translate of $\nu$ that moves $p$ to $0$ (Remark~\ref{rem:gapbound})`

**RF2 (numerical record; item (q), line 2510, `check_window_thmJ.py`).**

*The claim.* Item (q) says that "Lemma 13.2(b) holds on a grid of 20 points of (g,¼] with minimal margins between 1.20 and 13.3".

*What the script computes.*
* It sets `C1 = c + CF` with the signed c (line 71).
* It prints min_r[Ψ(r) − (r^{−β} − C1)] (lines 80–89). Its output labels this quantity `Psi(r) - (r^-b - c - C_F)`.

*Why the description is wrong.* In all six cases c < 0, with c between −4.51 and −16.77. So the inequality checked,
Ψ(r) ≥ wr^{−β} − c − C_F, is stronger than Lemma 13.2(b), whose constant is C₁ = |c| + C_F by (13.1). The margins of Lemma 13.2(b)
itself are larger by the constant 2|c|, which is 9.0 to 33.5 here. The numbers 1.20 and 13.3 are the margins of the stronger
inequality.

*Context.* STATUS ("Proof details new in the paper", item 2) records that the blind used the signed c + C_F; item (q) does not say
so. For `check_window_lattice.py`, c = 0 and the two forms agree. For `check_block_balance.py`, item (q) already states the constant
used.

- Old: `Lemma~\ref{lem:window}(b) holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$`
- New: `the inequality $\Psi(r)\ge wr^{-\beta}-c-C_F$, which implies Lemma~\ref{lem:window}(b) and is stronger here since $c<0$, holds on a grid of $20$ points of $(g,\frac14]$ with minimal margins between $1.20$ and $13.3$`

**RF3 (verification record, the blind's access disclosure; §1.11, line 506).**

*The claim.* §1.11 says that the first blind reconstruction "states that this happened after its own proofs had been derived".

*What the blind actually stated.* Its statement (`blind_reconstruction_F.md` §8, lines 301–302) is narrower: "This happened after
Lemma 1, Lemma 2 and the arguments of §3 and §5 had been derived". These are its proofs of R1 (Theorem IP) and R3 (the gap bound).
Not covered are its §4 (R2, the corollaries) and its §6 (the remarks used for Remark 13.7).

*The records.* The coordinator's record of the blind (`AUDIT.md`, lines 224–226) gives the same narrow scope. Only the paraphrase
in the verdict (line 230, "after its proofs were derived") is broader. Since §1.11 attributes the statement to the blind, it should
give the blind's scope.

*Effect.* None on the verification. The exposed lines outline the constructor's proof of the isolation theorem, and the
corollaries do not depend on them.

- Old: `it states that this happened after its own proofs had been derived and that nothing was taken from these lines.`
- New: `it states that this happened after its proofs of Theorem~\ref{thm:IP} and of the gap bound had been derived and that nothing was taken from these lines.`

## Optional suggestions (not required)

O1–O4 were checked and built together with the required fixes (see above).

1. **O1 (one-sided bounds rounded the wrong way; item (q), line 2510).** Three "at least/at most" bounds are rounded in the wrong
   direction:
   * The smallest margin printed in part C of `check_hostile_F_output.txt` is 33.998 (heavy-atom case, β = 0.5, W₀ = 0.2,
     N = 16), but the paper says "at least 34.0".
   * `check_window_output.txt` prints the self-interaction −7.11e-15 (β = 0.8, r = 0.25), but the paper says "at most 7.1·10⁻¹⁵".
   * Part A of the adversarial output prints 7.1e-15 to two digits only, so "at most 7.1·10⁻¹⁵" is not guaranteed there either.
   - O1a Old: `the margins in Lemma~\ref{lem:window}(b) are at least $34.0$` New: `the margins in Lemma~\ref{lem:window}(b) are at least $33.9$`
   - O1b Old: `the self-interaction of the window sums to at most $7.1\cdot10^{-15}$` New: `the self-interaction of the window sums to at most $7.2\cdot10^{-15}$`
   - O1c Old: `and the self-interaction sums to at most $7.1\cdot10^{-15}$` New: `and the self-interaction sums to at most $7.2\cdot10^{-15}$`
2. **O2 (after Corollary 13.8, line 2337).** "of slabs and half-spaces with continuous positive densities" leaves out the case
   int S = ℝ, in which ν = b·m₁ by Corollary M″.
   - Old: `of slabs and half-spaces with continuous positive densities on their interiors`
   - New: `of slabs and half-spaces, or of the whole space, with continuous positive densities on their interiors`
3. **O3 (credit; §1.11, line 506).** The introduction of Section 13 (line 2230) credits Remark 13.7(a) to the first blind
   reconstruction, but §1.11 cites Remark 13.7 as a whole. Part (b), which compares the proof with that of Proposition TH, is
   credited separately in §1.11 ("It also observed that the hypothesis of Proposition TH is never satisfied").
   - Old: `and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}) are used here`
   - New: `and its remarks on where the hypotheses enter (Remark~\ref{rem:IPhyp}(a)) are used here`
4. **O4 (what the blind was given; §1.11, line 506).** R2(a) of `blind_statements_F.md` contains "no atom lies in the interior of
   supp ν". It does not contain the second clause of the first statement of Corollary AC′, "the atoms of ν are exactly the isolated
   points of supp ν". That clause follows at once from R1, which the blind was given, so this is a precision point only.
   - Old: `the first statement of Corollary~\ref{cor:ACp} together with the conclusions of Theorem~\ref{thm:AC}`
   - New: `the absence of atoms in the interior of the support (Corollary~\ref{cor:ACp}) together with the conclusions of Theorem~\ref{thm:AC}`
5. **O5 (abstract; no change proposed).** The abstract states, without a qualifier, the ℝ^d forms of Theorem IP (‡) and of
   Corollaries M″ and V″ (†), and Corollary X″ (†). This follows the practice of version 5, whose abstract also stated † results
   unmarked, and each deduction is immediate. I checked every one of them: see A.6 and B.1 below.
6. **O6 (stored outputs; no change proposed).** The section headers in `check_hostile_F_output.txt` give "(about 1 min)" for part B,
   which runs in about 2 s. The quadrature warnings in that file contain absolute project paths. Both are harmless, and item (q)
   says that the file contains warnings.

## What I verified

### A. Mathematics of §1.8 and Section 13

1. **Setup (lines 2233–2241).** These lines set up m(r), R_r and Ψ as [0,∞]-valued Borel functions, by Tonelli.
   * For q ∈ [0,¼] and ½ < |τ| ≤ 2: |q−τ| ≥ ¼, so |k(q−τ)| ≤ 4^β, and |k(−τ)1_{|τ|>1}| ≤ 1.
   * For |τ| > 2, the mean value theorem gives a point ξ with |ξ| ≥ |τ|−¼ ≥ |τ|/2. With q ≤ ¼, the bound is β2^{β−1}|τ|^{−1−β}.

   Hence |F| ≤ C_F, with C_F as in (13.1). C_F depends only on β and on ν outside [−½,½].
2. **Lemma 13.2.**
   * The split (13.3) at ν-a.e. q ∈ Ω uses `lem:pointwise` (line 680), which needs (H1). Atoms of the window are included, because
     a ν-null set contains no atom.
   * The five pieces have the right signs, and L ≥ 0.
   * Fubini on Ω×Ω is justified by (H1) with I = [−1,1]. The antisymmetry gives ∫_Ω S dν = 0, the diagonal included since k(0) = 0.
   * (a) follows from wq^{−β} ≥ wr^{−β} and F − c ≥ −C₁.
   * (b) follows from R_r(q) ≤ Ψ(r) for q ≤ r, and division by m(r) > 0.
   * The atom at 0 is never evaluated, so its admissibility is not used. Remark 13.7(a) is accurate.
3. **Lemma 13.4.** Both cases of the Tonelli computation, and the constants (3a)^{1−β}/(1−β) and 2^β a.
4. **Proposition 13.5.** The averaging over (a,2a) and the arithmetic of (13.6) after multiplying by 2^β a^{β−1}.
5. **Proof of Theorem IP.**
   * The reduction to the right side via "the smaller of two radii", with the reflection justified by Remark `rem:K`(a).
   * The requirement a ≤ ⅛, so that 4a ≤ ½.
   * The limit ν((a,4a]) ≤ ν((0,4a]) → 0, by continuity from above at the empty set.
   * Dominated convergence with f_a ≤ 4^{−β} on the finite measure ν|_(0,½].
6. **The ‡ statement in ℝ^d.** It uses three facts: Theorem A ("in particular", line 137), supp(m_{d−1}⊗ν) = ℝ^{d−1}×supp ν, and
   the restriction to ℝ^{d−1}×{p} being ν({p})·H^{d−1}. A non-horizontal hyperplane is μ-null, so the abstract's "every hyperplane
   that carries a positive multiple of its surface measure" is covered.
7. **Corollaries.**
   * AC′, including the converse "isolated point ⇒ atom" and "W_ν = c at every point" (†, Remark 12.4).
   * M″ (with J = (−n,n)), including its ℝ^d form.
   * V″, including the half-space form. The support of a product measure that is a closed half-space has normal ±e_d, hence "rigid
     motion" in the abstract.
   * T″, both statements. A union of at least two disjoint nondegenerate closed intervals has no isolated points.
   * X″, from Theorem X′ and the version 4 proofs that X′ re-reads, including Z(i) with int S = (q,∞).
   * 13.8(a)–(d). In (b): Theorem R(a) on the components of ℝ∖Ā, the endpoints of Λ_O being Lebesgue-null, and int S ∩ Ā = ∅. In
     (d): F1.
   * 13.9, via Corollary W′, and the containments stated in Remark 13.7(b).
8. **Remark 13.10.**
   * Proposition 13.5 applies with a = g, since ν((0,r]) ≥ ν((g−δ,g+δ)) > 0.
   * (g/τ)^β ≥ 4^{−β} on (g,4g], and 4^β ≤ K and 2^β ≤ K for K = 8^β3^{1−β}/(1−β).
   * N₀ < ∞, because atoms are admissible (Section 12 introduction, line 2069).
   * The explicit bound g ≥ (w/(K(N₀+C₁)))^{1/β}.
   * The remark itself is correct; RF1 concerns only its summary in §1.8.
9. **§1.8 statements and comments (lines 438–477) and the §1.9 paragraph (line 494).**
   * The window argument is indeed "as in the proof of Theorem T" (line 1904) and as in (THone).
   * Credits: the new step is credited to the write-up, and the organization to blind F.

### B. Version 5 passages changed because of the new material

1. **Opening material.**
   * The abstract tail, checked against IP ‡, AC′, M″, V″, X″, Theorem X, (NS) and Problem 1.
   * §1.1, end of §1.6, §1.7: the introduction, the comments after M′, V′, X′ and T′, and the end.
   * §§1.9–1.12.
2. **Remarks.**
   * Remark 8.13(b).
   * Remark 11.8(a), which now cites V″.
   * Remark 11.15(b), whose † addition via T″ is covered by the audited second statement of I.7.
   * Remark 12.9(a), which now cites IP.
3. **Text in Section 12.** The comment after Proposition 12.5 ("By Corollary AC′, there is no such measure"), and the text after
   Corollary 12.8.
4. **§14.**
   * The introduction.
   * Problem 1 and its discussion, including "Lemma 3.4 … is not available" without (H1).
   * The (AC-atom) paragraph, written as history.
   * The (NS) paragraph: its equivalence via 13.8, the countable case, the examples, and F3.
   * Problems 2–4. In Problem 4, the singular continuous part is carried by A′ († 13.8).
   * The growth paragraph († X″).

### C. "Vacuous" and "superseded" (Remark 13.11, line 2361, and the text after Corollary 12.8)

* By Theorem IP, the hypothesis of Proposition TH (thin mass on one side of an atom) never holds.
* Corollary AC1 is contained in AC′.
* Theorem R(c), Proposition 12.5 (FAT) and the second statement of M′ concern interior atoms. By AC′ there are none; the hypothesis
  of FAT puts p in an open J′ ⊂ supp ν.
* The atom hypotheses of V′ and X′ always hold.
* The gap endpoints with ν({b}) = 0 that T′ does not cover are exactly the points of A′ that are limits of atoms from the side of the
  support.

All these claims are correct and immediate.

### D. Verification record and markers

* **Name map.** constructor F → paper; blind F's Lemma 1 / Lemma 2 / Proposition 3 → 13.2 / 13.4 / 13.5.
* **Two-pass items** (with R1–R3 of `blind_statements_F.md` and the audit table):
  * IP on the line, also confirmed by F2;
  * AC′;
  * M″ and V″ on the line;
  * the first statement of T″;
  * Remark 13.10, with F2 applied.
* **One-pass items (†):**
  * the ℝ^d forms of M″ and of V″ (the blind had the line only);
  * the second statement of T″;
  * X″, 13.8 and 13.9;
  * "W_ν = c at every point".
* **‡ items.** Only the ℝ^d statement of IP.
* **The §1.11 paragraph "Results added in version 6" (lines 506–508), checked against the records:**
  * the audit's checklist and its byte-for-byte reproduction;
  * the statements given to the blind (see O4);
  * "no extra hypothesis and no discrepancy";
  * the disclosure (eight lines, 196–203), the coordinator's acceptance, and the addendum. The scope wording is RF3.
  * F2: the isolated packet of five files; only `lem:pointwise` and eq:field used; admissibility derived from (H1); no † statement
    used; division by the mass of the window before averaging; mirror computation for the left side.
* **Markers paragraph (line 510).** Its extension to §§1.6–1.8, Sections 11–13 and versions 4–6 is consistent with the markers in
  the text.

### E. Hostile-audit fixes (`audit_hostile_F.md` §5)

* F1: Corollary 13.8(d).
* F2: Remark 13.10 and its §1.8 summary. No "g → 0" sentence remains.
* F3: the (NS) paragraph, line 2391.
* F4: §1.9, the literature search.

The audit's optional points are taken up: Corollary 13.9, and dropping the redundant min{1,·}.

### F. Bibliography and novelty

* **[CFiP], checked against Crossref and arXiv.**
  * J. A. Carrillo, A. Figalli, F. S. Patacchini, "Geometry of minimizers for the interaction energy with mildly repulsive
    potentials", Ann. Inst. H. Poincaré C Anal. Non Linéaire 34 (2017), no. 5, 1299–1308, doi:10.1016/j.anihpc.2016.10.004.
  * arXiv:1607.08660, whose record lists this DOI.
  * The paper's description ("local minimizer", "C² and mildly repulsive at the origin", "isolated points") is the arXiv abstract's.
* **[PT], checked against Crossref and arXiv.**
  * L. Prat, X. Tolsa, "Non-existence of reflectionless measures for the s-Riesz transform when 0<s<1", Ann. Acad. Sci. Fenn.
    Math. 40 (2015), 957–968, doi:10.5186/aasfm.2015.4055.
  * arXiv:1502.01483, with the same title.
  * Description checked against the paper's text: its definition of reflectionless requires no point masses and boundedness in
    L²(μ) (p. 2, (1.3)), and its Theorem 1.1 is non-existence for 0 < s < 1.
  * "Such measures have growth of order s": this is stated on p. 3, with a reference to [Da].
  * On the line, the PT kernel is k with β = s, up to a sign that does not matter. Their growth condition excludes b·m₁ and
    b·t_+^{β/2}dt.
* **Placement.** Both entries are in the bibliography, and each is cited only in §1.9.
* **Novelty.** "New as far as we can tell", recorded as the outcome of the audit's literature search (`audit_hostile_F.md` §4), with
  Prat–Tolsa as the closest work. This agrees with `AUDIT.md`.

### G. Formalities, build and numbering

* **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (as in version 5). `pdfauthor` and the PDF Author field are
  exactly "Curated by Paata Ivanisvili".
* **Acknowledgment.** The sentence occurs exactly once in `main.tex` and once in the PDF text.
* **Names, e-mails, affiliations.** None found by grep of `main.tex`, the PDF text, the new code files and the STATUS section.
* **URLs.** The only URLs are 23 `https://doi.org/` links; arXiv identifiers are plain text.
* **Build.** Fresh `/tmp` directory, four pdflatex passes, `SOURCE_DATE_EPOCH=1796791200 FORCE_SOURCE_DATE=1`. Result:
  * 0 errors, 0 LaTeX, package or pdfTeX warnings;
  * 0 undefined references, 0 overfull or underfull boxes, no `??`;
  * 72 pages, PDF md5 `a8ac31079f5dcae30f5a81e14b99e198`, identical to `main.pdf`.
* **Numbering.** I compared fresh `.aux` files of version 5 and version 6: 11 labels changed, 0 removed, 22 new, as in STATUS.
  * Changed: §1.8–1.10 → 1.9–1.11; Section 13 and its items → 14.
  * New: §1.8 and Section 13.

  Internal references all go through `\ref`. The literal numbers in the text are citations of external works.

### H. Numerics (single thread, fresh `/tmp` copy of `code/`)

**Reruns of the five new scripts**

| script | wall time | result |
|---|---|---|
| `check_window.py` | 0.39 s | output identical |
| `check_window_lattice.py` | 0.40 s | output file and stdout identical |
| `check_block_balance.py` | 23.6 s | identical except the stored file's trailing blank line and timing lines |
| `check_window_thmJ.py` | 76.7 s | output file and stdout identical |
| `check_hostile_F.py` | A+D 10.8 s, B 2.3 s, C 40.5 s | all 133 result lines identical; the same three quadrature warnings, with different paths |

`check_hostile_F.py` imports `periodic_gap.py` from its own directory. The timings agree with item (q): under one second, about a
minute in total, under 90 seconds, and about 25 seconds.

**Numbers in item (q) and Remark 13.12, against the outputs**

* `check_window`:
  * windowsplit max 9.48e-5;
  * self-interaction ≤ 7.11e-15 (see O1);
  * min Ψ/(wr^{−β}): 5.3800, 3.9140, 2.6174;
  * min Ψ/Q: 1.00000091, 1.00000038, 1.00000007, attained at the first grid point r = g in all three cases (`argmin_psi_over_q`);
  * w = 0.947, 1.161, 1.530 against 110.2259, 142.7559, 317.5177;
  * nine atoms in (0,¼], g = 1/32, T = 150, Hurwitz weights at 30 digits;
  * the nan remark matches `constructor_F.md` line 264.
* `check_hostile_F`:
  * part A:
    * windowsplit max 3.16e-14; window identity max 5.4e-16;
    * self-interaction 7.1e-15 (see O1);
    * min Ψ/Q = 1.000000000000, attained at r = g in all six cases (`argmin_psi_over_q`);
    * margins ≥ 47.841;
    * right sides 94.045 to 317.518, against weights 0.0828 to 1.5298;
  * part B:
    * field 1.3e-7; identity 1.3e-9;
    * Ψ ≥ LHS/m(r) at the three r;
    * right sides 143.301, 165.920, 289.106;
  * part C:
    * residual ≤ 2.9e-14; windowsplit 2.36e-13;
    * min Ψ/Q = 1 to 12 digits;
    * margins ≥ 33.998 (see O1);
    * right sides 37.588 to 171.526;
  * part D:
    * 600 measures; Tonelli 3.5e-8;
    * ratio ≤ 0.8179.
* `check_window_thmJ`:
  * field deviations 0.00799, 1.06e-4, 1.79e-3;
  * identity 1.55e-4, 3.29e-7, 3.11e-11;
  * a 20-point grid, with margins 1.196 to 13.31 for the signed form (RF2);
  * right sides 35.95 to 151.86;
  * K = 8^β3^{1−β}/(1−β) and 15 digits.
* `check_window_lattice`:
  * windowsplit 1.08e-19;
  * three windows equal to 12 digits;
  * 199 grid points, margin ≥ 21.92;
  * right sides 57.10 to 115.37;
  * 20 digits.
* `check_block_balance`:
  * the eight configurations and the translates with c ≠ 0;
  * window ±6.5 and 2001 cuts in [10⁻³, 3.25];
  * spreads 5.19e-13 (direct, 2·10⁴ periods) and 5.55e-16 (Hurwitz);
  * identity ≤ 1.0e-13;
  * margin ≥ 1.3645 with C₁ = max|F−c|;
  * 30 digits for the Hurwitz values.
* Remark 13.12's qualitative statements agree with these outputs: a gap ≤ 1/32 after dilation, β among 0.3, 0.5 and 0.8, and the
  equality case of the window inequality when the window is a single atom at its right end.

## Confirmation of revision 1

**PASS.** All three required fixes are applied correctly. None of the twelve replacements introduces an error or an overclaim, and
the build is clean. No fix remains.

**Files checked**
* `main.tex`, md5 `9c8ce8e3147f69194a8a59a2bc0d4460` (commit `1593aa9d`, identical to the working tree, 2,613 lines).
* `main.pdf`, md5 `e786678a5f3414a9f48ece75f9f53493` (72 pages).
* `STATUS.md`, top section "Version 6, revision 1".
* The comparison source is the audited commit `3579d589` (`main.tex` md5 `75687543…`).
* Script: `code_audit1_v6/check_revision1.py` (md5 `87ecebabf18bc696f48a2f189c48e09a`), with output `check_revision1_output.txt`
  (md5 `d304b34741f02689e826e39e43560e08`). All builds ran in fresh directories under `/tmp`, which the script removes afterwards.

I did not open the other auditor's report or folder, and I ran no git write command.

**What changed.** I applied the twelve replacements listed in STATUS, in order, to the audited source. Before each replacement, its
Old string occurred exactly once and its New string did not occur. The result equals the revised `main.tex` byte for byte. So the
seven changed lines of `git diff 3579d589 1593aa9d -- main.tex` (lines 477, 506, 510, 2230, 2337, 2397 and 2510) contain exactly
these twelve replacements and nothing else.

**(a) My required fixes**
* **RF1** (line 477) is applied in the other auditor's wording, which is equivalent to mine. The text now says that C₁ "depends only
  on β, on ν outside [p−½, p+½] and on the value of the field of the translate ν(·+p) on its support (Remark 13.10, applied to this
  translate, whose atom is at 0)". The constant c no longer appears.
  * "The value of the field on the support" is the paper's own definition of c (line 439), applied here to ν(·+p).
  * For ν(·+p), the atom of weight w is at 0, and its N₀ is the N₀ of the same sentence.
  * Its C_F depends only on β and on ν outside [p−½, p+½].

  So the sentence states exactly what Remark 13.10 gives for the translate.
* **RF2** (line 2510) is applied in the other auditor's wording, which is equivalent to mine. The text now says that Lemma 13.2(b)
  holds on the grid "even with C₁ = |c| + C_F replaced by the smaller c + C_F (here c < 0), with minimal margins in this sharper
  form between 1.20 and 13.3". This is the inequality that `check_window_thmJ.py` checks (its `C1 = c + CF`). "Smaller" and
  "sharper" are right because c < 0 in all six cases, and my rerun gave margins from 1.196 to 13.31.
* **RF3** (line 506) is applied verbatim.

**(b) The twelve replacements.** I checked each one against the sources it describes.
* Replacements 1 to 3 are RF1, RF2 and RF3, discussed above.
* Replacements 4 to 6 are my O1a, O1b and O1c, verbatim. All three bounds are now rounded on the safe side:
  * 33.9 is below the printed minimum margin 33.998;
  * 7.2·10⁻¹⁵ is above the printed self-interaction values, 7.11e-15 in `check_window_output.txt` and 7.1e-15 (two digits) in
    part A of the adversarial output.
* Replacement 7 is my O2 and replacement 8 is my O3, both verbatim.
* Replacement 9 makes the point of my O4 in the other auditor's wording, and it is accurate. The blind reconstruction was given
  "the statement of Corollary AC′ that no atom lies in the interior of the support, together with the conclusions of Theorem AC
  for every open interval contained in the support". This matches item R2(a) of `blind_statements_F.md`.
* Replacement 10 redefines ‡ as "an addition made in writing up a pass that neither check of that pass saw". This is correct, and
  more accurate than the old "in writing this version":
  * four of the six ‡ markers in the body (lines 317, 1160, 1972 and 2062) were already in version 5;
  * the two added in version 6 (lines 442 and 2286) mark the ℝ^d statement of Theorem IP, as before.
* Replacement 11 adds "up to the radii of the windows" at line 2230. It is accurate and only narrows the claim.
  * The write-up and the first blind reconstruction use windows (0, r] with r ≤ ¼, and the near part of the field extends to
    distance ½.
  * The second blind reconstruction uses blocks (p, p+r] ⊂ [p−½, p+½] inside [p−1, p+1] (`blind_reconstruction_F2.md`,
    Step 4).

  Line 506 compares the write-up with the first blind reconstruction only, so it rightly keeps "the same" without the qualifier.
* Replacement 12 adds † before Corollary X″ in the discussion of Problem 2 (line 2397). This is correct. Corollary X″ carries † in
  its own statement (line 472), and the markers paragraph says that statements resting on marked statements carry the same
  qualification. In the rendered text, the number of † goes from 42 to 43, and the number of ‡ stays at 7.

**(c) Build.** Four pdflatex passes in a fresh directory under `/tmp`, with SOURCE_DATE_EPOCH as in the writer's build, give:
* 0 errors, 0 warnings, 0 undefined references, 0 overfull and 0 underfull boxes, and no `??`;
* 72 pages, Author "Curated by Paata Ivanisvili", and empty Creator and Producer fields;
* a PDF byte-identical to the committed `main.pdf` (md5 `e786678a…`).

The audited source, built the same way, reproduces the audited `main.pdf` (md5 `a8ac3107…`). The two builds have the same 206
labels in `main.aux`, so no numbering changed. The acknowledgment sentence occurs once in the source and once in the PDF. The only
URLs are the 23 doi.org links, and the source contains no e-mail address.
