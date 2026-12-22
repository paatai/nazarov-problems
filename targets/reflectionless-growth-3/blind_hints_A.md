Curated by Paata Ivanisvili

# Hints (target reflectionless-growth-3, constructor A)

To be opened only if a reconstruction from `blind_statements_A.md` is stuck. No proofs. Ordered from weak to strong.

## Existence (Theorem 1(a), Theorem 2)
1. Write the condition as "the force differences between neighbours vanish" and sort the terms by sign: one positive term with the gap itself, all other terms of the other sign. What does this give for the ratio of two neighbouring gaps?
2. Take the first n particles in a harmonic confinement (a strictly convex problem), normalize the first gap to 1, let n tend to infinity. Which force can survive from infinity?
3. The surviving force is linear, theta x with theta >= 0. Multiply the force on the i-th particle, relative to the force on the first one, by its weight and sum over the first m particles. Drop the terms of one sign. Then use Chebyshev's sum inequality and the fact that the total mass is infinite.

## Uniqueness (Theorem 1(b))
4. If the ratio of corresponding gaps of two solutions takes its largest value, compare the forces at that gap: the solutions agree up to an affine map. So it suffices to show that the ratio of the gaps of an arbitrary solution to those of the constructed solution is largest at the first gap.
5. Take an arbitrary solution, freeze all particles with index >= n, and squeeze the block 0, ..., n-1 against the particle n by a confinement theta that grows from 0 to infinity, asking only that the force differences inside the block equal theta times the gap. What is the limit of the rescaled block?
6. The logarithmic derivatives of the gaps with respect to theta solve a linear system of the form (jump rates between gaps) + (killing) = constant. Compare the jump rates from two neighbouring gaps to a third gap: they are averages of a monotone function over the two gaps.
7. A chain on a finite ordered set with rates that are monotone in this sense, and with monotone killing, preserves monotone functions.

## Continuity and convergence (Theorem 1(c), (d))
8. Compactness from hints 1 - 3, and uniqueness.
