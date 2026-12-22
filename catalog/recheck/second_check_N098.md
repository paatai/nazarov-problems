Curated by Paata Ivanisvili

# Second independent check: N098 (P128-Q2), Landis' conjecture for real potentials in dimensions n ≥ 3

Date: Monday, December 21, 2026 (Pacific time). Written before the first check (`sweep2_C2.md`) was opened; the comparison is in Section 7.

**Conflict of interest.** The curator of this project, P. Ivanisvili, is an author of the paper checked here, and also the author of its machine-checked formalization. I therefore looked for reasons to reject the result, and I do not rely on any statement of the authors about its correctness. The two independent supports are (a) my own line-by-line reading of the 34 pages and (b) my own rebuild of the formal proof from source.

## 1. Verdict

**SOLVED, with a negative answer to both forms on the sheet**, in every dimension n ≥ 3 (source: unrefereed preprint; proof complete, one cosmetic fix; the main theorem is also machine-checked, rebuilt here).

- *Dimensions:* all n ≥ 3, with one construction. n = 2 is excluded by the authors, and rightly so (LMNN).
- *Decay:* |u(x)| ≤ C_n exp(−c_n|x|^{4/3}) for all x, u and V real and C^∞, V bounded, u ≢ 0.
- *Strong form* ("is there C = C(n) with: |u| ≤ exp(−C|x|) for large |x| implies u ≡ 0?"): **no**, for no C.
- *Weak form* ("does |u| ≤ exp(−|x|^{1+ε}) for some ε > 0 imply u ≡ 0?"): **no** for every ε < 1/3. For ε > 1/3 the implication is true (Meshkov). So 4/3 is the exact exponent, as for complex potentials.
- *Qualitative or quantitative?* The qualitative conjecture itself is refuted: the example decays faster than exp(−C|x|) for every C, and superlinearly in the exponent. It is not only a statement about constants or about quantitative lower bounds.

## 2. Source

- R. L. Frank, P. Ivanisvili, *Counterexamples to the Landis conjecture in dimensions three and higher*, arXiv:2608.00802. Only version: v1, 1 Aug 2026, 34 pages. TeX source read in full, including the appendix.
- Preprint. No journal reference found (arXiv, Crossref, web, 21 Dec 2026). Automated assistance disclosed by the authors, who state that they checked and wrote all proofs in the final manuscript.
- Machine-checked formalization of Theorem 1: public repository `paatai/LandisCounterexamples` (created 4 Dec 2026), Lean 4.35.0 with Mathlib, 6 400 lines.

## 3. Match with the question of the sheet

Theorem 1, verbatim: "Let n ≥ 3. There are a nonzero real function u ∈ C^∞(R^n), a real function V ∈ C^∞(R^n) ∩ L^∞(R^n) and positive constants C_n and c_n such that −Δu + Vu = 0 in R^n and |u(x)| ≤ C_n exp(−c_n|x|^{4/3}) for all x ∈ R^n."

| Sheet | Theorem 1 | Match |
|---|---|---|
| n ≥ 3 | every n ≥ 3 | yes |
| Δu + Vu = 0 | −Δu + Vu = 0 | V → −V |
| V real, measurable, \|V\| ≤ 1 | V real, C^∞, bounded by some C_* = C_*(n) | yes after x → x/√C_*; then \|V\| ≤ 1 and c_n is replaced by c_n C_*^{−2/3} |
| u real on R^n | u real, C^∞, u ≢ 0 | yes |
| strong form: \|u\| ≤ exp(−C\|x\|) for large \|x\| | true for the example with every C | refuted for every C |
| weak form: \|u\| ≤ exp(−\|x\|^{1+ε}) | c\|x\|^{4/3} ≥ \|x\|^{1+ε} for large \|x\| if ε < 1/3 | refuted for ε < 1/3 |

If the bounds are wanted for all x and not only for large |x|, multiply u by a small constant. The original question of Kondrat'ev and Landis in the exterior of a ball is refuted by restriction. Problems 5 and 6 of Landis (1982 report of Oleinik and Shubin, quoted in the paper), decay with one κ = C_n‖V‖^{1/2} and decay with every κ, both have the answer "no".

What stays open: nothing of what the sheet asks. (With ε = 1/3 and the constant 1 in front of |x|^{4/3} one meets the sharp constant in Meshkov's theorem; the paper does not treat it and the sheet does not ask for it.)

## 4. The proof in one paragraph

Φ(r) ≈ (3/4) r^{4/3}, E = e^{−Φ}, A(r) = (L⁶ + r²)^{1/6} ≈ r^{1/3}. Cover R^n by balls of radius ~ A(x_j), and put on each ball the wave cos(A_j t_j·(x−x_j)) with a unit vector t_j orthogonal to x_j. With a partition of unity this gives q and f = Eq. Then |∇Φ|² ≈ A² cancels −A_j² from the wave, and ∇Φ·∇q = O(1) because t_j is tangential; so |Δf| ≤ C(1 + L⁶A^{−4}|q|)E. On overlapping balls the directions ±t_j are chosen uniformly separated, which is possible for n ≥ 3; by compactness {|q| < τ} then has small density θ in every ball of radius ρ/A. On this sparse set f is replaced by a function that is harmonic there, with a correction at most (τ/20)(L²/A²)E. A mollification at scale σ/A gives F ∈ C^∞ with ΔF = 0 where |q| < τ/2, and |F| ≥ cτE, |ΔF| ≤ CE elsewhere. Then V = ΔF/F, set to 0 where |q| < τ/2.

## 5. Table of the proof

Numbers are those of the PDF.

| Item | Verdict | What was checked |
|---|---|---|
| Lemma 2 (identities for A, Φ, b) | VALID | A′ = r/(3A⁵), Φ′ = 3A³A′ = r/A², b² − A² = −L⁶/A⁴, b′ = A^{−2} − 2r²/(3A⁸), D²A = δ/(3A⁵) − 5x⊗x/(9A^{11}). |
| Lemma 3 (envelope) | VALID | ΔE/E = \|∇Φ\|² − ΔΦ, \|ΔΦ\| ≤ C_nA^{−2}. A⁴ ≥ r^{4/3} for *all* r, so E ≤ e^{3L⁴/4}e^{−(3/4)\|x\|^{4/3}}; the case distinction in the paper is not needed. |
| Lemma 4, Corollary 5 (comparability) | VALID | continuity argument: a first time with A = A(x)/2 would give A(x)²/2 ≤ 4M/3; \|A(y)² − A(x)²\| ≤ 4M; \|Φ(y) − Φ(x)\| ≤ 2M on balls of radius M/A(x). L_n depends on n only. |
| Lemma 6 (covering) | VALID | greedy choice along Q^n; local finiteness (hence closedness of the union); volume counts (C(t+a)/a)^n and (C[t+(t+a)C]/a)^n. |
| Lemmas 7, 8, 9 (atlas, partition of unity, visible indices) | VALID | a = κ, t = 20κ, C = 2 give 42^n and 124^n − 1; κ₂/4 = 5κ > 3κ, so the sum of the cutoffs is ≥ 1; a ball of radius M/A(x) lies in one B_i² when A(x)² ≥ 2M/(17κ). The bounds do **not** depend on L. |
| Lemma 10 (forbidden caps) | VALID WITH FIXES (cosmetic) | \|t − Pv/\|Pv\|\| ≤ 3δ/2 is a bound for the *chordal* distance; the text says "geodesic radius (3/2)δ". The geodesic radius is at most (π/2)(3/2)δ. Only C_m changes. |
| Lemma 11 (separated tangential directions) | VALID | induction along the enumeration; every earlier neighbour forbids two caps of relative measure ≤ C_{n−2}δ^{n−2}, at most D_n neighbours, dimension of the sphere of directions n − 2 ≥ 1. If 0 is a centre it comes first. δ_n depends on n only. **This is the only place where n ≥ 3 is essential.** |
| Lemma 13 | VALID | Δq + A²q = Σ[(A² − A_j²)χ_jp_j + 2∇χ_j·∇p_j + p_jΔχ_j], each term O(1). |
| Lemma 14 (tangential cancellation) | VALID | t_j·x_j = 0, so A_j\|x·t_j\|/A² = A_j\|(x−x_j)·t_j\|/A² ≤ 4κ₂; \|x\|/A² ≤ A against \|∇χ_j\| ≤ C/A. |
| Proposition 16 (approximate equation) | VALID | Δf/E = (Δq + A²q) − 2(x/A²)·∇q + (b² − A²)q − qΔΦ. The constant in (33) is independent of L; the factor L⁶/A⁴ stands only in front of \|q\|. This is used later. |
| Lemma 17 | VALID | the 2m frequencies ±ξ_ν are distinct by (37) and \|ξ_ν\| ≥ 1/2; restriction to a generic line; Vandermonde. |
| Lemmas 18, 19 (compactness, sublevel sets) | VALID | the parameter set is compact ((37) is a closed condition, vanishing coefficients are allowed); a limit P with \|{P = 0}\| ≥ θ\|B\| would vanish identically. h depends on n, ρ, θ only, not on L. |
| Lemma 20 (freezing) | VALID | \|A_j/A₀ − 1\| ≤ C/L²; \|ξ_i ± ξ_j\| ≥ δ_n − 2C/L² ≥ δ_n/4; the coefficients χ_j(x) sum to 1; error \|χ_j(y) − χ_j(x)\| ≤ Cρ/L², finitely many visible indices. |
| Proposition 21 (sparse set) | VALID | τ = 3h, {\|q\| < 3h} ⊂ {\|P_x\| < 4h}. |
| Lemmas 22, 23, Proposition 24 (Poincaré, Lax–Milgram) | VALID | R = ρ/A is 1/3-Lipschitz; covering with multiplicity 22^n; \|C_k∖U\| ≥ (1−θ)\|C_k\|. No regularity of U is used. |
| Lemma 25 (zero extension is a subsolution) | VALID | test functions φT_ε(z) ∈ W₀^{1,2}(D); ∇z = 0 a.e. on {z = 0}. |
| Lemma 26 (local boundary estimate) | VALID | z − v is subharmonic in B(x,R), harmonic near x, mean value on B(x,R/2), Green function ≤ C\|x−y\|^{2−n} (n ≥ 3). |
| Lemma 27 (pointwise decay estimate) | VALID | M = sup z/Ψ is finite on smooth bounded D; M ≤ C′ + C″θM with C″ depending on n, k only; exhaustion of U by smooth bounded sets, weak limits, uniqueness. The gain ρ²A^{−2} and the independence of L, ρ, θ are correct. |
| Proposition 28 (correction) | VALID | **order of the constants:** θ(n) → ρ(n) → τ, L₀ (n, ρ, θ) → L. No circularity, since C^{(1)}, C^{(2)}, h do not depend on L. −Δ(Z₀ + τL⁶Z₄) = E(1 + τL⁶A^{−4}) dominates \|Δf\| on Ω because \|q\| < τ there. \|w\| ≤ (τ/40)(L²/A² + L⁶/A⁶)E ≤ (τ/20)(L²/A²)E. |
| Lemma 29 | VALID | Weyl's lemma; \|f*\| ≤ (3/4 + 3/80)E in Ω. |
| Lemma 30, Proposition 31 (mollification, two alternatives) | VALID | \|q(y) − q(x)\| ≤ τ/8 on B(x, σ/A(x)); if \|q(x)\| < τ/2 the ball lies in Ω and the mean value property gives F = f*; if \|q(x)\| ≥ τ/2 then sgn(q(x))f* ≥ (3/8 − 1/20)τE ≥ τE/4 on the ball. |
| Lemmas 32–34 (smooth part) | VALID | chain rule for Y = x − ε(x)z; \|∇ε\| ≤ CA^{−4}, \|D²ε\| ≤ CA^{−7}; all error terms are ≤ CE. |
| Lemmas 35, 36 (kernel, repair part) | VALID | second derivatives of the kernel ≤ CA^{n+2} on a ball of volume CA^{−n}, times \|W\| ≤ C E A^{−2}. The factor A^{−2} in (56) is needed exactly here. |
| Proposition 37, proof of Theorem 1 | VALID | \|ΔF\| ≤ C_*\|F\| everywhere; {\|q\| < τ/2} and {F ≠ 0} are open and cover R^n; V = 0 and V = ΔF/F agree on the overlap; F ≢ 0 because {\|q\| < τ} has density ≤ θ < 1. |
| Appendix A (exponent 4/3, threshold n = 3) | heuristic | the scale count ℓ ≳ a and ℓ ≲ r/a² gives a³ ≲ r; consistent with Meshkov. |

**Points where I expected trouble, and what I found.**
1. *Uniformity in L.* L is chosen last, but the centres x_j, the directions t_j and Ω all depend on L. Every constant used before the choice of L (D_n, δ_n, h, C^{(1)}, C^{(2)}) is uniform in L. Correct.
2. *Region \|x\| ≲ L³*, where the error L⁶A^{−4} ~ L² is large. It multiplies q, and \|q\| < τ on Ω; the second solution Z₄ absorbs it. Correct.
3. *Zeros of F outside {|q| < τ/2}.* Excluded by (73).
4. *Non-smooth or unbounded Ω.* Only the density bound (43) is used.
5. *Hidden use of n ≥ 3.* In n = 2 two overlapping waves with frequencies ±t can cancel identically; the sublevel estimate fails. This agrees with LMNN, which excludes such decay for n = 2.

**Machine-checked proof.** I downloaded the source, built it with Lean 4.35.0 and the pinned Mathlib revision on this machine, and printed the axioms: `theorem_1` depends only on `propext`, `Classical.choice`, `Quot.sound`; there is no `sorry` in the proof files. I read the formal statement: for all n ≥ 3 there are u, V on EuclideanSpace ℝ (Fin n) and C, c > 0 with u ≠ 0, u and V of class C^∞, V ∈ L^∞, −Δu + Vu = 0 everywhere and \|u(x)\| ≤ C exp(−c‖x‖^{4/3}) for all x, where Δ is the trace of the second derivative. This is exactly Theorem 1. The formal proof follows the same scheme but replaces Sections 6–9 by elementary versions (local Newton potentials instead of Sobolev spaces). So it confirms the theorem, not each line of the text. The library target of the repository without root file does not build; the target `Solution` does.

**Numerical test** (own code, n = 3, own atlas with κ = 0.1). sup \|Δf\|/E over 4 000 random points near \|x\| = r is 14.5, 10.6, 10.7, 10.3, 10.5 for r = 10², 10⁴, 10⁶, 10⁸, 10^{10}, so bounded. If the directions t_j are not tangential, the same quantity is 19, 3.2·10², 6.5·10³, 1.5·10⁵, 2.9·10⁶, that is, it grows like A² ~ r^{2/3}. Both cancellations are real.

**Attempts to refute.**
- Meshkov's upper bound (exponent 4/3, all dimensions): respected with equality of exponents.
- LMNN in the plane: no conflict, n = 2 is excluded.
- Positive results for real V in dimension n ≥ 3 need an extra hypothesis: a sign or nonnegative first eigenvalue (Rossi; Sirakov–Souplet), radial V (Rossi), or splitting (this sheet). So in the example V is negative somewhere and not radial.
- Filonov–Krymskii: for the cylinder R×T^d the same rate is possible for d ≥ 3 and impossible for d = 1, 2. In R³ the present example has rate 4/3 although R×T² does not allow it. This is no contradiction, since the spectrum of −Δ on T² has arbitrarily large gaps, while R³ has no such discrete structure.
- The remark on the sheet about potentials V₁(x₁)+V₂(x′): consistent, the potentials here do not have this form in any half-space.

## 6. Fixes, provenance, reception

**Fixes.** One, cosmetic. Lemma 10: read "chordal radius (3/2)δ" for "geodesic radius (3/2)δ", or enlarge C_m. Nothing else.

**Provenance and relation to other work.**

| Work | Relation |
|---|---|
| Meshkov (1991/92) | complex example in the plane and the optimal exponent 4/3. |
| Filonov–Krymskii, *On the Landis conjecture in a cylinder*, Russ. J. Math. Phys. 31 (2024) 645–665, arXiv:2311.14491 | **Direct model.** First real example with rate 4/3, on R×T^d, d ≥ 3. The passage f → f* → F (sparse small-value set, harmonic replacement, mollification) is theirs, and the authors say so. Extended periodically it gives real solutions in R^{d+1}, d+1 ≥ 4, which decay in one direction only. New in Frank–Ivanisvili: decay in all directions, tangential waves on a slowly varying cover, separation of directions, and n = 3. |
| Logunov–Malinnikova–Nadirashvili–Nazarov, Invent. Math. 241 (2025) | n = 2: weak form true. |
| Kukavica–Xu, arXiv:2611.33801 (Nov 2026) | n = 2: exponential form false, rate exp(−c\|x\|√(log\|x\|)), by a different method; it quotes this paper for n ≥ 3. See `second_check_N097.md`. The two papers together settle all n ≥ 2. |
| Feng–Gan–Jiang–Lin, arXiv:2610.01615 (Oct 2026) | uses the localized tangential oscillations of this paper and the replacement method of Filonov–Krymskii to get order of vanishing k with ‖V‖ ≤ Ck^{3/2}, n ≥ 3. |
| Krymskii–Logunov–Pagano, arXiv:2501.15354 (Jan 2025); Davey–Jeznach, arXiv:2607.07639 (8 Jul 2026) | variable leading coefficients, double exponential decay and thresholds for \|∇A\|. Davey–Jeznach still say in July 2026: "Landis' conjecture currently remains open for n ≥ 3." |
| Davey, arXiv:2512.09839 (Dec 2025) | plane, decaying potentials; no overlap. |
| Kow–Lin, Ortega-Cerdà | nothing on this question found (Kow–Lin 2019 is on the stationary Navier–Stokes system). |

**Reception.** No withdrawal, objection or erratum found. Quoted as established by Ueberschär (arXiv:2608.07276), Pan–Zhang (2608.22698), Sirakov–Souplet (2609.15821), Davey (2609.21048: "As their examples work for all n ≥ 3, the real-valued version of Landis' conjecture is now completely understood"), Feng–Gan–Jiang–Lin (2610.01615, who also build on the method), Kukavica–Xu (2611.33801), Arya–Banerjee (2612.13299), Arya–Banerjee–Garofalo (2612.19750). I found no published independent verification besides the formal proof, which comes from one of the authors.

## 7. Comparison with the first check

Read after Sections 1–6 were written: `sweep2_C2.md`, block N098.

- *Verdict:* identical (SOLVED (preprint), negative answer; strong form false for every C, weak form false exactly for ε < 1/3 apart from the borderline constant). Every lemma was read there too; no difference in any step. The first check also names the conflict of interest.
- *Difference in a citation:* the first check quotes the cylinder theorem of Filonov and Krymskii as Theorem 0.4. In arXiv:2311.14491v2 it is Theorem 0.1; Theorem 0.4 there is a theorem of Elton.
- *Added there:* one more citing paper, S. Campagne, arXiv:2611.21874; I opened it ("the conjecture proved to be false in dimension ≥ 3. In recent work of Frank and Ivanisvili (2026), a counterexemple …").
- *Added here:* the cosmetic fix in Lemma 10, the rebuild of the formal proof, the numerical test with its control, the relation to Davey–Jeznach.

## 8. Proposed text for the sheet

Literature status: **SOLVED (negative answer)**, unrefereed source, checked twice by this project and machine-checked.

> \item \emph{Negative answer.} Frank and Ivanisvili \cite[Theorem~1]{FI26} construct for every $n\ge3$ real $u,V\in C^\infty(\R^n)$, $u\not\equiv0$, $V$ bounded, with $-\Delta u+Vu=0$ and $|u(x)|\le C_n\exp(-c_n|x|^{4/3})$. After scaling to $|V|\le1$ this refutes the strong form for every $C$ and the weak form for every $\varepsilon<1/3$; for $\varepsilon>1/3$ the weak form is Meshkov's theorem \cite{Mes92}, so $4/3$ is the exact exponent. The scheme (sparse small-value set, harmonic replacement, mollification) comes from the cylinder example of Filonov and Krymskii \cite{FK23}. The source is an unrefereed preprint, and the curator of this project is one of its authors (automated assistance disclosed); the proof was checked completely in two independent readings, and Theorem~1 has a machine-checked proof \cite{FILean}, rebuilt for this check.
> \item For $n=2$ see problem N097.

Bibliography entry to add: \bibitem{FILean} P.~Ivanisvili, \emph{LandisCounterexamples}, Lean~4/Mathlib formalization of Theorem~1 of \cite{FI26}, public code repository (December 2026). In \cite{FK23} add: Russ.\ J.\ Math.\ Phys.\ \textbf{31} (2024), 645--665.

Further changes on the sheet: the bullet "Most recent confirmation of openness" should go; in "Our progress" replace "if that claim is correct, the potentials constructed there do not have this form" by "the potentials constructed there do not have this form"; "What remains" should say that the conjecture is false for general real potentials.

## 9. Open doubts

None about the theorem. The only reservation is formal: refereeing is pending, and the curator is an author, so the status should name this openly.
