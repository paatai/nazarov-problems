Curated by Paata Ivanisvili

# Blind statements, target turan-constant-four-M, third text (constructor_M3.md)

Statements only. Prove or refute each of them from this file alone.

## Setting

Lists are finite lists of numbers with repetitions; H_Lambda = span of x^re^{i lambda x}, 0 <= r < multiplicity of lambda in Lambda; m = |Lambda|-1. I(Lambda;X), |X| = |Lambda|, is the normalised HCIZ function int_{U(m+1)} exp(i tr(Lambda U X U*))dU: entire, symmetric in both lists, I(0;X) = 1,
and I(Lambda;X) = 0 iff some p in H_Lambda, p != 0, is divisible by prod_{x in X}(z-x). q_{Lambda,T}(x) := I(Lambda;T,x)prod_k(x-t_k) for a list T of m numbers (it lies in H_Lambda and vanishes on T).
E = finite union of disjoint closed intervals of positive length, b <= min E, L = max E-b, l = log(4L/|E|); w_E a probability measure on E with a positive density in the interior of E, bounded by a constant times the sum of (dist to the endpoints)^{-1/2}, such that int log|x-t|dw_E(x) >= log(|E|/4) for all complex t.
D_E(q;b) = log|q(b)|-int log|q|dw_E. Given: for every real Lambda the maximum of D_E(q;b) over q in H_Lambda, q(b) != 0, is attained by some q with at least m zeros in E.

## Claims

**Lemma 1.** lambda in Lambda, Lambda' = Lambda minus lambda, T = (t_1..t_m) real, T_k = T minus t_k, I(Lambda;T,t_k) != 0 for all k, I(Lambda';T) != 0. h_k(x) := [I(Lambda';T_k,x)/I(Lambda';T)][I(Lambda;T,t_k)/I(Lambda;T,x)], R_k = h_k/(x-t_k). Then with q = q_{Lambda,T}:
q'/q-i lambda = sum_kR_k, and d/dtheta|_{theta=1} log I(theta Lambda;T,x) = sum_kh_k(x)+i lambda x+C with C independent of x.

**Theorem 1.** S > 0, V_m := sup{D_E(q;b)-ml : Lambda in [0,S]^{m+1}, q in H_Lambda, q(b) != 0}, m >= 1. Suppose that for every Lambda in [0,S]^{m+1} and every q in H_Lambda with D_E(q;b) = ml+V_m that has m zeros T in E, q = const*q_{Lambda,T}, there is lambda in Lambda such that
(Ph1) I(Lambda;T,x) != 0 for x in E u {b}, I(Lambda';T) != 0, and (Ph2) Re h_k(x) >= ((t_k-b)/L)cos^+(arg h_k(b))|h_k(x)| for all k and all x in E (cos^+ = max(cos,0); 0 if h_k(b) = 0). Then V_m <= max(0,V_{m-1}).

**Lemma 2.** Lambda = Lambda_0 u {alpha,beta}, T = T_0 u {y}, |T_0| = |Lambda_0|, g = q_{Lambda_0 u alpha,T_0}/q_{Lambda_0 u beta,T_0}: the function R of Lemma 1 for the zero y and lambda = alpha is g'(y)/(g(x)-g(y)).

**Lemma 3.** L = 1, b = 0, (Ph1); arg h_k continuous on [0,1], arg h_k(t_k) = 0, |(arg h_k)'| <= g <= 1. Then the inequality in (Ph2) holds for all k with t_k <= 1-g^2/5 and for all k for which arg h_k is monotone on [0,t_k].

**Theorem 2.** Let s_1 > 0 be such that there are kappa_0 in (0,1], m_0: for m >= m_0 and all lists Lambda of m+1 complex numbers at distance <= kappa_0m from [0,s_1m] every p in H_Lambda, p != 0, has at most m zeros in {z : dist(z,[0,1]) < kappa_0}. Then for delta_0, eps in (0,1) there is n_0 such that for m >= n_0,
every list Lambda of m+1 real numbers with spread <= s_1m, E in [0,1], |E| >= delta_0, b in [0,1], q in H_Lambda, q(b) != 0: D_E(q;b) <= m(log(4/|E|)+eps).
Given for Theorem 2: for K, s_0, delta_0, eps there is n_1 such that the last inequality holds for all lists of m+1 >= n_1 real numbers with at most K different elements and spread <= s_0m.

**Example.** I(Lambda;X) = 0 for Lambda = (0^m,S), X = (0^{(m+1)/2},1^{(m+1)/2}), m odd, S = 2j_{m/2,1} (first positive zero of J_{m/2}).
