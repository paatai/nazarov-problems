Curated by Paata Ivanisvili

# N129: statements for a blind reconstruction (fourth text of constructor C). No proofs, no hints.

Notation. For real numbers lambda_1..lambda_n (different, if nothing else is said) H = span{e^{i lambda_jx}}. All coefficients may be complex.

S1. Let D > 0, let K be a finite set of k different real numbers in (-D/2,D/2) with K = -K, N >= 1, and Lambda = K+D{-(N-1)/2,-(N-3)/2,...,(N-1)/2} (kN numbers). Every p in H_Lambda, p not 0, has at most kN-1 different zeros in every open interval of length 2 pi/D.

S2. Let Lambda be as in S1 and D|I| < 2 pi for a bounded interval I, n = kN >= 2. Then sup_I|p| <= (4|I|/|E|)^{n-1}sup_E|p| for all p in H_Lambda and all measurable E in I, |E| > 0.
    (Allowed: the audited theorem of line P: if a symmetric list Lambda = -Lambda is disconjugate - every real function q not 0 in H_Lambda has at most n-1 zeros with multiplicities - on an open interval longer than |I|, then the inequality holds for Lambda, I and all E.)

S3. Let D > 0, 0 < eps < D, and let Lambda consist of n consecutive elements of D Z u (D Z+eps). Every p in H_Lambda, p not 0, has at most n-1 complex zeros, with multiplicities, in every closed vertical strip of width 2 pi/D.

S4. Let Lambda be as in S3 and let W_1..W_n be complex numbers with Im W_i in {0, 2 pi/D}. Then |det(e^{lambda_jW_i})| >= |det(e^{lambda_jRe W_i})|.

S5. Let p be a sum of n = m+1 exponentials e^{i lambda x}, lambda real. Allowed: sup_I|p| <= (9|I|/|E|)^m exp((1/|E|)int_E log|p|) for all bounded intervals I and measurable E in I, |E| > 0. Then |grad(P_Y*log|p|)(X)| <= 2.71m/Y for all real X and Y > 0 (P_Y*log|p| the Poisson integral in the upper half plane at the point X+iY).

S6. Let p be of order m >= 1, e real, and V = sup over b <= a < e, p(b) not 0, of log|p(b)| - int log|p| dw_{[a,e]} - m log((e-b)/(e-a)), w_{[a,e]} the arcsine law of [a,e]. If V >= m log 4 and the supremum is attained at (a,b), then -(log|p|)'(b) >= m/(e-b).
