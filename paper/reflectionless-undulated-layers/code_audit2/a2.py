# Curated by Paata Ivanisvili
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from cross import *
print(nstr(findroot(lambda a: T(a, mpf('1.5'), 2), (mpf('0.2'), mpf('0.6')), solver='anderson', tol=1e-12), 12))
