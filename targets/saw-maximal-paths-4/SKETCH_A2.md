Curated by Paata Ivanisvili

# SKETCH, second part: exact surgery in Z^d for p close to 1 (constructor A, 22 December 2026, saved while working)

Source of the method: `targets/saw-maximal-paths-2/constructor_A_part4.md` (exact surgery, multi-valued map in boxes with given link sets) and `notes_dge3.md` there (no large empty balls).

1. Part 4 needs only one thing in Z^d: a typical M-box visited by a path s whose strands are the unique longest open filling contains a "place". The number of link sets is e^{C n (M/K) log K}, the gain c_M does not depend on K. No re-linking, no filling lemma, no slack.
2. Simplest place: one step (y,y+a) of s that faces an empty region: attach to y and y+a a room (2 + 4x4 sites) that has no other neighbour in s. Exact: every competitor passes the room from y to y+a or not at all, and is mapped back to the step (y,y+a).
3. Where is such a step? At a site y of s that minimises x_1 + |x'|_1/4 over the sites of s above a face of an empty cube: y has a path neighbour y+a in the face directions, and all contacts are excluded by minimality.
4. Typical boxes contain closed cubes T of any constant size. For q small, s must come close to the middle of the faces of T: the sites with an all-open neighbourhood form a giant cluster; a large ball without sites of s cannot touch s there (otherwise there is a bump or a free turn, against uniqueness).
   So 2-3 apply. This gives (Sat) with an exponential rate for p close to 1 in every dimension.
5. General p in d >= 3: the empty region around T can have diagonal faces, and there every new site has contacts with other strands. Then every new optimum still uses the room, but it need not be local. Not solved.
