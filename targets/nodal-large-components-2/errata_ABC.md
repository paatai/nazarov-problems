Curated by Paata Ivanisvili

# Errata to constructor.md (md5 9fbd7221be1b1054586a8c72ef82f5e0)

Wednesday 30 December 2026. Found by the author in a third reading. All are matters of wording; no statement changes.
1. B.2, proof of Lemma B.6: the annuli lie between the radii ρ/2 and ρ (not ρ−1).
2. B.3, Step 2: in the definition of 𝒴 the point y is taken in ∪B_j ∩ B(z₀,R₁) (this is what Lemma B.6 gives: |x−y| ≤ ρ, x ∈ B₀). So B(y,R₁) ⊂ D.
3. B.6, contacts: the condition on crossing components is imposed for the ring B(z,1)∖B(z,3r_*) (centre z, not x); it fails only on a negligible event for all z ∈ Λ_* with |z−x| ≤ r_*/10 (Lemma B.3(c); under μ_x at least 2A₀−2 modes at z are non-degenerate).
4. B.7, definition of 𝓛(f′,w′): "z is touched by w′" means here that w′ meets B(z,3r_*) (nodal lines move by ≤ r_*/10 in the rings), and "B(z,1) is harmful of order 3" means that the saddle x of χ can be taken in B(z,½). The rest of the proof of Lemma B.12 uses exactly these radii (B(q,4r_*), B(q,8r_*)).
5. B.7, displacement of nodal lines along ψ_τ far from the contacts: outside NC_{b₊} the speed is ≤ a″/b₊ ≤ R^{−1/2}; the clusters of NC_{b₊} have diameter ≤ r_*/3 and, for the type of the structure, distances ≥ S/2 > R^{−1/2}. So a point of a nodal line moves by ≤ r_* between two critical zeros. This is what "up to displacements" means there.
6. Claims table: simulation for n = 32: 15.1 ± 0.6 (60 samples; in 4 of them the count was even, which shows that the grid was too coarse there), n = 64: 21.6 ± 1.4 (16 samples); 1.1·n^{3/4} = 14.8 and 24.9.
7. Part A, relation to known work (added after a literature search). Let ℓ*(f) be the level at which T(f−ℓ) changes its sign; then L_n = (2π)^{1/2}p(0), where p is the density of ℓ*(f). Variance bounds C/log for such thresholds are known: Rivera (Electron. J. Probab. 26 (2021), Theorem 2.2, on tori), Muirhead–Rivera–Vanneuville (arXiv:2010.11770: sharp thresholds are equivalent to the delocalisation of the threshold location), both after Chatterjee and Talagrand. The tool in A.2 (hypercontractivity and a delocalised pivotal point) is the same. The lower bound for the density at the point 0, that is L_n ≥ c(log n)^{1/2}, does not follow from a variance bound; it was not found in these papers.

