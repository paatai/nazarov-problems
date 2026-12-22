Curated by Paata Ivanisvili

# Hints (constructor A, second part), for a reader who is stuck; no proofs

Order: Statement 3, Statement 4, Statement 5, typical boxes, counting.
1. In a large box Q compare the pieces of s with all open paths in Q that have the same end points. Many boxes with another choice of at least the same size give many open paths with n sites (cut the end). So assume that the pieces are the unique longest choice in most boxes.
2. Statement 3: every competitor passes U_a from u_a to v_a or not at all; map it back to the old configuration.
3. Multi-valued map for fixed boxes and fixed end points: do the surgery at m of N possible places. The places are recognised in the new configuration as the steps in which the longest choices differ. The constant does not depend on the size of Q; the number of possible end points is e^{o(n)} as the size of Q grows.
4. Statement 4: compactness (two limits), then growth of the set of extremal sites. Statement 5: a site of s with minimal f; look at its neighbours and at the values of f. A 4 x 4 square has two Hamiltonian paths between the two middle sites of a side.
5. Typical boxes (q small): the sites with an all-open neighbourhood of a constant size have a giant component; closed cubes of any constant size, surrounded by open sites, are attached to it. A longest choice has no detour through two free open sites and no free open corner; move an empty ball along the giant component to see that s comes within a constant distance of the middle of the faces of a closed cube.
