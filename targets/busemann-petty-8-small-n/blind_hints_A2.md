Curated by Paata Ivanisvili

# Hints A2 (level 2) for `blind_statements_A2.md`

Main idea and order of the lemmas, no proofs. Read them one after the other, and only if you are stuck. Please note in your report which hints you read, and at what time. The hints for n = 4 (`blind_hints_A.md`) describe the frame; here is what is different for n = 5.

1. *Proposition 2.* Write |K| as an integral of h against S_K. The Blaschke–Santaló inequality bounds E h^{−n}. Then minimise x·a^{n+1}+x^{−n}/n pointwise, but only over x ≥ h/N^{1/n}.
2. *Why this is better than Hölder.* A direction with a large central section has a large support function: compare the marginal f_u with a density of the form g₀(1−τ|s|/H)^{n−1} with the same second moment and a value at 0 that is not larger. So h(u) is at least a function of a(u). Also h ≥ ρ.
3. Hence E Γ ≤ C'·Var(a) − E γ(ρ/N^{1/n}) with a constant C' that is about half of the one for n = 4-type arguments, and an explicit γ ≥ 0.
4. *Better moments.* For given second moment **and given value at 0**, the extremal marginal for the p-th moment has f^{1/(n−1)} constant on an interval and then linear to 0. Take the mean over u with a linear majorant in a(u) (its mean is 1).
5. *Two parameters.* Use cells for λ = Eρ^{n+2}/Eρⁿ and N = Eρⁿ. In a cell use tangents of the logarithm at an interior point, not at 1. Often a lower bound for S(K) is already larger than the upper bound that follows from the opposite inequality.
6. *Near λ = 1* the linear program is not good enough, because of a tiny set with large ρ. Split at a level x₀: the energy of (ω−ω(x₀))₊ is large by the Faber–Krahn inequality; the mean over great subspheres of (ρ^{n−1}−x₀^{n−1})₊ is small, because the kernel of its square is c_n(1−t²)^{−1/2}; the parts of degree 2 of the far pieces are bounded by their means. Then the integrand is at least a constant times (ρ−1)² for all λ ≤ 1.01.
