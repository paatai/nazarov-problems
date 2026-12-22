Curated by Paata Ivanisvili

# AD-regular reflectionless measures in codimension at least two, part 2: size of the singular set, and an equivalent form of the open case (N051, N052(b))

Constructor A. Started Tuesday 22 December 2026, 03:21 PT. This version: 04:19 PT. Continuation of `constructor_A.md` (frozen, md5 155356b7b1629b2feb2654d17df8f5ab), cited as [A]; notation, section and equation numbers with [A] refer to that file.

**Status: PARTIAL.** The question (flatness of all n-AD-regular reflectionless measures in R^d, 2<=n<=d-2) is still **not** settled. New here, for good pairs (n,d): (Theorem 8) *if μ is not flat, its singular set S has Hausdorff dimension at least n-1+α in every ball centred on S, with α>0 depending only on d,n,c_0,C_0*, and S is large at all large scales; so μ is flat if S is bounded, or if S is close to a set of dimension at most n-1 at a sequence of scales tending to infinity.
(Theorem 9) the regularity scale of Σ at x is comparable to dist(x,S). (Theorem 10) If a non-flat measure exists, there is one whose singular set contains a line on which the potential is linear with the smallest possible slope, and on S the potential lies above the corresponding linear function; so the open case is equivalent to the exclusion of regular sheets that go below their own boundary in this extremal situation. (Theorem 12) S never splits off a line along which u is linear and not constant; so the smallest possible Lipschitz constant of u|_S is strictly larger than the smallest slope λ_0 of Theorem 10, and the open case is also equivalent to the statement that these two numbers agree.
For all 2<=n<=d-1: (Theorem 11) every piece A of the regular part minimizes ∫|∇u|dH^n among all chains modulo 2 with the same boundary (sharp form of Theorem 2 of [A]).
*Not claimed:* flatness in general; a value of α.

Theorems 8–10 and 12 depend on [A, Theorems 5–7] and so on the positivity theorem of `targets/riesz-square-function`.

---

# 1. Claims

Definitions as in [A, Section 1]: 𝓡=𝓡(d,n,c_0,C_0) is the class of reflectionless n-AD-regular measures with constants c_0,C_0; Σ=supp μ; S=S(μ) is the set of x in Σ with E(x,r) not tending to 0 as r->0; u is the Lipschitz potential, with Lipschitz constant L; "good" is [A, 1.2]. A set F is *ε-separated* if |y-y'|>=ε for distinct y,y' in F.

**Theorem 8 (dimension gap).** Let (n,d) be good, n>=2. There is α=α(d,n,c_0,C_0)>0 such that for all μ in 𝓡, x in S(μ), r>0:
(a) H^{n-1+α}_∞(S∩B̄(x,r))>=c r^{n-1+α}, c=c(d,n,c_0,C_0)>0; in particular dim_H(S∩B(x,r))>=n-1+α. On the other hand the upper Minkowski dimension of S∩B(x,r) is at most n-α', α'=α'(d,n,c_0,C_0)>0.
(b) For every K there is ε_K>0, depending on K,d,n,c_0,C_0, such that S∩B̄(x,r) contains an εr-separated set with at least Kε^{1-n} points for all 0<ε<=ε_K.
(c) (criterion at infinity) For every K>=1 there is ε'_K>0, depending on K,d,n,c_0,C_0, such that μ in 𝓡 is flat if there are x_0 in Σ, ε in (0,ε'_K] and R_j->∞ such that every εR_j-separated subset of S∩B̄(x_0,2R_j) has fewer than Kε^{1-n} points. In particular μ is flat if S is bounded, or if there are an affine (n-1)-plane V and R_j->∞ with sup{dist(y,V): y in S∩B(0,R_j)}=o(R_j).

**Theorem 9 (regularity scale).** Let (n,d) be good, n>=2. For every η>0 there is c(η)>0, depending on η,d,n,c_0,C_0, such that E(x,r)<=η for all μ in 𝓡, x in Σ\S, 0<r<=c(η)dist(x,S). In particular Σ∩B(x,c_3dist(x,S)) is one C^1 graph over a part of an n-plane, with Lipschitz constant <=1/9, and u is constant on it. (dist(x,∅)=∞.)

**Theorem 10 (extremal line).** Let (n,d) be good, n>=2, and suppose that 𝓡(d,n,c_0,C_0) contains a measure that is not flat. For μ in 𝓡 and x in S(μ) let D_μ(x)=sup{(u(x)-u(y))/|x-y| : y in S(μ), y != x}, and let λ_0 be the infimum of D_μ(x) over all μ in 𝓡 with S(μ) != ∅ and x in S(μ). Then 0<λ_0<=L, and there are μ in 𝓡 and a unit vector e with

(1.1) Re ⊂ S(μ), u(te)=-λ_0t for t in R, u(y)>=-λ_0y.e for all y in S(μ).

Moreover, for every such μ there are K,c>0 (depending on d,n,c_0,C_0) such that for t in R, r>0 there is y in Σ\S with r<=|y-te|<=Kr and u(y)<=-λ_0y.e-cr. If P is the component of Σ\S that contains y and u=u_P on P, then P̄∩S ⊂ {z: z.e>=-u_P/λ_0}, while y.e<=-u_P/λ_0-cr/λ_0.

Consequently, for good pairs every measure in 𝓡 is flat if and only if (1.1) implies u(y)>=-λ_0y.e for all y in Σ.

**Theorem 11 (weighted minimality; all 2<=n<=d-1).** Let μ in 𝓡, b=∫_{R^n}(1+|y|^2)^{-(n+1)/2}dy, let A ⊂ Σ\S be a bounded Borel set and Y a rectifiable n-chain modulo 2 with compact support, ∂Y=∂[A] and H^n(spt Y∩Σ)=0. Then

b μ(A) <= ∫_Y|∇u|dH^n.

(For flat μ, |∇u|=bκ, and this says that a bounded subset of a plane is area minimizing modulo 2.)

**Theorem 12 (no splitting).** Let (n,d) be good, n>=2, μ in 𝓡, S=S(μ) != ∅.
(a) There are no unit vector e and no real a != 0 such that S+te=S and u(x+te)=u(x)-at for all x in S, t in R.
(b) Suppose that 𝓡(d,n,c_0,C_0) contains a measure that is not flat, let λ_0 be as in Theorem 10 and let Λ be the infimum of the Lipschitz constants Lip(u|_{S(μ)}) over all μ in 𝓡 with S(μ) != ∅. Then Λ is attained and Λ>λ_0. Consequently, for good pairs, all measures in 𝓡 are flat if and only if the existence of a measure in 𝓡 with S != ∅ implies Λ=λ_0.

**Proposition 13 (slopes at typical points).** Let (n,d) be good, n>=2, μ in 𝓡, S=S(μ) != ∅, and let ν be a doubling measure with supp ν=S (such measures exist). For x in S let D^-(x), D^+(x) be the upper limits of (u(x)-u(y))/|x-y| and of (u(y)-u(x))/|x-y| as y->x, y in S. Then D^+(x)=D^-(x)=:a(x) for ν-a.e. x, and for ν-a.e. x every blow-up μ_0 of μ at x satisfies Lip(u_0|_{S(μ_0)})<=a(x), where u_0 is its potential. So a(x)>=Λ for ν-a.e. x.

---

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 8 | [conditional on the positivity theorem for good pairs, as [A, Theorem 6]] | [A, Theorem 6(a), Lemmas 3.5, 7.6, 9.9] |
| Theorem 9 | [conditional on the same] | [A, Theorem 6(b), Lemmas 3.4, 9.9] |
| Theorem 10 | [conditional on the same] | [A, 9.1, Theorem 7(b), Lemmas 3.5, 9.9] |
| Theorem 12, Proposition 13 | [conditional on the same] | [A, Theorem 2, (9.2), Lemmas 3.5, 9.9]; Eilenberg's coarea inequality; existence of doubling measures on closed sets |
| Theorem 11 | [proved] | [A, Sections 3–5]; monotonicity formula and compactness for area minimizing chains modulo 2 |
| Flatness of all measures in 𝓡, 2<=n<=d-2 | [open] | see Section 7 |

---

# 3. Proof of Theorem 8

If all measures in 𝓡 are flat, there is nothing to prove; so assume that this is not the case. For μ in 𝓡, x in S(μ), r>0, 0<ε<=1 let N_μ(x,r,ε) be the maximal number of points of an εr-separated subset of S(μ)∩B̄(x,r). As S(μ_{x,r})=(S(μ)-x)/r, N_μ(x,r,ε)=N_{μ_{x,r}}(0,1,ε). Let n(ε)>=1 be the minimum of N_μ(x,r,ε) over all μ in 𝓡 with S(μ) != ∅, x in S(μ), r>0. n(ε) does not increase in ε.

**3.1. Supermultiplicativity.** n(εε')>=n(8ε)n(ε') for 0<ε<=1/8, 0<ε'<=1.
*Proof.* Let 0 in S(μ). S(μ)∩B̄(0,1/2) contains a 4ε-separated set x_1,...,x_N with N>=n(8ε). Each set S(μ)∩B̄(x_i,ε) contains an εε'-separated set of n(ε') points. The balls B̄(x_i,ε) lie in B̄(0,1) and have mutual distances >=2ε. ∎

**3.2. Proposition.** n(ε)ε^{n-1}->∞ as ε->0.
*Proof.* Put g(ε)=n(ε)ε^{n-1} and G(ε)=inf_{ε<=δ<=1}g(δ)>=ε^{n-1}>0. Suppose that liminf_{ε->0}g(ε)<∞. *Then there are C_*>=1 and ε_j->0 with g(ε_j)<=C_*G(ε_j).* Indeed, if G(ε)->G_0>0, take ε_j->0 with g(ε_j)<=liminf g+1 and C_*=(liminf g+1)/G_0. If G(ε)->0 and ε_0 in (0,1) is given, choose ε<ε_0 with G(ε)<G(ε_0) and δ in [ε,1] with g(δ)<=2G(ε) and g(δ)<G(ε_0); then δ<ε_0 and G(δ)>=G(ε)>=g(δ)/2.

Let μ_j in 𝓡, 0 in S(μ_j), N_{μ_j}(0,1,ε_j)=n(ε_j), and for ε_j<ε<=1/8 let N_j(ε) be the maximal number of points of a 4ε-separated subset of S(μ_j)∩B̄(0,1/2). As in 3.1, n(ε_j)>=N_j(ε)n(ε_j/ε). Since ε_j/ε>=ε_j,

(3.1) N_j(ε)<=n(ε_j)/n(ε_j/ε)=(g(ε_j)/g(ε_j/ε))ε^{1-n}<=C_*ε^{1-n}.

Let μ_j->μ along a subsequence. By [A, 3.5(a)] 0 in S(μ). Let 0<ε<=1/8 and let F be a finite 5ε-separated subset of S(μ)∩B(0,1/2). By [A, Lemma 9.9] the points of F are limits of points of S(μ_j), which form a 4ε-separated subset of S(μ_j)∩B̄(0,1/2) for large j. So #F<=C_*ε^{1-n}, and S(μ)∩B(0,1/2) is covered by C_*ε^{1-n} balls of radius 5ε, for every ε in (0,1/8]. Hence H^{n-1}(S(μ)∩B(0,1/2))<∞, in contradiction to [A, Theorem 6(a)]. ∎

**3.3. Proof of (b) and (a).** (b) is 3.2. For (a) choose ε_1 in (0,1/8) with M:=n(8ε_1)>=2ε_1^{1-n}, which is possible by 3.2, and put α=log 2/log(1/ε_1), s=log M/log(1/ε_1)>=n-1+α. Let x in S, r>0. As in 3.1, S∩B̄(x,r/2) contains a 4ε_1r-separated set x_1,...,x_M; the balls B̄(x_i,ε_1r) lie in B̄(x,r) and have mutual distances >=2ε_1r. Repeat this construction in each of these balls (x_i in S), and so on.
After k steps we have M^k balls of radius ε_1^kr with centres in S and mutual distances >=2ε_1^kr. The limit set F is contained in S∩B̄(x,r), because S is closed. Let ν be the probability measure on F that gives the mass M^{-k} to every ball of step k. If ε_1^{k+1}r<=ρ<ε_1^kr, a ball of radius ρ meets at most one ball of step k; so ν(B(z,ρ))<=M^{-k}=ε_1^{ks}<=(ρ/(ε_1r))^s for all z and ρ<r. By the mass distribution principle H^{n-1+α}_∞(S∩B̄(x,r))>=c r^{n-1+α}.

*Upper bound.* By [A, Lemmas 7.6 and 3.4] there is λ'>0 such that every ball B(x,r), x in Σ, contains a ball B(z,λ'r), z in Σ, that does not meet S. Take a system of dyadic cubes of the AD-regular set Σ. There are k_0 and c>0 such that every cube Q contains a cube k_0 generations below that does not meet S; so the cubes of that generation in Q which meet S have total measure <=(1-c)μ(Q). By iteration, the cubes j k_0 generations below a cube Q which meet S have total measure <=(1-c)^jμ(Q), and as all cubes of one generation have comparable measures, their number is <=C(size ratio)^{-(n-α')}. ∎

**3.4. Proof of (c).** Let ε'_K=(1/2)ε_{2^{n-1}K}. Let μ in 𝓡 be not flat, x_0 in Σ, ε<=ε'_K, R_j->∞. A subsequence of μ_{x_0,R_j} converges to a blow-down μ_∞, and 0 in S(μ_∞) by [A, 3.5(b)]. By (b) for 2ε and 2^{n-1}K, S(μ_∞)∩B̄(0,1) contains a 2ε-separated set with at least 2^{n-1}K(2ε)^{1-n}=Kε^{1-n} points. By [A, Lemma 9.9], for large j the set (S(μ)-x_0)/R_j has at least so many points in B̄(0,2) with mutual distances >=ε. This proves the first claim.
If S is bounded, an εR_j-separated subset of S has at most one point for large j, and 1<ε^{1-n}; take K=1. In the last case let ε be fixed and R'_j=(R_j-|x_0|)/2. For large j the orthogonal projections to V of the points of an εR'_j-separated subset of S∩B̄(x_0,2R'_j) are (ε/2)R'_j-separated points in a ball of radius 3R'_j of V; so there are at most C(n)ε^{1-n} of them. Take K>C(n). ∎

# 4. Proof of Theorem 9

Suppose that the first claim fails for some η. Then there are μ_j in 𝓡, x_j in Σ_j\S(μ_j) and r_j>0 with E_j(x_j,r_j)>η and dist(x_j,S(μ_j))>=jr_j. Put ν_j=(μ_j)_{x_j,r_j}; so E_{ν_j}(0,1)>η and S(ν_j)∩B(0,j)=∅. Let ν_j->ν in 𝓡 along a subsequence. If S(ν) contained a point y, then by [A, Lemma 9.9] there would be points of S(ν_j) that tend to y, which is impossible. So S(ν)=∅, and ν is flat by [A, Theorem 6(b)]. By [BR, (2.2)] E_{ν_j}(0,1)->0, a contradiction. For the second claim take η=ε_2 and use [A, Lemma 3.4]. ∎

# 5. Proof of Theorem 10

**5.1.** By [A, Theorem 7(b)] D_μ(x)>=c>0, so 0<c<=λ_0<=L. *The infimum is attained:* let 0 in S(μ_j), u_j(0)=0, D_{μ_j}(0)->λ_0, and μ_j->μ along a subsequence. Then 0 in S(μ), and by [A, Lemma 9.9] each y in S(μ) is a limit of points y_j in S(μ_j) with u_j(y_j)>=-D_{μ_j}(0)|y_j|. So, with u(0)=0,

(5.1) u(y)>=-λ_0|y| for all y in S(μ).

**5.2. Nearly optimal descents exist at all scales.** *For every η in (0,λ_0) there is K_η>=2 such that for all ν in 𝓡, x in S(ν), r>0 there is y in S(ν) with r<=|y-x|<=K_ηr and u(x)-u(y)>=(λ_0-η)|x-y|.*
*Proof.* Otherwise there are ν_j in 𝓡, 0 in S(ν_j), u_j(0)=0, with u_j(y)>-(λ_0-η)|y| for y in S(ν_j), 1<=|y|<=j. A limit ν satisfies 0 in S(ν), and u(y)>=-(λ_0-η)|y| for y in S(ν), |y|>1, by [A, Lemma 9.9]. Let ν_∞ be a blow-down of ν at 0. Then 0 in S(ν_∞) by [A, 3.5(b)], and again by [A, Lemma 9.9] u_∞(y)>=-(λ_0-η)|y| for all y in S(ν_∞). So D_{ν_∞}(0)<=λ_0-η, a contradiction to the definition of λ_0. ∎

**5.3. A ray.** Let μ be as in 5.1, R>0, k>=2, η=λ_0/k, and r>0 with K_ηr<=1/k. By 5.2 there are x_0=0,x_1,x_2,... in S with r<=|x_{i+1}-x_i|<=1/k and u(x_i)-u(x_{i+1})>=λ_0(1-1/k)|x_{i+1}-x_i|. With ℓ_i=Σ_{m<i}|x_{m+1}-x_m| and (5.1),

-λ_0|x_i|<=u(x_i)<=-λ_0(1-1/k)ℓ_i, hence |x_i|>=(1-1/k)ℓ_i.

As ℓ_i>=ir, there is a first index i with |x_i|>=R, and |x_i|<=R+1/k. The polygonal path x_0,...,x_i has length <=(1-1/k)^{-1}|x_i|. So, as k->∞, the path converges to the segment between its end points: after passing to a subsequence, x_i->y_R with |y_R|=R, every point z of [0,y_R] is a limit of vertices of the paths, so z in S, and u(z)=-λ_0|z| by the two inequalities above. Now let R->∞ along a sequence with y_R/R->e. For t>=0, te is the limit of the points (t/R)y_R of S; so te in S and u(te)=-λ_0t.

**5.4. A line.** Let μ^{(k)}(A)=μ(A+ke), k=1,2,..., with potentials u^{(k)}(z)=u(z+ke)+λ_0k. A subsequence converges to some μ' in 𝓡 with potential u', u'(0)=0. For t in R, te in S(μ^{(k)}) for large k; so te in S(μ') by [A, 3.5(a)], and u'(te)=-λ_0t. If z in S(μ'), then z=lim z_k with z_k in S(μ^{(k)}), and by (5.1) u^{(k)}(z_k)>=-λ_0|z_k+ke|+λ_0k -> -λ_0z.e. This proves (1.1) for μ'.

**5.5. The remaining claims.** Let μ satisfy (1.1). Apply [A, Proposition 9.1] at x=te in S with ℓ=-λ_0e, |ℓ|<=L: there is y in Σ, r<=|y-te|<=Kr, with u(y)+λ_0y.e<=-c|y-te|<=-cr. By (1.1) y is not in S. On the component P of Σ\S that contains y the locally constant function u is a constant u_P, and by continuity u=u_P on P̄. For z in P̄∩S, (1.1) gives u_P>=-λ_0z.e. Since u_P=u(y)<=-λ_0y.e-cr, both inequalities of the theorem follow.
*Equivalence.* If all measures in 𝓡 are flat, no μ satisfies (1.1), because S(μ)=∅. Conversely, suppose that (1.1) implies u>=-λ_0y.e on Σ. If there were a non-flat measure, there would be one with (1.1), and by [A, Theorem 5] (with x=0, ℓ=-λ_0e) it would be flat; but Re ⊂ S. ∎

# 6. Proof of Theorem 11

Here 2<=n<=d-1 is arbitrary. On Reg=Σ\S we have μ=κH^n with a bounded Borel function κ>=c>0. For z in R^d and an n-dimensional subspace T write z=z_T+z_N, z_N orthogonal to T. Conventions and facts (F1)–(F5) on chains modulo 2 as in [A, 5.1].

**6.1. Set-up.** Let Z=[A]+Y, a cycle, and let M be an (n+1)-chain of least mass with ∂M=Z; spt M is compact. Let u_ε be the mollified potential of [A, 4.2] and λ_ε=tr_{T_yM}D^2u_ε(y)||M||, a non-negative measure. By (F2), applied to X=χ∇u_ε, λ_ε(R^d)<=∫_A|∇u_ε|dH^n+∫_Y|∇u_ε|dH^n. As ε->0, ∇u_ε->0 on Reg by [A, 4.3(a)], ∇u_ε->∇u on R^d\Σ, |∇u_ε|<=L, and H^n(Y∩Σ)=0. So a sequence λ_ε converges weakly to a measure λ with

(6.1) λ(R^d)<=∫_Y|∇u|dH^n.

It is enough to show that λ>=bκH^n⌞A.

**6.2. A formula for λ near A.** For H^n-a.e. x in A the following holds: x is not in spt Y, A has density 1 at x in Σ, and μ_{x,ρ}->κ(x)H^n⌞T as ρ->0, T=T_xΣ. Fix such an x with κ(x) the Lebesgue value, and δ>0 such that B(x,δ)∩spt Y=∅ and P:=Σ∩B(x,δ) is a connected C^1 graph as in [A, 3.4]. In B(x,δ) the chain [A] has no boundary, so by the constancy theorem on P it is [P]; that is, ∂M=[P] in B(x,δ).
The first variation of M is given by a conormal field: δM(X)=∫_Zη.X dH^n with |η|<=1 (this is (F2)). For ζ in C_c^1(B(x,δ)) and X=ζ∇u_ε this reads ∫ζdλ_ε=-∫∇^Mζ.∇u_εd||M||+∫_Pζη.∇u_εdH^n. Since H^{n+1}(Σ)=0, ||M||(Σ)=0. Let ε->0:

(6.2) ∫ζdλ=-∫∇^Mζ.∇u d||M||.

**6.3. Blow-up.** By [BR, Corollary 2.4], E(y,s)<=Cs^{1/2} for y in P near x and small s, so P is of class C^{1,1/2}. Let m(ρ)=||M||(B(x,ρ)). For a.e. ρ<δ compare M⌞B(x,ρ) with the cone with vertex x over ⟨M,ρ⟩+[P∩B(x,ρ)], which has the same boundary. The cone over P∩B(x,ρ) has mass <=∫_{P∩B(x,ρ)}|(y-x)-(y-x)_{T_yP}|dH^n(y)<=Cρ^{n+3/2}. So m(ρ)<=ρm'(ρ)/(n+1)+Cρ^{n+3/2}, that is (ρ^{-n-1}m(ρ))'>=-Cρ^{-1/2}. Hence ρ^{-n-1}m(ρ) has a finite limit Θ as ρ->0.
Let M_ρ be the image of M under y->(y-x)/ρ. By compactness of area minimizing chains with converging C^1 boundaries, for a sequence ρ->0 M_ρ converges, as chains and as varifolds, to an area minimizing chain M_0 with ∂M_0=[T] and ||M_0||(B(0,t))=Θt^{n+1} for all t>0. The boundary T is invariant under flows of fields that are tangent to T along T, so δM_0(X)=0 for such X with compact support; with X=ζ(|z|)z the monotonicity formula holds for M_0 at 0, and since the ratio is constant, z is tangent to M_0 at ||M_0||-a.e. z. So M_0 is a cone.

Let ζ_0 in C_c^1([0,1)) be non-increasing, constant near 0, and use ζ(y)=ζ_0(|y-x|/ρ) in (6.2). By [A, 3.3(c),(d)] ∇u(x+ρz)->bκ(x)z_N/|z_N| locally uniformly off T, and ||M_0||(T)=0. So

ρ^{-n}∫ζ_0(|y-x|/ρ)dλ(y) -> -bκ(x)∫∇^{M_0}ζ_0(|z|).(z_N/|z_N|)d||M_0||=bκ(x)∫(-ζ_0'(|z|))(|z_N|/|z|)d||M_0||=bκ(x)∫_0^1(-ζ_0'(t))t^ndt·∫_{W_0}|z_N|dH^n,

where W_0=⟨M_0,1⟩ is the slice of the cone by the unit sphere (coarea formula with |∇^{M_0}|z||=1).

**6.4. A calibration.** ∫_{W_0}|z_N|dH^n>=ω_n. *Proof.* From ∂(M_0⌞B(0,1))=[T∩B(0,1)]+W_0 we get ∂W_0=∂[T∩B(0,1)]. The orthogonal projection p: R^d->T maps W_0 to [T∩B(0,1)] by (F5). So ω_n<=∫_{W_0}J dH^n, J the Jacobian of p on the tangent n-plane τ of W_0. At |z|=1, τ is orthogonal to z, and p restricted to the hyperplane z^⊥ has pp^*=id_T-z_T⊗z_T, with eigenvalues 1 (n-1 times) and 1-|z_T|^2=|z_N|^2. So J<=|z_N|. ∎

**6.5. End.** Since n∫_0^1ζ_0(t)t^{n-1}dt=∫_0^1(-ζ_0'(t))t^ndt and ∫_Tζ_0(|z|)dH^n=nω_n∫_0^1ζ_0(t)t^{n-1}dt, 6.3 and 6.4 give for H^n-a.e. x in A

lim ρ^{-n}∫ζ_0(|y-x|/ρ)dλ(y)>=bκ(x)∫_Tζ_0(|z|)dH^n=bκ(x) lim ρ^{-n}∫_Aζ_0(|y-x|/ρ)dH^n(y).

By the differentiation theorem for Radon measures λ>=bκH^n⌞A. With (6.1), bμ(A)=∫_AbκdH^n<=λ(R^d)<=∫_Y|∇u|dH^n. ∎

*Remark 6.6.* The proof shows more: if Z is a rectifiable n-cycle with compact support such that Z\Σ is carried by a compact set Y_1 with H^n(Y_1∩Σ)=0, and H^n(Z∩S)=0, then bμ(Z∩Σ)<=∫_{Z\Σ}|∇u|dH^n. So pieces of different sheets cannot be combined to a cycle at a low cost outside Σ. For n=d-1 (codimension one) this follows directly from the divergence theorem.

# 6A. Proof of Theorem 12 and Proposition 13

**6A.1. Proof of Theorem 12(a).** Suppose that S+te=S and u(x+te)=u(x)-at on S, a != 0. For c in R let S_c={x in S: u(x)=c}. By assumption S_c=S_0-(c/a)e.
*H^{n-1}(S_c)=0 for every c.* For a ball B, Eilenberg's inequality for the Lipschitz function u gives ∫^*H^{n-1}(S_c∩B)dc<=C(n)L H^n(S∩B)=0 by [A, Lemma 7.6]. Using a sequence of balls that exhausts R^d, H^{n-1}(S_c)=0 for a.e. c, and then for every c, because the sets S_c are translates of each other.

*The level sheets are cycles.* For t in R let A_t={y in Reg: u(y)=t}. It is relatively open in Σ, and its closure is contained in A_t∪S_t. So the boundary of the n-chain modulo 2 defined by A_t is supported in S_t. Let B(x,r) be a ball, r'<r and θ>0. Since H^{n-1}(S_t)=0 and S_t∩B̄(x,r') is compact, it is covered by finitely many balls B(y_i,r_i) with r_i<=θ, B(y_i,2r_i) ⊂ B(x,r) and Σr_i^{n-1}<=θ. As in the proof of [A, 9.3(a)] choose r_i' in (r_i,2r_i) such that the slices of A_t by ∂B(y_i,r_i') have mass <=Cr_i^{n-1}, and let W=∪B(y_i,r_i'). In B(x,r') the boundary of [A_t\W] has mass <=CΣr_i^{n-1}<=Cθ, and M([A_t∩W])<=CΣr_i^n->0. Let θ->0: ∂[A_t]=0 in B(x,r'). So ∂[A_t]=0 in R^d.

*Conclusion.* Let y in A_t. By [A, Theorem 2] and the isoperimetric inequality, applied to A_t∩B(y,s) as in [A, 5.3 and 9.4], H^n(A_t∩B(y,s))>=cs^n for all s>0. The sets A_t are disjoint and H^n(Σ∩B(x,3r))<=Cr^n; so for every ball B(x,r), x in Σ, there are at most C numbers t with A_t∩B(x,r) != ∅. On the other hand let x in S. By [A, (9.2)] there are points y_j->x of Σ with pairwise distinct values u(y_j). Reg is dense in Σ and u is continuous, so u takes infinitely many values on Reg∩B(x,r) for every r>0. This is a contradiction. ∎

**6A.2. Proof of Theorem 12(b).** *Λ is attained.* If μ_j->μ in 𝓡 and 0 in S(μ_j), then 0 in S(μ), and by [A, Lemma 9.9] all points of S(μ) are limits of points of S(μ_j); so Lip(u|_{S(μ)})<=liminf Lip(u_j|_{S(μ_j)}). Moreover Lip(u|_{S(μ)})>=D_μ(x)>=λ_0 for x in S(μ), so Λ>=λ_0.
Suppose that Λ=λ_0 and let μ be a measure with Lip(u|_{S(μ)})=λ_0, 0 in S(μ), u(0)=0. Then (5.1) holds for μ, and 5.3, 5.4 give a limit μ' of translates of μ and a line Re ⊂ S':=S(μ') with u'(te)=-λ_0t; by semicontinuity Lip(u'|_{S'})<=λ_0. Let y in S'. From |u'(y)+λ_0t|<=λ_0|y-te| for t->+∞ and t->-∞ we get u'(y)=-λ_0y.e.
*S' is invariant under translations by te, t>=0.* Let x in S', R>0. By 5.2 there are, for every k, chains in S' as in 5.3 that start at x: x_0=x, |x_{i+1}-x_i|<=1/k, and λ_0(x_{i+1}-x_i).e=u'(x_i)-u'(x_{i+1})>=λ_0(1-1/k)|x_{i+1}-x_i|. So all steps have directions that tend to e as k->∞, and the chains converge to the half-line x+[0,∞)e, which therefore belongs to S'.
Let μ^{(k)}(A)=μ'(A+ke), with potentials u'(.+ke)+λ_0k. The sets S(μ^{(k)})=S'-ke increase with k. Let μ''=lim μ^{(k)} along a subsequence. By [A, 3.5(a) and Lemma 9.9] S(μ'') is the closure of the union of the sets S'-ke. It is invariant under all translations te, t in R, and the potential of μ'' is -λ_0y.e on it. This contradicts (a). So Λ>λ_0. The last claim of (b) follows: if there is a non-flat measure, then S != ∅ for some measure in 𝓡 ([A, Theorem 6(b)]) and Λ != λ_0. ∎

**6A.3. Proof of Proposition 13.** S is a closed subset of R^d, hence a complete doubling metric space, and it carries a doubling measure ν with supp ν=S (Vol'berg–Konyagin; Luukkainen–Saksman). If E ⊂ S is a Borel set, then for ν-a.e. x in E

(6A.1) sup{dist(y,E): y in S, |y-x|<=ρ}=o(ρ) as ρ->0,

since otherwise E would miss balls B(y,ηρ), y in S∩B̄(x,ρ), for a sequence ρ->0, and x would not be a density point of E.
*D^-<=D^+ ν-a.e.* If this fails, there are rational numbers a<b and k such that E={x in S: D^-(x)>b, u(y)-u(x)<=a|x-y| for y in S, |x-y|<1/k} has positive measure (a may be negative). Let x in E be as in (6A.1) and η>0. There are y in S, arbitrarily close to x, with u(x)-u(y)>=b|x-y|, and y' in E with |y-y'|<=η|x-y|. As y' in E, u(x)-u(y')<=a|x-y'|. So (b-Lη)|x-y|<=u(x)-u(y')<=a|x-y'|<=(a+|a|η)|x-y|, a contradiction for small η. The inequality D^+<=D^- is proved in the same way (replace u by -u).
*Blow-ups.* Let η>0. By the first part S is, up to a ν-null set, the union of countably many sets E={x in S: |a(x)-a_0|<η, |u(y)-u(x)|<=(a_0+2η)|x-y| for y in S, |x-y|<1/k}, with a_0 rational and k in N. Let x in E be as in (6A.1), let μ_{x,r_j}->μ_0, r_j->0, and let y,z in S(μ_0). By [A, Lemma 9.9] and (6A.1) there are y_j in E and z_j in S with (y_j-x)/r_j->y, (z_j-x)/r_j->z. So |u(z_j)-u(y_j)|<=(a_0+2η)|z_j-y_j| for large j, and |u_0(z)-u_0(y)|<=(a_0+2η)|z-y|<=(a(x)+3η)|z-y|. For ν-a.e. x this holds for a sequence η->0. ∎

*Remark 6A.4.* So the open case is reduced to finding one point x, typical for a doubling measure on S(μ), with a(x)=λ_0. At every point of S there are descents with slope almost λ_0 at all scales (5.2), but at a typical point the steepest descents may be steeper.

# 7. Bearing on the question, and what stays open

**7.1. The open case in four equivalent forms (good pairs, 2<=n<=d-2).** Each of the following statements is equivalent to "all measures in 𝓡(d,n,c_0,C_0) are flat":
- (M1) there is no μ in 𝓡 with S != ∅ and dim_H(S∩B(x,r))>=n-1+α for all x in S, r>0 (Theorem 8);
- (M2) for μ in 𝓡 with a line Re ⊂ S as in (1.1), u(y)>=-λ_0y.e holds on all of Σ, not only on S (Theorem 10);
- (M3) every μ in 𝓡 with S != ∅ has a blow-down, or a limit of translates and dilates, in which 0 is a singular point and u has an affine minorant on Σ that touches at 0 ([A, Theorem 5]);
- (M4) if 𝓡 contains a measure with S != ∅, then Λ=λ_0 (Theorem 12(b)).

**7.2. The obstruction in (M2).** Write v(y)=u(y)+λ_0y.e. Then v is (n+1)-plurisubharmonic on R^d ([A, Theorem 1]), v=0 on Re, v>=0 on S, and on every component P of Σ\S the function v is affine, v(y)=λ_0(y.e-h_P). The set P∩{y.e<h_P}, on which v<0, is a smooth sheet, relatively closed in the half-space {y.e<h_P}; its boundary lies in the hyperplane {y.e=h_P}, and its distance to S is at least cλ_0(h_P-y.e) at the point y.
By [A, (7.4)] and v>=0 on S such pieces must occupy a definite proportion of Σ near every point of Re, on average over all scales. I found no local obstruction to one such piece: for n=d-1 the function u=|w|, w harmonic in a ball with a curved zero set, gives local examples. So a proof has to use all scales at the same time.

**7.3. What was tried for the open case and where it stops.** (Heuristic remarks; nothing in this list is claimed as proved.)
1. *The jump process with kernel |x-y|^{-n-1}dμ(y).* Coordinates are harmonic for it and u is superharmonic in the sense of [A, (7.4)]. S has positive capacity at every scale by Theorem 8, so one expects that the process hits S with positive probability at every scale. If v>=0 on S and optional stopping were allowed at the hitting time of S, then v>=0 on Σ would follow. It is not allowed: the process has index 1, v grows linearly, and the contributions of all scales up to the truncation scale are of the same size. One would need that the probability to reach distance λδ from a point at distance δ of S before hitting S is O(λ^{-1}); from Theorem 8 one can expect only O(λ^{-a}) with a small a>0.
2. *Averages over translations.* For the extremal measures one can pass to a random measure whose law is invariant under translations along e and under dilations about the points of Re. Its mean potential is computable, but the fluctuations enter through a quadratic form without a sign.
3. *Slopes over Σ instead of S.* If λ_0 is replaced by the smallest slope over all points of Σ, the contact points of the extremal measures are regular points on a ray, and the gaps between them can be comparable to the distance to the vertex; so no affine minorant is obtained in the limit.
4. *Isoperimetry on Σ.* For a.e. t, H^{n-1}(S∩{u=t})=0 (coarea inequality and H^n(S)=0), although this set separates {u<t} from {u>t} in Σ. So any relative isoperimetric inequality on Σ, with (n-1)-dimensional content on the right side, would exclude S. Theorem 11 is an isoperimetric inequality of this type, but relative to the boundary modulo 2 of the sheets, which has infinite mass.

# 8. Literature

Searched at about 04:15 PT on 22 December 2026 (two queries for this part, after Sections 3–6 were written; the six queries of [A, Section 11] cover the question itself). No result from a public copy of this repository appeared.

- *Overlap inside the project.* After this file and [A] were written I read the current sheets of N051 and N052. Their Theorem C, found independently by another constructor (`targets/constant-potential-flat/constructor_A2.md`, which I have not read), contains [A, Theorem 5] (affine minorant, cones; the case C_0/c_0 near 1 there for all pairs), the case H^{n-1}(S∩B)<∞ for all balls B of [A, Theorem 6(b)], and the maximum principle on (n+1)-dimensional minimal surfaces with a form of [A, Theorem 2] for sheets on which u is constant.
  The half-space statement in [A, Theorem 4(ii)] follows from item (4) of the further results on the sheet of N052 together with codimension one. Not on the sheets: [A, Theorem 3], [A, Theorem 4(i)], [A, Theorem 6] in the form with the boundary modulo 2 (so Lipschitz graphs and bi-Lipschitz images of R^n, whose singular sets may be large a priori) and in its local form (a), [A, Theorem 7], and Theorems 8–11 here.
- *Credit for the maximum principle.* The sheet of N051 refers to Beckenbach–Radó (1933) and Choe (1990) for the subharmonicity of the kernel on minimal surfaces; this should be added to the credit to Harvey–Lawson in [A, Section 11].
- *Theorem 8.* The number inf over all balls and scales of the covering exponents is the lower dimension of Larman, Proc. London Math. Soc. (3) 17 (1967) 178–192. Fraser, Howroyd, Käenmäki and Yu, arXiv:1808.00707, Theorem 1.1 (read: statement), show that the lower dimension of a compact set is the smallest Hausdorff dimension of its microsets. The proof in Section 3 is the same mechanism, with one more step (the case H^{n-1}<∞ is excluded, so the exponent n-1 itself is not attained).
  The conclusion for singular sets of reflectionless measures was not found.
- *Theorem 11.* In codimension one, for solutions of ∇·(σ∇u)=0, equipotential surfaces minimize the area with weight |σ∇u|: Nachman, Tamasan and Timonov, SIAM J. Appl. Math. 70 (2010) (read: Theorem 2.6 in the authors' version), after Bombieri–De Giorgi–Giusti. Theorem 11 is an analogue in higher codimension for chains modulo 2, where no divergence-free field is available. I did not find it.
- *Theorem 10.* The argument of 5.2–5.4 (steepest descent with the smallest slope gives a line) is an ordinary compactness argument in the style of Ekeland's principle.

- *Theorem 12, Proposition 13.* The picture behind them is that of weak KAM theory: λ_0 is a critical slope and the lines in S are calibrated curves. Existence of doubling measures: A. L. Vol'berg and S. V. Konyagin, Math. USSR-Izv. 30 (1988) 629–638 (compact sets); J. Luukkainen and E. Saksman, Proc. Amer. Math. Soc. 126 (1998) 531–534 (complete spaces); quoted from memory, not read again.

**Verdict.** Theorems 8–13: NEW AS FAR AS WE CAN TELL (short search).

# 9. Steps an auditor should attack first

1. Proposition 3.2: the choice of ε_j (both cases), inequality (3.1), and the use of [A, Lemma 9.9] for the limit measure.
2. [A, Lemma 9.9] and [A, 3.5(b)] themselves, because Theorems 8–10 rest on the continuity of μ->S(μ).
3. 5.2 and 5.3: the definition of λ_0 is over S, not over Σ; check that the blow-down in 5.2 is allowed to compete.
4. 6A.1 (every level set S_c is H^{n-1}-null, and the sheets A_t are cycles) and 6A.2 (forward invariance of S').
5. 6.3: density bound at the boundary, varifold convergence, and the cone property of M_0; 6.4: the estimate J<=|z_N|.

# 10. Proposed sheet text (LaTeX), addition to the text in [A, Section 13]

```latex
\begin{theorem} Let $(n,d)$ be good and let $\mu$ be an $n$-AD-regular reflectionless measure with constants $c_0,C_0$ that is not flat. Then its singular set $S$ satisfies $\dim_H(S\cap B(x,r))\ge n-1+\alpha$ for all $x\in S$, $r>0$, with $\alpha>0$ depending only on $d,n,c_0,C_0$; moreover $S$ is unbounded and is not $o(R)$-close to an affine $(n-1)$-plane in $B(0,R)$ along any sequence $R\to\infty$.
\end{theorem}

\emph{Idea.} The smallest number $n(\varepsilon)$ of $\varepsilon$-separated points in $S\cap B(x,1)$, over all measures of the class, is supermultiplicative in $\varepsilon$. If $n(\varepsilon)\varepsilon^{n-1}$ stayed bounded, a limit measure would have a singular set of finite $\mathcal H^{n-1}$ measure, which is excluded by the previous theorem; supermultiplicativity turns the divergence into a gain of a power.
```
