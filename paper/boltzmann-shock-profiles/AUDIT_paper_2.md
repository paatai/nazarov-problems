Curated by Paata Ivanisvili

# Paper audit 2 — `paper/boltzmann-shock-profiles`, draft 1

Audited: `main.tex`, md5 eaa968fa52acedb366a12fa7c5580f9f (26 pages), unchanged at the end of the audit. Audit of 22 December 2026, 06:18–06:43 PT. The file of the other auditor was not opened.

## Verdict: ACCEPT WITH FIXES
FATAL 0, MAJOR 0, MINOR 12. All fixes are in `code_audit2/fixes.diff` (md5 474fe117c326e4d991a7c096d221a4df; `patch -p1` inside the paper folder). Applied together to a copy: 26 pages, no warnings, no overfull lines.

**The main theorem is proved as printed.** I checked Sections 2–9 line by line and re-derived every estimate; I found no gap and no false statement. The same holds for Section 10, which had no audit in its lattice version before this one.

| Statement | Result of this audit |
|---|---|
| Theorem 1 (existence, (a)–(d); all Mach numbers; constants of (b) independent of the Mach number) | proof complete and correct |
| Theorem 2(a), (c), (d) | complete and correct |
| Theorem 2(b), Proposition 9.5 (Gaussian tails; only in the second proof before) | complete and correct; one sentence missing (m3) |
| Theorem 3 (general kernels; lattice version of Section 10) | complete and correct; one constant to be adjusted (m4) |
| Proposition 11.1 (profile not in L²(1/M₋) for T₊ > 2T₋) | complete and correct |

## What was checked, by section
1. **Section 1.** Fluxes of a Maxwellian, a² ≤ 64u₋²/25, u² + 3T ≤ 3a², one other solution of (1.5). `P = a²j²/P`, so (b) and (c) give the energy per particle.
2. **Section 2.** Law of ξ′ and of |v′|²; Lemma 2.1(iii) uses that the density of ξ′ is exactly 1/g; Lemma 2.2 uniformly in s; (2.1).
3. **Section 3.** Invariance of W_Z for every Z (not only almost every Z), the half-open cells and the null sets of lines; the experiment behind the rates conserves mass, momentum and energy exactly; Lemma 3.2 (λ enters only as λ²); Lemma 3.3: M[F] exists because of the open cone, the linearization at M is ξ⁻¹ times a symmetric operator with kernel T, and the intersection with the constraint is trivial.
4. **Section 4.** The exit set is the union of the faces ξ_i < 0; the retraction (projection from the point y outside K); continuity of the exit time; H(K, K∖Z) = 0; A₋ and A₊ are closed if there is no connecting orbit, because a limit orbit would connect the rest points in the direction of decreasing H; contradiction with the local degree of π∘Φ^{t₀} (also for d = 0).
5. **Section 5.** Lemma 5.1: all shifts stay in the lattice region; the map (ξ, e) → (ξ/2, e − ξ²/2) is at most 6 to 1. Lemma 5.2 with the splitting fast/slow and the two parts of β; Proposition 5.3: the L² bootstrap with absolute constants; the hot states are excluded only after (ii), and the proof of (ii) covers them. Proposition 5.4: Povzner gain 4/(s+2) < 1 for s > 2; interpolation for (5.10); the relaxation term is harmless because m_s ≥ Pn^{2−s}.
6. **Section 6.** Lemma 6.1 (energy flux relative to the mean velocity is ≥ Δ > 0); Proposition 6.2: the two sums and the choice L ~ ρ^{3/2}; Proposition 6.3: G′(u₀+t) = 4t/T, T(u₀−t) − T(u₀+t) = ta/2, boundedness of α (also in the case w = 0), convergence in C¹ of the flux map, exactly two rest points.
7. **Section 7.** Lower semicontinuity of J; Lemma 7.1 (law of (ξ′, |v′|²)); Lemma 7.2(i) with C¹ Fourier transform; Proposition 7.3 Steps 1–5: uniform integrability of ρ_n from (6.4), measure convergence of d_n, generalized dominated convergence with ρ_n.
8. **Section 8.** Lemma 8.1; the choice of the piece; the lower bound in 8.3; the continuity of W in L¹(R²), which gives strong convergence of the gain term.
9. **Section 9.** Lemma 9.1 in all three regimes, Lemma 9.2, the self-consistent bound of sup ρ (9.2), Lemma 9.4, Proposition 9.5 with the continuity argument in b, the entropy bound with the Jacobians (1∓σ·ω)/8.
10. **Section 10.** (10.1); Lemma 10.1; Lemma 10.2: the three contributions, the logarithm from the angular mean (10.7) including the case of almost equal velocities, the hot states in boundedly many shells (10.9), the second form of R_l for 4^{2l} ≥ Λ; Lemma 10.3: (10.11), windows of length Kℓ_l, the recursion (10.13) and its summation (coefficients checked); Proposition 10.4: order of the choices q → c_q → l₀ → α(q) → n₀, and Λ ≤ Ca²; 10.4 step by step.

## Issues (all MINOR; exact texts in fixes.diff)
- **m1 (8.2).** I_n′ of type − and I_n″ of type + must be the same intervals for all n of the subsequence: "the number **and the types** of these intervals are constant".
- **m2 (8.4).** Lemma 7.1 leaves the case of a Dirac measure; it is excluded because μ = M₊dv on {ξ ≠ 0}. Sentence added.
- **m3 (9.4, Step 2).** The passage from z(v′) to the lattice point must be bounded uniformly in q, because n₀ may not depend on q. True: e_q(t+h) ≤ e_q(t) + hb·e^{b₀(N²+1)} ≤ 2e_q(t) for t ≥ η². Sentence added.
- **m4 (10.4, dense gas).** For a large bound b₁ of b, "λ ≤ δ₁/800" is not enough to make the allowed probability ≥ 1/2; one needs λ ≤ δ₁/(8b₁^{1/2}), which holds for large ρ. Sentence added.
- **m5 (11.1).** The proof without a lattice gives (b) only for s = 2 (it has moments up to 7/2, with constants that depend on J). "a second proof of Theorem 1" → "of the existence of the profile, with (a), (c), (d) and with (b) for s = 2".
- **m6 (scope; abstract and 1.5).** "Hard potentials with angular cut-off" often allows unbounded integrable b. Now "with Grad's angular cut-off and a bounded angular factor", and in 1.5 "kernels with unbounded b" are listed as not treated.
- **m7 (Theorem 1(d) and 8.3).** The limits as x → ±∞ need a representative for every x. Named in (d); reason added in 8.3.
- **m8 (credit).** The question for general kernels is also Problem 4.3 (D. Wynter) of the problem list "Integro-differential equations in many-particle interacting systems" of the American Institute of Mathematics (opened). Added in 1.1.
- **m9 (reference).** [ABN] has appeared: Ars Inveniendi Analytica (2026), Paper No. 1, doi 10.15781/5z5b3583.
- **m10 (credit).** Discrete velocity models have been used before to approximate the Boltzmann equation (Palczewski–Schneider–Bobylev 1997, abstract read; Mischler 1997, title and bibliographic data only). One sentence and two references in 1.3.

- **m11 (Lemma 3.2).** The event 𝒜 is defined by the cells of k − k_*, so only if z(v) + z(v_*) ∈ hℤ × hℤ, as in the experiment. Hypothesis added (it holds in all applications).
- **m12 (Lemma 9.1(α), 9.4 Step 1).** On the ring of i the number |v| differs from |v_i| by up to h/(4|v_i|), which for |v_i| ~ η is of order nh, not h. "−h" and "−hρ" → "−nh" and "−nhρ"; the errors stay negligible.

## Literature and style
Opened: Pogan–Zumbrun (quotation in Section 1.3, Corollary 1.4), Nazarov–Zumbrun (quotation in Section 5, Theorem 1.3), Cai–Torrilhon (condition θ* < 2θ₁, critical Mach number 1.939; the paper has 1.938…), Duan–Li–Zhang (abstract), Albritton–Bedrossian–Novack (title page). Bibliographic data checked for 16 further entries (Crossref; Arkeryd–Nouri 1998 on Numdam, Cuesta–Schmeiser 2007 on the page of the journal). The introduction of Arkeryd–Nouri 1998 confirms that [AN2] uses the transformation of the space variable. No earlier existence theorem for strong shocks was found; "As far as we know … new" is adequate. Author line, pdfauthor and the disclosure sentence (exactly once) are correct; no other names of tools or companies, no e-mail address.

## Numerical checks (evidence only, `code_audit2/check_paper.py`, output `check_paper.txt`)
Lemmas 2.1 and 2.2; exact conservation and the symmetry (3.3) on a coarse lattice; Lemma 5.2 on random states; Lemma 9.2 (maximal quotient 1.29); (10.7) for γ = 0, ½, 1 (bounded); (10.11); jump conditions, H_∞ > 0 and the threshold in 11.3; coefficient sums of Lemma 10.3. No contradiction.

## Not checked
The existence of the entry 378 of [AIM] and the text of Grad 1952, Holway 1964 and Krook 1959 were not opened. The first proof (Remark 11.1) was only compared with its statement.
