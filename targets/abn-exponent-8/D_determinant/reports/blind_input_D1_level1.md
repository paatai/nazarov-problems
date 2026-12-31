Curated by Paata Ivanisvili

# Statement for a blind reconstruction (level 1): determinants of time-frequency operators

Notation. S, T: finite unions of bounded intervals; |S| = Lebesgue measure. PW_T = {F in L^2(R): the Fourier transform of F vanishes outside T}, Q_T = the orthogonal projection onto PW_T, P_S = multiplication by the indicator of S, D(S,T) = -log det(1-P_S Q_T P_S) (the operator is trace class, 0 <= P_S Q_T P_S < 1). tT = {t w: w in T}. So D(S,T) = D(T,S) and D(lS,T) = D(S,lT).

**Theorem 1.** Let S, T be finite unions and J an interval with |J| = |S|. Then D(S,tT) <= D(J,tT)+o(t^2) for t -> infinity.

**Corollary.** D(S,tT) <= (pi^2/8)(|S||T|t)^2+o(t^2).

**Facts that may be quoted without proof.** For a finite union S let ||F||_S = (int over R minus S of |F|^2)^{1/2}; S_s = S+[-s,s]. For F in PW_{tT}, T = T_1 u ... u T_N, write F = F_1+...+F_N with F_j in PW_{tT_j}, bold F(w) = (F_1(w),...,F_N(w)), e = (1,...,1), and for w in C, V in C^N: |V|_{s,w} = min{||F||_{S_s}: F in PW_{tT}, bold F(w) = V}.
(F1) For two intervals J, J' with |J||J'| = n: D(J,J') = (pi n)^2/8+O(log(2+n)).
(F2) ||F||_{L^2(R)}, ||F||_infinity <= e^{Ct}||F||_S and |F| <= Ct||F||_S on R minus S, for all F in PW_{tT}.
(F3) (Reflection theorem.) Let c be real, S^r = 2c-S and S^r n (-infinity,c) contained in S. For F in PW_{tT} let G(w) = conj F(2c-conj w) (an element of PW_{tT}). Then for every small s_0 and every sequence t -> infinity there are s = s(t) in [s_0,2s_0] and a subsequence such that |bold G(w)|_{s,w} <= e^{o(t)}||F||_{S_s} for all F in PW_{tT} and all w with Re w <= c, |w| <= R. The set of the s in [s_0,2s_0] that are NOT admissible here can be taken of measure <= eta s_0, for every given eta > 0.
(F4) (Gluing.) The norms |.|_{s,w} define a metric of semipositive curvature on the trivial bundle C x C^N; so the L^2 theorem for the d-bar equation (Hoermander, Demailly) may be used with this metric. All norms |.|_{s,w} are equicontinuous in w on the exponential scale: |V|_{s,w'} <= t^C exp(C t |w-w'|^{1/2})|V|_{s,w} for |w-w'| small.

**Task.** Prove Theorem 1 and the Corollary, or find a counterexample or the exact place where a proof fails. Say which of the facts F1-F4 you use. (You may prove a weaker statement first.)
