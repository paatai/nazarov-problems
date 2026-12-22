Curated by Paata Ivanisvili

# AD-regular reflectionless measures in codimension at least two, part 3: symmetries of the singular set (N051, N052(b))

Constructor A. Started Tuesday 22 December 2026, 04:31 PT. This version: 04:34 PT. Continuation of `constructor_A.md` (md5 c3345883ad625bead4557faa77e9fb04, with errata), cited as [A], and `constructor_A2.md` (md5 b8f1f851d4c02a179701dba4ddfb341c), cited as [A2]. References of the form 5.2, 5.3, 5.4, (5.1) without a source are to [A2].

**Status: PARTIAL.** The question (flatness of all n-AD-regular reflectionless measures in R^d, 2<=n<=d-2) is still not settled. New here, for good pairs (n,d): if the singular set S of a non-flat measure is invariant under the translations of a linear subspace W along which the potential is affine, then the potential is constant along W and dim W<=n-2 (for n=2: S has no such translation at all). As a consequence the smallest possible Lipschitz constant Λ of u|_S is strictly larger than the smallest slope λ_0 of [A2, Theorem 10], and the open case is equivalent to the equality of these two numbers.
At typical points of S (for a doubling measure on S) the potential has the same slope upwards and downwards.

---

# 1. Claims

**Theorem 12 (translations of the singular set).** Let (n,d) be good, n>=2, μ in 𝓡, S=S(μ) != ∅.
(a) Let W be a linear subspace of R^d and ξ in W such that S+w=S and u(x+w)=u(x)+ξ.w for all x in S, w in W. Then ξ=0 and dim W<=n-2.
(b) Suppose that 𝓡(d,n,c_0,C_0) contains a measure that is not flat, let λ_0 be as in Theorem 10 and let Λ be the infimum of the Lipschitz constants Lip(u|_{S(μ)}) over all μ in 𝓡 with S(μ) != ∅. Then Λ is attained and Λ>λ_0. Consequently, for good pairs, all measures in 𝓡 are flat if and only if the existence of a measure in 𝓡 with S != ∅ implies Λ=λ_0.

**Proposition 13 (slopes at typical points).** Let (n,d) be good, n>=2, μ in 𝓡, S=S(μ) != ∅, and let ν be a doubling measure with supp ν=S (such measures exist). For x in S let D^-(x), D^+(x) be the upper limits of (u(x)-u(y))/|x-y| and of (u(y)-u(x))/|x-y| as y->x, y in S. Then D^+(x)=D^-(x)=:a(x) for ν-a.e. x, and for ν-a.e. x every blow-up μ_0 of μ at x satisfies Lip(u_0|_{S(μ_0)})<=a(x), where u_0 is its potential. So a(x)>=Λ for ν-a.e. x.

---

# 2. Claim ledger

| Claim | Tag | Uses |
|---|---|---|
| Theorem 12 | [conditional on the positivity theorem for good pairs, as [A, Theorem 6]] | [A, Theorems 2 and 7(b), (9.2), Lemmas 3.5, 7.6, 9.9], [A2, 5.2–5.4], Eilenberg's coarea inequality |
| Proposition 13 | [conditional on the same] | [A, Lemma 9.9], existence of doubling measures on closed sets |
| Flatness of all measures in 𝓡, 2<=n<=d-2 | [open] | |

---

# 3. Proofs

**3.1. Proof of Theorem 12(a): ξ=0.** Suppose that ξ != 0 and put e=-ξ/|ξ|, a=|ξ|. Then S+te=S and u(x+te)=u(x)-at on S for t in R, a>0. For c in R let S_c={x in S: u(x)=c}. By assumption S_c=S_0-(c/a)e.
*H^{n-1}(S_c)=0 for every c.* For a ball B, Eilenberg's inequality for the Lipschitz function u gives ∫^*H^{n-1}(S_c∩B)dc<=C(n)L H^n(S∩B)=0 by [A, Lemma 7.6]. Using a sequence of balls that exhausts R^d, H^{n-1}(S_c)=0 for a.e. c, and then for every c, because the sets S_c are translates of each other.

*The level sheets are cycles.* For t in R let A_t={y in Reg: u(y)=t}. It is relatively open in Σ, and its closure is contained in A_t∪S_t. So the boundary of the n-chain modulo 2 defined by A_t is supported in S_t. Let B(x,r) be a ball, r'<r and θ>0. Since H^{n-1}(S_t)=0 and S_t∩B̄(x,r') is compact, it is covered by finitely many balls B(y_i,r_i) with r_i<=θ, B(y_i,2r_i) ⊂ B(x,r) and Σr_i^{n-1}<=θ. As in the proof of [A, 9.3(a)] choose r_i' in (r_i,2r_i) such that the slices of A_t by ∂B(y_i,r_i') have mass <=Cr_i^{n-1}, and let W=∪B(y_i,r_i'). In B(x,r') the boundary of [A_t\W] has mass <=CΣr_i^{n-1}<=Cθ, and M([A_t∩W])<=CΣr_i^n->0. Let θ->0: ∂[A_t]=0 in B(x,r'). So ∂[A_t]=0 in R^d.

*Conclusion.* Let y in A_t. By [A, Theorem 2] and the isoperimetric inequality, applied to A_t∩B(y,s) as in [A, 5.3 and 9.4], H^n(A_t∩B(y,s))>=cs^n for all s>0. The sets A_t are disjoint and H^n(Σ∩B(x,3r))<=Cr^n; so for every ball B(x,r), x in Σ, there are at most C numbers t with A_t∩B(x,r) != ∅. On the other hand let x in S. By [A, (9.2)] there are points y_j->x of Σ with pairwise distinct values u(y_j). Reg is dense in Σ and u is continuous, so u takes infinitely many values on Reg∩B(x,r) for every r>0. This is a contradiction. ∎

**3.1'. Proof of Theorem 12(a): dim W<=n-2.** By 3.1 u(x+w)=u(x) for x in S, w in W. Suppose that dim W>=n-1, and let V ⊂ W be a subspace of dimension n-1, C=S∩V^⊥; so S=V+C and u(v+z)=u(z) for v in V, z in C. Let K,c be the constants of [A, Theorem 7(b)], and let z in C, r>0. There is y=v+z' in S, v in V, z' in C, with r<=|y-z|<=Kr and u(y)<=u(z)-c|y-z|.
Then |z'-z|<=|y-z|<=Kr and u(z')=u(y)<=u(z)-c|y-z|<=u(z)-c|z'-z|; moreover |z'-z|>=(u(z)-u(z'))/L>=cr/L. So one can continue from z', and for every r>0 there is a chain z_0=z,z_1,z_2,... in C with steps between cr/L and Kr and u(z_{i+1})<=u(z_i)-c|z_{i+1}-z_i|. Since u(z)-u(z_i)>=ci·cr/L and u is Lipschitz, |z_i-z|->∞. Take the part of the chain up to the first point outside B(z,1) and let r->0: a limit in the Hausdorff distance is a connected compact subset of C∩B̄(z,1) that contains z and a point of ∂B(z,1).
So H^1(C∩B̄(z,1))>=1. Let p be the orthogonal projection of R^d to V. For v in V∩B(0,1) the set S∩p^{-1}(v)∩B̄(v+z,1) contains v+(C∩B̄(z,1)). By Eilenberg's inequality for p, ω_{n-1}<=∫^*_{V∩B(0,1)}H^1(S∩B̄(z,2)∩p^{-1}(v))dH^{n-1}(v)<=C(n)H^n(S∩B̄(z,2)), a contradiction to H^n(S)=0 ([A, Lemma 7.6]). ∎

**3.2. Proof of Theorem 12(b).** *Λ is attained.* If μ_j->μ in 𝓡 and 0 in S(μ_j), then 0 in S(μ), and by [A, Lemma 9.9] all points of S(μ) are limits of points of S(μ_j); so Lip(u|_{S(μ)})<=liminf Lip(u_j|_{S(μ_j)}). Moreover Lip(u|_{S(μ)})>=D_μ(x)>=λ_0 for x in S(μ), so Λ>=λ_0.
Suppose that Λ=λ_0 and let μ be a measure with Lip(u|_{S(μ)})=λ_0, 0 in S(μ), u(0)=0. Then (5.1) holds for μ, and 5.3, 5.4 give a limit μ' of translates of μ and a line Re ⊂ S':=S(μ') with u'(te)=-λ_0t; by semicontinuity Lip(u'|_{S'})<=λ_0. Let y in S'. From |u'(y)+λ_0t|<=λ_0|y-te| for t->+∞ and t->-∞ we get u'(y)=-λ_0y.e.
*S' is invariant under translations by te, t>=0.* Let x in S', R>0. By 5.2 there are, for every k, chains in S' as in 5.3 that start at x: x_0=x, |x_{i+1}-x_i|<=1/k, and λ_0(x_{i+1}-x_i).e=u'(x_i)-u'(x_{i+1})>=λ_0(1-1/k)|x_{i+1}-x_i|. So all steps have directions that tend to e as k->∞, and the chains converge to the half-line x+[0,∞)e, which therefore belongs to S'.
Let μ^{(k)}(A)=μ'(A+ke), with potentials u'(.+ke)+λ_0k. The sets S(μ^{(k)})=S'-ke increase with k. Let μ''=lim μ^{(k)} along a subsequence. By [A, 3.5(a) and Lemma 9.9] S(μ'') is the closure of the union of the sets S'-ke. It is invariant under all translations te, t in R, and the potential of μ'' is -λ_0y.e on it. This contradicts (a) (with W=Re, ξ=-λ_0e). So Λ>λ_0. The last claim of (b) follows: if there is a non-flat measure, then S != ∅ for some measure in 𝓡 ([A, Theorem 6(b)]) and Λ != λ_0. ∎

**3.3. Proof of Proposition 13.** S is a closed subset of R^d, hence a complete doubling metric space, and it carries a doubling measure ν with supp ν=S (Vol'berg–Konyagin; Luukkainen–Saksman). If E ⊂ S is a Borel set, then for ν-a.e. x in E

(3.1) sup{dist(y,E): y in S, |y-x|<=ρ}=o(ρ) as ρ->0,

since otherwise E would miss balls B(y,ηρ), y in S∩B̄(x,ρ), for a sequence ρ->0, and x would not be a density point of E.
*D^-<=D^+ ν-a.e.* If this fails, there are rational numbers a<b and k such that E={x in S: D^-(x)>b, u(y)-u(x)<=a|x-y| for y in S, |x-y|<1/k} has positive measure (a may be negative). Let x in E be as in (3.1) and η>0. There are y in S, arbitrarily close to x, with u(x)-u(y)>=b|x-y|, and y' in E with |y-y'|<=η|x-y|. As y' in E, u(x)-u(y')<=a|x-y'|. So (b-Lη)|x-y|<=u(x)-u(y')<=a|x-y'|<=(a+|a|η)|x-y|, a contradiction for small η. The inequality D^+<=D^- is proved in the same way (replace u by -u).
*Blow-ups.* Let η>0. By the first part S is, up to a ν-null set, the union of countably many sets E={x in S: |a(x)-a_0|<η, |u(y)-u(x)|<=(a_0+2η)|x-y| for y in S, |x-y|<1/k}, with a_0 rational and k in N. Let x in E be as in (3.1), let μ_{x,r_j}->μ_0, r_j->0, and let y,z in S(μ_0). By [A, Lemma 9.9] and (3.1) there are y_j in E and z_j in S with (y_j-x)/r_j->y, (z_j-x)/r_j->z. So |u(z_j)-u(y_j)|<=(a_0+2η)|z_j-y_j| for large j, and |u_0(z)-u_0(y)|<=(a_0+2η)|z-y|<=(a(x)+3η)|z-y|. For ν-a.e. x this holds for a sequence η->0. ∎

*Remark 3.4.* So the open case is reduced to finding one point x, typical for a doubling measure on S(μ), with a(x)=λ_0. At every point of S there are descents with slope almost λ_0 at all scales (5.2), but at a typical point the steepest descents may be steeper.

---

# 4. Bearing on the question, and where the open case stands

**4.1.** For good pairs the open case of N051 and N052(b) is equivalent to each of the statements (M1)–(M3) in [A2, 7.1], and by Theorem 12(b) also to
- (M4) if 𝓡 contains a measure with S != ∅, then Λ=λ_0; in other words, some measure with S != ∅ has a potential that is λ_0-Lipschitz on S.

**4.2. The remaining obstruction.** (Heuristic; nothing in 4.2 is claimed as proved.) From every point of S one can descend inside S with slope almost λ_0 at every scale. If S were a union of parallel lines on which u is linear, Theorem 12(a) would exclude it. What stands in the way are points of S at which descending curves start or meet: S may look like a river network, with branches of all sizes that flow together, and with (n-1)-dimensional level edges of the sheets as sources.
On such a set all level sets S∩{u=c} are H^{n-1}-null for a.e. c, but not for the countably many levels of the sheets. Neither the superharmonicity of u on Σ ([A, (7.4)]) nor its (n+1)-plurisubharmonicity on R^d excludes this picture by an argument at one scale: both are invariant under dilations, and all error terms at the largest scale are of the same order as the main terms.
I tried in addition: a minimal convex set of slopes instead of the constant λ_0; intrinsic distances on S, defined by chains with small steps; measures on S of minimal dimension; and random measures that are invariant under the translations along an edge. In each case the obstruction is the same: branches of S at different scales can have different optimal directions. I do not see at present how to exclude this.

# 5. Literature

No new search was made for this part; for the question itself see [A, Section 11] and [A2, Section 8]. Eilenberg's inequality: H. Federer, Geometric Measure Theory, 2.10.25. Doubling measures on closed sets: A. L. Vol'berg and S. V. Konyagin, Math. USSR-Izv. 30 (1988) 629–638 (compact spaces); J. Luukkainen and E. Saksman, Proc. Amer. Math. Soc. 126 (1998) 531–534 (complete spaces); both quoted from memory, not read again.
The picture behind 4.2 is that of weak KAM theory (λ_0 is a critical slope, lines in S are calibrated curves). **Verdict:** Theorem 12 and Proposition 13 were not compared with the literature beyond the searches named above; they are statements about S(μ) and depend on [A].

# 6. Steps an auditor should attack first

1. 3.1: every level set S_c is H^{n-1}-null (coarea for a.e. c, then translation), and therefore every sheet A_t is a cycle modulo 2.
2. 3.1': the chain in C with steps bounded below, and the use of Eilenberg's inequality.
3. 3.2: forward invariance of S' and the limit S(μ''); this uses the continuity of μ->S(μ) ([A, 3.5(a), 9.9]).
4. 3.3: the density argument (3.1) for a doubling measure, in particular if the slope a is negative.

# 7. Proposed sheet text (LaTeX)

```latex
\emph{Symmetries of the singular set.} Let $(n,d)$ be good and let $\mu$ be a non-flat $n$-AD-regular reflectionless measure with singular set $S$ and potential $u$. If $S+w=S$ and $u(x+w)=u(x)+\xi\cdot w$ for all $x\in S$ and all $w$ in a linear subspace $W$, then $\xi\cdot w=0$ on $W$ and $\dim W\le n-2$. In particular, for $n=2$ the singular set has no translations along which $u$ is affine.
```

## Errata after the audit (22 December 2026)

Added after the hostile audit (`audit_hostile_A2.md`, Part 3: Theorem 12 and Proposition 13 VALID, no gap) and the blind reconstruction (`blind_reconstruction_A2.md`, Part 3, level 1: all claims VALID). The text above is not changed; its md5 was 621bfc91257bb77307db801daf049e15. No proof changes. Where these lines differ from the text above, they replace it.

1. **(H1) Theorem 12(a), ξ=0.** `targets/constant-potential-flat/constructor_A2.md`, Theorem D(d) (verified), says: if H^{n-1}(S∩{u=c})=0 for every c, then μ is flat. With the first paragraph of 3.1 this gives ξ=0 at once. The rest of 3.1 is a second proof.
2. **(H2) Proposition 13, credit.** D^+=D^- almost everywhere for a Lipschitz function on a space with a doubling measure: L. Ambrosio, N. Gigli and G. Savaré, Invent. Math. 195 (2014), no. 2, 289–391, Proposition 2.7, with the same proof. For the Lipschitz constant of tangent functions at almost every point see J. Cheeger, Geom. Funct. Anal. 9 (1999), no. 3, 428–517, Theorems 3.7 and 10.2. New is only the consequence a(x)>=Λ.
3. **(H3) Theorem 12(b), (M4), Status.** Λ and λ_0 are defined only if 𝓡 contains a measure that is not flat; in this case Λ is attained and Λ>λ_0. The "equivalence" is a formal consequence.
4. **(H4) Notation.** In 3.1 the union of the balls B(y_i,r_i') should have another name than the subspace W; in 3.1' the set S∩V^⊥ should not be denoted by C.
5. **(H5) Section 7.** The last sentence must read: for n=2 there is no line Re such that S+te=S and u(x+te)=u(x)+st for all x in S and t in R, with a constant s. The text on the sheet N051 (Theorem 5(iii)) supersedes Section 7. It also contains this consequence: if μ is not flat, it is not invariant under the translations of an (n-1)-dimensional linear subspace.
6. **(H6) References.** A. L. Vol'berg and S. V. Konyagin, Math. USSR-Izv. 30 (1988), no. 3, 629–638; J. Luukkainen and E. Saksman, Proc. Amer. Math. Soc. 126 (1998), no. 2, 531–534 (bibliographic data checked).
7. **From the blind reconstruction (`blind_reconstruction_A2.md`, Part 3; no correction).** (a) ξ=0 holds for all pairs 2<=n<=d-1, because Theorem 2 of [A] and H^n(S)=0 are true for all pairs. (b) A shorter proof of dim W<=n-2: otherwise H^1(S∩V^⊥)=0 by Eilenberg's inequality, so u(S)=u(S∩V^⊥) is a null set; but u(S) contains a half-line by [A, Theorem 7(b)]. The sheet N051 follows this proof.
