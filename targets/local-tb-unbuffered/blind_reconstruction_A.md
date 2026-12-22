Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): local Tb theorem without buffering

Version 3 (22 December 2026, about 00:45 Pacific time).

## 0. Verdict table

| Claim | Verdict |
|---|---|
| Theorem (1/p+1/q <= 1+1/d implies L^2 boundedness without buffering; d=1: all p,q) | **VALID**, complete proof in Section 2 (one page) |
| Second question: can the condition be weakened for d>=2? | **YES**: 1/p+1/q <= 1+1/(d-1) suffices for every d>=2 (Theorem 2, Section 3, complete proof). In particular **for d=2 there is no condition at all**: all p,q in (1,infty) |
| Second question: can it be removed for d>=3? | **NO**: for d>=3 the theorem is **false** whenever 1/p+1/q > 1+1/(d-1) (Theorem 3 in Section 4 for p,q<2; Theorem 4 in Section 5 for all p,q; complete proofs) |

**Summary.** For systems indexed by dyadic cubes, as in the source paper, the unbuffered local Tb theorem holds for all p,q if d<=2, and for d>=3 exactly in the range 1/p+1/q <= 1+1/(d-1).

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

**Remarks.** (a) Section 2 is contained in Section 3 for d>=2, but its cut-off does not depend on b. (b) For d=2 the original problem (testing conditions only on Q, all p,q in (1,infty)) is therefore solved completely, given the imported theorem. (c) The range is sharp, see Sections 4 and 5.

## 4. The condition cannot be removed for d>=3: 1+1/(d-1) is sharp when p,q<2

**Theorem 3.** Let d>=3, p,q in (1,2) and 1/p+1/q > 1+1/(d-1). There is C\*=C\*(d,p,q) such that for every Lambda there is a kernel K in C_c^infty(R^d x R^d) which satisfies the standard estimates (size and Holder condition with alpha=1) with constant C\*, for which ||T||_{2->2} >= Lambda, and for which T has a (p,q')-accretive system and T\* has a (q,p')-accretive system (not buffered) with constants C\*.

So for p,q<2 and d>=3 the unbuffered theorem holds **if and only if** 1/p+1/q <= 1+1/(d-1). (On the diagonal: iff p=q >= 2-2/d.) The restriction p,q<2 is removed in Section 5; the case p,q<2 is presented first because it is simpler.

*Idea.* Step 1 constructs a symmetric multiscale operator T_0 with norm ~ L and functions b_Q^0 with b_Q^0 and T_0 b_Q^0 bounded in L^s, s=max(p,q)<2 (this is possible because products of two such functions need not be in L^1). Step 2 changes T_0 and b_Q^0 at much finer scales so that T b_Q becomes bounded on Q: the "surplus" T_0 b_Q^0 is carried out of Q through chains of tiny balls. This needs large values of b^1 in L^p and b^2 in L^q along curves, i.e. sets of codimension d-1, and is possible exactly when (d-1)(1/p+1/q) > d. Outside Q the function T b_Q is then huge near the exit points, so the system is not buffered.

Notation: D_n = dyadic cubes of side 2^{-n}; Q_0=[0,1)^d; <f,g>=int fg; T_K is the operator with kernel K, T_K\* its transpose; s:=max(p,q)<2; u:=max(p',q')<infty; C denotes constants that depend on d,p,q only. A kernel supported in {|x-y| <= C rho} with |K| <= C rho^{-d}, |grad K| <= C rho^{-d-1} is called *a rho-kernel*; a sum of rho_i-kernels, such that every (x,y) lies in at most C of the supports, or such that rho_i=2^{-m_i} with distinct integers m_i, satisfies the standard estimates with alpha=1 and constant C.

### 4.1 The scheme (a stopped walk)

Parameters: pi=2^{-nu} with nu=nu(s) large (see (4.3)), r=2^{nu+2}=4/pi, L=2^N, N>=1 arbitrary. Put delta(j,n):=2^{N-n} r^{-j}. A *state* is X=(a,sigma,j,n;W), a,W real, sigma=+-1, 0<=n<=N, j>=0; its *target* is w=a+sigma delta(j,n). Start: X=(0,+1,0,0;0), target L.

* *Run*: if W is not w, move W towards w in steps c in [-1,1] (all steps of modulus 1 except perhaps the last one) until W=w.
* *Branching*: if W=w and delta(j,n)>1, then with probability 1-pi ("toward") (j,n) -> (j+1,n+1); with probability pi ("away") (j,n) -> (j-1,n+1) if j>=1, and, if j=0, "exit": the new state is (a',sigma',0,n+1;W) with a'=W, sigma'=-sigma.
* *Stop* if W=w and delta(j,n)<=1.

As delta(j,n) <= 2^{N-n}, there are at most N branchings, at most N+1 runs, and each run has length <= L.

A *companion pair* (g,A) changes as follows: in a run g is constant and A changes by g·(change of W); at a branching A does not change and

 g -> g_- := A/(W-a) (toward), g -> g_+ := (g-(1-pi)g_-)/pi (away). (4.1)

So (1-pi)g_- + pi g_+ = g: g is a martingale. After a toward move A=g(W-a), and this persists as long as (a,sigma) is not changed; then (4.1) gives g_-=g_+=g.

**Lemma A.** There is C=C(s) (independent of N) such that for every state X that can be reached from the start (W may be inside a run) and every |A_0|<=1, the pair started at X with (g,A)=(1,A_0) satisfies E(|g_end|^s+|A_end|^s) <= C.

*Proof.* Call *visit* a maximal period with constant (a,sigma). *Entrance*: W=a, j=0, some n; put Lam=2^{N-n} (so the first target is a+sigma Lam), w:=-sigma A/Lam, v:=g-w.

At the first node W=a+sigma Lam we have A_1=A+sigma Lam g=sigma Lam v, hence g_-=v and g_+=v+w/pi.

(a) Direct exit (probability pi). New entrance with Lam'=Lam/2, sigma'=-sigma, A'=A_1, g'=g_+: w'=-sigma'A'/Lam'=2v and v'=g'-w'=w/pi-v.

(b) Toward, and exit at a later time. After the toward move the walk on j must go down two levels; since "down" has probability pi and "up" 1-pi, this has probability <= (1-pi)(pi/(1-pi))^2 <= 2pi^2 (stopping only decreases it). Then g=v, the exit node has distance 2Lam'' from a (Lam'' the new parameter), A=v·sigma·2Lam'', so w''=2v, v''=-v.

(c) Otherwise the process stops during the visit: either at the first node with n=N, Lam=1, and then |g|=|v+w|, |A|=|v|; or after a toward move, and then |g|=|v|, |A|=|v| delta <= |v|.

Let Phi:=|v|^s+B|w|^s with B:=2^s pi^{1-s} (>=1). By (a),(b) and |x+y|^s<=2^{s-1}(|x|^s+|y|^s),

 E[Phi(next entrance); there is one] <= pi(|w/pi-v|^s+2^s B|v|^s)+2pi^2(1+2^s B)|v|^s
 <= (1/2)B|w|^s + [2^{s-1}pi + 2^{2s}pi^{2-s} + 2pi^2 + 2^{2s+1}pi^{3-s}] |v|^s <= (1/2) Phi, (4.2)

provided that the bracket is <= 1/2. (4.3)

Since s<2, (4.3) holds for nu >= nu(s). (This is the only place where s<2 is used, and it is essential.) Hence E sum_visits Phi <= 2 Phi(first entrance), and with (c), E(|g_end|^s+|A_end|^s) <= C Phi(first entrance).

*First visit.* Let X=(a,sigma,j,n;W), W=a+sigma x, delta=delta(j,n), g=1, A=A_0.

If j=0, then 0<=x<=delta and delta>=1 (the previous node, if there is one, has distance 2delta/r<delta). The pair behaves as if it had entered at W=a with g=1 and A=A_0-sigma x; so |w|<=2, |v|<=3 and the above applies.

If j>=1, then 0<=x<=2r delta (the previous node has distance 2r delta or 2delta/r). If delta<=1 the process stops at the next node with g=1, |A|<=2+2r. Let delta>1. Let nodes no. 0,1,2,... be the next node and the following ones as long as only away moves occur; their distances are delta_m=delta(r/2)^m. Let g_m be the value of g on arrival at node m, q_m:=A/(W-a) there and Delta_m:=g_m-q_m. Then |q_0|=|(sigma A_0+delta-x)/delta| <= 2+2r. The quantity g(W-a)-A is constant in runs and is multiplied by 1/pi at an away move (by (4.1), g_+-q_m=Delta_m/pi). Therefore Delta_{m+1}=Delta_m·(1/pi)(2/r)=Delta_m/2 and g_{m+1}=g_m+((1-pi)/pi)Delta_m, so that |g_m|,|q_m| <= C(s) for all m. If a toward move occurs at node m, then g=q_m afterwards and A=g(W-a). In all cases, when the visit ends by stopping, |g|,|A|<=C(s); when it ends by an exit, W-a=2sigma Lam' and the entrance data of the next visit satisfy |g|<=C(s), |w|=|A|/Lam'<=C(s). So the first entrance after the first visit has Phi<=C(s). QED

### 4.2 The operator T_0 and the functions b_Q^0

Let N_s:=(N+2)(L+2) (all paths have stopped after N_s steps; one step = one step c of a run or one branching). We choose eta in (0,1/100) and integers 0=n_0<m_1<n_1<m_2<n_2<...<m_{N_s}<n_{N_s}=:n_\* below. Fix phi in C_c^infty(B(0,1)), even, >=0, int phi=1.

Every cube of D_{n_k} inside Q_0 has a *status*: a state, or "dead". Q_0 has the starting state. *Step k* (1<=k<=N_s) acts on every P in D_{n_{k-1}}, P in Q_0:

* (R) P has a state with W not equal to w: let c_P in [-1,1] be the next step of the run and let T_k^P have the kernel c_P zeta_P(x)zeta_P(y)2^{m_k d}phi(2^{m_k}(x-y)), where zeta_P in C_c^infty(P), 0<=zeta_P<=1, zeta_P=1 on (1-2eta)P, |grad zeta_P|<=C/(eta ell(P)). A child P' in D_{n_k} of P gets the state of P with W+c_P if P' is contained in (1-3eta)P, and becomes dead otherwise.
* (B) P has a state with W=w, delta>1: T_k^P=0. In every cube of D_{n_k-nu} contained in P exactly the proportion pi=2^{-nu} of the subcubes of D_{n_k} is declared "away", the others "toward"; they get the corresponding states.
* (S) P is stopped or dead: T_k^P=0, and the children inherit the status.

T_0:=sum_k sum_P T_k^P. It is symmetric, supported in Q_0 x Q_0, and if 2^{-m_k} <= eta 2^{-n_{k-1}}/4, its kernel satisfies the standard estimates with constant C. Moreover T_k^P 1=c_P tau_P with 0<=tau_P<=1, tau_P=1 on (1-3eta)P, |grad tau_P|<=C2^{m_k}.

*Pairs.* For S in D_{n_k} and |A_0|<=1 define (g,A) on the descendants of S in D_{n_l}, l>=k: on S it is (1,A_0); in (R) g(P')=g(P), A(P')=A(P)+g(P)c_P tau_P(centre of P'); in (B) A(P')=A(P), g(P')=g_-+ as in (4.1); in (S) nothing changes. Since |W-a|=delta>1 in (B), |g|+|A| <= G for all these pairs, where G depends only on N and s (not on eta, m_k, n_k).

*Choice of eta and of the scales.* eta := c_d/(N_s G^s) with c_d small; then successively m_k with 2^{-m_k}<=eta 2^{-n_{k-1}}/4, and n_k>=n_{k-1}+nu, n_k>=m_k with N_s G 2^{m_k-n_k}<=1.

*The functions.* Let QQ:={Q dyadic, Q in Q_0, ell(Q)>=2^{-n_\*}}. For Q in QQ let k=k(Q) be such that 2^{-n_k}<=ell(Q)<2^{-n_{k-1}} (k=0 for Q=Q_0). For each S in D_{n_k}, S in Q, start a pair with (1,A_0(S)), A_0(S):=(T_k^{P}1_Q)(centre of S), P in D_{n_{k-1}} the cube containing Q (A_0:=0 if k=0); |A_0|<=1. Let g_Q(R),A_Q(R) be the final values on R in D_{n_\*}, R in Q, and b_Q^0:=sum_R g_Q(R)1_R.

**Lemma B.** (B1) avg_S b_Q^0=1 for all S as above, so avg_Q b_Q^0=1. (B2) sum_{R in Q}|R|(|g_Q(R)|^s+|A_Q(R)|^s) <= C|Q|. (B3) |T_0 b_Q^0-A_Q(R)|<=C on every R in Q. (B4) |g_Q|+|A_Q|<=G. (B5) |T_0 1_Q|<=C if ell(Q)<2^{-n_\*}. (B6) There is a cube P_0 with |T_0 1_{P_0}|>=L-C on a subset of measure >=|P_0|/2.

*Proof.* (B1): by (4.1) and the exact proportions in (B), avg over any P in D_{n_l} of the final g equals the value of g at level l. (B2): the descendants R of S without dead ancestors correspond to paths of the scheme, and the measure of those that follow a given path is at most |S| times its probability; so their contribution is <= C|S| by Lemma A. In each step the dead children of P have measure <= C_d eta|P|, so all dead cubes in S have measure <= C_d eta N_s|S| and contribute <= 2G^s C_d eta N_s|S|<=|S|. If S itself is dead or stopped, the claim is trivial. (B3): let x in R in Q. For l<k(Q), |T_l b_Q^0|<=C2^{m_l d}int_Q|b_Q^0|<=C2^{m_l d}|Q|, and sum_{l<k}2^{m_l d}|Q|<=C since ell(Q)<2^{-n_{k-1}}<=2^{-m_{k-1}}. For l>k(Q) let P in D_{n_{l-1}} contain x; T_l^{P'}b_Q^0(x)=0 for the other P'. In case (R) the function b_Q^0-g(P) has mean zero on each child of P in D_{n_l}; the kernel at x varies by at most C2^{m_l(d+1)}2^{-n_l} on such a child; hence T_l^P b_Q^0(x)=g(P)c_P tau_P(x)+O(G2^{m_l-n_l}), and replacing tau_P(x) by its value at the centre of the child containing x costs again O(G2^{m_l-n_l}). For l=k(Q) use in the same way that b_Q^0 has mean 1 on each S. The errors sum up to at most C N_s G max 2^{m_l-n_l}<=C. (B5): |T_0 1_Q|<=C sum_l 2^{m_l d}|Q|<=C. (B6): during the first L steps the start state runs from W=0 to W=L. Let P_0 in D_{n_L} be a non-dead cube, so W=L=w. For x in a non-dead R in P_0, T_0 1_{P_0}(x)=O(1)+W_R-L. With probability >=1-pi-2pi^2 the first branching is "toward" and there is no exit; then |W_R-0|<=1 at the end. The dead part of P_0 has proportion <=1/8. QED

(In particular ||T_0||>=cL, and T_0 has buffered (s,s)-accretive systems for every s<2, in every dimension d>=1. So in the theorem of Hytonen-Nazarov the exponents q', p' of T b_Q, T\*b_Q cannot be replaced by p, q when p,q<2, although this is allowed when T is replaced by its maximal truncation, by their Theorem 2.13.)

### 4.3 Finite rank kernels with prescribed values

**Lemma C.** Let U be a set of diameter <=C rho, let f_a (a=1..k), f'_b (b=1..k') be functions on U, F_a,F'_b>0, and let n_a,n'_b in C_c^infty(U) with <n_a,f_c>=delta_{ac}, <n'_b,f'_c>=delta_{bc}, |d^gamma n_a|<=C rho^{-d-|gamma|}/F_a, |d^gamma n'_b|<=C rho^{-d-|gamma|}/F'_b for |gamma|<=1. Let beta_a,beta'_b in C_c^infty(U), |d^gamma beta_a|<=C F_a rho^{-|gamma|}, |d^gamma beta'_b|<=C F'_b rho^{-|gamma|}, |<beta_a,f'_b>| <= C F_aF'_b rho^d, and suppose the *compatibility conditions* <beta_a,f'_b>=<f_a,beta'_b> for all a,b. Then

 K(x,y):=sum_a beta_a(x)n_a(y)+sum_b n'_b(x)beta'_b(y)-sum_{a,b}<beta_a,f'_b>n'_b(x)n_a(y)

is a rho-kernel supported in U x U, with T_K f_a=beta_a and T_K\* f'_b=beta'_b.

*Proof.* T_K f_c=beta_c+sum_b n'_b<beta'_b,f_c>-sum_b<beta_c,f'_b>n'_b=beta_c; the other identity is symmetric; the bounds are obvious. QED

### 4.4 The operator T_1

Let m_\*>n_\* (chosen in 4.5), ell:=2^{-m_\*}, PP:={P in D_{m_\*}: P in Q_0}. Fix eps>0, depending on d,p,q only, so small that with

 alpha:=d/p-eps, alpha':=d/q-eps, E:=rho_0^{-(d-1)/p+eps}, E':=rho_0^{-(d-1)/q+eps}

we have alpha+alpha'>=d, eps<1/2 and EE'rho_0^d>=1 for all rho_0 in (0,1). **The last condition is possible because (d-1)(1/p+1/q)>d.** Then also E<=rho_0^{-alpha}, E'<=rho_0^{-alpha'}. Let J be a large integer (chosen last), rho_0:=2^{-J-4}.

*Balls in the cubes.* For P in PP with centre x_P let B_0^P:=B(x_P-ell e_d/4, ell/16), B_i^P:=B(x_P+2^{-i-1}ell e_d, 2^{-i-4}ell), 1<=i<=J: disjoint balls. Let chi_P(x)=chi((x-x_P)/ell), chi in C_c^infty((-5/8,5/8)^d), sum_{z in Z^d}chi(.-z)=1; so chi_P=1 on all these balls, and chi_{P'}=0 there for P'≠P. On every ball B let u_B:=sign of (x-centre)·e_1.

*Functions on P.* e_1^P:=varpi on P minus the balls B_i^P (1<=i<=J), e_1^P:=kappa 2^{i alpha} on B_i^P, 1<=i<=J; e_2^P:=u_B on B=B_0^P, kappa 2^{i alpha}u_B on B=B_i^P (1<=i<=J), and 0 elsewhere. Here kappa=kappa(d,p,q)>0 is small and varpi in [1/2,2] is such that avg_P e_1^P=1; avg_P e_2^P=0. As alpha p<d, ||e_1^P||_p+||e_2^P||_p<=C|P|^{1/p}. Let e_1'^P,e_2'^P be defined in the same way with alpha',varpi' (norms in L^q).

*Curves and necklaces.* For P in PP let R_1,...,R_m=Q_0 be the cubes of QQ that contain P, increasing. Let Gamma_P be a smooth embedded curve that starts at x_P in the direction e_1, leaves P, and leaves R_1, R_2,..., R_m one after the other: it crosses the boundary of each R_i exactly once, transversally, at a point z_i, the points z_i are different, and it ends outside Q_0 (inside 2Q_0). This is possible: R_i has faces in the interior of R_{i+1}, and R_{i+1} minus R_i is connected. Since d>=3 we may choose the curves Gamma_P (P in PP, a finite set) pairwise disjoint and such that Gamma_P does not meet the balls B_i^{P'}, nor x_{P'} for P'≠P. (The balls B_i^P, i=0,...,J, lie in a convex neighbourhood of a segment, on the line x_P+R e_d; the initial segment of Gamma_P in the direction e_1 does not meet them.) The curves do not depend on J. For J large, choose balls B_{J+1}^P,...,B_{M_P}^P of radius rho:=rho_0 ell with centres on Gamma_P, with consecutive distances between 3rho and 6rho, the first one at distance <=C rho from x_P, such that all balls B_i^P (P in PP, i>=0) are disjoint, no ball B_i^P, i>J, meets the boundary of a cube R_1,..,R_m of QQ containing P, and only the last ball is outside Q_0. On these balls put e_1^P:=E, e_2^P:=E u_B, e_1'^P:=E', e_2'^P:=E'u_B. Let NN be the union of all balls B_i^P, i>J.

*Links.* Fix P and omit it. Let theta_i in C_c^infty(B_i), 0<=theta_i<=1, be a fixed radial profile (rescaled). Then <theta_i,e_2>=<theta_i,e_2'>=0. Put t_i:=|P|/<theta_{i+1},e_1'>, t'_i:=|P|/<theta_{i+1},e_1>,

 beta_0:=-chi_P+t_0theta_1, beta_i:=-t_{i-1}theta_i+t_i theta_{i+1} (i>=1), and beta'_i similarly with t'. (4.4)

Sizes: t_{i-1}<=C2^{(i+4)d}2^{-i alpha'}<=C2^{i alpha} for i<=J, and t_{i-1}<=C/(E'rho_0^d)<=C E for i>J: always at most C times the size of e_2 on B_i; similarly for t'. In addition the size of e_2 on B_{i+1} is at most C times its size on B_i.

We apply Lemma C on U_0:=2P (rho=ell) and U_i:=B_i union B_{i+1}, i>=1 (rho=2^{-i}ell for i<=J, rho=rho_0 ell for i>J).

(L0) On U_0: f_1=e_1^{per}, f_2=e_2^{per}, the sums over all P' in D_{m_\*} (also outside Q_0) of the functions e_1^{P'}, e_2^{P'} on P' (without necklaces); f'_b similarly; targets 0, beta_0 for f_1,f_2 and 0, beta'_0 for f'_1,f'_2. The n_a,n'_b are supported in B_0 (where e_1=varpi, e_2=u_B): n_1 radial, n_2 odd in the direction e_1. Compatibility: by periodicity and sum chi_{P'}=1, <chi_P,e_1'^{per}>=int_P e_1'^{per}=|P|, <chi_P,e_1^{per}>=|P|, <chi_P,e_2^{per}>=<chi_P,e_2'^{per}>=0. Hence <beta_0,f'_1>=-|P|+|P|=0=<f_2,0>, <f_1,beta'_0>=0, <beta_0,f'_2>=0=<f_2,beta'_0>.

(Li) On U_i, i>=1: f_a=e_a, f'_b=e'_b, targets 0,beta_i and 0,beta'_i; n_a,n'_b supported in B_i. Compatibility: <beta_i,e_1'>=-|P|+|P|=0, <e_1,beta'_i>=0, <beta_i,e_2'>=0=<e_2,beta'_i>.

(X) *Exit links.* Let R be one of the cubes R_1,...,R_m and let i=i_R(P)>J be the index with B_i in R, B_{i+1} outside R. Different R have different i. Let (g,A):=(g_R(P),A_R(P)) be the values of the pair of R on the cube of D_{n_\*} that contains P, and V:=g e_1+A e_2, V':=g e_1'+A e_2'. If (g,A)=(0,0) use (Li). Otherwise we use on U_i the functions f_1=e_1, f_2=e_2, f_3=V1_{B_{i+1}}; f'_1=e_1', f'_2=e_2', f'_3=V'1_{B_{i+1}} with the targets

 0, beta_i, psi; 0, beta'_i, psi', psi:=g|P|theta^\*, psi':=g|P|theta'^\*,

where theta^\*,theta'^\* in C_c^infty(B_{i+1}) are odd profiles with <theta^\*,e_1'>=0, <theta^\*,e_2'>=1, <theta'^\*,e_1>=0, <theta'^\*,e_2>=1. Compatibility of the new pairs: 
<beta_3,f'_1>=<psi,e_1'>=0=<f_3,0>;
<beta_3,f'_2>=<psi,e_2'>=g|P| and <f_3,beta'_i>=t'_i<V1_{B_{i+1}},theta_{i+1}>=t'_i g<e_1,theta_{i+1}>=g|P|;
symmetrically <f_1,beta'_3>=0=<0,f'_3> and <f_2,beta'_3>=g|P|=<beta_i,f'_3>;
<beta_3,f'_3>=<psi,V'>=A g|P| and <f_3,beta'_3>=<V,psi'>=A g|P|.
(**Here it is used that b^1_R and b^2_R have the same coefficients (g,A)**, i.e. that T_0 is symmetric and the same pairs serve for T_0 and T_0\*.)
With |V|:=(g^2+A^2)^{1/2}: sizes F_3=E|V|, F'_3=E'|V|, |psi|<=C|g|/(E'rho_0^d)<=C E|V|. Dual functions: n_1,n_2 in C_c^infty(B_i) dual to e_1,e_2 on B_i as before (they vanish on B_{i+1}); if n_1^+,n_2^+ are the corresponding functions on B_{i+1}, then n_3:=|V|^{-2}(g(n_1^+-n_1)+A(n_2^+-n_2)). Then <n_3,e_a>=0 and <n_3,V1_{B_{i+1}}>=1.

Let K_i^P (0<=i<M_P) be the kernels obtained and T_1:=sum_{P in PP}sum_i T_{K_i^P}. The supports of K_i^P, i>=1, are contained in U_i x U_i with disjoint balls, those of K_0^P in 2P x 2P; so every point (x,y) lies in at most C supports, T_1 has a kernel in C_c^infty which satisfies the standard estimates with a constant C(d,p,q), and

 sum_{P,i}int|K_i^P(x,y)|dy<=C for all x, and the same with x,y interchanged. (4.5)

### 4.5 Conclusion

T:=T_0+T_1. For Q in QQ and P in PP, P in Q, let g_Q(P),A_Q(P) be the values on the cube of D_{n_\*} containing P. Define

 f_Q^1:=sum_{P in Q}(g_Q(P)e_1^P+A_Q(P)e_2^P)1_{P minus NN} + sum_{P in Q}sum_{i>J, B_i^P in Q}(g_Q(P)e_1^P+A_Q(P)e_2^P)1_{B_i^P}, b_Q^1:=f_Q^1/avg_Q f_Q^1,

and f_Q^2,b_Q^2 with e_1',e_2' in place of e_1,e_2 (same coefficients). For the other dyadic cubes: b_Q^1=b_Q^2:=1_Q if ell(Q)<2^{-n_\*} or Q is disjoint from Q_0, and b_Q^1=b_Q^2:=(|Q|/|Q minus 2Q_0|)1_{Q minus 2Q_0} if Q strictly contains Q_0.

*Order of the choices.* N (that is L); eta; m_k,n_k; then m_\*; then the curves; then J->infty. The following quantities tend to 0 as J->infty, everything else being fixed: |NN|, and int_{NN}(|f_Q^1|+|f_Q^2|), int_{NN}|f_Q^1|^p, int_{NN}|f_Q^2|^q. Indeed the number of necklace balls is <=C'/rho_0 with C' independent of J, and E^p rho_0^d/rho_0=rho_0^{eps p}. We write o(1) for such terms. Note that e_1^{P'}=varpi, e_2^{P'}=0 on P' intersected with NN.

(1) *Size.* ||f_Q^1||_p^p<=C sum_{P in Q}|P|(|g_Q(P)|^p+|A_Q(P)|^p)+o(1)<=C|Q| by (B2) and p<=s; avg_Q f_Q^1=avg_Q b_Q^0+o(1)=1+o(1). The same for f_Q^2 in L^q. Clearly supp f_Q^i in Q.

(2) *T_0 f_Q^1.* On each P in Q the function sum_a(...)-b_Q^0 (before removing NN) has mean zero and L^1 norm <=C G|P|. As the kernel of T_0 is a fixed smooth function, T_0(f_Q^1-b_Q^0)=O(C(T_0)G ell)+o(1), which is O(1) if m_\* is large. By (B3), T_0 f_Q^1=A_Q(R)+O(1) on R in Q, R in D_{n_\*}.

(3) *T_1 f_Q^1 on Q.* Call P in Q *good* if all cubes of D_{m_\*} meeting 2P lie in the same cube of D_{n_\*} as P; the coefficients (g_Q,A_Q) are constant on their union. For good P, by (L0), T_{K_0^P}f_Q^1=A_Q(P)beta_0^P+o(1). If P is not good, |T_{K_0^P}f_Q^1|<=C G+o(1), and it is supported in 2P. If P is not contained in Q, then f_Q^1=0 on B_0^P, so T_{K_0^P}f_Q^1 is supported in B_0^P (see the form of K_0^P: beta_a(x)n_a(y), n'_b(x)n_a(y) vanish for y outside B_0^P, and n'_b(x)beta'_b(y) vanishes for x outside B_0^P), which is disjoint from Q.
Let i>=1. If P is not in Q, then f_Q^1=0 on U_i^P and T_{K_i^P}f_Q^1=0. Let P in Q and i_Q=i_Q(P). For i<i_Q, f_Q^1=g_Q(P)e_1+A_Q(P)e_2 on U_i, so T_{K_i^P}f_Q^1=A_Q(P)beta_i. For i>i_Q, U_i is disjoint from Q (Gamma_P crosses the boundary of Q once), so K_i^P(x,y)=0 for x in Q. For i=i_Q, f_Q^1=V-V1_{B_{i+1}} on U_i, so by (X) T_{K_i^P}f_Q^1=A_Q(P)beta_i-psi, which on Q equals -A_Q(P)t_{i-1}theta_i.
By (4.4) the sum telescopes: for good P, sum_i T_{K_i^P}f_Q^1=-A_Q(P)chi_P+o(1) on Q. Since sum_P chi_P=1, we get T_1 f_Q^1=-A_Q(R)+o(1) at all points of R in Q except for a set of points at distance <=C ell from the boundaries of the cubes R; on the exceptional set |T_1 f_Q^1|<=C G+o(1).

(4) Adding (2) and (3): |T f_Q^1|<=C on Q except on a set of measure <=C2^{n_\*-m_\*}|Q|, where |T f_Q^1|<=C G. If m_\* is so large that G^u 2^{n_\*-m_\*}<=1, then ||1_Q T b_Q^1||_{L^u}<=C|Q|^{1/u}, u=max(p',q'). All relations are symmetric (T_0=T_0\*, and (L0),(Li),(X) are symmetric in the two families), so ||1_Q T\* b_Q^2||_{L^u}<=C|Q|^{1/u}.

(5) *Other cubes.* If ell(Q)<2^{-n_\*} or Q is disjoint from Q_0: |T_0 1_Q|<=C by (B5) (resp. =0), |T_1 1_Q|<=C by (4.5). If Q strictly contains Q_0, then |Q minus 2Q_0|>=c|Q| and T b_Q=0, because the kernel of T is supported in 2Q_0 x 2Q_0.

(6) *Norm.* With P_0 of (B6) and (4.5), |T1_{P_0}|>=L-C on a set of measure >=|P_0|/2, so ||T||_{2->2}>=(L-C)/2. Since L=2^N is arbitrary and all other constants depend only on d,p,q, Theorem 3 is proved. QED

## 5. All exponents: for d>=3 the condition 1/p+1/q <= 1+1/(d-1) is necessary

**Theorem 4.** The statement of Theorem 3 holds for all p,q in (1,infty) with 1/p+1/q > 1+1/(d-1), d>=3.

After Theorem 3, and because the roles of T and T\* can be interchanged, let p<2<=q. We describe the changes in Section 4. Now T_0 is not symmetric, and there are different pairs (g,A) for T_0 and (h,B) for T_0\*. C denotes constants depending on d,p,q, u:=max(p',q').

### 5.1 The mixed scheme

Since 1/p+1/q>1, we have (p-1)(q-1)<1. Choose a rational theta in (0,1) with p-1<theta<1/(q-1), and integers k_1,k_2>=1 with k_2/(k_1+k_2)=theta, so large that

 k_1(1-p)+k_2(2-p) = (k_1+k_2)(theta-(p-1)) > p/2, k_1+k_2(2-q) = (k_1+k_2)(1-theta(q-1)) > q/2. (5.1)

The visits along a path are numbered 1,2,3,... A visit is *symmetric* if its number is congruent to one of 1,...,2k_2 modulo 2k_2+k_1, and *one-sided* otherwise. The scheme is the one of 4.1 (with pi=2^{-nu}, nu=nu(p,q) large), with one addition: at the entrance of a one-sided visit (there W=a; Lam=2^{N-n}), first t:=Lam^2 *extra steps* are made. In each of them W does not change and a number z in [-1,1] is drawn, independently of the past; the law of z is that of cos(2 pi U), U uniformly distributed on {(i-1/2)/M: i=1..M} for some even M>=4 (which may depend on the step); so E z=0, E z^2=1/2. The number of remaining extra steps belongs to the state.

In runs and at branchings both pairs change as in 4.1 (for (h,B) replace (g,A) by (h,B) in (4.1)). In an extra step, if t' extra steps (including this one) remain,

 g -> g, A -> A+zg; h -> h+ez, B -> B+e/2, where e:=-2B/t'. (5.2)

Then e is constant during the extra steps of a visit, and B=0 after the last one. g and h are martingales.

**Lemma A'.** For all states X that can be reached (also with remaining extra steps) and all |A_0|,|B_0|<=1, the pairs started at X with (1,A_0), (1,B_0) satisfy E(|g_end|^p+|A_end|^p)<=C, E(|h_end|^q+|B_end|^q)<=C, uniformly in N.

*Proof.* Entrance data (at W=a, before the extra steps): w=-sigma A/Lam, v=g-w; w'=-sigma B/Lam, v'=h-w'. For V=(v,w) write |V|_p^p=|v|^p+|w|^p.

*Symmetric visit.* With Phi_p:=|v|^p+pi^{-p/2}|w|^p, the computation (4.2) gives, for every p in (1,infty), E[Phi_p(next)]<=C pi^{1-p/2}Phi_p: indeed pi·2^{p-1}pi^{-p}|w|^p=2^{p-1}pi^{1-p/2}·pi^{-p/2}|w|^p, and the coefficient of |v|^p is 2^{p-1}pi+2^p pi^{1-p/2}+2pi^2+2^{p+1}pi^{2-p/2}. The same holds for (v',w') and q.

*One-sided visit.* Let xi be the sum of the t=Lam^2 numbers z and G:=xi/Lam; E|G|^m<=C_m for all m. After the extra steps A has become A+g xi, so (v,w) is replaced by (v+sigma gG, w-sigma gG), g=v+w; and B=0, e=-2B/t=2sigma w'/Lam, so (v',w') is replaced by (h+2sigma w'G, 0). Now apply (a),(b),(c) of 4.1. For the first side this gives E|V_next|_p^p<=C pi^{1-p}|V|_p^p. For the second side, since the new w' is 0, the next data are in both cases (a),(b) equal to (-v',2v') with v'=h+2sigma w'G; the total probability is <=pi+2pi^2, so E|V'_next|_q^q<=C pi|V'|_q^q.

*Super-cycle* = k_1 one-sided and 2k_2 symmetric visits. As |V|_p^p<=Phi_p<=pi^{-p/2}|V|_p^p, the expectation of |V|_p^p is multiplied by at most C^{k_1+2k_2}pi^{k_1(1-p)+k_2(2-p)-p/2}, and that of |V'|_q^q by at most C^{k_1+2k_2}pi^{k_1+k_2(2-q)-q/2}. By (5.1) both factors are <=1/2 if pi is small. Within a super-cycle all these expectations are at most multiplied by C(pi). Hence the sum over all visits of E(|V|_p^p+|V'|_q^q) is at most C times its value at the first entrance, and by (c) the end values are controlled.

*First visit.* If X has no remaining extra steps, the argument of Lemma A applies to both pairs. If X has t'>=1 remaining extra steps, then after them A=A_0+xi' with E|xi'|^p<=C Lam^p, B=0 and |h-1|=|2B_0xi'/t'|<=2; so the data at the entrance have bounded moments. QED

### 5.2 The operator T_0

As in 4.2, with N_s:=(N+2)(L+2+L^2) and with a function phi that satisfies in addition int phi(x)cos(2 pi x_1)dx=int phi(x)cos(4 pi x_1)dx=0 (e.g. phi=phi_0 \* (uniform measure on {tau e_1:|tau|<=1/2}), phi_0 supported in B(0,1/2)). There is one more kind of step.

* (E) P in D_{n_{k-1}} has a state with remaining extra steps: T_k^P has the kernel zeta_P(x)zeta_P(y)cos(2 pi 2^{m_k}x_1)2^{m_k d}phi(2^{m_k}(x-y)). The child P' in D_{n_k} is alive if it lies in a cube of D_{m_k} contained in (1-3eta)P; then it carries the number z_{P'}:=cos(2 pi 2^{m_k}(x_{P'})_1), x_{P'} the centre, and the corresponding state. The other children are dead.

This is a 2^{-m_k}-kernel. For x in the core, T_k^P 1(x)=cos(2 pi 2^{m_k}x_1) and T_k^{P\*}1(x)=0, T_k^{P\*}(cos(2 pi 2^{m_k}·_1))(x)=1/2 (as cos^2=(1+cos(2·))/2). In every cube of D_{m_k} the numbers z_{P'} have the law described above; so sum_{P' in P}z_{P'}=0, and the values along a random path are independent.

*Pairs.* In (E): g(P')=g(P), h(P')=h(P)+e z_{P'} for all children, A(P'):=A(P)+g(P)T_k^P 1(x_{P'}), and B(P'):=B(P)+e/2 for living children, B(P'):=B(P)+T_k^{P\*}(h(P)+e sum_{P''}z_{P''}1_{P''})(x_{P'}) for dead ones. In (R): as before for both pairs (T_k^P is symmetric there). G is a bound for |g|+|A|+|h|+|B|; it depends only on N,p,q. eta and the scales are chosen as in 4.2 with G^{q} and G^p in place of G^s.

For Q in QQ start on S in D_{n_k}, S in Q (k=k(Q)), the pairs (1,A_0(S)), (1,B_0(S)) with A_0(S)=T_k^P 1_Q(x_S), B_0(S)=T_k^{P\*}1_Q(x_S). We get final values g_Q,A_Q,h_Q,B_Q on the cubes R in D_{n_\*} and b_Q^{1,0}:=sum g_Q(R)1_R, b_Q^{2,0}:=sum h_Q(R)1_R.

**Lemma B'.** (B1) avg_Q b_Q^{1,0}=avg_Q b_Q^{2,0}=1. (B2) sum_{R in Q}|R|(|g_Q|^p+|A_Q|^p+|h_Q|^q+|B_Q|^q)<=C|Q|. (B3) |T_0b_Q^{1,0}-A_Q|<=C and |T_0\*b_Q^{2,0}-B_Q|<=C on Q. (B5) |T_01_Q|+|T_0\*1_Q|<=C if ell(Q)<2^{-n_\*}. (B6) as in Lemma B.

*Proof.* As for Lemma B. The only new point is (B3) in a step (E). There b_Q^{1,0} equals g(P) plus a function with mean zero on every P' in D_{n_k}; so T_k^Pb_Q^{1,0}(x)=g(P)T_k^P1(x)+O(G2^{m_k-n_k}). And b_Q^{2,0} equals h(P)+e sum z_{P'}1_{P'} plus a function with mean zero on every P'; since z_{P'} differs from cos(2 pi 2^{m_k}x_1) on P' by O(2^{m_k-n_k}), T_k^{P\*}b_Q^{2,0}=e/2+O(G2^{m_k-n_k}) in the core. For (B6) note that the first visit is symmetric. QED

*Normalisation.* Put alpha_Q:=|Q|^{-1}int_Q(g_QB_Q-h_QA_Q). Since int_Q(b_Q^{2,0}T_0b_Q^{1,0}-b_Q^{1,0}T_0\*b_Q^{2,0})=0, (B3) and (B2) give |alpha_Q|<=C. **From now on A_Q denotes the old A_Q plus the constant alpha_Q.** Then (B2),(B3) remain true, and since int_Q h_Q=|Q|,

 int_Q N_Q=0, N_Q:=h_QA_Q-g_QB_Q. (5.3)

(In Section 4, N_Q was identically 0.)

### 5.3 The operator T_1: horizontal necklaces

Everything in 4.4 up to (Li) is unchanged, except that eps is chosen so small that EE'rho_0^d=rho_0^{-c_0} with c_0=c_0(d,p,q)>0. Only the exit links have to be changed, because the coefficients of b_Q^1 and b_Q^2 at P are now g=g_Q(P), A=A_Q(P), h=h_Q(P), B=B_Q(P), and the flux N_Q(P)|P| need not vanish.

*Horizontal necklaces.* For Q in QQ let P^1,...,P^M be the cubes of PP in Q, z^l the point where Gamma_{P^l} leaves Q, and F_l:=sum_{i<=l}|P^i|N_Q(P^i); so F_0=F_M=0 by (5.3), |F_l|<=2G^2. For 1<=l<M join z^l to z^{l+1} by a smooth curve Gamma^Q_l in the interior of Q (except for the end points). Since d>=3, all these curves (for all Q in QQ) and all curves Gamma_P can be chosen disjoint, except that Gamma^Q_{l-1}, Gamma^Q_l, Gamma_{P^l} meet at z^l, where they form a fixed configuration of three different directions; they avoid the balls B_i^P (i>=0) and the points x_P as in 4.4, and they do not depend on J. Put disjoint balls of radius rho along Gamma^Q_l as in 4.4 (from distance C rho of z^l to distance C rho of z^{l+1}); call them the balls of H^Q_l; add them to NN. On these balls define

 b_Q^1:=E, b_Q^2:=E', and b_R^1=b_R^2:=0 for R in QQ, R≠Q (before the normalisation of the mean).

For a ball H let theta_H be the bump, and s_l:=F_l/<theta_H,E'>; |s_l|<=C G^2/(E'rho^d)<=E if J is large (c_0>0).

(H) *Links of H^Q_l.* For consecutive balls H,H' use Lemma C on U=H union H' with f_1=E1_U, f'_1=E'1_U and the targets -s_l theta_H+s_l theta_{H'} and 0. Compatibility: -F_l+F_l=0=0.

(X') *Exit link of (P,Q), P=P^l.* Let i=i_Q(P), let H^- be the last ball of H^Q_{l-1} (if l>1) and H^+ the first ball of H^Q_l (if l<M), U:=B_i union B_{i+1} union H^- union H^+, diam U<=C rho. Put V:=g e_1+A e_2, V':=h e_1'+B e_2' and use the functions

 f_1=e_1, f_2=e_2, f_3=V1_{B_i}+E1_{H^- union H^+}; f'_1=e_1', f'_2=e_2', f'_3=V'1_{B_i}+E'1_{H^- union H^+}

(e_a,e'_b vanish on H^-,H^+) with the targets 0, beta_i, beta_3; 0, beta'_i, beta'_3, where

 beta_3:=-A t_{i-1}theta_i - s_{l-1}theta_{H^-} + s_l theta_{H^+} + psi, beta'_3:=-B t'_{i-1}theta_i + psi',

psi,psi' in C_c^infty(B_{i+1}), <psi,e_1'>=A|P|, <psi,e_2'>=-g|P|, <psi',e_1>=B|P|, <psi',e_2>=-h|P|.

Compatibility (recall t_{i-1}<theta_i,e_1'>=|P|=t'_{i-1}<theta_i,e_1>, <theta_i,e_2>=<theta_i,e_2'>=0):
<beta_3,f'_1>=-A|P|+<psi,e_1'>=0; 
<beta_3,f'_2>=<psi,e_2'>=-g|P| and <f_3,beta'_i>=-t'_{i-1}<V1_{B_i},theta_i>=-g|P|;
<f_1,beta'_3>=-B|P|+B|P|=0; <f_2,beta'_3>=-h|P| and <beta_i,f'_3>=-t_{i-1}<theta_i,V'>=-h|P|;
<beta_3,f'_3>=-Ah|P|-F_{l-1}+F_l and <f_3,beta'_3>=-Bg|P|; these are equal because F_l-F_{l-1}=N_Q(P)|P|=(hA-gB)|P|.

Dual functions: n_1,n_2 supported in B_{i+1}, dual to e_1,e_2 there (they annihilate f_3). If |V|:=(g^2+A^2)^{1/2}<=1, let n_3 be supported in H^+ or H^- with <n_3,E>=1; if |V|>1, let n_3:=|V|^{-2}(g(n_1^i-n_1)+A(n_2^i-n_2)), where n_1^i,n_2^i are supported in B_i and dual to e_1,e_2 there. In both cases <n_3,f_3>=1, <n_3,e_a>=0, and the size F_3=E(1+|V|) is admissible in Lemma C, because |A|t_{i-1}<=C|V|E, |s_l|<=E, |psi|<=C|V|/(E'rho_0^d)<=C|V|E. The same for f'_3.

T_1 is the sum of all kernels of (L0),(Li),(X'),(H); it satisfies the standard estimates with constant C(d,p,q), and (4.5) holds.

### 5.4 Conclusion

Define b_Q^1,b_Q^2 as in 4.5, with coefficients (g_Q,A_Q) for b^1 and (h_Q,B_Q) for b^2, and with the additional values E, E' on the balls of H^Q_l, 1<=l<M (then normalise the mean). The additional contributions to the norms are o(1) as J->infty. The verification of 4.5 goes through:

* b_Q^1 on Q: for P in Q the sum over the links telescopes to -A_Q(P)chi_P+o(1) on the balls B_i^P (in (X') the term psi lives in B_{i+1}^P, outside Q); on the balls of H^Q_l the terms s_l theta_H cancel (links (H) and the two adjacent exit links). In the same way T_1\*b_Q^2=-B_Q(P)chi_P+o(1), and on the balls of H^Q_l it is 0.
* Balls of necklaces H^R_l, R≠Q: b_Q^1=0 there. If R is strictly contained in Q, then on the exit links of (P,R) b_Q^1=g_Qe_1+A_Qe_2 on B_i^P union B_{i+1}^P and 0 on H^+-, so T b_Q^1=A_Q(P)beta_i there: nothing is produced on the balls of H^R_l. If R is not contained in Q, then b_Q^1 vanishes on all balls of the links (H) and (X') of R: for R strictly containing Q, P in Q, because the chain of b_Q^1 stops at B_{i_Q}^P with i_Q<i_R; for R disjoint from Q this is clear.

So ||1_QTb_Q^1||_{L^u}+||1_QT\*b_Q^2||_{L^u}<=C|Q|^{1/u} for all Q in QQ as in 4.5(4). The other cubes and the lower bound ||T||>=(L-C)/2 are treated as in 4.5(5),(6). QED

**Corollary (complete answer).** Let d>=1, p,q in (1,infty). The local Tb theorem with unbuffered testing conditions on dyadic cubes ("T has a (p,q')-accretive system, T\* has a (q,p')-accretive system ==> ||T||_{2->2}<=C") is true if d<=2, and for d>=3 it is true if and only if 1/p+1/q<=1+1/(d-1).

## 6. Remarks

1. *Why 1+1/(d-1).* A cut-off phi_Q costs one derivative along the set where b is concentrated. If b is concentrated near points, phi_Q can be made constant there at no cost; the worst case is concentration along curves, which cannot be avoided by a function that has to pass from 0 to 1. Transversally to a curve one has the dimension d-1, hence the Sobolev exponent 1/q'=1/p-1/(d-1). The necklaces of Section 4 realise this worst case.

2. *Degenerate cases and sanity checks.* For 1/p+1/q<=1 the theorem reduces to the known case (buffering is automatic by Hardy's inequality). For d=1 the cut-off lemma is trivial since [T,phi] has a bounded kernel. The counterexample is not in conflict with the buffered theorem: T b_Q is as large as E|V| on the balls B_{i_Q+1}^P just outside Q, and E^{q'}rho_0^{d}·(number of P) is unbounded as J->infty. It is not in conflict with Theorem 2.13 of Hytonen-Nazarov either: T_# b_Q>=cL on most of Q for suitable Q.

3. *Range of validity of the negative result.* It is proved for the formulation of the source paper: one operator with a (qualitatively) bounded kernel, test functions indexed by the standard dyadic cubes, constants that do not depend on the qualitative bound. It is **not** claimed (a) for systems indexed by all cubes (or balls) of R^d, nor (b) under the stronger hypothesis that the same b_Q satisfy the testing conditions for all truncations T_eps uniformly in eps. The positive result (Theorem 2) of course covers these stronger hypotheses.

4. *By-product.* T_0 of Section 4.2 shows, in every dimension d>=1 and for every s<2, that (s,s)-accretive systems for T and T\* (even buffered ones) do not imply the boundedness of T, while (s,s)-accretive systems for T_# and (T\*)_# do (Theorem 2.13 of the source paper). For s=2 they do imply it.

## 7. Computer checks (folder code_blind_A)

* check_walk.py: exact dynamic programming for the scheme of 4.1. The supremum over all birth states of E(|g_end|^s+|A_end|^s) is constant in N for N=20..120 for s=1.1,1.2,1.5,1.7,1.8 (with pi=2^{-5}..2^{-30}); for s=2 and s=2.2 it grows exponentially in N, as it must.
* check_operator.py: the operator T_0 on the explicit probability tree (dyadic version): T_0b_Q=A_Q up to rounding errors for all birth positions; ||T_0|| ~ 0.54 L.
* check_necklace.py: Lemma C, links (L0),(Li),(X) of 4.4 in a finite model: all identities hold up to rounding, also for several nested exit links; sizes |K_i|rho_i^d on the necklace.
* check_mixed.py: growth factors of the super-cycle of 5.1; the powers of pi agree with the exponents in (5.1).
* check_horizontal.py: links (H),(X') of 5.3 for two nested cubes, five cubes P and random data with (5.3): T b_Q^1=-A_Qchi_P and T\*b_Q^2=-B_Qchi_P on Q up to rounding errors.

The checks are only a protection against algebraic mistakes; the proofs do not use them.

## 8. Literature

Checked: arXiv listing and web search on 21-22 December 2026.
* Hytonen-Nazarov, arXiv:1206.0907 (Adv. Math. 372 (2020)): buffered theorem for all p,q; they state that their argument "still requires the buffering for general exponents".
* Auscher-Yang (BCR algorithm and the T(b) theorem), Auscher-Routin, arXiv:1011.1747: 1/p+1/q<=1, and general exponents under additional weak boundedness type conditions.
* Martikainen-Mourgoglou-Tolsa, arXiv:1512.02950: Cotlar type inequality without buffer if 1/p+1/q<1+1/(np) and 1/p+1/q<1+1/(nq), p,q in (1,2] (measures of order n; test functions on all cubes with small boundary). Together with Theorem 2.13 of Hytonen-Nazarov this covers d=1, and for Lebesgue measure in R^d the range 1/p+1/q<1+1/(d max(p,q)).
* arXiv:2610.40135 (October 2026), Corollary 1.5: the same range for general kernels on geometrically doubling spaces; the authors write that they do not know whether the unbuffered theorem holds in the full range.

I found neither the range 1/p+1/q<=1+1/d of the statement, nor the range 1/p+1/q<=1+1/(d-1) (in particular the full range for d=2), nor any counterexample to the unbuffered theorem in the literature. So Theorems 2, 3 and 4 appear to be new. (For d=1 the full range follows from the literature, at least with test functions on all intervals.)
