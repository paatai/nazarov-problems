Curated by Paata Ivanisvili

# Revisions: factory-moments (P047-Q2, problem N186)

## Version 2 (23:26 PT, 21 December 2026): Conjecture D withdrawn, open problems answered, credits

- Version 1, revision 1: `main.tex` md5 `9ea6c89d47e929bfbb3892bbfb89e915` (788 lines), 18 pages (commit 83e3b1e2).
- Version 2: `main.tex` md5 `d5a2bc6d09c96952235fed7fdb9b2325` (890 lines), `main.pdf` md5 `d3e46b59a597ba0cd254d6058dc5ecec`, 21 pages.
- Reasons, comparison with the older literature and list of checks: `catalog/recheck/paper_credit_updates_B.md`.
- All changes were made by exact string replacement. Sections 2 and 4 are byte-identical to version 1; in Sections 3 and 5 only Remarks 3.3 and 5.4 changed, and Proposition 5.5 was added.

1. Abstract: cusp.
   - Old: "in fact every factory for it whose tails are $O(n^{-\alpha})$ uniformly for $p\in[\frac18,\frac78]$ has $\E_{1/2}N^\alpha=\infty$."
   - New: "in fact every factory for it has $\E_{1/2}N^\alpha=\infty$."
2. Abstract: conjecture.
   - Old: "The characterization remains open. We conjecture one in terms of local polynomial approximation at the scale $\Delta_n(p)=\max\{\sqrt{p(1-p)/n},1/n\}$, uniformly in $p$, and show that it is consistent with all these examples; the conjecture, the cusp for $\alpha\ge1$ with $2\alpha\notin2\N$, and the pointwise version of the question are open."
   - New: "We also study a condition on local polynomial approximation at the scale $\Delta_n(p)=\max\{\sqrt{p(1-p)/n},1/n\}$, uniformly in $p$. It is implied by the Besov-type condition and agrees with all these examples, and in the first version of this paper we conjectured that it characterizes uniformly finite $\alpha$-th moments. This is false in both directions, by results of C.~D.~Long (unrefereed preprint, 2026): the condition is not necessary for $\alpha\ge1$, for which we give a short proof, and it is not sufficient for any $\alpha>0$. A characterization by the smoothness of $f$ remains open."
3. Introduction, after Proposition C.
   - Old: "(Remark~\ref{rem:satisfiable}). \begin{corL}{C1}"
   - New: "(Remark~\ref{rem:satisfiable}). It is not needed for the conclusion: every algorithm that simulates $f_0$ on $[1/8,7/8]$ has $\E_{1/2}N^\alpha=\infty$ (Proposition~\ref{prop:cusppoint}). \begin{corL}{C1}"
4. Introduction, end of Results.
   - Old: "For $\alpha\ge1$ with $2\alpha\notin2\N$ we do not know whether the cusp satisfies \Ucond{} (for $2\alpha\in2\N$ it is a polynomial and satisfies \Ucond{} by Theorem~\ref{thm:A}), and nothing proved here excludes that, for $\alpha\ge1$, \Ucond{} is equivalent to $E_k(f)=O(k^{-2\alpha})$. In Section~\ref{sec:D} we propose a characterization, Conjecture~\ref{conj:D}, in terms of local approximation numbers $e_n(f;p)$, the error of approximation of $f$ near $p$ by polynomials of a fixed degree $q$, with weight $(1+|y-p|/\Delta_n(p))^{-(2q+2)}$. The conjecture asks for a bound on $\sup_p\sum_\ell2^{\ell\alpha}e_{2^\ell}(f;p)$, with the supremum outside the sum. We prove that it is consistent with Theorems~\ref{thm:A} and~\ref{thm:B} and Proposition~\ref{prop:C} (Proposition~\ref{prop:D})."
   - New: "For $\alpha\ge1$ our proofs do not decide whether the cusp satisfies \Ucond. After the first version of this paper had been written, C.~D.~Long \cite{Lon} answered the questions that it had left open, except for a characterization by the smoothness of $f$. That preprint is not refereed; we have checked the proofs of all results that we quote from it. It proves that the cusp fails \Ucond, and even \Pcond, for every $\alpha>0$ with $2\alpha\notin2\N$ \cite[Theorem~2.1]{Lon} (for $2\alpha\in2\N$ the cusp is a polynomial and satisfies \Ucond{} by Theorem~\ref{thm:A}), and that the conclusions of Corollary~\ref{cor:C1} hold for every $\alpha>0$ \cite[Proposition~2.8]{Lon}. In particular, \Ucond{} is not equivalent to $E_k(f)=O(k^{-2\alpha})$ for any $\alpha>0$. In Section~\ref{sec:D} we study a condition \Lcond{} on local approximation numbers $e_n(f;p)$, the error of approximation of $f$ near $p$ by polynomials of a fixed degree $q$, with weight $(1+|y-p|/\Delta_n(p))^{-(2q+2)}$. It asks for a bound on $\sup_p\sum_\ell2^{\ell\alpha}e_{2^\ell}(f;p)$, with the supremum outside the sum. It is implied by \Bcond, holds for the functions of Theorem~\ref{thm:B} and fails for the cusp (Proposition~\ref{prop:D}). In the first version of this paper we conjectured that \Lcond{} is equivalent to \Ucond. This is false in both directions \cite[Theorems~2.2 and~2.5]{Lon}. For $\alpha\ge1$, \Ucond{} does not imply \Lcond, because of the endpoints of $[0,1]$; we give a short proof (Proposition~\ref{prop:notnec}). For no $\alpha>0$ does \Lcond{} imply \Ucond{} (Theorem~\ref{thm:notsuff}). For $0<\alpha<1$, \Ucond{} does imply \Lcond{} \cite[Proposition~2.4]{Lon}."
5. Context: (1.6).
   - Old: "show that neither implication can be reversed, the second one for $0<\alpha<1$. In"
   - New: "show that neither implication can be reversed, the second one for $0<\alpha<1$ (for every $\alpha>0$ by \cite[Proposition~2.8]{Lon}). In"
6. Scope, last part.
   - Old: "It does not refute a Besov-type criterion that is local, at the scale $\Delta_n(p)$, and uniform in $p$. Conjecture~\ref{conj:D} is such a criterion, and we prove only that it is consistent with our examples. Open are: Conjecture~\ref{conj:D}; whether the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails \Ucond{} when $\alpha\ge1$ and $2\alpha\notin2\N$; and the pointwise condition \Pcond, about which we prove nothing beyond the remarks of Section~\ref{sec:pointwise}, not even for the cusp with $0<\alpha<1$. The"
   - New: "A natural replacement is a Besov-type criterion that is local, at the scale $\Delta_n(p)$, and uniform in $p$. The simplest one, \Lcond, is not correct either (Section~\ref{sec:false}). What remains open is described in Section~\ref{sec:open}. The"
7. Novelty.
   - Old: "As far as we can tell, Theorem~\ref{thm:B}, Proposition~\ref{prop:C}(b) and~(c), and Corollary~\ref{cor:C1} are new; Theorem~\ref{thm:A} is not new in substance, and Proposition~\ref{prop:C}(a) is classical. Among the works citing \cite{HNP} or \cite{NP} that we found (search up to December 2026), none contains results"
   - New: "Theorem~\ref{thm:A} is not new in substance, and Proposition~\ref{prop:C}(a) is classical. If only the tosses of the $p$-coin are counted, the implication from \Bcond{} to \Ucond{} is also contained in a manuscript of 25~November 2026 \cite{An} (not refereed), which treats algorithms whose number of tosses is drawn in advance, independently of the tosses, and proves that for them \Bcond{} is necessary and sufficient. As far as we can tell, Theorem~\ref{thm:B}, Proposition~\ref{prop:C}(b) and~(c), and Corollary~\ref{cor:C1} were new in the first version of this paper (8~December 2026), with one reservation. A public archive of machine-checked proofs \cite{TT}, not refereed and not checked by us, contains since 12~October 2026 a lower bound for $\E_pN^{\beta/2}$ for algorithms that approximate a function with a one-sided power singularity of non-integer order $\beta$ at $p$. For $2\alpha\ne1$ it appears to contain Proposition~\ref{prop:C}(c), and even Proposition~\ref{prop:cusppoint}. The later preprint \cite{Lon} (12~December 2026) contains stronger forms of Proposition~\ref{prop:C}(b) and~(c) and of Corollary~\ref{cor:C1}, and another construction of functions as in Theorem~\ref{thm:B}. It also contains Proposition~\ref{prop:cusppoint}, for which we give a different proof. The negative results of Section~\ref{sec:false} are due to Long. Among the other works citing \cite{HNP} or \cite{NP} that we found (search up to December 2026), none contains results"
8. Organization; Changes in version 2.
   - Old: "Section~\ref{sec:D} discusses \Pcond, states Conjecture~\ref{conj:D} with what we can prove towards it, and lists open problems."
   - New: "Section~\ref{sec:D} discusses \Pcond{} and the local condition \Lcond, shows that \Lcond{} does not characterize \Ucond, and says what remains open. \subsection*{Changes in version 2} Theorems~\ref{thm:A} and~\ref{thm:B}, Proposition~\ref{prop:C}, Corollary~\ref{cor:C1} and their proofs are unchanged. Conjecture~D of the first version is withdrawn, together with the two auxiliary statements (D1) and (D2) that were proposed as steps towards it. The comparison with sequential tests, Proposition~\ref{prop:cusppoint} and Section~\ref{sec:false} are new, and the list of open problems has been replaced."
9. Remark 3.3.
   - Old: "\] Condition \Ucond{} only asks for $\sup_p\sum_nn^{\alpha-1}\Pb_p(N>n)<\infty$, and by Theorem~\ref{thm:B} it is strictly weaker than \Bcond. We do not know whether the stronger condition, for some factory, implies \Bcond{} (Section~\ref{sec:open})."
   - New: "\] Conversely, if some factory for $f$ satisfies this stronger condition, then $f$ satisfies \Bcond{} \cite[Proposition~2.3]{Lon}. So \Bcond{} characterizes the existence of a factory with the supremum inside the sum. Condition \Ucond{} only asks for $\sup_p\sum_nn^{\alpha-1}\Pb_p(N>n)<\infty$, and by Theorem~\ref{thm:B} it is strictly weaker than \Bcond."
10. Section 7.1, last sentences.
   - Old: "We know no necessary condition for \Pcond{} beyond continuity. The proof of Proposition~\ref{prop:C}(b) needs a tail bound on a neighbourhood of $\frac12$: without it, Lemma~\ref{lem:C0} with $\Omega=1$ (the coefficients of $h_n$ lie in $[0,1]$) gives only $|h_n''|\le K_0n$ on $[1/4,3/4]$, and the second-difference argument gives nothing. In particular, we do not know whether the cusp of Proposition~\ref{prop:C} satisfies \Pcond."
   - New: "Necessary conditions for \Pcond{} are known. For $\alpha\ge1$, $f$ has to be differentiable in $(0,1)$, by the theorem of Abraham \cite[Proposition~1]{Be} quoted in Section~\ref{sec:intro}. For every $\alpha>0$, Long \cite[Theorem~2.1]{Lon} proved the following. Let $p\in(0,1)$, let an algorithm output $1$ with probability $f(y)$ for all $y$ in a neighbourhood of $p$, and let $\E_pN^\alpha<\infty$. Then, for every $H>0$ and every integer $q$ with $q+1>2\alpha$, \[ \sum_{\ell\ge\ell_0}2^{\ell\alpha}\min_{P\in\Pi_q}\,\sup_{|y-p|\le H\Delta_{2^\ell}(p)}|f(y)-P(y)|<\infty , \] where $\ell_0$ is so large that all intervals lie in the neighbourhood. In particular the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails \Pcond{} for every $\alpha>0$ with $2\alpha\notin2\N$. For $0<\alpha<1$ this is Proposition~\ref{prop:cusppoint}; the proof of Proposition~\ref{prop:C}(b) does not give it, because without a tail bound on a neighbourhood of $\frac12$ Lemma~\ref{lem:C0} yields only $|h_n''|\le K_0n$ on $[1/4,3/4]$. Condition \Pcond{} is much weaker than \Ucond: there is a function that satisfies \Pcond{} for all $\alpha>0$ with one and the same factory, and \Ucond{} for no $\alpha>0$ \cite[Proposition~1.2]{Lon}."
11. Acknowledgments.
   - Old: "This work was done with Grok Bot and Cursor agents."
   - New: "The proofs in this paper were generated using Grok Bot using Grok Build."
12. Remark 5.4, last sentence.
   - Old: "Whether the cusp fails \Ucond{} for $\alpha\ge1$, $2\alpha\notin2\N$, is open; Conjecture~\ref{conj:D} predicts that it does (Proposition~\ref{prop:D}(c))."
   - New: "The cusp nevertheless fails \Ucond, and even \Pcond, for all $\alpha\ge1$ with $2\alpha\notin2\N$ \cite[Theorem~2.1]{Lon}. In the proof given there, the polynomials $\Pb_p(m/2<N\le m,\text{ output }1)$, which have nonnegative Bernstein coefficients, are bounded on circles in the complex plane, and Cauchy's estimates take the place of the second differences."
13. New: Proposition 5.5 with proof, after Remark 5.4.
14. New: subsection "Sequential tests" in Section 1; the first sentence of "Scope" now ends with "by the smoothness of $f$".
15. Section 7.3 "The conjecture" (Conjecture D, Remark 7.3, (D1), (D2)) replaced by "The local condition does not characterize (U)" (Proposition 7.3, Theorem 7.4, Remark 7.5). Section 7.4 "Open problems" replaced by "What remains open".
16. References added: [An], [Be], [Fa], [Ho60], [LC], [Lon], [RS], [Si], [TT]. Version line added; the unused environment for the conjecture removed from the preamble.

Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Revision 1 (2026-12-08 10:15 PT)

- Audited version: `main.tex` md5 `d7664c69673134439cd2e4ec64d5e8df`, `main.pdf` md5
  `486e39e7a9869f47c0602cbccaa877f8` (18 pages).
- Revised version: `main.tex` md5 `9ea6c89d47e929bfbb3892bbfb89e915` (788 lines), `main.pdf` md5
  `6412808d4fa19d5398e09af09c14db3b` (18 pages).
- Line numbers below refer to the revised `main.tex`. No line was added or removed, so they are also
  the line numbers of the audited version. For Fix 1, audit 1 gives lines 383, 384 and 108; in the
  file these sentences are on lines 384, 385 and 109. All replacements were applied by exact string
  match, with the auditors' texts.
- No statement, proof or constant was changed.

### Required changes

1. Audit 1, Fix 1(a). Line 384, title of Remark 3.1: `[Taylor's construction]` became
   `[Taylor's construction; a sketch]`.
2. Audit 1, Fix 1(b). Line 385, first sentence of Remark 3.1:
   "Theorem A is a routine consequence of Taylor's construction [Ta, Section 3]." became
   "We sketch how Theorem A also follows from Taylor's construction [Ta, Section 3]. The sketch is
   not used elsewhere in this paper; Theorem A is proved in full above."
3. Audit 1, Fix 1(c). Line 109, paragraph after Theorem A: "(Remark 3.1)" became
   "(sketched in Remark 3.1)".
4. Audit 1, Fix 2. Line 647, Section 6, last sentence of the paragraph on Proposition C(b):
   "...; for M=16 the computed range does not show the limit." became "... . They do not show the
   limit as J -> infinity: at the largest J computed every value is still decreasing, by about 1% per
   step for M=1, by about 3% and 6% per step for M=4 and alpha=1/2 and 1/4, and by about 30% per step
   for M=16." The percentages were re-checked against the shipped outputs in `code/`: -1.0% and -0.9%
   (M=1), -2.8% and -5.9% (M=4), -29% (M=16).
5. Audit 2, R1. Line 151, Section 1, "Context": "In his counting ... His necessity part" became
   "In Taylor's counting ... Taylor's necessity part".
6. Audit 2, R2(a). Line 53, last sentence of the abstract: "the cusp for alpha >= 1" became
   "the cusp for alpha >= 1 with 2 alpha not in 2N".
7. Audit 2, R2(b). Line 144, Section 1, end of the paragraph after Corollary C1: "For alpha >= 1 we
   do not know whether the cusp satisfies (U_alpha), and nothing proved here" became "For alpha >= 1
   with 2 alpha not in 2N we do not know whether the cusp satisfies (U_alpha) (for 2 alpha in 2N it is
   a polynomial and satisfies (U_alpha) by Theorem A), and nothing proved here". This is the auditor's
   exact text, including its parenthesis; the rest of the sentence is unchanged.

### Optional changes applied (pure wording, improving accuracy)

8. Audit 1, R2. Line 625, Remark 5.2: "is of the largest order permitted for f_0 by
   [Ta, Theorem 1.1]" became "decays at the fastest power rate permitted for f_0 by
   [Ta, Theorem 1.1]".
9. Audit 1, R3. Line 641, Section 6: "for n in {4,16,64,256,1024} and all k" became
   "for n in {4,16,64,256,1024} (for Step 2(a), n >= 16) and all k". Checked:
   `check_lemma_4_1_barriers.py` tests Step 2(a) for n in {16, 64, 256, 1024} only.
10. Audit 2, O1. Line 53, abstract: "whose tails are O(n^-alpha) uniformly near 1/2" became "whose
    tails are O(n^-alpha) uniformly for p in [1/8, 7/8]". This is exactly the hypothesis of
    Proposition C(b).
11. Audit 2, O2. Line 641, Section 6: "holds with minimal relative margins 0.079, 0.145, 0.231,
    0.363 and 0.608 for" became "holds with minimal margins 0.079, 0.145, 0.231, 0.363 and 0.608,
    measured as (left side minus right side) divided by K((x-xi) sqrt(2n)/c_0), for". Checked: the
    script divides by this quantity.

### Optional change declined

- Audit 1, R1 (Remark 3.1, the number of rounds). It replaces the sentence on fair tosses by a new
  argument: unused tosses are kept for later use, so the number of rounds is at most the number of
  p-tosses plus the number of fair tosses. The argument is correct, but it changes the content of the
  sketch and not just its wording, so it is not applied. Remark 3.1 is now labelled a sketch, and
  nothing in the paper uses it.

### Unchanged by the auditors' own assessment

- Audit 1, "Notes needing no change". In the proof of Proposition 7.2(b) the extra factor 2^alpha
  makes the stated bound larger, and it remains correct. "Exact rational arithmetic" in Section 6
  refers to the Bernstein coefficients.

### Build

- pdflatex, four passes, run in a scratch directory; only `main.pdf` was copied here.
- The log has no warnings, no undefined references or citations and no overfull or underfull boxes.
- 18 pages. PDF metadata is unchanged: the title, Author "Curated by Paata Ivanisvili", and empty
  Creator and Producer.
- No auxiliary files are in this directory. The author line and the acknowledgment are unchanged.

### STATUS.md

- Updated: the md5 values, the audit record and the status line.
- Also corrected, as audit 2 (section F) noted:
  - the Scope list now reads "the cusp for alpha >= 1 with 2 alpha not in 2N";
  - the Theorem A row now reads "in Taylor's counting";
  - the source of the [DL] chapter check is stated precisely;
  - the numerics note is updated.
