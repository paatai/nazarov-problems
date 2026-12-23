Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): symmetric bodies of constant width of small volume

Only definitions, hypotheses and claims. Please prove or refute from this file alone. Do not open any other file of this folder.

## Definitions

* A convex body K ⊂ R^n has *constant width* 2 if h_K(u) + h_K(−u) = 2 for every unit vector u (h_K the support function). B^n is the unit ball, κ_n its volume. The *effective radius* of K is (Vol K/κ_n)^{1/n}.
* For v ∈ R^n let v_+ and v_− be the vectors of the positive and of the negative parts of the coordinates, v = v_+ − v_−, and let
  M_n = {v ∈ R^n : |v_+|² + (|v_−| + √2)² ≤ 4}.
* r_0 = max{½(a^{2/3} + b^{2/3})^{3/2} : a, b ≥ 0, a² + (b+√2)² ≤ 4} = 0.89071….
* Let {1,…,n} be divided into k blocks of sizes n_1,…,n_k, and let G be the group of all permutations of the coordinates that map every block to itself (k = 1: all permutations). For x ∈ R^n let gap_G(x) be the product, over all blocks b, of the n_b − 1 differences of consecutive numbers in the ordered list of the coordinates of x in the block b. For a compact K let Φ_G(K) = max_{x∈K} gap_G(x).
* A body K ⊂ R^n has the symmetries of a regular n-simplex if some regular n-simplex Δ exists such that every isometry that maps Δ to itself maps K to itself.

## Claims

**Theorem 5.**
(a) For every n, every G as above and every G-invariant body K ⊂ R^n of constant width 2: Φ_G(K) ≥ Φ_G(M_n).
(b) Let G_n be such groups with k_n blocks, k_n(log n)/n → 0. Then there are numbers ε_n → 0 such that Vol K ≥ e^{−ε_n n} Vol M_n for every G_n-invariant body K ⊂ R^n of constant width 2. Consequently the smallest effective radius of a G_n-invariant body of constant width 2 tends to r_0.
(c) The smallest effective radius of a body of constant width 2 in R^n with the symmetries of a regular n-simplex tends to r_0.

## Black boxes

* M_n is a body of constant width 2, and limsup (Vol M_n/κ_n)^{1/n} ≤ r_0 (Arman, Bondarenko, Nazarov, Prymak, Radchenko 2025). The orthogonal projection U_n of M_{n+1} to the hyperplane {Σx_i = 0} has constant width 2, the symmetries of a regular n-simplex, and limsup (Vol U_n/κ_n)^{1/n} ≤ r_0 (Arman, Bondarenko, Prymak, Radchenko 2025).
* Jung's theorem. Elementary facts on bodies of constant width (unique boundary point for every normal; points with opposite normals u, −u differ by 2u; diameter 2).

## Not claimed

* That M_n or U_n minimizes the volume in some fixed dimension. Anything about bodies without symmetry.
