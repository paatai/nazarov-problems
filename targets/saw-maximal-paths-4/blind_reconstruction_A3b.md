Curated by Paata Ivanisvili

# Blind reconstruction of blind_statements_A3.md (N210, above the percolation threshold), second reader

**First version, 15:43 PT, 22 December 2026. To be replaced by the full report.**

Read so far: `blind_statements_A3.md` (md5 39344b6f9c7ff0f559a57c3dac4a0e61), `constructor_A2.md` (md5 715ce314a25120b5c0987390402833e8),
`targets/saw-maximal-paths-2/constructor_A_part5.md` (md5 4e770278cc8c14fed9289f22f4add6cc), the rules. **No hints opened (level 1).**

| Statement | State at 15:43 PT |
|---|---|
| 1 ((Pl) for all d >= 2, p_c < p < 1) | complete route found, details being written |
| 2 | follows from Statement 1 and Claim M of part 5 ((Pl) of A2 is weaker than (Pl) of part 5, but it is what the proof of Claim M uses: to be written) |

**Route for Statement 1.**
1. *Pattern.* A fully open cube B(xi,R) with a closed cube T in the middle. If s enters B(xi,R-D), then s is close to every site of the open cube (Lemma 5.1 of A2) and has a place at a face of T (Lemma 5.2 of A2).
2. *Claim A.* If the environment is good at all scales >= R/4 around xi and s visits B(xi,l_1), then s enters B(xi,R-D). Otherwise there is a scale l with B(xi,l) free of s and s visiting B(xi,2l).
3. *Each contact has two long arms.* Two disjoint free open paths from sites a, a' of s to the free ball can be joined through a long open cycle in the ball (Menger). So, if a, a' are on the same strand, they are at distance > G along s, where G = (l/polylog l)^d; otherwise there is another filling that is at least as long.
4. *Density.* Isoperimetry in the supercritical cluster and step 3 give: at a site where s touches a free cube of side rho >= polylog(l) there are >= c rho^{d-1} disjoint free paths from the cube to s.
5. *Compactness.* So the free region at scale l has bounded perimeter and is not trivial. In the limit l -> infinity it has a reduced boundary point; there it looks like a half-space with some normal nu.
6. *Flat piece.* Let c_nu be the maximal number of disjoint open paths per unit area in direction nu. In a flat cylinder with base area S a maximal system of disjoint open paths from the free side to (s or the top) has >= (c_nu-eps)S paths, and it can be chosen such that at least c'S of them end in s. Each of these continues with two arms.
   So at least (c_nu-eps)S+c'S disjoint open paths cross a slab above the interface, but at most (c_nu+eps)S can do so. Contradiction.
