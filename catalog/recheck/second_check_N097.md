Curated by Paata Ivanisvili

# Second independent check: N097 (P128-Q1), Landis' conjecture in the plane, real potentials, exponential form

Date: Monday, December 21, 2026 (Pacific time). Written before the first check (`sweep2_C2.md`) was opened; the comparison is in Section 7.

## 1. Verdict

**SOLVED, with a negative answer** (source: unrefereed preprint; complete proof checked here line by line, no gap, no fix needed beyond two misprints).

Kukavica and Xu construct one real pair (u, V), both C^∞ on R², |V| ≤ 1, u ≢ 0, with |u(x)| ≤ exp(−c|x|√(log|x|)) for large |x|, for some c > 0. So |u(x)| ≤ exp(−C|x|) for large |x| holds for **every** C, and the conjecture on the sheet (exponential form, "there is an absolute constant C") is false. The factor √(log|x|) in Theorem 1.1 of Logunov–Malinnikova–Nadirashvili–Nazarov (LMNN) cannot be removed. The weak form in the plane (decay exp(−|x|^{1+ε})) is not touched; it is true by LMNN.

## 2. Source

- I. Kukavica, Q. Xu, *The sharp logarithmic loss in vanishing order for real planar Schrödinger equations*, arXiv:2611.33801. Only version: v1, 25 Nov 2026. TeX source read in full (Theorems 1, 2, 4, Corollary 3, Lemma 5 in the numbering of the paper).
- Preprint. No journal reference, no DOI other than the arXiv one, no refereeing found. Automated assistance disclosed by the authors, who "take full responsibility for the content".
- The numbering in the PDF: Theorem 1 (planar construction, order of vanishing), Theorem 2 (closed surfaces), Corollary 3 (sharp order), **Theorem 4 (decay at infinity)**, Lemma 5 (one-pole regularization).

## 3. Match with the question of the sheet

Theorem 4, verbatim: "There exist real u, V ∈ C^∞(R²) satisfying Δu = Vu on R², with u(0) = ‖u‖_∞ = 1 and ‖V‖_∞ ≤ 1, such that for some c > 0 and r₀ > 2, sup_{|x|=r} |u(x)| ≤ exp(−c r √(log r)), r ≥ r₀. In particular, e^{A|x|}|u(x)| → 0 as |x| → ∞ for every A > 0."

| Sheet | Theorem 4 | Match |
|---|---|---|
| Δu + Vu = 0 | Δu = Vu | same after V → −V; the class {V real, \|V\| ≤ 1} is symmetric |
| V: R² → R measurable, \|V\| ≤ 1 | V real, C^∞(R²), ‖V‖_∞ ≤ 1 | yes (smaller class, so the counterexample is stronger) |
| u real solution on all of R² | u real, C^∞(R²), u(0) = 1 | yes, u ≢ 0 |
| \|u(x)\| ≤ exp(−C\|x\|) for all large \|x\| | \|u(x)\| ≤ exp(−c\|x\|√(log\|x\|)), \|x\| ≥ r₀ | yes, for every C, as soon as c√(log\|x\|) ≥ C |
| "there is an absolute constant C such that … u ≡ 0" | one example works for all C | the statement is false for every C |

Remarks on the quantifiers.

1. If the decay is required for *all* x (as in the verbatim quotation), multiply u by a small constant; the equation is linear.
2. The question of Kondrat'ev and Landis as quoted in the survey of Fernández-Bertolin, Roncal, Stan (exterior domain {|x| > ρ}, |V| ≤ k², |u| ≤ C exp(−(k+ε)|x|)) is refuted by restriction and scaling.
3. The version "u decays faster than exp(−C|x|) for every C implies u ≡ 0" is refuted as well. What survives in the plane is exactly LMNN: decay exp(−C|x|√(log|x|)) with a *large* absolute C forces u ≡ 0. The best C is not known, but the sheet does not ask for it.

## 4. The construction, checked point by point

**Real-valuedness.** u is one of: Re P (P meromorphic), (k/√log k) q(|ξ|) Re(c ξ̄) with q real, or e^g Re F with g real. V is given by the real formulas (3.6) in the core and (3.17) in the correction annulus, and is 0 elsewhere. Correct.

**Boundedness.** On a pole disk of the j-th circle the potential in the variable w = z/r_j is at most C_A k²/log k with k = j², and r_j = j²/√(log j). So |V| ≤ C_A j⁴ / (r_j² · 2 log j) = C_A/2, uniformly in j. Then |V| ≤ 1 after the dilation by λ = max{1, ‖V‖^{1/2}}. Correct.

**Smoothness.** Neighbouring formulas agree on open sets (r between √log k/(2k) and √log k/k; both sides of r = 4√log k/k; both sides of r = d/2; a collar of ∂B_d). At zeros of Re F the potential is given by a formula without division by Re F, and |∇ Re F| ≥ |β||F|/4 > 0 there. At the pole ξ = 0 the profile q is constant, u is harmonic and V = 0. The pole disks are pairwise disjoint and locally finite. Correct. (No bounds for derivatives of V are claimed.)

**Decay with the constant.** The proof gives sup_{A_j}|u| ≲ exp(−c₀ j²/2), c₀ = (log 2)/64, on annuli A_j around |z| = r_j, and |z|√(log|z|) ≤ 3j² on A_j. Hence |u(z)| ≤ exp(−c|z|√(log|z|)) with an unspecified small c > 0, which is divided by 2λ in the normalization. In reality log|P| = −(1/2 + o(1)) j² on A_j away from the poles, that is −(0.354 + o(1))|z|√(log|z|) (numerics in Section 5; 0.354 = 1/(2√2)). The constant after normalization is of size 1/√(C_A) and not computed in the paper. There is no conflict with LMNN, where C is large.

## 5. Table of the proof

"Used for N097" marks the parts on which Theorem 4 depends.

| Item | Used | Verdict | What was checked |
|---|---|---|---|
| §2, factor with i = j, (2.9)–(2.11) | yes | VALID | zⁿ − aⁿ = n(z−a)a^{n−1}I(z); 4nd/\|a\| = n/(4(N+1+j)) ≤ 1/4 for n ≤ N+2; \|I−1\| ≤ e^{1/4}−1 < 1/2; \|I′\| ≲ n; so the regularized logarithmic derivative n/z − I′/I is O(n). |
| §2, rest (separation of poles, bounds at 0, on \|z\| ≥ 3/4, factors i ≠ j, bounds for b, h) | no | VALID | n_j ∈ {m, m+1}, Σn_j = k, N ≤ n_j ≤ N+2 (also in the case k = N²+2N, r = 0); min distance 1/(4(N+1)); \|R\| ≤ (2^N/N!)(4\|z\|)^k; t_j bounds with exponent \|i−j\|/4 need N ≥ 2; kd = O(√k). |
| Lemma 5, core | yes | VALID | Δ_w(q(\|w\|)w̄) = (q″+3q′/\|w\|)w̄; t³q′ = −2η(8t−1); V = −16\|ξ′\|²η′(8\|ξ\|−1)/(\|ξ\|³q); \|b_*\| ≤ k/(2√log k) gives \|z(b_*+h′)\| ≤ 2/3 and \|ξ′\|√log k/k ∈ [e^{−2/3}/3, 5e^{2/3}/3]; \|ξ\|³q ≥ 1/32 on supp V; e^{−2/3}/2 = 0.2567 > 1/4, so the core matches (Re F, 0) before r = √log k/k. Lower bound for ‖V‖: mean value theorem for η, constant 64e^{−4/3}/9. |
| Lemma 5, inner annulus | yes | VALID | F is holomorphic for 0 < r ≤ 4√log k/k; 4√log k/k < d/2 for large k. |
| Lemma 5, correction annulus: \|∇Re F\| ≥ \|β\|\|F\|/4 | yes | VALID | \|∇Re F\| = \|∂F + conj(∂̄F)\|; the errors r^{−1} ≤ \|β\|/2, \|h′\| ≤ 2A/d and r\|β′\| ≲ k/log k are compared with \|β\| ≥ k/(2√log k): relative size O(√log k/(kd)) + O(1/√log k). This is where k ≥ k₀(A) is needed (k₀ is of the order exp(CA²), harmless). |
| Lemma 5, identity Δu = Vu with u = e^g Re F, g = −Re F·ΔRe F/(2\|∇Re F\|²) | yes | VALID | 2∇g·∇U = −ΔU − U∇U·∇G with G = ΔU/\|∇U\|², so e^{−g}Δu = U(Δg + \|∇g\|² − ∇U·∇G); holds also at U = 0. |
| Lemma 5, derivative bounds and \|V\| ≲ k²/log k | yes | VALID | \|D^jβ\| ≲ (k/log k)r^{−j}; \|D^jF\| ≲ \|F\|\|β\|^j (j ≤ 3); ΔRe F = 4Re ∂(F z∂̄β), so \|D^jΔRe F\| ≲ (k/log k)\|F\|\|β\|^{j+1} (needs four derivatives of the cutoff); \|D^jG\| ≲ k\|β\|^{j−1}/(\|F\|log k); \|D^jg\| ≲ (k/log k)\|β\|^{j−1}. The three terms of V are ≲ k\|β\|/log k, (k/log k)², k\|β\|/log k, and \|β\| ≤ Ak. |
| Lemma 5, outer annulus | yes | VALID | F = R for r ≥ d/2, so g = V = 0; supp V ⊂ closed B_{d/2}. |
| Theorem 1 | no | VALID | \|R\| ≤ R(1/2) for \|z\| ≥ 1/2, R(1/2) > 1; ũ ≥ 3/4 in the transition annulus; order k from the expansion at 0. |
| Theorem 2, Corollary 3 | no | VALID | conformal factor; 4Kr ≤ √r for r ≤ (4K)^{−2}; choice 4C_gε² ≤ 1; the upper bound is LMNN, Corollary 2.5 (opened, hypotheses agree). |
| Theorem 4 (§6), (i) product P | yes | VALID | derivative of log(τ²/√log τ) is (2 − 1/(2 log τ))/τ ∈ [1/τ, 2/τ] for τ ≥ 2 (1/(2 log 2) = 0.72); locally uniform convergence; simple poles at r_jα, α^j = 1; P(0) = 1. |
| Theorem 4 (ii) pole disks | yes | VALID | \|t_i\| ≥ e^{m_i/4} (i < j) and ≤ e^{−m_i/4} (i > j) on A_j, m_i = min{i, \|i−j\|}, at most three i per value; disks of radius 8d_j in w lie inside A_j and are disjoint (1/(8j) < 1/(3j); 16d_j < 4/j); p′(w) = −σ_j/w + O(j), σ_j = Σ_{J≤i<j} i ≤ j²/2; \|b\| ≲ j², ‖h‖ ≲ jd_j ≲ 1. **No circularity:** A is absolute and does not depend on J, so J can be fixed afterwards by J² ≥ k₀(A). |
| Theorem 4 (iii) gluing | yes | VALID | Δ_z = r_j^{−2}Δ_w; bound C_A/2 as in Section 4. |
| Theorem 4 (iv) decay | yes | VALID | inner factors with j/4 ≤ i ≤ j/2 give 2^{−(j/8)(j/8)}; outside the disks \|1−w^j\| ≥ d_j^j = e^{−O(j log j)}; inside, \|v\| ≲ (k\|c_α\|/√log k)e^{\|b\|d_j} with \|b\|d_j ≤ Aj; \|z\|√(log\|z\|) ≤ √2(j+1)² ≤ 3j². |
| Theorem 4 (v) normalization | yes | VALID | maximum at p because u(0) = 1 and u → 0; dilation by λ. |

**Cited theorems opened.** LMNN (arXiv:2007.07034 v1), Theorems 1.1, 1.2, 2.2, Corollaries 2.3 and 2.5: the hypotheses are as quoted. Theorem 4 itself uses no cited theorem, only Cauchy estimates; it is self-contained.

**Numerical tests** (own code, high precision).
- Lemma 5 with random b, |b| ≤ k, random h, and k = 10⁸, 10¹², 10²⁰, 10⁴⁰, 10⁸⁰, 10¹⁶⁰, 10³²⁰, 700 random points of the correction annulus each, with exact jets of order 4. sup|V|·log k/k² = 1.3·10⁴, 74, 22, 14.3, 12.2, 11.2, 11.3, so it is bounded. min |∇Re F|/(|F||β|) ≥ 0.50 (the proof claims 0.25). The identity Δu = Vu held to 10^{−18} relative error. At 600 points placed exactly on zeros of Re F, where ΔRe F is not zero (up to 56 in units of |F||b_*|²), Δu vanished to 58 digits and V stayed within the same bound.
- Product P with J = 3: −max log|P|/j² over 80 000 points of A_j outside the pole disks is 0.317 (j = 12), 0.425 (32), 0.461 (96), 0.477 (500), far above the proved (log 2)/128 = 0.0054. |b|/j² → 1/2, |b + σ_j|/j ≤ 0.50, sup|h| ≤ 5·10^{−4} for j ≤ 192.

**Attempts to refute.**
- LMNN Theorem 1.1: consistent, since c is small.
- Kenig–Silvestre–Wang (V ≥ 0 in Δu = Vu): consistent, because V < 0 in every core.
- Filonov–Krymskii (in R×T¹ and R×T² no decay faster than e^{−c|t|}): consistent, because the example is not periodic in any direction.
- The project's own remark on the sheet (potentials V₁(x₁)+V₂(x₂)): consistent; the potential here does not split.
- Scaling: the local frequency of P at |z| = r is σ_j/r_j ~ √(log r), and a pole can be removed at cost (frequency)²/log(frequency·distance) in the variable w. This gives a bounded potential exactly for r_j² ~ j⁴/log j. The mechanism explains the square root of the logarithm.

## 6. Fixes, provenance, reception

**Fixes.** None needed. Misprints: in §2 "R_i(z) = z^{n_i}/z^{n_i} − ρ_i^{n_i}" lacks brackets; in §6 (i) "(2 − 1/2 log τ)/τ" means (2 − 1/(2 log τ))/τ.

**Priority remark.** An example with the same rate was communicated privately earlier. The survey of Fernández-Bertolin, Roncal and Stan (arXiv:2412.00788, v2 of 5 Aug 2026, printed in RIMS Kôkyûroku Bessatsu B99) says in the acknowledgments: "After the writing of this manuscript, Fedor Nazarov sent us a draft [LN24] where the optimality of [LMNN20] is shown, thus disproving (strong) Landis' conjecture in the plane", and again in Remark 5.1; [LN24] is "A. Logunov and F. Nazarov, Personal communication, 2024". Version 1 (Dec 2024) does not contain it. No text of that draft is public as far as I found. Kukavica and Xu cite the survey but do not mention the draft. The sheet already records this; it should stay.

**Reception.** No withdrawal, objection or erratum found (arXiv listing, web and citation searches of 21 Dec 2026). No later citation yet; the preprint is 26 days old.

**Relation to other work.**

| Work | Setting | Relation |
|---|---|---|
| Frank–Ivanisvili, arXiv:2608.00802 (Aug 2026) | R^n, n ≥ 3, −Δ+V, V real | Complementary: rate exp(−c\|x\|^{4/3}). They state that their construction does not work for n = 2. Cited by Kukavica–Xu for n ≥ 3; the methods are different (plane waves with separated tangential directions there, a meromorphic function with regularized poles here). Together the two papers settle the real case in all dimensions n ≥ 2. |
| Feng–Gan–Jiang–Lin, arXiv:2610.01615 (Oct 2026) | n ≥ 3, order of vanishing | local analogue of Frank–Ivanisvili: ‖V‖ ≲ k^{3/2}. Theorem 1 of Kukavica–Xu is the case n = 2: ‖V‖ ~ k²/log k. |
| Filonov–Krymskii, Russ. J. Math. Phys. 31 (2024), arXiv:2311.14491 | cylinder R×T^d, V real | fastest decay e^{−c\|t\|} for d = 1, 2 and e^{−c\|t\|^{4/3}} for d ≥ 3; model for Frank–Ivanisvili, not used here. |
| Krymskii–Logunov–Pagano, arXiv:2501.15354 (Jan 2025) | −div(A∇u) = λu in T²×R, A real, elliptic, uniformly C¹ | double exponential decay. Variable leading coefficients, so it says nothing about −Δ+V. |
| Davey, arXiv:2512.09839 (Dec 2025) | plane, V real, \|V\| ≲ ⟨z⟩^{−N}, 0 < N < 2 | lower bound exp(−R^{1−N/2+ε}); positive result by the LMNN method, no conflict (loss R^ε). |
| Davey–Jeznach, arXiv:2607.07639 (Jul 2026) | T^d×R^m, variable coefficients with \|∇A\| ≲ \|x\|^{−τ} | sharp examples adapted from Krymskii–Logunov–Pagano; not about the plane. |
| Le Balc'h–Souza, Anal. PDE 19 (2026) | plane, real, bounded drift | upper estimates of LMNN type; the examples here show that the logarithm in them is needed. |
| Kow–Lin | – | The only joint paper I found (J. Differential Equations 266 (2019)) treats the stationary Navier–Stokes system in exterior domains; nothing of 2025–2026 on this question. |
| Ortega-Cerdà | – | no paper on this question found (arXiv list up to 14 Dec 2026). |

## 7. Comparison with the first check

Read after Sections 1–6 were written: `sweep2_C2.md`, block N097.

- *Verdict:* identical (SOLVED (preprint), negative answer). The first reader went through §§2–4 and §6 line by line and §5 quickly; I read everything. No difference in any step.
- *Numerics:* consistent. The first check has max|V|·log k/k² = 75, 23, 16 for k = 10¹², 10¹⁶, 10²⁴ with h = 0; here 74, 22, 14.3 for k = 10¹², 10²⁰, 10⁴⁰ with random h. Its bound |∇Re F|/(|F||β|) ≥ 0.65 is for h = 0; with random h the minimum is 0.50.
- *Added here:* the test on the zeros of Re F, the lower bound in Lemma 5, the numerical decay of the product, the exterior-domain and "for every C" versions of the question, the table of related work.
- *Added there:* nothing that changes this report.

## 8. Text for the sheet

Entered in `problems/N097-*/problem.tex` on 2026-12-21, 22:17 PT, in a longer form (with an outline of the construction). The short version proposed first:

Literature status: **SOLVED (negative answer)**, unrefereed source, checked twice by this project.

> \item \emph{Negative answer.} Kukavica and Xu \cite[Theorem~4]{KX26} construct real $u,V\in C^\infty(\R^2)$ with $\Delta u=Vu$, $|V|\le1$, $u(0)=\|u\|_\infty=1$ and $\sup_{|x|=r}|u(x)|\le\exp(-cr\sqrt{\log r})$ for $r\ge r_0$, with some $c>0$. So $|u(x)|\le e^{-C|x|}$ for large $|x|$ holds for every $C$, and the conjecture is false. The factor $\sqrt{\log|x|}$ in Theorem~1.1 of \cite{LMNN25} cannot be removed; the weak form remains true in the plane by that theorem. The source is an unrefereed preprint (automated assistance disclosed by the authors); its proof was checked completely by this project in two independent readings.
> \item \emph{Earlier private example.} According to \cite[Acknowledgments and Remark~5.1]{FSR26}, A.~Logunov and F.~Nazarov had an example with the same rate in 2024 (unpublished). For $n\ge3$ see problem N098.

Bibliography: keep `KX26` and `FSR26`; in `KX26` write "arXiv:2611.33801v1 (25 Nov 2026), unrefereed preprint".

Further changes, also entered: the bullets "Why not counted as solved" and "Most recent confirmation of openness" are gone; in Section "Our progress" the sheet no longer says "if that claim is correct, the potential constructed there does not have …" but "the potential constructed there does not have …", and "What remains" is updated.

## 9. Open doubts

None about the theorem. Not checked, because no text is available: the private example of Logunov and Nazarov.
