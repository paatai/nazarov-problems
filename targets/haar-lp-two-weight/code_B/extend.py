"""Pad cascade parameters of depth n0 to depth n with zero jumps (same weights, finer grid).
Usage: python3 extend.py in.npy n out.npy"""
import sys
import numpy as np

old = np.load(sys.argv[1]); n = int(sys.argv[2])
new = np.zeros((2, 2 ** n - 1))
new[:, :old.shape[1]] = old
np.save(sys.argv[3], new)
