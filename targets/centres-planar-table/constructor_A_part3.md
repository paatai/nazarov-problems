Curated by Paata Ivanisvili

# Constructor A, N121, Part III: Steiner point and boundary centroid, relative to the diameter and the circumradius (cases (5) and (7))

STATUS (Tuesday 29 December 2026, 11:02 PM PT): cases (5) and (7) are completely proved (Theorem III). The proof is analytic up to three finite computations with interval arithmetic in one, two and three variables (ledger: III.11; programs and outputs: code_A/).

Independence: the author of this text was told that another proof of (5), (7) exists, that its constant is 0.0405778812… and that its extremal body is the same. The other proof itself was not read, and no lemma of it was used. The constant and the body had been found here before (PROGRESS.md, 7:45 PM PT).

References "II.x", "(2.x)" are to constructor_A.md (md5 b8d7128b98626fb8b7d65180260ec578).

## III.1 Statement

G(φ)=ln((1+sin φ)/cos φ), as in Part II. For 0<φ<π/2 put
 ϱ(φ)=(π−φ−sin φ)/(cos φ G(φ)+sin φ), B(φ)=ϱ(φ)cos φ, a(φ)=2 sin φ+2B G(φ),
 j(φ)=2B(G(φ)−sin φ)+B²(sin φ/cos²φ−G(φ)), p(φ)=(1+cos φ)(1−ϱ(φ)).
Let K(φ) be the convex body that is bounded from below by a horizontal segment of length a(φ), and from above by the convex arc whose radius of curvature at the point with outer normal (sin θ,cos θ) is 1+B(φ)/cos²θ, |θ|≤φ. (The arc is the outer parallel curve at distance 1 of the catenary arc y=−B cosh(x/B).) The definition of ϱ says that K(φ) has perimeter 2π: 2φ+2B tan φ+a=2π.

**Theorem III.** The equation j(φ)=p(φ)a(φ) has exactly one solution φ₅ in (0,π/2), φ₅=1.0253121181167…, and it is the only maximum point of j/a. Let K₅=K(φ₅) and λ=j(φ₅)/a(φ₅)=p(φ₅)=0.2549583471441…. For every convex body K in the plane
 (5) |s(K)−c(∂K)| ≤ C₅ D(K), C₅=λ/(2π)=max_φ j(φ)/(2πa(φ))=0.04057788123052…,
 (7) |s(K)−c(∂K)| ≤ C₇ R(K), C₇=2C₅=0.08115576246104…,
and in both cases equality holds exactly for the bodies similar to K₅.

Data of K₅ for L=2π: B=0.43173847820…, a(φ₅)=2.80981585873…, j(φ₅)=0.71638600712…, height/chord=0.3137446511….

**Notation.** As in II.2: L=2π, e=(0,1), u(θ)=(sin θ,cos θ), S the surface measure, dN=S, M=N−θ, W(θ)=∫_0^θ M cos, J(K)=2π⟨c(∂K)−s(K),e⟩=−½∫M²cos θ dθ. Now D is the diameter, and the half circles are U₊=(−π/2,π/2), U₋=(π/2,3π/2), with the closures Ū₊, Ū₋. On Ū₋ we write θ=π+ψ, |ψ|≤π/2. k(ψ)=ψ sin ψ+cos ψ (even, k'=ψ cos ψ). 𝒮 is the set of the measures S≥0 on the circle with ∫dS=2π, ∫u dS=0. We prove
 (3.1) J(K) ≤ λD(K) if L(K)=2π, with equality only for K₅ (up to translation).
This is (5): e may be the direction of c(∂K)−s(K). Note 2≤D≤π, since 2π=∫_0^π w dθ≤πD. The proof has three ranges: D≤2.044 (III.3), D≥2.1 (III.7), 2.044≤D≤2.1 (III.8). In the last two ranges the maximizer of a suitable functional is determined up to three parameters, and the last step is an interval computation (III.9).

## III.2 The one-parameter family

**Lemma III.1.** (i) a is strictly decreasing, from π (φ→0) to 2 (φ→π/2). (ii) J(K(φ))=j(φ) and j'=p a'. (iii) H=p a−j has exactly one zero φ₅ in (0,π/2); H<0 on (0,φ₅), H>0 on (φ₅,π/2). So j/a has its only maximum at φ₅, and λ=p(φ₅); 0.2549583<λ<0.2549584. (iv) If a(φ)≤2.1, then j(φ)<1/2. (v) K₅ is contained in the disc over its chord as diameter; so D(K₅)=2R(K₅)=a(φ₅).

*Proof.* Write s=sin φ, c=cos φ, g=G/tan φ. We use s<φ<G<s/c² (the last one: (s/c²−G)'=2s²/c³).
(i) a=2(π−φ−B tan φ), B tan φ=(π−φ−s)/(1+g). g decreases, since g'·tan²φ=(s−G)/c²<0, and g>c. So (B tan φ)'>−(1+c)/(1+g)>−1 and a'<0. Limits: g→1, B tan φ→π/2, and g→0, B tan φ→π/2−1.
(ii) The first claim follows from (3.4) and (3.13): J=u+a, since the lower edge gives ∫k dY=a, 𝒢(Y)=0. Along the curve put Λ=1+B/c². From φ+B tan φ+a/2=π and a=2s+2BG we have ½da=−Λdφ−(s/c)dB and ½da=cΛdφ+G dB, so (1+c)Λdφ+(G+s/c)dB=0. Now
 dj−p da = {2Bs²/c+2(1+c)(1−B/c)}Λdφ+{2(G−s)+2B(s/c²−G)+2(1+c)(1−B/c)s/c}dB = 2(1−B)[(1+c)Λdφ+(G+s/c)dB]=0.
(iii) H'=p'a+pa'−j'=p'a and (j/a)'=H a'/a². ϱ<1 is equivalent to φ+2s+cG>π, i.e. to φ>φ₆=0.908… (II.8). For φ≤φ₆ we have p≤0<j, so H<0. On [0.9,1.3] p'>0, so H increases there; on [1.3,π/2) H>0. These two facts, the enclosure of φ₅ and λ, and (iv) are checked by interval arithmetic in one variable (code_A/cert5_constants.py; near π/2 one uses that cos φ G(φ) decreases on [1,π/2) with the limit 0).
(v) Put the origin at the middle of the chord. For 0≤θ≤φ₅ the point of the arc with normal u(θ) is (x,y), x=∫_0^θ(1+B/cos²)cos, y=∫_θ^{φ₅}(1+B/cos²)sin. As x'=(1+B/cos²θ)cos θ and y'=−x'tan θ,
 (x−y tan θ)'=x'/cos²θ−y/cos²θ=(cos θ+B/cos θ−y)/cos²θ>0,
because y≤y(0)=0.8815…<1.3141…=2√B≤cos θ+B/cos θ. So x>y tan θ for θ>0, and (x²+y²)'=2x'(x−y tan θ)>0. Hence |(x,y)| is largest at the end points of the chord. As R≥D/2≥a/2, we get D=2R=a. ∎

## III.3 Bodies with D≤2.044

**Proposition III.2.** If L(K)=2π and D=D(K)≤2.044, then J(K)<λD.

*Proof.* Let w be the width function, w(θ)=h(θ)+h(θ+π), and ξ=D−w≥0; ∫_{U₊}ξ dθ=πD−2π. Put S*(·)=S(·+π), M^o(θ)=½(M(θ)−M(θ+π)), 2M^e(θ)=M(θ)+M(θ+π). As w+w''=S+S* and dM=S−dθ, we have 2M^e=w'+H with an H such that H'=w−2=D−2−ξ, and
 J=−½∫_{U₊}(M(θ)²−M(θ+π)²)cos θ dθ=−2∫_{U₊}M^eM^o cos θ dθ=−∫_{U₊}w'M^o cos θ dθ−∫_{U₊}H M^o cos θ dθ.
Since ∫_{U₊}M^o cos θ dθ=½∫_0^{2π}M cos θ dθ=0, a constant may be added to H. As ∫_{U₊}H'=0 and H'≤D−2, the oscillation of H on U₊ is ≤π(D−2); so we may take |H|≤π(D−2)/2. Integrate the first term by parts (w'=−ξ', dM^o=½(dS−dS*)):
 (3.2) J=½∫_{U₊}ξ cos θ (dS*−dS)+∫_{U₊}ξM^o sin θ dθ−∫_{U₊}H M^o cos θ dθ.
*The bound |M^o|≤½(π−D+ξ).* π−2M^o(θ)=N(θ+π)−N(θ) is the length of an arc of ∂K between the support points for u(θ) and −u(θ), so it is ≥w; the complementary arc also has length ≥w. So |2M^o|≤π−w.
*First term.* It is ≤½∫ξ cos θ (w+w'')dθ. By parts, with ξ(π/2)=ξ(−π/2), ∫ξcos θ dw'=∫w'²cos θ dθ−∫ξ'ξ sin θ dθ=∫w'²cos θ+½∫ξ²cos θ−ξ(π/2)². The support points for ±u(θ) differ by the vector w u+w'u', so w'²≤D²−w²=ξ(2D−ξ). Therefore the first term is
 ≤½∫[ξ(D−ξ)+ξ(2D−ξ)+½ξ²]cos θ=∫_{U₊}(3D/2·ξ−¾ξ²)cos θ dθ.
*Third term.* It is ≤½π(D−2)·½∫_{U₊}(π−D+ξ)cos θ dθ≤½π(D−2)[(π−D)+½π(D−2)].
*First and second term together:* they are ≤∫_{U₊}ξ·Θ dθ, Θ=(3D/2)cos θ+½(π−D)|sin θ|+ξ(½|sin θ|−¾cos θ). We claim Θ≤E₀:=√(9D²/4+(π−D)²/4). This is clear if ½|sin θ|≤¾cos θ. Otherwise |θ|≥0.98 and cos θ<0.558, so (3D/2)cos θ+½(π−D)|sin θ|<1.72+0.58=2.3, while E₀≥3. Moreover K lies in a rectangle with the sides w_min and ≤D, so 2π≤2(D+w_min) and ξ≤D−w_min≤2D−π<0.95, ½ξ<0.5. So Θ<E₀.
Altogether
 (3.3) J≤π(D−2)·{√(9D²/4+(π−D)²/4)+½(π−D)+¼π(D−2)}=:E(D).
E increases on [2,2.044], because {…} has the derivative ≥(9D/4−½)/E₀−½+π/4>0. E(2.0435)=0.50526…<0.5099<2λ and E(2.044)=0.51118…<0.5210<2.0435λ. So J≤E(D)<λD for 2≤D≤2.0435 and for 2.0435≤D≤2.044. ∎

## III.4 Pairs of measures; first-order conditions

A *pair* is p=(X,Y), where X≥0 is a finite measure on Ū₊, Y≥0 a finite measure on Ū₋, and S:=X+Y∈𝒮. Let 𝒫 be the set of all pairs (convex and compact for the weak topology), J(p)=J(X+Y) and
 V(X)=∫(cos θ,−sin θ)dX=:(a,−b).
Going clockwise along ∂K, X is an arc from a point Q to a point P and Y the arc from P back to Q; P−Q=V(X). P belongs to the right face F⁺ of K (outer normal u(π/2)) and Q to the left face F⁻; the vertical edges are divided between X and Y. Conversely, for given K with L=2π choose P∈F⁺, Q∈F⁻ with minimal distance and cut ∂K at P and Q; this gives a pair p_K with |V(X)|≤D(K). (We allow b=0 and vertical edges on both sides.) V and J are continuous on 𝒫, and this makes the existence of maximizers trivial.

**Lemma III.3.** For every pair, with 𝒢(X)=∬|sin θ−sin θ'|dX dX' and the same for Y,
 (3.4) J=[¼𝒢(X)−∫k dX]+[∫k dY−¼𝒢(Y)] (k(θ) on Ū₊, k(ψ) on Ū₋).
*Proof.* Let ℓ₊=|X|, ℓ₋=|Y|, N₊(θ)=½∫sgn(θ−θ')dX(θ'), N₋(ψ)=½∫sgn(ψ−ψ')dY. For some constant c₀: M=N₊−θ+c₀ on U₊ and M(π+ψ)=N₋(ψ)−ψ+c₀ on U₋ (the constants agree since ½(ℓ₊+ℓ₋)=π). Now ∫_{U₊}N₊²cos=½ℓ₊²−½𝒢(X), ∫_{U₊}θN₊cos=½πℓ₊−∫k dX, ∫_{U₊}N₊cos=−∫sin θ dX=−b; the same holds for Y, with ∫sin ψ dY=b by ∫u dS=0. So the terms with c₀ cancel in ∫M²cos θ dθ=∫_{U₊}−∫_{−π/2}^{π/2}(…)cos ψ dψ, and
 ∫M²cos θ dθ=½(ℓ₊²−ℓ₋²)−π(ℓ₊−ℓ₋)−½𝒢(X)+½𝒢(Y)+2∫k dX−2∫k dY.
As ℓ₊+ℓ₋=2π, the first two terms cancel. ∎

Let q≥0 be a C¹ function on [−π/2,π/2], 𝒬(Y)=∫q(ψ)dY, μ≥0, and let Φ:ℝ²→[0,∞] be convex. Consider F(p)=J(p)−μ𝒬(Y)−Φ(V(X)).

**Lemma III.4.** Let Φ((2,0))<∞ and let p=(X,Y) be a maximizer of F on 𝒫. Then there are α∈ℝ, c∈ℝ² and a subgradient ν=(ν₁,ν₂)∈∂Φ(V(X)) such that
 Δ₊(θ)=α+⟨c,u(θ)⟩+ν₁cos θ−ν₂sin θ−W(θ)≥0 on Ū₊, with equality on supp X,
 Δ₋(ψ)=α+⟨c,u(π+ψ)⟩+μq(ψ)−W(π+ψ)≥0 for |ψ|≤π/2, with equality on supp Y.
*Proof.* For p'∈𝒫, p_t=(1−t)p+tp', (2.1) and ∫M(M'−M)cos θ dθ=−∫W d(S'−S) give J(p_t)=J(p)+t∫W d(S'−S)+O(t²). By the convexity of Φ
 ∫W dS'−μ𝒬(Y')−Φ(V(X'))≤∫W dS−μ𝒬(Y)−Φ(V(X))=:y₀ for all p'∈𝒫.
Let 𝒞⊂ℝ⁶ be the convex cone of all (|S'|,∫u dS',V(X'),y), y≤∫W dS'−μ𝒬(Y'), where X',Y'≥0 are arbitrary finite measures on Ū₊, Ū₋ and S'=X'+Y'. It does not meet the convex set 𝒟={(2π,0,v,y): y>y₀+Φ(v)}. Separate them: there is (α,c,ν,κ)≠0 with κy−αx−⟨c,z⟩−⟨ν,v⟩ ≤0 on 𝒞 and ≥0 on 𝒟; κ≥0. If κ=0, then A(X',Y')=∫(α+⟨c,u⟩)dS'+⟨ν,V(X')⟩ is ≥0 for all X',Y'≥0, and ≤0 for the pair (dθ,dθ), whose V is (2,0). So both integrands vanish identically: α+⟨c,u⟩=0 on Ū₋, hence α=0, c=0, and then ν=0; a contradiction. So let κ=1. The inequality on 𝒞 says Δ₊≥0 and Δ₋≥0. The inequality on 𝒟 gives y₀+Φ(v)−2πα−⟨ν,v⟩≥0 for all v, and for v=V(X) the left side is −∫Δ₊dX−∫Δ₋dY≤0. So these integrals vanish and Φ(v)−⟨ν,v⟩ has its minimum at V(X). ∎

## III.5 The lower part: two lemmas

**Lemma III.5.** Let Y consist of the masses t≥0 at ψ=−π/2 (vertical edge below P), t'≥0 at ψ=π/2 (vertical edge below Q) and ℓ>0 at an angle ψ∈(−π/2,π/2). Let V=(a,−b), m=|V|, ℓ₋=|Y|, v(Y)=∫k dY−¼𝒢(Y).
(a) If t'=0, then a=ℓcos ψ, b+t=ℓsin ψ, tan(π/4−ψ/2)=a/(ℓ₋+b), t=(ℓ₋²−m²)/(2(ℓ₋+b)), and
 (3.5) v(Y)=t(π/2−½(ℓ₋+b))+ψ(b+t)+a.
(b) If b=0, then v(Y)≤ the value (3.5) with b=0 and the same a and ℓ₋.
*Proof.* (a) Closing gives a and b+t. As ℓ₋+b=ℓ+t+b=ℓ(1+sin ψ), we get the third formula, and ℓ²=a²+(b+t)², ℓ=ℓ₋−t give the fourth. Finally ∫k dY=πt/2+ℓ(ψ sin ψ+cos ψ) and ¼𝒢(Y)=½tℓ(1+sin ψ).
(b) Let x=t−t'=ℓsin ψ and t+t'=ℓ₋−ℓ, ℓ²=a²+x². Then ¼𝒢=½[tℓ(1+sin ψ)+t'ℓ(1−sin ψ)+2tt']=½ℓ(ℓ₋−ℓ)+½x²+¼(ℓ₋−ℓ)²−¼x²=¼(ℓ₋²−a²), so v=½π(ℓ₋−ℓ)+ψx+a−¼(ℓ₋²−a²). For fixed a, ℓ₋ and x>0: dv/dx=ψ+sin ψ cos ψ−½π sin ψ. This function of ψ∈[0,π/2] is 0 at both ends and has the derivative cos ψ(2cos ψ−π/2), which changes its sign once, from + to −; so it is ≥0. By symmetry v is largest if |x| is largest, i.e. t'=0 or t=0. ∎

**Lemma III.6 (two neighbouring lower edges).** Let Y have the atoms ψ₁<ψ₂ in U₋, with masses ℓ₁, ℓ₂, and no mass between them; δ=ψ₂−ψ₁, ψ̄=½(ψ₁+ψ₂), s=ℓ₁+ℓ₂. For small τ replace them by atoms of masses ℓ₁+τ, ℓ₂−τ at ψ₁(τ), ψ₂(τ) such that the vector sum of the two edges does not change (as in II.6). X, |Y| and V do not change, and if s≥2δ, then at τ=0
 (3.6) 4ℓ₁ℓ₂cos(δ/2)cot(δ/2)·d²J/dτ²=𝓑 ≥ 2 min(ℓ₁,ℓ₂)cos ψ̄·(s−2δ+2 sin δ) > 0,
 𝓑:=cos ψ̄·s(s−2σ)+sin ψ̄·(ℓ₁−ℓ₂)T(s−2σ−4 sin δ), σ=δ−sin δ, T=tan(δ/2).
*Proof.* By (3.4) J depends on τ only through ℓ₁k(ψ₁)+ℓ₂k(ψ₂)−½ℓ₁ℓ₂(sin ψ₂−sin ψ₁): the contributions of the other atoms of Y to 𝒢 depend only on s and on ℓ₁sin ψ₁+ℓ₂sin ψ₂, which are constant. By (2.10) ℓ₁ψ₁'=ℓ₂ψ₂'=T, ℓ₁'=1=−ℓ₂'. This gives (see (2.11))
 dJ/dτ=½(ℓ₁−ℓ₂)cos ψ̄ sin(δ/2)+½s sin ψ̄ sin(δ/2)T−σ sin ψ̄/cos(δ/2).
Differentiate once more with ψ̄'=Ts/(2ℓ₁ℓ₂), δ'=T(ℓ₁−ℓ₂)/(ℓ₁ℓ₂), σ'=2sin²(δ/2)δ', and use ℓ₁ℓ₂+¼(ℓ₁−ℓ₂)²=¼s². The coefficient of cos ψ̄ in (ℓ₁ℓ₂/T)J'' is ¼s²cos(δ/2)+¼s²sin(δ/2)T−½σs/cos(δ/2)=s(s−2σ)/(4cos(δ/2)). The coefficient of sin ψ̄ is (ℓ₁−ℓ₂)·[¼s sin(δ/2)/cos²(δ/2)−2 sin²(δ/2)/cos(δ/2)−½σ sin(δ/2)/cos²(δ/2)]=(ℓ₁−ℓ₂)T(s−2σ−4 sin δ)/(4cos(δ/2)). This is the equality in (3.6).
Let r=s−2δ≥0, so s−2σ=r+2sin δ, and let ℓ=min(ℓ₁,ℓ₂), |ℓ₁−ℓ₂|=s−2ℓ. As |ψ̄|<π/2−δ/2, |sin ψ̄|T<cos ψ̄. So 𝓑≥cos ψ̄·[s(r+2sin δ)−(s−2ℓ)|r−2sin δ|]. If r≥2sin δ, then […]=4s sin δ+2ℓ(r−2sin δ)≥2ℓ(r+2sin δ), because s≥2ℓ. If r<2sin δ, then […]=2sr+2ℓ(2sin δ−r)≥2ℓ(r+2sin δ). ∎

## III.6 The upper part; the case without a catenary arc; one lower edge

**Lemma III.7.** Let S=X+Y∈𝒮 as in III.4, X(U₊)>0, and suppose that Δ₊(θ)=α+β cos θ+γ sin θ−W(θ)≥0 on Ū₊, with equality on supp X. Choose the constant in M such that γ=0, and put B=−β. Then there is an interval I⊂U₊ such that on U₊ X=(1+B/cos²θ)dθ on I and X=0 outside I; and M=B tan θ on I. If B≤0, then S≤dθ on U₊. If B>0, then I is compact and X has no mass at ±π/2.
*Proof.* The first part is II.4(a),(b); there only the values of Δ on U₊ are used. If B>0, then I is compact in U₊, since 1/cos² is not integrable at ±π/2. By (2.2) Δ₊'(θ)=B sin θ−M cos θ→±B for θ→±π/2, so Δ₊(±π/2)>0 and X has no mass there. ∎

**Proposition III.8.** Let S∈𝒮 and S≤dθ on the open half circle U₊. Then J(S)<1/2.

*Proof.* Let 𝒰 be the (convex, compact) set of these S, and let S be a maximizer of J on 𝒰. We may assume S(U₊)>0; otherwise K is a segment and J=0.
**First-order conditions.** As in III.4, ∫W dS'≤∫W dS for S'∈𝒰. The set of all (∫dS',∫u dS',y) with y≤∫W dS', S'≥0, S'≤dθ on U₊, is convex; its projection to the first three coordinates contains a neighbourhood of (2π,0) (take S'=½dθ+½π(δ_{π/2}+δ_{−π/2}) and change its density on U₊). So there are α, c such that, with Δ=α+⟨c,u⟩−W, S maximizes −∫Δ dS' among all S'≥0 with S'≤dθ on U₊. With the constant of M chosen as before, Δ=α−B cos θ−W and Δ'=B sin θ−M cos θ. The maximum property means: Δ≥0 on Ū₋, Δ=0 on supp S∩Ū₋; and on U₊ S=g dθ, 0≤g≤1, with g=1 where Δ<0 and g=0 where Δ>0. From 2J=∫W dS−∫W dθ (II.3) we get 2J=∫Δ dθ−∫Δ dS, hence
 (3.7) 2J=∫_0^{2π}max(Δ,0)dθ.
**(ii) B>0.** On U₊ M is continuous and nonincreasing (dM=(g−1)dθ), so Δ'/cos θ=B tan θ−M is strictly increasing. Hence {Δ<0}∩U₊ is an interval (θ₁,θ₂), it is not empty since S(U₊)>0, S=dθ there and S=0 on the rest of U₊; and if θ₂<π/2, then Δ(π/2)>0 and S({π/2})=0; similarly for θ₁. In U₋ there are at most three atoms (II.4(c)), and (2.6) holds: n(ψ_j±)=κ(ψ_j)±½ℓ_j, κ(x)=x+B tan x. (Proof as in II.4(d). To compensate the motion of the atom one changes θ₁, θ₂ and ℓ_j by O(ε); this is possible, because the three vectors (1,u(θ₁)), (1,u(θ₂)), (1,u(π+ψ_j)) are linearly independent. If θ₂=π/2 has to be enlarged, one adds a mass at π/2. As Δ=0 at θ₁, θ₂, π+ψ_j, the compensation costs only O(ε²).) So neighbouring atoms in U₋ satisfy ℓ₁+ℓ₂=2(κ(ψ₂)−κ(ψ₁))≥2(ψ₂−ψ₁), and by Lemma III.6 S would not be a maximizer. So there is only one atom in U₋, with length ℓ and angle ψ. If ±π/2 had no mass, then K would be a segment of a disc with radius 1, of perimeter ≤π+2<2π. So by reflection let t=S({π/2})>0; then θ₂=π/2. Put θ₁=−f. If also S({−π/2})>0, then f=π/2, b=0, and by Lemma III.5(b) and (3.4) J does not decrease if we pass to one vertical edge at the right. So let S({−π/2})=0. For the arc X=dθ on [−f,π/2] we have a=1+sin f, b=cos f, and an integration gives ¼𝒢(X)−∫k dX=−a−½(π/2−f)b. By (3.4) and (3.5), with ℓ₋=3π/2−f,
 (3.8) J=t(π/2−½(ℓ₋+b))+ψ(b+t)−½(π/2−f)b, tan(π/4−ψ/2)=a/(ℓ₋+b), t=(ℓ₋²−a²−b²)/(2(ℓ₋+b)).
This function of f is <1/2 for |f|≤π/2 (interval computation in one variable, code_A/cert5_lemmaU.py, part (ii); numerically the maximum is 0.4896).

**(i) B≤0.** Put β=−B≥0. *Δ≥0 on U₊:* let (θ_a,θ_b) be a component of {Δ<0}∩U₊. As Δ(±π/2)≥0, Δ(θ_a)=Δ(θ_b)=0. In the component g=1, M is constant, and Δ'/cos θ=−β tan θ−M is nonincreasing; so Δ first increases and then decreases, hence Δ≥0 there, a contradiction. So Δ≥0 everywhere, Δ=0 on supp S, and 2J=∫_0^{2π}Δ dθ. By Lemma III.7 S=(1−β/cos²θ)dθ on an interval I⊂U₊ with the end points −q'<q, M=−β tan θ on I, β≤cos²q, β≤cos²q', and S=0 on U₊∖I. In U₋ there are at most three atoms ψ₁<…<ψ_r, and (2.6) holds: for β>0 as in II.4(d), because 0<1−β/cos²θ<1 inside I; for β=0 as in (ii). So all formulas of II.5 are valid here (with b replaced by β); but we need sharper estimates.

*Right side.* If π/2∈supp S, then β=0 and q=π/2 (II.5); put R=0, h=0, χ=ε=0. If π/2∉supp S, put p=−ψ₁, ε=π/2−p, χ=π−p−q, t=(χ−sin χ)/(1−cos χ). By II.5: 0<ε<π/2, 0<χ<1.6, sin q=cos(χ−ε), cos q=sin(χ−ε)>0, and
 β=sin(χ−ε)(t cos ε−sin ε), R:=∫_q^{π+ψ₁}Δ dθ=A₁(χ)cos ε+A₂(χ)sin ε,
 h:=ℓ₁cos p=2(χ−sin χ)sin ε+2t sin χ cos ε,
 A₁=2(1−cos χ)−χ sin χ−t(χ−sin χ), A₂=χ(2+cos χ)−3 sin χ.
In both cases let z=sin q−βG(q)−h (so z=1 if π/2∈supp S). On the left side we have in the same way (by reflection) q', ε', χ', R', h', z' with the same β.

*Claim 1: z+z'≥0.* The horizontal width of K is ∫_I(cos θ−β/cos θ)dθ=sin q−βG(q)+sin q'−βG(q'). It is the sum of the horizontal extents of the lower edges. If ±π/2∉supp S, then ψ₁=−p<0 and ψ_r=p'>0; so the first and the last lower edge are different and h+h'≤ the width. If π/2 or −π/2 is in supp S, then h=0 or h'=0 and the same inequality holds.

*Claim 2: z≤ζ(β):=√(1−β)−βG(arccos√β).* Indeed h≥0, and sin x−βG(x) increases on the interval where cos²x≥β; this interval contains q, and at its right end cos²x=β. Moreover ζ'(β)=−G(arccos√β)≤0.

*Claim 3.* For −π/2≤p₁<p₂≤π/2 let E(ψ)=n₀(sin ψ−sin p₁)−k(ψ)+k(p₁), n₀=(k(p₂)−k(p₁))/(sin p₂−sin p₁), and Λ(p₁,p₂)=∫_{p₁}^{p₂}E dψ. If Δ(π+p₁)=Δ(π+p₂)=0, then ∫_{p₁}^{p₂}Δ(π+ψ)dψ≤Λ(p₁,p₂); and Λ increases if the interval is enlarged. *Proof.* Use x=sin ψ as variable. Since dk/dx=ψ, k is a convex function of x; so E is concave in x and E≥0 on [p₁,p₂]. Between neighbouring atoms (2.5) gives Δ(π+ψ)=const+n sin ψ−k(ψ)−β cos ψ, so E−Δ is there an affine function of x plus β√(1−x²), hence concave; at p₁, p₂ and at the atoms it equals E≥0. So Δ≤E. For the second claim: the difference of the functions E for two intervals is affine in x and ≥0 at the end points of the smaller one. ∎

*Conclusion.* By reflection let z≥z'; by Claim 1 z≥0 and z'≥−z. We have 2J=R+R'+∫Δ(π+ψ)dψ over [p₁,p₂], where p₁=ψ₁ or −π/2, p₂=ψ_r=π/2−ε' (also if −π/2∈supp S, ε'=0). By Claim 3 and by symmetry the last integral is ≤Λ(−π/2,π/2−ε')=Λ(−(π/2−ε'),π/2)=:Λ₀−loss(ε'), Λ₀=Λ(−π/2,π/2)=π²/2−4, loss≥0. Let z_k=0, 0.1, …, 0.8, 1 (k=0,…,9) and z∈[z_k,z_{k+1}]. Then ζ(β)≥z_k, z'≥−z_{k+1}, and 2J≤Λ₀+r_k+s_k, if
 r_k ≥ R on {z≥z_k}, s_k ≥ R−loss(ε) on {z≥−z_{k+1}, ζ(β)≥z_k}
for all (χ,ε), 0<χ<1.6, 0<ε<π/2, with χ>ε and 0≤β≤sin²(χ−ε). For χ≤0.3 R≤A₁(0.3)+A₂(0.3)<0.0003, as A₁, A₂ increase on (0,1.6] (II.5). For 0.3≤χ≤1.6 the program code_A/cert5_lemmaU.py, part (i), proves these two inequalities by interval arithmetic with numbers r_k, s_k (code_A/thresholds.py) such that Λ₀+r_k+s_k<0.998 for k=0,…,8. (Numerically the largest value of Λ₀+sup+sup is 0.990.) So 2J<0.998. ∎

**Lemma III.9 (one lower edge).** Let S=X+mδ_{π+τ₀}∈𝒮 with X≥0 on Ū₊, m>0, |τ₀|≤π/2. Then J(S)≤1/2, or there is φ∈(0,π/2) with a(φ)=m and J(S)≤j(φ). If J(S)=j(φ)>1/2, then S is the measure of K(φ).

*Proof.* For fixed m the set of these S is compact. Let S be a maximizer of J on it, and suppose J(S)>1/2. Then |τ₀|<π/2 and X(U₊)>0 (otherwise K is a segment, J=0), and m<|X|.
*Variation of X.* For X' with |X'|=|X|, ∫u dX'=∫u dX we get ∫W dX'≤∫W dX, and (|X|,∫u dX) is an interior point of the cone of all (|X'|,∫u dX'), because |∫u dX|=m<|X| and ∫cos θ dX>0. By separation there are α,β,γ with Δ₊=α+β cos θ+γ sin θ−W≥0 on Ū₊, =0 on supp X. Now Lemma III.7 applies. By Proposition III.8 B>0. So X=(1+B/cos²θ)dθ on a compact interval I=[−φ₁,φ₂]⊂U₊, M=B tan θ on I, and X has no mass at ±π/2.
*Rotation of the edge.* Replace τ₀ by τ₀+ε and add to X a density ρ_ε=O(ε) on I with ∫ρ_ε=0 and ∫uρ_ε=−m(u(π+τ₀+ε)−u(π+τ₀)). By (2.1), with W=α−B cos θ on I,
 0≥J(S_ε)−J(S)=m[g(π+τ₀+ε)−g(π+τ₀)]+½m²|ε|cos τ₀+O(ε²), g=W+B cos θ, g'=M cos θ−B sin θ.
For ε>0 and ε<0 this gives M(π+τ₀+)−m/2≥B tan τ₀≥M(π+τ₀−)+m/2; the two outer terms are equal. As M(π+τ₀−)=B tan φ₂−(π+τ₀−φ₂) and M(π+τ₀+)=−B tan φ₁+(π−φ₁−τ₀), we get κ(τ₀)=½(κ(φ₂)+κ(−φ₁)), κ(x)=x+B tan x. This, B>0 and the closing condition ∫_I u dκ=m u(τ₀) are all that is used in II.7; so τ₀=0 and φ₁=φ₂=:φ.
Now m=∫_I cos θ dX=2sin φ+2B G(φ), and |X|=2φ+2B tan φ=2π−m. So B=B(φ), m=a(φ), S is the measure of K(φ), J(S)=j(φ). By Lemma III.1(i) φ is determined by m. So every S with J(S)>1/2 satisfies J(S)≤j(φ), and in the case of equality S is itself a maximizer, i.e. S=K(φ). ∎

## III.7 Bodies with D≥2.1

Let F(p)=J(p)−λmax(2.1,|V(X)|) for p=(X,Y)∈𝒫.

**Proposition III.10.** F≤0 on 𝒫, and F(p)=0 only if X+Y is the measure of K₅.

Consequence: if L(K)=2π and D(K)≥2.1, then for the pair p_K (III.4) J(K)≤λmax(2.1,|V|)≤λD(K), with equality only for K₅.

*Proof.* Let p=(X,Y) be a maximizer of F. The pair of K₅ gives F(p)≥0. So J(p)≥2.1λ>0.535. Reflection in the y-axis changes the sign of b and does not change F; so let b≥0. Then a>0 (otherwise K is a segment). m:=|V|. We use Lemma III.4 with μ=0, Φ(v)=λmax(2.1,|v|). So ν=λ'V/m with 0≤λ'≤λ (λ'=λ if m>2.1, λ'=0 if m<2.1), i.e. ν₁=λ'a/m≥0, ν₂=−λ'b/m≤0.

**1. Upper part.** Choose the constant in M such that Δ₊ has no term sin θ: c₁=ν₂; and put B=−(c₂+ν₁). So Δ₊=α−B cos θ−W. By Lemma III.7 and Proposition III.8 (J>1/2) B>0, X=(1+B/cos²θ)dθ on I=[−φ₁,φ₂]⊂U₊, and there is no mass of X at ±π/2; Δ₊(±π/2)>0. Then b=(cos φ₁−cos φ₂)(1+B/(cos φ₁cos φ₂))≥0 gives φ₂≥|φ₁|.

**2. Derivative of Δ₋.** With n(ψ)=M(π+ψ)+ψ, B₋:=B+ν₁≥B and κ₋(ψ):=ψ+B₋tan ψ+ν₂,
 (3.9) Δ₋=α−ν₂sin ψ+B₋cos ψ−W(π+ψ), Δ₋'(ψ)=cos ψ·(n(ψ)−κ₋(ψ)).

**3. Y has at most three atoms** (counted on Ū₋, so also at ψ=±π/2), and no other part: as in II.4(c); the variation Y+τη with ∫dη=0, ∫u dη=0 does not change X, V, and J is strictly convex in τ. As a>0, there is an atom in U₋.

**4. Positions.** *If Y has at least two atoms, then for every atom ψ_j∈U₋ (mass ℓ_j)*
 (3.10) n(ψ_j±)=κ₋(ψ_j)±½ℓ_j.
Proof: let ψ_i be another atom; u(π+ψ_i), u(π+ψ_j) are linearly independent. Replace ψ_j by ψ_j+ε, change the masses ℓ_i, ℓ_j by O(ε) such that ∫u dY does not change, and compensate the change of |Y| by a density ρ_ε=O(ε) on I with ∫cos θρ_ε=∫sin θρ_ε=0. This gives a pair with the same V. As Δ₊=0 on I and Δ₋(ψ_i)=Δ₋(ψ_j)=0, (2.1) gives F(p_ε)−F(p)=−ℓ_jΔ₋(ψ_j+ε)+½ℓ_j²|ε|cos ψ_j+O(ε²)≤0. So Δ₋'(ψ_j+)≥½ℓ_jcos ψ_j and Δ₋'(ψ_j−)≤−½ℓ_jcos ψ_j. The jump of Δ₋' at ψ_j is ℓ_jcos ψ_j, so there is equality. ∎

**5. There is exactly one atom in U₋.** Otherwise take two neighbouring atoms ψ₁<ψ₂ in U₋. By (3.10) ½(ℓ₁+ℓ₂)=κ₋(ψ₂)−κ₋(ψ₁)≥ψ₂−ψ₁. By Lemma III.6 J, and so F (V is constant), is strictly convex along the curve of that lemma near τ=0; a contradiction to the maximality.

**6. No mass at ψ=π/2.** Comparing the formulas for Δ₊ and Δ₋ at θ=−π/2≡3π/2, we get Δ₋(π/2)=Δ₊(−π/2)−ν₂>0.

So Y consists of a mass t≥0 at ψ=−π/2 and an atom ℓ at ψ∈U₋.

**7. t=0.** Then Lemma III.9 applies (edge length ℓ=m). As J(p)>1/2, J(p)≤j(φ)≤λa(φ)=λm, so F(p)≤0; and F(p)=0 implies j(φ)=λa(φ), φ=φ₅, and X+Y=K₅.

**8. t>0.** Then n=const=:n₁ on (−π/2,ψ), Δ₋(−π/2)=Δ₋(ψ)=0 and n₁=κ₋(ψ)−½ℓ by (3.10). So ∫_{−π/2}^ψcos x(κ₋(ψ)−κ₋(x))dx=½ℓ(1+sin ψ). The left side is ψ+π/2−cos ψ+B₋(1+sin ψ)/cos ψ. With a=ℓcos ψ and r₀=cos ψ/(1+sin ψ)=tan(π/4−ψ/2) this is
 (3.11) B+λ'a/m=½a−r₀(ψ+π/2−cos ψ). Hence 0≤res:=½a−r₀(ψ+π/2−cos ψ)−B≤λ.
By Proposition III.12(B) below, J(p)<λmax(2.1,m), i.e. F(p)<0; a contradiction. ∎

## III.8 Bodies with 2.044≤D≤2.1

In this range a further quantity ≤D is needed. Let ψ*=1−π/2 and
 q(ψ)=∫_0^1max(cos(ψ−z),0)dz; q(ψ)=sin 1 cos ψ+(1−cos 1)sin ψ for ψ≥ψ*, q(ψ)=1+sin ψ for ψ≤ψ*.
q is C¹ and ≥0 on [−π/2,π/2], q(−π/2)=0, and for all pairs 𝒬(Y)=∫q dY≤D(K): an edge of length l with outer normal u(π+ψ) has the component l·cos(ψ−z) in the direction (−cos z,sin z), and the sum of the positive components over the whole boundary is the width of K in this direction. Let μ=0.01.

**Proposition III.11.** For all p=(X,Y)∈𝒫 with b≥0 and |V(X)|≤2.1: J(p)−μ(𝒬(Y)−2.1)<λmax(2.044,|V(X)|).

Consequence: if L(K)=2π and 2.044≤D(K)≤2.1, then J(K)<λD(K). (By reflection b≥0 for p_K; |V|≤D≤2.1, 𝒬≤D≤2.1.)

*Proof.* Let Φ(v)=λmax(2.044,|v|) if |v|≤2.1 and v₂≤0, Φ(v)=∞ otherwise, and let p be a maximizer of F=J−μ𝒬−Φ(V) on 𝒫. Suppose F(p)≥−2.1μ. Then J(p)≥2.044λ−0.021>1/2. V=(a,−b), m=|V|≤2.1, a>0. Lemma III.4 gives ν=λ'V/m+(0,ζ) with λ',ζ≥0 and ζ=0 if b>0 (Φ is the sum of λmax(2.044,|v|) and of the indicator functions of the disc |v|≤2.1 and of the half-plane v₂≤0; the interiors of these two sets intersect, so the subgradients add). So ν₁=λ'a/m≥0; and ν₂≤0 if b>0.

**1.** As in III.7: B>0, X=(1+B/cos²θ)dθ on [−φ₁,φ₂], φ₂≥|φ₁|, no mass of X at ±π/2, Δ₊(±π/2)>0. With B₋=B+ν₁≥B and κ₋(ψ)=ψ+B₋tan ψ+ν₂,
 Δ₋=α−ν₂sin ψ+B₋cos ψ+μq(ψ)−W(π+ψ), Δ₋'=cos ψ·(n(ψ)−κ̃(ψ)), κ̃:=κ₋−μq'/cos ψ.
q'/cos ψ is 1 for ψ≤ψ* and 1−cos 1−sin 1 tan ψ for ψ≥ψ*; it is continuous and nonincreasing. So κ̃(ψ')−κ̃(ψ)≥ψ'−ψ for ψ<ψ'. As 𝒬 is linear in Y and q is C¹, the steps 3 and 4 of III.7 remain true, with κ̃ instead of κ₋ in (3.10).

**2. There is exactly one atom in U₋.** Suppose that ψ₁<ψ₂ are neighbouring atoms in U₋; notation of Lemma III.6. By (3.10)
 (3.12) s=2(κ̃(ψ₂)−κ̃(ψ₁))≥2δ, so 𝓑≥2min(ℓ₁,ℓ₂)cos ψ̄(r+2sin δ), r=s−2δ.
Moreover *ℓ₁,ℓ₂≥2δ/3*: since Δ₋(ψ₁)=Δ₋(ψ₂)=0, n=κ̃(ψ₁)+½ℓ₁ is the mean of κ̃ on [ψ₁,ψ₂] with the weight cos ψ; so ½ℓ₁ is at least the weighted mean of ψ−ψ₁, and this is ≥δ/3 because the weight is concave and ≥0. In the same way for ℓ₂.
Let ω=ψ*−ψ₁. *If ω<0 or ω>δ*, then near τ=0 𝒬 is constant along the curve of Lemma III.6 (q is on the relevant side of ψ* a combination of cos, sin, resp. of 1, sin). So F is strictly convex along the curve; a contradiction. *Let 0≤ω≤δ.* As ψ₁>−π/2 and ψ₂<π/2, ω<1 and δ<π−1+ω. For ψ≤ψ* q(ψ)=sin 1 cos ψ+(1−cos 1)sin ψ+1−cos(ψ*−ψ). So 𝒬 is constant plus f=ℓ₁(1−cos ω) as long as ψ₁(τ)≤ψ*≤ψ₂(τ), and constant otherwise; F is C¹ along the curve and its one-sided second derivatives at τ=0 are J'' or J''−μf''. From ω'=−T/ℓ₁, T'=½(1+T²)T(1/ℓ₂−1/ℓ₁):
 f''=T²cos ω/ℓ₁−½T sin ω[(1−T²)/ℓ₁+(1+T²)/ℓ₂], 4ℓ₁ℓ₂cos(δ/2)cot(δ/2)f''=4ℓ₂sin(δ/2)cos ω−2 sin ω(ℓ₁+ℓ₂cos δ)/cos(δ/2)=:𝓡.
We show 𝓑>μ𝓡. Then F is strictly convex near τ=0, a contradiction.

*δ≤π/2.* Then 𝓡≤4ℓ₂sin(δ/2)≤2δs. As sin δ≥2δ/π, 𝓑≥(4δ/3)cos ψ̄·(2/π)(r+2δ)=(8/(3π))δs cos ψ̄. Here ψ̄=ψ*−ω+δ/2 is between ψ*−½ and ψ*+π/4, so cos ψ̄≥sin(½)>0.47 and 𝓑>0.39δs>0.02δs≥μ𝓡.

*δ>π/2.* Put h=π−δ; so 1−ω<h<π/2. Then π/2−ψ₂=h−(1−ω)∈(0,h], tan ψ₂≥cot h, and by (3.12), with q'(ψ₁)/cos ψ₁=1, r≥2μ(cos 1+sin 1 tan ψ₂)≥2μ(cos 1+sin 1 cot h). Since s<2π, r<2h; so h tan h>μsin 1>0.0084 and h>0.09. As ψ̄=1−ω−h/2∈(−h/2,h/2),
 𝓑≥(4δ/3)cos(h/2)(2sin h+r)≥(8(π−h)/3)cos(h/2)·(sin h+μsin 1 cot h).
On the other side 𝓡≤4ℓ₂+2 sin 1·max(ℓ₂−ℓ₁,0)/sin(h/2), ℓ₂≤2π−ℓ₁≤4π/3+2h/3, ℓ₂−ℓ₁≤2π−2ℓ₁≤2π/3+4h/3. Hence
 for 0.09<h≤0.3: 𝓑≥7.49·2√(μsin 1 cos h)>1.34, μ𝓡≤0.176+0.01683·2.495/sin(0.045)<1.11;
 for 0.3≤h<π/2: (8(π−h)/3)cos(h/2)sin h is log-concave, so 𝓑≥min(2.21,2.96)=2.21, and μ𝓡≤0.21+0.01683·4.19/sin(0.15)<0.69.

**3. The case b>0.** Δ₋(π/2)=Δ₊(−π/2)−ν₂+μq(π/2)>0, so there is no mass at ψ=π/2, and Y consists of t≥0 at −π/2 and ℓ at ψ. If t=0, then by Lemma III.9 and J(p)>1/2 we have J(p)≤j(φ) with a(φ)=m≤2.1, but then j(φ)<1/2 by Lemma III.1(iv). If t>0, then ψ>0, 𝒬(Y)=ℓq(ψ)=a sin 1+(b+t)(1−cos 1), and F(p)<−2.1μ by Proposition III.12(C). Both are contradictions.

**4. The case b=0.** Then φ₁=φ₂. By (3.4) and Lemma III.5(b) J(p) is at most the value for the same X and one vertical edge (at the right). By Proposition III.12(Z) it is <1/2, a contradiction. ∎

## III.9 The three-parameter family

Let 0<φ₂<π/2, −φ₂<φ₁≤φ₂, B≥0, I=φ₁+φ₂, X=(1+B/cos²θ)dθ on [−φ₁,φ₂], ℓ₊=|X|<2π; write s_i=sin φ_i, c_i=cos φ_i, w_i=B/c_i, η=B(G(φ₁)+G(φ₂)). As tan φ₁+tan φ₂=sin I/(c₁c₂), we have B=(ℓ₊−I)c₁c₂/sin I; we use the parameters (φ₁,φ₂,ℓ₊). Then
 (3.13) a=s₁+s₂+η, b=c₁−c₂+w₂−w₁≥0,
 u:=¼𝒢(X)−∫k dX=−(s₁+s₂)−½(w₁²s₁+w₂²s₂+Bη)+φ₁c₁+φ₂c₂−w₁φ₁−w₂φ₂−½(c₁+c₂−w₁−w₂)ℓ₊.
(Proof: ¼𝒢(X)=½∫(κ−κ(−φ₁))(κ(φ₂)−κ)cos θ dθ, ∫k dX=∫kκ'dθ, κ=θ+B tan θ. Primitives: ∫κcos θ=k−Bcos θ; ∫κ²cos θ=P+2B(sin θ−θcos θ)+B²(G−sin θ), P=θ²sin θ+2θcos θ−2sin θ; ∫kκ'=kκ−P−B(sin θ−θcos θ). Simplification: code_A/check_formulas_partIII.py, symbolic. For φ₁=φ₂=φ: u+2s+2BG=2B(G−s)+B²(s/c²−G).)
Let m=√(a²+b²), ℓ₋=2π−ℓ₊, and suppose ℓ₋≥m. Complete X by a vertical edge t=(ℓ₋²−m²)/(2(ℓ₋+b))≥0 at the right and one more edge of angle ψ, tan(π/4−ψ/2)=a/(ℓ₋+b)=:r₀, as in Lemma III.5(a). J=u+v with v from (3.5); res=½a−r₀(ψ+π/2−cos ψ)−B.

**Proposition III.12.** If t≥0, then
 (Z) φ₁=φ₂ and a≤2.1 imply J<1/2;
 (B) 0≤res≤λ implies J<λmax(2.1,m);
 (C) m≤2.1 implies J−0.01·(a sin 1+(b+t)(1−cos 1)−2.1)<λmax(2.044,m).

*Proof.* **Narrow arcs, I≤0.2:** here J<1/2, and this implies (B) and (C) because 2.1λ>1/2 and 2.044λ−0.021>1/2. Let V=m(cos τ,−sin τ); then −φ₁≤τ≤φ₂, 0≤τ<π/2, m≥ℓ₊cos(I/2), ∫sin(θ−τ)dX=0. The numbers sin θ, θ∈[−φ₁,φ₂], are in an interval of length ≤I, so 𝒢(X)≤½Iℓ₊². From k''≥−π/2, |k'|≤0.5612 and |x−sin x|≤|x|³/6 we get ∫k dX≥ℓ₊(k(τ)−¼πI²−0.0936I³). So
 u≤ℓ₊²I/8−ℓ₊(k(τ)−¼πI²−0.0936I³); the right side increases with I.
With I=0.2, a=ℓ₊ϱcos τ, b=ℓ₊ϱsin τ, 0.995≤ϱ≤1, the inequality u+v<1/2 is verified for all (τ,ℓ₊,ϱ) with ℓ₋≥m by interval arithmetic (mode N).
**I≥0.2:** interval arithmetic, program code_A/cert5_family.py (ball arithmetic of python-flint with 64 bits; the partial derivatives are computed by automatic differentiation; on every box the natural interval extension and the mean value form are used). The parameter domain is covered by boxes, which are bisected until on each box one of the following is certain: ℓ₋<m; or the hypothesis of the statement is violated (a>2.1; res<0 or res>λ; m>2.1); or the inequality holds. The program uses 0.2549583<λ<0.2549584 on the safe side. The boxes are in the variables (I,φ₂,ℓ₊) for 0.2≤I≤2.9, and in the variables (y₁,y=sin y₂/sin y₁,ℓ₊), y_i=π/2−φ_i, 0≤y≤1, for 2.9≤I<π. To reach φ₂=π/2 we write η=w₁γ(φ₁)+w₂γ(φ₂) with γ(φ)=cos φ G(φ), γ(π/2)=0; γ decreases on [1,π/2], because γ'=1−sin φ G(φ)<0 there. Moreover w₁=(ℓ₊−I)c₂/sin I, w₂=(ℓ₊−I)c₁/sin I, and in the corner w₂=(ℓ₊−I)/(s₂+ys₁), w₁=yw₂; so a, b, u, v are continuous up to φ₂=π/2. Near φ₂=π/2 γ(φ₂) is treated as an additional independent variable. Results (output: code_A/out_family.txt; no box is left):

| statement | region | number of boxes | time |
|---|---|---|---|
| N | I≤0.2 | 926 | 1 s |
| Z | 0.1≤φ₁=φ₂≤π/2 | 7 236 | 1 s |
| B | 0.2≤I≤2.9 | 322 752 | 14 s |
| B | 2.9≤I≤π | 171 872 | 3 s |
| C | 0.2≤I≤2.9 | 602 988 | 26 s |
| C | 2.9≤I≤π | 649 126 | 6 s |

(8 processes, first run; a second run from the stored files gave the same numbers of boxes in 167 s altogether. Numerically the smallest margins are 0.0041 in (B), at φ₁=0.7208, φ₂=1.1930, m=2.1, and 0.0013 in (C), at φ₁≈0.71, φ₂≈1.18, m=2.044; 0.0048 in (Z).) ∎

## III.10 End of the proof of Theorem III

Lemma III.1 gives the statements on φ₅ and λ. Let L(K)=2π. If D(K)≤2.044, then J(K)<λD(K) by Proposition III.2; if 2.044≤D(K)≤2.1, then J(K)<λD(K) by Proposition III.11; if D(K)≥2.1, then J(K)≤λD(K) by Proposition III.10, with equality only for K=K₅ (up to translation). For K₅ equality holds: J(K₅)=j(φ₅)=λa(φ₅)=λD(K₅) by Lemma III.1. This is (3.1). As |c(∂K)−s(K)|=J(K)/(2π) if e has the direction of c(∂K)−s(K), (5) follows with C₅=λ/(2π), and equality holds exactly for the bodies similar to K₅.
(7): D(K)≤2R(K), so |s(K)−c(∂K)|≤C₅D(K)≤2C₅R(K). Equality implies equality in (5), so K is similar to K₅; and for K₅ we have D=2R by Lemma III.1(v). ∎

## III.11 Ledger (Parts I, II, III)

| entry | sharp constant | bodies of equality | where | uses |
|---|---|---|---|---|
| (2) c(∂K),o / D | k₄/2=0.19450233847… | K_{k₄} | Theorem I(c) | Jung's inequality; Linhart's inequality for d=2 |
| (3) c(∂K),o / w̄ | 0.23788257399… | K_{k₃} | Theorem I(d) | the same |
| (4) c(∂K),o / R | k₄=0.38900467694… | K_{k₄} | Theorem I(b) | Linhart's inequality for d=2 |
| (6) s,c(∂K) / w̄ | 0.05790233889… | K₆ | Theorem II | nothing |
| (5) s,c(∂K) / D | 0.04057788123… | K₅ | Theorem III | interval computation |
| (7) s,c(∂K) / R | 0.08115576246… | K₅ | Theorem III | interval computation |

Status of every numbered statement of Parts I–III: proved. (Case (1), g and o relative to w̄, is treated in another text.)

Computer-assisted steps, all in Part III (python-flint, ball arithmetic; every program ends without undecided boxes; total time one to three minutes):
1. Lemma III.1(iii),(iv): one variable (cert5_constants.py, out_constants.txt).
2. Proposition III.8(ii): one variable; Proposition III.8(i): two variables, about 10⁴ boxes (cert5_lemmaU.py, thresholds.py, out_lemmaU.txt).
3. Proposition III.12: three variables, about 1.75·10⁶ boxes (cert5_family.py, out_family.txt).
All programs use the module ballad.py. The remaining decimal numbers in III.3 and III.8 are elementary. To repeat everything: python3 cert5_constants.py; python3 cert5_lemmaU.py; python3 cert5_family.py (python-flint 0.9.0).
Not part of the proof: check_formulas_partIII.py (symbolic and 30-digit checks of (3.6), (3.13), Lemma III.1(ii), 𝓡); check_family_direct.py (J=u+v against a direct computation of c(∂K) and s(K)); check_stepA.py ((3.2) and the bounds of III.3 for 400 random bodies); test_enclosures.py (random containment test of the interval code); polygon_test_partIII.py (local maximization of |s−c(∂K)|/D over polygons with n fixed normals, 48 random starts each: 0.038226, 0.039511, 0.039997 for n=16, 24, 32; this is C₅−0.60/n² up to 3 per cent, consistent with C₅=0.040578); pairs_test_partIII.py (local maximization over all pairs carried by 41+41 normals: the largest values are −0.0012 for F in III.7, at the discretized K₅, then −0.0049 with |V|=2.1, |b|=0.59; −0.0036 for F+2.1μ in III.8; and 0.474 for J on the class of Proposition III.8, with 31+31 normals).

## III.12 Where to attack first

1. III.4: is everything that is varied later a pair? In particular the first-order conditions are used at bodies with |V|=2.1 or |V|=2.044, where Φ is not differentiable. The text avoids the difficulty: in III.7.4, III.7.5 and III.8.2 V is not changed at all, and the change of the perimeter is compensated on the upper arc.
2. Proposition III.8(i): Claim 1 (first and last lower edge are different; the cases ±π/2∈supp S), and (2.6) for β=0, where the constraint S≤dθ is active.
3. III.8.2: the inequality 𝓑>μ𝓡 if ψ* is between two neighbouring lower edges (this is the only place where 𝒬 is not linear in the edge vectors).
4. III.7.8: the relation (3.11) is the only information that excludes the neighbourhood of K₅ in Proposition III.12(B) for small t>0; there res≈0.40>λ.
5. III.3: integration by parts with the measure w+w''; the bound |M^o|≤½(π−D+ξ).
6. Proposition III.12: the formulas (3.5), (3.13), the covering of the parameter domain, the limits I→0, φ₂→π/2, and the claim that γ decreases on [1,π/2].

## III.13 Bearing on the question; literature

Problem N121 comes from the end of the introduction of F. Nazarov, D. Ryabogin, V. Yaskin, *On the maximal distance between the centers of mass of a planar convex body and its boundary* (Discrete Comput. Geom. 73 (2025), arXiv:2305.15646): "One can also consider other pairs of distinguished points and other notions of 'linear size' of a convex body. […] However, as far as we know, many natural questions in this area still remain open even in dimension 2." For the five centres g, c(∂K), s, i, o and the sizes diameter, mean width and circumradius, seven planar entries were open at the beginning of this work. Theorems I, II and III settle six of them: c(∂K),o and s,c(∂K), each relative to D, w̄ and R. The seventh, g,o relative to w̄, is the subject of another text. In all six cases the maximum is attained, and the extremal bodies are given explicitly; their boundaries contain arcs of catenaries (Part I) or outer parallel curves of catenaries (Parts II, III).
Two searches on 29 December 2026 (Steiner point or curvature centroid, perimeter centroid, circumcentre, sharp inequality, diameter, circumradius, mean width) gave no statement on these six entries; related results are those of Eggleston (1969) and Scott (1989) on g and o in the plane, and of Myroshnychenko, Ryabogin, Tatarko and Yaskin (arXiv:2611.11635) on g and c(∂K) in all dimensions. This is not a systematic search; the claim "new" should be checked again before it is used.

## III.14 Proposed text (LaTeX)

```latex
\begin{theorem}
Let $G(\varphi)=\ln\frac{1+\sin\varphi}{\cos\varphi}$ and, for $0<\varphi<\pi/2$,
\[
B=\frac{(\pi-\varphi-\sin\varphi)\cos\varphi}{\cos\varphi\,G(\varphi)+\sin\varphi},\quad
a(\varphi)=2\sin\varphi+2B\,G(\varphi),\quad
j(\varphi)=2B\,(G(\varphi)-\sin\varphi)+B^{2}\Bigl(\frac{\sin\varphi}{\cos^{2}\varphi}-G(\varphi)\Bigr).
\]
The function $j/a$ has exactly one maximum point $\varphi_{5}=1.02531\ldots$ in $(0,\pi/2)$. For every convex
body $K$ in the plane, with Steiner point $s$, boundary centroid $c(\partial K)$, diameter $D$ and circumradius $R$,
\[
|s-c(\partial K)|\le C\,D\le 2C\,R,\qquad
C=\max_{0<\varphi<\pi/2}\frac{j(\varphi)}{2\pi\,a(\varphi)}=0.0405778812\ldots .
\]
In both inequalities $|s-c(\partial K)|\le CD$ and $|s-c(\partial K)|\le 2CR$ equality holds exactly for the bodies
similar to $K_{5}$. The body $K_{5}$ is bounded by a segment of length $a(\varphi_{5})$ and by the arc on which the
radius of curvature at the point with outer normal $(\sin\theta,\cos\theta)$ is $1+B/\cos^{2}\theta$,
$|\theta|\le\varphi_{5}$, $B=B(\varphi_{5})=0.43173\ldots$; it is the outer parallel arc of a catenary.
\end{theorem}
```
The proof uses interval arithmetic in one, two and three variables (ledger, III.11).
