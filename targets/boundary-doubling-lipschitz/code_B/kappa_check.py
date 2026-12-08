"""Checks the elementary constants used in constructor_B.md, Theorem F' (c) and Theorem F."""
import numpy as np

a = np.linspace(0, 4 / 33, 200001)
k = np.log((2 + a) / (1 - a)) / np.log((4 - a) / (2 + a))
print('max (kappa-1)/a on (0,4/33]:', np.max((k[1:] - 1) / a[1:]))
print('check log((2+a)/(1-a))<=log2+95/58 a:',
      np.all(np.log((2 + a) / (1 - a)) <= np.log(2) + 95 / 58 * a + 1e-15))
print('check log((4-a)/(2+a))>=log2-97/128 a:',
      np.all(np.log((4 - a) / (2 + a)) >= np.log(2) - 97 / 128 * a - 1e-15),
      np.log(2) - 97 / 128 * 4 / 33)
print('8320/3969=', 8320 / 3969, ' 15.96*8320/3969=', 15.96 * 8320 / 3969,
      ' 8320/(3969*68)=', 8320 / (3969 * 68))
print('64*sqrt2/(63*68)=', 64 * np.sqrt(2) / (63 * 68))
