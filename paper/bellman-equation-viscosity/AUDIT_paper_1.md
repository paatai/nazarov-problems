Curated by Paata Ivanisvili

# AUDIT_paper_1 — `paper/bellman-equation-viscosity/main.tex` (N012), auditor 1

Object: `main.tex`, md5 ddd28e4bb6d2cd392db902d6cfe8c152 (draft 1, 715 lines, 16 pages), read completely. The frozen version is the same file: the md5 was unchanged at every check from the announced time of the freeze (17:56 PT) up to 18:02 PT, so all replacements refer to it.
Audit: 21 December 2026, 17:42–18:02 PT. `main.tex` was not edited; no git command that writes was used; the other auditor's file was not opened. For context I read `STATUS.md`, the target's `AUDIT.md`, the hostile audit, and the statements and some passages of the blind reconstruction. All estimates below were derived again from the definitions.

## 1. Overall verdict

**ACCEPT WITH FIXES.** FATAL: 0. MAJOR: 0. MINOR: 9 (F1–F9 in Section 4).

I found no error in a theorem, lemma or displayed formula, and no gap in a proof. The paper claims nothing beyond the sheet, up to two elementary remarks that are proved in the text (Section 3, last item). The source of N012 was opened (complete text of the authors' preprint); both quotations are verbatim, and all numbers of equations and sections are right. The fixes concern: the hypotheses of a cited theorem (F1), a qualifier of the source that was dropped (F2), page numbers and what the source already says about non-convex domains (F3), the origin of the function V_0 (F4), the wording of hypothesis (I) in the abstract (F5), one sentence on what is *not* answered (F6), two more references (F7, F9), and one definition in Remark 5.1 (F8).
`code_audit1/fixes.diff` contains all replacements (`patch -p1 < code_audit1/fixes.diff` inside the paper folder). Every old text occurs exactly once. The patched file compiles in three runs without warnings, overfull or underfull boxes (17 pages).

## 2. The question and the answer (special points of the task)

- *What the source asks.* Preprint, Section 5, fifth item, p. 30: after an interpretation of the equation "its solvability is not equivalent to our original problem. We do not know if it is necessary, because we do not know apriori that B is smooth, and we do not know if it is sufficient." The sheet and the paper quote this correctly. The paper reads "necessary" as "the Bellman function itself is a solution". This is the right reading: the reason given in the quotation is the missing smoothness of B, and Section 2.3.4 of the source uses the word in the same way.
- *Is it said which part is answered?* Yes for the interpretation (1.5) and for hypotheses (I), (G1), (G2); yes for the open points (non-convex domains, uniqueness). One point is missing: for the literal question (does *some* solution exist whenever the estimate holds?) Theorem 1 gives a positive answer only under (I), (G1) and (G2), and outside these hypotheses the paper only says that it does not claim the contrary. See F6.
- *Viscosity solutions for the degenerate operator with unbounded controls.* (1.4)–(1.5) are the correct normal form: for smooth V, sup over 𝒞×𝒦 of q(α)+l(β) is 0 or +∞, and "0, attained at a non-zero control" is ℳ[V]=0, because q and l are homogeneous. 𝒞∩S and 𝒦∩S are compact, so ℳ is continuous and non-decreasing in A; Definition 1.1 is the standard one.
- *Boundary.* (P3) and (P4) are used exactly where they are needed: (P3) at the end points of internal moves, (P4) for the moves that start in D∖Ω. (P4) is a discrete condition; the paper says so (Section 1.6, Remark 5.1).
- *Midpoint concavity.* Lemma 3.3(a) uses local boundedness, which is part of (a) of Theorem 1 and of the standing hypotheses. Correct.
- *No extra regularity of B.* Correct: continuity of B in Ω is proved, not assumed; upper semicontinuity of g is used only to make {B>g} open and B−g bounded away from 0 on a ball.
- *Hypotheses needed.* All examples are correct (Section 3).

## 3. Verdict for every numbered statement

| Statement | Verdict | Comment |
|---|---|---|
| (1.1), (1.2) | CORRECT | (1.8), (2.7) of the source |
| (1.3), random walk | CORRECT | expected number of visits (1−\|t\|)/τ, so the limit has the constant 1 |
| (1.4)–(1.7), Definition 1.1, two examples | CORRECT | |
| Theorem 1 | CORRECT | see below |
| Theorem 2 (a) | CORRECT | (4.1) checked by hand and numerically; 2a²<ε², P_k=½(S_k+P_{k+1}), value ≥ n/2 |
| Theorem 2 (b) | CORRECT | all three cases by hand; (4.2) on 48816 grid chords and 200000 random chords; value iteration on the grid reproduces the bound (1.9) with equality for x_1=0 |
| Theorem 2 (c) | CORRECT | |
| Theorem 2 (d) | CORRECT | (N1), (N2) are stated and proved in the cited sections; coefficient −1/12 of τ⁴u_xxxx confirmed |
| Theorem 3 (a) | CORRECT | both minimality proofs and the boundary values |
| Theorem 3 (b) | CORRECT | B is the function of the source, in both problems |
| Theorem 3 (c) | CORRECT | (5.2), (5.5), bounds and K also numerically for c=1.05, 1.5, 3, 20 |
| Lemma 2.1 | CORRECT | the cubic term makes ψ of class C² |
| Lemma 2.2 | CORRECT | sign of the drift term: φ along e has derivative ψ', and −∇φ·e+h ≤ 0 |
| Lemma 2.3 | CORRECT | weight s−\|t\| and constant 1 after P''=2f; polynomial approximation in (b) |
| Lemmas 3.1–3.3 | CORRECT | no ∞−∞, since B>−∞ |
| Section 3.2 | CORRECT | the lowered function v satisfies (P1), (P3), (P4) and is a supersolution; (c)⇒(a) is applied to v, no circularity |
| Section 3.3 | CORRECT | with F1 |
| Remark 3.4 | CORRECT | |
| Remark 5.1 (i), (ii) | CORRECT | with F8; for μ=λ all P_k lie on the upper boundary, and (P4) forces V(P_0)=∞ |

*Theorem 1, step by step.* (c)⇒(a): (2.4), (2.5) for s<1, monotone convergence as s↑1, (P3) or continuity at the ends, (G2); then induction over the tree. If the integral in (1.3) is infinite, no V exists, and there is no contradiction. (a)⇒(b): concavity along 𝒞, local Lipschitz property from a basis in 𝒞, (P3) from b(1−2^{−n})−b(1) ≥ 2^{−n}(b(0)−b(1)), supersolution property from (G1). Subsolution property: N⊂{B>g} is a closed ball, ε is smaller than min_N(B−g) and than φ−B on the annulus, so v is continuous, v=B near D∖Ω and v ≥ g. A function that touches v from below touches B or φ−ε. So B ≤ v, but v(x_0)=B(x_0)−ε. The long moves that start near x_0 are covered, because (2.4) is used on their whole segments. The statement with the bound m and the statement almost everywhere follow as written.

*Comparison with the sheet and the two checks.* The theorems are those of the sheet; Theorem 3(c) with c'>c is also in the blind reconstruction (as a remark, with proof). Two remarks were proved by only one of the earlier checks: that −4−x_2² solves (P) in the comb (Sections 1.5, 4.2), and that (P1) and (P4) have no common solution on the closed domain (Remark 5.1(ii)). I proved both again; they are complete as printed and may stay.

## 4. Issues (all MINOR), with the exact replacements

Old texts occur exactly once in `main.tex`; the same replacements are in `fixes.diff`.

**F1 (Section 3.3; hypotheses of a cited theorem).** Theorem A.2 of [CIL] is stated for *semiconvex* functions on ℝ^N, not for convex ones.
Old: `(The theorem is stated for convex functions on $\R^d$. A concave function`
New: `(The theorem is stated for semiconvex functions on $\R^d$, and it is applied to $-B$. A concave function`

**F2 (Sections 1.1 and 1.7; qualifier dropped).** The source says (Section 2.3.4): "It is possible to show (*under some additional assumption*) that if B is C²-smooth, then the Bellman function must satisfy this equation." The statement without the qualifier is not in the source, and the paper is about the assumptions under which it is true.
(a) Old: `where it is noted that a $C^2$-smooth Bellman function must satisfy the equation.`
New: `where it is noted that, under some additional assumption, a $C^2$-smooth Bellman function must satisfy the equation.`
(b) Old: `That a $C^2$-smooth Bellman function satisfies the equation is noted in \cite[Section~2.3.4]{NTV01}, together with`
New: `That a $C^2$-smooth Bellman function satisfies the equation, under some additional assumption, is noted in \cite[Section~2.3.4]{NTV01}, together with`

**F3 (Section 1.7; wrong pages, incomplete credit).** The arguments for non-convex domains are on p. 17 (two weights) and p. 19 (inverse Hölder), not on pp. 17–18. On p. 19 the source already says that d²B ≤ 0 on Ω_c does not imply the main inequality, and it uses a concave function on Ω_{c²}; this is the background of Theorem 3(c) and should be mentioned. On p. 22 the differential inequalities are understood in the sense of distributions, so not only smooth supersolutions were considered.
Old: `on the non-convex state spaces of \cite{NTV01} additional arguments are used (pp.~17--18).`
New: `for the Carleson embedding the differential inequalities are read there in the sense of distributions (p.~22). On the non-convex state spaces of \cite{NTV01} additional arguments are used (pp.~17 and~19). For the inverse H\"older inequality it is noted that $D^2V\le0$ on $\Om_c$ does not imply the main inequality, and a function that is concave on the larger set $\Om_{c^2}$ is used. Theorem~\ref{thm:source}(c) shows that this enlargement cannot be replaced by an arbitrarily small one.`

**F4 (Theorem 3(b), Section 1.6, Section 5.3; credit for V_0).** The source says on p. 24 that V_0 "is exactly the Bellman function that was obtained in [8]", that is, by Nazarov and Treil (*The hunt for a Bellman function*, Section 1.3; opened, the formula is there), and it says itself that V_0 is not the true Bellman function, since the values on F=𝐟² are wrong.
(a) Old: `and the supersolution $V_0=4\bigl(F-\ff^2/(1+M)\bigr)$ of \cite{NTV01} is another solution of \textup{(P)}.`
New: the same with `\cite{NT,NTV01}`.
(b) Old: `But $V_0$ is not the Bellman function. In (c), for the given exponent $p$,`
New: `But $V_0$ is not the Bellman function; this is noted there too, since the two functions differ where $F=\ff^2$. In (c), for the given exponent $p$,`
(c) Old: `This is the proof of the embedding theorem in \cite{NTV01}.`
New: `This is the proof of the embedding theorem in \cite[Section~1]{NT} and \cite[Section~3.3]{NTV01}.`
(d) New bibliography item before `\bibitem{NTV01}` (data from zbMATH): F. Nazarov and S. Treil, *The hunt for a Bellman function: applications to estimates of singular integral operators and to other classical problems in harmonic analysis*, Algebra i Analiz 8 (1996), no. 5, 32–162; English transl. St. Petersburg Math. J. 8 (1997), no. 5, 721–824.

**F5 (abstract and Section 1.1; hypothesis (I) is only half stated).** Theorem 1 needs that *all* internal moves are admissible, not only that the admissible moves are internal. (If no move is admissible, then B=g, and B need not be a supersolution, also on a convex state space.) Also, the source does not ask a question; it says that the answer is not known.
(a) Old: `Nazarov, Treil and Volberg asked whether the solvability`
New: `Nazarov, Treil and Volberg left open whether the solvability`
(b) Old: `Suppose that all moves run inside the state space, for instance that the state space is convex, and that a long move`
New: `Suppose that the admissible moves are exactly those that run inside the state space, for instance that the state space is convex and all moves in it are admissible, and that a long move`
(c) Old: `Both answers are positive if all moves run inside the state space and if long moves`
New: `Both answers are positive if the admissible moves are exactly those that run inside the state space and if long moves`
(d) Old: `The first condition holds, for instance, if the state space is convex. In general both answers are negative;`
New: `The first condition holds, for instance, if the state space is convex and all moves in it are admissible. In general both answers are negative;`

**F6 (Section 1.9; which part is answered).** See Section 2, second item.
Old: `The question in \cite{NTV01} is about a method and does not fix a class of problems.`
New: `If (I) or (G2) fails, we do not discuss whether (P) still has some solution whenever the estimate holds. The question in \cite{NTV01} is about a method and does not fix a class of problems.`

**F7 (Section 1.7; credit).** For f=0 the concavity in Lemma 2.3(a) is Lemma 2.11 of Oberman–Ruan (functions on ℝ^n, directions in a symmetric spanning set), who refer to Alvarez, Lasry and Lions for the convex case.
Old: `This includes the equation of Burkholder's inequality, up to the boundary conditions.`
New: the same sentence, followed by `For $f=0$ the concavity in Lemma~\ref{lem:integrated}(a) is stated in \cite[Lemma~2.11]{OR}; for convex functions it is due to Alvarez, Lasry and Lions, see the reference there.`

**F8 (Remark 5.1; over which weights?).** Section 1.2 says that in all five problems B is the Bellman function of the source, where the supremum runs over all weights; Section 5.5 treats step functions only.
Old: `and this does not decrease the value. So $B$ is the supremum of $\av{w^p}$.`
New: `and this does not decrease the value. So $B(x)$ is the supremum of $\av{w^p}$ over the positive dyadic step functions $w$ with $(\av{w},\av{\log w})=x$ whose positions lie in $D$. By Fatou's lemma the supremum over all weights with these two properties is the same.`

**F9 (Section 1.7; standard reference).** The monograph on the method is not mentioned, although its Chapter 2 is about the analogy with stochastic control (sections "Bellman functions of stochastic optimal control problems and Bellman PDEs", "Almost perfect analogy …").
(a) Old: `For smooth solutions on convex domains see also Vasyunin and Volberg \cite[Section~5]{VVB}.`
New: `For smooth solutions on convex domains see also Vasyunin and Volberg \cite[Section~5]{VVB}, and for the relation of the method to stochastic control their book \cite[Chapter~2]{VVK}.`
(b) New last bibliography item: V. Vasyunin and A. Volberg, *The Bellman function technique in harmonic analysis*, Cambridge Studies in Advanced Mathematics 186, Cambridge University Press, Cambridge, 2020; DOI 10.1017/9781108764469.

## 5. Sources opened

- **[NTV01]**: complete text of the preprint. (1.8), (2.7), (3.5), (3.11), Sections 2.3–2.3.5, 3.1–3.3, 4.1, 5 compared with every place where the paper uses them. (3.11) has indeed no gain term and the wrong sign of the drift. Quotation on p. 24: verbatim. F2, F3, F4.
- **[NVV]** (arXiv version): (1) in Section 2.3, continuity in 2.2, strict monotonicity in 2.5, B=cΦ for x ≥ √3 and the failure of the inequality for 0<x<√3 in 2.6. As quoted.
- **[OR]** (arXiv version): Theorem 2.13 with condition (12) on bounded domains, Lemma 2.11. As quoted; F7.
- **[CIL]** (arXiv version): Theorem A.2 (F1); value functions as viscosity solutions in the notes; Perron's method with the local modification in Section 4.
- **[SV]** (arXiv version): Theorems 2c, 2d, (3.5), Proposition 6. As quoted. **[SV2]**: Definition 2.2. **[HV]**: Theorems 1.5, 1.6. **[VVB]**: Section 5. **[VVC]**: refers to Melas for the exact function.
- **[Vas]**: Theorems 1_∞ and 2_∞ (text of the publisher's version); with s_+=a' and r_+=−σ the formula there is (5.4).
- Bibliographic data of all 19 items: compared with the DOI records; no error. (The record of [VV] gives 201–223, the paper 201–222; both occur.)
- **[Mel]**: abstract and introduction (exact function for the dyadic Carleson embedding; V_0 is credited there to Nazarov–Treil, as in F4). **[Kry]**: title and abstract of Chapter 6 ("Controlled processes with unbounded coefficients: the normed Bellman equation").
- Book of Vasyunin and Volberg: table of contents and preview only. Of its freely accessible predecessor, arXiv:1106.3899, Section 5 was read and the rest was searched: verification theorems for classical solutions are mentioned; I found nothing on necessity, on sufficiency for non-smooth functions, or on viscosity solutions.
- **[VV]** (text of the publisher's version): Theorem 3, (3.1), is stated there also for the dyadic problem; with m=0, M=1 and the factor 4 between the two normalizations it gives 16√(uv)−4uv.
- **[ISVZ]** (arXiv version): searched; minimal locally concave functions, homogeneous Monge–Ampère equation almost everywhere (Section 2.2.1). As described.
- Not opened, only the bibliographic data: Burkholder 1984 (the theorem that is used is also Theorem 4.1 of [NTV01]), Blanc–Rossi, [Obe], [IOSVZ], [SZ].
- A short search (arXiv: five queries that combine viscosity, Bellman function, dyadic, martingale, supersolution; web) found nothing that contains Theorem 1 or uses viscosity solutions for the question of [NTV01].

## 6. Writing and form

Author line, Acknowledgments sentence and metadata are as required; no other mention of tools or companies; no e-mail address. A fresh compilation gives 16 pages, no warnings, no overfull or underfull boxes. The letter V_0 denotes two different functions (Section 4.2 and Theorem 3(b)); this is harmless. No undefined symbols, no unused references.

## 7. Remark for the coordinator (no change requested)

Proposition N of the hostile audit (if g is finite and locally bounded from below, all internal moves are admissible and (G1) holds, then (P) is solvable whenever B is finite and locally bounded in Ω) is correct; I checked its proof: the problem with the internal moves only and with the gains min(G, ∫(1−|t|)f(x+tα,α)dt), min(H, ∫h(x−tβ,β)dt) satisfies (I), (G1), (G2), has the same conditions (P1)–(P4), and its Bellman function lies between g and B. It answers the literal question of the source ("is solvability necessary?") positively in general. It was proved by one check only, so F6 leaves it out.

## 8. Files

`code_audit1/fixes.diff` (17 replacements), `code_audit1/check_paper1.py` with output `check_paper1.log` (numerical and symbolic checks; evidence only).
