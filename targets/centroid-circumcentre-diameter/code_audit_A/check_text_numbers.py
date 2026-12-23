# Curated by Paata Ivanisvili
# Numbers of Sections 3, 5, 6 of constructor_A.md, recomputed.  usage: python3 check_text_numbers.py table.bin own_table.npz
import sys, numpy as np
from scipy.optimize import brentq
NK = 3601; raw = np.fromfile(sys.argv[1]); U = raw[:91*NK].reshape(91, NK); MS = raw[91*NK:]; M = np.load(sys.argv[2])['M']; kap = (np.arange(NK)-600)/1000.
t0 = brentq(lambda t: 3*(t-np.sin(t)*np.cos(t))-np.cos(t)**3, .1, 1.5, xtol=1e-15); c3 = .75*np.cos(t0); print('c_3 = %.12f, bound for s: %.6f' % (c3, (3-2*c3)/(1+2*c3)))
j = 610; print('b<=.01: max table value for kappa<=.01, 17..90 degrees, divided by cos(.5 deg): %.5f (text .5937); at 90 degrees %.5f (text .51); m(.01) <= %.5f (text .69)' % (U[17:, :j+1].max()/np.cos(np.radians(.5)), U[90, :j+1].max(), MS[:j+1].max()))
print('sin 17 deg/cos 17 deg = %.4f < .3/.954 = %.4f' % (np.tan(np.radians(17)), .3/.954))
print('for |phi|>=pi/2: .3*%.4f+1e-4-c_3 = %.4f; |v_e|>=.3: %.5f' % (U[90, j], .3*U[90, j]+1e-4-c3, .5937+1e-4-c3))
A = 1-np.sqrt(1-.91*np.linspace(1e-6, 1, 200001)**2); s = np.linspace(1e-6, 1, 200001); print('coefficient of sin^2: min c_3(1-sqrt(1-.91 s^2))/s^2 = %.5f (text .2716)' % (c3*(A/s**2).min()))
print('(1-|w|^2 sin^2)^(1/2) c_3: ok; .7-.9539 = %.4f; v_e b^2 <= .3b^2' % (.7-.9539))
a, B, C = .2716, .7, .3; r1 = (B+np.sqrt(B*B+4*a*C*.01**2*1e0/1e0*1))/(2*a); 
# window with b=.01 (worst case for the O(b^2) term): roots of -a s^2+.7 b s^+ + .3 b^2 = 0, s=b t
hi = (B+np.sqrt(B*B+4*a*C))/(2*a); print('window: sin phi in [%.4f b, %.4f b] if the b^2-term is .3b^2 (text -1.052b, 2.952b)' % (-np.sqrt(C/a), hi))
F = lambda t: -a*t**3/3+B*t*t/2+C*t; print('P-integral: %.4f + %.4f (text 1.6067+.2102); .69*1.0005*sum = %.4f (text 1.26)' % (F(hi), a*(-np.sqrt(C/a))**3/3+C*np.sqrt(C/a), .69*1.0005*(F(hi)-a*np.sqrt(C/a)**3/3+C*np.sqrt(C/a))))
print('max of .7x-.2716x^2 = %.4f (text .4511); (.4511+.3)/.25 = %.4f' % (B*B/4/a, (.4511+.3)/.25)); print('int sin^2 on [.5,1.4] = %.5f; *.2716-.0071*.9 = %.5f (text .150); .327*.150 = %.5f' % ((.9-(np.sin(2.8)-np.sin(1.))/2)/2, .2716*(.9-(np.sin(2.8)-np.sin(1.))/2)/2-.0071*.9, .327*.150))
print('1/(3*1.0091^2) = %.5f; 1+|A_0|/R <= %.5f; /.998 = %.5f' % (1/(3*1.0091**2), 1+.01/np.sqrt(3)/np.sqrt(.69), (1+.01/np.sqrt(3)/np.sqrt(.69))/.998))
# (S)
k = (kap > 0) & (kap <= .1501); q = (M[:, k]-c3)/kap[k]; print('(S): max over the nodes of (M-c_3)/kappa for 0<kappa<=.15: %.4f (<.7)' % q.max(), '; table: max of U(k_{j+1})-c_3-.7k_j for .033<=k_j<=.15: %.5f' % max((U[:, 600+m+1].max()-c3-.7*m/1000) for m in range(33, 151)), '; max U(.033, >=25 deg) - c_3: %.5f' % (U[25:, 633].max()/np.cos(np.radians(.5))-c3))
print('M(0,theta) <= c_3: max own value %.9f' % M[:, 600].max(), ' M(kappa,0)-c_3-.6293k-.345k^2 at .01,.05,.1:', [round(float(M[0, 600+m]-c3-.6293*m/1000-.345*(m/1000)**2), 6) for m in (10, 50, 100)])
