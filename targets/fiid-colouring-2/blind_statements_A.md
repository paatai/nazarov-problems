Curated by Paata Ivanisvili

# Statements only: factor-of-iid colourings of the 7-regular and the 10-regular tree (N193)

## Definitions

T_d is the d-regular tree with vertex set V, Aut(T_d) its automorphism group, omega=(omega_v)_{v in V} independent labels, uniform on [0,1]. An *FIID k-colouring* of T_d is a measurable map phi from an Aut(T_d)-invariant measurable set of labellings of probability one to {1,...,k}^V such that phi(gamma omega)=gamma phi(omega) for all gamma in Aut(T_d), and such that adjacent vertices always get different colours. chi(d) is the least k for which T_d has an FIID k-colouring. For a group Gamma that acts simply transitively on V by automorphisms, chi^Gamma(d) is the same number for maps that are only Gamma-equivariant.

## Theorem 1 (main claim)

chi(7)=4 and chi(10)=5. The same holds for chi^Gamma(7) and chi^Gamma(10), for every group Gamma as above. In particular the Schreier graph of the Bernoulli shift of the free group F_5 on (K,kappa)^{F_5}, with respect to the free generators, has measurable chromatic number 5 for every standard probability space (K,kappa) that is not one atom; the same is true for the approximate measurable chromatic number.

Known and to be used without proof: if T_d has a Gamma-FIID k-colouring, or only approximate ones, then k(1-1/k)^{d/2} >= 1. Any two Bernoulli shifts of F_n, n>=2, over nontrivial base spaces are factors of each other.

## Theorem 2 (criterion)

*The random set I.* Let d>=3, J>=1, and let c_1,...,c_J be numbers in [1,d+1]. Put pi_n(i)=min(1,max(0,c_n-i)). Every vertex has independent uniform variables Y_{v,1},...,Y_{v,J} (functions of omega_v). Let A_0=V. In round n=1,...,J a vertex v in A_{n-1} is *activated* if Y_{v,n} < c_n - (number of neighbours of v in A_{n-1}). Let R_n be the set of the activated vertices, I_n the set of the v in R_n without neighbour in R_n, and A_n the set of the v in A_{n-1}\R_n without neighbour in I_n. Let I be the union of I_1,...,I_J and F=V\I. (I is an independent set.)

*Numbers.* p_0(d)=1, p_0(i)=0 for 1<=i<d; P_n=sum_i p_n(i), l_n(i)=p_{n-1}(i)/P_{n-1} (sums over 1<=i<=d), and for n=1,...,J

    alpha_n = sum_i l_n(i) pi_n(i),            gamma_n = sum_i l_n(i) pi_n(i) (1-alpha_n)^{i-1},
    beta_n = alpha_n - gamma_n,                sigma_n = sum_i l_n(i) (1-pi_n(i)) (1-gamma_n)^{i-1},
    delta_n = 1 - alpha_n - sigma_n,
    p_n(k) = sum_{i>=k} p_{n-1}(i) (1-pi_n(i)) C(i-1,k-1) sigma_n^{k-1} (beta_n+delta_n)^{i-k}.

We assume that all sigma_n are positive (then all P_n are positive).

*Polynomials.* The set of classes is K={a_n,b_n,c_n,d_n : 1<=n<=J} u {L}. (The class a_n should not be confused with a number.) For y in [0,1]^K and numbers phi_n in [0,1] put

    e_n = delta_n y_{a_n} + beta_n y_{b_n},    h_n = 1 - phi_n + phi_n y_{d_n},
    W_0(i) = p_0(i),   W_n(k) = sum_{i>=k} W_{n-1}(i) (1-pi_n(i)) C(i-1,k-1) sigma_n^{k-1} e_n^{i-k},
    s_n = sigma_n h_n + e_n,   m_n = sigma_n h_n + delta_n y_{a_n},   z_n = alpha_n y_{c_n},
    B_J(i) = y_L^i,
    B_{n-1}(i) = pi_n(i) [ (m_n+z_n)^i - m_n^i ]
                 + (1-pi_n(i)) [ (s_n+gamma_n)^i - s_n^i + sum_{k=0}^i C(i,k) sigma_n^k e_n^{i-k} B_n(k) ]   (0<=i<=d),

    H_{a_n}(y) = sum_i W_{n-1}(i) (1-pi_n(i)) [ (s_n+gamma_n)^{i-1} - s_n^{i-1} ],
    H_{b_n}(y) = sum_i W_{n-1}(i) pi_n(i) [ (m_n+z_n)^{i-1} - m_n^{i-1} ],
    H_{c_n}(y) = sum_i W_{n-1}(i) pi_n(i) (m_n+z_n)^{i-1},
    H_{d_n}(y) = sum_i W_n(i) B_n(i-1),        H_L(y) = sum_i W_J(i) y_L^{i-1}.

At y=1 the numbers phi_n play no role; put phi_n = H_{d_n}(1)/P_n. Classes kappa with H_kappa(1)=0 are removed. Let Phi_kappa(y)=H_kappa(y)/H_kappa(1).

*The map G.* Let q>=3. For x in [0,1]^K and 0<=t<1 let r=(1-t)^3 and

    G_kappa(x,t) = (1-t) sum_{j=2}^q (-1)^j (j-1) C(q,j) Phi_kappa(y^{(j)}),    y^{(j)}_lambda = r (1 - (j/q)(1-x_lambda)).

*Claim.* (a) G maps [0,1]^K x [0,1) to [0,1]^K and is nondecreasing in x. So for every t there is a largest solution x(t) of x=G(x,t) in [0,1]^K. (b) Suppose that for every t in [0,1) there is a vector v with positive components and

    (C)     sum_lambda (dG_kappa/dx_lambda)(x(t),t) v_lambda < v_kappa      for all kappa.

Then there is a measurable Aut(T_d)-equivariant map that assigns to almost every labelling a proper q-colouring of the graph induced by T_d on F. Consequently T_d has an FIID (q+1)-colouring.

## Proposition 3 (two explicit cases)

Condition (C) holds for J=100 in the two cases d=7, q=3 and d=10, q=4, with the following thresholds 1000 c_1,...,1000 c_100.

d=7:
7010 5188 4654 4218 4051 3828 3484 3266 3148 3082 3043 3018 3002 2872 2679 2506 2378 2286 2221 2174 2140 2114 2095 2080 2067 2058 2050 2043 2038 2033 2030 2026 2023 2021 2019 2017 2015 2014 2013 2012 2010 2010 2009 2008 2008 2007 2006 2006 2006 2005 2005 2004 2004 2004 2003 2004 2003 2003 2002 2003 2002 2002 2002 2002 2002 2002 2002 2001 2002 2001 2001 2001 2002 2001 2001 2001 2001 2001 2001 2001 1990 2001 2001 1988 2001 1998 2001 1999 2001 1993 2001 1979 2001 1961 1985 2001 1958 1979 2001 1946

d=10:
10010 7240 6246 5570 5117 4698 4291 4095 4003 3666 3381 3215 3122 3068 3034 3013 2968 2808 2621 2464 2349 2267 2208 2165 2133 2110 2091 2077 2065 2056 2048 2042 2037 2032 2029 2026 2023 2020 2019 2016 2015 2014 2012 2012 2010 2010 2008 2008 2008 2006 2007 2005 2006 2005 2004 2005 2004 2003 2004 2003 2003 2003 2003 2002 2002 2002 2002 2002 2002 2002 2001 2002 2001 2002 2001 2001 2001 2001 2001 2001 2001 2001 2001 2001 2001 1987 2001 2001 1977 2001 1981 2001 1978 2001 1967 1995 2001 1975 1999 2001
