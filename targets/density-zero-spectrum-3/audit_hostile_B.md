Curated by Paata Ivanisvili

# Hostile audit B — target `density-zero-spectrum-3` (problem N161), second proof and Theorem 1′

22 December 2026, 05:49–06:03 PT. Audited: `blind_reconstruction_A.md`, md5 a9a6df81a8eb49b9e12fdcd86b668825 (the same at the end), treated as a constructor's text. The verdict on `constructor_A.md` was saved before I opened it (`audit_hostile_A.md`, md5 dbff49b7fb04176da965d45393de49c7). `blind_reconstruction_B.md`, `constructor_A2.md` and `NOTE_indicators.md` were not opened before this report was saved. Own programs: `code_audit_B/` (evidence, not proof).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| 2.1–2.3 (expansion into pieces, tails, kernel) | **VALID** |
| **Lemma 3.1** (one step, uniform in η ∈ (0,1] and in λ ≥ 1) | **VALID** |
| Section 4 (tree, order, frequencies), (5.1), Sections 5 and 6 = **Theorem 1** with real values and gap (−π,π) | **VALID** |
| **Theorem 1′** (for every ω(R) → ∞: \|spec F ∩ (x−R,x+R)\| ≤ ω(R) for all x and all R ≥ R₀) | **VALID** |
| "Best possible" (Benedicks; proof in Section 7) | **VALID** |
| Novelty of Theorems 1 and 1′ | new as far as I can tell; the single step and the idea of separate frequencies are known (Section 4) |

**Overall: VALID. No gap, and no correction of the proof is needed.** The credits must be extended (Section 5). The proof is complete, elementary and shorter than the first one. I recommend it as the main proof.

## 2. The points of the order

1. **Lemma 3.1, powers of T.** Recomputed. T = T₀η^{−1/4}, ε = η/(8T): 1/η ≤ T⁴, M = ⌈T⌉ ≤ 2T, L = ⌈2π/ε⌉ ≤ 52T/η ≤ 52T⁵, ML ≤ 104T⁶. ‖V‖_∞ ≤ 2πL√M ≤ CT₀^{3/2}η^{−11/8}. Fourier coefficients with six derivatives: (ML)⁷ ≤ CT⁴², once with the factor T^{−43} (tails of ψ), once with 4^{−M} (values of V away from 0). The six derivatives pay for w(q)^{−2} ~ |j|⁴|m|⁴|n|⁴ and leave summable factors (1+|·|)^{−2}. The bounds do not contain T₀, so C₁ does not depend on T₀, and T₀ = max(3,2C₁) is legitimate. d ≤ 6 ≤ 2M holds since T₀ ≥ 3.
2. **Independence of λ.** V_η, G, H, u_T depend on η only. λ enters only through the frequencies m+nλ and through b. Correct for every real λ ≥ 1.
3. **Number of intervals.** |2πk/λ| < 2T+2ε/λ ≤ 3T gives at most 3Tλ/π+1 ≤ 2Tλ values of k, since (2−3/π)Tλ ≥ 1. Each interval has length 4ε/λ, in total 8Tε = η. In 200000 random cases with λ ≥ 1 the true value is ≤ 0.49η.
4. **(4.3) and the order of the choices.** With the given λ_p every new point is farther from 0 than all older ones by at least 2π+i, and two points of X_i differ by at least λ_p. All sizes (η_p, α_p, K_p) and the enumeration of the tree are fixed before the first frequency. The choice of λ_{p_i} uses only μ_{p_i} and the sets X_0,…,X_{i−1}, and μ_{p_i} is defined when the parent is treated. No circle.
5. **(5.1).** p_N ∈ A_{N−1}, since the parent of p_N stands before it. A_N = (A_{N−1}∖{p_N}) ∪ {p_Nq} is disjoint, since every p ≠ ∅ has one parent and stands after it. The estimate ‖F−F_N‖ ≤ Σ_{i>N}(‖B_{p_i}‖+‖g_{p_i}‖) is correct because A_N ⊂ {p_i : i > N}. The pieces g_p with dense frequencies μ_p cancel; only the points of X remain in the spectrum. This is the main point of the proof, and it is correct.
6. **Spectrum.** F_N is a finite sum, F̂_N = 0 off Q, F̂_N → F̂ uniformly, Q is a locally finite union of intervals of length 2π. So spec F ⊂ Q.
7. **All windows.** The number of points of X in an interval of length 2R+2π is estimated without reference to its position, first R fixed, then the supremum over x. Correct for Theorem 1 and for Theorem 1′.
8. **F ≢ 0.** F̂(2π) = κ₁(0) = 1, since all other points of X have distance > 2π from 2π.
9. **Section 7.** The numbers n_i are known before the frequencies, so ρ_i can be chosen with ω ≥ 4π(n_i+1) on [ρ_i/2,∞). For ρ_i ≤ 2R < ρ_{i+1} a window contains at most one point of ⋃_{l>i}X_l. So |Q∩W| ≤ 2π(n_i+1) ≤ ω(R)/2, and ω(R) for Q∪(−Q). Correct. *Benedicks:* the periodization, its Fourier coefficients F̂(θ+k)/2π and the zero set of positive measure are correct.

## 3. Line-by-line check

| Item | Result |
|---|---|
| (2.0), (2.1), (2.2) | correct; the Fourier series on (−π,π) is multiplied by κ₁, so the identity holds on ℝ |
| 2.2 | correct |
| (2.3) | correct, with room (factor ≤ 0.17 in tests) |
| (2.4) | correct: in every product of 2M factors at least 2M−d are not differentiated |
| (3.0) | π²/3−1 = 2.290, cube 12.0 < 12.5 |
| (3.2) | correct; also checked numerically for λ = 1, 1.37, 53.2, 4001.7 (error ≤ 2·10^{−6} against sup V = 390, truncated sums) |
| (4.1), (4.2), (4.4) | correct |
| Section 6 | correct |
| Section 8 | remarks 1, 2, 5 correct; 3 is a comment; not needed |

## 4. Literature on the method and novelty

I looked for the result itself and for its ingredients: Men'shov's correction theorem, sparse spectra, L^p with p < 1, gap theorems (arXiv, Crossref, web; 22 December 2026, about 20 further queries). Texts opened:
- **A. M. Olevskii**, *Modifications of functions and Fourier series*, Russian Math. Surveys 40 (1985), no. 3, 181–224, Section 1: Men'shov's method multiplies pieces of the function by a function of mean zero at a high frequency, each piece with its own frequency ("personal interval of the spectrum"). The corrected function can have its spectrum in ⋃_l⋃_{k≤l}{n : kN_l−l < |n| < kN_l+l} (formula (1.8)); by Arutyunyan (Mat. Zametki 35 (1984), 31–41) in every symmetric set that contains arbitrarily long intervals.
- **P. Ivanisvili, S. V. Kislyakov**, Zap. Nauchn. Sem. POMI 376 (2010), 25–47 = J. Math. Sci. 172 (2011), 195–206, Sections 0 and 1.1; for ℝⁿ: Kislyakov, J. Math. Sci. 243 (2019), 900–906 (abstract). The sets for the spectrum contain translates of every finite (compact) set.
- **G. Kozma, A. Olevskii**, *Menshov representation spectra*, J. Anal. Math. 84 (2001), 361–393 (arXiv:math/0510616), Theorem 1: for ε(n) → 0 there is Λ with λ(n+1)/λ(n) > 1+ε(n) such that every measurable function on the circle is the sum of an *almost everywhere convergent* series with frequencies in Λ. No statement on L² functions that vanish on a set of positive measure.
- **A. B. Aleksandrov**, *Spectral subspaces of L^p for p < 1*, St. Petersburg Math. J. 19 (2008), 327–374, Theorem 5.12: if every point outside Ω has a neighbourhood U with U+ka ⊂ Ω for all integers k ≠ 0, where a ≠ 0 may depend on the point, then functions with spectrum in Ω are dense in L^p(ℝⁿ), p < 1. This is the closest precedent for "one frequency for each piece of bounded bandwidth". It is an approximation theorem in L^p, p < 1; it gives no function in L² that vanishes exactly off a set of finite measure.
- A. Olevskii, A. Ulanovskii, arXiv:1912.10665, Section 6 (functions on the circle that vanish on a set of positive measure, with sparse spectrum): uses Arutyunyan's theorem, so the set contains long intervals.
- In the opposite direction: Zygmund's theorem for lacunary spectra, K. E. Hare, Colloq. Math. 67 (1994), 147–154. No conflict: the sets X_i are long arithmetic progressions with a huge step.

**Verdict.** I found no earlier example with uniform density zero, neither on ℝ nor on the circle. Long intervals in the spectrum are exactly what the known methods produce, because they correct the whole remainder at one frequency. New is the combination: the remainder is expanded again and again into pieces of bandwidth 2π, with absolutely summable sizes that do not depend on the frequencies.

## 5. Required additions (credit)

- **B1.** Name Men'shov's correction method (Olevskii 1985, Section 1), the sparse sets of Arutyunyan and of Kislyakov (also Ivanisvili–Kislyakov 2010), and Aleksandrov 2008, Theorem 5.12. Section 9 of the audited text calls the tools "standard" without these references.
- **B2.** On the sheet: F is not an indicator function; for F = 1_S the question is open.

## 6. Wording that I accept

```latex
\textbf{Answer: yes.} \begin{theorem*} Let $\omega(R)\to\infty$ as $R\to\infty$. There are a real-valued $F\in L^1(\R)\cap L^\infty(\R)$, $F\not\equiv0$, that vanishes off a set of finite
measure, and a number $R_0$ such that $|\operatorname{spec}F\cap(x-R,x+R)|\le\omega(R)$ for all $x\in\R$ and all $R\ge R_0$.
One can also arrange that $\operatorname{spec}F$ does not meet a neighbourhood of $0$. \end{theorem*}
With $\omega(R)=\sqrt R$ the spectrum has uniform density zero. The function $\omega$ cannot be bounded (Benedicks \cite{Be}).
The function $F$ is not an indicator function; for $F=1_S$ the question remains open.
```

## 7. Numerical checks (`code_audit_B/step.py`, output `step.txt`)

(2.3), (2.4) for 30 pairs (L,M) and d ≤ 6; the count of intervals in 200000 cases; the identity (3.2) for four values of λ; order of the tree and the form of A_N for N < 400; Theorem 1′ for a sample ω and 51 points up to 2^{2405}: the maximum of |Q∩W|/(ω(R)/2) over all windows is 0.98.

## 8. Optional remarks (mine; short proofs, not checked by a second reader)

1. *Continuity.* All B_p are smooth and the series converges uniformly, so F is continuous and {F ≠ 0} is an open set of finite measure.
2. *A correction theorem.* Start the tree with all pieces c_{j,m}(f)e^{imt}ψ(t−j) of a given Schwartz function f, with weights η_{(j,m)} = δ(1+|j|)^{−2}(1+|m|)^{−2}/25. By (2.2) Σα_pη_p^{−2} < ∞. The construction gives F = f+Σh_p = 0 off a set of measure ≤ δ. So −Σh_p is a bounded integrable function that equals f off a set of measure ≤ δ, and its spectrum satisfies |spec ∩ (x−R,x+R)| ≤ ω(R) for all x and R ≥ R₀. The known correction theorems need arbitrarily long intervals.
3. *The circle.* With integer frequencies and pieces e^{iμt} the same proof is shorter (there are no tails u_T): for every ω → ∞ and δ > 0 there is g ∈ L^∞(𝕋), g ≢ 0, |{g ≠ 0}| ≤ δ, with at most ω(R) frequencies in every interval of length R ≥ R₀.
4. *Smoothness.* If F ∈ H^s(ℝ) for some s > 0 and |{F ≠ 0}| < ∞, F ≢ 0, then |spec F ∩ (−R,R)| ≥ c log R for large R: apply Nazarov's inequality ‖F‖² ≤ Ce^{C|S||Σ|}∫_{ℝ∖Σ}|F̂|² (Algebra i Analiz 5 (1993)) with Σ = spec F ∩ (−R,R); the right side is at most C′e^{C|S||Σ|}R^{−2s}. So for ω(R) = o(log R) the function F is in no Sobolev space of positive order.
