Curated by Paata Ivanisvili

# Blind statements L (setting and claims only)

## Setting
For 0<a<1/2 let C_a={(1-a)sum_{j>=0}w_j a^j : w_j in {0,1}}, d_a=log2/log(1/a), and let mu_a be the law of (1-a)sum_{j>=0}w_j a^j for independent fair bits w_j. Leb is Lebesgue measure on R. A PV number is a rational integer >=2 or a Pisot number (a real algebraic integer >1 all of whose other conjugates have modulus <1). Allowed inputs: published literature, and Theorem E of the N190 sheet: *if a,b in (0,1/2) are algebraic, d_a+d_b>1 and log b/log a ∉ Q, then mu_a*mu_b is absolutely continuous.*
For coprime integers p,q>=1 and 0<t<1 with a=t^p<1/2, b=t^q<1/2, put r=t^{pq} and let N_n be the number of distinct reals of the form sum_{k<n} r^k (x_k+y_k), x_k in {(1-a)sum_{i<q}e_i a^i : e in {0,1}^q}, y_k in {(1-b)sum_{i<p}f_i b^i : f in {0,1}^p}.

## Claims
**Theorem 1.** If p,q>=1 are coprime and 2^{-(p+q)}<=t^{pq}<1/(2^{p+q}-1), then a=t^p and b=t^q lie in (0,1/2), d_a+d_b>=1 (strictly if t^{pq}>2^{-(p+q)}), and Leb(C_a+C_b)=0.
**Remark 1.1.** If moreover t is transcendental, then N_n=(2^{p+q}-1)^n for all n.
**Lemma 2.** N_{n+m}<=N_nN_m, and if N_n<r^{-n} for some n>=1 then Leb(C_a+C_b)=0.
**Theorem 3.** Leb(C_a+C_b)=0, d_a+d_b>1 and (2^{p+q}-1)r>1 for each of the following pairs (a,b)=(theta^{-p},theta^{-q}):
(i) (p,q)=(1,2), theta=(3+sqrt5)/2 (d_a+d_b=1.0803); (ii) (p,q)=(1,2), theta the real root >1 of x^3-2x^2-x-1 (theta=2.54682, d_a+d_b=1.1122); (iii) (p,q)=(3,4), theta the real root of x^3-x^2-1 (theta=1.46557, d_a+d_b=1.0578); (iv) (p,q)=(2,5), theta=(1+sqrt5)/2 (d_a+d_b=1.0083).
Claimed exact values: (i) N_4=2145; (ii) N_6=71873; (iii) N_3=832499; (iv) N_2=12249.
**Lemma 5.** If alpha,beta are PV numbers with log beta/log alpha=q/p, p,q>=1 coprime, then there is a PV number theta with alpha=theta^p and beta=theta^q.
**Proposition 4.** Let eta>0, c>0 and let Q ⊂ (0,1/2)^2 be compact with d_a+d_b>=1+eta and min(a,b)>=c on Q. Let NN be the set of pairs in Q of the form (t^p,t^q), p,q coprime, that satisfy the hypothesis of Theorem 1 or have t=1/theta with theta a PV number. Then NN is contained in the union of finitely many curves b=a^{q/p}; every limit of a sequence in NN has rational log b/log a; NN is nowhere dense in Q.
**Proposition 6.** Let 0<a,b<1/2, log b/log a ∉ Q, d_a+d_b>1, and c>0. Then there is T_0 such that for all real T>=T_0 the set T(C_a+C_b)+Z meets every interval of length c.
