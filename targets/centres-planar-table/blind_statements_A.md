Curated by Paata Ivanisvili

# N121, planar table: statements only (Parts I, II, III). No proofs, no hints.

Setting. K is a convex body in the plane (compact, convex, interior points); L perimeter, w̄=L/π mean width, D diameter, R circumradius, o circumcentre, c(∂K) the centroid of the boundary (arc length measure), s(K)=(1/π)∫h_K(u)u du the Steiner point. "Similar" means: images under dilations and Euclidean motions (reflections included). G(φ)=ln((1+sin φ)/cos φ).

## Statement 1 (c(∂K) and o)
For 0<k<1 let η∈(k/2,k) be the solution of 1−√(1−η²)=∫_0^η c dy/√((k−y)²−c²), c=η(k−η) (part of the claim: there is exactly one). Let K_k be the convex body in the unit disc B with the following boundary: the segment [−1,1]×{0}; the curve x=√(1−η²)+∫_y^η c dy'/√((k−y')²−c²), 0≤y≤η, and the arc x=√(1−y²), η≤y≤k, of the unit circle, both also reflected in the y-axis; the arc {z∈∂B: y≥k}. Let m(k)=∫_{∂K_k}(y−k)ds.
(a) For 0<k≤0.78 and every convex body K with circumcentre 0 and circumradius 1: ∫_{∂K}(y−k)ds≤m(k), with equality only for K=K_k.
(b) m has exactly one zero k₄ in (0,0.78], k₄=0.389004676940…; |c(∂K)−o|≤k₄R, with equality exactly for the bodies similar to K_{k₄}.
(c) |c(∂K)−o|≤(k₄/2)D, with equality exactly for the bodies similar to K_{k₄}.
(d) There is exactly one k₃∈(k₄,0.78] with c(∂K_{k₃})=(0,k₃/2); k₃=0.777246775128…; |c(∂K)−o|≤C₃w̄(K), C₃=πk₃/(2L(K_{k₃}))=0.237882573995…, with equality exactly for the bodies similar to K_{k₃}.

## Statement 2 (s and c(∂K), mean width)
φ+2sin φ+cos φ G(φ)=π has exactly one solution φ₆ in (0,π/2), φ₆=0.908242862164…. For every K: |s(K)−c(∂K)|≤C₆w̄(K), C₆=[(2−cos φ₆)(π−φ₆)−3sin φ₆]/(4π)=0.057902338894…, with equality exactly for the bodies similar to K₆: K₆ is bounded from below by a horizontal segment of length 2(π−φ₆−sin φ₆) and from above by the arc whose radius of curvature at the point with outer normal (sin θ,cos θ) is 1+cos φ₆/cos²θ, |θ|≤φ₆.

## Statement 3 (s and c(∂K), diameter and circumradius)
For 0<φ<π/2 let B(φ)=(π−φ−sin φ)cos φ/(cos φ G(φ)+sin φ), a(φ)=2sin φ+2B G(φ), j(φ)=2B(G(φ)−sin φ)+B²(sin φ/cos²φ−G(φ)). The function j/a has exactly one maximum point φ₅ in (0,π/2), φ₅=1.025312118116…. Let K₅ be bounded from below by a horizontal segment of length a(φ₅) and from above by the arc whose radius of curvature at the point with outer normal (sin θ,cos θ) is 1+B(φ₅)/cos²θ, |θ|≤φ₅. For every K:
 |s(K)−c(∂K)|≤C₅D(K), C₅=j(φ₅)/(2πa(φ₅))=0.040577881230…, and |s(K)−c(∂K)|≤2C₅R(K), 2C₅=0.081155762461…;
in both inequalities equality holds exactly for the bodies similar to K₅.
