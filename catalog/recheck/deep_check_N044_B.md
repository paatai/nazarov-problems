Curated by Paata Ivanisvili

# N044: second complete reading of the preprint that proves A₂ ⇒ Helson–Szegő directly

22 December 2026, 07:31 PT. Paper: C. Grigoriadis, M. Paparizos, G. Psaromiligkos, *A direct proof of the equivalence of the A₂ and the Helson–Szegő conditions*, arXiv:2610.32922v1 (23 October 2026, 15 pp.), unrefereed. On 22 December 2026 v1 was the only version; I found no withdrawal, erratum, critique or journal reference.

## Verdict: CORRECT. The question as it is asked in the source is answered.

**How independent this reading is.** I read the TeX source from the first to the last line and checked every step myself. Before the task I had seen the head (verdict and summary) of the first complete reading, `second_check_N044.md`; after my reading of the source and before writing this report I also saw its headings and its Sections 2.8 and 2.9. The checks below are my own, but this was not a blind reading.
`B.md` contains only a comparison of the statements, not a reading of the proof. So two complete readings are on file: `second_check_N044.md` and this one.

## Steps

| Place | What I checked | Result |
|---|---|---|
| Lemma 2.1, reverse Hölder | w(E) ≤ ρ w(I) for \|E\| ≤ \|I\|/2 with ρ = 1 − 1/(4[w]); stopping arcs with total length ≤ \|J\|/2, averages ≤ 4⟨w⟩_J, w ≤ 2⟨w⟩_J off them; the sum converges because 4^δ ρ = √ρ < 1 | correct |
| Lemma 2.2, Poisson form of A₂ | kernel bounds 4·2^{−k}/ℓ_k on I_k \ I_{k−1}; ⟨w⟩_{I_k}⟨σ⟩_{I_l} ≤ [w](2ρ)^{\|k−l\|}; double sum = (4/3)(1+ρ)/(1−ρ) ≤ (32/3)[w]; constant 512/3; converse with z_I = (1−ℓ)e^{it} | correct |
| Lemma 2.5 | a harmonic function touching from above at every point gives superharmonicity (perturbation by ε\|z−c\|²) and the mean value inequality | correct |
| Lemma 2.6 | identity E(R; p+iq) − p log R = (p/2) log(1+q²/p²) − q arctan(q/p); support function from log t ≤ t − 1; both bounds; continuity up to the imaginary axis | correct |
| Lemma 2.7, gluing | choice of ε and M, M > (log K)/2; lower bounds of O and Q; p₊ − p₋ = x and \|q₊\| + \|q₋\| = \|y\| in the cone; Q < O on x = 0, Q > O on the edges; support c·Re F at the zeros of F with c = (log U − log V)/2 | correct |
| Proposition 2.8 | Jensen gives −log V ≤ h ≤ log U; F = f + iHf on the circle, F(0) = 0, so the mean of B is ≤ 0; limit r → 1; the same for −f | correct |
| Proposition 3.1 | applied to w^{1+δ}: α = π(2+δ)/(4(1+δ)) < π/2; Hahn–Banach on L¹ ⊕ L¹; H* = −H; log w − u₀ + Ha₀ is constant | correct |
| Proposition 3.2, converse (known) | sector of half-angle β, Fatou, Poisson product ≤ e^{osc u} sec²β | correct |

Numerical test of Lemma 2.7 (evidence only): 12 random smooth weights and random polynomials F, 300 discs. The mean of B on the circle never exceeded B at the centre, and B never fell below the stated lower bound.

## Slips in print (none matters)

- Proof of Lemma 2.2: "w(I_{j+1} \ I_j) ≥ 1/(4A)" should be w(I_{j+1})/(4A), where A is the constant [w]; the next line mixes the indices j and k. The case ℓ = 1/2 is not listed; both estimates cover it.
- Proof of Lemma 2.7: "|x(x)|" should be |x(z)|.
- The transfer to the line takes three sentences in §1.1. It is routine: the Poisson form of A₂ is invariant under the Cayley map, and for bounded v on the line Hv is defined up to a constant, which goes into u.

## Does it answer the question?

- The source says: "Note that so far there is no direct proof that (HMW) implies (HS)", where (HMW) is the A₂ condition. The preprint gives a proof that never uses boundedness of H on L²(w).
- J. Garnett posed the problem in a stricter form (*Many Theorems and a Few Stories*, slides, Seoul, 12 May 2017 or 5 December 2017 (the slides say 5/12/17), slide 9): "Prove A₂ ⇒ HS directly, without using the L²(w) boundedness of H or M." The preprint meets this form too: no maximal function occurs; the reverse Hölder inequality is proved by a stopping-time argument.
- The proof is not constructive: u and v come from the Hahn–Banach theorem. It is quantitative: ‖v‖∞ ≤ α < π/2 with π/2 − α = πδ/(4(1+δ)), of order 1/[w]. The source does not ask for a construction.
