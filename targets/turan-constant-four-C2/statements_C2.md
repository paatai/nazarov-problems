Curated by Paata Ivanisvili

# N129, all lists (large gaps allowed): statements of constructor C, second task

Proofs: constructor_C.md (Sections 1-8). Used without proof: Theorem U (E = interval), Corollary Z1 of ../turan-measurable-all-ratios/constructor_C.md; the averaging operator and the exact L^2 interval theorem of ../turan-exact-l2/constructor_A.md (only for Theorems L, L2); Turan's lemma for intervals. NOT claimed: (T4) for all measurable sets at a fixed intermediate ratio.

## Setting

n >= 1; an n-term sum is p(t) = sum_{j=1}^n c_j e^{i lambda_j t} with real frequencies lambda_j and complex c_j. No condition is imposed on the gaps, the spread or the arithmetic of the frequencies. "All lists" means all choices of
n and of real lambda_1, ..., lambda_n. |.| is Lebesgue measure. H_Lambda is the span of the e^{i lambda_j t}. C is an absolute constant. A sum of order m' has exactly m'+1 different frequencies with coefficients different from 0; its spread S is the
largest minus the smallest of them.
C_0 := max_{0<z<1} (1 + (1-z) log(z/(1-z))) = 1.2784..., e^{C_0} = 3.591... < 4.
For a finite union E = U_{i<=K}[a_i,b_i] of disjoint closed intervals: e = |E|/2, Phi(t) = prod_i (t-b_i)/(t-a_i), G = (1+Phi)/(1-Phi).

## Claims

**Theorem H.** Let 0 < delta <= 1 and b > max(C_0, (log 2)/delta). There is r = r(delta,b) > 0 such that for all lists, all bounded intervals I and all measurable E in I with
 |E n J| >= delta|J| for every interval J in I with |J| >= r|I|
one has sup_I|p| <= e^{b(n-1)} sup_E|p| for every n-term sum p with real frequencies. (For 1/4 < delta <= 1 one can take b < log(4/delta).)

**Corollary H1.** There is an absolute constant delta_1 < 1 such that for all lists and all measurable E in I with |E| >= delta_1|I|:  sup_I|p| <= 3.6^{n-1} sup_E|p| <= (4|I|/|E|)^{n-1} sup_E|p|.

**Corollary H2.** There is an absolute r_2 > 0 such that sup_I|p| <= (4|I|/|E|)^{n-1} sup_E|p| for all lists and all measurable E in I with |E n J| >= 0.55|J| for every interval J in I, |J| >= r_2|I|.

**Theorem L.** For measurable E in (0,1], |E| > 0, and y real let K_Lambda(y;E) = sup{|p(y)| : p in H_Lambda, int_E|p|^2 <= 1}. Let W: [0,1] -> [1,infinity) be nonincreasing with W(y) >= K_Lambda(y;E) for almost all y in [ess inf E, ess sup E] \ E. Then
K_Lambda(0;E) <= 2 sup{ |q(0)| : q a polynomial of degree <= n-1, int_E|q|^2 W^{-2}dt <= 1 }.

**Theorem L2.** For all lists and all E in I that are unions of at most two intervals with |E| >= (3/4)|I|:  sup_I|p| <= C n^4 (4|I|/|E|)^{n-1} sup_E|p|.

**Lemma 6.1.** Let E, e, G be as in the setting. For real x the equation G(t) = x has exactly K solutions t_1(x) < ... < t_K(x), all real; put theta_i(x) = t_i'(x)/e. Then theta_i > 0, sum_i theta_i = 1, and for every r the function sum_{i>K-r} theta_i(x) is nondecreasing on R. Consequently, if
0 <= D <= 1 on R and D(t)+at is nondecreasing for some a >= 0, then D^T(x) = sum_i theta_i(x)D(t_i(x)) satisfies 0 <= D^T <= 1 and D^T(x)+aex is nondecreasing.

**Lemma 7.1.** Let p_i(z) = P_i(z)e^{i w_i z}, P_i polynomials of degree <= k_i - 1, k_1+...+k_r = n. The Wronskian of p_1,...,p_r is e^{i(w_1+...+w_r)z} times a polynomial of degree <= n-r, and it does not change if one p_i is replaced by p_1+...+p_r.

**Proposition 8.1.** Let E in (0,1] be a finite union of closed intervals, mu = w dt a probability measure on E with w continuous on E, eta > 0. There is K = K(mu,eta) such that for every sum q of order m' >= 1 and spread S >= Km' with q(0) not 0 one of the two extreme frequencies lambda of q satisfies, with q_1 = q' - i lambda q,
log|q(0)| - int log|q|dmu <= log|q_1(0)| - int log|q_1|dmu + log 2 + eta.

**Corollary 8.2.** If in addition c >= log 2 + eta and log|q(0)| - int log|q|dmu <= cm' + o(m') for all q of spread S <= K(mu,eta)m', then this inequality holds for all q without any condition on the spread.
