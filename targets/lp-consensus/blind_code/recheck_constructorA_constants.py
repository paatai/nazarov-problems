"""Independent recomputation of the numerical constants used in constructor_A.md
(Prop. 2.11 at n=1000; Prop. B.9 / (C3a), P_3, B.4, B.5 at n=4e10; (C2a))."""
import math
n = 1000; N = n + 1
lhs = 0.5*(0.6 - 102/(n-1))*(n*(math.log(n-1) - math.log(20) - 1) - 4)
print("Prop2.11 n=1000: bound", round(lhs,1), " vs 0.1 N ln n =", round(0.1*N*math.log(n),1))
n = 4e10; N = n + math.ceil(math.sqrt(n)) + 1
g3, K3, j3, rho0, theta, eta = 0.02, 15540, 32, 0.187, 0.05, 0.01
a = 1/(1+math.sqrt((1-rho0+2*g3)/(rho0-2*g3)))
aT = a*math.exp(-j3*math.sqrt(K3/(n-K3)) - 2*theta)
pR = math.exp(-2*g3**2*K3)/(1-math.exp(-2*g3**2))
pJ_ge = 2.85*K3**0.97*math.exp(-j3/2)
pJ_sharp = 2.8467*K3**0.785*math.exp(-(j3+1)/2)
T = math.floor(theta*N*math.sqrt(n))
P3 = (1-math.exp(-0.1+1/N) - 40/math.ceil(0.22*n)) - pR - pJ_ge - N/T - (1/eta)*(N/T + 4*math.exp(-math.ceil(math.sqrt(n))**2*N/(4*T)))
print(f"a={a:.6f}  a_T={aT:.6f} (>0.26?)  P(R-^c)<={pR:.7f}  P(J>=32)<={pJ_ge:.7f}  [sharper P(J>=33)<={pJ_sharp:.2e}]  P3={P3:.7f}")
print("E tau_3 >= T*P3 / (N sqrt n) =", round(T*P3/(N*math.sqrt(n)),5))
k = math.ceil(0.22*n); K2 = math.ceil(math.sqrt(n)); j2 = math.ceil(8*math.log(n))
print("(C2a) B =", round(k/n + 0.02 + j2*K2/(n+1), 7))
