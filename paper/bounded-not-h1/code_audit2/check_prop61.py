# Curated by Paata Ivanisvili
# Independent test of the steps of Proposition 6.1 (Audit 1, optional_kappa.diff). Evidence only.
from mpmath import mp, mpf, mpc, matrix, eigsy, atanh, pi, sqrt, tanh, log, cos, sin, nstr, exp, fsum, diag, eye
import sys, time
def coeffs(c, N):
    # e^{i c h(z)}: derivative recursion with h' = (2/pi)/(1-z^2);  Phi_k = Re w_k - Im w_k J
    w = [mpc(1)]; hp = [2/pi if k%2==0 else mpf(0) for k in range(N+1)]
    for k in range(N): w.append(mpc(0,1)*c*fsum(hp[i]*w[k-i] for i in range(k+1))/(k+1))
    return [x.real for x in w], [x.imag for x in w]
def nrm(M): 
    G = M.T*M; E = eigsy((G+G.T)/2, eigvals_only=True); return sqrt(max(abs(E[i]) for i in range(len(E))))
mp.dps = 30
m = mpf('0.9'); c = atanh(m); mu = sqrt(1-m*m)
# Step 1a: symbol identity on the circle
J = matrix([[0,-1],[1,0]]); bad = 0
for th in (mpf('0.3'), mpf('2.5'), -mpf('0.01'), -mpf('3.0')):
    z = mpc(cos(th), sin(th)); h = log((1+z)/(1-z))/pi
    P = eye(2)*mp.cos(c*h)-J*mp.sin(c*h); S = mu*P*P.transpose_conj()
    T = eye(2)-J*mpc(0,1)*m*(1 if th>0 else -1); bad = max(bad, max(abs((S-T)[i,j]) for i in range(2) for j in range(2)))
print("Step 1: |mu Phi Phi^* - (1 - i m sgn J)| on the circle:", nstr(bad,3))
# Step 1b: blocks of L from the closed form 2m/(pi (j-n)) J, n<j odd, against 1 - mu W W^T with long sums
mp.dps = 20
K0 = 3000
import numpy as np
cf = float(c); 
w = np.zeros(K0+1, complex); w[0]=1; hp = np.array([2/np.pi if k%2==0 else 0. for k in range(K0+1)])
for k in range(K0): w[k+1] = 1j*cf*np.dot(hp[:k+1], w[k::-1])/(k+1)
Jn = np.array([[0,-1.],[1,0]]); Phi = [w[k].real*np.eye(2)-w[k].imag*Jn for k in range(K0+1)]
err = 0
for k in range(0, 6):
    t = sum(Phi[i+k]@Phi[i].T for i in range(K0+1-k))        # block (n,n+k) of W W^T
    L = (np.eye(2) if k==0 else 0*np.eye(2))-float(mu)*t
    ex = (2*float(m)/(np.pi*k))*Jn if k%2 else 0*Jn
    err = max(err, abs(L-ex).max())
print("Step 1: blocks of L against (2m/pi)/(j-n) J (truncated sums): max error %.1e" % err)
# Step 3: zeros
z0 = tanh(pi**2/(4*c)); print("Step 3: u(z_0) =", nstr(cos(c*log((1+z0)/(1-z0))/pi),3), " z_0 =", nstr(z0,6))
# Steps 4, 5: finite sections
def setup(q, m, N):
    c = atanh(m); a, b = coeffs(c, N)
    W = matrix(2*N, 2*N)
    for n in range(N):
        for j in range(n, N):
            k = j-n; W[2*n,2*j]=a[k]; W[2*n+1,2*j+1]=a[k]; W[2*n,2*j+1]=b[k]; W[2*n+1,2*j]=-b[k]
    d = [mpf(q)**(-(i//2)) for i in range(2*N)]; sg = [1 if i%2==0 else -1 for i in range(2*N)]
    A = W*diag([x*y for x,y in zip(d,sg)])*W.T; A = (A+A.T)/2
    E, V = eigsy(A); pos = [i for i in range(2*N) if E[i]>0]
    Vp = matrix(2*N, len(pos))
    for s,i in enumerate(pos):
        for r in range(2*N): Vp[r,s]=V[r,i]
    return W, d, A, E, V, Vp*Vp.T, len(pos)
m = mpf('0.99'); c = atanh(m); z0 = tanh(pi**2/(4*c)); z1 = tanh(3*pi**2/(4*c)); r = mpf('0.9')
print("m = 0.99, z_0 = %s, z_1 = %s, r = %s" % (nstr(z0,5), nstr(z1,5), nstr(r,3)))
KK = exp(c/2)
for q in (10**2, 10**3, 10**4, 10**6):
    N = 8; mp.dps = int(2*N*mp.log10(q))+40
    W, d, A, E, V, P, npos = setup(q, m, N); P0 = diag([1 if i%2==0 else 0 for i in range(2*N)])
    th = log(1/r)/log(mpf(q)); X = P-P0; out = []
    for v in (mpf(0), th):
        Y = matrix(2*N,2*N); Z = matrix(2*N,2*N); B = A-diag([d[i]*(1 if i%2==0 else -1) for i in range(2*N)])
        for i in range(2*N):
            for j in range(2*N):
                Y[i,j] = d[i]**(-v)*X[i,j]*d[j]**v; Z[i,j] = d[i]**(-mpf(1)/2-v)*B[i,j]*d[j]**(-mpf(1)/2+v)
        out.append((nrm(Y), nrm(Z)))
    # |D x| <= 2K^2 |A x|: largest singular value of D A^{-1}
    Ai = V*diag([1/E[i] for i in range(2*N)])*V.T; DA = matrix(2*N,2*N)
    for i in range(2*N):
        for j in range(2*N): DA[i,j] = d[i]*Ai[i,j]
    print(" q=%-8d theta=%s  ||P-P0||=%s  weighted: %s   (q^-1/4=%s)  ||D^{-1/2-v}ED^{-1/2+v}||=%s, %s   ||D A^-1||=%s <= 2K^2=%s"
          % (q, nstr(th,3), nstr(out[0][0],3), nstr(out[1][0],3), nstr(mpf(q)**(-mpf(1)/4),3), nstr(out[0][1],3), nstr(out[1][1],3), nstr(nrm(DA),4), nstr(2*KK**2,4))); sys.stdout.flush()
# Step 5: near kernel vectors: P_0 P W f small in l^2_r => P W f small;  kappa(x) = mu P W f, [x]_s, by singular values
q = 1000
for N in (6, 10, 14, 18):
    mp.dps = int(2*N*3)+40; W, d, A, E, V, P, npos = setup(q, m, N); th = log(1/r)/log(mpf(q))
    PW = P*W; T0 = matrix(N, N); T1 = matrix(2*N, N)
    for n in range(N):
        for i in range(N): T0[i,n] = r**(-i)*PW[2*i,2*n]*r**n
    # |A|^{-theta} P W f : norm of kappa in K_s
    Am = V*diag([abs(E[i])**(-th) for i in range(2*N)])*V.T; X = Am*PW
    for n in range(N):
        for i in range(2*N): T1[i,n] = X[i,2*n]*r**n
    a = eigsy(T0.T*T0, eigvals_only=True); b = eigsy(T1.T*T1, eigvals_only=True)
    print(" q=1000 N=%2d positive eigenvalues: %d  sing. values of P_0PW on l^2_r: %s   of kappa/mu into K_s: %s" % (N, npos, [nstr(sqrt(abs(a[i])),3) for i in range(3)], [nstr(sqrt(abs(b[i])),3) for i in range(3)])); sys.stdout.flush()
print(" predicted factor per place: z_0/r =", nstr(z0/r,4), " so over 4 places:", nstr((z0/r)**4,4))
