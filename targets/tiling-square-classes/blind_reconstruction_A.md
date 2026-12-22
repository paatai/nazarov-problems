Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): tilings by straight polyiamonds with an odd number of cells

**First version, saved early (21 December 2026, 23:52 PT). The complete text follows.**

| Claim | Verdict (preliminary) |
|---|---|
| Theorem 1 (trapezoids) | VALID; own proof found, being written down |
| Theorem 2 (triangles) | VALID; follows from Theorem 1 |
| Theorem 3 (scaled copies) | VALID; special case of Theorem 1 |
| Corollary 4 (congruent dissections) | VALID; follows from Theorem 2 |

Route. "Only if" is the comparison of areas. For "if": sweep D(R,L) from left to right. The state is the number of cells already covered in each row, modulo m; its differences form a word d_0 d_1 ... d_R over Z/m. Tiles in horizontal position do not change the word; the four types of slanted tiles give four local moves on words. D(R,L) is tiled for all large L in a residue class if and only if the word 0...0 can be changed into (2L+1, 2, ..., 2, 1-2L-2R).
Letters far apart in a background of zeros multiply like elements of a group; the relations given by the moves make this group abelian of order at most m^2, so only the sum and the first moment of the letters matter. An interface 0...0 1 2...2 can be moved by m rows at no cost. The two conserved quantities are compatible exactly if m divides R(R+2L).
