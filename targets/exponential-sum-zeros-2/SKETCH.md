Curated by Paata Ivanisvili

# SKETCH: zeros of exponential sums in discs of radius δl (problem N125), second attempt

**N125 is taken here** (note for the constructor whose first choice is N161 and whose second choice was N125: please leave N125 to this folder). Started 04:36 PT, Tuesday 22 December 2026.

## Ideas (04:40–04:50 PT)

Question: is N_p(D(z_0,r)) ≤ (n−1) + Cr for every sum p of n exponentials with frequencies in the unit disc? Known: (1+ε)(n−1)+C(ε)r (Tijdeman) and (n−1)+O(√n)r (Khovanskii–Yakovenko).

1. *Fock space picture.* Put A = frequencies, Z = zeros, both rescaled into a disc of radius R = √r. p vanishes on Z and solves Q(D)p = 0 iff h = p/B satisfies Q(D)(Bh) = 0, B = ∏(z−z_j). Q(D)B(z) is the Toeplitz operator on the Fock space with symbol conj(Q*)·B, whose winding number is N−n. The disc of radius R carries only R² = r degrees of freedom. So injectivity for N ≥ n + Cr is natural. **Survives.**
2. *Why Jensen's formula and Turán's lemma lose.* They compare a maximum with a mean on one circle; the loss is e^{cn} for circles of radius comparable to r. **Failed route**, as noted before (targets/exp-sum-zeros, NOTE.md, Section 5).
3. *Two circles.* Look at Q on |ζ| = M and at B on |z| = ρ. After centring (Σλ_k = Σz_j = 0) |Q(ζ)| = M^n e^{O(n/M²)} and |B(z)| = ρ^N e^{O(Nr²/ρ²)}. With M = √(βn/r), ρ = √(βnr) both errors are e^{O(r)}, and Mρ = βn is on the scale where e^{ζz} is comparable to (ζz)^n/n!. The N-th divided difference of p on Z∪{w} is h(w); reduced modulo Q it is a combination of p^{(k)}(0), k < n, and its size is e^{O(r)}β^{N−n+1} times max_{|z|=ρ}|h|. For N − n ≥ Cr this contradicts the maximum principle. **Complete proof** → `constructor_A.md`.
4. *Counterexample side.* A counterexample to the bound needs N−n ≫ r; excluded by 3. For r ≪ n even one extra zero is not known to be possible: the stronger statement "at most n−1 zeros if r ≤ εn" (stable non-vanishing of the HCIZ integral) is not decided by 3, because the loss e^{O(r)} must be paid by the gain β^{N−n+1}.

## Status at 05:07 PT

**Solved** (idea 3): `constructor_A.md`, Theorem 1; `MAIN_READY.txt` since 04:53 PT. Files for the checks: `blind_statements_A.md`, `blind_hints_A.md`. Proposed sheet text and additional literature: `sheet_proposal_A.md`.

**Tests.** The identity (2.1) was checked with 60 to 420 digits, also for functions p that really vanish at the chosen points (n = 2, 3, 4; N = n,…,n+4). In all these cases the certificate Σ|F_k|k!ρ^{−k}max|B| was ≥ 1, as it must be; for random zero sets it was between 10^{−5} and 10^{−2}.

## Why the method does not give hypothesis (H) (at most n−1 zeros for r ≤ εn)

For q = 0 the gain in Lemma 2.4 is only β, and the losses are e^{O(r/β)}: from max|Q|/min|Q| on |ζ| = M, from max|B|/ρ^N on |z| = ρ, and from Φ. Minimized over β, the bound for S is of size Cr, so q = 0 works only for r ≤ constant.
The losses of Q and B are real: on the two circles log|Q| and log|B| vary by about |Σμ_k²|/M² and |Σz_j²|/ρ², for example for frequencies on a segment. They can only disappear if they cancel against each other. Written out, h(w) is a triple contour integral with the factors e^{ζ(z'−z)}, B(z)/B(z') and Q(ζ); its main contributions come from z' ≈ z. A stationary phase argument might then give zero excess for r ≤ c√n, because on that scale the phases of Q and B vary by O(1) over the essential region |z|² = n + O(√n). For √n ≪ r ≤ εn the phases vary a lot, and one needs the full asymptotics of the integral; this is the uniform analyticity of n^{−2} log of the HCIZ integral, that is, (H) itself. Not attempted further: (H) is not part of the problem, and it is a well-known hard question.
