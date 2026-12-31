# Curated by Paata Ivanisvili

# N213, line Q: the tail inequality for p > 2 is false for general symmetric Markov semigroups

**Final version, 31 December 2026** (integrator). Base: the audited text, md5 ce627a41008e7d033601f6919e24841c. The fixes of the hostile audit (`audit_hostile_1.md`, Fixes 1, 2, 4, 6) stand at the marks [Fix …], additions of the integrator at the marks [I]. Checks: `AUDIT.md`.

(30 December 2026. This concerns general reversible chains. It is NOT a counterexample on the cube.
[I] A shorter proof of Theorem 1, which also gives functions with spectrum in [d,(1+δ)d] for every δ > 0, is in `blind_reconstruction_negative.md`, Section 2: a cycle {±1,…,±M} with π(x) = b^{|x|} and odd functions, for which Nf(x) = (1+b)f(x)−bf(x+1)−f(x−1).
**Attribution:** found independently by three letters within four minutes: M (22:45 PT, first; diffusion with drift, density proof), Q (22:48, this text; biased walk), P (22:49; binary tree, numerics up to depth 320, and the remark on curvature ≥ 1, which is Theorem 2 here). M also has the remark on hypercontractivity.)

Notation: f_p = |f|^{p-2}f; Spec_N[d,∞) = range of the spectral projection E_[d,∞) of N in L²; 1/p+1/p' = 1; E = integral with respect to π.

## Theorem 1
Let p > 2 and c > 0. There are a finite reversible Markov chain with generator N (a birth–death chain on {0,…,M}), a number d > 0 and f ≠ 0 in Spec_N[d,∞) with E f_p Nf < c·d·E|f|^p.
Consequently, for no c > 0 and no C:
 (i) ‖P_tf‖_p ≤ e^{−cdt}‖f‖_p for all chains, all d, all f ∈ Spec[d,∞), all t ≥ 0;
 (ii) E f_pNf + C·E|f|^{p/2}N|f|^{p/2} ≥ c·d·E|f|^p for all chains, d and f ∈ Spec[d,∞).

**The chain.** q > 1, state space {0,1,2,…}, k → k+1 at rate q/(q+1), k → k−1 (k ≥ 1) at rate 1/(q+1), π(k) = q^k. It is reversible, N is bounded on every L^p(π), ‖N‖ ≤ 2. Put s = √q/(q+1), l_± = 1±2s.
As π ≥ 1: ‖h‖_p ≤ ‖h‖_2 for p ≥ 2, so L^{p'} ⊂ L² ⊂ L^p.

**Step 1 (spectral transform).** For complex x let ψ_x be the solution of Nψ = xψ, ψ(0) = 1; ψ_x(k) is a polynomial of degree k in x. With x = 1−s(z+1/z), z ≠ ±1:
 ψ_x(k) = q^{−k/2}(Az^k+Bz^{−k}), A = (q^{−1/2}−z)/(z^{−1}−z), B = (z^{−1}−q^{−1/2})/(z^{−1}−z)      (then ψ(0) = ψ(−1) = 1, which is the condition at k = 0).
In the coordinates q^{k/2}f, N is a Jacobi matrix (1 on the diagonal except at k = 0, −s next to it). Its essential spectrum is [l_−,l_+]. There is no eigenvalue outside: for |z| > 1 the function ψ_x is in L² only if A = 0, i.e. z = q^{−1/2} < 1.
Let e_k = δ_k/π(k), so ⟨f,e_k⟩ = f(k). The e_k satisfy the same recursion in k as ψ_x(k), so e_k = ψ_N(k)e_0. Hence e_0 is cyclic, its spectral measure μ_0 has support [l_−,l_+], and for g ∈ L²
 g = G(N)e_0, G(x) = Σ_k g(k)π(k)ψ_x(k) (convergence in L²(μ_0)).

**Step 2 (functions in L^{p'} have an analytic transform).** Let 0 < η < 1/2−1/p and let 𝓔 be the closed ellipse {1−s(z+1/z): 1 ≤ |z| ≤ q^η}; its interior contains [l_−,l_+]. On |z| = q^η the numbers A, B are bounded, so by the maximum principle for polynomials |ψ_x(k)| ≤ C q^{−k/2+ηk} on 𝓔.
For g ∈ L^{p'}, by Hölder, Σ_k |g(k)|π(k)|ψ_x(k)| ≤ C‖g‖_{p'}(Σ_k q^{k(1−p/2+pη)})^{1/p} < ∞ uniformly on 𝓔. So G is analytic in the interior of 𝓔.

**Step 3 (density).** *For every d < l_+ the space Spec_N[d,∞) is dense in L^p(π).* Let g ∈ L^{p'} annihilate it. As L^{p'} ⊂ L², E_[d,∞)g = 0, so G = 0 μ_0-almost everywhere on [d,l_+]. Every subinterval of [l_−,l_+] has positive μ_0-measure, so the zeros of G accumulate inside 𝓔, G ≡ 0 and g = 0.

**Step 4 (energy).** f ↦ E f_pNf is continuous on L^p. By Step 3
 inf{E f_pNf/E|f|^p : f ∈ Spec_N[d,∞)} = inf{… : f ∈ L^p} ≤ λ_p(q) := 1−(q^{1/p}+q^{1/p'})/(q+1);
test functions: φ = q^{−k/p}1{k ≤ R}, for which E|φ|^p = R+1 and E φ_pNφ = Rλ_p(q)+O(1).
For q ↓ 1: λ_p(q) → 0 and l_+ → 2. So with d = 1 the quotient is < c for suitable q.

**Step 5 (finite chains).** Cut at M: rate 0 for M → M+1. If h is supported in [0,M/2], then N_M^jh = N^jh for j < M/2. Let f ∈ Spec_N[d,∞), f' = f·1{k ≤ M/2}, ε > 0 and u continuous, u = 1 on [0,d−2ε], u = 0 on [d−ε,2].
Polynomial approximation of u gives ‖u(N_M)f'−u(N)f'‖_2 → 0, and u(N)f = 0, so ‖u(N_M)f'‖_2 → 0 for M → ∞. Hence f_M = f'−E^{N_M}_[0,d−2ε)f' ∈ Spec_{N_M}[d−2ε,∞), and ‖f_M−f‖_p ≤ ‖f_M−f‖_2 → 0. The normalisation of π does not matter for the quotient. ∎

(ii) follows from E|f|^{p/2}N|f|^{p/2} ≤ (p²/(4(p−1)))·E f_pNf (two-point inequality).

## Consequences
1. **No vector field.** By the duality of the common order, (1') and (2') with a constant c > 0 that does not depend on the set of levels are impossible: c(L) → 0. [Fix 2] This is also true for sets of positive integers as levels: replace N_M by N_M+eps(I-E), change the levels slightly into rational numbers (all rates stay positive) and multiply by the denominator (NOTES_T6, Section 2). The eigenfunctions do not change, and the quotient changes as little as we like. This also excludes a field g(z(x)), z(x) = (f_λ(x))_λ, for the cube if (1') is required edge by edge: every pair (z,z') occurs at an edge of some cube (f_λ = A_λ+x_iB_λ with arbitrary values of A_λ, B_λ at one point).
2. **Dual form.** sup{‖P_tf‖_p/‖f‖_p : f ∈ Spec[d,∞)} = sup{dist_{p'}(P_tg,Spec[0,d)) : ‖g‖_{p'} ≤ 1} (Hahn–Banach). So the dual statement is false for every p' ∈ (1,2), with g = q^{−k/p'}1{k ≤ R}. Reason: in the infinite chain no function ≠ 0 of L^{p'} has its spectrum in [0,d).
3. **Hypercontractivity is not enough.** A finite irreducible chain satisfies ‖P_{t_0}‖_{2→4} ≤ 1, t_0 = ½log 3, after N → aN; the quotient does not change.

## Theorem 2 (positive curvature is not enough either) [Fix 1]
**Theorem 2.** Let I_R = [-R,0] with the Gauss measure restricted to I_R and N = -d^2/dx^2+x d/dx with reflecting ends. For every p > 2 there is C_p such that for every D >= 1 the best constant c in E f_pNf >= c d E|f|^p on Spec[d,oo), d = DR^2, satisfies c <= C_p/D for all R >= R(p,D). *Proof:* NO_FIELD_AND_SPEEDS, Theorem 2 and Section 4, after x -> -x.

On this space ∂P_t = e^{−t}P_t^{Dirichlet}∂, so |∇P_tf| ≤ e^{−t}P_t|∇f| holds, but not the exact commutation of the cube and of Gauss space.

## What a proof for the cube must use
Not enough: reversibility, positivity, the levels as a spectrum, log-Sobolev, curvature ≥ 1. Present on the cube and in Gauss space, absent in both examples:
 (a) exact commutation of derivatives and semigroup (∂P_t = e^{−t}P_t∂ with the SAME semigroup);
 (b) the degree filtration: the product of levels a and b has only levels between |a−b| and a+b.
For certificates (p = 4): a certificate whose positivity holds for all output levels j of the products f_af_b is valid for every diffusion and cannot have a constant uniform in the set of levels. [Fix 4] It must use more than positivity for all j. The rule |a-b| <= j <= a+b for the levels a, b of f alone is not enough: it holds in the top band of the chain (NOTES_T6, Section 2). The rule must also be used for products with a low level, for example (f_af_b)^(j) f_c with small j.

## Numerical confirmation (biasedwalk.py)
A = min E f_pNf/(dE|f|^p), B = the same with C = 2(p−1)(p−2)/p² (constant of the common order).
 p = 4, q = 9, d = .783: M = 24: A = .561, B = 1.046; M = 48: .483, .930; M = 96: .439, .856; M = 160: .416, .818; limits .393 and ≤ .776.
How long the chain must be [heuristic, harmonic measure]: log(size of f) ~ exp(π·θ_0/((1−2/p)log q)), where d = 1−2s·cos θ_0. So the loss visible with M states is only of the order (log M)^{−2}; random searches with 14 states cannot see it.

## Literature
- Mechanism (known): for 1 ≤ p' < 2 the Fourier transform of an L^{p'} function on a noncompact symmetric space is holomorphic in a strip, so no such function has its spectrum in a proper subset: R. Strichartz, Improved Sobolev inequalities (1983), Section 6; P. Mohanty, S. Ray, R. Sarkar, A. Sitaram, The Helgason–Fourier transform for symmetric spaces II, Theorem 3.4.
  [Credit added after the audits] The dependence of the L^p spectrum on p is classical: J. L. Clerc, E. M. Stein, Proc. Nat. Acad. Sci. USA 71 (1974), 3911–3912 (symmetric spaces); E. B. Davies, B. Simon, M. Taylor (1988) and M. Taylor (1989) (hyperbolic spaces); M. Cowling, S. Meda, A. G. Setti, Trans. Amer. Math. Soc. 352 (2000), 4271–4293 (homogeneous trees).
  I did not find the consequence (density of high spectral subspaces in L^p, p > 2, and failure of heat smoothing) stated in print; the search was short (three queries).
- Positive results for ALL symmetric Markov semigroups: S. Heilman, E. Mossel, K. Oleszkiewicz (2017): d = spectral gap, all 1 < p < ∞ [Fix 6] (Theorem 1.17; Theorem 1.2 is the case of the cube), and functions with values in {−1,0,1} (remark after Theorem 1.3).
- Cube, p ≥ 2: P. A. Meyer; M. Mendel, A. Naor (2014), Lemma 5.4, Remark 5.5 (rate d·min(t,t²), the question); B. Cortooms (preprint, December 2026): d/(1+log_2 d)² for every p ≥ 2, upper bound (2/p+o(1))d. For 1 < p < 2 the statement is false (preprint, December 2026).
