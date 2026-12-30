Curated by Paata Ivanisvili

# N162: the uniformly perfect set without polynomial growth, compared with the criterion "no crowds"

30 December 2026, PT. Written by the integrator of the second part of this folder. **One reader; no audit.** The construction and the numbers of lemmas are those of `../leja-general-2/constructor_A2_up.md` (Theorem 12; audit record `../leja-general-2/AUDIT_U.md`). (D), (NC), A_0, C_d are as in `constructor_B6_v2.md`, Theorem 1: a uniformly perfect K with doubling equilibrium measure mu (D) has polynomial growth along every tau-Leja sequence without crowds (NC).

**Result.** For the set K of Theorem 12 both conditions fail. (1) mu_K is not doubling. (2) The last points of its Leja sequences come in crowds. So there is no contradiction, and the two conditions cannot both be dropped in the criterion. Theorem 12 does not say whether one of them alone is sufficient.

Constants C_a, c_a > 0 and P_0 are absolute.

## 1. One stage

K(p,M) has the layers |z| = r_l = X^{l-M}, X = 1+P_0/p, 0 <= l < M. Each layer has p main sites c, all with |arg c| > alpha = 2p^{-1/2} (the corridor is empty). At c there is a tree of clusters of diameter about d(c)/10. If |arg c| >= 2alpha, then d(c) >= c_a r_l/p, and the next sites of the layer have a distance <= C_a r_l/p. K(p,M) is uniformly perfect with an absolute constant; so the part of K(p,M) in B(c,d(c)/5) has capacity >= c_a d(c). The central cluster lies at 0. At the time n = N+pM-1
every leaf has been visited, every main cluster has got a second node, layer after layer from the inside to the outside, and max|w_n| >= e^M|w_n'(x_k)| for the first nodes x_k in the central cluster, while log n <= C_aP_0M/p^{1/2}+6 log M (Propositions 8, 10, Lemma 9). First and second visits are mixed: a second visit in the layer l comes when all leaves of the layers <= l+k_1 are filled, for M >= M_1(p,G,k_1) (Step 5 of Proposition 8).
K is the limit of stages K^{(j)} with p_j, M_j -> infinity, inserted at smaller and smaller scales.

## 2. The equilibrium measure is not doubling

*One step.* Let p >= p_0 and r_0 <= rho e^{-2alpha}, rho <= r_{M-1}e^{-alpha}. A planar Brownian motion that starts on |z| = rho reaches |z| = rho e^{-alpha} before it meets K(p,M) with probability <= q, where q < 1 is absolute. *Proof.* Use the coordinate log z. If |arg z| < 2alpha at the start, the motion leaves the sector |arg z| < 2alpha with probability >= c_a before log|z| has changed by alpha/4. Then |arg z| >= 2alpha. There a site c with
|arg c| >= 2alpha lies at a distance <= C_a|z|/p, and by the lower bound for the capacity the motion meets K near c with probability >= c_a before log|z| has changed by C_a/p. For p >= p_0 C_a/p < alpha/4. QED

*Consequence.* From |z| = 2r to |z| = r/2 there are about 0.69p^{1/2} such steps. So from |z| = 2r the motion reaches |z| = r/2 before K with probability <= C_a exp(-c_ap^{1/2}). From |z| = 2r it meets K in B(0,4r) with probability >= c_a, because K is uniformly perfect. Let u be the probability that the motion from infinity reaches |z| = 2r before K, and let y be a point of the central cluster, |y| <= r/4. Then
    mu(B(y,8r)) >= c_a u,   mu(B(y,r/4)) <= C_a exp(-c_ap^{1/2}) u,
so the doubling constant satisfies C_d^5 >= c_a exp(c_ap^{1/2}). (There is room for such r if M >= C_ap/P_0; in the construction M is much larger.)

*The set K.* K has the Hausdorff distance <= 2eta_{j+1} from K^{(j)}, and by the first condition in the proof of Lemma 13 eta_{j+1} is smaller than the leaves of K^{(j)}, hence much smaller than the numbers d(c) of the stage j. K is uniformly perfect. So near every site of the stage j K has the same lower bound for the capacity, and the argument applies to K at the scales of the stage j. As p_j -> infinity, (D) is false for K. Every finite stage is a finite union of disjoint analytic arcs; its measure is doubling, but with a constant >= c_a exp(c_ap_j^{1/2}).

## 3. Crowds

Fix p and m, and let M >= M_1(p,G,k_1), k_1 >= m. All leaves are filled when the second visits in the layer M-m begin. So the last T = pm nodes x_{n-pm+1},...,x_n are the second nodes in the layers M-m,...,M-1. Let l = M-m+[m/2], and let B be a disc of radius <= r_l about a point of the central cluster that contains the layers M-m,...,l-1. It contains at least p[m/2] of the T nodes. By Section 2 mu(B) <= C_a exp(-c_aP_0m/p^{1/2}). If m >= C_ap^{1/2}log p, then T mu(B) <= 1, and (NC) gives p[m/2] <= 2A_0.
For fixed p, m can be chosen as large as we like, if M is large. So the constant A_0 of K(p,M) tends to infinity as M -> infinity, for every Leja sequence.

*The set K.* The first n_j+1 points of a Leja sequence of K are as close as we like to those of a Leja sequence of K^{(j)}, and the equilibrium measures are close, if eta_{j+1} is small enough (compactness, as in (7.1) of the construction). One adds this condition to the choice of eta_{j+1}. Then every Leja sequence of K has crowds: about p_jm_j/2 of the last p_jm_j nodes in a disc with T mu(B) <= 1.

*Remark.* Crowds alone do not give superpolynomial growth: Proposition X in `audit_hostile_B6.md` has crowds on the circle for some tau < 1, where the growth is polynomial.

## 4. Consequences

1. In Theorem 1 of `constructor_B6_v2.md` the constant C(A_0,tau,C_d,...) cannot be bounded in terms of tau and the constant of uniform perfectness: on K(p,M) the loss is e^M, while log n <= C_aP_0M/p^{1/2}+6 log M. This agrees with log C_d >= c_ap^{1/2} and A_0 -> infinity.
2. The other statements of B5 and B6 are consistent with Theorem 12, as far as I see. Theorem 1 of B5 has a constant that depends on the union Gamma of segments. In Theorem 3 of B5 the bound for the last pm nodes, about (log p)(pm)^{1/2} for m <= p log p and m^2/p for larger m, is not smaller than the loss, which is of the order m. The rings of Theorem 2 of B5 are filled from the inside to the outside by an artificial external field; in Theorem 12 a true Leja sequence does this.
3. Open after both results: does a doubling equilibrium measure alone imply polynomial growth? This contains the question for quasicircles, to which Theorem 12 does not apply.
