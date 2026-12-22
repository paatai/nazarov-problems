Curated by Paata Ivanisvili

# Hints (level 2) for `blind_statements_A.md`

1. Statement 1: delete every good edge independently with probability s; theta_n(p,s) = probability that 0 is joined to ∂B_n in the remaining graph. It is increasing in p, decreasing in s. Prove d_p theta_n <= C(-d_s theta_n) for p near p_c, s in [1/4,1/2], uniformly in n; then compare (p,1/2) with (p-K,1/4), and use the exponential decay below p_c.
2. For this one needs: a pivotal site x can be changed, by a change of the configuration in a ball B(x,T), into a pivotal good edge. First give all edges near x the value "not deleted"; either a pivotal edge appears on the way, or x is still pivotal.
3. Take a box B of side 20 around x. Follow the path from 0 up to its first site a at l^1-distance 2 from B, and the path to ∂B_n from its last site b at distance 2 from B. Close everything else at distance <= 2 from B. Then the box and its outer layer are empty, and a, b are the only contacts.
4. The positions: a = v+2iota or v+iota+kappa, where v is the nearest point of B and iota, kappa are outward unit vectors at v; the same for b. In each case connect a and b through the box and the outer layer such that one edge has an empty room.
5. Sites x near 0 or near ∂B_n need a similar, simpler construction.
6. Statement 2: a path without good edges cannot cross a large box.
