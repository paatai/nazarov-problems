# Curated by Paata Ivanisvili
# Own check of every inequality between the constants of P3 that the proof uses (as read by the auditor), with 80 digits,
# (equalities are allowed: relative tolerance 1e-60) for several values of beta, of the constant A of (N) and of the unknown absolute constant C_6 of Lemma 2.  q is huge, so logs are used for e^q.
from mpmath import mp, mpf, log, exp, sqrt, ceil, e, pi
mp.dps = 80
print("Curated by Paata Ivanisvili")
tot = 0; fails = []
for A in map(mpf, ('2', '4', '316', '1e6')):
  for C6 in map(mpf, ('0.3', '5', '100')):
    for b in map(mpf, ('0.999', '0.5', '0.1', '0.01', '0.0001')):
        C0, C1 = log(2*A), log(32*A); C2 = C1 + 4; C3 = C1 + C2 + 1
        r = b**2/1152; s0 = b/(32*C2); k = s0/8; H = 2**21/k**2
        C4 = max(4*C0, 8*log(8/s0)); N0 = 16*C2*C4/b; D = 240*C1*(1+C4)/b; D1 = 60*C3*D
        q = max(ceil(4 + log(C3*H*D)), 3 + ceil(C6/(exp(k/16)-1)))
        K = 800*H*D*C3**2*(C2+1)**2/r
        C5 = 2**18 + 8*exp(2*q)*H*D1 + 32; c = 1/(40*C5)
        R0 = min(b/(8*K*exp(q)), r*b**2/(2**17*C3**2)); rho = min(mpf(1)/8, R0/5); x = c**(1+N0)*rho/2
        # smallest n for (n1)-(n4), from a crude sufficient condition, then verified
        n = mpf(2)
        def okn(n):
            return (k/16 >= 2*exp(-7*n) and K*n*exp(-7*n) <= 1 and 2*n*((6+2*log(2*H*n))*exp(2*b*n)+1) <= exp(3*b*n)
                    and 30*n**2 <= exp(b*n/2))
        while not okn(n): n *= mpf('1.3')
        T = {
         'r<=1/16, 1-8r>=1/2': r <= mpf(1)/16 and 1-8*r >= 0.5,
         'q>=4 and kernel norm e^{k/16}<=2': q >= 4 and 1+C6/(q-3) <= exp(k/16) and exp(k/16) <= 2,
         '(2.1) H>=2^21, 2*827^2<H, 16e*19<=827': H >= 2**21 and 2*827**2 < H and 16*e*19 <= 827,
         '(3.1) K>=2H(C2+1)^2/r': K >= 2*H*(C2+1)**2/r,
         '(3.1) exponent': 2*(C2+1) >= 2*(log(32*A)+4) + 2 and k/16 <= 1,
         'Lemma3(iii) set>=1/2': 1-4*r-2*rho >= 0.5,
         '4(a) n1': 1-exp(-k/8) >= k/16,
         '4(b)': H*C3**2*D/K <= r/800 and C1+k*C2/4 <= C3,
         '4(c) penalty': 16**2*exp(-2*q)/(8*H)*4/(3*k)*256 <= 1,
         '4(c) tails': 6*C3/(r*K) <= mpf(1)/16 and 12*C3/(r*K) <= 0.25 and C3 + 3*k*C2/4 <= 2*C3,
         '4(c) third part': 8*C3/K + r/800 <= r/8,
         '4(c) second part': 8*exp(2*q)*H*D1 + 32 <= C5,
         '4(d) l>=2': D1/(8*D) >= e**2 and D1/(C3*D) >= e**2,
         '4(d) sizes': D1 >= 60 and k/4*1/D1 <= mpf(1)/60 and D >= 2,
         '4(d) |F(s)|>=half': 60*(1-mpf(3)/16-mpf(1)/60) >= log(2),
         '4(d) beta': 2*log(2) + 60*(mpf(1)/60 - mpf(13)/16 + mpf(1)/2) <= 0,
         '4(d) b<=A/32': 2*log(2) <= mpf(60)/32,
         '4(d) (5.4)': 22*C3*D*H/2**14 <= exp(q-2) and 8*e <= 22*C3,
         '4(d) tails': 48*C3**2*H*D/(2**18*r*K) <= mpf(1)/32 and 48*H*C3**2*D/(2**18*r*K) <= 0.25,
         '4(d) parts 2,3': 2**18+32 <= C5 and r/800*(1+mpf(2)**-13) <= r/8,
         '5(i)': 2*s0*C2 <= b/16*(1+mpf(10)**-60), '5(ii)': C2*C4/N0 <= b/16*(1+mpf(10)**-60),
         '5(iii)': (1+C4)*(2/(1-1/e)**2*C1 + 4*C0/(1-1/e) + 1/(1-1/e))/D <= b/16,
         '6 good': C4 >= 4*C0 and C4 >= 4 and (8/s0)*exp(-C4/4) <= s0/8*(1+mpf(10)**-60),
         '6 bad': k/s0 <= mpf(1)/8 and D >= C4/2,
         '6 intervals': (r/8)/(1-exp(-(q-1))) <= r,
         '7': K*exp(q)*R0/2 <= b/16*(1+mpf(10)**-60) and 16*C1*sqrt(2*R0/r) <= b/16 and 48*C3*R0/r <= b/16 and 48*R0/r <= 0.25 and 32*R0 < r/2 and rho < R0/4,
         '8 ends': 6*sqrt(8*r) <= b/2*(1+mpf(10)**-60),
         'x<=1/4': x <= 0.25 and x <= rho,
        }
        tot += len(T); bad = [a for a, v in T.items() if not v]
        if bad: fails.append((A, C6, b, bad))
        if A == 316: print(f"A=316 C6={mp.nstr(C6,3)} beta={mp.nstr(b,4)}: n(beta)~{mp.nstr(n,4)}, beta*n/log(e/beta)={mp.nstr(b*n/log(e/b),4)}, "
              f"log(1/x)={mp.nstr(-log(x),5)}, beta^2 log(1/x)/log(e/beta)={mp.nstr(-log(x)*b**2/log(e/b),4)}")
print("inequalities checked:", tot, " failures:", fails)
