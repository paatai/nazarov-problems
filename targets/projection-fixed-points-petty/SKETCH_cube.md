Curated by Paata Ivanisvili

# Working notes: neighbourhood of the cube (missing case of Theorem 1)

Clusters: v=(1,a2,a3), (b1,1,b3), (c1,c2,1), each of mass 1, centred (normalization by g near 1). "ij" = component j in cluster i.
theta := 8|K|-c >= 0; theta = 0 iff prism. Exact: theta h_K(x) = (16/3) E m_x (all x), m_x >= 0.
(1) x generic: E of the six ADJACENT minima (12^13, 13^23, 23^21, 21^31, 31^32, 32^12) <= C theta.
(2) x = e_i: theta <= C (sum of D_ij) + small*adjacent; D_ij = E min(ij, ij', ik*kj).  So adjacent minima ~ theta.
(3) product of two independent variables of an adjacent pair <= vartheta * minimum. So adjacent products = o(theta).
(4) triangles A={13,32,21}, B={12,23,31}. T_A*T_B <= (o(theta))^2 by matching into adjacent pairs. So one of T_A,T_B is o(theta), say T_B.
(5) For every Phi (Lipschitz, Phi(e_i) small): int S_Phi dN^4 = -(3/8) theta int Phi dN = o(theta).
(6) Test function near e1: F12(v)=E''|v2-a2'' v1| (symmetrization). Gain E|Yhat+R|-E|Yhat| = E(|R|-|Yhat|)_+ , Yhat = a2-a2'' symmetric, R=(a3'-a3)c2.
    Adjacent gain eps*(|Yhat|-|R|). Sum >= c E| |R|-|Yhat| | >= c'(E|R|+E|Yhat|), because E||Y-Y''|-r| >= r/3 (three copies).
(7) Correlation of a2 and a3: law equation (a2,a3) ~ (a2'+(a3-a3')c2, a3) up to o(theta), then Jensen in c2.
Weights (family products 12*21 etc.) are NOT o(theta): keep exact forms.

## Second part (09:xx PT)
Basic formula: if z4 is the shortest of z1..z4, S_Phi = sum_{i<=3}[Phi(z_i+z4)-Phi(z_i)] - Phi(z4). So |S_Phi| <= C min|z_i|.
Type (1,1',2,3): z1=lam v1, z1'=-lam' v1', z2=al2 v2, z3=al3 v3; al2=d2-al3 c2, al3=d3-al2 b3; d2=lam'a2'-lam a2, d3=lam'a3'-lam a3.
z1+z3=(..,lam a2+al3 c2, lam'a3'), z1+z2=(..,lam'a2'-al3 c2, lam a3), z2+z3=(small,d2,d3).
Lemma R (robust, no moments): (x_i,y_i) iid, q=r|y-y'|, r<=1/4: E{(q-2|x-x''|)_+ +(q-2|x'-x''|)_+} + eps0 E{min(|x-x'|,|y-y'|)-q} >= c0 E{q+min(|x-x'|,|y-y'|)}.
 Proof: n=600 copies, Q=r max|y_i-y_j|. If some |x_i-x_k|<=Q/16: first terms >= 3Q/8 for one triple. Else x_i are Q/16-separated: each i has <=129 j with |x_i-x_j|<4Q; other pairs have min>=4q; bad pairs are compensated by q_ij<=q_ik+q_kj.
E|x-x''+(y'-y)c|-E|x-x''| >= E(q-2|x-x''|)_+ by averaging over centred c.
Difficulty: vectors away from the axes (escaping mass): adjacent products are only O(theta), not o(theta).
Energy distance: 2E|U-V| >= E|U-U'|+E|V-V'|.

## Third part: EULER FIELD (this seems to work, no test function needed)
W(N) := int^6 m(q_1..q_4) dN^6, q_i = +-[v_j v_k v_l][v_i v_5 v_6] (products of two determinants).  8|K|^2-|Pi K| = (64/9) W.
For a solution, for every variation (transport of vectors, change of mass): dW = 2W d|K|/|K|. Reason: d|Pi K| = 6V(K,Pi^2K,dK) = 2c d|K|.
Near the cube scale the small deviations with degrees d_ij >= 0: D[1,1',3] = D(a2) - D(a3)c2 + c1[a,a'] etc.
Relations: 12=13*32, 23=21*13, 31=32*21 (products of A={13,32,21}); 13=12*23, 32=31*12, 21=23*31 (products of B={12,23,31}).
Small parts: T_A^s T_B^s <= (C vartheta theta)^2, so one is negligible, say T_B^s.
Field (a): velocity 1 for b1,b3,c1; velocity 0 for a2,a3,c2 (mod torus the same as A:1, B:2). All relations of A-type homogeneous.
Large vectors (off the clusters): do not move, multiply mass (weight C1); off-plane component: w in E1: w1 velocity 1; w in E3: w3 velocity kappa(|w3|) in {0,1}; w in E2: 0.
Tuples with (5,6) in (2,3) (n~e1) carry exactly (3/8)theta of W (identity E m_x = (3/16) theta h_K(x)) and all have degree >=1 (up to negligible ones).
So dW/dt >= c theta - small theta, but dW/dt = o(theta). Contradiction. => cube isolated too.
A-priori bounds: E min(|D(ij)|,|D(ik)|), E min(|D(ij)|,|D(kj)|) <= C theta; products (ik)(kj) <= C theta; adjacent products of small parts <= C vartheta theta; vectors off the clusters: N(E_2)*(12),(32),(21),(23) <= C_vartheta theta, int_{E_i}|w_i| <= C_vartheta theta, N(E_i)N(E_k) <= C_vartheta theta.

## Fourth part: very short proof of Theorem 1 with the same identity
C not a parallelogram: three separated directions in supp nu. Random axes u0 (cap), u1,u2,u3 (band) and Lemma 3 give  int min(|v'|,|v_3|) dN <= C theta  (all deviations are O(theta)).
Field: v_3 e_3 for |v_3|<=|v'| (band), v' for |v_3|>|v'| (cap). D = D_0+D_1+D_2+D_3 by the number of deviation factors; D is homogeneous up to products of two deviations, integral O(theta^2).
v5,v6 in the band: all q_i have degree >=1, except for (band,band,cap,cap), where m <= product of two independent deviations = O(theta^2). So dW >= (3/16) Z theta - O(theta^2), but dW = (9/32) theta d|K| = O(theta^2). Contradiction.
