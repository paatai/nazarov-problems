# Revisions to `main.tex` after the two paper audits

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS. All
four required changes and almost all optional points were applied. No mathematical statement or
proof changed in substance. The only change to a statement is that Proposition 4.5 now also
covers `k ≥ 0`. "A1"/"A2" below refer to the two audits.

## Required changes

1. **(a) Status of the separated bump conjecture** (§1 "Scope and novelty"; Introduction).
   [A1 item 1, A2 item 1]
   - The conjecture is now described as open in the refereed literature. Lerner [Ler22] is quoted:
     "This conjecture is still open." (checked in the source of arXiv:2008.05866, subsection "On
     the separated bump conjecture").
   - New sentence: a recent unrefereed preprint [Zho] claims a proof in L² for a class of doubling
     Young functions, first for sparse operators and then, through sparse domination, for
     Calderón–Zygmund operators, and outlines an argument that removes the doubling assumption;
     "we have not checked it."
   - New bibliography entry [Zho]: Y. Zhou, *The separated Orlicz bump theorem in L²*, unrefereed
     preprint (2026), arXiv:2610.35949.
     - Metadata was checked through the arXiv API: author Yuekai Zhou, v1 24 Oct 2026, v2 8 Nov
       2026, no journal reference.
     - The claims were checked in its source (the theorem labelled `thm:1side-bump`, the remark
       labelled `rem:sparse-cz`, and the final section). The source was downloaded to /tmp only.
   - Introduction: "remains open" is replaced by "is untouched by our examples".
   - The abstract's "the separated bump conjecture is not affected" is kept, as both audits allow.

2. **(b) Pérez's maximal-operator result** (§1 "Scope and novelty"). [A1 item 2, A2 item 4]
   - The text now says the bump must be on w: if ∫^∞ dt/Φ < ∞ and sup_I ⟨v⟩_I ‖w‖_{L^Φ(I)} < ∞, then
     M_{v^{1/2}} 𝓜 M_{w^{1/2}} is bounded on L² [Pér95], as recalled in [NRTV, §5.1]. This was
     checked against the NRTV source, which cites the same Pérez paper.
   - New display: with the bump on v, as in the question, even the maximal operator fails for the
     pair of Proposition 1.1, because v^{1/2} 𝓜(w^{1/2} 1_{[0,1]}) = v^{-1/2} and ∫ v^{-1} = ∫ 𝓜w = ∞.
   - New sentence: Proposition 1.1(ii) is this maximal-function obstruction carried over to H
     through the common 1/x tail of 𝓜w and πH1_{[0,1]}. This strengthens the "folklore"
     assessment.

3. **(c) One-sided Weyl/Besicovitch notions; the abstract's open case** (§4, abstract,
   Introduction). [A1 item 3, A2 items 2–3]
   - Definitions: a one-sided sequence is Weyl (resp. Besicovitch) almost periodic if it is the
     restriction of a two-sided Weyl (resp. Besicovitch) almost periodic sequence. This mirrors
     the existing one-sided Bohr definition.
   - Proposition 4.5 now covers both index sets.
     - Statement: every sequence b on ℤ with b_k = f'_k(0) for k ≥ 1 has ‖b‖_B = ∞. Hence neither
       (f'_k(0))_{k∈ℤ} nor (f'_k(0))_{k≥0} is almost periodic in any of the three senses, while
       (f'_k(ζ)) is almost periodic for both index sets.
     - Proof: this step is added. It also notes that the one-sided averages diverge, so the
       conclusion persists if the one-sided notions are defined through one-sided means.
   - "The question" paragraph (§4) is rewritten.
     - For k ≥ 0 and Bohr's notion, z^k already gives a negative answer (Proposition 4.2).
     - Without a uniform bound, the answer is negative for both index sets (Theorem 4.4,
       Proposition 4.5).
   - Abstract: "the uniformly bounded version remains open" becomes "the version with k ∈ ℤ and
     uniformly bounded f_k remains open".
   - §4 "Scope and novelty" now says which bounded cases our examples cover: only k ≥ 0 with Bohr's
     notion. The bounded cases k ∈ ℤ (natural version) and k ≥ 0 with Weyl or Besicovitch are
     open as far as we know.
   - Introduction, item (4): "when the f_k are not required to be uniformly bounded" is added.

4. **(d) "for bounded f_k"** (§4 "Scope and novelty"). [A1 item 4, A2 item 7]
   - New wording: "f_k(0) = ∫_𝕋 f_k dm for every f_k ∈ A(𝔻), so for uniformly bounded f_k the
     sequence (f_k(0))_k is the average over ζ ∈ 𝕋 of the almost periodic sequences (f_k(ζ))_k".

## Optional changes adopted

5. **Introduction, framing** [A1 e4, A2 item 9]:
   - "answers, in part, a question" becomes "concerns a question", consistent with §3
     ("complements the question rather than answers it").
   - The summary sentence now separates §§1 and 4 (negative answers to the literal question) from
     §2 (the proposed "ideal" bound fails even up to a constant factor).
6. **Introduction, verbatim policy**: now reads "formulas are retyped in TeX, with private macros
   of the TeX sources expanded", which is accurate for the poster and the web page too.
7. **BNS quotation**: `\big\vert` becomes `\Big\vert`, as in the source. [A1 e2, A2 item 10]
8. **§2 Conventions, harmonic-summand example** [A1 e1, A2 item 5]:
   - u = Re P with P a polynomial with real coefficients, so u is harmonic on ℂ with Riesz measure 0.
   - The tolerance min{c/4, 1/4} is simplified to c/4, which suffices because c < 1.
9. **§2 Conventions, both readings** [A1 e5]: new sentence saying that all examples are U^μ + C
   with μ(ℂ) = 1. They are therefore admissible both for potentials of probability measures and
   for subharmonic functions with Riesz mass at most 1. A duplicated phrase was also removed.
10. **§3**: "The abstract of the poster reads:" becomes "begins:", since only its first sentence
    is quoted. [A2 item 6]
11. **§4**: "(formulas are plain text in the original)" becomes "(in the original the formulas are
    written in HTML, not TeX)". [A2 item 11]
12. **Remark 4.6** [A1 e3, A2 item 8]:
    - "unavoidable with small arcs" is replaced by "unavoidable for any φ_l ∈ A(𝔻) with
      |φ_l| ≤ e^{-l} off J_l and |φ_l(0)| ≥ 1".
    - The Jensen bound is now displayed. It gives log‖φ_l‖_∞ ≥ l once m(J_l) ≤ 1/2, and
      m(J_l) → 0 because the arcs are disjoint.
13. **Cosmetic**: the maximal-function computation in §1 is set as a display to avoid loose
    spacing, and a repeated "Hence" in the proof of Proposition 4.5 is now "Therefore".

## Considered but not adopted

- **A2 item 1, last bullet**: citing a commented-out draft question in the NRTV arXiv TeX source
  as support for the separated-bump reading. Commented-out source text is not part of the paper.
  The reading is supported by [NRV, §1.2], which the note already cites.

## Build and checks

- `latexmk -pdf` exits 0.
  - The log has no errors, LaTeX warnings, undefined references or citations, or over/underfull
    boxes.
  - The PDF has 9 pages, author "Paata Ivanisvili", blank creator and producer fields, and no
    engine banner.
- `latexmk -c` was run. The directory now holds `main.tex`, `main.pdf`, the two audits and this
  file.
- A scan of `main.tex` and the PDF text finds company or product names only in the required final
  acknowledgments line.
- No git write commands were run.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 2 (correction)

Version 1 is the FINAL paper recorded above: `main.tex` md5 9f389c49e9f1e7456866e81d88faeb97, `main.pdf` md5
e1d04a116ac4aa89b543f8a9be8e4362, 9 pp. Version 2 is a minimal correction of the abstract, §2 and §4. Two of the
project's papers, both now FINAL, prove results that version 1 called open or unproved, and version 2 cites them.
The §4 correction (items 1–4 below) was made first. The section was then extended by the §2 correction (items 5–7).

**Reason for items 1–4 (§4 and abstract item (4)).** Version 1 says that the natural version of Nazarov's problem 3 (k ∈ ℤ, uniformly bounded f_k) remains
open, and so do the uniformly bounded versions with k ≥ 0 for the notions of Weyl and Besicovitch. The project's
companion paper `paper/almost-periodic-centre/`, now FINAL, settles both. It is cited as [AP]: Curated by Paata
Ivanisvili, *Almost periodicity at the centre from almost periodicity on the circle*, preprint, 2026 (16 pp.). The
citations below were checked against its FINAL revision 1 (`main.tex` md5 12a446493582d2457513a7a0253985e3).
- [AP, Theorem A]. Let k ∈ ℤ and f_k ∈ H^∞ with sup_k ‖f_k‖_∞ < ∞. If (f_k^*(ζ))_k is Bohr almost periodic for
  almost every ζ ∈ 𝕋, then (f_k(z))_k is Bohr almost periodic for every z ∈ 𝔻. The theorem's last sentence is the
  natural version for f_k ∈ A(𝔻) at the centre.
- [AP, Corollary C]. Let k ∈ ℤ or k ≥ 0, and let the f_k be harmonic with sup_k sup_𝔻 |f_k| < ∞. If the boundary
  sequences are Weyl (resp. Besicovitch) almost periodic for almost every ζ, then so is (f_k(z))_k for every z ∈ 𝔻.
  For k ≥ 0 this holds with the one-sided notions of this paper (restrictions of two-sided sequences). No analyticity
  is used.
- [AP] cites this paper as "Curated by Paata Ivanisvili, *Four remarks on questions of F. Nazarov and coauthors*,
  preprint, 2026". The new entry [AP] has the same form, which is also the form the user specified.

**Reason for items 5–7 (§2 and abstract item (2)).** Version 1 says, in §2 "Scope and novelty", that as far as we
know the bound |E|^{c+ε} expected by Borichev, Nazarov and Sodin has not been proved, and that a logarithmically
corrected bound κ(c)|E|^c(log(e/|E|))^{c−1} was not investigated. The project's paper
`paper/sublevel-logarithmic-potentials/`, now FINAL, settles both. It is cited as [SLP]: Curated by Paata
Ivanisvili, *Sublevel sets of logarithmic potentials on an interval: the sharp order*, preprint, 2026 (12 pp.). The
citations below were checked against its FINAL revision 1 (`main.tex` md5 c20309c00fe36f407fc6477ae105fd59, `main.pdf`
md5 546ed67c61ef1d2f2f2f11aa73783fb4); the numbers were also checked in its PDF.
- Conventions. [SLP] uses the admissible functions of §2: u = U^μ + C with μ ≥ 0 compactly supported, μ(ℂ) ≤ 1,
  C ∈ ℝ and u ≤ 0 on [0,1]. Its F_t(u) = {x ∈ [0,1] : u(x) ≤ −t}, so |F_{cδ}(u)| is |{u ≤ −cδ}| in the notation of
  §2. Its lower bounds hold for every measurable E ⊂ F_δ(u), in particular for the choice E = F_δ(u) made in §2.
- [SLP, Theorem 1.1] (the sharp order). Fix c ∈ (0,1).
  - (a) If δ ≥ δ_0 > 0 and 0 < |E| ≤ e^{−2}, then |F_{cδ}(u)| ≥ κ|E|^c(log(1/|E|))^{−2(1−c)} with
    κ = 4^{−c}e^{−2/δ_0}/32.
  - (b) For every fixed δ > 0 and every s ∈ (0, (4/27)e^{−2δ}] there is an admissible u with F_δ(u) = [0,s] and
    |F_{cδ}(u)| ≤ C(c,δ)s^c(log(1/s))^{−2(1−c)}.

  So for fixed c and δ the smallest possible length is of the exact order s^c(log(1/s))^{−2(1−c)} as s → 0.
- [SLP, Corollary 1.2] (the "asymptotic" bound of [BNS]). If δ ≥ δ_0 > 0 and 0 < |E| ≤ s_0, with
  s_0 = s_0(c, ε, δ_0), then |F_{cδ}(u)| ≥ |E|^{c+ε}.
- [SLP, Corollary 1.3]. For every p < 2(1−c) there is no bound κ'|E|^c(log(1/|E|))^{−p}. In particular the
  logarithmically corrected bound κ'|E|^c(log(e/|E|))^{c−1} fails.
- [SLP, Theorem 1.4(a)]. For ε < 1 − c the threshold s_0 in Corollary 1.2 cannot be chosen independently of δ_0.
  For ε ≥ 1 − c the bound |E|^{c+ε} ≤ |E| is trivial.
- [SLP] cites this paper as [MO] ("Curated by Paata Ivanisvili, *Four remarks on questions of F. Nazarov and
  coauthors*, companion paper, 2026"), with [MO, Proposition 2.1, Theorem 2.2, Corollary 2.3]. It says that the
  bound |E|^{c+ε} "was left open" in [MO], and that apart from [MO] it is aware of no other work on the problem. The
  new entry [SLP] has the same form as [AP], as the user specified.

Line numbers: "old" means version 1 and "new" means the final state of version 2. Old line n is new line:
- n for n ≤ 51;
- n + 2 for 53 ≤ n ≤ 58;
- n + 3 for 61 ≤ n ≤ 406;
- n + 8 for 412 ≤ n ≤ 685;
- n + 10 for 689 ≤ n ≤ 700;
- n + 14 for 701 ≤ n ≤ 782;
- n + 18 for n ≥ 783.

There are 793 old lines and 811 new lines.

### Changes

1. **Abstract, item (4)** (old l. 59–60, new l. 61–63). Only the last clause of item (4) changed; it now states the
   positive answer. The rest of item (4) is unchanged.
   - Old:
     ```
     $f_k$ is assumed, for the notions of Bohr, Weyl and Besicovitch; the version with $k\in\Z$
     and uniformly bounded $f_k$ remains open.
     ```
   - New:
     ```
     $f_k$ is assumed, for the notions of Bohr, Weyl and Besicovitch; the natural version, with
     $k\in\Z$ and uniformly bounded $f_k$, has a positive answer, proved in the companion
     paper~\cite{AP}.
     ```
   - The positive answer holds for each of the three notions: for Bohr's notion by [AP, Theorem A], and for Weyl's
     and Besicovitch's by [AP, Corollary C]. So the sentence needs no qualification by notion.

2. **§4 "Scope and novelty", the openness statement and the first comment** (old l. 686–688, new l. 694–698; the
   unchanged preceding line, old l. 685 = new l. 693, is shown for context).
   - Old:
     ```
     natural version of the question, with $k\in\Z$ and $\sup_k\max_{\overline\D}|f_k|<\infty$,
     remains open as far as we know, and so do the uniformly bounded versions with $k\ge0$ for the
     notions of Weyl and Besicovitch. Two comments on the natural version. First, analyticity must
     enter any proof: the functions $f_k(z)=z^k$ for $k\ge0$ and $f_k(z)=\bar z^{|k|}$ for $k<0$ are
     ```
   - New:
     ```
     natural version of the question, with $k\in\Z$ and $\sup_k\max_{\overline\D}|f_k|<\infty$,
     has a positive answer, proved in the companion paper \cite[Theorem~A]{AP}, and so do the
     uniformly bounded versions for the notions of Weyl and Besicovitch, with $k\in\Z$ and with
     $k\ge0$, for which no analyticity is needed \cite[Corollary~C]{AP}. Two comments on the natural
     version. First, for Bohr's notion, analyticity must enter any proof: the functions
     $f_k(z)=z^k$ for $k\ge0$ and $f_k(z)=\bar z^{|k|}$ for $k<0$ are
     ```
   - "for Bohr's notion" (three words) was added for accuracy. In the comment's harmonic example f_k(0) = δ_{k0}.
     This is not Bohr almost periodic (Lemma 4.1(b)), but it is Weyl and Besicovitch almost periodic, since
     ‖(δ_{k0})_k‖_W = 0 (see the note after Lemma 4.1, and [AP, Remark 7.2]). Right after the new
     statement that no analyticity is needed for Weyl and Besicovitch, the comment is correct only for Bohr's notion,
     and it now says so. With this qualification it is still correct: [AP] uses analyticity for the Bohr version, and
     its Remark 4.3 uses the same harmonic family to show that analyticity cannot be dropped.
   - The lead-in "Two comments on the natural version." is kept. The natural version is the Bohr version (in this
     paper "almost periodic" without qualifier means Bohr's notion), and both comments remain correct comments on it.
   - The example itself is unchanged; only its source line break moved.

3. **§4 "Scope and novelty", end of the second comment (the averaging remark)** (old l. 694, new l. 704). The
   clause presented the natural version as an open question. Instruction 3 asks for every such sentence to be
   corrected in the same way, so the clause now cites the positive answer.
   - Old:
     ```
     almost periodic, and the question is whether analyticity prevents this.
     ```
   - New:
     ```
     almost periodic, and by \cite[Theorem~A]{AP} analyticity prevents this.
     ```
   - Accuracy: the comment concerns uniformly bounded f_k ∈ A(𝔻) with k ∈ ℤ (the natural version), for which
     (f_k(0))_k is the average over ζ ∈ 𝕋 of (f_k(ζ))_k. [AP, Theorem A] gives Bohr almost periodicity of the centre
     sequence. The rest of the comment is unchanged.

4. **Bibliography, [AP]** (new l. 711–714, before [Bes], since the labels are in alphabetical order). New entry:
   ```
   \bibitem[AP]{AP}
   Curated by Paata Ivanisvili, \emph{Almost periodicity at the centre from almost periodicity on
   the circle}, preprint, 2026.
   ```
   Version 1 cited no project paper, so there was no in-paper style to follow. The entry has the form specified by
   the user, which is the form in which [AP] cites this paper. The text calls [AP] "the companion paper".

5. **Abstract, item (2)** (old l. 52, new l. 52–54). The sentence keeps what §2 shows: the expected bound is not
   affected by our examples. A clause now states that the bound holds and that the sharp order is determined in
   [SLP]. The rest of item (2) is unchanged.
   - Old:
     ```
     constant $\kappa(c)>0$; the expected bound $|E|^{c+\epsilon}$ is not affected.
     ```
   - New:
     ```
     constant $\kappa(c)>0$; the expected bound $|E|^{c+\epsilon}$ is not affected, and the
     companion paper~\cite{SLP} proves it and determines the sharp order
     $|E|^c(\log(1/|E|))^{-2(1-c)}$.
     ```
   - "proves it" refers to [SLP, Corollary 1.2], which [SLP] calls "the 'asymptotic' bound of [BNS]". Its threshold
     depends on a lower bound δ_0 for δ; §2 states this precisely (item 6). "determines the sharp order" refers to
     [SLP, Theorem 1.1].

6. **§2 "Scope and novelty"** (old l. 407–411, new l. 410–419). The unchanged lines around this change are not
   shown. Before it comes old l. 404–406 = new l. 407–409, ending "It does not touch the authors' expected
   ``asymptotic'' bound $|E|^{c+\epsilon}$". After it comes old l. 412 = new l. 420, "show that the ideal bound
   cannot be rescued by a constant.".
   - Old:
     ```
     for $|E|$ small depending on $c$ and $\epsilon$; this bound is consistent with
     Corollary~\ref{cor:log}, since $(\log(1/s))^{c-1}\gg s^{\epsilon}$ as $s\to0$. As far as we
     know, the bound $|E|^{c+\epsilon}$ has not been proved, and we have not investigated whether a
     logarithmically corrected bound of the form $\kappa(c)|E|^c(\log(e/|E|))^{c-1}$ holds. We are
     not aware of later work on this problem. The examples are elementary; their only purpose is to
     ```
   - New:
     ```
     for small $|E|$; this bound is consistent with
     Corollary~\ref{cor:log}, since $(\log(1/s))^{c-1}\gg s^{\epsilon}$ as $s\to0$. The companion
     paper \cite{SLP} determines the sharp order. For $\delta\ge\delta_0>0$ and $|E|\le e^{-2}$ it
     proves $|\{u\le-c\delta\}|\ge\kappa(c,\delta_0)\,|E|^c(\log(1/|E|))^{-2(1-c)}$, and for every
     fixed $\delta$ this order is attained as $|E|\to0$ \cite[Theorem~1.1]{SLP}. Hence the bound
     $|E|^{c+\epsilon}$ holds for $\delta\ge\delta_0$ and $|E|$ small depending on $c$, $\epsilon$ and
     $\delta_0$ \cite[Corollary~1.2]{SLP}; for $\epsilon<1-c$ the dependence on $\delta_0$ cannot be
     removed \cite[Theorem~1.4(a)]{SLP}. The logarithmically corrected bound
     $\kappa(c)|E|^c(\log(e/|E|))^{c-1}$ fails \cite[Corollary~1.3]{SLP}. Apart from \cite{SLP}, we
     are not aware of later work on this problem. The examples are elementary; their only purpose is to
     ```
   - (a) "for $|E|$ small depending on $c$ and $\epsilon$" becomes "for small $|E|$". The old phrase fixed a
     threshold independent of δ. By [SLP, Theorem 1.4(a)] no such threshold exists for ε < 1 − c: it must depend on
     a lower bound δ_0 for δ. Left unchanged, the phrase would describe a statement now known to be false, just
     before the sentence saying that the bound holds. The exact quantifiers are now in the new sentence citing
     [SLP, Corollary 1.2] and [SLP, Theorem 1.4(a)]. The rest of the sentence is unchanged: the bound is consistent
     with Corollary 2.3, which is what §2 shows.
   - (b) "As far as we know, the bound … has not been proved, and we have not investigated whether a
     logarithmically corrected bound … holds." is replaced by four sentences:
     - the sharp order [SLP, Theorem 1.1];
     - the bound |E|^{c+ε} [SLP, Corollary 1.2], with the δ_0-dependence [SLP, Theorem 1.4(a)];
     - the failure of the logarithmically corrected bound [SLP, Corollary 1.3].

     Details:
     - κ(c, δ_0) is the constant 4^{−c}e^{−2/δ_0}/32 of [SLP, Theorem 1.1(a)], which depends only on c and δ_0.
     - "for every fixed δ this order is attained as |E| → 0" is [SLP, Theorem 1.1(b)]. The examples have
       E = F_δ(u) = [0,s] for all small s, with a constant depending on c and δ.
     - "Hence" is accurate: [SLP] derives Corollary 1.2 from Theorem 1.1(a).
     - [SLP, Corollary 1.3] states the failure for the form κ'|E|^c(log(e/|E|))^{c−1} directly. This is the case
       p = 1 − c < 2(1 − c).
   - (c) "We are not aware of later work on this problem." becomes "Apart from \cite{SLP}, we are not aware of later
     work on this problem.". [SLP] is later work on the problem, and [SLP] in turn reports no work on it other than
     this paper.
   - Unchanged: the paragraph's first sentence (what Theorem 2.2 shows) and its last sentence ("The examples are
     elementary; their only purpose is to show that the ideal bound cannot be rescued by a constant.").

7. **Bibliography, [SLP]** (new l. 797–800, between [PL] and [Zb], in the alphabetical order of labels). New entry:
   ```
   \bibitem[SLP]{SLP}
   Curated by Paata Ivanisvili, \emph{Sublevel sets of logarithmic potentials on an interval: the
   sharp order}, preprint, 2026.
   ```
   The entry has the same form as [AP]. The text calls [SLP] "the companion paper".

No statement or proof changed, and all numbering (sections, results, equations) is unchanged. In particular, what
§2 proves is unchanged: Proposition 2.1, Theorem 2.2, Corollary 2.3, Remarks 2.4 and 2.5, and the conventions. The
introduction's summary of §2 is also unchanged.

### Checked and not changed

- Introduction (new l. 68–92). No sentence calls the bounded versions of §4, the bound |E|^{c+ε} or the sharp order
  open or unproved.
  - "in all three cases the problem that the authors presumably had in mind is untouched by our examples"
    (new l. 77–78) is still true for §§1, 2 and 4, and is kept.
  - Item 2 of the list (new l. 84–86) states what §2 proves: "along our examples the loss is at least a power of
    log(1/|E|)". It is kept.
  - Item (4) of the list states only the negative answer without a uniform bound, and is kept.
- §2 apart from "Scope and novelty" (new l. 246–405) is unchanged.
  - The BNS quotation and the conventions are kept.
  - Corollary 2.3 (new l. 368) says "the ideal bound fails by a factor at least of order (log(1/|E|))^{1−c}". This is
    what §2 proves, and it is consistent with [SLP], where the loss can be of order (log(1/|E|))^{2(1−c)}.
  - Remark 2.5 (polynomials) is kept. [SLP] leaves open whether polynomials attain its order (its §1.4, "Scope").
- §4 introduction (new l. 537–542, after the quotation). It says what the examples prove and calls nothing open, so
  it is kept.
- The statements, proofs and Remark 4.6 of §4 are unchanged. The paper has no conclusion section. The
  acknowledgment line and the author line are unchanged.
- "They are elementary, and we found no literature on the problem." (§4 "Scope and novelty", new l. 691) is kept.
  It refers to literature other than the project's own papers; [AP] likewise found no literature on Nazarov's
  question (its §1.4).
- The abstract's item (1) ("the separated bump conjecture is not affected"), §1 and §3 are outside both corrections
  and are unchanged.

### Build and checks

- Build: `main.tex` was copied to a scratch directory under /tmp, so auxiliary files stay out of the repository.
  There, `taskset -c 0 timeout 600 nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error main.tex` was run
  four times; every pass exits 0.
- Final log (checked by grep): no errors, no LaTeX or package warnings, no overfull or underfull boxes, and no
  undefined or multiply defined references or citations. The only matches are package-info lines of `infwarerr`,
  `rerunfilecheck` and `uniquecounter`.
- Citations: [AP] resolves at all four places, once in the abstract and three times in §4. [SLP] resolves at all
  seven places, once in the abstract and six times in §2 "Scope and novelty".
- PDF: 9 pages, unchanged. The abstract still fits on page 1, §2 "Scope and novelty" is on page 5, and the
  bibliography still ends on page 9.
- PDF metadata: Title "Four remarks on questions of F. Nazarov and coauthors", Author "Curated by Paata
  Ivanisvili", Creator and Producer empty, no engine banner.
- md5 (version 2, final state): `main.tex` 3adcb650ed788a190f6e259375d08c02, `main.pdf`
  35860e046b54bec72d92c0c2ec8f5334. The PDF md5 is that of the shipped file; any rebuild changes it (embedded dates
  and ID).
- Superseded intermediate state of version 2: `main.tex` c37a523a2e31f240e3ce07f2eecfe983, `main.pdf`
  1bef0e42525c3111f4fc625f3788d303, 9 pp. It had the §4 correction only (items 1–4) and was replaced by the final
  state before any audit.
- Scan of `main.tex` and of the PDF text: company or product names occur only in the prescribed acknowledgment
  line, and there are no e-mail addresses.
- Files edited: `main.tex`, `main.pdf`, `STATUS.md` (part "Version 2 (correction)" appended, then extended) and this
  file (this section appended, then extended). The audit files are untouched. No git write commands were run.

## Version 2.1 (21:50 PT, 21 December 2026): status of the range 1 < p < n/(n−2) in §3

Reason: the paper called this range open as far as we know; it has been settled since (sheet N023, `targets/centered-lerner-inequality/AUDIT.md`).
Two places of `main.tex` differ from version 2.

1. §3 "Scope and novelty".
   - Old: "For balls and $n\ge3$ it holds for $p$ sufficiently close to $1$ \cite[\S1]{IZ}, \cite[\S1]{Zb}, and the full range $1<p<n/(n-2)$ is, as far as we know, open."
   - New: "For balls and $n\ge3$ it holds for $p$ sufficiently close to $1$ \cite[\S1]{IZ}, \cite[\S1]{Zb}; the full range $1<p<n/(n-2)$ was open when this paper was written, and
     the inequality has been proved there since, for all $K$, with a constant independent of $K$ \cite{N023}."
2. Bibliography: new entry [N023] (problem sheet N023, with proof, December 2026), in the form used for sheet N095 in `paper/nodal-upper-tail-ensembles`.

The abstract, the introduction and Remark 3.2 say only that the endpoint lies outside the range asked about, and that the truncation gives no information inside the range; they stay correct.
Build: four pdflatex passes in a scratch directory, `TZ=America/Los_Angeles`; no warnings, no over- or underfull boxes, no undefined references. 9 pages, metadata unchanged.
md5: `main.tex` 19b5867b52c91009a069ed8b1fcae276, `main.pdf` fa734ae1f14c1aee89209243c0fee2e0.

## Version 2.2 (01:31 PT, 22 December 2026): the one-sided (separated) bump conjecture is proved; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 3; sheets N020 and N021.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 2.2, 22 December 2026}`
2. Section 1, "Scope and novelty", the separated bump conjecture.
   - Old: `imply the bound. It
is open in the refereed literature; Lerner \cite{Ler22} writes ``This conjecture is still
open.'' A recent unrefereed preprint \cite{Zho} claims a proof in $L^2$ for a class of doubling
Young functions, first for sparse operators and then, through sparse domination, for
Calder\'on--Zygmund operators, and outlines an argument that removes the doubling assumption; we
have not checked it. Our example`
   - New: `imply the bound.
Lerner \cite{Ler22} wrote in 2022: ``This conjecture is still open.'' It has been proved since, for
every convex increasing $\Phi$ with $\int^\infty\dd t/\Phi(t)<\infty$, in every dimension. The first
complete proof for all Young functions and all $1<p<\infty$ is due to M.~Pavlov \cite{Pav} (public
since 20 December 2026). Before, Y.~Zhou \cite{Zho} (October and November 2026) proved the
conjecture for a class of doubling $\Phi$ and outlined the general case. Both are unrefereed preprints. An independent
and shorter proof of 21 December 2026 is on the problem sheet \cite{N020}. Our example`
3. Bibliography, entry [Zho].
   - Old: `unrefereed preprint (2026),
arXiv:2610.35949.`
   - New: `unrefereed preprint
(24 October 2026; version~2 of 8 November 2026), arXiv:2610.35949.`
4. Bibliography, new entry [N020].
   - Old: `\bibitem[N023]{N023}`
   - New: `\bibitem[N020]{N020}
Curated by Paata Ivanisvili, \emph{The one-sided (separated) bump conjecture}, problem sheet N020 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N023]{N023}`
5. Bibliography, new entry [Pav].
   - Old: `\bibitem[P\'er94]{Per94}`
   - New: `\bibitem[Pav]{Pav}
M.~Pavlov, \emph{Entropy packing and the separated Orlicz bump conjecture}, unrefereed preprint, version~1.0 (public since 20 December 2026), Zenodo, DOI 10.5281/zenodo.25449018.

\bibitem[P\'er94]{Per94}`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged.

md5: `main.tex` 05acc92e18ced697129cf410f2b85cc8, `main.pdf` 6b117fcea10ce1cc7b5d9d2045cdd038. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
