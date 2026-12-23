Curated by Paata Ivanisvili

# Hostile audit A: target `jacobi-simon-counterpart-2` (problem N149)

Audited file: `constructor_A.md`, md5 2669600b730d0cdb0784d2b82c5e7e5b, claims of `MAIN_READY.txt`. Audit: 23:36 PT, 21 December 2026, to 00:30 PT, 22 December 2026. No `blind_*` file of the target was opened. Own programs and their outputs: `code_audit_A/`.

## 1. Verdicts

| Claim | Verdict | Novelty |
|---|---|---|
| Lemmas 1–6 | **VALID** | Lemma 2 is the Thouless formula combined with the Euler–Lagrange identity of the weight; its use here is not in print as far as I can tell |
| (1) Theorem 1, Corollary 1 (differences in ℓ²) | **VALID** | new as far as I can tell. For A = (4−x²)^{2k}: sufficiency is Kupin (2003, 2005); k = 1 is contained in Kupin (2004). Analogue on the circle: Lukic (2016) |
| (2) Theorem 2 (A(0) = A(±2) = 0, no exponent) | **VALID** | new as stated; the phenomenon (different multiplicities need different exponents) is Lukic's (2013) on the circle |
| (3) Theorem 3 (A = x⁴, q = 0, spectrum [−2,2]) | **VALID** | corollary of Breuer–Simon–Zeitouni, Theorem 9.1, plus one page |
| (4) Theorem 4 (bounded variation modulo a period) | **VALID** | not found in print |
| (5) Theorem 5 (A = 0 at all 2cos(πl/N)) | **VALID** | not found in print; (a) see (2) |
| Proposed sheet text (Section 13) and new "What remains" | **VALID WITH FIXES** F1–F5 of Section 5 | |

No proof step needed a repair. The status of N149 stays **partial**: the main question (general J, interior zeros of multiplicity ≥ 4) is not answered.
Section 7 contains an extension that I found during the audit (it narrows part (iii) of "What remains" to a very special case). It has only one check, mine.

## 2. What was checked line by line

**Source and black boxes** (F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, arXiv:math/0311469v3, read completely in TeX and PDF).
- Λ_A(J) is defined there (Definition 1.1, formulas (5), (6)) directly by the spectral data of the infinite matrix, not by a limit; formula, sign of F_A for t < −2 and the normalization 1/2π agree with Section 1 of the constructor.
- (N1) = Theorem 1.4 and the series (11); (N2) = (10) together with the sentence after (11) ("H_A(J(n)) = Λ_A(J(n))"); (N3) = Corollary 2.3. The numbers are right. The proof of (N3) is Fatou's lemma outside [−2,2] and Lemma 2.2 (semicontinuity of the Szegő functional) on [−2,2]; the integrability ρ log ρ ∈ L¹ that is needed holds for A(t)√(4−t²).
  In the direction "coefficients ⇒ Λ_A < ∞" the constructor uses only (N2) and (N3), in the other direction only "Λ_A < ∞ ⇒ the series converges". Both are what the source proves.
- (9) of the source is the formula for Φ' in the proof of Lemma 2 (there with the opposite sign of the Stieltjes transform; the constructor's sign is consistent).
- (N4) is S. A. Denisov, Proc. Amer. Math. Soc. 132 (2004), 847–852, with the hypotheses "essential spectrum [−2,2] and σ'_ac > 0 a.e. on it"; they hold when Λ_A(J) < ∞, because A(t)√(4−t²) > 0 a.e. The source uses the same theorem.
- [BSZ], Theorem 9.1 (arXiv:1703.00653v3): "Let μ be a probability measure on ∂𝔻 of the form (1.5) with real Verblunsky coefficients obeying (1.16)–(1.18). Then the integral on the left side of (1.12) is finite", with (1.16) (S−1)²(S+1)α ∈ ℓ², (1.17) (S−1)²α ∈ ℓ⁴, (1.18) α ∈ ℓ⁶ and (1.12) = ∫(1−cos θ)²(1+cos θ)log w dθ/2π.
  It is quoted correctly, and it is proved in that paper (Section 9).
- Geronimus relations, sieving and v(θ) = 2π|sin θ|σ'_ac(2cos θ): Lukic, Constr. Approx. 44 (2016), Section 4, has exactly p_{n+1}² = (1−α_{n−1})(1+α_n) for q = 0.

**The attack list of the task.**
1. *Definition for infinite matrices, eigenvalues, semicontinuity.* See above. The passage half-line/two-sided (Lemma 1) loses only finitely many terms, uniformly bounded because inf p_n > 0. Correct in both directions.
2. *p_n → 1, q_n → 0.* In Theorem 1 this is not assumed. If Λ_A(J) < ∞ it is (N4); if the two sums converge it is trivial. For J ∈ 𝒥 with differences in ℓ² but p_n ↛ 1 both sides of the equivalence are false, as it should be.
3. *Uniformity for differences only in ℓ².* The density h of H_A is one fixed real-analytic function of 2K+1 pairs. The second-order Taylor remainder is O(Σ|DY|²) with a constant that depends only on A, on the convex set |p−1|+|q| ≤ δ. The terms of first order are not small individually.
   They cancel only between J and its reflection, and the reflection moves p against q by one place; this gives the symmetrized sum ½Σ[F_1(p_n,q_n)+F_1(p_{n+1},q_n)]. I redid this computation and found no gap. The one-sided formula is really false (Section 3, test c), see fix F1.
4. *Odd multiplicities.* They do not occur: A ≥ 0 on ℝ, as in the source and in the problem of the sheet, so real zeros have even multiplicity, also at ±2. Weights that are nonnegative only on [−2,2] (for example A = 4−x², i.e. Kupin's (4−x²)^{m−1/2} with m even) are outside the source and outside all claims.
   For them the eigenvalue sum enters with the opposite sign and Lemma 3 fails (for A = 4−x² one finds F_1(1,q) = −q⁴/4, not a positive quantity of order |q|³). No fix needed; the text says "A ≥ 0 on ℝ".
5. *What the source conjectured.* Nothing precise: "We believe that related to this quadratic form condition (47) ⟨A(J_0)dj,dj⟩ < ∞, should play an important role in a counterpart of Simon's conjecture formulated for the unit circle in several talks" (p. 17). The precise problem is the one of the sheet.
   Claims 1 and 4 answer it in two classes of J; claims 2 and 5(a) say that for some A there is no answer of the form "(r2) and dj ∈ ℓ^r"; claim 3 is one implication in a third class. So the answer is partial, as the constructor says.
6. *Known results.* Section 4.

**Other delicate points that I recomputed.**
- Lemma 2: branch of √(z²−4) on ℝ+i0; U is constant on [−2,2] and equals c_0+F_A on both sides; (4.2) also on the spectrum (the density (4.1) has only inverse square root singularities, or none at closed gaps, so its potential is continuous); a band edge with a closed gap is no problem.
- Lemma 3: the two zeros of Δ_Y∓2 near x_l are real because Δ_Y−w has only real zeros for w ∈ [−2,2] (self-adjointness), so a_l ≤ b_l are well defined also for double zeros. Lower bound for the gap integral when x_l lies in the gap: the set |t−x_l| < g_l/16 has length g_l/8, and the integral of ((t−a_l)(b_l−t))^{1/2} over the rest of the gap is ≥ cg_l². Both sides of the edges: exponent μ_±+2.
- Lemma 6: with (7.1) the entry of V from e^{iθ_in} to e^{−iθ_in} is ½e^{iθ_l}(1+cos(θ_i+θ_l)) if θ_i+θ_l = π, which is 0, and e^{−iθ_l} if i = l. So a wave with the angle θ_l opens only the gap at x_l in first order, not the one at −x_l. Confirmed numerically for N ≤ 5.
- Theorem 5(a): r' = min(μ_l+2, 2(μ_*+2)) > μ_*+2 because μ_* ≥ 2 > −2; the choice s = 1/r is allowed because (r2) holds for every s > 0. The proof excludes every r ∈ (0,∞], not only r ∈ [1,∞).
- Theorem 5(b): A must vanish at all x_l, so μ ≥ 2 (used for (r2)); g_i = 4|ξ_i|+O(|x|²), E_+−2 = 2ξ_0+O(|x|²), E_-+2 = −2ξ_N+O(|x|²): recomputed and checked numerically.
- Theorem 3: Step 1 (1/α^{(k)} = 1/α^{(0)}−k contradicts |1/α^{(k)}| ≥ 1), the identity (1+t_{n+1})² = (1+d_n)²−g_n², (8.4), the telescoping with w_n (constants 1/8, 4, 3), and the rotation by π (α~_n = (−1)^{n+1}α_n, so S−1 becomes −(S+1)).

**Consistency with verified results.** Theorem 1 with A ≡ 1 is Killip–Simon, with A = (4−x²)² Kupin 2004. If all zeros of A are double, Theorem 1 and Theorem 5(b) agree with Theorem 2 of the sheet. For A = x⁴, N = 2, Theorem 4 explains Theorem 3 of the sheet: the wave with phase π/4 has E_± = ±(4+h²/2)^{1/2}, so the edges cost h⁴; the wave with phase 0 has E_± = ±2 and costs only h⁶;
lowering the mean of p to 1−h²/16 puts the edges back to ±2 up to O(h⁴) and destroys (r2), which is part (b) there.

## 3. Numerical tests (own code; double precision; evidence, not proof)

- `test_sumrule.py`: (a) the half-line sum rule (N2), spectral side by quadrature and eigenvalues against the coefficient side, eight weights, random coefficients: 9 digits. (b) Lemma 2, formula (4.3), for the same eight weights and N = 1,…,5 with |p−1| up to 0.35 and |q| up to 0.6: relative difference below 3·10⁻⁷ (quadrature error).
- `test_slow.py`: (c) Lemma 4 on closed loops of length scale M = 20,…,160: (H_A−symmetrized sum)/E tends to a constant for seven weights, while (H_A−ΣF_1(p_n,q_n))/E doubles when M doubles. (c') Sequences n^{−0.15}cos(n^{0.6}), not of bounded variation, differences in ℓ²: H_A minus the symmetrized sum stays bounded up to n = 20000.
- `test_gaps.py`: (d) F_N(Y)/𝒬(Y) stays between positive constants for 300 random anisotropic Y at each of three scales and seven multiplicity patterns (N ≤ 4); Lemma 6 for N ≤ 5; the first-order formulas of Theorem 5(b).
- `test_bvperiod.py`: Lemma 5 and Theorem 4 for N = 2, 3, 4: H_A minus ΣF_N(Y_k) converges.
- `test_waves.py`: (e) A = x⁴(4−x²)²: for the waves l = 0, 2 H_A grows like a power for s < 1/4 and like log n for s = 1/4 and settles for s = 0.3; for the wave l = 1 it settles also for s = 0.21 and 0.25. (f) A = x⁴: phase 0 settles for s ≥ 0.2, phases π/4 and π/2 grow for s ≤ 1/4. All as predicted by Theorem 4 (n ≤ 60000).
- `test_two_exponents.py`: A = (2−x)⁴(2+x)²: exponents 6 for 2(p−1)+q and 4 for 2(p−1)−q, also for slowly oscillating sequences.
- `test_circle.py`: (g) (8.1), the relation of the densities, the formula for Λ_A in Step 0 of Theorem 3 (both sides 4.4899886312), (8.3), (8.4).
- `test_bsz.py`: conclusion of Theorem 3 for α_n = 0.4(−1)^n n^{−s}+0.4n^{−t}: H_A settles in three cases with s > 1/6, t > 1/4 and grows like a power in two cases with t < 1/4 and two cases with s < 1/6 (n ≤ 256000).

## 4. Literature

Searched on 21–22 December 2026: arXiv (about 30 queries in math.SP, math.CA, math-ph, among them "Killip–Simon" 8 hits, "higher order Szegő" 2, "Lukic conjecture" 7, Jacobi + "sum rules", Jacobi + "bounded variation", "gap lengths"; the listing of math.SP for 5–22 December 2026 and all Jacobi-matrix titles since June 2026), the works that cite the source (39), Kupin 2005 (20), Lukic 2016 (16), Breuer–Simon–Zeitouni (20), and eight web searches.
Nothing found that contains Theorem 1, 4 or 5, and nothing that answers the question of the sheet. The preprint arXiv:2601.12332 (circle, all multiplicities) is withdrawn. Relevant papers opened:

- **S. Kupin**, C. R. Math. Acad. Sci. Paris 336 (2003), 611–614, Theorem 1.1, and J. Funct. Anal. 227 (2005), 1–29, Theorem 3 (full text read): if a−1, b ∈ ℓ^{m+1}, ∂a, ∂b ∈ ℓ² and γ_k(a) ∈ ℓ¹ for 3 ≤ k ≤ [m/2+1], then ∫log σ'(4−x²)^{m−1/2} > −∞ and Σ(x_j²−4)^{m+1/2} < ∞. By his Corollary 4 the convergence of Σ_jγ_k(a)_j is enough,
  and for ∂a ∈ ℓ² this series telescopes up to O(Σ|∂a|²). So the sufficiency in Corollary 1 is completely contained in his paper (m = 2k+1). He writes that the inverse implication is left out and (Section 6.2) "we still do not know the necessary and sufficient conditions for (0.5)". The necessity for k ≥ 2 is new.
- **S. Kupin**, Proc. Amer. Math. Soc. 132 (2004), 1377–1383: a−1, b ∈ ℓ⁴, ∂²a, ∂²b ∈ ℓ² is the exact condition for the weight (4−x²)^{5/2}; contains Corollary 1 for k = 1.
- **M. Lukic**, Constr. Approx. 44 (2016), 283–296, Theorem 1.1: if (S−1)α ∈ ℓ², then ∫(1−cos θ)^m log w > −∞ iff α ∈ ℓ^{2m+2}. He expects "that the ideas used here can be extended … also for Jacobi and Schrödinger operators". Theorem 1 does this for Jacobi matrices and all polynomial weights. Compare Z. Du, arXiv:2312.01323, Theorem 5.15 (circle, other weights under an algebraic condition).
- **M. Lukic**, Constr. Approx. 38 (2013), 161–169: on the circle one exponent for zeros of different multiplicities is not enough. Theorems 2 and 5(a) are the counterpart on the line.
- **B. Simon, A. Zlatoš**, Comm. Math. Phys. 242 (2003), 393–423, Section 6: the edges ±2 are governed by 2(a_n−1)±b_n (Szegő condition, coefficients of order 1/n).
- **Y. Kreimer, Y. Last, B. Simon**, J. Approx. Theory 157 (2009), 144–171: density for monotone coefficients. For p_n = 1−½n^{−s}, q = 0 (computation in Lukic 2016, Section 4) −log σ'_ac is of order (2−|x|)^{1/2−1/s}, so ∫(2−|x|)^{μ+1/2}|log σ'_ac| < ∞ iff s(μ+2) > 1. This is an independent confirmation of part (a) of Theorem 2.
- **U. Kaluzhny, M. Shamis**, Constr. Approx. 35 (2012), 89–105, and **Y. Last, M. Lukic**, Comm. Math. Phys. 359 (2018), 101–119: differences modulo a period in ℓ²; they prove absolutely continuous spectrum and local integrability of log σ'_ac away from the gaps; no weighted integral at the critical points.
- **F. Gamboa, J. Nagel, A. Rouault**, J. Funct. Anal. 282 (2022), 109307: the sum rule of the source by large deviations, Theorems 3.1 and 3.3; no periodic matrices, no ℓ^p conditions. **P. Yuditskii**, Adv. Math. 323 (2018); **J. Yan** (2018; arXiv:2607.26419); **D. Piao**, arXiv:2604.23032, 2605.06722; **B. Missaoui**, arXiv:2612.15714: nothing on this question.
- **E. Korotyaev, A. Kutsenko**, arXiv:0710.2833 (gap data of periodic Jacobi matrices, fixed period): no weight, no local periodic matrices.

**Correction to Section 11 of `constructor_A.md`** (not used in any proof, not in the sheet text). It is said that for q = 0, σ(J) = [−2,2], A = (4−x²)^{2k}, Theorem 1 follows from Lukic (2016). This is true only if (S−1)α ∈ ℓ², which does not follow from Dp ∈ ℓ². Example: p² = 1−τ_k² and p = 1 on alternate blocks of length 5/τ_k, τ_k = ½k^{−0.3};
each switch costs O(τ_k⁴) in Σ|Dp|², but α relaxes at the rate τ_k and costs about τ_k³ in Σ|Dα|² (`test_lukic_class.py`). So Theorem 1 covers a larger class even there.

## 5. Required fixes (all minor, all in the proposed sheet text or in remarks)

- **F1** ("Idea"). "For slowly varying coefficients H_A is the sum of the local densities up to O(Σ|Dp|²+|Dq|²)" is false if the local densities are F_1(p_n,q_n) (constructor's own remark after Lemma 4; my test c). Write: "H_A is the sum over n of ½(F_1(p_n,q_n)+F_1(p_{n+1},q_n)) up to …, where F_1(p,q) is the density of the constant matrix".
- **F2** (Theorem 6). The description of the spectrum of J_k holds for large k only. Write "for all large k" and sum over these k.
- **F3** (new "What remains"). The proposed item (iii) mentions only the case of equal multiplicities on the full grid. The exceptional configuration A(2) = A(−2) = A(x_0²−2) = A(2−x_0²) = 0 of Theorem 3 of the sheet for other x_0 is not settled by the new theorems and must stay in the list.
  On the other hand x_0 = ±1 can be added to x_0 = 0: the points 2cos(πl/3) are ±2, ±1, so Theorem 5(a) with N = 3 is the exceptional configuration of x_0 = ±1.
- **F4** (credits in the sheet text; the bibliography entries exist already): Kupin 2003/2005 for the sufficiency and Kupin 2004 for k = 1 in Theorem 5; Lukic 2016 for the analogue of Theorem 5 on the circle; Lukic 2013 for the phenomenon in Theorem 7.
- **F5** (Theorem 7 and Section 10). Say "for some N ≥ 1" and add the example A = (2−x)⁴(2+x)² (N = 1). It shows that "(r2) and dj ∈ ℓ^r" can fail also when A has zeros only at ±2; the phrase "the exponent is the expected one" in Section 10 is right only for μ_+ = μ_-, in general there is one exponent for each edge.
- **F6** (optional, `constructor_A.md`, Section 11): the correction at the end of Section 4 of this report.

## 6. Accepted wording for the sheet

```latex
\medskip\noindent\textbf{Theorem 5} (differences in $\ell^2$). \emph{Let $\mu_\pm$ be the multiplicities of $\pm2$ as zeros of $A$
\textup{(}$0$ if $A(\pm2)\ne0$\textup{)}, and let $J\in\mathcal J$ satisfy $\sum_n(|p_{n+1}-p_n|^2+|q_{n+1}-q_n|^2)<\infty$. Then
\[
\Lambda_A(J)<\infty\iff\sum_n|2(p_n-1)+q_n|^{\mu_++2}<\infty\ \text{ and }\ \sum_n|2(p_n-1)-q_n|^{\mu_-+2}<\infty .
\]
In particular, for $A=(4-x^2)^{2k}$, $k\ge1$, the condition is $dj\in\ell^{2k+2}$.}

\medskip\noindent\textbf{Theorem 6} (bounded variation modulo a period). \emph{Let $N\ge1$, $p_n\to1$, $q_n\to0$ and
$\sum_n(|p_{n+N}-p_n|+|q_{n+N}-q_n|)<\infty$. Let $J_k$ be the two-sided $N$-periodic matrix with the coefficients $p_j,q_j$, $kN<j\le(k+1)N$. For all
large $k$ its spectrum is an interval $[E_-(k),E_+(k)]$ without $N-1$ \textup{(}possibly empty\textup{)} gaps $(a_l(k),b_l(k))$ near
$x_l=2\cos\frac{\pi l}N$, $1\le l\le N-1$. Put $g_l=b_l-a_l$, $d_l=\operatorname{dist}(x_l,[a_l,b_l])$, and let $\mu(x)$ be the multiplicity of $x$ as a zero of
$A$ \textup{(}$0$ if $A(x)\ne0$\textup{)}. Then $\Lambda_A(J)<\infty$ if and only if the sum over all large $k$ of
\[
|E_+(k)-2|^{\mu(2)+2}+|E_-(k)+2|^{\mu(-2)+2}+\sum_{l=1}^{N-1}g_l(k)^2\bigl(g_l(k)+d_l(k)\bigr)^{\mu(x_l)}
\]
is finite.}

\medskip\noindent\textbf{Theorem 7} (no exponent). \emph{Let $A$ vanish at all points $2\cos\frac{\pi l}N$, $0\le l\le N$, for some $N\ge1$. If the
multiplicities of these zeros are not all equal, then for no $r$ is ``\textup{(r2)} and $dj\in\ell^r$'' equivalent to $\Lambda_A(J)<\infty$ for all
$J\in\mathcal J$; examples are $A=(2-x)^4(2+x)^2$ and $A=x^4(4-x^2)^2$. If they are all equal to $\mu$, then for all $J$ as in Theorem~6 \textup{(}with this
$N$\textup{)} \textup{(r2)} holds, and $\Lambda_A(J)<\infty$ if and only if $dj\in\ell^{\mu+2}$.}

\medskip\noindent\textbf{Theorem 8.} \emph{Let $A=x^4$, $q_n=0$ for all $n$ and $\sigma(J)=[-2,2]$. If \textup{(r2)} holds and $dj\in\ell^6$, then
$\Lambda_A(J)<\infty$.}

\emph{Theorems 5--8.} For an $N$-periodic matrix the density of $H_A$ per period is
$N\bigl(\int F_A\,d\omega+\frac1\pi\int_{-2}^2\gamma(x)A(x)\sqrt{4-x^2}\,dx\bigr)$, where $\omega$ is the density of states, $\gamma$ the Lyapunov exponent and
$F_A(x)=|\int_{\pm2}^xA(t)\sqrt{t^2-4}\,dt|$ outside $[-2,2]$, $F_A=0$ on $[-2,2]$. So only the gaps inside $[-2,2]$ and the part of the spectrum outside $[-2,2]$
contribute; near $J_0$ this gives the expression in Theorem~6. For $N=1$ let $F_1(p,q)$ be this density for constant coefficients. If the differences are in
$\ell^2$, then $H_A$ of the truncations is $\frac12\sum_n\bigl(F_1(p_n,q_n)+F_1(p_{n+1},q_n)\bigr)$ up to a bounded term; the terms of first order in the differences
cancel, because $H_A$ is invariant under reflection. Theorem~7 follows by testing Theorem~6 on $dj_j=\frac12j^{-s}\cos\frac{\pi lj}N$. Theorem~8 is a corollary of
\cite[Theorem~9.1]{BSZ} by the Szeg\H{o} map.

\emph{Credits.} For $A=(4-x^2)^{2k}$ the sufficiency in Theorem~5 is contained in Kupin \cite{Ku03}, \cite[Theorem~3, Corollary~4]{Ku05}, who left the converse open;
$k=1$ is \cite{Ku04}. On the circle, for one critical point, the analogue of Theorem~5 is due to Lukic \cite[Theorem~1.1]{Lu16}. That zeros of different multiplicities
need different exponents was found by Lukic \cite{Lu13} on the circle; Theorem~7 is the counterpart on the line.
```

*What remains* (accepted version):

```latex
(i) The correct condition for interior zeros of multiplicity at least $4$ for general $J$. It cannot consist of (r2) and an $\ell^r$ condition; the computation behind
Theorem~3 suggests that in (r2) $dj$ has to be replaced by $dj$ plus a quadratic (and possibly higher) correction. For coefficients of bounded variation modulo a period
the condition is given by Theorem~6. (ii) Zeros of multiplicity at least $4$ at $\pm2$ without the assumption on the differences in Theorem~5. (iii) The exceptional case
$A(2)=A(-2)=A(x_0^2-2)=A(2-x_0^2)=0$ in Theorem~3. For $x_0=0$ and for $x_0=\pm1$ Theorem~7 (with $N=2$ and $N=3$) shows that there is no exponent unless the multiplicities
at $0,\pm2$, respectively at $\pm1,\pm2$, are all equal. Open are the case of equal multiplicities (is ``(r2) and $dj\in\ell^{\mu+2}$'' then the right condition for all $J$?)
and the other values of $x_0$.
```

*Line "Our progress"*: "partial result: the counterpart is '(r2) and dj ∈ ℓ⁴' whenever all zeros of A in [−2,2] are double; for interior zeros of multiplicity at least 4 (apart from one exceptional configuration) no condition '(r2) and dj ∈ ℓ^r' is a characterization; for coefficients with square-summable differences the exact condition is
2(p_n−1)±q_n ∈ ℓ^{μ_±+2}, and for coefficients of bounded variation modulo a period there is an exact condition through the gaps of the local periodic matrices." The words "solved", "complete answer to the question" or "Simon's conjecture for Jacobi matrices" must not be used without these restrictions.

## 7. An extension found in this audit (one check only; not part of the audited claims)

**Proposition E.** Let A ≥ 0 have a zero of multiplicity ≥ 4 in (−2,2), and suppose that for some r ∈ (0,∞] the statement "for all J ∈ 𝒥: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^r" is true. Then μ(2) = μ(−2) = r−2 ≥ 4, every zero of A in (−2,2) has multiplicity ≥ 4, and with every zero x_0 ∈ (−2,2) the points x_0²−2 and 2−x_0² are zeros of A.
In particular all zeros in (−2,2) are of the form 2cos(πρ) with rational ρ.

*Proof.* "Theorem 1–3" are those of the sheet, "new Theorem 1" that of the audited file.
(1) By Theorem 3(b) every zero x_0 ∈ (−2,2) of multiplicity ≥ 4 is exceptional: otherwise there is J' with Λ_A(J') < ∞ for which (r2) fails. So A(2) = A(−2) = A(±(x_0²−2)) = 0.
(2) Let p_n = 1+n^{−s}/8, q_n = n^{−s}/4, s > 0. Then 2(p_n−1)+q_n = n^{−s}/2, 2(p_n−1)−q_n = 0, dj is slowly varying and b(1) = 0, so (r2) holds. By the new Theorem 1 Λ_A(J) < ∞ iff s(μ(2)+2) > 1, while dj ∈ ℓ^r iff sr > 1. Hence r < ∞ and r = μ(2)+2. With −q_n in place of q_n: r = μ(−2)+2.
(3) Let x_0 = 2cos θ be a zero of multiplicity ≥ 4 and dj_j = (j+1)^{−1/4}cos θj, j ≥ 1. (r2) holds. In the proof of Theorem 3(a) (`targets/jacobi-simon-counterpart/constructor_A.md`, Sections 7 and 9; that computation uses only A(x_0) = 0) the truncations satisfy H_A = ½L_4 log n+O(1), ½L_4 = F+½Σ_ωa(ω)|b_ω|², where ω runs over 0, π, ±2θ, ±2θ+π.
There a(ω) ∈ {A(2), A(−2), A(x_0²−2), A(2−x_0²)} = {0}, and F = ½A''(x_0)|ζ_0|⁴ = 0 by Lemma 9.1 there. So H_A = O(1) and Λ_A(J) < ∞. But dj ∉ ℓ⁴. Hence r > 4, and r ≥ 6 because r−2 = μ(2) is even.
(4) Let y = 2cos η ∈ (−2,2) be a double zero. For the wave dj_j = (j+1)^{−1/4}cos ηj the same formula has ½L_4 ≥ F ≥ ½A''(y)|ζ_0|⁴ > 0 (Proposition 7.1 there), so Λ_A(J) = ∞, although (r2) holds and dj ∈ ℓ⁶ ⊂ ℓ^r. Contradiction. So all zeros in (−2,2) have multiplicity ≥ 4 and are exceptional by (1).
(5) The finite set of angles ±θ of the zeros in [−2,2] is therefore mapped into itself by θ ↦ 2θ (mod 2π). So 2^kθ takes finitely many values mod 2π, and θ/π is rational. ∎

Numerical test (`test_exceptional.py`): θ = 1, A = (x−x_0)⁴(4−x²)²(x²−(x_0²−2)²)². The energy per site of the wave h cos θj with constant amplitude is O(h⁶) (e/h⁴ = 1.5·10⁻⁴, 1.9·10⁻⁵, 3·10⁻⁶, 1·10⁻⁶ for h = 0.4, 0.2, 0.1, 0.05), while e/h⁴ tends to a positive constant if one of the last two factors is removed or if x_0 is a double zero. H_A of the truncations of (j+1)^{−1/4}-waves
stays bounded in the first case and grows like log n in the others (n ≤ 256000).

If this proposition gets a second check, item (iii) of "What remains" can be replaced by: "(iii) By Theorems 3 and 7 and … the counterpart can only be true for a weight with an interior zero of multiplicity at least 4 if μ(2) = μ(−2) ≥ 4, all zeros in (−2,2) have multiplicity at least 4 and form a set invariant under x ↦ ±(x²−2) (up to the values ±2); if they are all points 2cos(πl/N), the multiplicities must be equal. Open: these cases."

## 8. What stays open

The condition for interior zeros of multiplicity ≥ 4 for general J (also for waves with angles that are not rational multiples of π, and for differences modulo a period only in ℓ²); zeros of multiplicity ≥ 4 at ±2 without the assumption on the differences; the case of equal multiplicities on a full grid for general J; the converse in Theorem 3 (as far as I know the other half of the case (2,1) on the circle is also open without further assumptions).
