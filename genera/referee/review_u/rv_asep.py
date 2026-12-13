# Independent check of (U_A') against the exact ASEP(1,tau) generator, tau = 1/3, Taylor coefficients t^n, n <= NMAX (default 6; the task minimum was 4).
# Generator side: step data on the segment [-6, 7] (a hole needs >= 7 jumps to reach site -6, so the segment is
# exact for n <= 6 at every observable used).  Contour side: constant term (iterated residues at eta = 0;
# on |eta_i| = r small the only singularity inside is eta_i = 0, so no nesting is needed).
from fractions import Fraction as Fr
import itertools, sympy as sp, sys

TAU = Fr(1, 3); NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
SITES = list(range(-6, 8))

def qbin_num(n, k, q):
    if k < 0 or k > n: return Fr(0)
    num = Fr(1); den = Fr(1)
    for i in range(k):
        num *= (1 - q**(n-i)); den *= (1 - q**(i+1))
    return num/den

def taylor_coeffs(obs):
    eta0 = tuple(1 if s <= 0 else 0 for s in SITES)
    dist = {eta0: Fr(1)}; out = []
    fact = 1
    for n in range(NMAX+1):
        if n: fact *= n
        out.append(sum(p*obs(e) for e, p in dist.items())/fact)
        new = {}
        for e, p in dist.items():
            for i in range(len(SITES)-1):
                if e[i] == 1 and e[i+1] == 0: r = Fr(1)
                elif e[i] == 0 and e[i+1] == 1: r = TAU
                else: continue
                e2 = list(e); e2[i], e2[i+1] = e2[i+1], e2[i]; e2 = tuple(e2)
                new[e2] = new.get(e2, 0) + p*r
                new[e] = new.get(e, 0) - p*r
        dist = new
    return out

def Nh(e, a): return sum(e[i] for i, s in enumerate(SITES) if s > a)

tau = sp.Rational(1, 3)
def Gt(a, b, T=tau): return (b - a)/(1 + T*a*b - (1+T)*a)

def contour_coeffs(a_list, d, variant=None):
    """(U_A'): blocks p with d_p variables and power eta^{a_p}."""
    k = sum(d); v = sp.symbols('v0:%d' % k)
    block = []
    for p, dp in enumerate(d): block += [p]*dp
    pre = sp.Integer(1)
    for i in range(k):
        for j in range(k):
            if i == j: continue
            if block[i] == block[j]: pre *= Gt(v[i], v[j])
            elif block[i] < block[j]:
                pre *= Gt(v[j], v[i]) if variant == 'cross_reversed' else Gt(v[i], v[j])
    for i in range(k):
        pre *= v[i]**a_list[block[i]]
        if variant == 'measure_tau1': pre /= (1 - v[i])**2
        else: pre /= (1 - v[i])*(1 - tau*v[i])
    norm = sp.prod([sp.factorial(x) for x in d])
    E = sum(1/x + tau*x - 1 - tau for x in v)
    if variant == 'energy_no_tau': E = sum(1/x + x - 1 - tau for x in v)
    out = []
    for n in range(NMAX+1):
        expr = sp.cancel(pre*E**n/sp.factorial(n))
        for x in reversed(v):
            num, den = sp.fraction(sp.together(expr))
            m = 0
            while sp.cancel(den.subs(x, 0)) == 0:
                den = sp.cancel(den/x); m += 1
            if m == 0: expr = sp.Integer(0); break
            ser = sp.series(num/den, x, 0, m).removeO()
            expr = sp.cancel(sp.expand(ser).coeff(x, m-1))
        out.append(sp.nsimplify(expr)/norm)
    return out

cases = [  # (thresholds a_1 >= ... >= a_N = 0, d, observable)
    ((0,), (1,), lambda e: qbin_num(Nh(e,0), 1, TAU)),
    ((0,), (2,), lambda e: qbin_num(Nh(e,0), 2, TAU)),
    ((1, 0), (1, 0), lambda e: qbin_num(Nh(e,1), 1, TAU)),
    ((1, 0), (1, 1), lambda e: qbin_num(Nh(e,1), 1, TAU)*qbin_num(Nh(e,0)-1, 1, TAU)),
    ((2, 0), (1, 1), lambda e: qbin_num(Nh(e,2), 1, TAU)*qbin_num(Nh(e,0)-1, 1, TAU)),
]
allok = True
for a_list, d, obs in cases:
    gen = taylor_coeffs(obs); con = contour_coeffs(a_list, d)
    ok = all(sp.Rational(g.numerator, g.denominator) == c for g, c in zip(gen, con))
    allok &= ok
    print('a=%s d=%s generator=%s contour=%s match=%s' % (a_list, d, [str(x) for x in gen], [str(x) for x in con], ok))
print('ALL MATCH:', allok)
# corruption tests
for variant, (a_list, d, obs) in [('cross_reversed', cases[3]), ('measure_tau1', cases[1]), ('energy_no_tau', cases[0])]:
    gen = taylor_coeffs(obs); con = contour_coeffs(a_list, d, variant)
    ok = all(sp.Rational(g.numerator, g.denominator) == c for g, c in zip(gen, con))
    print('CORRUPTION %s on a=%s d=%s: contour=%s  match=%s (expected False)' % (variant, a_list, d, [str(x) for x in con], ok))
# corruption of the observable: ordinary binomial instead of tau-binomial
gen = taylor_coeffs(lambda e: Fr(Nh(e,0)*(Nh(e,0)-1), 2)); con = contour_coeffs((0,), (2,))
print('CORRUPTION ordinary binomial C(N_0,2): match=%s (expected False)' % all(sp.Rational(g.numerator, g.denominator) == c for g, c in zip(gen, con)))
