Curated by Paata Ivanisvili

# Blind statements (constructor E, N027). For a reader who has not seen the proofs.

Setting: d = 1, V(z,w,m) = m U(z,w/m), 1 <= s <= Q, is the least function with the main inequality (averages on horizontal and vertical lines in z = (a,b), x = (b-a)/2, y = -(a+b)/2, m = min m_i, m_i <= w_i <= Q m_i) and V(z,m,m) >= m(1_{y>=0}-|x|). C(Q) = min{c > 0 : U(c,c,Q) = 0}.

E1. For 0 <= c <= C(Q): U(c,c,Q) >= (C(Q)-c)^2/(4 C(Q)(1+sqrt C(Q))^2). [weaker by a constant than Theorem 1 of constructor A; other proof]
E2. Suppose U(z,s) <= (s/Q)eta-theta|x| for all z with max(a,b) >= c_1 and 1 <= s <= Q, where 0 < theta <= 1 and 0 <= eta < Q theta. Then C(Q) <= c_1/(1-eta/(Q theta)).
E3. Let F = min_k (W_k+p_k s), W_k bilinear on a finite grid, extended by W = Q(1-p_k)-|x|-eps for min(a,b) <= 0 and by W(z) = W(Kz)-(1-K)|x|, K = B/max(a,b), beyond the box. If the finitely many conditions (K0)-(K6) hold, then U <= F+delta s everywhere.
E4 (computer-assisted). Upper bounds: C(1.05) <= 2.113796, C(1.1) <= 2.227673, C(1.2) <= 2.465699, C(3/2) <= 3.224356, C(2) <= 4.576400.
E5 (with the certified lower bounds of constructor F). 2.107784 <= C(1.05) <= 2.113796, 2.222095 <= C(1.1) <= 2.227673, 2.460523 <= C(1.2) <= 2.465699, 3.218190 <= C(3/2) <= 3.224356, 4.571677 <= C(2) <= 4.576400.

Question for the reader: is each statement plausible, what would be the shortest proof, is anything of this known?
