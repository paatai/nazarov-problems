Curated by Paata Ivanisvili

# Statements only (constructor A, all dimensions d>=3). No proofs, no hints.

Setting: K is a convex body in R^d (compact, convex, interior points), W(K) its mean width, gamma_d the mean width of a segment of length 1, s(K) the Steiner point s(K)=d*int h_K(theta) theta d sigma(theta) (sigma = invariant probability measure on the sphere), c(bd K) the centroid of the boundary with respect to the surface measure.

Statement 1. Let d>=5. For every convex body K in R^d: |s(K)-c(bd K)| < ((d-2)/(2 d gamma_d)) W(K), and the constant is best possible. (In particular for d=5: |s(K)-c(bd K)| < (4/5) W(K), since gamma_5=3/8.)

Statement 2. For every convex body K in R^4: |s(K)-c(bd K)| < (3 pi/16) W(K) = ((d-2)/(2 d gamma_d)) W(K) for d=4 (gamma_4=4/(3 pi)), and the constant is best possible. (The known proof has a computation as its last step.)

Statement 3. Let c_m=1/int_0^pi sin^{m-2}, E_m=max over 0<=a<=pi/2 of 1+c_m[int_0^a cos t sin^{m-2}t dt + cos a int_a^{(pi+a)/2} sin^{m-2}t dt - int_{(pi+a)/2}^pi sin^{m-2}t dt], and E'_m=max over 0<=a<=pi/6 of c_m[int_0^a cos t sin^{m-2}t dt + cos a int_a^{a+pi/2} sin^{m-2}t dt]. For 3<=d<=7 and every convex body K in R^d with a centre i of a largest inscribed ball: |s(K)-i|<E_{d-1}R(K) and |s(K)-i|<E'_{d-1}diam K, and both constants are best possible. (E_2=1.1153.., E_3=(405+51 sqrt17)/512, E'_2=sqrt3/4+1/(2 pi), E'_3=(7+2 sqrt3)/16. The known proof uses Steinhagen's theorem and an inequality in one variable checked by computer.)

Statement 4. Let d>=3, K in R^d a convex body with diameter D, circumradius R, mean width W; s Steiner point, b centroid of the boundary, g centroid, i incentre, o circumcentre.
(a) |s-Y| <= E_d R and |s-Y| <= E'_d D for every point Y of K (E_d<2, E'_d<1 as in Statement 3).
(b) |s-o| <= sigma_d R with sigma_d = 1/2+(1/2)E sqrt(1-u_1^2) < 1, and |s-o| <= 0.91 W/(2 gamma_d) for every d.
(c) |b-o| <= (1-1/(2d)) R.
(d) As d->infinity, sup|s-Y|/R -> 2 and sup|s-Y|/D -> 1 for Y=g,b,i, and sup|X-o|/R -> 1, sup|X-o|/D -> 1/sqrt2 for X=s,b,g.

Statement 5. With E_m, E'_m as in Statement 3: for every d>=8 and every convex body K in R^d with a centre i of a largest inscribed ball, |s(K)-i|<E_{d-1}R(K) and |s(K)-i|<E'_{d-1}diam K, and both constants are best possible. (Hint of the known proof: let nu_k be the contact normals of the inscribed ball with weights mu_k, sum mu_k nu_k=0; compare s(K) with the Steiner points of the projections of K along nu_k and average over k with the weights mu_k.)

Statement 6. For d=10 and d=11 and every convex body K in R^d: |c(bd K)-o(K)| < ((d-2)/(2 d gamma_d)) W(K), W the mean width, o the circumcentre; the constant is best possible. (Hint of the known proof: (d b-e_p-p)/(d-1) is in K for p in K, e_p=mean over bd K of <x-p,nu>nu; choose p in the convex hull of the contact points such that p is the lowest point in the direction of d b-e_p; a duality function for the mean width, found by linear programming; |e_p|<=d|K|/|bd K|<=gamma_d W/(2 gamma_d).)

Statement 7. sup|s-g|/diam > (d-1)/(2(d+1)) for every d>=7 and sup|s-g|/R > (d-1)/(d+1) for every d>=9; sup|s-c(bd K)|/diam > (d-2)/(2d) for every d>=8 and sup|s-c(bd K)|/R > (d-2)/d for every d>=10. (The right sides are the values of thin cones. Hint: bodies K_eps that converge to a planar set L with a short edge at the bottom and a wide top; near the bottom edge K_eps is thicker.)
