Curated by Paata Ivanisvili

# Corrections of credit in four papers, part B

Monday 21 December 2026, 22:58 to 23:30 PT. Papers: `factory-moments` (N186; version 2), `saw-maximal-paths` (N210; version 1.1), `packing-cantor-sums` (N191; version 1.1), `nazarov-q9` (N237; version 1.1). All four build without warnings, undefined references, overfull or underfull boxes. In all four the acknowledgment is now the prescribed sentence, and version number and date are printed on the first page. Nothing else was changed.

| Paper | Version | Pages | `main.tex` md5 | `main.pdf` md5 |
|---|---|---|---|---|
| factory-moments | 2 | 21 (was 18) | `d5a2bc6d09c96952235fed7fdb9b2325` | `d3e46b59a597ba0cd254d6058dc5ecec` |
| saw-maximal-paths | 1.1 | 20 (was 19) | `f8a626daa21ea436d89d84e510b60af9` | `d6df87623ae171631f86bf527fda4d00` |
| packing-cantor-sums | 1.1 | 15 | `a9b546860b5de23076a6422fc83ab359` | `f8ca43ffc67bb2ecf51379aa14918d4e` |
| nazarov-q9 | 1.1 | 19 | `d300a4481eb1e1de9d0b29732da1e764` | `b11080b44f10114ac8bf8221eef3f6c2` |

The versions before this change are in commit aaeca029. Commit c93d8874 (23:21 PT) contains an unfinished intermediate copy of the four papers; the md5 values above are those of the final files.

**`factory-moments` needs a new paper audit.** Version 2 contains two short proofs that the two audits of version 1 have not seen (Propositions 5.5 and 7.3). The other three papers got one passage each and keep their status.

## 1. `paper/factory-moments`, version 2

### 1.1 Is anything of ours already contained in the older works?

I compared every numbered result with Le Cam 1955 (Theorem 2, Lemmas 3, 4), Hoeffding 1960 (inequality (1.4) in the numbering of Simons 1967), Abraham 1969 in Berk 1975 (Proposition 1), Farrell 1964 (Theorem 1) and Robbins–Siegmund 1974 (Section 5). **None of our theorems is contained in them.** But they contain facts that version 1 credited to later authors or called unknown. Three later or parallel unrefereed works do overlap with us.

| Result of the paper | Older works (1955–1975) | Unrefereed works of 2026 |
|---|---|---|
| Theorem A: (B) implies (U), explicit tail | not contained: no sufficient condition on f in any of them | contained in substance in Taylor's preprint (already said in version 1). If only p-tosses are counted, the implication is also in the anonymous manuscript of 25 November 2026 on nonadaptive rules (Theorem M there). **New credit** |
| Theorem B: (U) does not imply (B), all α > 0 | not contained | later: another construction in Long, Proposition 2.8 |
| Proposition C(a): order of approximation of the cusp | classical, as said | – |
| Proposition C(b), (c): the cusp fails (U), 0 < α < 1 | not contained. For α ≤ 1/2 the cusp is not differentiable, and Abraham's theorem gives E N = ∞ at 1/2; we have E N^α = ∞, which is stronger. For 1/2 < α < 1 Hoeffding and Abraham give nothing | a machine-checked archive (12 October 2026, **before** version 1) appears to contain (c) for 2α ≠ 1. **New credit.** Later and stronger: Long, Theorem 2.1 |
| Corollary C1: E_k(f) does not determine (U), 0 < α < 1 | not contained | later and stronger: Long, Proposition 2.8 (all α > 0) |
| Propositions 7.1, 7.2: local approximation numbers | not contained | – |
| Lemmas of Sections 2–5 | not contained; technical | Lemma 2.9 is the one-coin case of a lemma of Taylor (already said) |
| Conjecture D (withdrawn) | Farrell's theorem already shows an iterated logarithm that a local sum cannot see | false in both directions: Long, Theorems 2.2, 2.5 |

What version 1 had wrong or attributed too late:

1. "We know no necessary condition for (P) beyond continuity": wrong for α ≥ 1. Differentiability in (0,1) is necessary (Abraham 1969, Berk 1975).
2. The Lipschitz bound for bounded E N was credited to Nacu and Peres (2005) only. It is a special case of Hoeffding's inequality of 1960. The paper now says so, with a two-line proof.
3. "None [of the works that we found] contains results on finite moments": no longer true, see the table.

### 1.2 What replaces Conjecture D

- *Not necessary for α ≥ 1:* Proposition 7.3 with a complete proof of about 25 lines. It is Long's Theorem 2.2. I wrote one example for all α ≥ 1 in place of the two in the preprint (α integral or not). Numerical check for α = 1, 1.5, 2, 2.7: the α-th moment stays below the bound in the proof, and the rescaled local errors at 0 converge to positive limits.
- *Not sufficient for any α > 0:* Theorem 7.4, by citation of Long's Theorem 2.5 ("unrefereed preprint; we have checked both proofs"), with a sketch of the idea. The proof takes two and a half pages, so I did not copy it.
- *Necessary for 0 < α < 1:* by citation (Long, Proposition 2.4).
- *Open problem 3, the cusp and (P):* new Proposition 5.5 with a proof of 15 lines: every algorithm for the cusp has E N^α = ∞ at 1/2, 0 < α < 1, without the hypothesis on the tails. This is the project's own second-pass result (`targets/factory-moments/constructor_B.md`, Theorem 3 and Corollary 7), verified by hostile audit B and blind reconstruction B on 20 December. It is credited to Long's Theorem 2.1, which contains it.
- Open problems 1, 2 and 4 are also answered by Long, so I corrected them too, not only problem 3. Leaving them as "open" would have been false.

**Proofs of Long's preprint that I went through line by line for this revision:** Theorems 1.1, 2.1, 2.2, 2.5 (with Lemma 2.6), Propositions 1.2, 2.3, 2.4, 2.8, and the remarks that (D1) and (D2) are false. No gap found. Proposition 2.7 was not checked and is not quoted.

### 1.3 Changes, old and new text

**1. Abstract, the cusp**
- Old: "in fact every factory for it whose tails are $O(n^{-\alpha})$ uniformly for $p\in[\frac18,\frac78]$ has $\E_{1/2}N^\alpha=\infty$."
- New: "in fact every factory for it has $\E_{1/2}N^\alpha=\infty$."
- Why: Proposition 5.5 removes the hypothesis.

**2. Abstract, last sentences**
- Old: "The characterization remains open. We conjecture one in terms of local polynomial approximation at the scale $\Delta_n(p)=\max\{\sqrt{p(1-p)/n},1/n\}$, uniformly in $p$, and show that it is consistent with all these examples; the conjecture, the cusp for $\alpha\ge1$ with $2\alpha\notin2\N$, and the pointwise version of the question are open."
- New: "We also study a condition on local polynomial approximation at the scale $\Delta_n(p)=\max\{\sqrt{p(1-p)/n},1/n\}$, uniformly in $p$. It is implied by the Besov-type condition and agrees with all these examples, and in the first version of this paper we conjectured that it characterizes uniformly finite $\alpha$-th moments. This is false in both directions, by results of C.~D.~Long (unrefereed preprint, 2026): the condition is not necessary for $\alpha\ge1$, for which we give a short proof, and it is not sufficient for any $\alpha>0$. A characterization by the smoothness of $f$ remains open."
- Why: the conjecture is false, and the two other questions are answered.

**3. Section 1, after Proposition C**
- Old: (nothing after "(Remark 5.2).")
- New: "It is not needed for the conclusion: every algorithm that simulates $f_0$ on $[1/8,7/8]$ has $\E_{1/2}N^\alpha=\infty$ (Proposition 5.5)."
- Why: as 1.

**4. Section 1, end of Results**
- Old: "For $\alpha\ge1$ with $2\alpha\notin2\N$ we do not know whether the cusp satisfies \Ucond{} (for $2\alpha\in2\N$ it is a polynomial and satisfies \Ucond{} by Theorem~\ref{thm:A}), and nothing proved here excludes that, for $\alpha\ge1$, \Ucond{} is equivalent to $E_k(f)=O(k^{-2\alpha})$. In Section~\ref{sec:D} we propose a characterization, Conjecture~\ref{conj:D}, in terms of local approximation numbers $e_n(f;p)$, the error of approximation of $f$ near $p$ by polynomials of a fixed degree $q$, with weight $(1+|y-p|/\Delta_n(p))^{-(2q+2)}$. The conjecture asks for a bound on $\sup_p\sum_\ell2^{\ell\alpha}e_{2^\ell}(f;p)$, with the supremum outside the sum. We prove that it is consistent with Theorems~\ref{thm:A} and~\ref{thm:B} and Proposition~\ref{prop:C} (Proposition~\ref{prop:D})."
- New: "For $\alpha\ge1$ our proofs do not decide whether the cusp satisfies \Ucond. After the first version of this paper had been written, C.~D.~Long \cite{Lon} answered the questions that it had left open, except for a characterization by the smoothness of $f$. That preprint is not refereed; we have checked the proofs of all results that we quote from it. It proves that the cusp fails \Ucond, and even \Pcond, for every $\alpha>0$ with $2\alpha\notin2\N$ \cite[Theorem~2.1]{Lon} (for $2\alpha\in2\N$ the cusp is a polynomial and satisfies \Ucond{} by Theorem~\ref{thm:A}), and that the conclusions of Corollary~\ref{cor:C1} hold for every $\alpha>0$ \cite[Proposition~2.8]{Lon}. In particular, \Ucond{} is not equivalent to $E_k(f)=O(k^{-2\alpha})$ for any $\alpha>0$. In Section~\ref{sec:D} we study a condition \Lcond{} on local approximation numbers $e_n(f;p)$, the error of approximation of $f$ near $p$ by polynomials of a fixed degree $q$, with weight $(1+|y-p|/\Delta_n(p))^{-(2q+2)}$. It asks for a bound on $\sup_p\sum_\ell2^{\ell\alpha}e_{2^\ell}(f;p)$, with the supremum outside the sum. It is implied by \Bcond, holds for the functions of Theorem~\ref{thm:B} and fails for the cusp (Proposition~\ref{prop:D}). In the first version of this paper we conjectured that \Lcond{} is equivalent to \Ucond. This is false in both directions \cite[Theorems~2.2 and~2.5]{Lon}. For $\alpha\ge1$, \Ucond{} does not imply \Lcond, because of the endpoints of $[0,1]$; we give a short proof (Proposition~\ref{prop:notnec}). For no $\alpha>0$ does \Lcond{} imply \Ucond{} (Theorem~\ref{thm:notsuff}). For $0<\alpha<1$, \Ucond{} does imply \Lcond{} \cite[Proposition~2.4]{Lon}."
- Why: answered by Long; the conjecture is withdrawn.

**5. Section 1, Context, after (1.5)**
- Old: "... the second one for $0<\alpha<1$."
- New: "... the second one for $0<\alpha<1$ (for every $\alpha>0$ by \cite[Proposition~2.8]{Lon})."
- Why: later result.

**6. Section 1, new subsection "Sequential tests"**
- Old: (missing)
- New: a list of four items: Hoeffding 1960 (inequality (1.6), with proof), Abraham 1969 / Berk 1975, Farrell 1964 with Robbins–Siegmund 1974, Le Cam 1955; then a paragraph that compares them with the results of the paper (Section 1.1 above in short) and names the wrong remark of version 1.
- Why: the missing credits.

**7. Section 1, Scope**
- Old: "we do not characterize (U) or (P). ... It does not refute a Besov-type criterion that is local, at the scale $\Delta_n(p)$, and uniform in $p$. Conjecture~\ref{conj:D} is such a criterion, and we prove only that it is consistent with our examples. Open are: Conjecture~\ref{conj:D}; whether the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails \Ucond{} when $\alpha\ge1$ and $2\alpha\notin2\N$; and the pointwise condition \Pcond, about which we prove nothing beyond the remarks of Section~\ref{sec:pointwise}, not even for the cusp with $0<\alpha<1$."
- New: "we do not characterize (U) or (P) by the smoothness of $f$. ... A natural replacement is a Besov-type criterion that is local, at the scale $\Delta_n(p)$, and uniform in $p$. The simplest one, \Lcond, is not correct either (Section~\ref{sec:false}). What remains open is described in Section~\ref{sec:open}."
- Why: the conjecture is false; a dual characterization exists.

**8. Section 1, Novelty**
- Old: "As far as we can tell, Theorem~\ref{thm:B}, Proposition~\ref{prop:C}(b) and~(c), and Corollary~\ref{cor:C1} are new; Theorem~\ref{thm:A} is not new in substance, and Proposition~\ref{prop:C}(a) is classical. Among the works citing \cite{HNP} or \cite{NP} that we found (search up to December 2026), none contains results ..."
- New: "Theorem~\ref{thm:A} is not new in substance, and Proposition~\ref{prop:C}(a) is classical. If only the tosses of the $p$-coin are counted, the implication from \Bcond{} to \Ucond{} is also contained in a manuscript of 25~November 2026 \cite{An} (not refereed), which treats algorithms whose number of tosses is drawn in advance, independently of the tosses, and proves that for them \Bcond{} is necessary and sufficient. As far as we can tell, Theorem~\ref{thm:B}, Proposition~\ref{prop:C}(b) and~(c), and Corollary~\ref{cor:C1} were new in the first version of this paper (8~December 2026), with one reservation. A public archive of machine-checked proofs \cite{TT}, not refereed and not checked by us, contains since 12~October 2026 a lower bound for $\E_pN^{\beta/2}$ for algorithms that approximate a function with a one-sided power singularity of non-integer order $\beta$ at $p$. For $2\alpha\ne1$ it appears to contain Proposition~\ref{prop:C}(c), and even Proposition~\ref{prop:cusppoint}. The later preprint \cite{Lon} (12~December 2026) contains stronger forms of Proposition~\ref{prop:C}(b) and~(c) and of Corollary~\ref{cor:C1}, and another construction of functions as in Theorem~\ref{thm:B}. It also contains Proposition~\ref{prop:cusppoint}, for which we give a different proof. The negative results of Section~\ref{sec:false} are due to Long. Among the other works citing \cite{HNP} or \cite{NP} that we found (search up to December 2026), none contains results ..."
- Why: honest comparison; two earlier unrefereed sources that the project knew from its second pass, but the paper did not mention.

**9. Section 1, Organization; new paragraph "Changes in version 2"**
- Old: "Section~\ref{sec:D} discusses \Pcond, states Conjecture~\ref{conj:D} with what we can prove towards it, and lists open problems."
- New: "Section~\ref{sec:D} discusses \Pcond{} and the local condition \Lcond, shows that \Lcond{} does not characterize \Ucond, and says what remains open. [Changes in version 2] Theorems~\ref{thm:A} and~\ref{thm:B}, Proposition~\ref{prop:C}, Corollary~\ref{cor:C1} and their proofs are unchanged. Conjecture~D of the first version is withdrawn, together with the two auxiliary statements (D1) and (D2) that were proposed as steps towards it. The comparison with sequential tests, Proposition~\ref{prop:cusppoint} and Section~\ref{sec:false} are new, and the list of open problems has been replaced."
- Why: adapted.

**10. Remark 3.3, last sentences**
- Old: "Condition \Ucond{} only asks for $\sup_p\sum_nn^{\alpha-1}\Pb_p(N>n)<\infty$, and by Theorem~\ref{thm:B} it is strictly weaker than \Bcond. We do not know whether the stronger condition, for some factory, implies \Bcond{} (Section~\ref{sec:open})."
- New: "Conversely, if some factory for $f$ satisfies this stronger condition, then $f$ satisfies \Bcond{} \cite[Proposition~2.3]{Lon}. So \Bcond{} characterizes the existence of a factory with the supremum inside the sum. Condition \Ucond{} only asks for $\sup_p\sum_nn^{\alpha-1}\Pb_p(N>n)<\infty$, and by Theorem~\ref{thm:B} it is strictly weaker than \Bcond."
- Why: open problem 4 is answered.

**11. Remark 5.4, last sentence**
- Old: "Whether the cusp fails \Ucond{} for $\alpha\ge1$, $2\alpha\notin2\N$, is open; Conjecture~\ref{conj:D} predicts that it does (Proposition~\ref{prop:D}(c))."
- New: "The cusp nevertheless fails \Ucond, and even \Pcond, for all $\alpha\ge1$ with $2\alpha\notin2\N$ \cite[Theorem~2.1]{Lon}. In the proof given there, the polynomials $\Pb_p(m/2<N\le m,\text{ output }1)$, which have nonnegative Bernstein coefficients, are bounded on circles in the complex plane, and Cauchy's estimates take the place of the second differences."
- Why: answered by Long, Theorem 2.1.

**12. After Remark 5.4**
- Old: (missing)
- New: Proposition 5.5 with proof, and the sentence that Corollary C1 remains true with (P) in place of (U) for $0<\alpha<1$.
- Why: open problem 3.

**13. Section 7.1, last sentences**
- Old: "We know no necessary condition for \Pcond{} beyond continuity. The proof of Proposition~\ref{prop:C}(b) needs a tail bound on a neighbourhood of $\frac12$: without it, Lemma~\ref{lem:C0} with $\Omega=1$ (the coefficients of $h_n$ lie in $[0,1]$) gives only $|h_n''|\le K_0n$ on $[1/4,3/4]$, and the second-difference argument gives nothing. In particular, we do not know whether the cusp of Proposition~\ref{prop:C} satisfies \Pcond."
- New: "Necessary conditions for \Pcond{} are known. For $\alpha\ge1$, $f$ has to be differentiable in $(0,1)$, by the theorem of Abraham \cite[Proposition~1]{Be} quoted in Section~\ref{sec:intro}. For every $\alpha>0$, Long \cite[Theorem~2.1]{Lon} proved the following. Let $p\in(0,1)$, let an algorithm output $1$ with probability $f(y)$ for all $y$ in a neighbourhood of $p$, and let $\E_pN^\alpha<\infty$. Then, for every $H>0$ and every integer $q$ with $q+1>2\alpha$, \[ \sum_{\ell\ge\ell_0}2^{\ell\alpha}\min_{P\in\Pi_q}\,\sup_{|y-p|\le H\Delta_{2^\ell}(p)}|f(y)-P(y)|<\infty , \] where $\ell_0$ is so large that all intervals lie in the neighbourhood. In particular the cusp $\frac12+c|x-\frac12|^{2\alpha}$ fails \Pcond{} for every $\alpha>0$ with $2\alpha\notin2\N$. For $0<\alpha<1$ this is Proposition~\ref{prop:cusppoint}; the proof of Proposition~\ref{prop:C}(b) does not give it, because without a tail bound on a neighbourhood of $\frac12$ Lemma~\ref{lem:C0} yields only $|h_n''|\le K_0n$ on $[1/4,3/4]$. Condition \Pcond{} is much weaker than \Ucond: there is a function that satisfies \Pcond{} for all $\alpha>0$ with one and the same factory, and \Ucond{} for no $\alpha>0$ \cite[Proposition~1.2]{Lon}."
- Why: the first sentence was wrong for $\alpha\ge1$; the last one is answered.

**14. Section 7.2**
- Old: –
- New: unchanged. It defines the local condition and proves Propositions 7.1 and 7.2, which are correct; only the sentences around it, in Sections 1 and 7.3, called it a conjectured characterization.
- Why: nothing in it was false.

**15. Section 7.3**
- Old: "The conjecture": "Conjecture D. Let $\alpha>0$ and let $q\ge1$ be an integer with $q+1>2\alpha$. A continuous function $f\colon[0,1]\to(0,1)$ satisfies (U) if and only if it satisfies (L).", the text on its consistency, Remark 7.3 "a caution", and the auxiliary statements (D1), (D2).
- New: "The local condition does not characterize (U)": statement that the conjecture is false in both directions, Proposition 7.3 with proof, Theorem 7.4 with the idea of the proof, Remark 7.5 on the cost of a bump and Farrell's theorem, and the sentence that (D1) and (D2) are false as stated.
- Why: Conjecture D is false.

**16. Section 7.4**
- Old: "Open problems": 1. Conjecture D and (D1), (D2); 2. the cusp and Corollary C1 for $\alpha\ge1$; 3. "Characterize (P). Does the cusp of Proposition C satisfy (P) for $0<\alpha<1$? Is there a necessary condition for (P) beyond continuity?"; 4. summable uniform tails and (B).
- New: "What remains open": the answers to the four problems with references, then: "What remains open is an answer in the form expected in \cite{HNP}: a characterization of (U), or of (P), by the smoothness of $f$, with proper attention to boundary effects."
- Why: all four are answered, up to a characterization by smoothness.

**17. Acknowledgments**
- Old: "This work was done with Grok Bot and Cursor agents."
- New: "The proofs in this paper were generated using Grok Bot using Grok Build."
- Why: prescribed sentence.

**18. Bibliography:** added [An], [Be], [Fa], [Ho60], [LC], [Lon], [RS], [Si], [TT]. Data of the refereed papers checked at Crossref. Hoeffding 1960 is cited through Simons 1967 and Abraham 1969 through Berk 1975, because I could not open the originals. **19. Preamble:** version line added; the unused environment for the conjecture removed.

Unchanged, byte for byte: Sections 2 and 4, the proof of Theorem A, the proofs of Proposition C and Corollary C1, Section 6.

## 2. `paper/saw-maximal-paths`, version 1.1

**Section 1.4, after the sentence on Nakajima and Zhang**
- Old: (missing)
- New: "Jacquet \cite[Theorem~1.4]{Jac23} has a stronger form of Nakajima's theorem, with the kind of probability bound that Question~\ref{q:Q1} asks for. Under mild conditions on the law and on a given local pattern there is $\alpha>0$ such that, outside an event whose probability is exponentially small in $\|x\|_1$, every optimal path from $0$ to $x$ crosses at least $\alpha\|x\|_1$ translates of the pattern; if the pattern is a unit square whose four edges have the same passage time, each crossing allows a switch. In \cite[Theorem~1.5]{Jac25} the moment condition on the passage times is removed, and infinite passage times are allowed. These theorems do not answer Question~\ref{q:Q1}: an optimal path of first-passage percolation has no prescribed number of steps and all its subpaths are optimal, whereas a maximal path in $\SAW_n$ has neither property."
- Why: Jacquet has the exact analogue of the question for first-passage percolation, with the exponential probability bound. Both theorems opened (Electron. J. Probab. 28 (2023), Theorem 1.4; Stochastic Process. Appl. 179 (2025), Theorem 1.5). They do not touch any result of the paper. References [Jac23], [Jac25] added; acknowledgment replaced.

## 3. `paper/packing-cantor-sums`, version 1.1

**Section 1.5, end of the first paragraph**
- Old: (missing)
- New: "For irrational $\theta$, Anttila and Fraser \cite[Theorem~2.1]{AF} (unrefereed preprint) proved that $C_a+\lambda C_b$ has Assouad dimension $1$ for every $\lambda\ne0$; so, if $d_a+d_b<1$, the quotients $\nu(B(x,r))/r^{d_a+d_b}$ of the measure $\nu=\mu_a*\mu_b$ are unbounded in $x\in C_a+C_b$ and $0<r<1$, but this does not decide the question, because the packing measure depends on the lower densities of $\nu$ at typical points."
- Why: the newest theorem on the local structure of these sums (arXiv:2610.26119, opened). The consequence for ν follows from the lower bound ν(B(x,r)) ≥ c r^s on the sumset. Reference [AF] added; acknowledgment replaced.

## 4. `paper/nazarov-q9`, version 1.1

**Section 1.4**
- Old: (missing)
- New: "A logarithmic lower bound for another maximal operator was found recently by Lai and Liu~\cite[Theorem~1.1]{LL} (unrefereed preprint): the lacunary spherical maximal operator on $\R^d$, $d\ge2$, which averages one function over spheres of the radii $2^k$, is not of weak type $(1,1)$, and for $M$ consecutive radii its weak type constant is at least $c_d\log(2+M)$ with $c_d>0$; we know no implication between their result and ours."
- Why: the same logarithmic growth for a related operator (arXiv:2612.26394, opened). Reference [5] added; acknowledgment replaced.

## 5. For the coordinator

1. `factory-moments` version 2: two paper audits of the new parts (Section 1, Proposition 5.5, Sections 7.1, 7.3 and 7.4). `STATUS.md` says "draft, before the paper audits". Everything else in it was audited as version 1.
2. Not changed by me, now outdated: the last lines of "Our progress" on sheet N186 ("18 pp.; paper final ... covers items (1)–(4)"; version 2 has 21 pages and also contains the case of the cusp in item (6)(b)), the page number on sheet N210 ("19 pp."; now 20), and the page numbers of both papers in `REPORT.md` and `STATE.md`.
3. The two additional credits (the machine-checked archive and the manuscript on nonadaptive rules) go beyond your list. I added them because both are older than version 1 and its novelty paragraph denied such works. The archive's theorem was read, not compiled.
