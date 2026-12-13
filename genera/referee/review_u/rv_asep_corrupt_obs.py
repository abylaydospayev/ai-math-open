# Observable corruption: E[N_0] (ordinary) instead of E[[N_0 choose 1]_tau]; compared with the contour values
# printed by rv_asep.py for a=(0,), d=(1,) (see rv_asep.log).
import sys; sys.argv = ['x', '6']
src = open('rv_asep.py', encoding='utf-8').read().split('cases = [')[0]
exec(src)
from fractions import Fraction as Fr
contour = [Fr(0), Fr(1), Fr(-2,3), Fr(11,27), Fr(-17,81), Fr(443,4860), Fr(-743,21870)]
gen = taylor_coeffs(lambda e: Fr(Nh(e, 0)))
print('E[N_0] coefficients:', [str(x) for x in gen])
print('match with (U_A\') for [N_0 choose 1]_tau:', gen == contour, '(expected False)')
gen2 = taylor_coeffs(lambda e: qbin_num(Nh(e, 0), 1, TAU))
print('sanity, [N_0 1]_tau:', gen2 == contour)
