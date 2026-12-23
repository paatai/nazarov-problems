Curated by Paata Ivanisvili

# N028, fourth pass (m-linear sparse operators): hints (routes, no proofs)

**Statement 1.** Look at the numerator of the kernel of D^{(2,3)}: which variables does its sign depend on? Put the same independent random signs into the second and the third function, on disjoint sets, and take the mean value over the signs. For p < 1 use that all moments of a Rademacher polynomial of degree 2 are comparable.

**Statement 2.** Only one function is free. With random signs in it one gets a square function instead of the sum; do this once for R_1^{(2)} and once for the adjoint of D^{(1,2)} in the first function (again: which variables decide the sign?). Then compare ℓ¹ and ℓ² sums: sort the cubes by the size of the coefficient; in one level set only the first C log[w]_* cubes of a chain matter. For p_2 < ∞ work with the trilinear form, principal cubes for (φ,σ) and (ψ,ν), and replace the free function by its averages on the children of a principal cube.

**Statement 3.** Take w(x) = w_0(x_2) with w_0 from (E1). Decompose in frequency in the variables other than x_2: at frequency 2^k the operators are controlled by averages at the scale 2^{−k} (and smaller scales with a gain) in x_2. A bounded function gives a Carleson measure. One needs Σ_Iα_I⟨f⟩_I²w_0(I) ≤ C log[w_0]_{A_2}‖M‖²‖f‖² for Carleson sequences α (sort by ⟨w_0⟩_I⟨w_0^{−1}⟩_I). Treat separately: one dominating frequency, two dominating frequencies. Why does this fail for m = 3?

**Statement 4.** (a) As Statement 2; the free function f_2 is replaced by averages of f_2, which costs ‖M‖_{L^{mp}(w)}. Use the form Σ_R⟨φσ⟩_R^m⟨ψw⟩_R|R|; for one of the two halves the function sup⟨φ⟩_F1_F over suitable principal cubes is a good substitute for φ. (b) σ = w^{−1/(mp−1)} has a core of mass 1 at 0 and mass 1/J on each of J dyadic annuli; w has peaks at the points 2^{−i}u, with a profile |v|^{−α}, n < α < n+p, and mass J^p times the background. All norms ‖T_i‖ are ≤ CJ^m. (c) Test R_1^{(1)} and R_1^{(2)} on two neighbouring cubes.

**Statement 5.** For fixed bounded f_2,…,f_m the operator is linear in the first function. (a) What is T(1,f_2,…,f_m) for R_j^{(1)}, and what is the adjoint of Σ_iR_j^{(i)} applied to 1? (b) Normalize the weights of Statement 3 and glue. (c) As Statement 2; the lower bound a replaces the A_p condition in the control of Σσ(R).
