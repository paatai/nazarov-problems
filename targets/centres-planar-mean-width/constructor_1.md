Curated by Paata Ivanisvili

# N121, case (1): centroid, circumcentre and mean width in the plane (independent proof)

Written without knowledge of the other reader's text. Notation: K planar convex body, g(K) centroid, o(K), R(K) circumcentre and circumradius, L(K) perimeter, A(K)=|K| area, w(K)=L(K)/π mean width. B = closed unit disc, S¹ its boundary, h_K support function.

## 1. Result

**The body K_{k,μ}** (k, μ>0). In the upper half plane, symmetric about the y-axis, the right half of the boundary consists of
1. the segment from (0,0) to (1,0) (so [−1,1]×{0} is an edge);
2. the segment from (1,0) with outer normal angle φ (direction (−sin φ, cos φ)), of length 3k/(2cos φ), i.e. up to the height 3k/2;
3. an arc of an elastica: outer normal angle ψ increases from φ to θ, curvature (y−k)/μ, tangent to the segment; first integral (y−k)²/2 − μ sin ψ = k²/8 − μ sin φ;
4. the arc of S¹ from (cos θ, sin θ) to (0,1), tangent to the elastica at (cos θ, sin θ).
For (k,μ) near (k0,μ0) the angles φ<θ are determined by the condition that the pieces fit together (Lemma 8.1).

**Theorem III.** For every planar convex body K
 |g(K) − o(K)| ≤ C·w(K),  C = π k0/L0 = 0.263490200131073377794373885182 (± 2·10⁻³¹),
with equality exactly for the bodies similar to K_0 = K_{k0,μ0}. Here (k0,θ0) is the unique solution, in the rectangle 0.4252≤k≤0.4283, 0.92≤θ≤0.96, of the two equations
 (G1) 1 − (3k/2)tan φ − cos θ = ∫_φ^θ μ sin ψ dψ/Y,  (G2) μ·L = k·A,
where Y=√(k²/4+2μ(sin ψ−sin φ)), W=[(sin θ−k)²−k²/4]/2, μ=(W+cos θ−(3/8)k²−k(π/2−θ))/(1+sin θ+π/2−θ), sin φ=sin θ−W/μ,
 L = 2+3k/cos φ+2∫_φ^θ μ dψ/Y+2(π/2−θ),  A = (π/2−θ)+sin θ cos θ−2(k+μ)cos θ+2k−(3/4)k² tan φ+2μ cos φ.
(The two integrals are incomplete elliptic integrals of the first and second kind.)
Values: k0=|g|=0.42665687144033912…, μ0=0.12385920269795326…, θ0=0.94157503646224268…, φ0=0.41550654113590428…, L0=5.08702825476545342…, A0=1.47677280248682288…, k0/L0=0.08387153561426619….
(For comparison: the half disc gives 0.2593….)

**Status of the steps.** By hand: §2 (tools), §3 (chord below the centre), §4 up to one explicit inequality in 4 parameters, §5 (large tilt), §6 (certificate lemma), §8 (structure of the maximiser), §9 up to one explicit system. With ball arithmetic (rigorous, programs in code/, all together 35 s): the inequality in §4 (3455 boxes), the certificates in §7 (547+246+367), Lemma L in §8 (8751 boxes), uniqueness and digits in §9 (179 boxes). Nothing is only numerical.

**Constant used everywhere:** c⁻ := 0.0838715. By §9 the body K_0 satisfies |g|/L = 0.08387153… > c⁻. Note 4c⁻ > 1/3.

## 2. Tools

**2.1 (Radon's inequality).** Let K be a convex body, p∈K, u a unit vector. Then 3 g(K)·u ≤ 2h_K(u) + p·u.
Proof. Polar coordinates at p: K={p+rω: 0≤r≤ρ(ω)}. ∫_K (x−p)·u dx = ∫ (2/3)ρ(ω)(ω·u)·½ρ(ω)² dω ≤ (2/3)(h_K(u)−p·u)|K|, because p+ρ(ω)ω∈K. ∎

**2.2 (normalisation, class 𝒦).** The quotient |g−o|/L is invariant under similarities, so let o=0, R=1. Put Z=K∩S¹ (contact set). A convex K⊂B has o(K)=0, R(K)=1 iff 0∈conv Z. Let 𝒦 be the class of these K (K⊂B, 0∈conv(K∩S¹)). For K∈𝒦: L(K)≥4. Proof: 0=Σλ_j p_j, p_j∈Z, λ_j≥0, Σλ_j=1. Fix u and put a=h_K(u), b=h_K(−u), t_j=p_j·u∈[−b,a]. By convexity |t|≤2ab/(a+b)+t(a−b)/(a+b) on [−b,a], and Σλ_j t_j=0, so Σλ_j|t_j|≤2ab/(a+b)≤(a+b)/2. Integrate a+b≥2Σλ_j|p_j·u| over u in a half circle: L≥2Σλ_j·2=4. ∎

**2.3 (a maximiser exists).** λ* := sup{|g(K)|/L(K): K∈𝒦, |K|>0}. Take K_n∈𝒦 with quotients →λ*, K_n→K (Blaschke). Then K∈𝒦. If |K|>0, K is a maximiser. If |K|=0, K is a segment of 𝒦, i.e. a diameter [−P,P]; the projection of K_n to ℝP is an interval converging to [−1,1], and the centroid of a planar convex body has distance ≥ one third of the width from every supporting line, so |g(K_n)|≤1/3+o(1), L(K_n)→4, λ*≤1/12<c⁻. But λ*≥|g(K_0)|/L(K_0)>c⁻ (§9: K_0∈𝒦, its centroid is (0,k0)). So the maximum is attained.

**From now on K is a maximiser**, λ=λ*, and coordinates are such that g(K)=(0,k), k=|g(K)|>0; e=(0,1). Put A=|K|, L=L(K), μ:=λA=kA/L (as k=λL). By 2.2: k≥4λ>4c⁻>1/3.

**2.4 (comparison).** For K'∈𝒦 (area 0 allowed) let F(K')=∫_{K'}y dA − λL(K')|K'|. Since g(K')·e≤|g(K')|≤λL(K'), we have F(K')≤0, and F(K)=0. Put
 Φ(K')=∫_{K'}(y−k)dA − μL(K').
A direct computation gives the identity
 Φ(K')−Φ(K) = F(K') + λ(L(K')−L)(|K'|−A) ≤ λ(L(K')−L)(|K'|−A).  (2.4)
So along a family K_t∈𝒦 with L(K_t)−L→0 and |K_t|−A=O(t) (or O(t) for both) we get Φ(K_t)−Φ(K)≤o(t): *K is a critical point of Φ from above*.

**2.5 (cutting off).** If S⊂K is relatively open and convex with |S|>0 and K'=K∖S∈𝒦 is convex, then g_y(S)≥λL(K')≥4λ>1/3.
Proof. 0≤F(K)−F(K')=∫_S y dA−λ(L|K|−L(K')|K'|) and L|K|−L(K')|K'|≥L(K')(|K|−|K'|)=L(K')|S|, since L(K')≤L. Divide by |S|, use 2.2. ∎

## 3. The lowest chord; K lies above it

**3.1.** Let q=(0,−q0), q0≥0, be the lowest point of conv Z on the y-axis (0∈conv Z). If q0=1, then (0,−1)∈K and 2.1 with p=(0,−1), u=e gives 3k≤2−1, k≤1/3, against 2.3. So q0<1, q∉S¹, and q lies in the relative interior of a segment [P2,P1] with P1,P2∈Z which is a face of conv Z (a supporting line of conv Z at q; the extreme points of its face are in Z; the face is not contained in the y-axis, because q is the lowest point of conv Z there). Write
 P1=(cos τ1,−sin τ1), P2=(−cos τ2,−sin τ2), τ1,τ2∈(−π/2,π/2), σ_i=sin τ_i, τ=(τ1+τ2)/2, δ=(τ2−τ1)/2, n=(−sin δ,cos δ).
The line P1P2 is {x·n=−sin τ}, |P1P2|=2cos τ, and it meets the y-axis at height −sin τ/cos δ=−q0. Hence τ≥0 and sin τ<cos δ. By a reflection we may assume δ≥0, i.e. |τ1|≤τ2.
conv Z lies in {x·n≥−sin τ}: it lies on one side of the line, and if it had points strictly on the lower side, then it would contain points of the y-axis below q.

**3.2 Lemma.** K⊂{x·n≥−sin τ}.
Proof. Let S=K∩{x·n<−sin τ} and suppose S≠∅; then |S|>0 (S contains the interior of a triangle with side [P2,P1]). K∖S is convex and contains Z, so it is in 𝒦, and 2.5 gives g_y(S)>1/3. The closure of S contains P2 and lies in the part of B below the line P1P2. This part is bounded by the chord and the arc from P2 over the lowest point (0,−1) to P1; since the height is monotone on both parts of the arc and τ2≥|τ1|, its largest height is −σ1. By 2.1 with p=P2, u=e: 3g_y(S)≤2(−σ1)−σ2≤−2σ1−|σ1|≤|σ1|≤1. Contradiction. ∎

**3.3 (bounds which use the chord).**
(a) 3k≤2h−σ2 with h=h_K(e)≤1 (2.1 with p=P2). Hence 3k≤2−σ2. Moreover h>k and h>|σ1|: h≥(3k+σ2)/2≥(3k+|σ1|)/2, and 3k>1≥|σ1|.
(b) L≥2(1+cos τ+sin τ). Proof: the arc of S¹ above the chord has length π+2τ and 0∈conv Z, so neighbouring points of Z have angular distance ≤π. If τ>0, let P3 be the last point of Z at angle ≤π from P1 (counted along the arc) and P4 a point of Z at angle >π from P1 with P3P4 at angular distance ≤π (P4=P2 is possible); the consecutive gaps a1,a2,a3 of P1,P3,P4,P2 satisfy 0≤a_i≤π, Σa_i=π+2τ, and L≥2cos τ+Σ2sin(a_i/2). This is a concave function on a polytope whose vertices are the permutations of (π,2τ,0), so L≥2cos τ+2+2sin τ. For τ=0 the claim is L≥4. ∎
(c) Consequently k=λL≥2c⁻(1+cos τ+sin τ).

## 4. The lowest chord is a diameter: τ=0

Suppose τ>0.

**4.1. 0 is an interior point of conv Z.** Otherwise 0 lies on a face of conv Z, which is a diameter [−P,P], P∈Z. conv Z contains q, which is strictly below the line ℝP (P is not vertical, as (0,−1)∉K); so conv Z lies below ℝP. Let S=K∩{open half plane below ℝP}; |S|>0. K∖S is convex and contains ±P, so it is in 𝒦, and 2.5 gives g_y(S)>1/3. By 2.1 for the closure of S with u=±P, p=∓P we get |g(S)·P|≤1/3. As g(S)=αP+βν, |α|≤1/3, β≥0, ν the lower normal (ν_y≤0), g_y(S)≤|α|≤1/3. Contradiction. ∎

**4.2 (variation).** For small ε>0 let P1^ε=(cos(τ1−ε),−sin(τ1−ε)), P2^ε=(−cos(τ2−ε),−sin(τ2−ε)) (both points move upwards by the angle ε), H^ε={x·n≥−sin(τ−ε)} (its boundary line contains P1^ε,P2^ε and is parallel to P1P2) and K^ε=conv((K∩H^ε)∪{P1^ε,P2^ε})⊂B. All points of Z∖H^ε are within distance ε of P1^ε or P2^ε, so 0∈int conv Z implies K^ε∈𝒦 for small ε. L(K^ε)−L and |K^ε|−A are O(ε), so by (2.4) Φ(K^ε)−Φ(K)≤O(ε²). We estimate the left side from below.

(i) *Removed part* K∖H^ε: a strip along the chord of length 2cos τ, of width ε cos τ+O(ε²); mean height of the chord −(σ1+σ2)/2. Contribution to ∫(y−k)dA: +ε cos²τ(2k+σ1+σ2)+o(ε).

(ii) *Added part.* Let x_1(y) be the right boundary function of K (largest abscissa at height y) and x_2(y) the left one (minus the smallest abscissa), x_i^ε the same for K^ε, y_i=−σ_i, y_i^ε the height of P_i^ε, h=h_K(e). By 3.3(a) h>k and h>y_i^ε. Up to a set of area O(ε²) near P1, P2, the set K^ε∖K consists of the points between the graphs of x_i and x_i^ε over [y_i^ε,h]. (K contains the triangle P1,P2,(0,k), so near P_i everything has size O(ε).) On [y_i^ε,h] x_i^ε is the least concave majorant of x_i with the value cos(τ_i−ε) at y_i^ε (K^ε⊂B!). So d_i=x_i^ε−x_i is convex, ≥0, nonincreasing, d_i(h)=0. If y_i^ε≥k, its contribution ∫(y−k)d_i dy is ≥0. If a=k−y_i^ε>0: d_i is a mixture of functions D(1−(y−y_i^ε)/ℓ)_+, and ∫_0^ℓ(t−a)(1−t/ℓ)dt=ℓ²/6−aℓ/2≥−(3/8)a², so the contribution is ≥−(3/8)a²d_i(y_i^ε). Finally [P_i,(0,k)]⊂K gives
 d_i(y_i^ε)≤cos(τ_i−ε)−cos τ_i·(k−y_i^ε)/(k+σ_i)=ε(1+kσ_i)/(k+σ_i)+O(ε²).
Together: contribution ≥ −(3/8)ε Σ_i (k+σ_i)_+(1+kσ_i)−O(ε²).

(iii) *Length.* L=∫h_K(u_ϑ)dϑ, u_ϑ=(cos ϑ,sin ϑ). Let N1=[ϑ_−,ϑ_+] be the normal cone of K at P1: ϑ_−=−π/2+δ (normal −n of the chord) and ϑ_+ the outer normal of the upper tangent of K at P1; −τ1≤ϑ_+ (K⊂B). For ϑ∈N1, h_K=P1·u_ϑ. For ϑ∈[ϑ_−,−τ1+ε] the point P1^ε is a support point of B∩H^ε⊃K^ε, so h_{K^ε}−h_K=(P1^ε−P1)·u_ϑ=ε sin(ϑ+τ1)+O(ε²). For ϑ∈[−τ1+ε,ϑ_+]: h_{K∩H^ε}≤h_K, P2^ε·u_ϑ<h_K (ε small, since (P1−P2)·u_ϑ=2cos τ sin(ϑ−ϑ_−) is bounded below), so h_{K^ε}−h_K≤(ε sin(ϑ+τ1)+O(ε²))_+, where sin(ϑ+τ1)≥0. The same holds at P2. For ϑ outside both cones h_{K^ε}−h_K≤max_i(P_i^ε·u_ϑ−h_K)_+≤ε, and this is 0 for small ε if ϑ is fixed; by dominated convergence the contribution is o(ε). Since ϑ_−+τ1=τ−π/2,
 L(K^ε)−L ≤ ε Σ_i ∫_{N_i} sin + o(ε) = ε(2sin τ − Σ_i cos α_i) + o(ε), α_i=ϑ_+^{(i)}+τ_i = angle between the circle tangent t_i at P_i (upwards) and the upper tangent ray of K at P_i.
The ray from P_i to (0,k)∈K lies in the tangent cone of K, so α_i ≤ angle(t_i,(0,k)−P_i)<π/2, and
 cos α_i ≥ k cos τ_i/√(1+2kσ_i+k²).

**4.3 (first inequality).** Divide by ε and let ε→0: Θ(μ)≤0 with
 Θ(μ)=cos²τ(2k+σ1+σ2) − (3/8)Σ_i(k+σ_i)_+(1+kσ_i) + μ[Σ_i k cos τ_i/√(1+2kσ_i+k²) − 2 sin τ].
Here 0<μ≤k²/(4πc⁻): μ=λA≤λL²/(4π)=k²/(4πλ) (isoperimetric inequality).

**4.4 (second inequality).** By Lemma 3.2, K=T'∪K_1∪K_2, T'=conv(P1,P2,(0,k)), K_1 (K_2) = part of K∩{x≥0} (x≤0) above the line through P_1 (P_2) and (0,k). |T'|=cos τ(k cos δ+sin τ), its centroid has height (k−σ1−σ2)/3. K_i is convex, contains P_i; by 2.1 with p=P_i: 3g_y(K_i)≤2−σ_i. Its area is ≤a_i:=½(π/2+τ_i−k cos τ_i) (sector minus triangle). Since 2−σ_i−3k≥0 (3.3(a)) and ∫_K(y−k)dA=0,
 Ξ := Σ_i a_i(2−σ_i−3k) − |T'|(2k+2 sin τ cos δ) ≥ 0.

**4.5 (contradiction; ball arithmetic).** code/prog_B.py: no point (τ,δ,k), 0≤τ≤π/2, 0≤δ≤π/2−τ, satisfies all of k≥2c⁻(1+cos τ+sin τ), 3k≤2−σ2, Ξ≥0, and Θ(μ)≤0 for some μ∈[0,k²/(4πc⁻)] (Θ is affine in μ: both end values are checked to be >0). Branch and prune, 3455 boxes, 0.1 s. Hence τ=0: *P2=−P1, the segment [P1,P2] is a diameter and K lies above it.* ∎

## 5. The tilt δ; large tilt is impossible

From now on P=(c,s), c=cos δ>0, s=sin δ≥0, ±P∈K, K⊂B∩{−s x+c y≥0}. h:=h_K(e)=highest level of K.

**5.1.** (a) 3k≤2h−s. (b) L≥2+2√(h²+c²). (c) If s²≥1/2, β:=π/2−δ, h=cos ν, then 0≤ν≤β and L≥2+2√(1+sin(β−ν)).
Proof. (a) is 2.1 with p=−P. Let Q∈K have height h and put 2a=|Q−P|+|Q+P|; L≥2+2a. Q lies on the ellipse with foci ±P and half axes a, √(a²−1); its largest height is √(a²s²+(a²−1)c²)=√(a²−c²). So a²≥h²+c²: (b). On the line y=h the convex function x↦|(x,h)−P|+|(x,h)+P| is minimal at the contact point with the ellipse a²=h²+c², whose abscissa is x0=sc/h. We have x0²+h²≥1 ⟺ (h²−s²)(h²−c²)≥0, which holds if h≥s, s²≥c². So x0≥√(1−h²), and on B∩{y=h} the minimum is attained at the right end point Q0=(sin ν,cos ν). The angle between Q0 and P=(sin β,cos β) is β−ν≥0, so |Q0−P|+|Q0+P|=2sin((β−ν)/2)+2cos((β−ν)/2)=2√(1+sin(β−ν)). ∎
The right sides of (b), (c) increase with h; so h may be replaced by any lower bound of h.

**5.2 Proposition.** β>β0:=0.4059, i.e. δ<1.1649.
Proof. Suppose β≤β0; then s²>1/2. By 5.1 with t=β−ν∈[0,β]: c⁻<λ=k/L≤(2cos ν−cos β)/(6(1+√(1+sin t))). We show the contrary, i.e. S:=6c⁻(1+√(1+sin t))−(2cos ν−cos β)>0; 6c⁻=0.503229. Use √(1+x)≥1+x/2−x²/8, t−t³/6≤sin t≤t, cos β≥1−β²/2, cos ν≤1−ν²/2+ν⁴/24, β=ν+t:
 S ≥ 0.006458+0.251614t−0.562904t²−0.041936t³+ν²/2−νt−ν⁴/12.
*t≤0.23:* ν²/2−νt≥−t²/2 and ν⁴/12≤0.00227, so S≥0.0041+t(0.251614−1.062904·0.23−0.041936·0.23²)≥0.0041.
*0.23≤t≤β0:* ν≤β0−t<t, so νt−ν²/2≤(β0−t)t−(β0−t)²/2=2β0t−(3/2)t²−β0²/2; ν⁴/12≤0.00008; t³≤β0t². Hence S≥0.088755−0.560187t+0.920073t², and the discriminant 0.31382−0.32664 is negative. So S>0. ∎
(Independent check with ball arithmetic, even for β≤0.4258: code/prog_C.py, 277 boxes.)

## 6. Certificates (upper bounds for Φ_{k,μ})

In this section δ∈[0,π/2), k,μ>0 are arbitrary parameters, k+μ<1. Let 𝒦_δ be the class of convex bodies K'⊂B∩{−s x+c y≥0} with ±P∈K' (they belong to 𝒦), Φ=Φ_{k,μ}, h'=h_{K'}(e)>s.

**6.1 (representation).** Let x_R on [s,h'] and x_L on [−s,h'] be the boundary functions: the section of K' at height y is [−x_L(y),x_R(y)] for y≥s and [−x_L(y),yc/s] for |y|≤s. They are concave and continuous, x_i≤√(1−y²), x_R(s)=x_L(−s)=c, and w:=x_R(h')+x_L(h')≥0 is the length of the top edge. With y_R=s, y_L=−s and E_i:=∫_{y_i}^{h'}[μ√(1+x_i'²)−(y−k)x_i]dy,
 Φ(K')=(2/3)s²c−2μ−E_R−E_L−μw. (∫_{−s}^{s}(y−k)(c/s)y dy=(2/3)s²c; the diameter has length 2.)

**6.2 Lemma.** Let x be concave on [y0,h'], x(y0)=c, x≤√(1−y²), and q:[y0,h']→[−μ,μ] continuous, piecewise C¹. Then
 E(x) ≥ q(y0)c − q(h')x(h') + ∫_{y0}^{h'}[(q'−(y−k))x+√(μ²−q²)]dy, with equality iff x'=−q/√(μ²−q²) a.e.
Zones of the following three types can be evaluated:
 (S) y0<k, q constant on [y0,yT], yT=(3k−y0)/2: ∫_{y0}^{yT}(k−y)x dy ≥ (3/8)(k−y0)²c, equality iff x is affine on [y0,yT];
 (F) q'=y−k, i.e. q=(y−k)²/2−E: the first term of the integrand is 0;
 (C) q=μy on an interval in [k+μ,1]: ∫[(q'−(y−k))x+√(μ²−q²)]dy ≥ −∫(y−k−2μ)√(1−y²)dy, equality iff x=√(1−y²) there.
Proof. Cauchy–Schwarz: μ√(1+x'²)≥√(μ²−q²)−q x'; integrate −q x' by parts (x is absolutely continuous). (S): a=k−y0, t=y−y0, f(t)=x(y0+t)−c is concave, f(0)=0, so f(t)−t f(a)/a has the sign of a−t on [0,3a/2]; as ∫_0^{3a/2}(a−t)t dt=0, ∫(a−t)f≥0; and ∫_0^{3a/2}(a−t)dt=(3/8)a². (C): μ−(y−k)≤0 and x≤√(1−y²), √(μ²−q²)=μ√(1−y²). ∎

**6.3 (the certificate).** η(E):=k+μ+√((k+μ)²−k²+2E) is the larger root of (y−k)²/2−E=μy. For each side i choose q_i: zone (S) on [y_i,y_{T,i}] if y_i<k (otherwise y_{T,i}=y_i and no zone (S)); then
 – either (F) with a constant E_i up to η(E_i), then (C) up to η(E_t), then (F) with E_t up to h' (needs η(E_i)≤η(E_t));
 – or (F) with the constant E_t from y_{T,i} up to h';
 – or, if y_i≥k+μ, (C) from y_i to η(E_t), then (F) with E_t;
q_i continuous, |q_i|≤μ, and E_t the *same* constant for both sides. Then q_R(h')=q_L(h')=:q(h')≤μ, and the terms at the top give +q(h')w−μw≤0. So
 Φ(K') ≤ (2/3)s²c−2μ−LB_R−LB_L,
where LB_i is the sum of q_i(y_i)c, (3/8)(k−y_i)²c (if y_i<k), ∫√(μ²−q_i²) over the zones (S),(F) and −∫(y−k−2μ)√(1−y²)dy over (C).

**6.4 (all levels h'≥h_min).** Put J(y)=∫_y^1(t−k−2μ)√(1−t²)dt = r³/3−(k/2+μ)(ϑ−r y), y=cos ϑ, r=sin ϑ.
(T1) If h'≥h_s:=max(η(E_R),η(E_L),h_min) use q_i with (C) from η(E_i) up to h' (no last zone). Then LB_i(h')=LB_i(1)+J(h'). If J(h_s)≥0, then J(h')≥0 for all h'∈[h_s,1], so Φ(K')≤(2/3)s²c−2μ−LB_R(1)−LB_L(1). (J(cos ϑ)≥0 iff G(ϑ):=(ϑ−sin ϑ cos ϑ)/sin³ϑ≤1/(3(k/2+μ)), and G increases on (0,π/2): G'=N/sin⁴ϑ, N=2sin³ϑ−3ϑcos ϑ+3sin ϑcos²ϑ, N(0)=0, N'=3sin ϑ(ϑ−sin ϑcos ϑ)≥0.)
(T2) If h_a≤h'≤h_b and (h_b−k)²/2−E_t≤μ, use 6.3 with E_t and omit ∫_{h_a}^{h'}√(μ²−q²)≥0. This gives one bound for all h'∈[h_a,h_b].
A *certificate* for (k,μ,δ,h_min) consists of E_R,E_L and finitely many triples (h_a,E_t,h_b) whose intervals cover [h_min,h_s]; the maximum of the bounds is an upper bound V for Φ(K') for all K'∈𝒦_δ with h'≥h_min.

**6.5 (evaluation).** All terms are elementary except ∫√(μ²−q²) over zones (F). There f=√(μ²−q²) satisfies f''=−[μ²(y−k)²/(μ²−q²)+q]/f≤0 as soon as q+(y−k)²≥0, and this holds on the whole zone if it holds at its lower end point (≥k). So the trapezoidal sums are lower bounds. The code checks all side conditions (|q_i|≤μ, order of the zones, q+(y−k)²≥0 at y_T, covering, J(h_s)>0) and evaluates the bound in ball arithmetic: code/certlib.py, function verify. The parameters E_R,E_L,E_t,h_a,h_b come from a floating point search (function plan), which needs no proof. (In 6.6 the first h_a may be below y_{T,L} by a rounding error <2^{-40}; then the trapezoidal sum over [y_{T,L},h_a] has a negative step, is ≤0 and is still a lower bound, because h'≥y_{T,L} by 2.1.)
(Test, not part of the proof: for 49 random (k,μ,δ) the bound was compared with a conic program for the primal problem sup Φ over polygons; the bound was larger in all cases, in 48 of them by ≤1.1·10⁻⁴, the discretisation error.)

**6.6 (how certificates are used).** Let K have the tilt δ and let δ_j≥0 with |δ−δ_j|≤Δ. Choose coordinates in which ±P=±(cos δ_j,sin δ_j) and K lies above the diameter; e_j the new vertical unit vector. As g(K)=|g|e and the angle between e and e_j is |δ−δ_j|: |g|cos Δ≤g·e_j≤|g|. K∈𝒦_{δ_j}, and by 2.1 h_K(e_j)≥(3g·e_j+sin δ_j)/2.
Suppose |g|≥rL and L∈[ℓ_a,ℓ_b]. Let k'≤rℓ_a cos Δ, μ'>0, h_min≤(3k'+sin δ_j)/2, and V an upper bound from a certificate for (k',μ',δ_j,h_min). Since k'≤g·e_j,
 −μ'ℓ_b ≤ (g·e_j−k')A−μ'L = Φ_{k',μ'}(K) ≤ V.
So **V+μ'ℓ_b<0 excludes this case.**

## 7. Middle tilt; localisation (ball arithmetic)

**7.1 (range of L).** Let |g(K)|≥rL, tilt δ. By 5.1(a) h≥(3rL+s)/2. Start with ℓ=4 (2.2) and iterate ℓ→ right side of 5.1(b) (and of 5.1(c), if s²≥1/2) with h=(3rℓ+s)/2: every iterate is a lower bound of L. Upper bounds: L≤(2−s)/(3r) (5.1(a), h≤1) and L≤2π.

**7.2 Proposition.** (i) If δ∈[0.02,1.165], then |g(K)|<0.0838715·L(K). (ii) If δ∈[0,0.02], then |g(K)|<0.08388·L(K).
Proof. code/prog_D.py: for each point δ_j of a grid with half step Δ the range of L from 7.1 (computed for all δ∈[δ_j−Δ,δ_j+Δ]) is covered by intervals [ℓ_a,ℓ_b], and in each of them 6.6 is applied with k'=rℓ_a cos Δ rounded down, h_min=(3k'+sin δ_j)/2 rounded down and a suitable μ'. All cells are excluded:

| r | tilt | Δ | grid points | certificates | smallest ℓ_b−ℓ_a |
|---|---|---|---|---|---|
| 0.0838715 | [0.1,1.165] | 0.02 | 27 | 140 | 9.3·10⁻³ |
| 0.0838715 | [0.05,0.1] | 0.005 | 5 | 92 | 2.0·10⁻³ |
| 0.0838715 | [0.03,0.05] | 0.003 | 4 | 123 | 6.8·10⁻⁴ |
| 0.0838715 | [0.02,0.03] | 0.0015 | 4 | 192 | 2.5·10⁻⁴ |
| 0.08388 | [0,0.02] | 0.002 | 6 | 246 | 4.3·10⁻⁴ | ∎

**Consequence.** For the maximiser K: δ<0.02 (5.2 and (i), since λ>c⁻) and c⁻<λ*<λ⁺:=0.08388.

**7.3 Lemma (height).** Let K∈𝒦_δ and κ:=∫_K y dA/|K|≥s, κ>0. Then h_K(e)≥κ+√(κ²+s²/3)≥2κ.
Proof. Let W(y) be the length of the section at height y, h=h_K(e). On [s,h] W=x_R+x_L is nonincreasing: x_R(s)=c is the largest possible value of x_R there; x_L is concave on [−s,h] with x_L(−s)=c≥x_L(s) if s>0 (and x_L≤c=1=x_L(0) if s=0). On [−s,s] W is concave, W(−s)=0, so W(y)≥W(s)(y+s)/(2s). Let W_0=2 on [s,h], W_0=(y+s)/s on [−s,s]. Then W≥½W(κ)W_0 on [−s,κ], W≤½W(κ)W_0 on [κ,h], so
 0=∫(y−κ)W dy ≤ ½W(κ)∫(y−κ)W_0 dy = ½W(κ)[(h−κ)²−κ²−s²/3]. ∎

**7.4 Proposition.** L∈[5.07,5.105], A∈[1.4107,1.5841], and
 (k,μ)∈𝒬:=[0.4252,0.4283]×[0.118,0.133].
Proof. code/prog_E.py, tilts δ_j∈{0,0.004,…,0.02}, Δ=0.002. *L:* as in 7.2 with r=c⁻ the values L≤5.07 and L≥5.105 are excluded. *A:* by 7.3 h_min=2c⁻·5.07·cos Δ is admissible. With κ=g·e_j∈[κ_1,κ_2], κ_1=c⁻·5.07 cos Δ, κ_2=λ⁺·5.105, every certificate gives (κ−k')A≤V+μ'·5.105=:q. So A≤q/(κ_1−k') for k'<κ_1, and A≥−q/(k'−κ_1) for k'>κ_2. Best values over a small grid of (k',μ'): 1.41074≤A≤1.58405. Then k=λL∈[0.42522,0.42821], μ=λA∈[0.11832,0.13288]. Together 367 certificates. ∎

## 8. Structure of the maximiser: K=K_{k,μ}

By §7: 0≤δ<0.02, (k,μ)∈𝒬. By 7.3 (κ=k) h:=h_K(e)≥2k>0.85.

**8.1 Lemma L (ball arithmetic).** Let (k,μ)∈𝒬, |τ|≤0.02, σ=sin τ, Y_T=(k+σ)/2, y_T=k+Y_T. For φ∈[0.38,0.44] put E=Y_T²/2−μ sin φ, sin θ=η(E), Y(ψ)=√(Y_T²+2μ(sin ψ−sin φ)) and
 D(φ)=cos τ−(3/2)(k+σ)tan φ−cos θ−∫_φ^θ μ sin ψ dψ/Y.
Then D has exactly one zero φ=φ_T(τ) in (0.38,0.44), and φ_T'(τ)<0.
Proof. *Meaning of D:* let x(y) start with x(−σ)=cos τ, be affine with slope −tan φ up to y_T, and then x'=−tan ψ(y), μ sin ψ(y)=(y−k)²/2−E (so ψ(y_T)=φ, dy=μ cos ψ dψ/Y, Y=y−k). At height η(E) we have sin ψ=η(E), and D=x(η)−√(1−η²). *Derivatives:* both functions have the slope −tan θ at η, so the variation of η does not contribute to dD. With ∂_E(−tan ψ)=1/(μcos³ψ), I_3:=∫_φ^θ μ dψ/(Y cos²ψ), dE=Y_T dY_T−μcos φ dφ, dY_T=½cos τ dτ:
 ∂D/∂φ=−[(3/2)(k+σ)/cos²φ+cos φ·I_3]<0, ∂D/∂τ=R/cos φ, R:=(k+σ)cos τ cos φ·I_3/(4μ)−sin(τ+φ).
code/prog_L.py verifies on 𝒬×[−0.02,0.02]: D(0.38)>0, D(0.44)<0 (in particular η(E) is real and <1), and R<0 for all φ∈[0.38,0.44] (8751 boxes, 3 s). Hence the zero is unique and φ_T'=−∂_τD/∂_φD<0. ∎

**8.2 (the curves x_τ).** Let φ=φ_T(τ), E*_τ=E(φ), η*_τ=η(E*_τ). x_τ: affine on [−σ,y_T], the elastica of 8.1 on [y_T,η*_τ], √(1−y²) on [η*_τ,1]. x_τ is concave, since ψ is nondecreasing and continuous. *x_τ≤√(1−y²):* let q be the function of 6.3 with E_i=E*_τ (q=μ sin φ, then (y−k)²/2−E*_τ, then μy); then x_τ'=−q/√(μ²−q²), and on [−σ,η*_τ] the derivative of x_τ−√(1−y²) has the sign of m(y)=μy−q(y). m is concave (slope μ, then μ−(y−k)), m(η*)=0, m'(η*)<0; so m≤0 on some [−σ,y_*] and m>0 on (y_*,η*). Hence x_τ−√(1−y²) first decreases, then increases, and it is 0 at both ends. ∎
Let K_{k,μ,δ}∈𝒦_δ be the body with x_R=x_{−δ}, x_L=x_δ, h=1 (top point (0,1)). For δ=0 this is K_{k,μ}.

**8.3 (concave families).** For K',K''∈𝒦_δ with the same highest level put x_i^t=(1−t)x_i+t x_i''; this gives K_t∈𝒦_δ⊂𝒦. In 6.1 E_i is convex and w is affine in the x_i, so Φ(K_t)≥(1−t)Φ(K')+tΦ(K''). For K'=K (maximiser) |K_t|−A and L(K_t)−L are O(t) (|√(1+a²)−√(1+b²)|≤|a−b|, x_i of bounded variation), so by (2.4): *Φ_{k,μ}(K'')≤Φ_{k,μ}(K) for all K''∈𝒦_δ with the same highest level as K.*  (8.3)

**8.4 Proposition.** h=1.
Proof. Suppose h<1.
*(a) w=0.* Suppose the top edge is [a,b]×{h}, w=b−a>0. Fix ρ∈(0,w/4) and let K^ε=conv(K∪{(a+ρ,h+ε),(b−ρ,h+ε)}). As h<1, the two points are in B for small ε, so K^ε∈𝒦_δ. K^ε⊃K∪T, T the trapezoid spanned by the edge and the two points; |T|≥(3/4)wε. All of K^ε∖K lies above the level h−o(1) (the tangents from the two points to K converge to the line y=h, because the points converge to interior points of the edge). The perimeter of a convex hull is at most that of the simply connected set K∪T, so L(K^ε)−L≤2(√(ρ²+ε²)−ρ)=O(ε²); also |K^ε|−A=O(ε). So Φ(K^ε)−Φ(K)≥(3/4)w(h−k)ε−o(ε), against (2.4) (h>k).

*(b) If w=0, then x_R minimises E_R(x)+μx(h) among **all** concave x on [s,h] with x(s)=c, x≤√(1−y²); the same for x_L.* Let x be such a function, X_t=(1−t)x_R+t x, S_t=X_t+x_L, h_t=max{y: S_t(y)≥0}. For small t>0 h_t>s, h_t→h (S_0>0 on [s,h)), and K_t={levels ≤h_t, right X_t, left x_L}∈𝒦_δ. Put Ψ(x,x̃)=(2/3)s²c−2μ−E_R(x)−E_L(x̃)−μ(x(h)+x̃(h)), integrals up to h; Ψ(x_R,x_L)=Φ(K). *Φ(K_t)≥Ψ(X_t,x_L):* equality if S_t(h)≥0; otherwise S_t(h_t)=0, S_t<0 on (h_t,h], and
 Ψ(X_t,x_L)−Φ(K_t)=−∫_{h_t}^h[μ√(1+X_t'²)+μ√(1+x_L'²)−(y−k)S_t]dy−μ∫_{h_t}^hS_t'dy≤0,
since (y−k)S_t≤0 and −S_t'≤|X_t'|+|x_L'|. Ψ is concave, so Φ(K_t)−Φ(K)≥t(Ψ(x,x_L)−Ψ(x_R,x_L)). On the other hand |K_t|−A=O(t), L(K_t)→L, so by (2.4) Φ(K_t)−Φ(K)≤o(t). Hence Ψ(x,x_L)≤Ψ(x_R,x_L). ∎(b)

*(c) The minimiser of (b) has x(h)>0.* Consider the side with start height −σ, σ=sin τ, |τ|<0.02; E*=E*_τ, η*=η*_τ, and E_h:=(h−k)²/2−μ, i.e. (y−k)²/2−E_h=μ at y=h. By 6.2, for every q as in 6.3 with q(h)=μ we have E(x)+μx(h)≥LB for all x as in (b) (the terms −q(h)x(h)+μx(h) cancel), and an admissible function x with equality is the *unique* minimiser, because x'=−q/√(μ²−q²) and x(−σ) determine it.
 Case E_h≥E*. Take q as in 6.3 with E_i=E*, E_t=E_h; η*≤η_t:=η(E_h)<h, since (h−k)²/2−E_h=μ>μh and h≥2k>k+μ. The bound is attained by x=x_τ on [−σ,η_t], x'=−tan ψ, μ sin ψ=(y−k)²/2−E_h on [η_t,h]; this x is concave and lies below √(1−y²) (sin ψ≥y for y≥η_t). With dy=μcos ψ dψ/(y−k), y−k≥η_t−k>μ, sin ψ(η_t)=η_t:
 x(h)=√(1−η_t²)−∫μ sin ψ dψ/(y−k) > √(1−η_t²)−∫_{ψ(η_t)}^{π/2}sin ψ dψ = 0.
 Case E_h<E*. Take q=(y−k)²/2−E_h on [y_T,h], constant on [−σ,y_T], and let x be the corresponding function: x'=−tan ψ, μ sin ψ=q, x(−σ)=cos τ. (y_T<h, and 0<sin φ_T(τ)≤sin ψ(y_T)=:sin φ<1.) x is concave. Up to min(h,η*) its slope is smaller than that of x_τ, so x≤x_τ≤√(1−y²); for y≥η* (y−k)²/2−E_h>(y−k)²/2−E*≥μy, so x is steeper than the circle and stays in B. So x is admissible and attains the bound. With a:=k+σ, Y_T=a/2:
 sin φ=1−[(h−k)²−a²/4]/(2μ), x(h)=cos τ−(3/2)a tan φ−∫_φ^{π/2}μ sin ψ dψ/Y ≥ g(φ):=cos τ−(3/2)a tan φ−(2μ/a)cos φ.
 g decreases on (0,π/2), since g'=−(3/2)a/cos²φ+(2μ/a)sin φ and (2μ/a)sin φ cos²φ≤(0.266/0.405)·0.385<0.26<(3/2)·0.405; here 0.405<a<0.449. As h−k≥k: sin φ≤1−[k²−(k+σ)²/4]/(2μ)≤1−[0.4252²−0.4452²/4]/0.266<0.51 (the bracket increases in k and decreases in σ). So tan φ<0.593, and x(h)≥g(arcsin 0.51)≥0.9998−0.8895a−0.2289/a. The function 0.8895a+0.2289/a is convex; at a=0.405 it is 0.9255, at a=0.449 it is 0.9092. Hence x(h)>0.07.

*(d) End.* By (a) x_R(h)+x_L(h)=w=0, by (b) and (c) (τ=−δ for the right side, τ=δ for the left side) x_R(h)>0 and x_L(h)>0. Contradiction. ∎

**8.5 Proposition.** K=K_{k,μ,δ}.
Proof. h=1, so (0,1)∈K, x_R(1)=x_L(1)=0, w=0. K_{k,μ,δ} belongs to 𝒦_δ and has the same highest level. By 6.2 with q_i as in 6.3 (E_i=E*_{∓δ}, zone (C) up to the level 1) every K''∈𝒦_δ with highest level 1 satisfies Φ(K'')≤(2/3)s²c−2μ−LB_R−LB_L, with equality iff x_i'=−q_i/√(μ²−q_i²) a.e., i.e. iff K''=K_{k,μ,δ} (8.2; the inequalities in (S), (C) are equalities for x_τ). By (8.3) K attains the bound. ∎

**8.6 Proposition.** δ=0.
Proof. Let φ1=φ_T(−δ), φ2=φ_T(δ) (Lemma L) and compute m_x:=∫_K x dA. The field V=(−y,x) has div((y−k)V)=x, so m_x=∮(y−k)V·ν ds.
 *Circle:* V·ν=0. *Diameter:* points rP, V·ν=−r, y=rs: ∫_{−1}^1(rs−k)(−r)dr=−(2/3)s.
 *Right side* (P=(cos τ,−sin τ), τ=−δ, a=k+sin τ, φ=φ1): on the segment X=P+tT, ν=(cos φ,sin φ), T=(−sin φ,cos φ), 0≤t≤3a/(2cos φ): V·ν=sin(φ+τ)−t, y−k=t cos φ−a; ∫(t cos φ−a)dt=−3a²/(8cos φ), ∫(t cos φ−a)t dt=0. Contribution −(3/8)a² sin(φ+τ)/cos φ. On the elastica (y−k)ds=μ dψ and V·ν=det(X,ν); as ν=−dT/dψ and dX∥T, ∫det(X,ν)dψ=−[det(X,T)]=−1+cos(φ+τ) (at the circle det(X,T)=1; at the segment det(X,T)=det(P,T)=cos(φ+τ)). Contribution −μ(1−cos(φ+τ)).
 *Left side:* the same with τ=δ, φ=φ2 and the opposite sign.
Hence
 m_x=−(2/3)s−(3/8)(k−s)²sin(φ1−δ)/cos φ1+(3/8)(k+s)²sin(φ2+δ)/cos φ2+μ[cos(φ1−δ)−cos(φ2+δ)].
Suppose δ>0. By Lemma L 0<φ2<φ1<0.44. Insert sin(φ1−δ)/cos φ1=c tan φ1−s, sin(φ2+δ)/cos φ2=c tan φ2+s, tan φ1≥tan φ2 and cos(φ1−δ)−cos(φ2+δ)=c(cos φ1−cos φ2)+s(sin φ1+sin φ2)≤s(sin φ1+sin φ2):
 m_x ≤ s[(3/4)(k²+s²)+(3/2)k c tan φ2+μ(sin φ1+sin φ2)−2/3] ≤ s[0.1379+0.3025+0.1134−0.6666]<0.
But g(K)=(0,k), so m_x=0. Contradiction. ∎

So **K=K_{k,μ} with (k,μ)∈𝒬, g(K)=(0,k), μL=kA.**

## 9. The two equations; uniqueness and the constant

**9.1.** Let (k,μ)∈𝒬, K'=K_{k,μ} (curve x_0 of 8.2 on both sides; φ=φ_T(0), sin θ=η*). Then
 (i) (sin θ−k)²/2−μ sin θ=k²/8−μ sin φ (definition of η*); (ii) D(φ)=0, i.e. (G1);
 (iii) A'=|K'| and L'=L(K') are given by the formulas of §1 (with this μ);
 (iv) 3∫_{K'}y dA−2kA'−μL' = 2[cos θ−(k+μ)(π/2−θ)]−2μ(1+sin φ)−(3/4)k².
Proof. (iii): A'=∮(y−k)ν_y ds. Circle: ∫_θ^{π−θ}(sin ψ−k)sin ψ dψ=(π/2−θ)+sin θcos θ−2k cos θ. Elastica ((y−k)ds=μ dψ): 2μ(cos φ−cos θ). Segments: −(3/4)k² tan φ. Diameter: 2k. For L' use ds=μ dψ/Y. (iv): div((y−k)X)=3y−2k, so the left side is ∮(y−k)X·ν ds−μL'. Circle: 2cos θ−2k(π/2−θ). Diameter: 0. Segments (X·ν=cos φ): −(3/4)k². Elastica: μ∫X·ν dψ=μ(−[X·T]+ℓ_el) per side; X·T=0 at the circle and X·T=−sin φ+ℓ_seg at the segment, so together 2μ(ℓ_el+ℓ_seg−sin φ); and L'=2+2(ℓ_el+ℓ_seg)+2(π/2−θ). ∎

**9.2.** For the maximiser ∫_K y dA=kA and μL=kA, so the left side of (iv) is 0. With W=[(sin θ−k)²−k²/4]/2, (i) says μ sin φ=μ sin θ−W, and (iv)=0 becomes μ(1+sin θ+π/2−θ)=W+cos θ−(3/8)k²−k(π/2−θ): the formula for μ in §1. So (k,θ) solves (G1), (G2), and sin θ≥k+μ, (k,μ)∈𝒬. Conversely, a solution (k,θ) of (G1), (G2) with these properties and φ∈(0.38,0.44) gives a body K_{k,μ}∈𝒦 (8.2) with μL=kA and, by (iv), centroid (0,k), hence |g|/L=k/L.

**9.3 Proposition (ball arithmetic, code/prog_F.py, 179 boxes, 1 s).** (1) In {0.4252≤k≤0.4283, θ≤π/2, sin θ≥k+μ, μ∈[0.118,0.133]} all solutions of (G1) have 0.92<θ<0.96. (2) On the convex set Q_0=[0.4252,0.4283]×[0.92,0.96] there is a constant matrix Y with ‖Y·DG−I‖_∞≤0.446 (interval enclosure of the Jacobian matrix of G=(G1,G2)); hence G is injective on Q_0 (mean value theorem). (3) The Krawczyk operator maps the box of radius 2^{−120} about an approximate solution into its interior; so there is a solution (k0,θ0), with the values given in §1, and (k0,μ0)∈𝒬, φ0=0.4155…∈(0.38,0.44), sin θ0=0.8084…>k0+μ0.
In particular K_0∈𝒦, and |g(K_0)|/L(K_0)=k0/L0=0.0838715356142661927690728201348(±3·10⁻³²)>c⁻ (used in 2.3; 8.1, 8.2, 9.1 do not use the maximiser, so there is no circle).

**9.4 (end of the proof of Theorem III).** A maximiser exists (2.3); after a similarity (and possibly a reflection) it is K_{k,μ} with (k,μ)∈𝒬 (§8), so (k,θ)=(k0,θ0) by 9.2, 9.3, i.e. K=K_0. Therefore λ*=k0/L0, |g−o|≤λ*L=πλ*·w, C=πk0/L0, and equality holds exactly for the bodies similar to K_0. ∎

## 10. Programs and tests

All programs are in code/ (python 3, package python-flint 0.9.0 = Arb ball arithmetic; 64 bits, prog_F 200 bits); `bash run_all.sh` runs everything in about 35 s on 8 cores, output in code/out_all.txt.

| program | statement | cells | time |
|---|---|---|---|
| prog_B.py | 4.5: no (τ,δ,k,μ) satisfies all necessary conditions | 3455 boxes | 0.1 s |
| prog_C.py | 5.2 (only a check of the proof by hand) | 277 boxes | <0.1 s |
| certlib.py, prog_D.py | 7.2: |g|<0.0838715 L for δ∈[0.02,1.165]; |g|<0.08388 L for δ∈[0,0.02] | 547+246 certificates | 18 s |
| prog_E.py | 7.4: L, A, (k,μ)∈𝒬 | 367 certificates | 8 s |
| prog_L.py | 8.1: φ_T∈(0.38,0.44), φ_T'<0 on 𝒬×[−0.02,0.02] | 8751 boxes | 3 s |
| prog_F.py | 9.3: exactly one solution, digits of C | 179 boxes | 1 s |

A certificate is a finite list of rational (dyadic) numbers (k',μ',δ_j,h_min,E_R,E_L,(h_a,E_t,h_b)_i); its verification (function verify in certlib.py, 40 lines) uses only +,−,×,/,√,sin,cos,arccos of balls.

Tests in floating point (not part of the proof):
* test_identities.py: polygons with 16000 vertices: m_x of K_{k,μ,δ} agrees with the formula in 8.6 to 9 digits (3 parameter sets); K_0: π|g|/L=0.2634901996, L=5.08702825, A=1.47677280.
* test_variation.py: 15023 random polygons: derivative ≥ Θ (4.2) and 3∫(y−k)dA ≤ Ξ (4.4).
* test_certificates.py: 49 random (k,μ,δ): the certified bound is above the value of the primal conic program, in 48 cases by ≤1.1·10⁻⁴ (discretisation).
* test_all_certificates.py: the same comparison for all 793 certificates used in 7.2 (8 levels h' each): the certified bound is above the primal value in all cases, median difference 1.7·10⁻⁴.

## 11. Remarks
1. The bound is sharp only for K_0; the quotient π|g−o|/L is 0.2593 for the half disc and →π/12=0.2618 for thin triangles with vertices −P, P and a third vertex tending to P.
2. For a given tilt δ of the contact diameter against the direction of g−o the best value decreases (numerically 0.2635, 0.2620, 0.2579, 0.2524, 0.2450 for δ=0, 0.2, 0.4, 0.6, 1.0; then it increases again to π/12 at π/2). This is why §7 needs small steps only near δ=0.
