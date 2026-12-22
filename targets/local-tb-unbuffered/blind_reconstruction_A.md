Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): local Tb theorem without buffering

Version 1 (21 December 2026, evening, Pacific time). To be refined.

## 0. Verdict table

| Claim | Verdict |
|---|---|
| Theorem (1/p+1/q <= 1+1/d implies L^2 boundedness without buffering; d=1: all p,q) | **VALID**, complete proof in Section 2 |
| Second question: can the condition be weakened for d>=2? | **YES**: 1/p+1/q <= 1+1/(d-1) suffices for every d>=2 (Section 3). In particular **d=2: no condition at all**, all p,q in (1,infty) |
| Second question: can it be removed for d>=3? | open at this version, see Section 4 |

## 1. Setting and the imported theorem

Kernel: |K(x,y)| <= C_K |x-y|^{-d} together with the usual Holder condition of order alpha; K is bounded qualitatively, so that Tf(x) = int K(x,y) f(y) dy converges absolutely for f in L^1; T* has the kernel K(y,x), which satisfies the same conditions. ell(Q) is the side length, avg_Q the mean value, 2Q the concentric double.

**Imported (Hytonen-Nazarov, arXiv:1206.0907, Theorem 2.10).** *Let p,q in (1,infty). Suppose that there is a buffered (p,q')-accretive system for T, and a buffered (q,p')-accretive system for T\*. Then ||T||_{L^2 -> L^2} is bounded by a constant depending only on the implied constants in the kernel conditions, in (avg_Q |b_Q|^p)^{1/p} <~ 1 (resp. with q), and in (avg_{2Q} |T b_Q|^u)^{1/u} <~ 1 (u = q' for T, u = p' for T\*).* (Systems are indexed by all dyadic cubes.)

Only the size bound |K| <= C_K|x-y|^{-d} is used below; the Holder condition enters only through the imported theorem.

**Lemma 1 (cut-off lemma).** Let p,u in (1,infty), C_0 >= 1, Q a cube, supp b in Q, avg_Q b = 1, (avg_Q|b|^p)^{1/p} <= C_0, (avg_Q|Tb|^u)^{1/u} <= C_0. Let phi: R^d -> [0,1] be measurable with

 (i) phi = 0 outside Q; (ii) |{x in Q : phi(x) < 1}| <= (2C_0)^{-p'} |Q|;

 (iii) the function E(x) := int_Q |x-y|^{-d} |phi(x)-phi(y)| |b(y)| dy satisfies ||E||_{L^u(2Q)} <= A |Q|^{1/u}.

Then b~ := phi b / avg_Q(phi b) satisfies supp b~ in Q, avg_Q b~ = 1, (avg_Q|b~|^p)^{1/p} <= 2C_0 and (avg_{2Q}|T b~|^u)^{1/u} <= 2(C_0 + C_K A).

*Proof.* By Holder and (ii), |avg_Q(phi b) - 1| = |avg_Q (1-phi) b| <= C_0 (|{phi<1} cap Q|/|Q|)^{1/p'} <= 1/2. Hence b~ is well defined and |b~| <= 2|b|. Since everything converges absolutely,

 T(phi b)(x) = phi(x) Tb(x) + int_Q K(x,y)(phi(y)-phi(x)) b(y) dy.

By (i) the first term is at most 1_Q |Tb|: only the values of Tb **inside** Q are used. The second is at most C_K E(x). Take the L^u(2Q) norm and divide by |2Q|^{1/u} >= |Q|^{1/u}. QED

So the whole problem is to find a cut-off phi with (i)-(iii). If this can be done for (p,u)=(p,q') and for (q,p') (the latter with T\*), then the imported theorem applies.

## 2. Proof of the Theorem (1/p+1/q <= 1+1/d)

Take delta := (2C_0)^{-p'}/(2d) and phi(x) := min(1, dist(x,Q^c)/(delta ell(Q))). Then (i) holds; {x in Q: phi<1} is contained in the set where dist(x,Q^c) < delta ell(Q), whose measure is at most (1-(1-2delta)^d)|Q| <= 2d delta|Q|, so (ii) holds; and |phi(x)-phi(y)| <= |x-y|/(delta ell(Q)), hence

 E(x) <= (delta ell(Q))^{-1} int_Q |x-y|^{1-d} |b(y)| dy.

*d=1.* E <= (delta ell(Q))^{-1} int_Q|b| <= C_0/delta. No condition on the exponents.

*d>=2.* Let u=q'. The hypothesis says 1/u >= 1/p - 1/d. Choose p_1 in (1,p] with p_1<d and 1/u >= 1/p_1-1/d =: 1/r (p_1=p if p<d; if p>=d take p_1<d close to d). Then u <= r < infty, and by Holder on 2Q, the Hardy-Littlewood-Sobolev theorem L^{p_1} -> L^r for the Riesz potential of order 1, and Holder on Q,

 || int_Q |x-y|^{1-d}|b(y)|dy ||_{L^u(2Q)} <= C|Q|^{1/u-1/r} ||b||_{L^{p_1}} <= C |Q|^{1/u-1/r+1/p_1-1/p}||b||_{L^p} <= C C_0 |Q|^{1/u} ell(Q).

So (iii) holds with A = A(d,p,q,C_0). For T\* interchange p and q; the condition 1/p' >= 1/q-1/d is the same. The two modified systems are buffered, and the imported theorem finishes the proof. QED

## 3. The condition can be weakened: 1/p+1/q <= 1+1/(d-1) suffices (d>=2)

**Theorem 2.** Let d>=2 and p,q in (1,infty) with 1/p+1/q <= 1+1/(d-1) (for d=2 this is no restriction). If T has a (p,q')-accretive system and T\* has a (q,p')-accretive system, not necessarily buffered, then ||T||_{2->2} is bounded by a constant depending only on d, alpha, p, q and the implied constants.

The new point is to let the cut-off depend on b: it is constant in the slabs where b is concentrated.

**Lemma 2.** Let d>=2, p,u in (1,infty) with 1/u >= 1/p-1/(d-1), C_0 >= 1, delta in (0,1/4). Let Q=[0,1]^d, b in L^p(Q), ||b||_p <= C_0. For each coordinate j there is a function phi_j: R -> [0,1] with phi_j=0 outside (0,1), phi_j=1 on [delta,1-delta], and

 E_j(x) := int_Q |x-y|^{-d} |phi_j(x_j)-phi_j(y_j)| |b(y)| dy satisfies ||E_j||_{L^u(2Q)} <= A(d,p,u,C_0,delta).

*Proof.* Take j=1 and write x=(s,x'), y=(t,y') with s,t in R and x',y' in R^{d-1}. Enlarging u we may assume u>=p (on the bounded set 2Q the norm of L^u is dominated by that of a larger exponent; if 1/u >= 1/p-1/(d-1) and u<p replace u by p).

*Maximal function in the direction e_1.* Let M_1b(s,y') := sup_{h>0} (2h)^{-1} int_{s-h}^{s+h} |b(t,y')| dt and

 mu(s) := || M_1 b(s,.) ||_{L^p(R^{d-1})}.

By the one-dimensional maximal theorem and Fubini, ||mu||_{L^p(R)} = ||M_1b||_{L^p(R^d)} <= C_p C_0. For fixed y' the function s -> M_1b(s,y') is lower semicontinuous (a supremum of continuous functions), hence by Fatou mu is lower semicontinuous and O := {s in R : mu(s) > lambda} is open. Choose lambda = lambda(p,C_0,delta) with |O| <= (C_pC_0/lambda)^p <= delta/2.

*Definition of phi_1.* For s in [0,1] put phi_1(s) := min{1, (2/delta) |[0,s] \ O|, (2/delta)|[s,1] \ O|}, and phi_1=0 outside [0,1]. For s in [delta,1-delta] both measures are at least delta/2, so phi_1(s)=1. Moreover for all s<t in R

 |phi_1(s)-phi_1(t)| <= (2/delta) |[s,t] \ O| <= (2/delta)|s-t|, (3.1)

in particular phi_1 is constant on every component of O.

*Good slices.* Let s not in O. By (3.1) and |x-y| >= (|s-t|+|x'-y'|)/sqrt 2,

 E_1(s,x') <= C delta^{-1} int_{R^{d-1}} int_{|t-s|<=2} |s-t| (|s-t|+|x'-y'|)^{-d} |b(t,y')| dt dy' for s in [-1,2].

For r=|x'-y'|>0 the even function k_r(h)=|h|(|h|+r)^{-d}1_{|h|<=2} is dominated by the even decreasing function k_r*(h) = C r^{1-d} for |h|<=r, C|h|^{1-d} for r<|h|<=2, whose integral is at most C r^{2-d} if d>=3 and at most C(1+log^+(2/r)) if d=2. Therefore the inner integral is at most C r^{2-d} M_1b(s,y') if d>=3, and C(1+log^+(2/r)) M_1b(s,y') if d=2.

 *d>=3.* E_1(s,x') <= C delta^{-1} int_{R^{d-1}} |x'-y'|^{1-(d-1)} M_1b(s,y')dy', the Riesz potential of order 1 **in R^{d-1}**. Note that M_1b(s,.) is supported in [0,1]^{d-1}. As in Section 2 (Holder on the bounded sets [-1/2,3/2]^{d-1} and [0,1]^{d-1}, and Hardy-Littlewood-Sobolev in R^{d-1}, which is allowed since 1/u >= 1/p-1/(d-1), 1<p, u<infty), ||E_1(s,.)||_{L^u([-1/2,3/2]^{d-1})} <= C delta^{-1} mu(s) <= C delta^{-1} lambda.

 *d=2.* The kernel 1+log^+(2/|x'-y'|) belongs to L^1 on bounded intervals of R and to every L^r, r<infty, there; Young's inequality with 1+1/u=1/p+1/r (r<infty because p>1 or u<infty) gives the same bound.

*Bad slices.* Let s in O, and let (s_-,s_+) be the component of O that contains s; s_-,s_+ are finite since |O|<infty, and they do not belong to O. By (3.1), phi_1 is constant on [s_-,s_+]. If t in [s_-,s_+] then phi_1(s)-phi_1(t)=0. If t<s_- then |phi_1(s)-phi_1(t)| = |phi_1(s_-)-phi_1(t)| and |s-t| >= |s_- - t|; if t>s_+ the same holds with s_+. Hence, with E_1' denoting the function E_1 computed with the larger kernel 2^{d/2}(|s-t|+|x'-y'|)^{-d} in place of |x-y|^{-d},

 E_1(s,x') <= E_1'(s_-,x') + E_1'(s_+,x'),

and the estimate of the good slices was proved for E_1' and applies at s_-, s_+ (these points lie in [-1,2]: if s in [-1/2,3/2] then s_- >= s-|O| >= -1, similarly for s_+). So ||E_1(s,.)||_{L^u} <= C delta^{-1}lambda for **every** s in [-1/2,3/2], and integrating in s gives the claim. QED

*Proof of Theorem 2.* By translation and dilation (the bound |K|<=C_K|x-y|^{-d} is invariant) let Q=[0,1]^d. Apply Lemma 2 with u=q' to b=b_Q^1; the condition 1/q' >= 1/p-1/(d-1) is 1/p+1/q <= 1+1/(d-1). Put delta := min{1/8, (2C_0)^{-p'}/(2d)} and phi(x) := prod_{j=1}^d phi_j(x_j). Then (i) holds, phi=1 on [delta,1-delta]^d gives (ii), and since all factors are in [0,1], |phi(x)-phi(y)| <= sum_j |phi_j(x_j)-phi_j(y_j)|, so E <= sum_j E_j and (iii) follows from Lemma 2. By Lemma 1 we obtain a buffered (p,q')-accretive system for T. In the same way (interchanging p,q) a buffered (q,p')-accretive system for T\*. The imported theorem finishes the proof. QED

**Remarks.** (a) Section 2 is contained in Section 3 for d>=2, but its cut-off does not depend on b. (b) For d=2 the original problem (testing conditions only on Q, all p,q in (1,infty)) is therefore solved completely, given the imported theorem.

## 4. d>=3 and 1/p+1/q > 1+1/(d-1)

In progress.
