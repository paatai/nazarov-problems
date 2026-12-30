Curated by Paata Ivanisvili

# N100: second reading of "Boundary unique continuation under a one-point height bound" (Huai-Ming Yu)

**Verdict: THE PROOF STANDS.** I read the whole text as a hostile reader and derived every step again. I found no gap and no counterexample. The result is a partial result: N100 stays open for general Lipschitz domains in dimension d >= 3.

## 1. Verdict table

| Claim (numbering of the source) | Verdict |
|---|---|
| **Theorem A**: height bound (2) at one point p of U with an admissible L, infinite order at p ⟹ h = 0 | **PROVED** |
| **Theorem B, first part**: the conjecture holds if one surface density point of the zero set of the flux satisfies (2); so also if (2) holds almost everywhere on U | **PROVED**, with the quoted lemma of Tolsa (Lemma 4.3), which is correct as quoted |
| **Theorem B, second part**: graphs of φ with ∇φ ∈ BV_loc or Δφ a measure (d = 3); φ ∈ W^{2,(d-1)/2}_loc, Δφ in weak L^{(d-1)/2}_loc, or (22) (d >= 4); any Lipschitz constant | **PROVED** |
| Rate (3): M_p(r/8) <= C exp(-c/δ)M_p(r) at a point of infinite order | PROVED |
| (4), (5): estimates on the fixed hemisphere | PROVED; (5) to (7) also tested with an own formula |
| (9): estimate for the rough strip | PROVED; also tested in a reduced model |
| Section 5: inversion, quasianalyticity, uniqueness in the layer | PROVED |
| Section 6.1: (23) from the Laplacian of the graph | PROVED |
| Section 7: example with steep bumps near every point of a set of positive measure | CORRECT |
| Tolsa, arXiv:2004.10721v6, Lemma 4.3 and Appendix C | read completely: any Lipschitz constant, every density point; correct as quoted |
| Statements compared with the sheet N100 | they are about the same conjecture (Section 5 below) |
| Later versions | none (Section 2) |

"Proved" means: proved in the text, checked by me. The text is not refereed.

## 2. Versions and status of the source (read 30 December 2026, 07:00 PT)

- Text read: `proof.md` in the folder `problems/pc-004748-boundary-unique-continuation-harmonic-functions-lipschitz-domains` of the public repository hmyuuu/OP, commit 6dadccc843002a0ce339f0d44f6a6722f6fdbf24 (30 December 2026, 00:18:55 UTC), md5 068432babd9d30349234f4bf060a52d0, 361 lines, Sections 1 to 8, formulas (1) to (23).
- **No later version.** This is the only commit that touches the folder (fetched again today; head of the repository 1903a94a, 12:45 UTC). No arXiv version found.
- Physics Commons entry no. 14368 for problem PC-4748 ("partial result"): submitted 30 December 2026, 00:19 UTC; accepted and closed the same day, 13:22 UTC, with the label "AI-checked". This is an automated check, not a referee report. The record of that check says that the analytic estimates are unreviewed and that an expert should check Sections 2 to 5 line by line. The formal checker of that site did not accept the entry (no formal proof was submitted; the author says so himself).
- The author states that the derivation, the program and the text were made with automated assistance, and gives the session record. `verify_all.py` tests only algebra and arithmetic; the author says that it does not certify the analysis. I did not use it.

## 3. Table: step, what I checked, result

| Step | What I checked | Result |
|---|---|---|
| Cylinder variables | u = e^{at}v, w = e^{λt}v; -(∂_t-λ)²-Δ_S+a² | OK |
| (4) | Dirichlet spectrum (j+a)², j >= 1; distance >= 1/2 from λ; both ranges for the dual bound (I get the constants 10λ and 5/2) | OK |
| (7) | conjugation to -∂_s²+β(β-1)sec²s; both factorizations; regularity at the pole; values at s = 0 | OK |
| (6) | coercive range l >= 4(λ+a+1); recursion with step two; no zero and no pole of m_l for abs(Re z-λ) <= 1/4 | OK |
| (5) | three ranges of (l,τ); for abs(τ) < 1/8 the derivative bound together with "m_l is real on the real line" | OK |
| (10)–(13) | Poincaré in the strip; pull-back; the test function is admissible; Q(W-Pg,P*g) = 0 | OK |
| (9) | convex combination with weight 1/λ; absorption; constants depend on d only | OK |
| Section 4 | Caccioppoli; extension of the cylinder domain; w ∈ H^1_0 because of the infinite order; source on 1/2 <= t <= 1; e^{-7/4} > 1/8 | OK |
| (14), (15) | rL(1/r) is increasing in r, so one δ serves all smaller spheres; A(R/16) >= A(R)/16 | OK |
| (16) | Kelvin transform; the layer becomes abs(s) <= CL(R); mollification | OK |
| (17) | M_n log-convex; M_n/M_{n-1} <= R_n <= A^{-1}(Cn); divergence of the sum is exactly the divergence in (1) | OK |
| Quasianalytic step | Bang's argument, written out completely; disjoint intervals of length >= 1/(eμ_q) | OK |
| (18)–(20) | signs; b = -abs(ξ); both frequency ranges; powers 4, 9, 10 | OK |
| (21) | B((T/2)e_d,T/8) ⊂ B(Te_d,5T/8); η = log(7/5)/log(7/2) = 0.2686 > 1/4; iteration | OK |
| Section 6 | restriction to a smaller domain; infinite order from the ratio; density point | OK |
| (22), (23) | far, near and linear parts; Hölder with p' = m/(m-2); the part where abs(f) > r^{-B} | OK |
| (23) ⟹ (2) | rotation to the tangent plane; L(R) = log R loglog R is admissible | OK |
| Section 7 | φ ∈ W^{2,m/2}; angle of normals 2 arctan M; the peak lies in the interior of a convex hull | OK |

## 4. The points that decide the validity, with own derivations

Notation: m = d-1, a = (d-2)/2, λ = a+k+1/2, H = upper half sphere, s = latitude, L_λ = -(∂_t-λ)²-Δ_S+a².

**4.1. Why (5) is true, and why the factor λ matters.** For the boundary mode with longitude degree l and time frequency τ let u be the solution on H with boundary value 1 and m_l(z) = -u'(0), z = λ-iτ. Green's formula gives (8). From the product rule (7), m_l m_{l+1} = β²-z² with β = l+a, I obtain the closed form

m_l(z) = 2Γ((β+1-z)/2)Γ((β+1+z)/2) / (Γ((β-z)/2)Γ((β+z)/2)).

So m_l is of the size of (β²-z²)^{1/2} as long as z stays away from the numbers β+j, j >= 0, and λ has distance >= 1/2 from all of them. This is (6). In the resonant range (l <= λ, τ small) m_l is real at τ = 0, so abs(Im m_l) <= Cλabs(τ) by Cauchy's estimate; since Im m_l = 2λτ·norm(u)², the square of the L²-norm of u is bounded by a constant. Hence D >= -Cλ·norm(g)². With the L²-bound alone one would only get -Cλ²·norm(g)². In 3.1 norm(g)² <= CδX², so the bad term is Cλδ·X² instead of Cλ²δ·X²; only the first is small under λδ <= ε. *Own program* (`check_hemisphere.py`, d = 3, 4, 5, 6, 9, 15, λ up to 167): sup abs(m)/(l+λ+abs(τ)+1) = 0.994, sup(-Re m)/λ = 1.01, sup norm(u)² = 1.76.

**4.2. The rough strip, (9).** Below s = δ nothing is known about the boundary. The proof uses only w itself there (Poincaré in a strip of width <= 3δ/2, no integration by parts at the rough boundary), and above s = δ the adjoint extension P*g of the same trace. As P*g solves the adjoint equation, the difference W-Pg drops out, and only D remains. The two bounds D >= -CλδX² and D >= Y²-Cλ²δX² are combined with the weights 1-1/λ and 1/λ; the loss is C(λδ)X². So X²+Y²/λ <= Cf²/λ. The Lipschitz constant and the oscillations of the boundary never enter. *Test* (`check_rough_strip.py`, d = 4, functions without longitude, boundary = square wave of height δ and period 2δ or 6δ, or a comb): the norm of F ↦ w stays between 1.1 and 1.81 for λ from 2.5 to 16.5 and λδ up to 0.8 (for λδ = 0.05 also λ = 32.5), as for the flat boundary (1.4). Evidence only.

**4.3. From (9) to (15).** Infinite order is needed only to have w = e^{λt}χv in H^1_0 for every λ. The source sits in 1/2 <= t <= 1 and costs e^λ; at t >= 3/2 one gains e^{-3λ/2}. The largest admissible λ is about ε/δ. By (1) the function rL(1/r) increases in r, so the aperture at radius r controls all smaller radii. This gives abs(h(x)) <= C exp(-c/(rL(1/r))), r = abs(x).

**4.4. The case L = 1 in two lines (own check of Section 5).** After inversion V is harmonic in {s > C}, and abs(V(y)) <= Ce^{-c·abs(y)}. Its Fourier transform in x' at height s is e^{-abs(ξ)(s-C)}g(ξ), with g real-analytic; it is also <= C'e^{-c's}. For s → infinity g = 0 for abs(ξ) < c', so g = 0. This confirms Theorem A for L = 1 without the layer argument.

**4.5. General L.** Now {s > CL(R)} contains no half-space, so the source f = -Δv in the layer is needed. (i) For b > 0 the moments G_ω(b) vanish because v = 0 below the layer. (ii) For b < 0 the direct argument would need decay of v e^{abs(b)s} at large heights, which is not known; but on the support of f the exponential is harmless, so G_ω lies in the class with weights M_n = sup R^n e^{-c_0A(R)}, and this class is quasianalytic exactly because ∫dR/(RL(R)) = ∞. So G_ω = 0 on ℝ. (iii) Subtracting the two moment identities removes everything below the height t in the formula for the Fourier transform of v at height t; what is above has size e^{-ct^9}, since L(R) <= CR^{1/10}. (iv) Decay e^{-cT^4} beats the loss of the three-ball inequality, because 2^4·η > 1. All four steps are correct.

**4.6. The quoted lemma.** [Tol23, Lemma 4.3] is stated for every Lipschitz domain and every density point of E. Its proof (Appendix C) uses the Rellich identity with the field e_d, the total variation of ∂_νv·σ, which is small because E has density one, a ball outside the domain and the three-ball inequality; the Lipschitz constant enters only through constants. So "one density point" in Theorem B is justified. The lemma needs continuity on the closure; Section 6 passes to a small graph cylinder, which is correct.

**4.7. Section 6.1.** For d = 3 the near part is <= C log(1/ε)·abs(μ)(B_{4r}(x)) = O(r² log(1/r)) with ε = r²; for d >= 4 Hölder gives r²·J^{1/p}log(eJ)·J^{1/p'} = r²J log(eJ). The convolution costs O(r²), because φ is Lipschitz. The set where abs(f) > r^{-B} costs r^{m+B(p-1)/2-2(m-2)} <= r². All exponents are right. A height bound over the base point gives (2) after the rotation, with the factor (1+abs(b)²)^{-1/2}.

## 5. Exact statements, compared with the sheet N100

**(1) Same conjecture.** The source works with problem PC-4748: d >= 3, h bounded and harmonic in a bounded Lipschitz domain Ω, continuous on Ω ∪ U, h = 0 on U, ∇h = 0 on a set E ⊂ U of positive surface measure. The sheet allows d >= 2, unbounded Ω, and also vanishing non-tangential limits on U. These differences do not matter: d = 2 is known; the proof is local (Section 6 of the source passes to a small graph cylinder); for bounded h both forms of "h = 0 on U" are equivalent (remark on the sheet). "Zero set of the flux" and "zero set of ∇h" agree up to a null set, since ∇h = (∂_νh)ν almost everywhere on U.

**(2) Exact statements for the sheet.** Call L admissible if L is C¹ on [R_0,∞), R_0 >= 2, with L >= 1, 0 <= RL'(R)/L(R) <= 1/10 and ∫dR/(RL(R)) = ∞ (examples: 1, log R, log R loglog R). Height bound at p ∈ U: after moving p to 0 and a rotation, for some K > 0 and an admissible L and all small r,

B_r ∩ {x_d > Kr²L(1/r)} ⊂ Ω ∩ B_r ⊂ {x_d > -Kr²L(1/r)}.   (2)

- *Theorem A.* If (2) holds at p ∈ U and h vanishes at p to infinite order, then h = 0.
- *Theorem B.* The conjecture holds for (Ω,U,h) if (2) holds at one surface density point of {∇h = 0} ∩ U. So it holds if (2) holds at almost every point of U; the axes, K and L may depend on the point. This includes graphs of Lipschitz functions φ with any Lipschitz constant if Δφ is a locally finite signed measure (d = 3; for example ∇φ ∈ BV_loc), or if Δφ is locally in weak L^{(d-1)/2} (d >= 4; for example φ ∈ W^{2,(d-1)/2}_loc).

**(3) What was known before.** (2) with L = 1 holds at every boundary point of a C^{1,1} domain. By Aleksandrov's theorem (convex functions have a second-order expansion almost everywhere) it holds with L = 1 at almost every boundary point of a convex domain and of the graph of a difference of two convex functions. So Theorem B gives again the cases of Lin (C^{1,1}) and of Adolfsson, Escauriaza and Kenig (convex), and our item (iii)(c) for χ ∈ C^{1,1}, without Tolsa's theorem. The source does not say this.

**(4) What it does not contain.** Tolsa's theorem, and not even all C^{1,α} domains, 0 < α < 1: for φ(x) = Σ_j 2^{-(1+α)j}cos(2^jx_1) the bound (2) fails at every point, for every admissible L. *Proof:* test φ(x+2^{-J}·) minus its affine part at x with a Schwartz function ψ of x_1 whose Fourier transform lives in (3/4,3/2). This selects one term and gives c·2^{-(1+α)J}, while (2) would give <= C·2^{-2J}L(2^J). So L(2^J) >= c·2^{(1-α)J}, and ∫dR/(RL) < ∞, a contradiction.

**(5) What is new for the sheet.** In the example of Section 7 (steep bumps of all small sizes near every point of a set of positive measure) the set K_{τ_0} of the sheet has positive surface measure, so our localization (i) says nothing; the domain is not quasiconvex and not of revolution. Theorem B applies. So this is a new class: every neighbourhood of every point of a set of positive measure contains steep parts of the boundary, and no symmetry is assumed.

**(6) What remains.** For a counterexample, (2) must fail at every density point of E, for every axis, every K and every admissible L; and E must lie in K_{τ_0} up to a null set (our item (i)).

## 6. Small remarks on the text (none is an error)

1. Section 1 should name the known cases that Theorem B contains (point (3) above).
2. "Height bound" means two inclusions. Both are used: the upper one for the harmonic region, the lower one for G_ω(b) = 0, b > 0.
3. In 2. "k ∈ ℕ" may include 0; only λ >= 2 is used.
4. The rate (3) needs the opening δ on all spheres of radius <= r with one axis; this is said in the text and is satisfied under (2).

## 7. Attempts to refute

1. *Resonances:* λ close to a Dirichlet eigenvalue of the perturbed half sphere would destroy (9). The eigenvalues near λ move by at most Cλδ; so (9) can hold only for λδ <= ε, and this is what is claimed.
2. *A rough boundary that concentrates the solution in the strip:* excluded by Poincaré's inequality, since the strip has width <= 3δ/2 and λδ is small.
3. *Functions with the decay (15) above the layer, that is e^{-cR/L(R)}:* in a half plane they exist as soon as ∫dR/(RL) < ∞ (outer functions). So the condition on L is used at its natural limit, and the proof does not claim more.
4. *The example of our sheet N099.* There is a harmonic function in a C¹ domain (d >= 3), zero on the boundary near 0, that vanishes at 0 to infinite order. Does it contradict Theorem A? No. In a C¹ domain the index satisfies N(r) <= C exp(C∫_r^1 ω dt/t) = r^{-o(1)}, and by (3) the opening δ(r) at 0 is >= c/N(r). So the boundary leaves the tangent plane at 0 by at least r^{1+o(1)}, while (2) allows only r²L(1/r) <= Cr^{19/10}. The rate (3) agrees with Theorem (a) of that sheet (in C¹ domains the index is bounded or > c/ω(128r)-C). The example also shows that Theorem A needs some condition: a C¹ boundary is not enough.
5. *Cones, convex domains, domains of revolution:* no function known to me violates (3), (15) or Theorem A.
6. *The moment identity at b < 0* is the only step that looks too good; it is correct because f, not v, enters, and f lives in the layer.

## 8. Comparison with the first reader (opened after the verdict)

Row N100 of `catalog/recheck/sweep_2026_12_29/report_new_papers.md` was opened only after Sections 1 to 7 were written (item 4 of Section 7 was added later). Same result: all steps correct, one quoted input, no gap. The statements agree. His numerical bound for the symbol (2.41·(l+λ+abs(τ)+1)) and mine (0.994) differ only by the sampled range or the normalization; both confirm (6). Two points of my reading are not in his row: Theorem B gives again the C^{1,1} and the convex case (by Aleksandrov's theorem), and there are C^{1,α} graphs for which (2) fails at every point. His sentence for "What remains" is correct: L(R) = log R loglog R is admissible, so (2) with this L must fail at almost every point of E for a counterexample.

So the text has been read completely by two readers of this project, independently.

## 9. Not checked, not used

Standard facts are taken as known: trace theorem for H^1, spherical harmonics, Caccioppoli's inequality, the theorems of Rademacher and Aleksandrov, unique continuation in the interior. The program `verify_all.py` and the session record of the author were not used. I compared the statements with arXiv:2307.10517 (Theorem 1.3, Remark 1.7), arXiv:2405.05044 and arXiv:2004.10721; no earlier or overlapping text was found in two searches (30 December 2026).

## 10. Use for the sheets (package `integration/lit3`)

- N100: new item in "Previous results" with the exact Theorems A and B, status and comparison; both sentences on what remains; one reference. The label stays partial.
- N099: Theorem A and the theorem of Kriventsov and Li together give a bounded index at every boundary point with the height bound; one item there names this and the other text of the same author (commit 45a326f984; I read its Theorem C with the complete proof, Sections 4.1, 4.2 and 5.1 there: no gap; its Theorems A and B were not checked).

## Log (working notes)
- Wed Dec 30 06:55:28 AM PST 2026. Source: public repository hmyuuu/OP, folder problems/pc-004748-boundary-unique-continuation-harmonic-functions-lipschitz-domains, file proof.md, commit 6dadccc843002a0ce339f0d44f6a6722f6fdbf24 (30 December 2026, 00:18:55 UTC), md5 068432babd9d30349234f4bf060a52d0. It is the only commit that touches this folder up to the head 1903a94a (12:45 UTC). First complete reading done. The report of the first reader was NOT opened.
- Wed Dec 30 07:10:18 AM PST 2026. Second pass finished: every formula from (1) to (23) derived again; Tolsa's Lemma 4.3 and Appendix C read; own programs for (5)-(7) and for (9) in a reduced model. VERDICT FIXED: the proof stands. Report of the first reader still not opened.
- Wed Dec 30 07:14:51 AM PST 2026. Sections 3 to 7 written. Now the report of the first reader is opened for the first time.
- Wed Dec 30 07:30:55 AM PST 2026. Row N100 of the first reader compared: same result (Section 8). The example of sheet N099 compared with Theorem A: no conflict (Section 7, item 4). Definition 1.2 of arXiv:2405.05044 read: the example of Section 7 of the source is not quasiconvex, as claimed. Programs in this folder (evidence only). Sheets: package `integration/lit3` of the shared folder.

Finished: Wed Dec 30 07:30:55 AM PST 2026
