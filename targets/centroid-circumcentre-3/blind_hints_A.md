Curated by Paata Ivanisvili

# Hints A (level 2) for `blind_statements_A.md`

Main ideas only, no proofs. Read them one after the other, and only if you are stuck. Please note in your report which hints you read, and at what time.

**Theorem 1.**
1. Put the incentre at 0. Look for an upper bound of d·∫_{∂K}⟨x,v⟩dS by (d−1)(h_K(v)+r)|∂K|.
2. For a vector field Y on ∂K that does not point into K, the integral of the tangential divergence of Y over ∂K is nonnegative (for polytopes: look at the ridges). Try a field that is a function times x.
3. An integral of a product ⟨v,ν⟩⟨x,ν⟩ remains, ν the outer normal. Use only: ⟨x,ν⟩ ≥ r, ∫ν dS = 0, ∫⟨x,ν⟩dS = d|K|.
4. Compare |K| with r|∂K|.
5. Sharpness: thin bodies whose thickness is largest at one end, while their width grows towards the other end.

**Theorem 2.**
1. The claim is a linear inequality for h_K, if x = 0 and the direction of s(K) are fixed. Average over the rotations that fix this direction.
2. This leaves one function of the angle. Write the weight as G''+G and integrate by parts; the double zero of G has to be at π/2, because segments are extremal.

**Theorem 3.**
1. (a), (b), directional width: if the length of the sections orthogonal to v is nonincreasing above the height T, then the heights of the two support points with the normals u and −u have a sum ≤ (maximal height)+T.
2. (a): the lines that touch the largest circle control the slopes of the two boundary curves above the height r. (b): two contact points with the smallest circle whose segment passes through or below o.
3. (b), diameter: use h_K ≤ R for the upper half circle of directions, and only these two contact points for the lower half circle. The remaining integral can be computed in closed form.
4. (c): flat bodies, a segment below and a disc that is a little shorter above.

**Proposition 4.** Contact points that form a regular simplex with k vertices; bodies that are thin around the half-space spanned by the simplex and one orthogonal direction. (ii): let first d and then k tend to infinity. (iii): k = 3.
