# Correction audit 2: `paper/mini-observations/`, version 2 (correction)

- **Paper:** "Four remarks on questions of F. Nazarov and coauthors", 9 pp., author line "Curated by Paata
  Ivanisvili".
- **Object:** version 2 (correction), commit 2c47f48b, compared with version 1 (FINAL), commit 724d6d11.
- **md5 checked:**
  - Version 2 `main.tex` 3adcb650ed788a190f6e259375d08c02: working tree and `git show 2c47f48b:…` agree.
  - Version 2 `main.pdf` 35860e046b54bec72d92c0c2ec8f5334 (working tree).
  - Version 1 `main.tex` 9f389c49e9f1e7456866e81d88faeb97 (`git show 724d6d11:…`).
  - [AP] `paper/almost-periodic-centre/main.tex` 12a446493582d2457513a7a0253985e3 and `main.pdf`
    7a1818b8d10be502af444d99ed64ae73 (revision 1).
  - [SLP] `paper/sublevel-logarithmic-potentials/main.tex` c20309c00fe36f407fc6477ae105fd59 and `main.pdf`
    546ed67c61ef1d2f2f2f11aa73783fb4 (revision 1).
  - Both companion revisions are the ones REVISIONS.md says were used, and both are FINAL according to their
    STATUS.md files.
- **Independence:** this audit is independent of correction audit 1 (not read).
- **Date:** 2026-12-09.
- **Read:**
  - REVISIONS.md, section "Version 2 (correction)", and STATUS.md;
  - `git diff 724d6d11 2c47f48b -- paper/mini-observations/main.tex`, plus a word diff;
  - all of version 2 `main.tex`;
  - in [AP]: Theorem A, Corollary C, Theorem C, Remarks 4.3 and 7.2, and §§1.2 and 1.4;
  - in [SLP]: Theorem 1.1, Corollaries 1.2 and 1.3 with their proofs, Theorem 1.4 with the proof of 1.4(a), and
    §§1.2 and 1.4.

## Verdict: **PASS**

No fix is required.
- Every changed sentence is exactly supported by the statement of [AP] or [SLP] that it cites.
- The §2 change from "small depending on c and ε" to "small" is exactly right (check 2).
- The restriction of the analyticity comment to Bohr's notion is necessary, and with it the comment is correct
  (check 3).
- Nothing else changed, and the bibliography entries follow the project's style (check 4).
- The fresh build is clean (check 5).

Two optional, non-blocking remarks are at the end.

## 1. Changed sentences against [AP] and [SLP]

**(a) Abstract, item (4) (new l. 61–63).** New text: "the natural version, with k ∈ ℤ and uniformly bounded f_k,
has a positive answer, proved in [AP]". The item has just listed the notions of Bohr, Weyl and Besicovitch, so
the claim must hold for all three, and it does.
- Bohr: the last sentence of [AP, Theorem A] is exactly this case: f_k ∈ A(𝔻), k ∈ ℤ, sup_k max|f_k| < ∞, and
  Bohr almost periodicity at every ζ give that (f_k(0)) is Bohr almost periodic.
- Weyl and Besicovitch: [AP, Corollary C] with I = ℤ. It assumes bounded harmonic f_k and almost periodicity
  for almost every ζ, and it concludes almost periodicity at every z ∈ 𝔻.

**(b) §4 "Scope and novelty" (new l. 694–697).**
- The natural version: as in (a).
- "so do the uniformly bounded versions for the notions of Weyl and Besicovitch, with k∈ℤ and with k≥0, for
  which no analyticity is needed": this is [AP, Corollary C].
  - Corollary C allows I ∈ {ℤ, ℕ_0} and harmonic f_k with sup_k sup_𝔻 |f_k| < ∞.
  - For I = ℕ_0 it holds "with the notions of [Pre]". [Pre] is this paper, whose one-sided notions are
    restrictions of two-sided sequences (§4 "Definitions").
  - Functions in A(𝔻) are bounded and harmonic, with f_k^* = f_k|_𝕋. The hypothesis "at every ζ" implies
    "for almost every ζ", and z = 0 lies in 𝔻.
- Together with the unchanged preceding sentence (k ≥ 0 with Bohr's notion is negative, Proposition 4.2), the
  paragraph now classifies every uniformly bounded case correctly.

**(c) §4, end of the averaging comment (new l. 704): "by [AP, Theorem A] analyticity prevents this".**
- The comment concerns the natural version: k ∈ ℤ and uniformly bounded f_k ∈ A(𝔻).
- Unqualified "almost periodic" means Bohr in this paper.
- Theorem A gives exactly that the averages (f_k(0))_k are Bohr almost periodic.

**(d) Abstract, item (2) (new l. 52–54): "[SLP] proves it and determines the sharp order
|E|^c(log(1/|E|))^{−2(1−c)}".**
- "proves it" refers to [SLP, Corollary 1.2], which [SLP] titles "the 'asymptotic' bound of [BNS]".
  - Its quantifiers are δ ≥ δ_0 and |E| ≤ s_0(c, ε, δ_0).
  - These match the quantifiers of the BNS comparison lemma recalled in Remark 2.5 (δ ≥ δ_0, with a threshold
    depending on δ_0, γ and t_0), from which BNS expected the bound.
  - The quantifiers are stated in §2, so the abstract is accurate.
- "determines the sharp order" refers to [SLP, Theorem 1.1] (see the display after it).

**(e) §2 "Scope and novelty" (new l. 411–419), sentence by sentence.**
- "For δ≥δ_0>0 and |E|≤e^{−2} it proves |{u≤−cδ}| ≥ κ(c,δ_0)|E|^c(log(1/|E|))^{−2(1−c)}". This is [SLP,
  Theorem 1.1(a)], with κ = 4^{−c}e^{−2/δ_0}/32, which depends only on c and δ_0. The conventions agree:
  - [SLP]'s admissible u = U^μ + C (μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, C ∈ ℝ, u ≤ 0 on [0,1]) are those of
    §2;
  - F_t(u) = {x ∈ [0,1] : u(x) ≤ −t};
  - [SLP] allows every measurable E ⊂ F_δ(u), so it covers §2's choice E = F_δ(u), and |E| > 0 is part of
    admissibility in §2.
- "for every fixed δ this order is attained as |E|→0". This is [SLP, Theorem 1.1(b)]: for each δ > 0 and each
  s ∈ (0, (4/27)e^{−2δ}] there is an admissible u with F_δ(u) = [0,s] and
  |F_{cδ}(u)| ≤ (e^4/4)^c(δ+3)^{2(1−c)} s^c(log(1/s))^{−2(1−c)}.
- "Hence the bound |E|^{c+ε} holds for δ≥δ_0 and |E| small depending on c, ε and δ_0". This is [SLP,
  Corollary 1.2], with s_0 = min{e^{−2}, (e²ε²κ/16)^{2/ε}}. "Hence" is accurate: the proof of Corollary 1.2 is
  Theorem 1.1(a) combined with the inequality y^{2(1−c)}e^{−εy} ≤ κ.
- "for ε<1−c the dependence on δ_0 cannot be removed". The last sentence of [SLP, Theorem 1.4(a)] says that
  for ε < 1−c the threshold s_0 cannot be chosen independently of δ_0 (take ψ(s) = s^{c+ε}; then
  ψ(s)/s → ∞ exactly when ε < 1−c). For ε ≥ 1−c the bound is trivial, since
  |E|^{c+ε} ≤ |E| ≤ |{u≤−cδ}|. So the restriction to ε < 1−c is exact.
- "The logarithmically corrected bound … fails". This is stated verbatim in the last sentence of [SLP,
  Corollary 1.3] (the case p = 1−c < 2(1−c)). It fails for every fixed δ and every constant.
- "Apart from [SLP], we are not aware of later work on this problem". This is consistent with [SLP, §1.4,
  "Related work"], which knows of no work on the problem apart from this paper.

**(f) Numbering.** The cited numbers were checked in the text of the shipped companion PDFs: [SLP] Theorem 1.1,
Corollaries 1.2 and 1.3, Theorem 1.4(a); [AP] Theorem A and Corollary C. The page counts are 12 and 16, as stated.

**(g) Citations of this paper in the companions.** These all remain valid, because the numbering is unchanged
(check 4):
- [SLP] cites §2, Proposition 2.1, Theorem 2.2, Corollary 2.3 and Remarks 2.4 and 2.5;
- [AP] cites §4, Proposition 4.2, Lemma 4.3, Theorem 4.4 and Proposition 4.5.

## 2. §2: "for |E| small depending on c and ε" → "for small |E|"

**What §2 proves (unchanged).** Proposition 2.1, Theorem 2.2, Corollary 2.3 and Remark 2.5 are upper bounds for
|{u≤−cδ}| along explicit admissible examples. §2 proves no lower bound. Wherever |E| is small, δ is bounded
below:
- Theorem 2.2, Corollary 2.3 and the polynomials of Remark 2.5 need δ > (log 2)/c (or (log 2)/t);
- in Proposition 2.1, |E| ≤ e^{−2δ}.

**No §2 example contradicts |E|^{c+ε} for small |E|, even with a threshold depending only on c and ε.** The case
ε < 1−c is the only nontrivial one.
- Proposition 2.1. Put s = e^{−2δ} ≥ |E|. Then |{u≤−cδ}| = s^c/(1+√(1−s^c)) ≥ s^c/2 ≥ |E|^c/2 ≥ |E|^{c+ε}
  whenever |E| ≤ 2^{−1/ε}, for every δ.
- Theorem 2.2 family.
  - From (2.2) and A ≤ m log(e/(2m)) we get x_{cδ}/x_δ^{c+ε} ≥ e^{−(c+ε)} e^{εδ/m} (2m/e)^{1−c−ε}.
  - Split e^{εδ/m} into two equal factors e^{εδ/(2m)}.
    - Since δ > (log 2)/c, the first factor is at least 2^{ε/(2cm)}.
    - The lower half of (2.2), x_δ ≥ e^{−(δ+A)/m}, gives δ/m ≥ log(1/|E|) − log(e/(2m)), so the second factor
      is at least |E|^{−ε/2}(2m/e)^{ε/2}.
  - Hence the ratio is at least e^{−(c+ε)} g(m) |E|^{−ε/2}, where g(m) = 2^{ε/(2cm)}(2m/e)^{1−c−ε/2}.
  - The function g is positive and continuous on (0, 1/2] and tends to ∞ as m → 0, so it has a positive minimum
    g_*(c, ε).
  - Therefore |E|^{c+ε} holds once |E| ≤ (g_* e^{−(c+ε)})^{2/ε}, uniformly in m ∈ (0,1/2] and
    δ > (log 2)/c.
- Numerical confirmation. The script is `/tmp/mo_corr2_audit/checks.py` (md5 6f6b19af9150bd165f4ae4c8739328ed,
  not in the repository).
  - Along u_m, for m ∈ [5·10^{−7}, 1/2] and δ ∈ ((log 2)/c, 2000], the grid reaches log|E| ≈ −4·10⁹, and
    violations of |E|^{c+ε} occur only above these thresholds:

    | c | ε | violations only for |
    |---|---|---|
    | 0.5 | 0.05 | log\|E\| ≥ −32.3 |
    | 0.5 | 0.01 | log\|E\| ≥ −257.8 |
    | 0.9 | 0.01 | log\|E\| ≥ −39.6 |
    | 0.1 | 0.01 | log\|E\| ≥ −378.0 |
    | 0.3 | 0.2 | none |

  - Along Proposition 2.1 (c = 0.5, ε = 0.01), violations occur only for log|E| ≥ −34.65, which matches the
    small-|E| asymptotic threshold 2^{−(1−c)/ε}.
  - (2.1) and Corollary 2.3 hold on the grid. The §2 examples also satisfy the lower bound of [SLP, Theorem 1.1(a)]
    and Corollary 1.2, as they must.

**Why the old wording had to go.** The version-1 sentence ("does not touch the bound |E|^{c+ε} for |E| small
depending on c and ε") was true as a statement about §2. But it described the expected bound in its δ-uniform
form, and [SLP, Theorem 1.4(a)] refutes that form for ε < 1−c.
- The counterexample is u = n^{−1}log|1−(1−z)^n|, with F_δ(u) = [0,a] and |F_{cδ}(u)| ≤ 2a, where δ → 0 as
  a → 0.
- I reproduced it for c = 0.5 and a = 10^{−5}: n = 69314, δ = 1.0·10^{−5}, |F_{cδ}|/a = 1.77, and
  |E|^{c+ε}/|F_{cδ}| = 10 for ε = (1−c)/2.
- The failure happens only as δ → 0, a regime that §2 never enters. This is what REVISIONS.md says: left
  unchanged, the phrase "would describe a statement now known to be false".

**The new wording is exactly right.**
- It is not wrong: "does not touch … for small |E|" is true for every choice of quantifiers (δ-uniform,
  δ ≥ δ_0, or fixed δ), by the derivation above.
- It is not too strong: it asserts nothing about thresholds.
- It is not too weak: the only content dropped is a δ-uniformity that is false. The correct quantifiers (δ ≥ δ_0;
  s_0 = s_0(c, ε, δ_0); the dependence on δ_0 is necessary exactly when ε < 1−c) follow two sentences later, with
  citations. "For small |E|" is BNS's "asymptotic", and it is also the wording of [SLP]'s abstract.
- The rest of the sentence, "consistent with Corollary 2.3, since (log(1/s))^{c−1} ≫ s^ε", is exactly what §2
  shows, at the fixed δ = δ_c.

No fix is needed.

## 3. The analyticity comment restricted to Bohr's notion (new l. 697–698)

**The example.** The functions z^k (k ≥ 0) and z̄^{|k|} (k < 0) are harmonic, bounded by 1 and continuous on the
closed disc. Their boundary sequences (ζ^k)_{k∈ℤ} are Bohr almost periodic, and their centre sequence is δ_{k0}.
- δ_{k0} is not Bohr almost periodic (Lemma 4.1(b)).
- δ_{k0} is Weyl and Besicovitch almost periodic, because ‖(δ_{k0})‖_W = 0 (see the note after Lemma 4.1, and
  [AP, Remark 7.2]).

**Why the qualifier is needed and sufficient.**
- Without "for Bohr's notion", the claim "analyticity must enter any proof" would contradict the clause just
  before it ("no analyticity is needed", [AP, Corollary C]).
- With the qualifier, the comment is correct, and it agrees with [AP, Remark 4.3]: these harmonic functions "also
  show that analyticity is needed in Theorem A".
- The qualifier is redundant given the lead-in "Two comments on the natural version", since the natural version is
  the Bohr one (the Weyl and Besicovitch versions are named separately). It is harmless.

**The second comment needs no qualifier.** Unqualified "almost periodic" means Bohr (§4 "Definitions"). With that
convention the comment is right, and it is consistent with [AP, Theorem C]: for Weyl's notion the averages are
Weyl almost periodic.

The example itself is unchanged; only a source line break moved.

## 4. No other change to version 1; bibliography

**Extent of the diff.**
- The word diff of `main.tex` (30 insertions, 12 deletions) consists of exactly the seven changes listed in
  REVISIONS.md:
  - abstract, items (2) and (4);
  - §2 "Scope and novelty";
  - two places in §4 "Scope and novelty";
  - the new bibliography entries [AP] and [SLP].
- No changed line contains a theorem-like environment, a proof, a `\label` or a display delimiter.
- The only new formula, in §2, is the quoted bound of [SLP].

**Numbering.**
- Version 1 and version 2 were both built in /tmp.
- All 20 `\newlabel` numbers are identical; only Proposition 4.2 moves from p. 7 to p. 8.
- The line-number map in REVISIONS.md was spot-checked at 16 old lines, and all match (793 old lines, 811 new).

**No remaining stale openness claims.** A scan of version 2 for "open", "has not been", "as far as we know",
"investigat", "not aware" and similar words finds only these:
- the statements about §1 (separated bump conjecture) and §3 (Lerner's range), which are outside this correction;
- Introduction l. 77–78 ("untouched by our examples") and §4 l. 691 ("we found no literature on the problem").
  These call nothing open and remain true. The second is meant in the sense also used by [AP, §1.4], namely
  literature outside the project's own papers.

**Bibliography.**
- [AP] is at new l. 711–713 and [SLP] at l. 797–799. Both have the form "Curated by Paata Ivanisvili, \emph{Title},
  preprint, 2026."
- This is the form of [AP]'s entry for this paper ([Pre], [AP] l. 621–622) and of other companion citations in the
  project (for example `paper/random-sparse-zygmund`, `paper/hinf-large`, `paper/turan-small-sets`).
- The titles agree character for character with the companions' `\title`s.
- Both entries are in the alphabetical order of labels: AP before Bes, and SLP between PL and Zb.
- All 4 citations of [AP] and all 7 of [SLP] resolve.

## 5. Fresh build

- **Build.** In `/tmp/mo_corr2_audit/build`, with `main.tex` taken from `git show 2c47f48b:…` (md5 3adcb650…), I
  ran `taskset -c 0 timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` four times.
  Every pass exited 0.
- **Log.** The final log was searched with `grep -Ei
  'warning|error|overfull|underfull|undefined|multiply|rerun|missing|^!'`. The only matches are package-info lines
  of infwarerr, rerunfilecheck ("File `main.out' has not changed") and uniquecounter. The PDF text contains no
  "??".
- **Pages.** 9 pages.
  - The abstract fits on p. 1.
  - §2 "Scope and novelty" is on p. 5.
  - §4 "Scope and novelty" and the acknowledgment are on p. 9, where the bibliography also ends.
- **Metadata.**
  - Values for the rebuilt PDF: Title "Four remarks on questions of F. Nazarov and coauthors", Author "Curated by
    Paata Ivanisvili", Creator and Producer empty, no PTEX keys.
  - pdfinfo shows the same values for the shipped PDF; the PDFs were not diffed.
- **Author line.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and the `\hypersetup` block are unchanged
  from version 1. The author line renders as "Curated by Paata Ivanisvili" on p. 1.
- **Acknowledgment.** There is one prescribed line, byte-identical to version 1 and to the acknowledgment lines of
  [AP] and [SLP].
  - A case-insensitive scan for company and product names finds only that line, both in `main.tex` (l. 707) and in
    the PDF text.
  - There are no e-mail addresses in `main.tex` or in the PDF text.

## Optional (not required)

- **§4 l. 691.** For symmetry with §2's "Apart from [SLP], we are not aware of later work on this problem", one
  could replace "and we found no literature on the problem" with "and apart from the companion paper [AP] we found
  no literature on the problem". This is not required: [AP] is cited two sentences later, and [AP, §1.4] uses the
  same wording.
- **Outside this paper.** Two statements in the companions now describe version 1 of this paper:
  - [AP, §1.2] says that [Pre] "states that the natural version … and the uniformly bounded Weyl and Besicovitch
    versions with k ≥ 0 remain open";
  - [SLP, §1.2] says that the bound "was left open there".

  Both remain accurate as history, so no action is needed here.

## Compliance

- The only file written in the repository is this one. Scratch files are in `/tmp/mo_corr2_audit`.
- No git write commands were run.
- pdflatex and the Python checks ran under `taskset -c 0 … nice -n 10`. The other commands were light,
  single-threaded text tools.
- Only `main.tex` was diffed, never the PDF.
