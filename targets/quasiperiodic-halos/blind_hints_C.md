Curated by Paata Ivanisvili

# Hints for `blind_statements_C.md` (level 2; open only when you are stuck or told to)

The hints describe a route that is claimed to work. Every step is still to be proved. They are ordered; stop reading as soon as you can continue alone.

**Hint 1 (iteration over the coordinates).** Apply the theorem of McGehee, Pigno and Smith in one variable, with coefficients that are trigonometric polynomials in the other variables, and iterate. For P = Σ_{m∈S}a_me(m·x) this gives ‖P‖ ≥ C_0^nΣ_{m∈S}|a_m|w(m), where w(m) = Π_j1/r_j(m), and r_j(m) is the position of m_j among all t for which (m_1,…,m_{j−1},t) can be continued to a point of S. Call (m_1,…,m_i) a node; its children are the possible values of m_{i+1}.

**Hint 2 (a few bad nodes do not matter).** A node with at least N^{1−σ/2} children gives (σ/4)ln N even if one uses only the children in positions ≥ N^{1−σ}. If one keeps only such positions, all remaining nodes of level i have the weight ≤ N^{−i+σ_1+…+σ_i}. So up to N^{i−2(σ_1+…+σ_i)} nodes with few children may be ignored, wherever they stand. Choose σ_i = (γ/8)^{n−i}.

**Hint 3 (what has to be shown).** A node κ ∈ ℤ^i with few children lies over a point y = (κ−b')/N for which the section W_y ⊂ ℝ^{n−i} is not empty but contains no ball of radius δ = CN^{−σ_{i+1}/2}. It is enough to show: for some γ > 0 there are at most CN^iδ^γ such y, for all N^{−1/2} ≤ δ ≤ 1 and all b.

**Hint 4 (Theorem A(i)).** Let Z be the set of these y. By (K), every ball B(y,s), y ∈ Z, s ≥ 2δ/c, contains a ball of radius cs/2 without points of Z. So Z is porous at all scales between δ and 1. Subdivide cubes.

**Hint 5 (Theorem A(ii)).** Write ν_l = (a_l,b_l) ∈ ℝ^i×ℝ^{n−i}. If y ∈ Z has a point of W with index l above it, then the section over y+sa_l+v contains a ball of radius c_0s^{1/α}/2 for |v| ≤ c_0s^{1/α}/2, 0 < s < h_0. First, |a_l| cannot be small. Second, look at tubes of width δ in the direction a_l: in each piece of length comparable to h_0 the points of Z lie in an interval of length ≍ δ^α.

**Hint 6 (Theorem C).** The number of classes modulo Q is Q^n. Restriction of the frequencies to a class does not increase the norm. This is why uniformity in b is needed.

**Hint 7 (Theorem B).** (a) Multiply the coefficients by φ((k−b)/N−q), where φ is the normalized autocorrelation of the indicator of a ball; the norm does not increase. For the complement use 1_R = 1−1_{ℤ^n∖R}. (b) By compactness the part of W∩B(q,r_1) near the minimum of ξ·x lies in B(q,r_1/4), where φ is bounded below. Take ξ·x as the first coordinate: then the good part comes first in the order of the nodes, and nothing has to be known about the rest. (c) ξ is not a lattice direction. Pass to the sublattice spanned by integer vectors w_i close to N^{1/2}ω_i, where ω_1 = ξ, ω_2, … is an orthonormal basis; the scale becomes N^{1/2}, and W is replaced by TW with T close to an orthogonal map, with bounds independent of N.

**Hint 8 (Theorem D).** (i) Remove the hyperplanes that bound the half-spaces: at most CN^{n−1} lattice points; what remains is a finite union of open convex polytopes. Use the examples and Theorem C. (ii) Remove W∖int W in the same way. For U = int W let ρ(y) be the inradius of the section U_y and Z_δ = {y : U_y ≠ ∅, ρ(y) < δ}. The family decreases to ∅ as δ → 0. So the inradius e(δ) of Z_δ tends to 0, and by polynomial boundedness like a power of δ. All points of Z_δ are within e(δ) of the boundary of Z_δ. Count grid cubes that meet a definable family of sets of dimension < i, uniformly in the parameter.

**Hint 9 (Theorem E).** Use only the first two coordinates of the tree. The heights t for which the section of int W is empty or has inradius ≤ δ form, together with the null set of the hypothesis, a compact set; its measure tends to 0 as δ → 0. Cover it by finitely many intervals.

**Hint 10 (Theorem F).** Choose w_1,…,w_n ∈ ℤ^n close to N^{1−κ}e_1,…,N^{1−κ}e_n with w_i·θ very close to integers. On a coset a+Σℤw_i the set R_N is, at the scale N^κ, a superlevel set {F̃ > {a·θ}} of a Hölder function F̃ that depends on a only through a small error. The thin sections over ℤ^i lie where max_{x''}F̃(·,x'') is within Cδ^α of the level. For most levels this set is small for all dyadic δ at once (Fubini, Chebyshev); by equidistribution some a gives such a level.
