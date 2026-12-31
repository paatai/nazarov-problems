Curated by Paata Ivanisvili

*Status words in this file ("unchecked", "being checked", "sketch") are those of the time of writing. For every result that `report.md` names, the status given there is the valid one.*

# Older and other-field literature, batch C: N223 N100 N017 N019 N028 N027 N033 N034 N082 N084

Tuesday 29 December 2026, final version (10:13 PT); addendum to N223 on the halving claim (K) at 12:37 PT. "Read" means that the statement and its hypotheses were read in the text of the paper. "Text not seen" means that only a review or an abstract was accessible. No paper was found that solves one of the ten items. My own derivations (N019, N084, N100, an example in N017, a remark and the addendum in N223) are marked as such; none of them has had an independent check.

| Problem | Open item in one sentence | Result | Citation |
|---|---|---|---|
| N223 | ‖Σ_{k∈R} e(k·x)‖₁ ≥ c(C) lnⁿN for all R between [0,N)ⁿ and [−CN,CN]ⁿ | NEAR MISS; addendum: halving claim (K) for n = 2 not decided (conditional bound, necessary condition, numerics) | Konyagin–Skopina, Mat. Zametki 69 (2001): Bochkarev's averaged stability of L¹ norms would imply it; inverse Littlewood theorem without a bound (arXiv:2612.39753) |
| N100 | Lin's conjecture in d ≥ 3 where ∂Ω is not flat (slope ≤ τ₀) on a set of positive measure | NOTHING; **special class derived: domains of revolution, any Lipschitz constant**; one missing credit | newest confirmation of openness: Jeznach–Tolsa, arXiv:2612.42592 (26 December 2026); credit: Schmidt–Weck, SIAM J. Control Optim. 16 (1978) |
| N017 | criterion for one Riesz transform (p = 2), for p ≠ 2, and a Cotlar–Sadosky criterion beyond the Hilbert transform | NOTHING; one missing credit; a small example | Cotlar–Sadosky, J. Math. Anal. Appl. 150 (1990), 439–480 (pairs of weights for the double Hilbert transform; abstract read) |
| N019 | is there a bump, computed from one measure on one cube, that is necessary and sufficient for all operators? | **ANSWER: NO, there is none (own elementary proof)** | no paper; earlier analogue of the Dini condition: Chang–Wilson–Wolff 1985 |
| N028 | programme; points (a)–(c) in the block | NOTHING | optional: Rule, arXiv:2608.22988 (converse of sparse domination) |
| N027 | closed form of 𝐁_Q and of C(Q) | NOTHING | – |
| N033 | exact value of c in 𝔹 = cΦ on [√3,∞) | NEAR MISS | Gilat–Sudderth 1976 (the same game with arbitrary fair bets); Dzindzalieta 2006 (|X_k| ≤ 1); Osękowski 2010 (weak type, 1 ≤ p ≤ 2) |
| N034 | 𝔹 on (1,√3) | NOTHING | same papers |
| N082 | one F against all φ, or a good pair (φ,h) for every F | NOTHING | near: Henry–Parusiński 2004; Mateu–Orobitg–Verdera 2009 |
| N084 | (log λ)^{1−n} for smooth metrics, n ≥ 3 | NEAR MISS; **better exponent derived from Sogge's theorem: λ^{−(n−2)/4}(log λ)^{−C} in place of λ^{−(n−1)/2}** (Appendix); one missing credit | Chanillo–Logunov–Malinnikova–Mangoubi, J. Differential Geom. (2024), Theorem 1.2 |

## N223: Lebesgue constants of dilates of a set containing a ball

*Open item.* For every C there is c > 0 with ‖Σ_{k∈R} e(k·x)‖_{L¹(Tⁿ)} ≥ c lnⁿN for all large N and all R with [0,N)ⁿ ⊂ R ⊂ [−CN,CN]ⁿ (n ≥ 2).

*Theorems that would imply it.* (1) "Stability" of L¹ norms under truncation (question of S. V. Bochkarev, 1970s, orthogonal series): mean over m of ‖first m terms‖₁ ≤ C‖whole sum‖₁. (2) A quantitative inverse Littlewood theorem with m(K) ≤ e^{CK} progressions (additive combinatorics). (3) Lower bounds for projection constants of spaces of trigonometric polynomials with spectrum R (Banach space theory; the norm is the projection constant). (4) Hardy inequalities for functions of two variables with a partial order (after McGehee–Pigno–Smith). (5) Norms of Dirichlet kernels of "U-sets" (Dyachenko's school).

*Opened.*
- S. V. Konyagin, M. A. Skopina, "Comparison of the L¹-norms of total and truncated exponential sums", Mat. Zametki 69 (2001), 699–707 (DOI 10.4213/mzm533), read in full. They quote Bochkarev's question: is there C with (1/N) Σ_{m≤N} ‖Σ_{k≤m} e(n_k x)‖₁ ≤ C ‖Σ_{k≤N} e(n_k x)‖₁ for all n_1 < … < n_N? Theorem 1: without the average it is false (the ratio of a truncated to the full norm is unbounded; polytopes of high dimension). The averaged form is left open there.
  *Consequence, checked by me:* the averaged form would imply N223 in every dimension. Map R into Z by k ↦ Σ M^{n−i}k_i with k_1 dominant (norm preserved as M → ∞). A fixed proportion of the points of R has k_1 ∈ [0.9N, N), so some truncation there has norm ≤ C'‖R‖; removing the incomplete last layer costs a factor 2. Repeat from below and in the other coordinates: a box of side ≥ 0.8N is left, with norm ≤ C''‖R‖. So a counterexample to N223 would answer Bochkarev's question. But the averaged form itself is very likely false when the dimension is free: in their Theorem 2 a simplex with d+1 vertices is cut to a polytope with (k_0+1)(d−k_0+1) vertices, and for k_0 = d/2 almost all lattice points of the simplex lie at such levels (concentration of the linear functional), which gives a ratio of order d. What N223 needs is only the case of fixed n and fixed C. NEAR MISS.
- A. E. Alsalem, arXiv:2612.39753v1, Theorem 2.2 (inverse theorem for integer-valued functions; preprint written mainly with automated tools, formalized). The number of progressions m(K,η) comes from a compactness argument; there is no bound. With m(K,1/4) ≤ exp(C K^a) the derivation on the sheet gives L_N(W) ≥ c (ln N)^{1+1/a}, so a = 1 would settle n = 2; the box shows that a = 1 is the best possible. T. F. Bloom, B. Green, arXiv:2602.16482v2 has polynomial bounds in K, but only for a subset A' with |A'| ≥ N^{0.99} and small doubling; this does not see the two-dimensional structure. NEAR MISS.
- M. R. Gabdullin, "Lower bounds for the Wiener norm in Z_p^d", Mat. Zametki 107 (2020), 515–532 (arXiv:1908.10723): only one-dimensional rates ((log p)^{1/2−o(1)} for dense sets). Not enough.
- M. I. Dyachenko, Mat. Zametki 44 (1988), 758–769; Vestnik MGU 1989 no. 6, 33–37; UMN 47:5 (1992), 97–162; abstract of his thesis (1993): for sets that contain with each point the box [0,k] only upper bounds for p = 1, two-sided bounds for p > 2n/(n+1). Not enough.
- S. V. Bochkarev, Trudy MIAN 218 (1997), 74–76; 232 (2001), 94–101; 255 (2006), 55–70; CMFD 25 (2007), 49–57 (abstracts and reviews): lower bounds by the number of points, or by the ratio of the L_p and L_2 norms, in one-dimensional dyadic blocks of the spectrum; sharp for lacunary spectra; no second logarithm for a two-dimensional structure.
- A. Defant et al., arXiv:2208.06467: identity projection constant = L¹ norm; only special index sets.

*Lead for a missing credit (text not seen).* J. J. F. Fournier, "Some remarks on the recent proofs of the Littlewood conjecture", CMS Conf. Proc. 3 (1983), 157–170. By the review Zbl 0543.42010 an abstract version due to I. Glicksberg gives an analogue of the inequality of McGehee, Pigno and Smith for trigonometric polynomials in two variables, with the partial order (m,n) ≤ (p,q). It may contain the tree inequality (T) of the sheet for n = 2 (credited there to Hanson 2021). To be checked in a library.

*Verdict.* NOTHING that settles the item.

*Addendum (29 December 2026, afternoon): the halving method and claim (K) for n = 2. Outcome: no proof of (K) and no counterexample; one proved conditional bound, one proved necessary condition, numerics. (Own derivations, no independent check.)* Notation of the task: F = Σ_{k∈R}e(k·x), H = {0,½}², G_h(R) = ∫min(|F(x)|,|F(x+h)|)dx, Gain_h(R) = ‖R‖ − ½(‖R⁰‖+‖R¹‖) for the halving by the parity of 2h·k; c₀G_h ≤ Gain_h ≤ ½G_h.
1. *Bound from an extreme line (proved).* Let h ∈ H∖0, d primitive with d·h ∈ ℤ, (d,f) a basis of ℤ², k = ad+bf, u = d·x, v = f·x, and f_u(v) = Σ_b 1̂_{ℓ_b}(u)e(bv) with the lines ℓ_b = R∩(bf+ℤd). Then R⁰ = {b even} and Gain_h(R) = (1/π)∫du∫_0^∞Ψ_{f_u}(t)dt with Ψ from (3.7) of arXiv:2612.39753 (an algebraic identity, valid for complex coefficients). For the first or last nonempty line ℓ, 0 < p < 1, C_p = sup_{s>0}s^{−p}log(1+s²) (C_{1/2} = 1.48), Λ_p = ∫‖f_u‖_{L^p(dv)}du:
 Gain_h(R) ≥ (32π)^{−1}‖ℓ‖₁ exp(−2C_p(Λ_p/‖ℓ‖₁)^p).
 Proof. Let B = |1̂_ℓ(u)|, M_t = exp E log(t²+|f_u|²). Lemma 1.1 of that paper gives an analytic w with w(0) = 1, |w|²(t²+|f_u|²) = M_t; g = f_uw has lowest coefficient 1̂_ℓ(u), so Ψ_{f_u}(t) ≥ E|g(z)g(−z)|²/(2M_t²) ≥ B⁴/(2M_t²), and M_t ≤ 4B²exp(C_p(‖f_u‖_p/B)^p) for B ≤ t ≤ 2B. Integrate over t ∈ [B,2B], then use Jensen in u with the weight B and Hölder. ∎ (The one-dimensional inequality was tested on 300 random polynomials.) By MPS, (K) holds for this h if ℓ has ≥ N^c points and Λ_p ≤ A‖ℓ‖₁, e.g. for boxes and parallelograms, where N223 is known.
2. *What a counterexample to N223 must look like (proved).* The fibrewise form of MPS (Hanson, arXiv:2003.01561, Theorem 1.2) gives ‖R‖ ≥ cΣ_i‖ℓ_i‖₁/i over the nonempty lines parallel to d in their order; the j-th line that meets Q = [0,N)² has ≥ min(j/|d|²,N/|d|)−1 points of Q. Hence, if Q ⊂ R and ‖R‖ ≤ ε ln²N, then for every primitive d with |d| ≤ N^ε, R meets (N large) at least N^{1−Cε} lines parallel to d that miss Q, on each side of Q, and S = R∖Q has ‖F_S‖₁ ≥ (16/π⁴−ε−o(1))ln²N. For these d the first and last lines of R lie in this halo. Item 1, like every argument that starts from the first Fourier coefficients of the slices (outer functions, the order in MPS), then needs control of the halo.
3. *Remark (2) of the task contains no new integrality.* For y = 2x, e(y₁)F_{10}(y)² − F_{00}(y)² = −F_E(x)F_E(x+(½,0)), F_E = Σ_{k∈R, k₂ even}e(k·x); Mahler's bound for the left side is just M(F_E) ≥ 1.
4. *Numerics (grid 16N–32N, N = 16,…,128).* (G_{(½,0)}, G_{(0,½)}, G_{(½,½)}) at N = 128: square (2.10, 2.10, 0.80); sheared square (0.79, 2.26, 2.26); hexagon with all edges ≡ (1,0) mod 2 (1.90, 4.42, 1.78); rotated rectangle with all edges ≡ (1,1) (0.96, 0.96, 3.09). From N = 16 to 128 the smaller entries change by ≤ 0.02 and the others grow by 0.17–0.52 per doubling: an edge in direction e adds ≍ ln(length) to G_h for the h ≠ 0 with e·h ∈ ℤ, and O(1) to the other two. A disk (6.9, 6.9, 6.5; growing like N^{1/2}) and the square with 2% random points around it (all ≈ 21) make all three large. A local search (annealing with points and short segments, N = 8, 16) found no set between [0,N)² and [−N/2,3N/2)² with max_hG_h below the value of the square.
 If this picture is right, all three G_h can be small only for sets without long edges, and in the examples such sets have F spread out and all G_h large. I found no R with all G_h = o(ln N) and expect none. Missing is a proof of (K) for sets without long edges (in a counterexample to N223: with the halo of item 2); I see no way to get it.

## N100: boundary uniqueness in Lipschitz domains (Lin; "modified Bers conjecture")

*Open item.* Let d ≥ 3, Ω ⊂ R^d Lipschitz with a large constant, h bounded harmonic, h = 0 on an open U ⊂ ∂Ω, ∇h = 0 on E ⊂ U with σ(E) > 0; is h ≡ 0 if ∂Ω is not flat (slope ≤ τ₀) near the points of E?

*Theorems that would imply it.* (1) For every such h, liminf_{r→0} of the doubling ratio is finite at σ-a.e. point of U (blow-up at points of differentiability then gives a half-space and a contradiction; this is how Adolfsson–Escauriaza, Lemma 0.2, and Tolsa argue). (2) A uniqueness theorem for operators div A(x)∇ in the half-space with coefficients independent of t (the graph domain after flattening). (3) Uniqueness of the bounded Robin coefficient, or the bang-bang property of extremal boundary controls, in Lipschitz domains (inverse problems, control theory). (4) A Bourgain–Wolff type example built on a rough Lipschitz graph would refute it.

*Searched.* Boundary unique continuation with chord-arc domains, normal in VMO, Reifenberg flat domains, t-independent coefficients; infinite order of vanishing at almost every boundary point; equality of harmonic measure densities for two poles on a set of positive measure; inverse Robin problem; bang-bang principle; Russian: Landis, Mergelyan, Lavrentiev, Yarmukhamedov (Carleman functions; only smooth pieces of the boundary or cones). The 23 newest arXiv entries on boundary unique continuation were read by title.

*Opened.*
- C. Jeznach, X. Tolsa, "Boundary singular set for harmonic functions in C¹ domains", arXiv:2612.42592v1 (26 December 2026; not on the sheet): for C¹ domains the points of infinite order have Minkowski dimension ≤ n−2 on compact sets. Introduction: "The corresponding result for large-constant Lipschitz graphs remains open". This is the newest confirmation that the item is open.
- L. Baratchart, L. Bourgeois, J. Leblond, J. Funct. Anal. 270 (2016), 2508–2542 (arXiv:1412.3283v2): inverse Robin problem in Lipschitz domains; positive result only for n = 2 (Theorem 4.2); for n ≥ 3 a counterexample from Bourgain–Wolff without an open zero set, and the open question whether u = ∂_n u = 0 on a set of positive measure is possible with ∂_n u/u bounded and ≥ 0 nearby (Remark 4.1).
- W. Wang, "A remark on gradients of harmonic functions", Rev. Mat. Iberoam. 11 (1995): examples of Bourgain–Wolff type in every C^{1,s} domain; the last remark says that the method does not work for C¹ or Lipschitz domains. No zero set that is open.
- L. Escauriaza, "The modified Bers conjecture" (1997), and C. Kenig, Z. Zhao, La Matematica (2026): same state.

*Missing credit (abstract on the publisher's page read, text not seen).* For domains with C^∞ boundary the statement is older than Lin 1991: E. J. P. G. Schmidt, N. Weck, "On the boundary behavior of solutions to elliptic and parabolic equations — with applications to boundary control for parabolic equations", SIAM J. Control Optim. 16 (1978), 593–598: solutions of second order elliptic equations with C^∞ coefficients "cannot vanish together with their normal derivatives on subsets of the boundary having positive measure". C. Kenig and Z. Zhao name this paper as the origin of the question (Arch. Ration. Mech. Anal. 245 (2022), 1–88, introduction, read).

*A special class with arbitrary Lipschitz constant (own derivation from classical theorems; needs a second check; not on the sheet, not found in the literature).* **The conjecture holds for all Lipschitz domains of revolution:** Ω = {x = (x',x_d): (|x'|,x_d) ∈ G}, x' ∈ ℝ^{d−1}, d ≥ 3, G ⊂ (0,∞)×ℝ a planar Lipschitz domain (locally the graph may have any slope and need not be flat anywhere), U = {(|x'|,x_d) ∈ Γ} with an open arc Γ ⊂ ∂G away from the axis, h bounded harmonic in Ω near U, not necessarily symmetric, h = 0 on U, ∇h = 0 on E ⊂ U, σ(E) > 0; then h ≡ 0.
 *Proof.* (1) The rotation fields X commute with Δ and are tangent to U. Caccioppoli's inequality on a sequence of invariant sets gives ‖X^αh‖_{L²} ≤ (C|α|)^{|α|}, and Rellich's identity in Lipschitz domains gives the same bounds for ∂_ν(X^αh) in L²(U'), where U' is the part of U over an arc Γ' ⋐ Γ. So for almost every p ∈ Γ' the function θ ↦ ∂_νh(p,θ) is real-analytic on S^{d−2}. As σ is a product measure up to a density, there is E' ⊂ Γ' of positive length such that ∂_νh(p,·) vanishes on a set of positive measure, hence identically, for p ∈ E'.
 (2) Expand h = Σ f_j(ρ,z)Y_j(θ) in spherical harmonics. Then f_ρρ + f_zz + ((d−2)/ρ)f_ρ − (c_j/ρ²)f = 0 for f = f_j, f = 0 on Γ, and ∇f has non-tangential limit 0 at almost all points of E' (dominated convergence; N(∇h) ∈ L²).
 (3) Near a density point of E' take a positive solution φ of the same equation, λ = ρ^{(d−2)/2}φ, F = λ∂_ζ(f/φ), ζ = ρ+iz. From div(λ²∇(f/φ)) = 0 one gets ∂F/∂ζ̄ = −(∂_ζλ/λ)F̄, so F = e^S H with S bounded, H holomorphic (similarity principle of Bers and Vekua). H has non-tangential limit 0 on a set of positive length, so H ≡ 0 (Privalov), f = cφ, c = 0. So all f_j vanish. ∎
 The same proof works for domains {(|x'|,|x''|) ∈ G}, x' ∈ ℝ^{d_1}, x'' ∈ ℝ^{d_2}, d_1+d_2 = d, away from the axes, and (with Fourier series) for G×ℝ^{d−2} and h periodic along ℝ^{d−2}. It uses that U is a union of whole orbits. For the local cylinder Γ×(−1,1), d = 3, step (1) and an iteration in strips of analyticity in x_3 only give |h| ≤ e^{−c/r} at distance r from almost every point of E' (sketch only), which is not enough. So nothing follows for general domains.

*Verdict.* NOTHING in the literature; one special class derived.

## N017: two-weight characterization for Calderón–Zygmund operators

*Open item.* (a) p = 2: a necessary and sufficient condition for one Riesz transform R_1(·σ): L²(σ) → L²(ω), n ≥ 2, and arbitrary measures; (b) p ≠ 2: a criterion for operators other than the vector of Riesz transforms; (c) an analogue of the Cotlar–Sadosky (Helson–Szegő type) two-weight criterion for an operator other than the Hilbert transform.

*Theorems that would imply it.* (1) Lifting theorems for generalized Toeplitz kernels in scattering systems with several evolution groups (operator theory; Arocena, Cotlar, Sadosky, Domínguez). (2) Factorization of operators through weighted L² (Maurey, Rubio de Francia): it reduces L^p to families of L² inequalities. (3) A Helson–Szegő theorem for the Clifford–Cauchy transform (Clifford analysis). (4) Two-weight theorems for one Riesz transform from the geometry of measures (reflectionless measures).

*Opened.*
- C. Sadosky, "Liftings of kernels shift-invariant in scattering systems", in: Holomorphic Spaces, MSRI Publ. 33 (1998), Theorem 1.4 (two measures, Hilbert transform on T) and Theorem 3.5: the product Hilbert transform H_xH_y on T² is bounded in L²(w) if and only if log w = u_1 + H_x v_1 = u_2 + H_y v_2 with u_i, v_i bounded and ‖v_i‖_∞ < π/2. Text after Theorem 3.5: "For the details of the proof see [C-S 1990b], where a general result is also given for two weights, and for H acting in L^p(ω), p ≠ 2".
- *Missing credit for (c): pairs of weights for the double Hilbert transform.* M. Cotlar, C. Sadosky, "Two-parameter lifting theorems and double Hilbert transforms in commutative and non-commutative settings", J. Math. Anal. Appl. 150 (1990), 439–480 (abstract on the publisher's page read, text not seen): "the GBT gives characterizations of the weights for which this operator is continuous. In the case of the torus, this includes characterizations of pairs of weights for the double Hilbert transform" (GBT = generalized Bochner theorem). M. Cotlar, C. Sadosky, "The Helson–Szegő theorem in L^p of the bidimensional torus", Contemp. Math. 107 (1990), 19–37 (text not seen; its one-weight L^p theorem on T² is stated in C. Sadosky, "The Hilbert transform and scattering", Rev. Un. Mat. Argentina 49 (2008), 133–142, Section 10, read). So an analogue for an operator other than H exists. But H_xH_y is a product operator, not a Calderón–Zygmund operator of the plane; (c) stays open in the sense of the source.
- One weight: J. Garnett, P. Jones, "The distance in BMO to L^∞", Ann. of Math. 108 (1978), Corollary 1.2, call their result a higher-dimensional Helson–Szegő theorem: e^f ∈ A_2(Rⁿ) if and only if f = g_0 + Σ R_j g_j with Σ‖g_j‖_∞ below a constant (two different constants for the two directions). It is quoted so in arXiv:2304.08606, Proposition 7.1. No two-weight form.
- p ≠ 2: J. L. Rubio de Francia, Math. Nachr. 133 (1987), 197–209 (see the lecture notes of J. García-Cuerva, Teubner-Texte Math. (1990), Theorem 3.3, read). For 2 < p < ∞ and linear T: T(·σ): L^p(σ) → L^p(ω) is bounded if and only if for every g ≥ 0 in L^{(p/2)'}(ω) there is G ≥ 0 in L^{(p/2)'}(σ), ‖G‖ ≤ C‖g‖, with ∫|T(fσ)|² g dω ≤ C∫|f|² G dσ. So every criterion for p = 2 and all pairs of measures gives one for all p, but with an unknown G; this is not a condition of Muckenhoupt or Sawyer type. NEAR MISS (also contains the L^p form of Cotlar–Sadosky 1983 for the Hilbert transform).
- M. Domínguez, Integral Equations Operator Theory 40 (2001), 212–230: Helson–Szegő theorem on compact groups with ordered dual (conjugate function of the order only).
- D. Cruz-Uribe, C. Pérez, Ann. Sc. Norm. Super. Pisa 1 (2002), 821–849: "their results do not extend to higher dimensions or more general operators".
- For one Riesz transform and arbitrary measures nothing was found beyond the papers on the sheet.

*Small complement for (a) (own example, checked by me; the sheet has such an example only for a special kernel, Theorem "unconditional" (iv)).* For one Riesz transform the two local tests on indicators, the constant 𝒯 of the sheet, do not suffice. Let n ≥ 2, k(x,y) = (x_1−y_1)|x−y|^{−n−1}, and m ∈ ℤ^{n−1}: σ = δ_{e_1} + Σ_m δ_{(0,m+½)}, w = Σ_m (1+|m|)^{n+3}δ_{(0,m)} (½ in every coordinate; no common atoms). As k(x,y) = 0 for x_1 = y_1, only the atom e_1 of σ acts, |T(1_{e_1}σ)(0,m)| = (1+|m|²)^{−(n+1)/2}, and N² ≥ Σ_m (1+|m|)^{n+3}(1+|m|²)^{−n−1} ≍ Σ_m (1+|m|)^{−(n−1)} = ∞. Let Q ∋ e_1 be a cube of side R that meets {x_1 = 0} (other cubes give 0). Then ∫_Q|T1_Q|²dw ≤ C(1+log R) ≤ Cσ(Q), because σ(Q) ≥ 1 + c(R−2)_+^{n−1}; and ∫_Q|T'1_Q|²dσ ≤ (Σ_{|m|≤CR}(1+|m|)²)² ≤ CR^{2n+2} ≤ Cw(Q). So 𝒯 < ∞. (Tests with output in all of ℝⁿ, the constants 𝓑_d of the sheet, detect the atom; whether they characterize boundedness for one Riesz transform stays open.)

*Verdict.* NOTHING for (a) and (b); one missing credit for (c).

## N019: bumps for general measures

*Open item (sheet, "What is missing", (2)).* Is there a bump β_Q(σ) ≥ ⟨σ⟩_Q = σ(Q)/|Q|, computed from one measure on one cube, such that sup_Q β_Q(μ)β_Q(ν) < ∞ is necessary and sufficient for the boundedness of all Calderón–Zygmund operators T_μ: L²(μ) → L²(ν)? ("We know neither such a bump nor a proof that there is none.")

*Theorems of other fields that I compared.* (1) Trace inequalities and Schrödinger operators with measure potentials (Adams, Maz'ya, Kerman–Sawyer, Maz'ya–Verbitsky): size conditions on single balls are sufficient, criteria need sums over all subcubes. (2) Chang–Wilson–Wolff 1985: the Dini-type bump. (3) Nazarov's example: the A_2 condition with two Poisson tails is not sufficient (weights; quoted in Lacey's Primer, arXiv:1304.5004). (4) Wolff potentials for positive dyadic operators (Cascante–Ortega–Verbitsky, Tanaka).

**ANSWER TO THE OPEN ITEM: NO, there is none (own derivation, elementary, suggested by (3); not found in the literature; needs a second check).**

**Statement.** For every cube Q ⊂ Rⁿ, n ≥ 1, let β_Q, γ_Q be *arbitrary* functions of a locally finite measure, with values in [0,∞] and β_Q(σ), γ_Q(σ) ≥ ⟨σ⟩_Q. (No locality, no invariance, no monotonicity; tails are allowed.) Suppose that sup_Q β_Q(μ)γ_Q(ν) < ∞ whenever μ, ν have no common atoms and all T_μ are bounded. Then there are μ, ν without common atoms with sup_Q β_Q(μ)γ_Q(ν) < ∞ for which R_n(·μ) (the Hilbert transform if n = 1) is not bounded from L²(μ) to L²(ν). So a necessary condition of this form is never sufficient. The same is true for sup_Q [β_Q(μ)⟨ν⟩_Q + ⟨μ⟩_Q γ_Q(ν)].

*Step 1 (the pair must have these properties).* Put P_Q(σ) = |Q|∫(ℓ(Q)+|x−c_Q|)^{−2n}dσ(x) ≥ c⟨σ⟩_Q. Let μ, ν be finite measures without common atoms, F = supp μ ∪ supp ν, and suppose
 (a) every cube Q contains a point a with dist(a,F) ≥ cℓ(Q); (b) P_Q(μ)P_Q(ν) ≤ C for all Q; (c) R_nμ ∉ L²(ν) (n = 1: Hμ ∉ L²(ν)).
By (c) the operator is unbounded (f = 1). Suppose that sup_Q β_Q(μ)γ_Q(ν) = ∞. By (b) there are cubes Q_k, k = 1, 2, …, for which (β_{Q_k}(μ)/P_{Q_k}(μ))·(γ_{Q_k}(ν)/P_{Q_k}(ν)) ≥ k⁸, so (subsequence) β_{Q_k}(μ) ≥ k⁴P_{Q_k}(μ) for all k, or the same for γ and ν. In the first case let a_k ∈ Q_k be the point from (a), t_k = k^{−2}|Q_k|/P_{Q_k}(μ) and ν' = Σ_k t_kδ_{a_k}. For every kernel with |K(x,y)| ≤ C_K|x−y|^{−n}
 ∬|K(x,y)|²dμ(y)dν'(x) ≤ C_K² Σ_k t_k∫|a_k−y|^{−2n}dμ(y) ≤ C Σ_k t_kP_{Q_k}(μ)/|Q_k| = CΣ_k k^{−2} < ∞,
because |a_k−y| ≥ c'(ℓ(Q_k)+|y−c_{Q_k}|) on F. So all T_μ are bounded from L²(μ) to L²(ν') (they are Hilbert–Schmidt), μ and ν' have no common atoms, ν' is locally finite, but β_{Q_k}(μ)γ_{Q_k}(ν') ≥ β_{Q_k}(μ)t_k/|Q_k| ≥ k². This contradicts the necessity. In the second case use μ' = Σ_k t_kδ_{a_k}, t_k = k^{−2}|Q_k|/P_{Q_k}(ν), and the pair (μ',ν). ∎

*Step 2 (example, n ≥ 2).* μ = (n−1)-dimensional Lebesgue measure on E = [0,1]^{n−1}×{0}; ν = Σ_{k≥1}Σ_I 2^{−k(n+1)}δ_{(c_I,2^{−k})}, I the dyadic subcubes of [0,1]^{n−1} of side 2^{−k}, c_I the centre of I.
(a) Let Q have side ℓ. If a quarter of its height is below 0, take a at height −ℓ/4. Otherwise the atoms at heights ≥ ℓ/4 in Q lie at ≤ C heights with horizontal distances ≥ ℓ/4 at each height; there are ≤ C(n) of them, and some point of Q at height ≥ 3ℓ/8 has distance ≥ c(n)ℓ from F.
(b) Let h be the height of c_Q, d = max(ℓ,|h|). Then P_Q(μ) ≤ C|Q|d^{−n−1}. For r ≥ |h|/2: ν(B(c_Q,r)) ≤ CΣ_{2^{−k}≤3r}(r2^k)^{n−1}2^{−k(n+1)} ≤ Cr^{n+1}; if ℓ < |h|, then B(c_Q,|h|/2) contains ≤ C atoms, of mass ≤ C|h|^{n+1}. So P_Q(ν) ≤ C|Q|(d^{1−n} + 1_{ℓ<|h|}|h|^{n+1}ℓ^{−2n}) (here n ≥ 2 is used), and the product is ≤ C.
(c) R_nμ(c_I,2^{−k}) = c_n∫_E 2^{−k}(|c_I−y|²+4^{−k})^{−(n+1)/2}dy ≥ c2^k, so ∫|R_nμ|²dν ≥ cΣ_k 2^{k(n−1)}·4^k·2^{−k(n+1)} = cΣ_k 1 = ∞.

*Step 2' (example, n = 1).* Cantor set E ⊂ [0,1] with 2^k intervals I of length δ^k in generation k (the two children at the ends of I), δ = 1/100; μ(I) = 2^{−k}; g_I = the point of the gap of I at distance δ^{k+1} from the left child; ν = Σ_kΣ_I 2^kδ^{2k}δ_{g_I}. (a) by self-similarity. (c) At g_I the left child contributes ≥ 2^{−k−2}δ^{−k−1} to Hμ, all other parts of E together ≤ (1+4δ)2^{−k}δ^{−k} in absolute value; so |Hμ(g_I)| ≥ c(2δ)^{−k} and ∫|Hμ|²dν ≥ cΣ_k 4^kδ^{2k}(2δ)^{−2k} = ∞. (b) Let d = max(ℓ,dist(c_Q,E)) ∈ [δ^{k+1},δ^k). For r ≥ d, r ∈ [δ^{j+1},δ^j): μ(B(c_Q,r)) ≤ 2^{−j}, ν(B(c_Q,r)) ≤ C2^jδ^{2j}. So P_Q(μ) ≤ Cℓδ^{−2k}2^{−k}, P_Q(ν) ≤ Cℓ2^k + 1_{ℓ<d}Cℓ^{−1}2^kδ^{2k}, and the product is ≤ C (d ≥ 1 is trivial).

*Nearest published statement (read; not on the sheet).* L. Slavíková, "On the necessity of bump conditions for the two-weighted maximal inequality", Proc. Amer. Math. Soc. 145 (2017), no. 1, 109–118 (arXiv:1509.08958), Theorem 1.2: there is a pair of weights for which the maximal operator M is bounded from L^p(v) to L^p(w), but no Banach function space X satisfies both the bump condition of Pérez with X and the local condition on M_{X'} which makes it sufficient. That is a statement for M, for weights, and for bumps given by function norms; it does not contain the answer above.

*What remains of the item:* a natural sufficient condition for one cube at a time that is weaker than those on the sheet. In a criterion, sums over subcubes (testing, Carleson conditions) cannot be avoided.

*Earlier analogue of the exact Dini condition in the supplement of the sheet (credit line).* S.-Y. A. Chang, J. M. Wilson, T. H. Wolff, "Some weighted norm inequalities concerning the Schrödinger operators", Comment. Math. Helv. 60 (1985), 217–246: ∫V|u|² ≤ C∫|∇u|² holds if sup_B |B|^{2/n−1}∫_B V φ(V(diam B)²)dx < ∞ with φ increasing and ∫_1^∞ dτ/(τφ(τ)) < ∞, and this integral condition is sharp (quoted from V. Maz'ya, "Analytic criteria in the qualitative spectral analysis of the Schrödinger operator", (33)–(34); original not opened).

*Also read:* H. Hänninen, T. Hytönen, K. Li (arXiv:1412.2593), Theorems 1.2–1.5; Y. Zhou, arXiv:2604.17733 (Kerman–Sawyer trace theorem); S. Kakaroumpas, arXiv:1908.02867. None contains a one-cube criterion.

## N028: information lost when singular integrals are replaced by sparse operators

*Open item.* The question of the source is a programme. Precise open points of the sheet: (a) one operator and one weight for non-homogeneous kernels and for p = 1; (b) is ‖sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q‖_{L¹(Rⁿ)} ≤ C Σ_{i,j}‖(R_j^{(i)})^{*2}[f,g]‖_{L¹(Rⁿ)} for all f, g ≥ 0 (bilinear Riesz transforms)? (c) a description of the pairs of weights for which all operators with T1 = T*1 = 0 are bounded.

*Theorems that would decide a point.* (1) A converse of sparse domination: weighted bounds imply sparse form bounds. (2) A characterization of H¹-type maximal functions by bilinear Riesz transforms for non-negative functions (bilinear Hardy spaces, compensated compactness; converse of the L log L theorem of Stein). (3) A two-weight theorem for all cancellative Haar shifts with polynomial growth in the complexity (gives (c) by the representation theorem).

*Searched.* Converse of sparse domination, lower bounds, singular against positive operators; bilinear Riesz transforms in L¹ for f, g ≥ 0; two-weight theorems for all martingale transforms or cancellative shifts; the 43 arXiv entries on sparse domination with "converse, necessary, sharpness, cancellation" (titles read).

*Opened.*
- D. Rule, "Rubio de Francia's extrapolation theorem and sparse bounds", arXiv:2608.22988v2 (August 2026; abstract read, not on the sheet, but known to the project's audits): for sub-additive operators weighted bounds for all A_p weights, with any control by the characteristic, imply sparse *form* bounds. In the language of the source: weighted bounds for the whole class of weights contain the same information as sparse forms, up to the exponents. Optional credit line; it does not touch (a)–(c), where one weight or one pair is fixed.
- G. Mnatsakanyan, arXiv:2112.02358 (strong-sparse operators, sharp powers 3/2 and 2): positive operators larger than the sparse ones; not relevant for the loss.
- L. Grafakos, papers on bilinear Hardy space estimates: upper bounds L^p × L^q → H^r only; no lower bound as in (b). For f, g ∈ L²: the left side of (b) is ≤ C‖f‖_2‖g‖_2; no converse for non-negative functions was found.
- F. Nazarov, S. Treil, A. Volberg 1999 (martingale transforms on the line) stays the only criterion of type (c).

*Verdict.* NOTHING. (In a fair reading nothing is missing, as in the reverse audit.)

## N027: Bellman function of the weighted weak-type estimate

*Open item.* Find in closed form the function 𝐁_Q(x_1,…,x_5) (largest weighted measure of {ψ ≥ 0} for ψ subordinate to φ, dyadic A_1 weights with constant ≤ Q) and the constant C(Q) for given Q. (Order Q log Q and leading constant 4/(8−e) are known.)

*Theorems that would imply it.* (1) An explicit solution of a stochastic control problem: a two-dimensional martingale and a weight martingale with controlled running infimum, target {ψ ≥ 0} (singular control, HJB / Monge–Ampère). (2) Sharp weighted weak-type constants for differentially subordinate martingales with continuous paths (Burkholder, Bañuelos, Osękowski). (3) A general theory of minimal diagonally concave functions with 3 more linear variables (St. Petersburg school: Vasyunin, Zatitskii, Stolyarov, Ivanisvili).

*Opened or checked.*
- All 36 papers of A. Osękowski with "weight" in the title (zbMATH). Exact constants are known only for maximal operators, positive "shift" operators (Integral Equations Operator Theory 93 (2021), Paper 4: L^p norms of A_α^r with Carleson sequences, for A_p, p > 1), fractional maximal operators; for martingale transforms with A_1 weights only orders: L^{1,∞}: c[W] log(1+[W]) (Mathematika 63 (2017), Theorem 1.2, on the sheet), L¹(W) bound by [W]‖X*‖ with constant 5+2 ln(3/2), "not sharp" (paper "max_A1" on the author's page), L^∞ → L^{p,∞}(W): c_p [W] (Bull. Pol. Acad. Sci. Math. 65 (2017), 165–175).
- V. I. Vasyunin, P. B. Zatitskii, "Some extremal problems for martingale transforms. I", Zap. Nauchn. Sem. POMI 527 (2023), 5–53 (arXiv:2401.00053): theory of minimal diagonally concave functions on a strip in the plane; no weights.
- V. Vasyunin's student work on A_1 weights (SPbU 2018, hdl 11701/13324): Bellman functions of two variables ⟨f(w)⟩ with inf w; no martingale transform.
- Stochastic control with running infimum (arXiv:2501.17577 and the papers on lifetime ruin): explicit solutions only for one-dimensional diffusions.

*Verdict.* NOTHING.

## N033: the constant c in 𝔹 = cΦ on [√3,∞)

*Open item.* 𝔹(x) = sup P{Σ v_i ε_i ≥ x} over predictable v_i = v_i(ε_1,…,ε_{i−1}) with Σ v_i² ≤ 1; find c = 𝔹(√3)/Φ(√3) exactly (numerically 1.286112…).

*Same problem in other languages.* (1) Tails of conditionally symmetric (dyadic) martingales with ‖S(f)‖_∞ ≤ 1 (Burkholder, Davis, Wang, Hitczenko, Pinelis, Osękowski). (2) Price of a digital option against an adversary with a budget for the realized variance and symmetric jumps (minimax hedging, online learning). (3) Rademacher–Gaussian comparison with adaptive coefficients (Pinelis, Bobkov, Bentkus, Dzindzalieta, Zhubr; martingale form of Tomaszewski's problem). (4) Gambling theory: symmetric bets with a total variance allowance, maximal probability of reaching a goal (Dubins, Savage, Gilat, Sudderth).

*Opened.*
- D. Dzindzalieta, "An exact bound for tail probabilities for a class of conditionally symmetric bounded martingales", Liet. Mat. Rink. 46 (2006), spec. iss., 433–438: sup P{M_n ≥ x} is found exactly for conditionally symmetric differences with |X_k| ≤ 1 and n steps (random walk stopped at x). The constraint is on each step, not on the sum of the squares. NEAR MISS. (Without symmetry: arXiv:1305.6735.)
- D. Gilat, W. D. Sudderth, "Generalized Kolmogorov inequalities for martingales", Z. Wahrsch. Verw. Gebiete 36 (1976), 67–73, section "A gambling problem" (read; not on the sheet): the same game with *arbitrary* fair bets, "total variance-allowance" c and distance x to the goal: the largest probability of reaching the goal is c/(x²+c), by one bold bet. NEAR MISS: the bets of the sheet are symmetric (±v_i), and then one bet gives only ½; symmetric bets are not treated.
- D. Dzindzalieta, thesis "Tight Bernoulli tail probability bounds" (Vilnius 2014), Chapter 3 (constant coefficients, constant c_*; A. V. Zhubr's counterexample to equal coefficients), Chapter 5 (martingales with |X_k| ≤ 1): coefficients that depend on the past with Σ v_i² ≤ 1 are not treated.
- A. Osękowski, "Weak type inequalities for conditionally symmetric martingales", Statist. Probab. Lett. 80 (2010), 2009–2013: best constants in ‖f‖_{p,∞} ≤ C_p‖S(f)‖_p for 1 ≤ p ≤ 2, attained by dyadic martingales; "our approach works only for 1 ≤ p ≤ 2". The problem of the sheet is the limiting case S(f) ∈ L^∞ of the tail problem; it is not covered. NEAR MISS. (Also "Sharp ratio inequalities for a conditionally symmetric martingale", Bull. Pol. Acad. Sci. Math. 58 (2010), 65–77; not a tail problem.)
- I. Pinelis, Ann. Probab. 22 (1994) (arXiv:1208.2200), Theorem 3.6, and P. Hitczenko 1990: P{f* ≥ r} ≤ 2exp(−r²/2) if ‖S(f)‖_∞ ≤ 1 and f is conditionally symmetric. Sharp exponent, no sharp constant (credit for the maximal form).
- D. Stolyarov and others (Math. Z. 2022, on the sheet): without symmetry the tail is exponential, with the sharp constant e/2.
- J. Abernethy, P. Bartlett, R. Frongillo, A. Wibisono, "How to hedge an option against an adversary", NIPS 2013: total variance budget; convex payoff, and the jumps tend to 0 (limit = Black–Scholes). P. Bernhard and others (digital options in the interval model) use other constraints. "Self-normalized martingales …", arXiv:2605.01628: dyadic martingales, ratio S/V, no exact tail.
- No paper with an exact 𝔹 or c; the word search in Russian (Zhubr) gives only constant coefficients.

*Verdict.* NOTHING. Optional credit lines: Gilat–Sudderth 1976 (oldest version of the game), Dzindzalieta 2006, Osękowski 2010.

## N034: 𝔹 on (1,√3)

*Open item.* A formula for 𝔹(x), 1 < x < √3, or a description of the extremal splittings. Same searches and same papers as for N033. For the related game with |X_k| ≤ 1 (Dzindzalieta 2006) the extremal strategy is explicit and self-similar, with a dyadic recursion for the values, as for 𝔹 on [0,1]; for the constraint Σ v_i² ≤ 1 nothing is in print between 1 and √3.

*Verdict.* NOTHING.

## N082: is the map h in F = φ·(U∘h) bi-Lipschitz?

*Open item.* For every L is there one solution F of ΔF + qF = 0 in 𝔻 such that for no positive solution φ and no homeomorphism h, L-bi-Lipschitz on ½𝔻, F = φ·(U∘h) with U harmonic; or does a good pair (φ,h) with L = C(‖q‖) exist for every F? (For φ given before F the answer is no, by the sheet.)

*Theorems that would decide it.* (1) Bi-Lipschitz solvability of the Beltrami equation with μ = k(z)·f̄/f, f = 2∂_z u (a coefficient of Teichmüller type with slowly varying k). (2) Classification of functions of two variables up to bi-Lipschitz right equivalence u = U∘h (singularity theory). (3) The quasiconformal Jacobian problem (Bonk–Heinonen–Saksman): among all admissible h one with Jacobian ≍ 1. (4) A geometric invariant of nodal sets: a nodal set of F that is not the L-bi-Lipschitz image of a nodal set of a harmonic function would exclude all φ at once.

*Searched.* Bi-Lipschitz solutions of the Beltrami equation; Teichmüller maps and Lipschitz constants; pseudoharmonic functions, level curves (Kaplan, Boothby, Morse); representation of solutions "u = harmonic ∘ homeomorphism" with C¹ or Lipschitz maps; moduli of bi-Lipschitz equivalence; σ-harmonic mappings (Alessandrini–Nesi).

*Opened.*
- J.-P. Henry, A. Parusiński, "Invariants of bi-Lipschitz equivalence of real analytic functions", Banach Center Publ. 65 (2004), 67–75, and "Existence of moduli …", Compositio Math. 136 (2003): germs f_t = x³ − 3txy⁴ + y⁶, t > 0, are pairwise not equivalent by a bi-Lipschitz h (f_t = f_{t'}∘h). So f = U∘h with bi-Lipschitz h is a real restriction in general. But for solutions of ΔF + qF = 0 the leading part at every point is a harmonic polynomial with an isolated critical point, u is C¹-equivalent to it, and the invariants of one germ are trivial; only clusters of critical points at many scales matter. NEAR MISS: the method (ratios of critical values along tangent arcs, |z||∇f| ≍ |f|) could give a quantitative invariant, but no statement for harmonic functions is in print.
- J. Mateu, J. Orobitg, J. Verdera, J. Math. Pures Appl. 91 (2009), 402–431: μ = Σ μ_jχ_{Ω_j}, Ω_j of class C^{1+ε}, μ_j Hölder on Ω_j, gives a bi-Lipschitz map; the constant depends on the domains and on the Hölder norms. J. Gill, S. Rohde (arXiv:1302.3899): the same with corners. The phase f̄/f is not Hölder near the zeros of f, and the number of zeros is unbounded: hypotheses fail. The first paper says that a characterization of the μ with bi-Lipschitz solutions "is hopeless".
- G. Alessandrini, V. Nesi (arXiv:1810.03003) and earlier papers: representation u = U∘χ with χ quasiconformal only.
- V. Gutlyanskiĭ, O. Nesmelova, V. Ryazanov, J. Math. Sci. 229 (2018): factorization u = T∘ω for div(A∇u) = f(u), ω only quasiconformal (abstract read).
- A. Enciso, D. Peralta-Salas (arXiv:1007.5181; EMS survey "Topological monsters"): level sets of solutions, single components, no factorization of the function.

*Verdict.* NOTHING.

## N084: volume of the positivity set

*Open item.* (b) for smooth metrics that are not real-analytic, n ≥ 3: is Vol({f_λ>0}∩D) ≥ a(log λ)^{1−n}Vol(D) for all balls D with {f_λ>0}∩½D ≠ ∅? Best known: λ^{−(n−1)/2} (Mangoubi 2008). ((a) is solved.)

*Theorems that would imply it.* (1) For solutions of elliptic equations with smooth coefficients and doubling index N most cubes of side 1/N have bounded doubling (Donnelly–Fefferman for analytic coefficients; for smooth ones the same step would give Yau's upper bound). (2) A growth lemma of Landis type for the whole set {u>0} at many scales. (3) Lower bounds for the number of zeros in small cubes (Logunov, Logunov–Malinnikova) with control of the sign. (4) The Remez inequality (resolved conjecture of Landis) combined with the growth lemma.

*Searched.* Logunov–Nazarov on the sign of eigenfunctions (still "to appear" in Muirhead–Wigman, May 2026, and quoted there for surfaces only), positivity sets and doubling index, local asymmetry in dimension ≥ 3, inner radius, growth lemma; the 54 works that cite Mangoubi 2008 (titles; the new ones, arXiv:2608.01345 and 2603.10602, are on the inner radius).

*Opened.*
- S. Chanillo, A. Logunov, E. Malinnikova, D. Mangoubi, "Local version of Courant's nodal domain theorem", J. Differential Geom. (2024), Theorem 1.2 (read; not on the sheet): for C¹ metrics every connected component Ω of B_{2r}∖{u=0} that meets B_r satisfies |Ω| ≥ c·min(λ^{−n/2}, rⁿ/(√λ log λ)^{n−1}). For balls of radius ≤ λ^{−1/2} this is the power of Mangoubi with one more factor (log λ)^{1−n}, but for *each single component* and for smooth metrics (Mangoubi 2010 needs real-analytic ones). For the union of the components it is not better. NEAR MISS, and a credit that the sheet should have.
- D. Mangoubi, Comm. PDE 33 (2008), Theorem 1.2 (Carleman's method): the bound for the union. B. Georgiev, M. Mukherjee, arXiv:1608.05344 ("smooth setting"): quotes it, no improvement of the volume; tubular neighbourhoods and opening angles only.
- S. Muirhead, I. Wigman, arXiv:2604.22567, introduction: Logunov–Nazarov extend quasi-symmetry (fixed balls) to smooth closed surfaces; nothing for n ≥ 3.

*Own derivation (not in the literature; proof in the Appendix, needs an independent check).* For every closed smooth manifold, n ≥ 3, the ratio is ≥ a(log λ)^{−C}λ^{−(n−2)/4} (n = 3: λ^{−1/4−o(1)} instead of Mangoubi's λ^{−1}). A half-page argument already gives λ^{−(3n−4)/8}: on a sphere about a zero of w the function has mean zero for the harmonic measure, its frequency spread is ≤ C√N for most radii (frequency function), and Sogge's L^p bounds for spectral clusters give ‖w‖₁ ≥ cN^{−(3n−4)/8}‖w‖₂ there. This is not the conjectured (log λ)^{1−n}. Search for this exponent: L^p norms of clusters with positivity sets, "local asymmetry", asymmetry and Sogge; the only paper with "local asymmetry" of nodal domains on arXiv besides Mangoubi's is the source.

*Verdict.* NOTHING in the literature for (b) with smooth metrics; partial improvement in the Appendix.

## Appendix. N084(b), smooth metrics: a better exponent (own derivation, 29 December 2026; needs an independent check)

**Claim.** Let (Mⁿ,g) be closed and smooth, n ≥ 3. Then Vol({f_λ>0}∩D) ≥ a(log λ)^{−C} λ^{−(n−2)/4} Vol(D) for all balls D with {f_λ>0}∩½D ≠ ∅ (Mangoubi 2008: λ^{−(n−1)/2}). Known inputs only: C. Sogge, J. Funct. Anal. 77 (1988), 123–138 (L^p norms of spectral clusters), the frequency function, the growth bound of Donnelly–Fefferman (Thm 4.2, smooth metrics).

*Reduction* as on the sheet: w is harmonic for a smooth metric close to the Euclidean one in B₄, w(0) = 0, frequency ≤ N ≍ √λ. To show: |{w>0}∩B₃| ≥ (log N)^{−C}N^{−(n−2)/2}. Balls and spheres S_ρ(y) are geodesic, I_y(ρ) = ∫_{S_ρ(y)}w², 𝒩_y = ∫_{B_ρ(y)}|∇w|²/I_y, V_y = ‖∂_ρw − 𝒩_y w‖²/I_y on S_ρ(y).

*Step 1 (frequency).* I_y'/I_y = 2𝒩_y + (n−1)/ρ + O(ρ) and 𝒩_y' = 2V_y − 𝒩_y/ρ + O(ρ𝒩_y) (Rellich identity for ∇(ρ²/2)). Let ψ be a function with |ψ'| ≤ C, 0 ≤ ψ'' ≤ M, 1/ρ ≤ CM ≤ CL, and let μ be the probability measure with density proportional to J = e^{−2Lψ}I_y on an interval at whose ends J is negligible; suppose 𝒩_y ≤ CL there. Integration by parts of ∫𝒩_y'dμ and of ∫ψ''dμ gives
 ∫V_y dμ + ∫(𝒩_y − Lψ')² dμ ≤ C·M·L. (1)
Call ρ *good* if V_y(ρ) ≤ C₁ML and J(ρ) ≥ L^{−C}max J. Most ρ (in μ) are good, and the density of μ is ≤ C(ML)^{1/2} (it is at most ∫|(log J)'|dμ and (log J)' = 2(𝒩_y−Lψ') + O(M)). Hence the good ρ fill a set of length ≥ c(ML)^{−1/2}.

*Step 2 (Sogge).* Let ρ be good, v = w on S_ρ(y), A = (−Δ_{S_ρ(y)})^{1/2}. The Dirichlet-to-Neumann operator differs from A by an operator of norm ≤ C/ρ, so ‖(A−𝒩_y)v‖ ≤ C(ML)^{1/2}‖v‖: v lives in a frequency window of width (ML)^{1/2} about 𝒩_y ≤ CL. Sum Sogge's bounds for p = 2n/(n−2) = 2(d+1)/(d−1), d = n−1, over unit windows: ‖v‖_p ≤ L^{σ+1/4+o(1)}‖v‖₂ with σ = (n−2)/(2n) (o(1): powers of M and ρ, which will be powers of log N). By Hölder ‖v‖₂ ≤ L^{(3n−4)/8+o(1)}‖v‖₁. If w(y) is negligible against ‖v‖₁, then ∫w dω = w(y) for the harmonic measure ω gives ‖v⁺‖₁ ≥ c‖v‖₁, and by Cauchy–Schwarz
 σ_ρ({w>0, w ≥ L^{−C}max_{S_ρ(y)}|w|}) ≥ L^{−(3n−4)/4−o(1)}. (2)
With y = 0, no weight, and the good radii of [1,2] this is already the bound λ^{−(3n−4)/8} (no logarithms: M = 1, V_0 ≤ CN for most r).

*Step 3 (regular growth).* r𝒩_0(r) is increasing up to a factor e^{O(r²)}, so on [1.5,2] it takes ≤ C log N dyadic values. Either 𝒩_0(1.5) ≤ (log N)^5, and Mangoubi's bound gives (log N)^{−C}, or there are r₀, L ≥ c(log N)^5 and δ = c/log N with L ≤ 𝒩_0 ≤ 2.01L on [r₀−δ,r₀+δ]. Let |w(x₀)| = max_{S_{r₀}}|w|; then log|w(x)/w(x₀)| ≤ C log L + 2.01L(|x|−r₀)⁺ − L(r₀−|x|)⁺. Put R = δ/100, M = 4/R, and let y₀ be the point at distance R from x₀ on the way to 0. For y ∈ B(y₀,R/1000) and α ∈ [1.4,1.6] take ψ_α(ρ) = α(ρ−R) + (M/2)(ρ−R)². On R/2 ≤ ρ ≤ 3R/2 the maximum of J is at |ρ−R| ≤ 0.32R and the end values are smaller by the factor e^{−0.3LR}, LR ≥ c(log N)⁴; w(y) is negligible. So (1) and (2) hold: the set E(y,α) of the points x with w(x) > 0, ρ_y(x) good and w(x) ≥ L^{−C}max_{S_ρ(y)}|w| has
 |E(y,α)| ≥ L^{−(3n−2)/4−o(1)}, and |w(x')| ≤ L^C w(x) exp(L[ψ_α(ρ_y(x'))−ψ_α(ρ_y(x))]) for x ∈ E(y,α), |x'−x| ≤ R/8. (3)

*Step 4 (few parameters for one point).* Fix x and ρ; describe the (y,α) with x ∈ E(y,α), ρ_y(x) = ρ, by the slope p = ψ_α'(ρ)∇ρ_y(x) ∈ T_xM, 0.1 ≤ |p| ≤ 3 (almost parallel directions; the map (y,α) ↦ (ρ,p) has a Jacobian between (log N)^{−C} and (log N)^C). Let P be the set of these p and T a simplex with vertices p₀,…,p_n ∈ P of almost maximal volume, so |P| ≤ C|T|; p̄ its barycentre, h(ζ) = max_j⟨p̄−p_j,ζ⟩ ≥ 0. By (3), log(|w(exp_xζ)|/w(x)) ≤ C log L + L(⟨p̄,ζ⟩ − h(ζ) + CM|ζ|²). Take the centre z at distance s = c/M from x in the direction −p̄, c small. On the spheres about z one has ⟨p̄,ζ⟩ = |p̄|(t + (t²−|ζ|²)/(2s)) + O(|ζ|²), t = ρ_z − s, and the term −|p̄||ζ|²/(2s) absorbs CM|ζ|². With the weight ψ̄ = |p̄|t + C'Mt² this gives |w|e^{−Lψ̄} ≤ L^C w(x)exp(−L(h(ζ)+M|ζ|²+Mt²)). So Steps 1, 2 apply to (z,ψ̄): there is a set of volume ≥ L^{−(3n−2)/4−o(1)} on which |w|e^{−Lψ̄} ≥ L^{−C}w(x), that is, on which h(ζ) ≤ C(log L)/L. As |{h ≤ τ}| = c_nτⁿ/|T|, we get |P| ≤ C|T| ≤ L^{−n+(3n−2)/4+o(1)} = L^{−(n+2)/4+o(1)}.

*Step 5 (Fubini).* |{w>0}| ≥ |∪E(y,α)| ≥ ∫|E(y,α)|dy dα / max_x|{(y,α): x ∈ E(y,α)}| ≥ L^{−(3n−2)/4+(n+2)/4−o(1)} = L^{−(n−2)/2−o(1)}, L ≤ CN, and every o(1) is a power of log N. ∎

*Remarks.* The picture behind it: the L² mass on S_ρ(y) can sit in one wave packet of length N^{−1/2} and width N^{−3/4} (Step 2 is sharp), but then different slopes must use different packets (Step 4, as in the Alexandrov–Bakelman–Pucci estimate). The exclusion of the "staircase" in `targets/local-asymmetry-smooth/NOTE.md`, Section 3, is contained in Step 2. No paper with a better exponent than Mangoubi's for smooth metrics was found.
