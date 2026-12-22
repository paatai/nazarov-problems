Curated by Paata Ivanisvili

# Second check of the optional additions O1, O2, O3 (paper audit 1, Section 3)

22 December 2026, PT. The first check is paper audit 1, which proposed the additions. This is a complete check of the proofs by the merger (the author of the paper's text). Result: **all three are correct and are in the final version**, O3 in a more precise wording.

## O1. All (s,s)-accretive systems are buffered

*Statement in the paper* (after Theorem 5): "A buffer does not help here: by Hardy's inequality [HN, Remark 2.11] all (s,s)-accretive systems are buffered."

*Source.* Opened: arXiv:1206.0907v2, Remark 2.11, p. 4. The inequality printed there is: the norm in L^u(3Q \ Q) of the function x -> int_Q |f(y)| |x-y|^{-d} dy is at most C times the norm of f in L^u(Q), for **every** u in (1, infinity). The restriction to the subduality case in that remark concerns only its application to the systems with u = q'.

*Proof of the inequality* (for completeness). Let a in (0,1) and let delta(x) be the distance from x to the boundary of Q. For x in 3Q \ Q we have int_Q |x-y|^{-d} delta(y)^{-a} dy <= C delta(x)^{-a}: the part with |x-y| <= 4 delta(x) is at most C delta(x)^{-d} times the integral of delta^{-a} over a set of diameter C delta(x) near the boundary, that is C delta(x)^{-a}; the part with |x-y| of size 2^k delta(x) gives C 2^{-ka} delta(x)^{-a}. The same estimate holds with the two sides exchanged. Schur's test with the weight delta^{-a} and a < min(1/u, 1/u') gives the bound in L^u.

*Application.* Let b_Q be a function of an (s,s)-system. For x in 2Q \ Q we have |T b_Q(x)| <= C_K int_Q |b_Q(y)| |x-y|^{-d} dy, so the norm of T b_Q in L^s(2Q \ Q) is at most C ||b_Q||_{L^s} <= C |Q|^{1/s}. Together with the testing condition on Q this is the buffered condition. The argument needs only u <= p for a (p,u)-system, and it holds for every cube, dyadic or not. **Correct.** Consequence: in Theorem A the dual exponents (p,q'), (q,p') cannot be replaced by (s,s), (s,s) with s < 2, with or without a buffer.

## O2. Dimension of the dyadic theorem

*Statement in the paper* (Section 1.3): the theorem of Auscher, Hofmann, Muscalu, Tao and Thiele, "which they write down in dimension one".

*Source.* Opened: arXiv:math/0108138v4. Introduction: "Since this is an expository article, we shall simplify matters and only work in one dimension"; Section 2.1 works with dyadic intervals; Theorem 6.8 is stated for them. The remark on general exponents p, q and on the dual exponents is directly after the proof. **Correct.**

## O3. A stronger testing condition on Q

*Statement in the paper* (after Theorem 2): "The proof of Theorem 2 gives more: for every u < infinity one can also achieve that int_Q |T b^1_Q|^u + int_Q |T^* b^2_Q|^u <= C|Q|, where C depends on d, p, q and u. So a stronger testing condition on Q does not replace the buffer."

*Check.* Let u >= max{p',q'} be a fixed finite number (for smaller u the statement follows from Hoelder's inequality). It is chosen before all other parameters.

1. **Dyadic cubes, p, q < 2 (Section 6).** For Q in the family of the dyadic cubes Q of side at least 2^{-n_*} in Q_0 the proof gives |T f^1_Q| <= C on Q \ X_Q, |T f^1_Q| <= CG on X_Q and |X_Q| <= C 2^{n_*-m_*}|Q|. These three facts do not depend on u. The number u is used only in the second condition of (6.1), G^u 2^{n_*-m_*} <= 1. It can be satisfied for every finite u, because m_* is chosen after G and n_*; no earlier choice depends on m_*, and the later choices (arcs, J) are made for given m_*. So the integral of |T f^1_Q|^u over Q is at most C|Q| + C G^u 2^{n_*-m_*}|Q| <= C|Q|, with C depending also on u. The same holds for T^* f^2_Q. The normalizing factors are 1 + o(1).
   For smaller dyadic cubes, and for those that do not meet Q_0, b_Q is the indicator function and |T b_Q| + |T^* b_Q| <= C on Q. For dyadic cubes that contain Q_0 properly, T b_Q = T^* b_Q = 0.
2. **Dyadic cubes, all p, q (Section 7).** The claim in Section 7.4 has the same form, with the same sets X_Q; the new terms on the balls of the exchange arcs cancel in Z f^1_Q and do not occur in Z^* f^2_Q; the values a_J, a'_J on these balls change S f^1_Q and S^* f^2_Q by o(1). The end of the proof is the one of Section 6. So 1 applies.
3. **All cubes, p, q < 2 (Section 8).** Here |X_Q| <= C|Q|/M_0 (Lemma 8.3) and M_0 = C_4 G^u by (8.11). M_0 is chosen after G and before the scales, so every finite u is allowed; Lemmas 8.1, 8.2 and 8.3 hold for every M_0 >= 1. The integral of |T f^1_Q|^u over Q is at most C|Q| + C G^u |Q|/M_0 <= C|Q|. For cubes of side less than M_0 2^{-n_*} again |T b_Q| + |T^* b_Q| <= C on Q.
4. **The norm of T.** The lower bound (L-C)/sqrt 2 uses only Lemma 4.2(b) and Lemma 5.4(b) and does not depend on u; the constants C there do not depend on u either.
5. The kernel bounds (1.6) do not involve u.

**Correct.** u = infinity is not claimed: on X_Q the functions are only bounded by CG.

*Change of wording against the proposal.* Audit 1 wrote "u = max{p',q'}, or any larger number". The paper now says in Section 6.1 "let u >= max{p',q'} be a fixed number, for instance u = max{p',q'}. From now on the constants C may depend also on u", because Table 3 says that all constants depend only on its first line; and in Section 8.4 "Let u be as in Section 6.1".
