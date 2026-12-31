Curated by Paata Ivanisvili

# Revisions — paper/lattice-lebesgue

## Version 4, after the paper audits (22 December 2026, 05:31 PT): FINAL

Both paper audits of version 4: ACCEPT WITH FIXES (`AUDIT_paper_1_v4.md`: 0 FATAL, 1 MAJOR, 13 MINOR; `AUDIT_paper_2_v4.md`: 0 FATAL, 0 MAJOR, 10 MINOR). All fixes are applied.
Before: `main.tex` md5 5a6855e9db6bddc210e50eb44a061dbd, 14 pages. After: `main.tex` md5 32b089b1e34c60664fe60f42e669b830, `main.pdf` md5 31f0258dfb90bdc5181711bc9cba155d, 15 pages, 21 references.
No theorem, no constant and no number of a statement changed. Audit 1 numbers its minor points 1–13, audit 2 calls its points F1–F10.

| Request | Location | Change |
|---|---|---|
| Audit 1, MAJOR 1 | abstract; after Theorem 1.4; Section 1.4 | Travaglini (1993, p. 110) stated the bound for planar sets that agree with an angle near one point. New paragraph "Sets that agree with a polygon near one point"; the credit is also in the abstract and after Theorem 1.4, where it includes the example of the square with thin cusps. The abstract also says that the order for polyhedra was known |
| Audit 1, 1 | Section 1.4 | polygons with real dilations are in [NP, §0]; new are the constant c(n) for polyhedra that are not convex and the uniformity in the translations |
| Audit 1, 2 | Section 1.4 | comment on the constants in [Li, (6.1)] |
| Audit 1, 3 = F2 | Section 1.4 | Lebedev: the integral of the square over ∣x∣ > R is at most C/R; with this Hölder's inequality gives a power of R |
| Audit 1, 4 | Section 1.4 | how the inverse theorem in [Als] is applied (integers k₁+Mk₂) |
| Audit 1, 5 = F3 | Section 1.5(3) | "n ≥ 3" removed; for n = 2 the case that version 3 contains (Corollary 7.8(c), sets that are the closure of their interior) is named |
| Audit 1, 6 | Section 1.6 | list of the main results of version 3 that are not contained in version 4: explicit constants in every dimension (Theorem 1.7, and also Theorem 1.8 with Corollary 1.9), Theorem 1.5 also for sets without a ball, profiles that depend on N, the lower bound of order N for random sets (Theorem 11.9) |
| Audit 1, 7 | after the proof of Theorem 1.5 | general form: fewer than Qⁿ changed points imply ‖R‖ ≥ c₁ lnⁿ(N/Q) |
| Audit 1, 8 = F6 | Section 7 | only "if κ is a node of level 1, then t ∈ π(W)" is said and used |
| Audit 1, 9 = F7 | end of Section 9 | the conclusion for counterexamples is stated for sequences; for sets with nonnegative coordinates credit to Hardy's inequality, new reference [KL] |
| Audit 1, 10 | Corollary 1.3(2) | definition of a Hölder domain |
| Audit 1, 11 | after Theorem 1.9 | for F of class Cⁿ, n ≥ 2, almost every level gives at least the order N^((n−1)/2) (Sard's theorem and [Li, Theorems 1.3 and 4.2]) |
| Audit 1, 12 | Section 1.1 | boundedness and the dependence of the constant on W are implicit in the source |
| Audit 1, 13; F10 | Sections 1.3, 1.4, 8 (Step 4) | wording; [Li, Lemma 4.2] for the localization by windows; the functions g_i and measures μ_i depend on N, the constants do not |
| F1 | Section 1.1 | L_N([0,1)ⁿ) ≤ (1+ln N)ⁿ for all integers N ≥ 1 |
| F4 | Remark 4.4 | c or α has to be fixed too |
| F5 | proof of Lemma 6.2 | m(s) = min(1, min g) |
| F8 | proof of Theorem 1.11 | Bertrand's postulate is named |
| F9 | proof of Corollary 1.3(1) | reference for the snowflake domain, new reference [BK] |

Not applied (optional in both audits): the case n = 2 of Theorem 1.7(2) for all o-minimal expansions of the real field (two independent proofs), and one remark on functions with values in [0,1]; see `STATUS.md`.

## Version 4 (22 December 2026, 04:50 PT): new text, draft 1, before the paper audits

Before: version 3.2, `main.tex` md5 d1c20e21d30a21b896d3733713d6f835, 40 pages; kept unchanged in `version_3_2/`. After: `main.tex` md5 5a6855e9db6bddc210e50eb44a061dbd, 14 pages.
Reason: the conjecture is now proved for large classes of sets in every dimension (sheet N223, items (ii)–(viii); `targets/quasiperiodic-halos`). The paper was written again around these results; no sentence of version 3.2 is kept except the quotation of the source and parts of the bibliography.

| New | Relation to version 3.2 |
|---|---|
| Title "Lebesgue constants of dilates of non-convex sets and a conjecture of Nazarov" | before: "Lower bounds for Lebesgue constants of dilates of non-convex sets: a lattice reformulation, fat extremes, and localization in the plane" |
| Theorem 1.2, Corollary 1.3 (corkscrew and horn conditions) | contain Corollary 1.6(a), (b), without explicit constants; Corollary 1.6(c) (polygons) is in Theorem 1.7(1) |
| Theorem 1.4, Corollary 1.6 (one good exposed point) | contain Theorems 1.7 and 1.10 and Corollaries 7.7, 7.8 and 8.2 (dilates of a fixed set), without explicit constants, in every dimension |
| Theorem 1.5 (stability) | contains Corollary 1.9(iii) for convex W₀, without explicit constants: N^{n−ε} points in place of points on N^{1−ε} hyperplanes. The explicit bounds of Theorem 1.8 and Corollary 1.9 for p hyperplanes are only in version 3 (entry corrected after paper audit 1) |
| Theorem 1.7 (polyhedra, tame sets), Theorem 1.8 (domains), Theorem 1.9 (superlevel sets) | new, except for polygons (see above) |
| Theorem 1.10 (quasi-periodic sets) | contains Proposition 10.3 for Hölder continuous profiles |
| Theorem 1.11 (finite sets of lattice points) | Theorem 1.2 and Corollary 1.3, shorter proof |
| Proposition 9.1 (vertices) | replaces Proposition 10.1(1), (4) near the vertices, in every dimension |
| Section 1.6 | lists the results of version 3 that are not repeated: Theorems 7.4 and 7.6 (explicit constants for sets of lattice points); condition (H) with the constant C₀²/(48γ); uniform bounds for unions of m convex sets and for rectilinear sets; the multiscale perturbation theorem; concave profiles; the negative answer to Problem 10.6 |

## Round 1 (2026-12-07 08:35 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/llp_main_before_rev.tex; code and output before as /tmp/example_o_before.py, /tmp/example_o_before.txt.
After: `main.tex` md5 38293c88191cf8805b9b7f0e569a432a, `main.pdf` md5 afced374dc7f58c5e618c9d3e11cc519 (16 pp.),
`code/example_o.py` md5 810721ea…, `code/example_o.txt` md5 44d5f81f…. Line numbers refer to the audited version.

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Corollary 2.6, l. 252 | "if $W$ is bounded, $\bar B(x_0,r)\subset W$ and …" |
| Audit 1 R2 (required) | after Corollary 1.6, l. 142 | "In case (d), (H) is asserted only in the direction $\xi$; Remark … shows that it may fail in other directions." |
| Audit 1 R3 + audit 2 R1 (required) | Table 1; §8 Method, l. 585 | `code/example_o.py` rerun with grid factor $f=8$ for all $N$ (M = 6152, 9224 for N = 256, 384; 2 min 48 s single-threaded); every entry rounded once from the full-precision values (6.28 at N = 16, 16.00 at N = 384; rows N = 256, 384: 10.49/30.87/26.22 and 11.57/36.93/29.58, as audit 2 predicted); Method: "the grid factor is $f=8$. For the square the grid values differ from the exact values $\|\{0,\dots,N\}\|^2$ by less than $0.004$ for every $N$ in the table, and for $W_O$ …" (checked: errors −0.0016, +0.0006, +0.0009, −0.0001, −0.0021, −0.0035) |
| Audit 2 R2 (required) | §8 single-point additions, l. 614; l. 585 | single_flip_check rerun with M = 64·2N and 128·2N: minima 0.24524/0.24512 (N = 8) and 0.24818/0.24802 (N = 12); text: "computed the norm on the grid with $M=64\cdot2N$ points in each coordinate ($M=1024$ for $N=8$ and $M=1536$ for $N=12$; doubling $M$ changes the smallest increase by less than $0.0002$). The smallest increase was $0.245$ for $N=8$ and $0.248$ for $N=12$. Thus, in these cases, $Q_N$ is a strict local minimum of the norm under the addition of a single point of this box, …"; l. 585: "while the grid with $M=256$ gives $3.3550$ and the grid with $M=1024$ gives $3.3575$" |
| Audit 1 R4 + audit 2 R3 (required) | §1.2, l. 85; l. 142; bibliography | Travaglini: polyhedra/polygons "that contain the origin in their interior"; "the two-sided bound of order $\ln^nN$ holds in every dimension; Travaglini [Tr, Theorem 1] attributes it to Podkorytov [Po] and gives another proof, in which the lower bound comes from Yudin's argument localised at a vertex"; new \bibitem [Po81] (Vestnik Leningrad. Univ. 1980, no. 1, 51–59; English transl. Vestnik Leningrad Univ. Math. 13 (1981), 69–77; cited after [Tr] and [Li]); \cite{Po} added to "Corollary (c) is known" |
| Audit 1 O1 | Table 1 | last column with three decimals (1.113, 1.012, 0.953, 0.953, 1.004, 1.043); "rounded to two decimals (the last column to three)" |
| Audit 1 O4 | proof of Cor. 1.6(b), l. 476 | "$p=(p_1,\varphi(p_1))$, because $p\notin\Omega$ while the open set $\{y\in V:y_2<\varphi(y_1)\}$ does not meet $\bar\Omega$" |
| Audit 1 O5 = audit 2 O6 | §8 Reading | "about $2.16\ln N$ for $N\ge64$ ($H(W_O)/\ln N$ lies between $2.15$ and $2.27$ for all $N$ in the table)" |
| Audit 1 O6 | l. 142 | "(neither convex nor connected)" instead of "(a larger class than ours)" |
| Audit 1 O7 + audit 2 O5 | abstract | "For $n\ge2$ the conjecture is open."; "to polygons (for polygons the bound is known)" |
| Audit 1 O8 | bibliography, §1.4 | [Po81] added (see R4) |
| Audit 2 O1 | Remark 6.2(a) | "(indeed with any $\eps<1$, since $d(N)=N^{o(1)}$)" |
| Audit 2 O3 | Remark 7.3 | "So a proof of $(\mathrm Q^*_2)$ along these lines would have to show that …" |
| Audit 2 O4 | §7.1, l. 523 | "… defeats all three when such tips are the extreme points of $W$ in every direction, as for the set $W_O$ below." |
| Audit 2 O7 | bibliography [JS23] | journal version added (Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76), cited from the arXiv version |
| Code | `code/example_o.py` | f = 8 for all N; single-point grid factors 64 and 128 (M = factor·2N); table rows printed with each entry rounded once |

Not applied (optional): audit 1 O2 (rename the integer corner), O3 (letter for the index in Lemma 2.8); audit 2 O2 (sharper C₁), O8, O9.
Build: three pdflatex passes, 0 warnings, no over/underfull boxes; metadata unchanged.

## Round 2, part 1 (2026-12-07 08:52 PT), after the round-1 re-reviews
| Request | Location | Change |
|---|---|---|
| Audit 2 RR1 (required) | §8, l. 582; `code/example_o.py` | "(single-threaded, about three minutes)"; the script now also prints the square's grid values against the exact values $\|\{0,\dots,N\}\|^2$ (differences −0.0016, +0.0006, +0.0009, −0.0001, −0.0021, −0.0035) and $\|Q_8\|=3.3550$ on the grid $M=256$; output regenerated (identical to the previous output apart from these two added blocks; 2 min 53 s) |

Pending (round 2, part 2): audit 1 R5 — Example O is not an open case (Travaglini's vertex localisation); the abstract, §1.4, §7 and Problem 9.1 will
be rewritten in version 2 together with constructor B's localization results once they are verified.

## Version 2 (2026-12-07 09:18–10:15 PT): audit 1 R5, and constructor B's verified results
Sources: `targets/lattice-lebesgue/constructor_B.md` (v3), `audit_hostile_B.md`, `blind_reconstruction_C.md`, `blind_reconstruction_D.md` and the
coordinator's conclusion on constructor B in `AUDIT.md` (09:17 PT, VERIFIED with fixes). Source before: /tmp/llv2/main_v1rev.tex
(md5 e28ffe867cf9381b937c8f0707cf814f, 16 pp.). After: `main.tex` / `main.pdf`, 29 pp. (checksums in `STATUS.md`); `code/lemma_q.py` and
`code/lemma_q.txt` added; in `code/example_o.py` only the section numbers in the docstring changed (output unchanged). Section and statement
numbers below refer to version 2.

| Request | Location | Change |
|---|---|---|
| Audit 1 R5(a) (required) | abstract | "The conjecture remains open for this set; …" replaced by "the conjecture nevertheless holds for this set, by localization at a corner of the square, as in Travaglini's remark on partially polygonal sets"; new sentences on corner/cap localization (with "localization at a vertex goes back to Travaglini"), the multiscale results, quasi-periodic protrusions with frequency $(\theta,\theta^2)$, the open case (positive density near every corner at almost all scales, not quasi-periodic) and the missing lemma |
| Audit 1 R5(b) (required) | §1.4 | retitled "What remains open" and rewritten: structure of a counterexample (Prop. 10.1), quasi-periodic protrusions (Prop. 10.3: proved for $(\theta,\theta^2)$, $\theta$ cubic; conditional otherwise), the open case, Prop. 10.2, the open missing lemma (Problem 10.6); the $W_O$ numerics "consistent with Corollary 8.2" |
| Audit 1 R5(c) (required) | old §7 → §8 | retitled "Example O: a set that defeats the fibre and coset methods"; §8.1 ends with "one clean corner anywhere suffices, and $W_O$ has four"; new §8.3 "$W_O$ satisfies the conjecture": Corollary 8.2 (= constructor B's C2, $\frac{C_0^2}{16}[\ln^2(0.0041N)-2.41]$ for $N\ge343$, proof via Corollary 7.5) and Remark 8.3 (in substance Travaglini's remark [Tr, p. 110]; the closure of $W_O-(\frac12,\frac12)$ is partially polygonal); §8.4: the fibre/coset count (Heuristic 8.4) is now explicitly about those methods only, "not a statement about $L_N(W_O)$" |
| Audit 1 R5(d) (required) | old Problem 9.1 → Problem 12.1 | the problem on $W_O$ (answer yes) is replaced by: $(\mathrm Q^*_2)$ for protrusions of positive weighted density near every corner at almost all scales that are not quasi-periodic (test cases: Prop. 10.3 with a non-concave profile or a frequency without (BA)) |
| Audit 1 R5(e) (required) | §1.2; Remark 5.4(b) | §1.2: Travaglini's definition of partially polygonal sets and his remark [Tr, p. 110], "no proof of the lower bound is written there"; Remark 5.4(b): "Such domains and their closures have isolated corners, so they are partially polygonal in Travaglini's sense, and their bound is known in substance [Tr, p. 110]; for $\Omega\subset W\subset\bar\Omega$ with an arbitrary part of the boundary, lattice points on the edges can spoil a localization by a smooth cut-off, and clean corners (Corollary 7.7(i)) handle this case." |
| Audit 1 R5(f) (required) | §1.6 | Organization rewritten for the twelve sections |
| Audit 1 O9 | after Corollary 1.6 | "(not necessarily convex or connected)" |
| Audit 1 O11 | bibliography [JS23] | DOI given as a link |
| Constructor B, localization | new §7; §1.3 | Lemma 7.1 (= Lemma 1), Lemma 7.2 (weighted fibres, written out), Definition 7.3, Theorem 7.4 (= Theorem C, with $\ln_+$), Corollary 7.5 (right angles, all $r>0$), Theorem 7.6 (= C′), Corollary 7.7 (= C1), Corollary 7.8 (= C3 with hostile B's fixes: a smaller $s_0$ in (a) so that the cap section has positive length; regular embedded $C^2$ arcs in (c)), Corollary 7.9 (= C4 with blind C's fix $r\le N$), Remark 7.10 (credits); §1.3: new paragraph "Localization" with Theorem 1.10 (qualitative form, $\frac{C_0^2}{17}\ln^2\lambda$, proved in §7) and paragraph "Multiscale localization" |
| Constructor B, multiscale | new §9 | Theorem 9.1 (A₀, stated for windows), Theorem 9.2 (A, with optional frequency centres), Lemma 9.3 (Q), Theorem 9.4 (B, complements of quadrants allowed), Lemma 9.5 (W), Corollaries 9.6–9.9 (B1–B4); hostile B's fix to B3: the cusp remark reworded ("the cusp is of the size of a lattice cusp of quadratic profile at scale $N$"; two wedges: only $O(\log r)$ admissible pairs, and the case of exact sectors goes to Theorem 7.4); Remark 9.10 |
| Constructor B, open case | new §10 | Proposition 10.1 (= D; hostile B's fix: item 2 without "for $L_1=8$ and every $L_2$" and "at every scale"), Proposition 10.2 (= Fact F) with consequences (i)–(iii), Proposition 10.3 (= E, under (BA)), Lemma 10.4 ((BA) for $(\theta,\theta^2)$, $\theta$ cubic), Remark 10.5 (general $\alpha$ "conditionally on (S)", Schmidt not re-checked), Problem 10.6 (ML-B, marked open), Remarks 10.7, 10.8 (old Remarks 7.3, 7.4; Kolomoitsev–Lomako added to 10.8) |
| Credits and novelty | §1.5; Remarks 7.10, 9.10 | "new as far as we can tell" in the new part only for Theorem 7.6, Theorems 9.2 and 9.4, Lemma 9.3, Corollaries 9.6–9.9 and Propositions 10.1 and 10.3; Theorem 7.4 partly known (Travaglini, p. 107); Corollary 8.2 in substance Travaglini's remark (p. 110); the curved case of Corollary 7.8 known in the stronger form $\gtrsim N^{1/2}$ (Liflyand–Ramm–Zaslavsky); polygons known; Corollary 7.9(ii) known: it follows from the proof of Kolomoitsev–Lomako, Trans. AMS 370 (2018), Thm 4.2 (stated there for bounded convex polyhedra; the proof does not use convexity, as §1.2 and Remark 10.8 say); added to the old novelty sentence: for many sets in Corollary 1.6(a), (b) the order $\ln^2N$ also follows from Travaglini's remark or [LRZ], for integer $N$ without translations |
| Numerics | §11 | first paragraph names both scripts; "Reading": "consistent with Corollary 8.2, whose constant is much smaller"; new paragraph "The quadrant model" from `code/lemma_q.py` ($I(L)$ from $0.2250$ to $0.2219$; $T_{a,b}$ between $0.049$ and $0.051$ for $3\le a,b\le12$, about three times $\tau_0=0.0174$) |
| Bibliography | | [KL18], [LRZ95], [Sch70] added (16 items); DOIs checked on Crossref |
| Title | title, `pdftitle` | "Lower bounds for Lebesgue constants of dilates of non-convex sets: a lattice reformulation, fat extremes, and localization in the plane" |
| Not included | | constructor B's sentence "≤ 1.5 for a, b ≤ 4" (false: ratio 1.845 at (4,4), hostile B) and all of constructor B's §8 numerics (halos, sampled $T_{a,b}$); B's "[numerical] true value ≈ 0.049" for $T_{a,b}$ is replaced by the output of `code/lemma_q.py` |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; Author "Curated by Paata Ivanisvili", Creator and
Producer empty; acknowledgment line unchanged.

## Version 2, revision round (2026-12-07 10:41 PT), after the version-2 audits (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/ll_v2_before_rev.tex (md5 3b58a010742559d56d0dedf921ae073e); after: `main.tex` md5
a479075d0649d2d1f0b6be8298df9da3, `main.pdf` md5 1654a485d485c0b7067ddc0744d18597 (29 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R6 = audit 2 R2 (required) | proof of Lemma 9.3 | `0.93408` → `0.93407` (x₀ cot x₀ = 0.9340790…; 0.93407·0.28294 = 0.264286 ≥ 0.2642) |
| Audit 2 R1(a) + audit 1 R7(a) (required; merged) | abstract, last two sentences | "The planar case that remains open is essentially that of protrusions of positive density near every corner at almost all scales that are not of the quasi-periodic kind just described. We isolate a missing lemma on dyadic frequency boxes that would settle the planar case." (audit 2's first sentence; audit 1's "settle the planar case") |
| Audit 2 R1(b) (required) | §1.4 | "The planar lattice statement is open for protrusions of positive density near every corner at almost all scales that are not of the form treated in Proposition~\ref{prop:E}; these include quasi-periodic protrusions with a non-concave density profile (Problem~\ref{prob:density})." |
| Audit 1 R7(b) + audit 2 R1(c) (required; merged) | Problem 12.1 | "and are not of the quasi-periodic form treated in Proposition~\ref{prop:E} (a concave profile and a frequency satisfying (BA)). Quasi-periodic test cases are the sets" |
| Audit 1 R7(c), audit 2 R1 note | `STATUS.md` (Open line; Problems row) | aligned with §10.4 |
| Audit 2 R3 (required) | Remark 7.10(b) | audit 2's replacement text verbatim (λ = σ(H)/H; where positive the bound increases with λ; trivial for narrow caps of bounded width) |
| Audit 1 O12, O13, O15 (optional) | Remark 5.4(b); §1.5; Remark 7.10(c) | Travaglini's normalisations (origin interior point; "up to his normalisations"); "The case of Corollary~\ref{cor:tame}(c) with a curved arc" |
| Audit 2 O2, O3 (optional) | Remark 7.10(d) | "for $R=Q_N$ the set $R\setminus Q_N$ is empty, while the right side tends to infinity with $r$."; "gives the bound $C_0^2H_N^2$, better than (ii)" |
| Layout | after `\maketitle` | `\enlargethispage{\baselineskip}`: the longer abstract made page 1 overfull by 1.8pt; no text change |

Not applied (optional): audit 1 O14 (superseded by audit 2 R3); audit 2 O1 (density threshold τ₀² wording), O4 (audit 1: not needed), O5 (Schmidt's
theorem number not checked), O6 (print format in `code/example_o.py`; output unchanged). Build: three pdflatex passes, 0 warnings, no over/underfull
boxes; 29 pp.; metadata unchanged.

## Version 3 (2026-12-09 12:18–13:00 UTC): the third round (constructor B2, hostile audit B2, blind reconstruction B2)
Sources: `targets/lattice-lebesgue/AUDIT.md` ("Coordinator's verdict, third round"), `constructor_B2.md`, `audit_hostile_B2.md`,
`blind_reconstruction_B2.md`, `code_hostile_B2/`. Source before: version 2 as committed (md5 a479075d…, copy in /tmp/ll_v2_final.tex). After:
`main.tex` / `main.pdf`, 39 pp. (checksums in `STATUS.md`). Statement numbers below refer to version 3.

| Request | Location | Change |
|---|---|---|
| Verdict: Theorems 1, 2 (ML-B fails) | new §11.1–11.3 | Lemma 11.1 (L² control), Lemma 11.2 (frozen column; the blind's Lemmas 1.3, 1.4), Definition 11.3 (Λ-doubly Lipschitz, the blind's form), Lemma 11.4 (diamond; polygons with Λ_P + 1, proof written for the paper), Lemma 11.5 (pinning), Theorem 11.6 (any subset of pairs, overlap a.e.), Corollary 11.7 (C ≥ 3/2; the diamond still has ‖R‖ ≳ ln²N), Theorem 11.9 and Corollary 11.10 (random halos), Remark 11.11 |
| Verdict: Theorem 3 | §11.5 | Lemma 11.13 (thin convex sets; Steinhagen cited), Lemma 11.14 (Yudin's step with superset fibres), Theorem 11.15 with the blind's N₀ = (500m√C)^{4·3^{m+1}} |
| Verdict: Theorem 4 | §11.6 | Definition 11.16, Theorem 11.17 with the blind's 0.00243 and shift s_m = (m−1)(27 + log₂(m−1)) (the blind's C(m) = 3 + s_m), Corollary 11.18 (ML-B for this class, N ≥ 2^{2(s_m+3)}) |
| Verdict: thin frame (B2-9 in the constructor/audit files) | §11.7 | Remark 11.19 with proof, no upper containment |
| Hostile M1, M2 | Theorem 11.6 | stated for an arbitrary set of pairs; overlap only a.e. (the count integrates over Ω_b, so no factor 2 is needed) |
| Hostile M3 | proof of Corollary 11.10 | "at most 4K such members" under the a.e. reading, with the one-sided neighbourhoods of 0 |
| Hostile M4 | proof of Lemma 11.2(a) | the frozen-column piece "is equal to the product of the two integrals" |
| Hostile M5, M6 | Lemma 11.13 | the proof's 2(wD)^{1/2} + 1 (with w ≤ 3ρ′) is used; Steinhagen [St22] cited for w ≤ 3r |
| Hostile M7 | Remark 11.20; §1.5 | fixed configurations classical (Tr93, Thm 1, attributed to Podkorytov; NP95), and they follow from thm:fat + cor:protrusions(ii); Theorems 11.15, 11.17 new only in their uniformity; negative answer to ML-B new; Ash–De Carli's assertion next to the novelty claim |
| Hostile M8 | proof of Theorem 11.17 | the blind's corner selection gives literally S(v, (1, 1)) with vertex at the window centre, so Theorem 9.4 applies as stated |
| Hostile M9 | Corollary 11.18 | only for N ≥ 2^{2(s_m+3)} |
| Hostile M10 | — | not applicable (the robust version, B2-8 of the constructor, is not included) |
| Hostile S1 | §10.4; §11.4; Problem 13.2; abstract; §1.3, §1.4 | the replacement text, adapted: ML-B refuted as stated; refuted in fixed finite frame sets for ‖R‖ ≤ A ln²N (Corollary 11.12, irrationally rotated square of side 2); halos only for norm ≍ N; the restriction to ‖R‖ ≤ A ln²N with R-dependent frames is not refuted and would suffice ((11.2), Problem 13.2). No claim that one-matched-witness statements cannot prove (Q*₂) |
| Hostile N1–N5 | §12.3 | only exact-window values confirmed by `code_hostile_B2/` and recomputed (`code/dyadic_pieces.py`, `code/theta_check.py`; outputs identical to the audit's); diamond a = 3 values 0.1009, 0.0292, 0.0137 / 0.0135, 0.0067 ("roughly halving"); no halo numerics |
| Blind-only remarks | Remark 11.8 | literal N ≤ 7; octagons for 1 < C < 3/2; C = 1 with c = 0.0089 — labelled "outside the audited results", with proofs; not in any theorem |
| Updates | abstract; §1.3; §1.4; §1.5; new §1.6 Verification; Organization; §10 introduction; Problem 10.6 (retitled "answered negatively in Section 11"); Problem 13.1 (refers to Problem 13.2) | as listed in `STATUS.md` |
| Bibliography | | [AD09], [Ho63], [Le01], [St22], [Ta95] added (21 items); DOIs checked on Crossref |
| Code | `code/` | `pieces_check.py` and `theta_check.py` copied from `code_hostile_B2/` (docstrings only edited), `dyadic_pieces.py` new (driver); outputs `dyadic_pieces.txt` (2 min 26 s) and `theta_check.txt` (6 s) |
| Layout | §11, §12 | five overfull boxes (13.7–33.6pt) in the first build removed by rewording (no change of content) |

Build: three pdflatex passes, 0 warnings, no undefined references, no over- or underfull boxes; 39 pp.; Author "Curated by Paata Ivanisvili",
Creator and Producer empty; acknowledgment line unchanged.

## Version 3, revision 1 (2026-12-09 05:23 PT, coordinator)
Merged the required fixes of `AUDIT_paper_1_v3.md` (R1–R6) and `AUDIT_paper_2_v3.md` (R1(a)–(c)), with their exact texts:
- Abstract, §1.5, Remark 11.20: audit 1 R1–R3 ('not new: classical for polygons (Travaglini/Podkorytov; Nazarov–Podkorytov), in general from Theorem thm:fat with Corollary cor:protrusions(ii)').
- §10.4 and Remark 11.11(a): audit 1 R4–R5 ('heuristically' restored for general random protrusions; Theorem thm:halo(b) for smooth-profile halos, with probability ≥ 0.4).
- After Problem 13.2: audit 1 R6 (= audit 2 R1(c)): 'for C ≥ 2 and large A'.
- §10.4 and §11.4: audit 2 R1(a), R1(b): 'when C ≥ 2' / 'for C ≥ 2 ... (Corollary cor:frames)'.
No other change. Clean build, 39 pp.

## Version 3.1 (01:02 PT, 22 December 2026): one conditional result added to the known results; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N223.

1. Section 1.2 (Known results), item "Exponent one". Inserted: "For $n\ge2$ an inverse theorem for Littlewood's problem that Alsalem states in an unrefereed preprint \cite[Theorem~3.15]{Als} would give more. Applied to the integers $k_1+Mk_2$, where $k$ runs over the lattice points of a planar section of $NW$ and $M$ is large, it implies $L_N(W)/\ln N\to\infty$ for every such $W$."
2. Bibliography, new entry [Als26]. Old: "\bibitem[Be77]{Be}" New: "\bibitem[Als26]{Als}
A.~E. Alsalem, \emph{A proof of the inverse and strong Littlewood conjectures}, unrefereed preprint, arXiv:2612.03970v1 (2026).

\bibitem[Be77]{Be}"
3. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
4. Version line "Version 3.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` b4b4c3fa6074e8289d5b61509f14d5fe, `main.pdf` 5d6b467a6a9862eb7fd94cd4b4531d8a. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 3.2 (04:19 PT, 22 December 2026): the later results on sets that are not convex; the paper stays FINAL

Reason: sheet N223 (`targets/lebesgue-lipschitz-domains`, `targets/quasiperiodic-halos` and the later passes named there): the bound c lnⁿN for large classes of sets in every dimension, and for quasi-periodic sets with Hölder continuous profiles.

1. Version line on the first page.
   - Old: `\date{Version 3.1, 22 December 2026}`
   - New: `\date{Version 3.2, 22 December 2026}`
2. Abstract, new last sentence.
   - Old: `it follows from the results above, and for polygons it is classical.
\end{abstract}`
   - New: `it follows from the results above, and for polygons it is classical. (Added in version~3.2: in later work the conjecture has been proved in every dimension for large classes of sets that are not convex, among them Lipschitz and H\"older domains and semialgebraic sets; in general it is still open. See the note at the end of Section~\ref{sec:results}.)
\end{abstract}`
3. Section 1.2 (known results), item "Exponent one", last sentence.
   - Old: `it implies $L_N(W)/\ln N\to\infty$ for every such $W$.`
   - New: `it implies $L_N(W)/\ln N\to\infty$ for every such $W$. (Added in version~3.2: for every bounded domain $W\subset\R^n$, $n\ge2$, and every set between $W$ and its closure, $L_N(W)/\ln N\to\infty$ is proved in \cite{N223}.)`
4. Section 1.3 (results), dated note at the end, before Section 1.4.
   - Old: `\subsection{What remains open}`
   - New: `\emph{Note added in version~3.2 (December 2026).} The following is proved in \cite{N223}. Let $W\subset\R^n$ be bounded. In each of these cases there is $c>0$ such that $\|\Z^n\cap(NW+b)\|\ge c\ln^nN$ for all large real $N$ and all $b\in\R^n$.
\begin{enumerate}[label=(\roman*)]
\item For some $c_1,r_0>0$ the set $W\cap B(x,s)$ contains a ball of radius $c_1s$ for all $x\in W$ and $0<s\le r_0$. Examples are the John domains.
\item $W$ satisfies an interior cone or horn condition. Examples are Lipschitz domains, H\"older domains, and unions of any number of convex sets in a fixed ball that all contain a ball of a fixed radius.
\item For $V=W$ or $V=\R^n\setminus W$ there is a point $q$ of the closure of $V$ such that $V$ satisfies the condition in (i) or in (ii) near $q$ and such that a hyperplane through $q$ meets the closure of $V\cap B(q,r)$, for some $r>0$, only at $q$ and has this set on one side. Away from $q$ the set $W$ may be arbitrary.
\item $W$ has interior points and is a polyhedron, convex or not, or a semialgebraic or subanalytic set.
\end{enumerate}
The bound survives, with a smaller constant, if at most $N^{n-\eps}$ lattice points are added or removed, where $\eps>0$ is fixed. It holds for almost every set $\{F>u\}$, $0<u<\max F$, if $F\ge0$ is H\"older continuous with compact support. For quasi-periodic sets see the note after Problem~\ref{prob:density}. The conjecture for all bounded sets that contain a ball is still open, already in the plane. The rest of this paper is not adapted to these results.

\subsection{What remains open}`
5. Section 10.3 (quasi-periodic protrusions), last paragraph, end.
   - Old: `So this reduction is self-similar but does not close.`
   - New: `So this reduction is self-similar but does not close. (Added in version~3.2: H\"older continuous profiles are treated by another method in \cite{N223}; see the note after Problem~\ref{prob:density}.)`
6. Section 13 (open problems), dated note after the first problem.
   - Old: `A positive answer to Problem~\ref{prob:MLBr} would settle all of these cases.
\end{problem}`
   - New: `A positive answer to Problem~\ref{prob:MLBr} would settle all of these cases.
\end{problem}

\emph{Note added in version~3.2 (December 2026).} The quasi-periodic case is settled for H\"older continuous profiles, also if they are not concave, for all Diophantine frequencies and in every dimension \cite{N223}. Let $F\colon\R^n\to[0,1]$ be H\"older continuous with exponent $a$ and with compact support, $F\not\equiv0$, and let $\alpha\in\R^n$ be such that for some $c_0>0$ and $s\ge1$ the distance of $l\alpha$ to $\Z^n$ is at least $c_0l^{-s}$ for all integers $l\ge1$. Then
\[
\|\{k\in\Z^n:\ \{k\cdot\alpha\}<F(k/N)\}\|\ge c\ln^nN\qquad\text{for all large real }N,
\]
with a constant $c>0$ that depends only on $n$, $a$ and $s$. Open are protrusions of positive density near every corner that are of none of the forms in Proposition~\ref{prop:E} and in \cite{N223}.`
7. Bibliography, new entry.
   - Old: `\bibitem[NP95]{NP}`
   - New: `\bibitem[N223]{N223}
Curated by Paata Ivanisvili, \emph{Lebesgue constants $\gtrsim\ln^nN$ for dilates of any bounded set containing a ball}, problem sheet N223 (with proofs of the results quoted here) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NP95]{NP}`
8. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` d1c20e21d30a21b896d3733713d6f835, `main.pdf` 2933de5d92fc94ca5a2d5a0b219cf31b. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Note of 28 December 2026, 13:18 PT (version 4)

No theorem, proof or number of a statement changed.

1. Section 1.4, Littlewood's problem in higher dimensions
   - Old:
```
If an inverse theorem that is stated in the unrefereed preprint \cite[Theorem~3.15]{Als} is correct, then $L_N(W)/\ln N\to\infty$ for every bounded $W\subset\R^n$, $n\ge2$, that contains a ball; one applies it to the integers
```
   - New:
```
An inverse theorem of the unrefereed preprint \cite[Theorem~3.15]{Als} implies that $L_N(W)/\ln N\to\infty$ for every bounded $W\subset\R^n$, $n\ge2$, that contains a ball; one applies it to the integers
```
2. Section 1.4, the formal proof
   - Old:
```
and $M$ is large. For domains Theorem~\ref{t:domains} proves this without an assumption.
```
   - New:
```
and $M$ is large. (When this paper was written, we had not checked the inverse theorem. There is a formal proof of it in Lean \cite{Ebe}, which we compiled on 28~December 2026; Lean accepts it.) For domains Theorem~\ref{t:domains} proves this without the inverse theorem.
```
3. New reference [Ebe]
   - Old:
```
\bibitem{G}
```
   - New:
```
\bibitem{Ebe}
S.~Eberhard, \emph{Lean formalization of strong and inverse Littlewood conjectures}, version~1.0 (9~December 2026), DOI~10.5281/\allowbreak zenodo.25019977.

\bibitem{G}
```

## Note on later results (31 December 2026, 08:25 PT)

1. Section 1.5, item 3, at the end, added: "(\emph{Note added on 31 December 2026.} The conjecture is now proved for these sets, with a constant that depends only on $n$; see the problem sheet N223 of this project.)"

No theorem, proof or number changed. The new text was not read by the paper auditors. 15 pages. `main.tex` md5 `812169d8697643ba4e1317f78bed6011` (before: `d1c525d4a7f8123fd0a451d06b4d30b6`), `main.pdf` md5 `7a81788eff89dcad5e92d26fd3e034c5` (before: `c8ef0e936339d03a1b058dd48bcd2a92`).
