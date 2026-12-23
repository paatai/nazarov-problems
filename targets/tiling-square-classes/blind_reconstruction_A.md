Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): tilings by straight polyiamonds with an odd number of cells

Written from `blind_statements_A.md` alone. No other file of the target folder was opened. Proofs written on 21–22 December 2026 (finished 00:30 PT), before any search of the literature. Report finished on 22 December 2026, 00:34 PT.

**Read Section 10 before calling the statements new:** Theorems 2 and 3 are a conjecture of M. Reid, and a proof of a part of it by T. Chow (2026) is announced on a public web page. I did not find its text.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1 (trapezoids) | **VALID** | Sections 1–6 |
| Theorem 2 (triangles) | **VALID** | Section 7 |
| Theorem 3 (scaled copies) | **VALID** | Section 7 |
| Corollary 4 (congruent dissections, `n·j² ∈ S`) | **VALID** | Section 7 |

No correction of the statements is needed. "Only if" is the comparison of areas. The proof of "if" is complete and elementary. It uses no theorem on tilings, and no computer. It gives existence only, no useful bound for R_0, L_0, N_0, λ_0, k_0(n).

**Route.** Sweep the trapezoid from left to right. Record in each row the number of cells already covered, modulo m. The differences of neighbouring rows form a word d_0 d_1 … d_R over Z/m. Horizontal tiles do not change the word. The four kinds of slanted tiles act as four local moves on words. A tiling of D(R,L), for large L in a given class mod m, exists as soon as the word 0…0 can be changed into (2L+1, 2, …, 2, 1−2L−2R). Letters that are far apart in a background of zeros multiply like elements of a group. The relations coming from the moves force this group to be abelian, and only two numbers survive: the sum and the first moment of the letters. An interface 0…0 1 2…2 can be moved by m rows without any trace. The two conserved numbers fit together exactly if m | R(R+2L).

Notation: m = 2k+1, k ≥ 1. All letters, charges and classes below are in Z/m. Since m is odd, 2 is invertible mod m, and 2(k+1) ≡ 1.

## 1. From tilings to words

**Cells.** Put D(R,L) on the triangular lattice with the long side L+R at the bottom. Number the rows i = 1,…,R from top to bottom. Row i is a trapezoid D(1, L+i−1). It consists of n_i = 2L+2i−1 unit triangles (cells); number them 0, 1, …, n_i−1 from left to right and write (i,p) for cell number p of row i. Cells with even p point up, cells with odd p point down. The bottom side of the cell (i,2a) is the top side of the cell (i+1,2a+1): the bottom side of row i is the top side of row i+1, and both sides are the a-th unit segment of it, counted from the left.

**Tiles.** m consecutive cells of a row form a copy of P_m (*horizontal tile*). The following sets are copies of P_m too (*slanted tiles*).

| type | condition | cells |
|---|---|---|
| A | P even | (i,P); (i+h,P), (i+h,P+1) for 1 ≤ h ≤ k |
| B | P even | (i+h,P), (i+h,P+1) for 0 ≤ h ≤ k−1; (i+k,P+1) |
| A′ | P even | (i,P); (i+h,P+2h−1), (i+h,P+2h) for 1 ≤ h ≤ k |
| B′ | P odd | (i+h,P+2h), (i+h,P+2h+1) for 0 ≤ h ≤ k−1; (i+k,P+2k) |

Indeed, for A take the order (i,P), (i+1,P+1), (i+1,P), (i+2,P+1), (i+2,P), …. Neighbours in this order share an edge, and the shared edges are alternately horizontal and of direction 120°. So these are m consecutive cells of a strip of direction 60°. The same holds for B. For A′ take the order (i,P), (i+1,P+1), (i+1,P+2), (i+2,P+3), …; the shared edges are alternately horizontal and of direction 60°, and the strip has direction 120°. The same holds for B′.

**Words and moves.** A *word* is a sequence of letters in Z/m. For an integer j we consider four *moves*. They act on the k+2 letters d_j, …, d_{j+k+1} and leave all others unchanged (x, y are arbitrary; a^n means n letters a):

    A_j  : (x, 0^k, y)          →  (x+1, 1, 0^{k−1}, y−2)
    B_j  : (x, 0^{k−1}, 1, y)   →  (x+2, 0^k, y−1)
    A′_j : (x, 1, 2^{k−1}, y)   →  (x+1, 2^k, y−2)
    B′_j : (x, 2^k, y)          →  (x+2, 2^{k−1}, 1, y−1)

**Lemma 1.** Let R ≥ 1 and let L_* be an integer. Suppose that the word (d_0,…,d_R) = (0,…,0) can be changed into

    (2L_*+1, 2^{R−1}, 1−2L_*−2R)

by finitely many moves with indices 0 ≤ j ≤ R−k−1. Then D(R,L) is tiled by copies of P_m for all sufficiently large L ≡ L_* (mod m).

*Proof.* The moves preserve the sum of the letters, so it is always 0. Put s_i = d_0+…+d_{i−1} for 1 ≤ i ≤ R; then d_R = −s_R. We follow the moves and place tiles in rows 1,…,R, which for the moment are unbounded to the right. At each time exactly the cells (i,p) with 0 ≤ p < f_i are covered, each once, and f_i ≡ s_i (mod m). At the beginning f_i = 0.

Consider a move with index j and put i = j+1. The condition on the letters means, with p = s_i:

* A_j: s_{i+h} = p for 0 ≤ h ≤ k;
* B_j: s_{i+h} = p for 0 ≤ h ≤ k−1 and s_{i+k} = p+1;
* A′_j: s_i = p and s_{i+h} = p+2h−1 for 1 ≤ h ≤ k;
* B′_j: s_{i+h} = p+2h for 0 ≤ h ≤ k.

Compare with the table of tiles: if P ≡ p (mod m), then in each of the rows i,…,i+k the first cell of the tile of the same type has a number ≡ s (mod m) for the value s of this row. Since m is odd, there are arbitrarily large P ≡ p (mod m) with the prescribed parity. Take P so large that in each of these rows the first cell of the tile has a number ≥ f. The number of cells between is a multiple of m; cover them by horizontal tiles. Then place the slanted tile. In each row its cells are consecutive, so the covered part is again an initial segment.

The numbers s increase by the number of cells of the tile in the row: by (1,2,…,2) in rows i,…,i+k for A and A′, by (2,…,2,1) for B and B′. So the letters change as follows. For A and A′: d_j by +1, d_{j+1} by +1, d_{j+k+1} by −2. For B and B′: d_j by +2, d_{j+k} by −1, d_{j+k+1} by −1. This is the table of moves. (For j+k+1 = R recall d_R = −s_R.)

At the end s_i = 2L_*+1+2(i−1) = 2L_*+2i−1. Let L ≡ L_* (mod m) be so large that 2L+2i−1 ≥ f_i for all i. Row i of D(R,L) has 2L+2i−1 ≡ f_i cells; cover its remaining cells by horizontal tiles. ∎

## 2. Charges in a background of zeros

In Sections 2–4 the positions run over all integers. A move with index j touches only the positions j,…,j+k+1.

**Lemma 2 (transport).** For every c ∈ Z/m the letters (d_j,…,d_{j+m}) = (x, 0^{2k}, y) can be changed into (x+c, 0^{2k}, y−c) by moves that touch only these letters.

*Proof.* Apply A_{j+k}; its k window letters d_{j+k+1},…,d_{j+2k} are 0. Now d_{j+k} = d_{j+k+1} = 1 and d_{j+m} = y−2. Apply B_j; its window is (0^{k−1}, 1) and its last letter is d_{j+k+1} = 1. The result is (x+2, 0^{2k}, y−2). Repeat this n times, where 2n ≡ c. ∎

**Configurations.** A *configuration* is a finite sequence ω = (q_1,c_1)…(q_n,c_n) with q_ν, c_ν ∈ Z/m; we say: charge c_ν in class q_ν. Charges may be 0. Let J = [a,b] be an interval of integers. A *realization of ω in J* is a word in which the letters at positions strictly between a and b are 0, except for the letters c_ν at positions x_ν ≡ q_ν (mod m), where a < x_1 < … < x_n < b. The letters at a, at b and outside J are arbitrary and will not change. *Moves inside J* are moves that touch only positions strictly between a and b.

**Lemma 3.** Two realizations of ω in J can be changed into each other by moves inside J. If b−a > nm, a realization exists.

*Proof.* Let y_n be the largest number < b in the class q_n, and for ν = n−1,…,1 let y_ν be the largest number < y_{ν+1} in the class q_ν. In every realization x_ν ≤ y_ν, by downward induction. By Lemma 2 we can move the last charge from x_n to x_n+m, x_n+2m, …, y_n, then the charge number n−1 from x_{n−1} to y_{n−1}, and so on; all letters in between are 0. So every realization can be changed into the one with x_ν = y_ν. Transport can be undone (use −c). Hence the first claim. Finally y_1 ≥ b−nm > a if b−a > nm. ∎

**Definition.** α ⇒ β means: there is a constant C such that in every interval J of length ≥ C both configurations have realizations, and every realization of α in J can be changed into every realization of β in J (with the same letters at a, b and outside) by moves inside J. By Lemma 3 it is enough to do this for one realization of α and one realization of β. We write α ⇔ β if α ⇒ β and β ⇒ α.

(i) ⇒ is reflexive and transitive.
(ii) If α ⇒ β, then γαδ ⇒ γβδ for all γ, δ. Proof: in a long interval put the charges of γ as far to the left and those of δ as far to the right as possible. Between them remains an interval of length at least |J| − (|γ|+|δ|)m. Realize α there and change it into β.
(iii) ⇒ is invariant under the shift (q,c) ↦ (q+1,c) of all classes, because the moves are invariant under translations.

**Lemma 4.** For all q, c, c′, j ∈ Z/m:

* (R1) (q,0) ⇔ ∅ and (q,c)(q,c′) ⇔ (q,c+c′);
* (R2) (j,1)(j+1,1)(j+k+1,−2) ⇔ ∅;
* (R3) (j+1,1)(j+2,2)…(j+k,2) ⇒ (j,1)(j+1,2)…(j+k,2)(j+k+1,−2);
* (R4) (j+1,2)(j+2,2)…(j+k,2) ⇒ (j,2)(j+1,2)…(j+k−1,2)(j+k,1)(j+k+1,−1).

*Proof.* (R1) A realization of (q,0) is a realization of ∅. For the second statement realize the two charges at distance m and use Lemma 2.
(R2) "∅ ⇒": apply A_x, x ≡ j, to zeros; (0, 0^k, 0) becomes (1, 1, 0^{k−1}, −2). "⇒ ∅": realize the charges (j,1)(j+1,1) at neighbouring positions z, z+1 with zeros at z−k,…,z−1, and apply B_{z−k}: (0, 0^{k−1}, 1, 1) becomes (2, 0^k, 0). Hence (j,1)(j+1,1) ⇒ (j−k,2), and j−k ≡ j+k+1. With (ii) and (R1): (j,1)(j+1,1)(j+k+1,−2) ⇒ (j+k+1,2)(j+k+1,−2) ⇔ ∅.
(R3) Realize the left side at consecutive positions x+1,…,x+k, x ≡ j, with zeros at x and x+k+1, and apply A′_x. (R4) The same with B′_x. ∎

(For k = 1 the left side of (R3) is (j+1,1) and the right side is (j,1)(j+1,2)(j+2,−2); the left side of (R4) is (j+1,2) and the right side is (j,2)(j+1,1)(j+2,−1).)

## 3. The group of charges is abelian

Let G be the set of configurations modulo ⇔, with concatenation as product. By (ii) and (R1) this is a group with unit ∅; the inverse of (q,c) is (q,−c). Let g_q be the class of (q,1). Then (q,c) is g_q^c, and g_q^m = 1. The relation ⇒ is well defined on G and compatible with multiplication from both sides. (R2) says

    (1)   g_q g_{q+1} = g_{q+k+1}²        for all q ∈ Z/m.

**Lemma 5.** g_q commutes with X_q = g_{q+1}² g_{q+2}² ⋯ g_{q+k}² and with Y_q = g_{q−k}² g_{q−k+1}² ⋯ g_{q−1}².

*Proof.* *X_q.* Write (R3) as U ⇒ V and put q = j+k+1. By (1),

    U g_q = (g_{j+1}g_{j+2})(g_{j+2}g_{j+3})⋯(g_{j+k}g_{j+k+1}) = g_{q+1}² ⋯ g_{q+k}² = X_q,
    V g_q = (g_j g_{j+1})(g_{j+1}g_{j+2})⋯(g_{j+k}g_{j+k+1}) · g_q^{−2} = g_q² X_q g_q^{−2}.

Hence X_q ⇒ g_q² X_q g_q^{−2}. Conjugate this with the powers of g_q²:

    X_q ⇒ g_q² X_q g_q^{−2} ⇒ g_q⁴ X_q g_q^{−4} ⇒ … ⇒ g_q^{2m} X_q g_q^{−2m} = X_q.

So all members of this chain are equal in G, and g_q² commutes with X_q. Since g_q = (g_q²)^{k+1}, so does g_q.

*Y_q.* Write (R4) as U′ ⇒ V′ and put q = j. By (1), and since j+k+1 ≡ j−k, j+2k ≡ j−1, j+2k+1 ≡ j,

    g_j U′ g_{j+k+1} = (g_j g_{j+1})(g_{j+1}g_{j+2})⋯(g_{j+k}g_{j+k+1}) = Y_j g_j²,
    g_j V′ g_{j+k+1} = g_j² (g_j g_{j+1})(g_{j+1}g_{j+2})⋯(g_{j+k−1}g_{j+k}) = g_j² Y_j.

Hence Y_j ⇒ g_j² Y_j g_j^{−2}, and we conclude as before. ∎

**Proposition 6.** There is z ∈ G with z^m = 1 that commutes with all g_q, and g_q = z^{2q} g_0 for all q ∈ Z/m. In particular G is abelian. If ω = (q_1,c_1)…(q_n,c_n) satisfies

    Σ c_ν ≡ 0   and   Σ q_ν c_ν ≡ 0   (mod m),

then ω ⇔ ∅.

*Proof.* Put u_n = g_{(k+1)n} for n ∈ Z/m, so g_q = u_{2q}. Then (1) and Lemma 5 become, for all n ∈ Z/m:

    (1′)  u_n u_{n+2} = u_{n+1}²;
    (2′)  u_n commutes with u_{n+2}² u_{n+4}² ⋯ u_{n+2k}²;
    (2″)  u_n commutes with u_{n+1}² u_{n+3}² ⋯ u_{n+2k−1}².

By (iii) the shift of the classes by k+1 induces an automorphism τ of G with τ(u_n) = u_{n+1} and τ^m = id. Let Ĝ be the semidirect product of G and a cyclic group ⟨t⟩ of order m with t g t^{−1} = τ(g). Put y_n = u_n t ∈ Ĝ. Then t y_n t^{−1} = y_{n+1} and u_r u_s = y_r t^{−1} y_s t^{−1} = y_r y_{s−1} t^{−2}.

(a) (1′) gives y_n y_{n+1} t^{−2} = y_{n+1} y_n t^{−2}. So y_n and y_{n+1} commute.

(b) u_r² = y_r y_{r−1} t^{−2}, and moving t^{−2} to the right lowers the indices by 2. Hence the product in (2′) is (y_{n+2}y_{n+1})^k t^{−2k} = y_{n+2}^k y_{n+1}^k t, because t^{−2k} = t^{1−m} = t. It commutes with u_n = y_n t^{−1}:

    y_n t^{−1} · y_{n+2}^k y_{n+1}^k t = y_n y_{n+1}^k y_n^k,      y_{n+2}^k y_{n+1}^k t · y_n t^{−1} = y_{n+2}^k y_{n+1}^{k+1}.

With (a) we get   (3)  y_n^{k+1} = y_{n+2}^k y_{n+1}.

(c) In the same way the product in (2″) is (y_{n+1}y_n)^k t^{−2k} = y_{n+1}^k y_n^k t, and

    y_n t^{−1} · y_{n+1}^k y_n^k t = y_n^{k+1} y_{n−1}^k,      y_{n+1}^k y_n^k t · y_n t^{−1} = y_{n+1}^k y_n^k y_{n+1}.

With (a) we get y_n y_{n−1}^k = y_{n+1}^{k+1}, that is (n → n+1)   (4)  y_{n+2}^{k+1} = y_{n+1} y_n^k.

(d) y_{n+1} commutes with y_{n+2}. So by (3) y_n^{k+1} commutes with y_{n+2}, and by (4) y_n^k = y_{n+1}^{−1} y_{n+2}^{k+1} commutes with y_{n+2}. Hence y_n commutes with y_{n+2}. Multiply (3) and (4) in the commutative group generated by y_n, y_{n+1}, y_{n+2}; the result is y_n y_{n+2} = y_{n+1}².

(e) So z = y_{n+1} y_n^{−1} does not depend on n. It commutes with every y_n, and t z t^{−1} = z. Moreover u_{n+1}u_n^{−1} = y_{n+1} t^{−1} t y_n^{−1} = z. So z ∈ G, z commutes with all u_n, u_n = z^n u_0, and z^m = u_m u_0^{−1} = 1. This gives g_q = u_{2q} = z^{2q} g_0. Finally ω = ∏ g_{q_ν}^{c_ν} = z^{2Σ q_ν c_ν} g_0^{Σ c_ν}, and z^m = g_0^m = 1. ∎

## 4. The other background

For a word d let d* be the word with the letters 2−d_i.

**Mirror rule.** If A_j, B_j, A′_j or B′_j changes d into e, then A′_j, B′_j, A_j or B_j, respectively, changes e* into d*.

Check. A_j: d = (x,0^k,y), e = (x+1,1,0^{k−1},y−2); e* = (1−x,1,2^{k−1},4−y), and A′_j gives (2−x,2^k,2−y) = d*. B_j: d = (x,0^{k−1},1,y), e = (x+2,0^k,y−1); e* = (−x,2^k,3−y), and B′_j gives (2−x,2^{k−1},1,2−y) = d*. A′_j: d = (x,1,2^{k−1},y), e = (x+1,2^k,y−2); e* = (1−x,0^k,4−y), and A_j gives (2−x,1,0^{k−1},2−y) = d*. B′_j: d = (x,2^k,y), e = (x+2,2^{k−1},1,y−1); e* = (−x,0^{k−1},1,3−y), and B_j gives (2−x,0^k,2−y) = d*. (Geometrically: read the tiling from right to left.)

**Lemma 7.** There is a constant C_2 = C_2(m) with the following property. Let J = [a,b], b−a ≥ C_2. Suppose that all letters strictly between a and b are 2, except for m consecutive letters, which are 0. Then moves inside J change these m letters into 2.

*Proof.* Let ω = (q,2)(q+1,2)…(q+m−1,2). Its charges have the sum 2m ≡ 0 and the first moment 2·(0+1+…+(m−1)) = m(m−1) ≡ 0. By Proposition 6, ∅ ⇒ ω; let C_2 be a constant for this relation (by (iii) it does not depend on q). Let e be the given word and d the word in which the m letters are replaced by 2. Inside J the word d* is 0…0 and e* is a realization of ω. So moves inside J change d* into e*. By the mirror rule, applied to this chain of moves in the reversed order, moves inside J change e** = e into d** = d. ∎

## 5. Moving an interface

**Proposition 8.** There is R_0 = R_0(m) such that for all R ≥ R_0 and all integers L_* with m | R(R+2L_*) the word (0,…,0) (positions 0,…,R) can be changed into (2L_*+1, 2^{R−1}, 1−2L_*−2R) by moves with indices 0 ≤ j ≤ R−k−1.

*Proof.* Let K = max(C_2, k+1). Let R ≥ K+m and let p be the largest multiple of m with p ≤ R−K. So p ≥ m and K ≤ R−p < K+m.

*Step 1: from (0,…,0) to the word w with d_0 = 2L_*, d_1 = … = d_{p−1} = 0, d_p = 1, d_{p+1} = … = d_{R−1} = 2, d_R = 1−2L_*−2R.* Consider the configuration

    ω = (0, 2L_*) (p,1) (p+1,2) … (R−1,2) (R, 1−2L_*−2R).

The sum of its charges is 2L_* + 1 + 2(R−1−p) + 1 − 2L_* − 2R = −2p ≡ 0. The first moment is

    p + [R(R−1) − p(p+1)] + R(1−2L_*−2R) = −p² − R(R+2L_*) ≡ 0   (mod m).

By Proposition 6, ∅ ⇒ ω. As a sequence of classes and charges, ω depends only on R−p ∈ [K,K+m), on R mod m and on L_* mod m. So only finitely many ω occur, and there is a common constant C_1. If R ≥ C_1, then moves inside [0,R] change (0,…,0) into a realization of ω in [0,R]. The first charge sits at a position ≡ 0 and the last one at a position ≡ R (mod m). By Lemma 2 transport the first one to the position 0 and the last one to the position R; all letters that are passed are 0. The other charges form a realization of (p,1)(p+1,2)…(R−1,2) in [0,R]. By Lemma 3 they can be moved to the positions p, p+1, …, R−1. This is w.

*Step 2: moving the interface by m.* Let p′ be a multiple of m with m ≤ p′ ≤ p. Suppose that d_l = 0 for 1 ≤ l < p′, d_{p′} = 1, d_l = 2 for p′ < l < R. Apply A′_{p′−1}, A′_{p′−2}, …, A′_{p′−m} in this order. We claim that before the move A′_{i−1} (i = p′, p′−1, …, p′−m+1) we have

    d_l = 0 (1 ≤ l < i),  d_i = 1,  d_l = 2 (i < l < R), except d_l = 0 for i+k < l ≤ p′+k.

This is true for i = p′. If it is true for i, then the move is possible, because d_i = 1 and d_{i+1} = … = d_{i+k−1} = 2. It changes d_i into 2, adds 1 to d_{i−1}, and changes d_{i+k} from 2 into 0. Here i+k ≤ p′+k ≤ R−1 because R−p′ ≥ K ≥ k+1. So the claim holds for i−1.

After the m moves, strictly between p′−m and R all letters are 2, except for the m consecutive letters 0 at the positions p′−k, …, p′+k. The letter at p′−m has been increased by 1. The interval J = [p′−m, R] has the length R−p′+m ≥ K+m ≥ C_2. By Lemma 7 the m letters can be changed into 2, with no other change.

If p′ > m, we have the same situation with p′−m instead of p′ and with the same letters d_0, d_R. If p′ = m, then d_1 = … = d_{R−1} = 2, and d_0 has been increased by 1.

*Step 3.* Start with w and apply Step 2 for p′ = p, p−m, …, m. The result is (2L_*+1, 2^{R−1}, 1−2L_*−2R). So R_0 = max(K+m, C_1) works. ∎

## 6. Proof of Theorem 1

*Only if.* If D(R,L) is the union of n copies of P_m with disjoint interiors, then nm = R(R+2L).

*If.* Take R_0 from Proposition 8. By Lemma 1 there is for every R ≥ R_0 and every residue class λ mod m with m | R(R+2λ) a number L(R,λ) such that D(R,L) is tiled for all L ≥ L(R,λ), L ≡ λ (mod m). It remains to make this bound uniform in R.

Let M = mR_0. Let L_0 be the maximum of the finitely many numbers L(R,λ) with R_0 ≤ R < R_0+M and m | R(R+2λ). This includes R = M, for which all classes λ are admissible, since m | M. Now let R ≥ R_0, L ≥ L_0 and m | R(R+2L). Write R = R_1 + hM with h ≥ 0 and R_0 ≤ R_1 < R_0+M. Horizontal cuts divide D(R,L), from top to bottom, into

    D(R_1, L)   and   D(M, L+R_1+(i−1)M),  i = 1,…,h.

The first one is tiled, because R_1(R_1+2L) ≡ R(R+2L) ≡ 0 (mod m) and L ≥ L_0. The others are tiled, because their short sides are ≥ L_0. ∎

## 7. Theorems 2 and 3, Corollary 4

**Theorem 2.** *Only if:* areas, nm = N². *If:* let r be the least positive integer with m | r². By prime factorization, m | N² if and only if r | N. Let N = rn and r⌊n/3⌋ ≥ max(R_0,L_0) (true for all large N). Put a = b = r⌊n/3⌋ and c = N−a−b ≥ a. For a point of T_N let x, y, w ≥ 0 be its distances from the left side, the bottom side and the right side, in units of the height of the unit triangle; then x+y+w = N. Divide T_N into

    {y ≤ a, w ≥ b},   {w ≤ b, x ≥ c},   {x ≤ c, y ≥ a}.

These sets cover T_N. If y ≤ a and w < b, then x > N−a−b = c. If y > a and x > c, then w < N−a−c = b. Their interiors are disjoint, since any two of them are separated by one of the lines w = b, x = c, y = a. The first set is the part y ≤ a of the triangle {w ≥ b} of side N−b, so it is a trapezoid of height a with the sides N−b and N−b−a = c, that is D(a,c). In the same way the others are D(b,a) and D(c,b). Their areas a(a+2c), b(b+2a), c(c+2b) are divisible by r², hence by m. By Theorem 1 they are tiled. ∎

**Theorem 3.** λP_m = D(λ,λk). Its area is mλ², and λk ≥ λ. So Theorem 1 applies for λ ≥ max(R_0,L_0). The number of tiles is λ²m/m = λ². ∎

**Corollary 4.** Write n = 2^{2f+ε}ν with ν odd, f ≥ 0, ε ∈ {0,1}. Then n j² = 2^ε · ν(2^f j)².

*ν ≥ 3.* Take m = ν and N = ν2^f j. Then m | N². If j ≥ N_0(ν), then N ≥ N_0(ν), and T_N is tiled by N²/ν = ν(2^f j)² copies of P_ν. If ε = 1, cut every copy along its axis of symmetry into two right trapezoids; they are congruent (by a reflection) and have four sides, since the short side k of P_ν is positive.

*ν = 1.* T_N with N = 2^f j is divided into N² unit triangles. If ε = 1, cut each of them along an altitude into two congruent right triangles.

In all cases we get exactly n j² pairwise congruent convex polygons with at most four sides. So one can take k_0(n) = N_0(ν) for ν ≥ 3 and k_0(n) = 1 for ν = 1. A convex polygon is an admissible piece in the definition of S, and S does not depend on the size of the triangle. Hence n j² ∈ S for j ≥ k_0(n). ∎

## 8. Comments

* **Where the hypotheses are used.** m odd: 2 is invertible mod m (Lemma 2, Lemma 5, Proposition 6), and the parity of P is free (Lemma 1). m need not be prime or squarefree. The case m = 9, N ≡ ±3 (mod 9) of Theorem 2 is contained in the proof (r = 3).
* **The statements are not trivial.** In lattice tilings the only obstruction for large sizes is the area, but for small sizes there are others (Section 9). For instance the condition m | N² does not suffice for m = 5 and N ≤ 25.
* **Both backgrounds are needed.** If only (R3) or only (R4) is imposed in addition to (1), the abstract group is larger. For m = 5 it has order 275 = 25·11 instead of 25.
* **Uniform thresholds.** Lemma 1 alone gives a bound for L that depends on R. The cutting argument in Section 6 is necessary for the statement "for all R ≥ R_0 and L ≥ L_0".
* **Theorems 1–3 do not assume that the tiles lie on the lattice** in the direction "only if", and none of the constructed tilings leaves the lattice.

## 9. Computer checks

They are not used in the proofs. At most two processes at low priority.

* **Search in the word model** (all words that can be reached from 0…0, for moves with indices 0 ≤ j ≤ R−k−1). By Lemma 1 a path gives tilings.

| m | R | classes L mod m for which the word of Lemma 1 is reached |
|---|---|---|
| 3 | 2,…,12 | exactly those with 3 dividing R(R+2L) |
| 5 | 3,…,7 | none |
| 5 | 8,…,11 | exactly those with 5 dividing R(R+2L) (R = 12: also) |
| 7 | 6,…,14 | none |
| 7 | 15, 16, 17 | all with 7 dividing R(R+2L) |
| 9 | 15,…,27 | none (complete list of reachable words; 71,273,718 words for R = 27) |

  So R_0(5) ≥ 8, R_0(7) ≥ 15 and R_0(9) ≥ 28 in Proposition 8. For m = 9 I have no computed positive example; there the claim rests on the proof.
* **Explicit tilings**, built from paths by the recipe of Lemma 1 and checked cell by cell: for m = 5 of D(8,51), D(9,43), D(10,25), D(10,26), D(10,27), D(10,33), D(10,29), D(11,27); for m = 3 of D(3,0), D(4,1), D(5,2). A program is in the appendix.
* **Exact cover by a SAT solver**, independent of the word model (lattice tilings). m = 3: T_N is tiled for N = 3, 6, …, 18. m = 5: no tiling of T_N for N = 5, 10, 15, 20, 25; a tiling of T_30 by 180 tiles exists. m = 5: no tiling of D(8,L) for L = 1, 6, 11, 16, of D(9,L) for L = 3, 8, 13, of D(10,L) for L = 3, 5, 8, 10, 12. So a lower bound on L is really needed.
* **Coset enumeration.** The abstract group with generators g_q, the relations g_q^m = 1, (1) and Lemma 5 has the order m² for m = 3, 5, 7, 9, 11, as in Proposition 6. For m = 5 with only one half of Lemma 5 the order is 275.
* **Words inside an interval.** m = 3, up to 12 interior positions: every word with sum 0 and first moment 0 can be created from zeros. m = 5, 9 to 11 interior positions: the block of m letters 2 can be created at every place, and the words that cannot be created become rare when the number of free zeros at the end grows.
* **Bookkeeping.** Lemma 2, the mirror rule, the two conserved numbers, the congruences of Step 1 and the moves of Step 2 of Proposition 8 were checked mechanically for m = 3, 5, 7, 9, 11, 13, 15, 21, 25, 27, 45 and many R, L.

## 10. Literature (searched after the proofs were written, 22 December 2026, 00:32–00:34 PT)

* **The statements are known as a conjecture.** T. Chow reports on MathOverflow (question 267095, answer of 2017) a talk of M. Reid (Duluth, July 2007). Reid showed that P_5 tiles T_N for all N ≥ 30 divisible by 5, and that λP_5 is tiled by copies of P_5 if and only if λ ≥ 11. He conjectured for all odd m that P_m tiles all sufficiently large equilateral triangles whose area is a multiple of the area of P_m, and all sufficiently large scaled copies of itself. These are Theorems 2 and 3. The answer says that Reid has not published these results.
* **A proof of a part is announced.** G. Sicherman's page "Tiling a Triangle with a Polyiamond" (sicherman.net/mtriangle, last revised 17 December 2026) says: in 2026 T. Chow used an artificial intelligence to prove that every straight polyiamond with an odd number of cells can tile a triangle. I found no text of this proof: not in the MathOverflow thread (version of 15 December 2026), not on arXiv (listings by author and by key words), not on Chow's home page. So I cannot say whether it covers all large N, scaled copies or trapezoids. As announced, it covers at least the existence of one tiled triangle for every odd m; this should be credited to Chow, with the page as the source. Theorems 2 and 3 should be credited to Reid as a conjecture. The source of the announcement should be found before the results are called new.
* **The word model is not new.** T. Sirgedas (Mathematics Stack Exchange, question 2215781) used the same states for m = 7: the number of covered cells in each row modulo 7, filled from left to right. He found by a search that 15 rows are the minimum for a tiled trapezoid; this agrees with the table in Section 9. I did not find the moves on difference words, the group of Section 3 or the interface argument.
* **m = 7.** According to Sicherman's page, C. Cain (November 2026) tiled all triangles T_N with 7 | N and N ≥ 252.
* **Fixed height.** Z. He, "Odd trapezoid tiles: triangular counts and entropy, hexagon tests, and fixed-height thresholds" (Zenodo 25121320, preprint): for fixed R the tiled L in a residue class are all L from some bound on, or none, and the bound can be found by a finite search. Existence for general m is explicitly left open there.
* **Congruent dissections (the set S).** Known before: 5j² and 10j² for all j (M. Patrakeev, Amer. Math. Monthly 124 (2017), with pieces that are not connected), 15 and 30 pieces (P. Guzenko), the dissections into congruent triangles of M. Laczkovich and M. Beeson, and 5j² convex quadrilaterals for j ≥ 6 (from T_N for m = 5). Corollary 4 for general n follows from Reid's conjecture as in Section 7. I did not find it stated.
* No page of this project was opened or shown in the search results.

## Appendix: program (Python, standard library only, about 10 seconds)

It searches a path of words, builds the tiling of Lemma 1 and checks that every cell is covered exactly once. Output:

    3 3 0 D(3,0): 3 tiles
    3 4 1 D(4,1): 8 tiles
    5 7 4 no word path
    5 8 1 D(8,51): 176 tiles
    5 9 3 D(9,43): 171 tiles
    5 10 0 D(10,25): 120 tiles

```python
def moves(d, m, k):                       # all moves of Section 1 on the word d (a tuple)
    for j in range(len(d)-k-1):
        x, w, y = d[j], d[j+1:j+k+1], d[j+k+1]
        for t, old, a, new, b in (("A", (0,)*k, 1, (1,)+(0,)*(k-1), 2), ("B", (0,)*(k-1)+(1,), 2, (0,)*k, 1),
                                  ("A'", (1,)+(2,)*(k-1), 1, (2,)*k, 2), ("B'", (2,)*k, 2, (2,)*(k-1)+(1,), 1)):
            if w == old: yield t, j, d[:j]+((x+a)%m,)+new+((y-b)%m,)+d[j+k+2:]

def path(m, R, L):                        # breadth-first search from 0...0 to the target word
    k, s = (m-1)//2, (0,)*(R+1); e = ((2*L+1)%m,)+(2,)*(R-1)+((1-2*L-2*R)%m,); par = {s: None}; q = [s]
    for d in q:
        if d == e: break
        for t, j, n in moves(d, m, k):
            if n not in par: par[n] = (d, t, j); q.append(n)
    else: return None
    r = []
    while par[e]: e, t, j = par[e]; r.append((t, j))
    return r[::-1]

def tiling(m, R, L, mv):                  # Lemma 1: from the moves to a tiling of D(R,L)
    k, f, T = (m-1)//2, [0]*R, []
    def fill(i, p):
        assert p >= f[i] and (p-f[i]) % m == 0
        T.extend([(i, q) for q in range(a, a+m)] for a in range(f[i], p, m)); f[i] = p
    for t, j in mv:
        h = range(k+1)
        rows = {"A": [(0, 1-(i == 0)) for i in h], "B": [(int(i == k), 1) for i in h],
                "A'": [(2*i-(i > 0), 2*i) for i in h], "B'": [(2*i, 2*i+1-(i == k)) for i in h]}[t]   # first and last cell minus P
        P = max(0, *(f[j+i]-a for i, (a, b) in enumerate(rows)))
        while P % 2 != (t == "B'") or any((P+a-f[j+i]) % m for i, (a, b) in enumerate(rows)): P += 1
        for i, (a, b) in enumerate(rows): fill(j+i, P+a); f[j+i] = P+b+1
        T.append([(j+i, P+c) for i, (a, b) in enumerate(rows) for c in range(a, b+1)])
    while any(2*L+2*i+1 < f[i] for i in range(R)): L += m
    for i in range(R): fill(i, 2*L+2*i+1)
    cells = sorted(c for t in T for c in t)
    assert cells == [(i, p) for i in range(R) for p in range(2*L+2*i+1)] and all(len(t) == m for t in T)
    return L, len(T)

for m, R, L in ((3, 3, 0), (3, 4, 1), (5, 7, 4), (5, 8, 1), (5, 9, 3), (5, 10, 0)):
    mv = path(m, R, L); print(m, R, L % m, "no word path" if mv is None else "D(%d,%d): %d tiles" % ((R,)+tiling(m, R, L, mv)))
```
