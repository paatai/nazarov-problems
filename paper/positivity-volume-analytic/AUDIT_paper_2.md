Curated by Paata Ivanisvili

# Paper audit 2 of `paper/positivity-volume-analytic/main.tex` (problems N084 and N227)

- Audited version: md5 `702c0ccbf4d0fd6356742217fc712f26` (781 lines, 16 pages). Start 16:25 PT, Monday 21 December 2026; first version of this report 16:46 PT; end 16:58 PT. The md5 is the same at the end.
- The other audit was not opened. The paper was judged on its own; in the target folder only the lines of the hostile audit about [DF] and about the sources that it had opened were looked at.
- Patch: `code_audit2/fixes.diff` (15 replacements for 10 issues). All old texts occur exactly once. The patched file compiles in three runs without any warning (17 pages).

## Overall verdict: ACCEPT WITH FIXES (FATAL 0, MAJOR 0, MINOR 10)

All numbered statements are correct as printed. All proofs were derived again from the definitions and are complete, except for one wrong range of radii in the
proof of Theorem 3(a) (issue 1), which is repaired by changing one number. The other issues concern the exact form of citations, credits and wording. The most
important of them is issue 4: an announced joint work of Logunov and Nazarov on the same subject is not mentioned.

## Verdict table

| Statement | Statement correct | Proof | Remarks |
|---|---|---|---|
| Theorem 1 (eigenfunctions, n ≥ 3, real-analytic) | yes | complete | Prop. 7.2 + (F1)–(F3); both cases checked, including small λ |
| Theorem 2 (round spheres) | yes | complete | lift (8.4) checked by hand, symbolically (675 triples (n, j, N)) and numerically for n = 3 |
| Theorem 3(a) (harmonic functions, lower bound) | yes | one range of radii wrong | issue 1 |
| Theorem 3(b) (harmonic functions, examples) | yes | complete | β(B, P_N) ≤ 4N/3 ≤ β |
| Theorem 4 (polynomials, exact order; (log N)^(-2) for n = 3) | yes | complete | lower bound from Theorem 3(a) at a zero of P in B(0, 1/2) |
| Theorem 5 (local theorem) | yes | complete | layers, thin layers and both cases checked with all constants |
| (E1)–(E3), Section 2.3 | yes | complete | wording of a reference: issue 9 |
| Lemma 3.1, (3.2)–(3.4) | yes | complete | the identity P − R = −(n−2)D + O(ε)D rederived; tested numerically with a metric that is not rotation invariant |
| Lemma 4.1(i), (ii) | yes | complete | |
| Lemma 4.2 (logarithmic derivative) | yes | complete | the three delicate steps are correct, see below |
| Lemma 4.3 (doubling on a line) | yes | complete | tested numerically, K up to 10^7; credit: issue 3 |
| (5.1)–(5.4) | yes | complete | 0.49/3 = 0.1633; 3·3.9 = 11.7; (5.4) follows from the sharp inequality of [BG] |
| Lemma 5.1 (doubling in the ball) | yes | complete | order of the choices of ε', L, T', K_0 is correct |
| Proposition 5.2 (one layer) | yes | complete | |
| (6.4), β(B, Q) ≤ 4N/3 | yes | complete | log(2 + √3) = 1.3170 |
| Lemma 7.1 (reduction) | yes | complete | c_1, then Λ = 40/c_1, then η_g: no circle |
| (D) | yes | citation | read in the source; the exponent there has an additive constant: issue 7 |
| Proposition 7.2, (F1)–(F3) | yes | complete | |
| Lemma 8.1 (bounded outside a tube) | yes | complete | also for n = 3 (singular weight); tested by direct integration for n = 3, 4, 5 |
| Proposition 8.2 | yes | complete | |
| Lemmas A.1, A.2 (holomorphic extension) | yes | complete | induction checked with all factors |

## Issues

All are MINOR. The numbers are those of the replacements in the patch.

**1. Proof of Theorem 3(a): Lemma 3.1 does not cover the radii that are used.** Lemma 3.1 is about functions in B(0,6) and radii r ≤ 4. If u is harmonic in the unit
ball, rescaling (u(x/6)) gives the monotonicity of N_u on (0, 2/3] only, not on (0,1) as printed, and H_u(0.9) is outside this range. The claim itself is true (it is
Almgren's theorem), but it is not what the lemma says. Repair: use the radius 0.65 in place of 0.9.
- 1a. Old: `By Lemma~\ref{lem:frequency}, in the Euclidean case and rescaled, $\cN_u$ is nondecreasing on $(0,1)$ and $r(\frac12\log H_u)'=\cN_u$. So`
  New: `By Lemma~\ref{lem:frequency}, applied to the harmonic function $x\mapsto u(\frac x6)$ in $B(0,6)$, $\cN_u$ is nondecreasing on $(0,\frac23]$ and $r(\frac12\log H_u)'=\cN_u$ there. So`
- 1b. Old: `\le C\log\frac{H_u(0.9)}{H_u(0.6)}\le C(1+\beta(\B,u)) ,`
  New: `\le C\log\frac{H_u(0.65)}{H_u(0.6)}\le C(1+\beta(\B,u)) ,`
- 1c. Old: `because $H_u(0.9)\le C\max_{\overline\B}|u|^2$ and $H_u(0.6)\ge cM_u(\frac12)^2$, as in \eqref{eq:HM}.`
  New: `because $H_u(0.65)\le C\max_{\overline\B}|u|^2$ and $H_u(0.6)\ge cM_u(\frac12)^2$ by \eqref{eq:HM} for the same function.`

**2. Section 1.1: what Donnelly and Fefferman state on p. 182.** The printed statement there is Corollary 7.10: min(vol M⁺, vol M⁻) ≥ C vol M, for the whole manifold.
The version for a fixed ball D is how [NPS, (1.3)] quotes the result; it follows from the argument ((7.9) and Lemma 7.4 on p. 181 f.), but it is not stated there.
- Old: `For real-analytic metrics Donnelly and Fefferman \cite[p.~182]{DF} proved that this fraction is bounded from below by a positive constant depending only on the metric, if $D$ is fixed and $\lambda$ is large enough; see \cite[(1.3)]{NPS}.`
  New: `For real-analytic metrics the argument of Donnelly and Fefferman \cite[p.~182]{DF} shows that this fraction is bounded from below by a positive constant depending only on the metric, if $D$ is fixed and $\lambda$ is large enough; see \cite[(1.3)]{NPS}. (Their own statement \cite[Corollary~7.10]{DF} is about the whole manifold in place of $D$.)`

**3. Section 1.3: the argument on lines is also in [DF].** Lemma 4.3 is a variant of [DF, Proposition 5.1] (one complex variable: outside a set of measure ε, log F differs from the
logarithm of its mean over an interval of length C/d by at most C(ε)), and [DF] derives the statement in several variables from it. The paper cites only Proposition 5.11 and lists "an
argument on lines" as a difference. The true difference from [Wa] is that [Wa] quotes the result and the paper proves it.
- 3a. Old: `is due to Donnelly and Fefferman \cite[Proposition~5.11]{DF}; see also \cite[Proposition~4.2 and Appendix~C]{LPS}.`
  New: `is due to Donnelly and Fefferman, in one complex variable \cite[Proposition~5.1]{DF} and in several variables \cite[Proposition~5.11]{DF}; see also \cite[Proposition~4.2 and Appendix~C]{LPS}.`
- 3b. Old: `Bounded doubling at scale $1/K$ is proved by an argument on lines (Lemmas~\ref{lem:line} and~\ref{lem:doubling}).`
  New: `Bounded doubling at scale $1/K$, which \cite{Wa} takes from \cite{DF,LPS}, is proved here, by an argument on lines in all directions (Lemmas~\ref{lem:line} and~\ref{lem:doubling}).`

**4. Section 1.3: missing literature (should be fixed before the paper goes out).** The paper says that Theorems 1 and 2 "are new as far as we know", but it does not mention the joint work of Logunov
and Nazarov on the sign of Laplace eigenfunctions, which was announced in lectures since 2022 (abstracts: University of Zurich, 2 December 2022, "Sign of eigenfunctions"; MIT, 16 April 2024, "Sign of
Laplace eigenfunctions"; neither is restricted to surfaces, and the second one names the question of [NPS, §7.2]). Muirhead and Wigman (arXiv:2604.22567v2, §1.1) report
that it extends quasi-symmetry to smooth closed surfaces. The companion paper [Iv] mentions all this; here it is missing.
- 4a. Old: `For real-analytic metrics this follows from Theorem~\ref{thm:main}, applied to $f$ and $-f$.`
  New: the same sentence, followed by ` Logunov and Nazarov have announced joint work on the distribution of the sign of Laplace eigenfunctions and on the question of \cite[\S7.2]{NPS} at which scale quasi-symmetry breaks down (abstracts of lectures of Logunov at the University of Zurich, 2~December 2022, and at MIT, 16~April 2024). According to \cite[\S1.1]{MW} it extends quasi-symmetry to all smooth closed surfaces. We have not seen this work, and we do not know whether it contains results for $n\ge3$.`
- 4b. Old: `\bibitem{Na}` (with the line break)
  New: `\bibitem{MW}` / `S.~Muirhead and I.~Wigman, \emph{Sign-balance of random {L}aplace eigenfunctions}, preprint, 2026, arXiv:2604.22567v2.` / empty line / `\bibitem{Na}`

**5. Section 1.5: the question about the radii has a source.** It is the question of [NPS, §7.2] ("can this happen on the wave-length scale?"), which is not cited.
- Old: `For the round sphere $\Sn^2$ the last question is answered in \cite[Corollary~D]{Iv}.`
  New: `For $n=2$ the question about the radii is asked in \cite[\S7.2]{NPS}, and for the round sphere $\Sn^2$ it is answered in \cite[Corollary~D]{Iv}.`

**6. Abstract and Section 1.3: "but they are complete".** This suggests that the proofs in Wang's preprint are not complete. The paper gives no reason for that. (I did not check that preprint line by line; see the remark in the section on citations.) A neutral wording:
- 6a. Old: `our proofs follow the same scheme, but they are complete and do not depend on it.`
  New: `our proofs follow the scheme of that preprint, but they do not use its statements.`
- 6b. Old: `Our proof of the lower bound is complete and does not use any statement of \cite{Wa}, but it follows the same scheme.`
  New: `Our proof of the lower bound does not use any statement of \cite{Wa}, but it follows the same scheme.`

**7. Section 7.2: exact form of the doubling estimate.** [DF, Theorem 4.2(ii)] reads max over B(x,δ) ≥ exp(−C_9 √λ − C_10) · max over B(x,2δ), for δ < a_6 h. The additive constant is absorbed because λ ≥ 3; this should be said.
- Old: `This is \cite[Theorem~4.2(ii)]{DF}, which holds for all smooth metrics and in every dimension; it is also quoted in \cite[(1.6)]{NPS}.`
  New: `This is \cite[Theorem~4.2(ii)]{DF}, which holds for all smooth metrics and in every dimension; the additive constant in the exponent there is absorbed because $\lambda\ge3$. The estimate is also quoted in \cite[(1.6)]{NPS}.`

**8. Section 1.1: β(B, u) is not defined for the open ball.** β(D, u) is defined for closed balls D, but B is the open unit ball, and β(B, u) is used in Theorem 3.
- Old: `The question about harmonic functions is repeated in the survey`
  New: `For the open ball $\B$ we write $\beta(\B,u)$ in place of $\beta(\overline\B,u)$. The question about harmonic functions is repeated in the survey`

**9. Section 2.3, (E1): Harnack's inequality in [GT, Theorem 8.20]** is stated for balls B_R inside B_{4R}; the paper uses the ratio 2.
- Old: `For (E1) see \cite[Theorems~8.17 and~8.20]{GT}.`
  New: `For (E1) see \cite[Theorems~8.17 and~8.20]{GT}; for the second part one covers $B(x,\frac r2)$ by smaller balls.`

**10. Preamble: the environment `remark` is declared but never used.**
- Old: the two lines `\theoremstyle{remark}` and `\newtheorem{remark}[lemma]{Remark}`. New: nothing.

## Notes on the derivation (points where a hostile reader would look first)

- **Lemma 3.1.** With t = log r, (P − R)_t = −2(n−2)P + O(ε)(P + R) and E_t = e^{(n−2)t}(P + R) give (e^{(n−2)t}(P − R))_t = −(n−2)E_t + O(ε)E_t. Integration from −∞ is allowed because ε(t) increases, E_t ≥ 0 and all
  terms are O(e^{nt}). Then D_t = 2P + O(ε)D, and Cauchy–Schwarz gives the monotonicity. Correct for a metric b_r that depends on r and on the direction.
- **Lemma 4.2.** (i) The measures sit in the closed upper half-plane, so Im S_k ≥ −C below the axis and |T_k| ≤ 1; at real zeros T_k extends by 0. (ii) The set where |Re S_k| ≥ 1/k has measure below 1/k, so ∫|Re T_k| ≤ 3/k; the
  weak-* limit of the boundary values vanishes on the upper side, and Re T_∞ has boundary value 0. (iii) A zero of T_∞ on (−1,1) has even order because α ≥ 0, but |S(t_0 − iε)| ≤ μ(Q)/ε + C; so there is none. (iv) The potential decreases
  to its value on the axis, so v = c_0 at every point of (−1,1), and averages over intervals converge because the kernel is continuous after integration in t. The contradiction is −1/40 > −1/8. K_k need not tend to infinity.
- **Lemma 4.3.** Near zeros: factor at most 3ρ/|t − Re ζ|. Far zeros: log|1+ξ| ≤ Re ξ + |ξ|². The far sum is real because the far set is symmetric. All constants in (4.2) are right (3 Z_2 and Z_3). The square root of a function that maps
  the lower to the upper half-plane gives the weak estimate for S_0.
- **Lemma 5.1.** For fixed p and θ the exceptional set has measure at most Cε', with T' and K_0 independent of p and θ; Fubini and Chebyshev give half of the directions; (5.4) with |E| ≥ |W|/2 gives (8nK/A')^j, and A' = 16nA gives the factor 2^{−j}.
- **Proposition 5.2.** Order of choices: C_2, then ϱ and η, then ρ_1, then c_* and κ', then A = 2C_H/c_*, then T, then c_2, then K_0. No circle. The case v(x) > 0 and the case v(x) < 0 both give |v(x)| ≤ C_H m⁺.
- **Theorem 5.** The half-length of J_j is 5δ and τ + η ≤ 4.01, so (6.1) is used only inside J_j. (6.2) absorbs (n/2) log(1/(ηδ)) + C into ηK and into (2 − 1/3)ηK. Thin layers: δ_j ≤ C_4(j+2)2^{−j}.
- **Lemma 7.1.** The Dirichlet problem is uniquely solvable by (7.2); the two-constants theorem is applied in half-discs of radius 20 at height below 10, so the harmonic measure of the diameter is bounded from below; ψ^{n−2} = φ_1² for ψ = φ_1^{2/(n−2)}.
- **Theorem 1.** Case 2: d(p_i, p_j) > 2σ and B(p_i, σ) ⊂ B(x, R/2 + 2σ) ⊂ D. Proposition 7.2 uses four doublings (radii r/2, r, 2r, 4r), and 4r ≤ 0.77 η_g < r_g.
- **Lemma 8.1.** 1 + a²/ϱ² avoids (−∞, 0] for Re a < 0, so the principal branch may be used; it is positive on the open segment. For n = 3 the end-point singularities have order 1/2. All bounds on the three other sides are right.
- **Lemma A.1.** The factor 4 bounds (1 − 1/m)^{−m} for m ≥ 2. No derivative of order k + 2 occurs on the right-hand side because γ ≠ 0. The absorbed coefficient is at most 4n²C_Gε(C_a + 1).

## Numerical tests (evidence only; one core; scripts not kept in the repository)

| Test | Result |
|---|---|
| Entire function E of [NPS, §6.1], computed as a Cauchy integral with 90 digits | sup of the test values of \|E\| outside the half-strip and of \|E − exp exp\| inside: 0.46 |
| Lemma 8.1, n = 3, 4, 5: average over the sphere integrated directly, without changing the contour; 0 ≤ x_1 ≤ 4 (3.5 for n = 4), 2 ≤ \|x'\| ≤ 4 | \|U\|/(1+\|x\|)^n ≤ 0.023, 0.012, 0.0055, while exp exp x_1 reaches 5·10²³; for n = 3 and 1.6 ≤ \|x'\| ≤ 1.95 also \|U\| ≤ 0.83 |
| Theorem 4, upper bound, n = 3: R = 1.5, 2, 2.5, 3; N = degree with Taylor tail < 1/2 on B(0,R) | N = 99, 353, 1175, 3767; volume fraction 0.078, 0.077, 0.064, 0.055; fraction·(log N)² = 1.6, 2.7, 3.2, 3.7 (bounded, as claimed); no positive value found outside the tube of radius π/2 + 0.02 |
| Thin tubes for small degree, n = 3: axisymmetric harmonic P with P(0) = 0, degree ≤ N, P < 0 on B outside a tube of radius ρ_N (linear programs; each solution checked on a fine grid of the two boundary curves, which is enough by the maximum principle) | N = 2, 4, 6, 8, 12, 16, 20: ρ_N = 0.82, 0.63, 0.51, 0.42, 0.33, 0.30, 0.29; ρ_N log N between 0.57 and 0.92 |
| Theorem 2, n = 3: f_δ on S³ from (8.4), N = 99 | positivity fraction of D: 0.0795, 0.0778, 0.0778 for δ = 10⁻², 10⁻⁴, 10⁻⁸; for P_N: 0.0778; sup \|f_δ − P_N\| = 1.8·10⁻⁶ for δ = 10⁻⁸ |
| Lift (8.4) | harmonic for all 675 triples 3 ≤ n ≤ 7, j ≤ N ≤ 15; ten explicit polynomials in Cartesian coordinates |
| Lemma 3.1 for h = I + ε(x×e₃)(x×e₃)ᵀ on R³ (analytic, satisfies (g2), not rotation invariant), \|ε\| ≤ 0.05, r ≤ 2, 84 random functions (12 of them with ε = 0) | D > 0; \|P − R + D\| ≤ 0.81 \|ε\| r² D; (log N)_r ≥ −0.14 \|ε\| |
| Lemma 4.3 with 12 real zeros of multiplicity K/4, A = 8 | the quantiles of log sup\|F(z)/F(t)\| are stable for K ≥ 10⁵ (median 146, 90 %: 945, 99 %: 8.8·10³); for K = 10³ they are not, so K_0 has to depend on ε as stated |
| Lemma 4.2, 3000 random functions that satisfy all hypotheses (K = 400, c = 0.4, ρ_1 = 0.1) | \|F'\| ≥ 0.02 K\|F\| on at least 80 %, and \|F'\| ≥ 0.1 K\|F\| on at least 41 % of [−1,1] |
| Lemma A.1, recursion with equality, k ≤ 40, n = 3, 4, 6 | N_k ≤ k! Λ_0^k holds |

## Citations (what was opened, and the result)

| Reference | Opened | Result |
|---|---|---|
| [DF] | scan of the journal, pp. 170, 172–174, 177, 178, 181, 182 | Theorem 4.2(ii), Propositions 5.1 and 5.11, Corollary 7.10: issues 2, 3, 7. The dependence of the constants and "all smooth metrics" are right |
| [NPS] | arXiv v2 | Theorems 1.4, 1.5, 2.2, 6.1, Lemmas 3.3, 3.4, (1.3), (1.6), (6.3), (6.4), §5, §6.2, §7.4: right; the long quotation is exact |
| [Wa] | v1 and v2 | Theorem 1.6, Proposition 6.6, Lemma 2.1, the quotation from §1, the dates of the versions (10 and 22 September 2026), the credit to Greilhuber, Logunov and Sodin: right. There is no later version. v1 has nothing on positivity sets. The description of how [Wa] bounds the logarithmic gradient (Propositions 3.2 and 6.5) is right |
| [LPS] | arXiv v1 | Definition 6.1, Lemma 6.5, Section 7, Proposition 4.2, Appendix C (Proposition C.1): right |
| [LM], [GM] | arXiv v1, v4 | §3.7 asks the question for harmonic functions in Rⁿ; §4.3.3 contains the quoted belief: right |
| [Ma], [Ma2], [CLMM], [CM], [Lo] | arXiv versions named in the list | Theorem 1.2 and §5; Theorems 1.3 and 1.7; Theorem 1.2; Theorem 1.1; Theorem 1.2: right |
| [Na] | archived page | Problem 1: the quotation is exact |
| [GT] | text of the book | Theorems 6.2, 8.17, 8.20, 9.11: right (8.20: issue 9). Theorem 6.15 (Fredholm alternative) is known to me by this number; the page was not available |
| [BG] | not opened; quoted in three later papers of A. Brudnyi and others | (5.4) is the standard corollary, with the same constant 4n |
| [Iv] | the companion file | title, Theorem A and Corollary D: right |
| [Al], [Ca], [GL], [MN] | bibliographic data only | right |

All DOIs were resolved; authors, volumes, years and pages agree with the list of references.

*Remark (no change needed).* [DF, Proposition 5.11] is stated for "a suitable cube R"; [LPS, Proposition C.1] and [Wa, Proposition 6.3] use it for every sub-cube of ½Q_0. The paper does not depend on this point, because Lemma 5.1 is proved. This is a good reason to keep that proof.

**Comparison with Wang in the introduction.** It is fair and complete: priority for both parts of Theorem 3 is given to him, the version is named, the common scheme and the common construction of the examples are credited, and the claim of novelty is restricted to Theorems 1 and 2. After the fixes for issues 3 and 6 the description of the differences is exact and the tone is neutral.

**Search for missed literature.** arXiv listings (positivity sets, sign and asymmetry of eigenfunctions, doubling index, nodal volume; up to 18 December 2026) and the papers that cite [NPS]. Apart from the works cited in the paper, no result on the volume of positivity sets in dimension n ≥ 3 was found.
The only gap is the announced work of Logunov and Nazarov (issue 4). The December 2026 preprint of Foster, Greilhuber, Jiang and Wang (arXiv:2612.11442) is about critical sets and has nothing on positivity.

## Writing

- Author line, PDF author, Acknowledgments (one unnumbered subsection with exactly the prescribed sentence): right. No other mention of tools, companies or addresses.
- Title and abstract claim nothing beyond the theorems: sharpness is claimed for the class of real-analytic manifolds, and the text says that only spheres are treated and that the radii are not controlled.
- No undefined symbols except issue 8; no undefined or unused references; no overfull or underfull boxes; all labels resolve.
- The text is clear and self-contained up to [DF, Theorem 4.2(ii)], [NPS, §6.1] (the function E), [BG] and textbook facts, and it says so.

## Remark for the coordinator

The companion `paper/local-asymmetry-sharp` still says that for n ≥ 3 it is not known how small the ratio can be. If both papers go out, that sentence should refer to the present paper (this is also noted in `STATUS.md`).
