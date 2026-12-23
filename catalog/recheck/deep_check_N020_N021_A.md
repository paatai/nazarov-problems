Curated by Paata Ivanisvili

# N020, N021: line-by-line check of M. Pavlov's preprint (first check; 22 December 2026, 00:50–01:05 PT)

**Manuscript.** Martin Pavlov, *Entropy Packing and the Separated Orlicz Bump Conjecture*, Zenodo, version 1.0, 12 pages, public since 20 December 2026 (11:30 UTC; PDF dated 16 December 2026), DOI 10.5281/zenodo.25449018 (all versions: 10.5281/zenodo.25449017). Unrefereed. No disclosure of automated assistance in the text or in the record. One version, no withdrawal, no objection found on 22 December 2026. PDF md5 302e912ceac094b52ba45046be1fdd6c.

**How it was found, and why late.** The first check of these problems and the hostile audit of 21 December searched arXiv, OpenAlex and the web, but not Zenodo. The preprint appeared in OpenAlex (as a work citing Lerner 2022) only after that search. **It was public one day before this project's complete proof (`targets/separated-bumps/constructor_A.md`, 21 December, 21:37 PT).** So the first complete proof for all Young functions and all p is Pavlov's, not ours.

**Independence of this check.** The reader is the author of `audit_hostile_A.md` and of `constructor_A2.md`. The latter contains the same main idea (Shannon entropy of the distribution of ⌊log₂u⌋ with respect to u dx) and was written before the preprint was known (saved 00:23 PT, preprint opened 00:52 PT). This reader is therefore well prepared, but not neutral about novelty. **A second reader is needed.**

## Verdict: the proof is complete and correct; no gap found
**Theorem 1.1** (1 < p < ∞, Young functions A, B with B̄ ∈ B_p, Ā ∈ B_{p′}; sup_R⟨w⟩_R^{1/p}‖σ^{1/p′}‖_{B,R} < ∞ and sup_R‖w^{1/p}‖_{A,R}⟨σ⟩_R^{1/p′} < ∞; then ‖T(fσ)‖_{L^p(w)} ≤ C‖f‖_{L^p(σ)} for every Calderón–Zygmund operator with Dini kernel) is Conjecture 1 of Cruz-Uribe–Reznikov–Volberg (Adv. Math. 255 (2014)) for all Young functions. **Theorem 1.2**: one-sided testing inequality with constant C_p(1+G)K_σ^p, G = ∫_0^∞γ(2^L)^{−(p−1)}dL.

| Item | Verdict | What was checked |
|---|---|---|
| 2.1, normalization B_0 = B + s^{p′} | VALID | B̄(t) = o(t^p); s^{p′} ≤ C_B(1+B); norms comparable by convexity; B̄_0 ≤ B̄ |
| (6), (7), (8) | VALID | substitution; ∫γ(σ/λ)dμ = λ∫Φ(σ/λ); B(cs) ≥ cB(s) gives γ(2^{L−h}) ≤ 2^{h/p}γ(2^L) |
| Lemma 2.1 (G < ∞) | VALID | B̄(t_n) ≥ B(s_n) with t_n = 2B(s_n)/s_n; grouping by dyadic size of t_n, ratio 2^{−(l−n)} since (p′−1)q = 1; no doubling used |
| Lemma 2.2, (10) | VALID | Markov 1/16 + 1/16; 0 ≤ s−v−(n−a−2) < 3; carry e ∈ {0,1}; at most a+7 indices with n−a−2 < 1; Tonelli |
| 3.2, (11)–(13) | VALID | layers of rank j have volume ≤ 2^{1−j}|P|; μ(E_P) ≤ 2^{2−m−j}μ(P); injectivity of ⌊log₂ℓ_{P,m}⌋ along a principal chain |
| Theorem 3.1, steps 1, 2 | VALID | case ε > e^{−4} from (12), (13); D(r‖e_P) ≥ r for r > √ε |
| Step 3, (17), (18) | VALID | a principal child lies in E_P or misses it; refinement of the partition; telescoping for a fixed alphabet |
| Step 4 (restart of the alphabet), (19)–(22) | VALID | restart roots carry ≤ ¼ of the mass; sum over all roots ≤ 4/3; 7/8 + 1/2 − 1 = 3/8 |
| Step 5 | VALID | P(R) ⊊ R_0 for nested carriers; high and low information sums; unique assignment of carriers to roots |
| (23), (24) | VALID | normalization ⟨w⟩_Rλ_R^{p−1} ≤ 1; packing from (10) |
| 4.1, (25), (26) | VALID | H_i > 2^{−n/2}M implies a_{P_i} > 2^{n/2}; Hölder; weights (1+m)^{−2}; layer cake |
| 4.2, (27)–(30) | VALID | short ranks from w(U) ≤ w(P); long ranks: min{ρ̂_R^{−q}, 2^{−D}} by D-fold sparseness, ρ̂ ≥ 1 |
| 4.3, (31)–(34) | VALID | √ε ≤ C2^{−k/2}(1+k)^{(p+4)/2}, m < k on long ranks; splitting at a = D/q; double series finite |
| Section 5 | VALID | residue classes of the depth give (3); testing theorem p = q (Hänninen–Hytönen–Li; Lacey–Sawyer–Uriarte-Tuero); finite exhaustion; sparse domination in 3^d grids; density of D_σ |

Used as published: sparse domination (Lerner 2016, Theorem 3.1), the two-weight testing theorem for positive dyadic operators. No computation, no formalization.

## Match with the problems
- **N020** (one-sided bump conjecture, p = 2, Φ convex increasing with ∫^∞dt/Φ < ∞): take A(s) = B(s) = Φ(s²) (after the normalization Φ(0) = 0). B is a Young function, ‖σ^{1/2}‖_{B,R}² = ‖σ‖_{Φ,R}, and B̄ ∈ B_2 is equivalent to ∫^∞dt/Φ(t) < ∞. **Completely answered by Theorem 1.1: yes.**
- **N021**: the conclusion of Theorem 3.1 of the source for every such Φ, without the ε-condition: **yes, by Theorem 1.1.** The weak type statement (Theorem 3.2 of the source) is not mentioned in the preprint; it follows from its Theorem 1.2 and the weak type testing theorem of Lacey–Sawyer–Uriarte-Tuero (Theorem 1.8).

## Proposed status
After a second independent reading without a gap: **SOLVED (preprint)** for N020 and N021. Until then the status word stays PARTIALLY SOLVED (Zhou's theorem for a class of doubling Φ, checked twice), and the sheets name Pavlov's preprint as the first complete proof, checked once. The statements themselves are not in doubt: this project has two further complete proofs (`targets/separated-bumps/`).

## Further search (22 December 2026, 00:55–00:58 PT)
Zenodo ("bump conjecture", "separated bump", "two-weight" with "sparse operators", "entropy bump", "Orlicz bump"), DataCite (titles and descriptions: "bump conjecture", "separated bump", "entropy bump"), one further preprint server (6 queries), arXiv (5 queries), OpenAlex (partly refused, rate limit). No other claim. A Zenodo record of 4 December 2026 on separated bumps for *fractional commutators* (10.5281/zenodo.24804336) concerns a different question and has been removed from the server.
