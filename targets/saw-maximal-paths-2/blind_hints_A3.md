Curated by Paata Ivanisvili

# Hints of level 2 for the blind reconstruction of part 3 (N210, saturated case in the plane, every p > p_c)
To be read only after an attempt with `blind_statements_A3.md` alone. No proofs here; only the main idea and the order of the lemmas.

## Main idea
Same scheme as part 2: a path that is much shorter in a K-box than the longest trace can be improved there (the end of the path pays for additional sites, so only "at least as many sites" is needed, no exact length); a path that cannot be improved in most boxes is almost a longest trace in the boxes that it visits, and longest traces have linearly many flexible boxes of a fixed size.
New is the linking of the pieces of the path. For p close to p_c there are no layers of open sites. But one can choose the closed curve along which one cuts so that it meets as few open sites as possible. Then no short crosscut has fewer open sites than the arc that it cuts off, so there are never more ends of pieces on an arc than open sites on a short crosscut over this arc.
Hence the outermost open paths between neighbouring ends are automatically disjoint. No geometry of corners is needed.

## Order of the lemmas
1. (Facts for p > p_c.) Closed clusters (with diagonals) have diameter < (log K)^2 in a K-box; T is a first-passage metric with a positive time constant, so it has a shape theorem with a norm g.
2. (Statement J.) Minimise T(J) + (kappa_1/K)*(area of the symmetric difference of Int J and S). Cutting off a small part changes the area term by less than 1; T is an integer. Large parts behind a short crosscut must be excluded separately: on the scale K use the shape theorem, the integral formula for the length in a planar norm, and compactness
   (two convex sets that share a point, their convex hull, perimeter and area). Large fjords are easier. Then the position of J follows from the area term.
3. (Matching.) Link the ends in cyclic order in pairs; correct the matching from left to right by exchanges until all pieces form one path. The result has only one level of nesting (part 1).
4. (Statement K.) Take for each pair the open path that is closest to the arc between the two ends; for a nested outer pair avoid the inner paths. A site on such a path is joined to J by a crosscut with 1 or 2 open sites, and lies over at least as many pairs. If two paths met, count open sites on the crosscut and ends of pieces on both sides.
5. (Access.) One outer pair is not linked; instead its two ends are joined to an open circuit Omega further inside by two disjoint open paths. Menger; if they did not exist, a closed curve around Omega with at most one open site besides sites of links would exist; push it to J piece by piece and count again.
6. (Statement L.) 3 to 5 for the path s and a curve J near the boundary, from inside; 3 to 5 for a longest trace and a smaller curve J', from outside: this turns the longest trace into one open path; join both through Omega.
7. (Statement G'.) As in part 2, but with the gadget deep inside the small box, so that the layer near the curve J of the small box is not changed. The density of longest traces is positive: contour of a tree of good boxes.
8. (End.) As in part 2, Section 7; for the lower bound use the squares 3Q, for the upper bound the squares Q.
