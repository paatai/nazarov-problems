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
