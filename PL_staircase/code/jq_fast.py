"""Fast exact det M_L, symbolic in the four rates (and optionally r), via polynomial arithmetic in z.
Columns T(w^k) are scaled by dL*dR (so det M_L (dL dR)^L is returned). Usage: python jq_fast.py L r   (r rational or 'sym')"""
import sympy as sp, sys, time
L = int(sys.argv[1]); rv = sys.argv[2]
al, ga, de, be, z = sp.symbols('alpha gamma delta beta z')
r = sp.Symbol('r', positive=True) if rv == 'sym' else sp.Rational(rv)
y = 1/r; q = r**2; a = (1-q)/4
dL = (ga - al + (1-q)/2)/2; dR = (be - de - (1-q)/2)/2
def sh(x): return (x - 1/x)/2
def leftdL(x): return (y**2-1)*(a*(x**2+1) + al*r/2*y*(x**4-1) + dL*(x**2-1))/(4*y*x**2)
def rightdR(x): return (y**2-1)**2*(y**4*x**4-1)*(-(-a)*(x**4+x**2) + de/2*(x**4-1) + dR*(x**4-x**2))/(16*y**3*x**4)
def den(x):
    S, T = sh(x), sh(x*y); return (T*y-S)*(S-T)*(S+T)*(S*y-T)
def w(x): return sh(x*y)*sh(x)
def N(x): return -leftdL(x)*rightdR(x)*sh(x*y)**(2*L)
SH = 4*L + 16
def P(expr):
    return sp.Poly(sp.expand(expr*z**SH), z)
t0 = time.time()
D = P(den(z))
gens = (z,)
def to_w(poly_shifted):
    """poly in z representing expr*z^SH -> dict of w-coefficients"""
    co = {k - SH: v for (k,), v in poly_shifted.terms()}
    out = {}
    while True:
        co = {k: sp.expand(v) for k, v in co.items() if sp.expand(v) != 0}
        if not co: break
        top = max(co); assert top % 2 == 0 and top >= 0, (top, list(co)[:5])
        n = top//2; cf = sp.expand(co[top]/(y/4)**n); out[n] = cf
        for (k,), v in sp.Poly(sp.expand(w(z)**n*z**(2*n)), z).terms(): co[k-2*n] = co.get(k-2*n, 0) - cf*v
    return out
cols = []
for k in range(1, L+1):
    num = -N(z)*(w(z/y)**k - w(z)**k) + N(1/(y*z))*(w(z*y)**k - w(z)**k)      # = T(w^k) dL dR den(z)
    Pn = sp.Poly(sp.expand(num*z**(2*SH)), z)
    Qp, Rp = sp.div(Pn, D)
    assert Rp.is_zero, 'not divisible'
    cols.append(to_w(Qp))                     # Qp = T(w^k) dL dR z^SH
    print(f'  column {k} done ({time.time()-t0:.0f}s)', flush=True)
cols.append(to_w(P((z**2 - z**-2)/2*(z**2*y**2 - z**-2*y**-2)/2*w(z)**(2*L))))
M = sp.Matrix(L+1, L+1, lambda i, j: cols[j].get(L+2+i, 0))
d = sp.factor(M.det(method='berkowitz'))
print(f'L={L} r={rv}: det M (dL dR)^L =', d if len(str(d)) < 3000 else str(d)[:3000], flush=True)
num, dd = sp.fraction(d)
for f, mlt in sp.factor_list(num)[1]:
    if f.has(al, ga, de, be):
        Pf = sp.Poly(f, al, ga, de, be, *( [r] if rv == 'sym' else []))
        cs = Pf.coeffs(); sg = set(sp.sign(c) for c in cs)
        print(f'  rate factor: total degree {Pf.total_degree()}, {len(cs)} terms, coefficient signs {sg}, mult {mlt}')
    else:
        print('  constant factor', f, '^', mlt)
import pickle
pickle.dump({'L': L, 'r': rv, 'det': sp.srepr(d)}, open(f'jq_fast_L{L}_{rv.replace("/", "_")}.pkl', 'wb'))
print(f'  ({time.time()-t0:.0f}s)')
