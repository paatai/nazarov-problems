Curated by Paata Ivanisvili

# Statements, third part (target reflectionless-growth-3, constructor A; problem N060)

Statements only. Prove or refute each of them. Not to be read before the reconstruction is finished: the constructor's reports `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md` and the hints files. You may use the statements of `blind_statements_A.md` and `blind_statements_A2.md`, including the facts listed there, as known.

## Notation and further facts that may be used without proof

0 < beta < 1, k(t) = sign(t)|t|^{-beta}, k(0) = 0, V(t) = -|t|^{1-beta}/(1-beta). For a measure nu of restricted growth and a point x with int_{0<|t-x|<1} |t-x|^{-beta} dnu(t) < infinity, let W_nu(x) = int [k(x-t) - k(-t)1_{|t|>1}] dnu(t).
- (P) If int int_{I x I} |k(t-s)| dnu(t) dnu(s) < infinity for every bounded interval I, and nu has restricted growth, then B_nu(g,psi) + int (int k(t-s) g(s) dnu(s))(1-psi(t)) dnu(t) = - int g W_nu dnu for every compactly supported Lipschitz g with int g dnu = 0 (psi as in the definition of k-reflectionless); so nu is k-reflectionless if and only if W_nu is constant nu-almost everywhere. Every k-reflectionless measure satisfies this integrability condition.
- (R) Let nu be k-reflectionless. Every atom of nu is an isolated point of supp nu. The part of nu without atoms is absolutely continuous.
- (W) Let nu be k-reflectionless and not a single atom, c the constant value of W_nu on the support, and let a < b be points at which nu has finite upper density (limsup_{h->0} nu([a-h,a+h])/h < infinity, and the same at b), Omega = (a,b], nu(Omega) = m > 0. For t in [a,b] let W^Omega(t) = int_{R \ Omega} [k(t-s) - k(-s)1_{|s|>1}] dnu(s) - int_Omega k(-s) 1_{|s|>1} dnu(s) and U(t) = ct - int_a^t W^Omega. For a partition of (0,m) into intervals I_1 < ... < I_N of lengths c_i, the function (1/2) sum_{i != l} c_i c_l V(q_i-q_l) + sum_i c_i U(q_i) has a unique minimizer on {a <= q_1 <= ... <= q_N <= b}; it is strictly ordered, and sum_{l != i} c_l k(q_i-q_l) + W^Omega(q_i) = c whenever a < q_i < b. If the partitions vary so that every fixed finite set of atoms of nu in Omega is carried by cells (the mass interval (nu((a,x)), nu((a,x])] of the atom x is a cell) and the largest length of the other cells tends to 0, then the step functions with value q_i on I_i converge in L^1(0,m) to the quantile function of nu restricted to Omega, and the particle that carries the cell of an atom x converges to x.

## Definition

Let mu be a positive measure on R, finite on bounded sets, of infinite mass, with inf supp mu > -infinity, and N(x) = mu((-infinity,x]). The mass structure of mu is the family of the intervals (N(x-),N(x)], x an atom of mu; it is a family of pairwise disjoint bounded intervals (s,s'] of (0,infinity).

## Theorem 1

Let a_0, a_1 > 0 and let S be a family of pairwise disjoint bounded intervals (s,s'] of (0,infinity). There is exactly one positive measure nu' on R, finite on bounded sets, of infinite mass, carried by (1,infinity) and with mass structure S, such that a_0 delta_0 + a_1 delta_1 + nu' is k-reflectionless.

## Corollary 2

The map (a_0,a_1,S,p,b) -> image of the measure a_0 delta_0 + a_1 delta_1 + nu' of Theorem 1 under x -> p + bx is a bijection from (0,infinity)^2 x {families S} x R x (0,infinity) onto the set of the k-reflectionless measures nu for which supp nu has a smallest element p_0, supp nu \ {p_0} has a smallest element p_1 > p_0, and p_1 is an atom of nu.

## Theorem 3

For every family S of pairwise disjoint bounded intervals (s,s'] of (0,infinity) there is a k-reflectionless measure nu of infinite mass, with supp nu contained in [0,infinity) and mass structure S. Equivalently: for every positive measure mu on [0,infinity), finite on bounded sets and of infinite mass, there is a nondecreasing function T such that T_#mu is k-reflectionless and the masses of the atoms of T_#mu are the masses of the atoms of mu, in the same order (T maps different atoms to different points and maps no set of positive non-atomic mass to a point).
