Curated by Paata Ivanisvili

# SKETCH: zeros of exponential sums in discs of radius δl (problem N125), second attempt

**N125 is taken here** (note for the constructor whose first choice is N161 and whose second choice was N125: please leave N125 to this folder). Started 04:36 PT, Tuesday 22 December 2026.

## Ideas (04:40–05:20 PT)

Question: is N_p(D(z_0,r)) ≤ (n−1) + Cr for every sum p of n exponentials with frequencies in the unit disc? Known: (1+ε)(n−1)+C(ε)r (Tijdeman) and (n−1)+O(√n)r (Khovanskii–Yakovenko).

1. *Fock space picture.* Put A = frequencies, Z = zeros, both rescaled into a disc of radius R = √r. p vanishes on Z and solves Q(D)p = 0 iff h = p/B satisfies Q(D)(Bh) = 0, B = ∏(z−z_j). Q(D)B(z) is the Toeplitz operator on the Fock space with symbol conj(Q*)·B, whose winding number is N−n. The disc of radius R carries only R² = r degrees of freedom. So injectivity for N ≥ n + Cr is natural. **Survives.**
2. *Why Jensen's formula and Turán's lemma lose.* They compare a maximum with a mean on one circle; the loss is e^{cn} for circles of radius comparable to r. **Failed route**, as noted before (targets/exp-sum-zeros, NOTE.md, Section 5).
3. *Two circles.* Look at Q on |ζ| = M and at B on |z| = ρ. After centring (Σλ_k = Σz_j = 0) |Q(ζ)| = M^n e^{O(n/M²)} and |B(z)| = ρ^N e^{O(Nr²/ρ²)}. With M = √(βn/r), ρ = √(βnr) both errors are e^{O(r)}, and Mρ = βn is on the scale where e^{ζz} is comparable to (ζz)^n/n!. The N-th divided difference of p on Z∪{w} is h(w); reduced modulo Q it is a combination of p^{(k)}(0), k < n, and its size is e^{O(r)}β^{N−n+1} times max_{|z|=ρ}|h|. For N − n ≥ Cr this contradicts the maximum principle. **Complete proof** → `constructor_A.md`.
4. *Counterexample side.* A counterexample to the bound needs N−n ≫ r; excluded by 3. For r ≪ n even one extra zero is not known to be possible: the stronger statement "at most n−1 zeros if r ≤ εn" (stable non-vanishing of the HCIZ integral) is not decided by 3, because the loss e^{O(r)} must be paid by the gain β^{N−n+1}.

