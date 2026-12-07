# Blind check of the closed-form algebra (items 1, 2): random positive constants,
# compare Lemma 8.3 o Lemma 8.2 o Lemma 7.1 with the closed form of Thm 1.3(ii),
# and the K_3 reductions of Section 9.  Single-threaded, standard library only.
import random, math
random.seed(1)
worst = {}
def upd(k, r):
    worst[k] = max(worst.get(k, -1e300), r)
for trial in range(20000):
    p = 2 + 10**random.uniform(-3, 1.5)
    pp = p/(p-1); s = p/(p-2)
    B1, B3, B5 = [10**random.uniform(-6, 6) for _ in range(3)]
    Lam = B1**(1/p) + p*(p-1)*B3**(1/pp) + 0.25*B5**(1/pp)
    CM = Lam**pp                      # Lemma 7.1, extremal case
    c1 = (p-1)*(p-2)/(2**(2/p)*p*p); c2 = 4*(p+2)*(p-1)/(p*p)
    KPhi = 4/c1*B1**(2/p) + c2/c1*B1**((p-2)/(p*(p-1)))*B5**(1/pp)*CM**(1/p)
    logCLT_chain = s*math.log(s/4*KPhi)
    logclosed = s*math.log(2**(2/p)*p/(p-2)**2*(p*p/(p-1)*B1**(2/p)
              + (p+2)*B1**((p-2)/(p*(p-1)))*B5**(1/pp)*Lam**(1/(p-1))))
    upd('log(chain/closed) [should be ~0]', abs(logCLT_chain - logclosed)/max(1.0, abs(logclosed)))
    K3 = B1**(1/p) + B3**(1/pp) + B5**(1/pp)
    upd('Lam/(p(p-1)K3) [<=1]', Lam/(p*(p-1)*K3))
    gam = math.sqrt(2**(2/p)*p/(p-2)**2*(p*p/(p-1) + (p+2)*(p*(p-1))**(1/(p-1))))
    upd('CLT^((p-2)/2p)/(gamma K3) [<=1]', math.exp((p-2)/(2*p)*logclosed - math.log(gam*K3)))
    upd('homogeneity |sum-2|', abs((p-2)/(p-1) + 1 + 1/(p-1) - 2))
for k, v in worst.items():
    print(f'{k:40s} {v:.3e}')
