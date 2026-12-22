Curated by Paata Ivanisvili

# Paper audit 2: `paper/bellman-equation-viscosity/main.tex` (N012)

Monday 21 December 2026, times in PT. Audit started 17:42. The other paper audit was not opened.

- `main.tex` at the start (17:43): md5 `ddd28e4bb6d2cd392db902d6cfe8c152`.
- `main.tex` after the freeze (compared at 17:56, 18:02 and at the end): md5 `ddd28e4bb6d2cd392db902d6cfe8c152`, no difference. All replacements refer to this version.

## 1. Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1 (credit), MINOR 5. All statements are correct as printed and all proofs are complete. No fix changes a statement, a hypothesis or a proof. `code_audit2/fixes.diff` contains all fixes. It was applied to a copy with `patch -p1`, and the copy compiles (three runs) with no warning, no undefined reference and no overfull or underfull line (17 pages instead of 16).

| | Issue | Place |
|---|---|---|
| M1 MAJOR | Nazarov-Treil 1996 is missing. The function V_0 is attributed to the wrong paper, and the known half of the equivalence is credited only for smooth functions | Theorem 3(b), Sections 1.6, 1.7, 5.3, references |
| m1 | The remark of the source on C^2 Bellman functions holds "under some additional assumption"; this is omitted | Sections 1.1, 1.7 |
| m2 | The viscosity characterization of convexity and of directional convexity is known (Alvarez-Lasry-Lions; Oberman-Ruan, Lemma 2.11) | Section 1.7 |
| m3 | The concavity of BB∘Φ^{-1}, for functions that are not smooth, is in Section 2.4 of the square function paper | Section 1.7 |
| m4 | Aleksandrov's theorem is stated in the guide for semiconvex, not only for convex functions | Section 3.3 |
| m5 | "For the five problems the function B is the Bellman function defined there; see Section 5" and "B>g in all of Ω in the five problems": for the inverse Hölder problem neither is shown (only step functions are treated) | Sections 1.2, 1.3, Remark 5.1 |

## 2. The main theorem, re-derived from the definitions

*Lemma 2.1.* (a) Parabola above the chord, minimum of w-ψ in the interior. (b) ψ' = -η-3L(t-t_2)_+^2 < 0, ψ is C^2. Correct.

*Lemma 2.2 (lines).* Own derivation: after subtraction of (t-t_0)^4 the contact is strict. The minimum of v-Ψ_η over Z is at most 0, so |y_η|^2 ≤ cη, every limit point t* satisfies u(t*) ≤ ψ(t*), hence z_η → z+t_0e, an interior point of Z. The inequality of the definition is used at z_η for the single direction e, and f, h are continuous. The sign of the drift term is right. No smoothness of v is used.

*Lemma 2.3.* (a) Taylor with integral remainder gives ½(P(s)+P(-s))-P(0) = ∫(s-|t|)f. (b) The primitive of the drift gain is only C^1; the polynomial approximation makes all test functions C^2. Correct.

*Lemma 3.2.* The integrals increase to ∫(1-|t|)f because f ≥ 0. If the limit is infinite, no real V exists, so there is no contradiction. The liminf is superadditive, so (P3) is applied to both ends. (I) is used only here and in "internal ⇒ admissible".

*Lemma 3.3.* (a) Bernstein-Doetsch on lines, then the basis in C. (b) b(s_{n+1})-b(1) ≥ ½(b(s_n)-b(1)) with s_{n+1} = ½(1+s_n); the limit exists by concavity on [0,1). Correct also if B jumps at the boundary. (c) Uses (G1) at the contact point only.

*Section 3.2.* The lowered function v = min(B, φ-ε): B-g is lower semicontinuous, so B-g ≥ c_0 on N, also if g = -∞ there; v = B near ∂N and near D∖Ω; test functions from below touch B or φ-ε; (P4) holds because v = B on D∖Ω and v ≤ B elsewhere. Then "(c) ⇒ (a), B ≤ V" is applied to v. There is no circularity, since that implication does not use (a). Long moves that start in N are covered by Lemma 3.2.

*Section 3.3.* The bound m, local concavity, and the literal equation almost everywhere: correct (m4 for the wording of Aleksandrov's theorem).

*Silent smoothness:* none found. The places where a derivative is taken are test functions, f and h are only continuous, and in Sections 4.4, 5.1, 5.2 only continuity of the supersolution is used.

*Quantifiers:* (P2) needs {V>g} open: V continuous, g upper semicontinuous. "B>-∞" excludes ∞-∞ in Lemma 3.1. "Locally bounded" is used in Bernstein-Doetsch. All are assumed.

## 3. The examples

| Statement | Own check |
|---|---|
| Theorem 2(a) | ∂_1b = c(1-w)e^w, ∂_2b = (c/2)e^w, Hessian (4.1) by hand and symbolically; no chord starts on the parabola; P_k = ½(S_k+P_{k+1}), variance 2a^2 < ε^2, value ≥ n/2; 9/4 (log 2)^2 > 1. Correct |
| Theorem 2(b) | Cases 1-3 by hand (perspective function; positive end ≥ 2x_1+2; -2x_1^2-4x_1 ≤ -θω^2 since θ ≤ 2x_1). 120000 random chords, no violation of (4.2). φ touches from above for \|x_1\| ≤ (1-x_2)^2. Correct |
| Theorem 2(c) | Gains 1/16 at every step; α^4 ≤ α^2; affine and 0 < B ≤ 1-x^2 is impossible. Correct |
| Theorem 2(d) | (4.4) by hand; fourth order term 1/8-1/4+1/24 = -1/12; u_xxxx = (x^3-3x)e^{-x^2/2}. Correct |
| Theorem 3(a) | First problem: zeros of e^s-ϰ(1+s), P'' = 2f, value 8 log ϰ. Two weights: b midpoint concave, b(m)-b(m') ≥ 8(m^2-m'^2), slope 16 at the end, b(0+) ≥ 0. The chord (2,v/2), (0,3v/2) leaves D exactly for v > 8/9. Recursion with the two families of internal chords alone gives 16m on a grid. Correct |
| Theorem 3(b) | (I), (G1), (G2), closedness and span of C, B > g, both upper bounds, (P4). V_0 and random moves of the key property: no violation. Correct |
| Theorem 3(c) | c_n, monotonicity of σ_n-(n-1), q(1) = 0; first and second derivatives of V by differentials; monotone quotient; chain of points. V agrees with Vasyunin's B_max. Correct |
| Remark 3.4, Remark 5.1 | Correct; Remark 5.1 needs m5 |
| One-dimensional test (own) | D = [0,1], f = w(x)α^2 with variable w, G equal to the right side of (G2), an obstacle g: the least discrete supersolution for all grid chords equals the solution of max(½V''+w, g-V) = 0 up to 10^{-13} |
| One-dimensional test with a drift (own) | D = [0,1], h = k(x)β, no other gains, g = 0: Theorem 1 predicts B(x) = ∫_0^x sup_{y≥t} k(y) dt (V concave, V' ≥ k, V ≥ 0). The recursion over all grid chords and drifts gives this function up to 10^{-10} |
| Carleson embedding, own test | The explicit Bellman function (Melas; Vasyunin-Volberg, (1.6)-(1.7)) satisfies the main inequality for 69488 random long moves and B ≤ V_0; at random points the largest eigenvalue of D^2B is 0 (10^{-15}) and B_M > f^2. This is exactly what Theorem 3(b) predicts, with the supremum attained by a chord and not by a drift |

*Comparison with the sheet N012.* Theorems 1-3 are those of the sheet. Two statements go further: "B is the least solution of (P)" in the two non-convex problems of Theorem 3(a) (end of Section 5.2, abstract), and Remark 5.1(ii). STATUS.md gives the reason for both, and I re-derived both proofs. The first is in the constructor's report and in the blind reconstruction. The second was so far only in the hostile audit (the blind reconstruction notes only that (P4) is not void there); this audit is its second check, so it can stay. The sheet has the words "under some additional assumption" that are missing in the paper (m1).

## 4. Sources that were opened

| Source | Result |
|---|---|
| Nazarov-Treil-Volberg 2001, preprint of 31 pages | (1.8), (2.7), (3.11), Sections 2.3.4, 2.3.5, 3.1-3.3, 4.1 and 5 compared. Both quotations are exact (p. 30, fifth item; p. 24). (3.11) is printed without the gain and with the opposite sign of the drift, as the paper says. The five domains, gains and Bellman functions are those of the paper. Two omissions: m1 and M1 |
| Nazarov-Treil 1996, preprint | Not cited in the paper, see M1. Section 1.3: B = 4(F-f^2/(1+M)). Section 1.1.4: the second differential "can be understood in any reasonable sense"; the key property "is equivalent to 3') and 3'')", "since the domain is convex" |
| Nazarov-Vasyunin-Volberg, arXiv:2204.01336 | (N1) = (1) of 2.3, where BB is also shown to be the least supersolution; continuity 2.2; strict monotonicity 2.5; B = cΦ for x ≥ √3 in 2.6. Correct; see m3 for 2.4 |
| Slavin-Vasyunin, arXiv:0709.4332 | Theorems 2c, 2d and 5.5 as quoted. δ(ε) > ε checked: b_ε violates the main inequality for the chord with ends (0,0), (2c,4c^2+ε^2), c = ε/√2 |
| Oberman-Ruan, arXiv:1605.03155 | Theorem 2.13 as quoted (bounded domain, condition (12), uniqueness). Lemma 2.11: m2 |
| Holmes-Volberg, arXiv:1809.06469 | Theorems 1.5-1.7 (discrete level): as quoted |
| Vasyunin 2003 | Theorem 1_∞: C_max = (1-s)^q/(1-qs) for 1 ≤ q < 1/s, infinite for q ≥ 1/s, (1-s)e^s = 1/δ; Theorem 2_∞: formula (30) is V. As quoted |
| Vasyunin-Volberg 2007 | (3.1) with m = 0, M = 1 and gain \|(u,h)(v,h)\| gives 4√(x_1x_2)-x_1x_2 for the dyadic problem, that is 16√(uv)-4uv here. As quoted |
| Vasyunin-Volberg, arXiv:1006.2633, Section 5 | Verification for smooth solutions on convex domains. As quoted |
| Crandall-Ishii-Lions | Theorem A.2 is stated for semiconvex functions: m4 |
| Krylov, Chapter 6 | Title "Controlled Processes with Unbounded Coefficients: The Normed Bellman Equation". Only the title and the summary were seen |

*DOI registry.* All 19 DOIs were resolved; authors, titles, volumes, issues, pages and years agree. One difference: the last page of the two-weight paper is 223 in the registry and 222 in Math-Net.Ru, in the university repository of the first author and in the authors' own reference lists. 201-222 is kept. Nazarov-Treil 1996 has no DOI; its data are from Math-Net.Ru (aa736, MR 1428988).

## 5. Earlier statements of the equivalence

- *Discrete level:* classical (Burkholder; Nazarov-Treil 1996, Sections 1.1.2, 1.1.3; Holmes-Volberg). Credited.
- *Main inequality ⇔ infinitesimal inequalities on convex domains, without smoothness:* stated for the Carleson embedding by Nazarov and Treil in 1996 and again in the source, p. 22 ("the derivatives here can be understood in the sense of distributions"). Not credited: M1.
- *One problem without smoothness:* the square function problem, Nazarov-Vasyunin-Volberg, Section 2.4, by convolution: m3.
- *Without gains, in the viscosity sense:* Alvarez-Lasry-Lions, Oberman, Oberman-Ruan: m2.
- *The equation (attained supremum) for the Bellman function of a dyadic problem, or the viscosity sense in this field:* not found. Searched: registry, arXiv, general web search, and the full texts of 19 papers, surveys and lectures on Bellman functions in analysis. The word "viscosity" occurs there once, in the title of a cited book. In arXiv:0803.2247, Section 2, the degeneracy of the Bellman function is called a "supposition". The novelty sentence of Section 1.7 can stay after M1, m2, m3.

## 6. Fixes (all in `fixes.diff`; each old text occurs exactly once)

**M1.** (i) Theorem 3(b): "of \cite{NTV01} is another solution" → "of Nazarov and Treil \cite[Section~1.3]{NT} is another solution". (ii) Section 1.6: "But $V_0$ is not the Bellman function. In (c)," → "But $V_0$ is not the Bellman function; as is observed there, the values of the two functions for $F=\ff^2$ are different. In (c),". (iii) Section 5.3: "This is the proof of the embedding theorem in \cite{NTV01}." → "This is the proof of the embedding theorem in \cite{NT} and \cite{NTV01}." (iv) Section 1.7, after "additional arguments are used (pp.~17--18).", add: "For the Carleson embedding, whose state space is convex, Nazarov and Treil \cite[Section~1.1.4]{NT} state that the main inequality is equivalent to the infinitesimal inequalities, with derivatives that ``can be understood in any reasonable sense''; in \cite[p.~22]{NTV01} this is repeated for derivatives in the sense of distributions. So on convex state spaces the part of Theorem~\ref{thm:main} that concerns supersolutions is known in substance, and the question of \cite{NTV01} concerns the equation." (v) New reference \bibitem{NT} before \bibitem{NTV01}.

**m1.** Section 1.1: "where it is noted that a $C^2$-smooth Bellman function must satisfy the equation." → "where it is noted that, under some additional assumption, a $C^2$-smooth Bellman function must satisfy the equation." Section 1.7: "satisfies the equation is noted in" → "satisfies the equation, under some additional assumption, is noted in".

**m2.** Section 1.7, after "known results on convex envelopes.": "That a continuous function is convex if and only if its Hessian is non-negative in the viscosity sense was proved by Alvarez, Lasry and Lions \cite[Lemma~1]{ALL}; for convexity in given directions see \cite[Lemma~2.11]{OR}." New reference \bibitem{ALL} (J. Math. Pures Appl. 76 (1997), no. 3, 265-288; registry checked; its Lemma 1 is quoted from Oberman-Ruan).

**m3.** "The computation that is decisive for (d) is in \cite[Section~2.6]{NVV}." → "That the main inequality for $\BB$ implies the concavity of $\BB\circ\Phi^{-1}$, where $\Phi(s)=\int_s^\infty e^{-y^2/2}\,dy$, is shown in \cite[Section~2.4]{NVV} without smoothness, and the computation that is decisive for (d) is in \cite[Section~2.6]{NVV}."

**m4.** "(The theorem is stated for convex functions on $\R^d$." → "(The theorem is stated for semiconvex functions on $\R^d$."

**m5.** Remark 5.1: "and this does not decrease the value. So $B$ is the supremum of $\av{w^p}$." → "and this increases the value, because $t^p$ is strictly convex. So $B>g$ in $\Om$, and $B$ is the supremum of $\av{w^p}$ over the step functions of Theorem~\ref{thm:source}(c). By Fatou's lemma it is also the supremum over all weights with these averages that satisfy \eqref{eq:Ainf}, as in \cite[Section~3.2]{NTV01}." (Proof: if one stops at the intervals of generation n, the value is the mean of (E_n w)^p, and E_n w → w almost everywhere.)

*Optional, not in the diff.* (G2) is an inequality, so "subadditive" would be more exact than "additive"; the word is defined, and the usage is consistent.

## 7. Writing

Author line, acknowledgment (once, exact), PDF metadata: correct. No other tools or companies, no e-mail addresses. All 19 references are cited. No undefined symbols found. Title and abstract are accurate; the abstract separates what is proved with and without the two hypotheses.

## 8. Not checked

Burkholder 1984, Melas 2005, Blanc-Rossi, Oberman 2007, Alvarez-Lasry-Lions, and the book of Krylov beyond its table of contents were not opened (registry data only; the attributions to Burkholder and Melas are confirmed in arXiv:1006.2633 and arXiv:0803.2247, the one to Alvarez, Lasry and Lions in arXiv:1605.03155). Of the papers on non-convex domains only the introductions, and the definition of the stronger concavity in arXiv:1501.00097, were compared with Section 1.7.

## 9. Files

- `code_audit2/fixes.diff`: 12 replacements, for `patch -p1` in the paper folder.
- `code_audit2/check_audit2.py`: 23 numerical and symbolic checks, all passed (about 20 s). Evidence only; no statement of this report depends on it, except the grid tests that are named as such.
