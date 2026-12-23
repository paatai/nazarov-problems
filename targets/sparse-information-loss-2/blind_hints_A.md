Curated by Paata Ivanisvili

# N028, family against sparse operators: hints (level 2; not a proof)

1. Testing conditions for positive dyadic operators reduce everything to the function sum_{R in S, R in Q} <sigma>_R 1_R in L^p(w), and its dual. Let m_sigma, m_w be the packing constants: sum_{R in Q} sigma(R) <= m_sigma sigma(Q), same for w.
2. Principal cubes of sigma; inside one group (same principal cube, averages of the same size) let h(R) be the depth. Pointwise, the sum is at most C sup_R 2^{delta h(R)} <sigma>_R 1_R. In one group the sigma-mass decays geometrically in h.
3. This gives the known mixed bound [w]^{1/p}(m_sigma^{1/p} + m_w^{1/p'}), and, with random signs on sigma 1_{q'(R)} and the coefficients 2^{h(R)/2}, the bound C N (m_sigma^{1/2} + m_w^{1/2}) under (E). Cubes in which w and sigma both sit in one small ball are replaced by smaller cubes.
4. Random signs on disjoint pieces of [the cube minus its children] give m <= C N^2 under (ND).
5. Under (J): test on w phi, phi a bump on 2W, subtract the mean, use the characterization of H^1. One gets w(2W) on the right side; random lattices (good cubes) replace it by w(Q). So m <= C N.
6. (1a): interpolate m_w between N^2 and [w]_{A_p}. (1c), second inequality: minimum of N^{1/2} and ([w]/N)^{1/p}.
7. (2a): if m_j(e) = m_j(-e), take |x.e|^{-1+eps}. Fourier transform orthogonal to e: identity plus averages in x.e; the norm of the averages is only [w]^{1/2}.
8. (2b): one variable. Cantor measure gamma of density 8^N, intervals with two children of length 1/16. Put mass kappa 2^{-k} 8^{-kq} of the weight u near the zero of H gamma in the gap of each interval of generation k; kappa = N^{3q/2-1}, q <= 2;
   dual weight 8^k/N in the gaps, multiplied by a power of the distance to the zero. Martingale differences cost N^{1-q/2}. For n >= 2 compare the operator, at each frequency orthogonal to e_1, with a truncated Hilbert transform and averages.
9. (4b): two half-lines on one line parallel to u; w = distance^n near one of them and distance^{-n} near the other one, cut off at delta.
10. Statement 5: remove cubes around which sigma has much larger averages (Lerner's bound for sum <f>_{2^m R} 1_R, absorption). If w and sigma are separated in direction x_1: item 3. If not, sigma lies in a thin slab and R_1(sigma 1_Q) is large on one side of it.
