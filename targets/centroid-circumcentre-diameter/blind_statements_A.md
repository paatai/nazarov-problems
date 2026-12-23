Curated by Paata Ivanisvili

# N121, the diameter in dimension three: statements only

**Definitions.** A convex body in R³ is a compact convex set K with interior points. g is its centroid (centre of mass of the uniform distribution), B(o,R) the smallest closed ball that contains K, diam K = max{|x−y|: x, y ∈ K}. Let θ_0 ∈ (0,π/2) be the solution of 3(θ−sin θ cos θ) = cos³θ and

 c_3 = (3/4)cos θ_0 = 0.597082517….

**Statement 1 (main).** For every convex body K ⊂ R³

 |g−o| < (c_3/2)·diam K,

and c_3/2 = 0.2985412… cannot be replaced by a smaller constant.

**Statement 2 (nearly antipodal contact points).** Let o = 0 and R = 1, let v be a unit vector, and let K contain two points p, q of the unit sphere with |p+q| ≤ 0.15·|p−q| and ⟨q,v⟩ ≤ ⟨p,q⟩⟨p,v⟩. Then ⟨g,v⟩ < (c_3/2)|p−q|.

**What may be used without proof.**
(a) The theorem for bodies with diam K = 2R: then |g−o| < c_3R. Also the planar inequality from which it follows: if Q ⊂ R² is a convex set with interior points, [−1,1]×{0} ⊂ Q ⊂ {(x,y): x²+y² ≤ 1, y ≥ 0}, and c is the centroid of Q with respect to the measure y dx dy, then |c| ≤ c_3.
(b) There are convex bodies K_n in the unit ball that contain (±1,0,0) (so o = 0, R = 1, diam K_n = 2) with |g(K_n)| → c_3.
(c) Jung's theorem, the theorems of Carathéodory and Brunn–Minkowski, and the inequality of Minkowski and Radon: 4⟨g,v⟩ ≤ 3max_K⟨·,v⟩+⟨x,v⟩ for x ∈ K.

**Remarks.** A proof may use a computer if every inequality is decided in exact or interval arithmetic. In dimensions d ≥ 5 the analogous statement is false, so the dimension has to be used.
