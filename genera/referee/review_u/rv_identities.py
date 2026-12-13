# Independent referee checks (written from the statements in UNIFIED_THEOREM.md, not from the authors' scripts).
# A6 (tau-symmetrisation), A7 (q-Macdonald) n<=4, A9 (change of variables), A4_N band identity, C1 boundary identity,
# plus corruption tests.
import itertools, sympy as sp
tau = sp.symbols('tau')

def qint(n): return sum(tau**i for i in range(n))
def qfact(n):
    r = sp.Integer(1)
    for i in range(1, n+1): r *= qint(i)
    return r
def qbin(n, k):
    if k < 0 or k > n: return sp.Integer(0)
    return sp.cancel(qfact(n)/(qfact(k)*qfact(n-k)))

f = lambda a, b: 1 + tau*a*b - (1+tau)*a

# ---------- A7: q-Macdonald identity ----------
def qmac(n, r, ff=f, power_shift=0):
    e = sp.symbols('e0:%d' % n)
    s = 0
    for C in itertools.combinations(range(n), r):
        t = sp.Integer(1)
        for c in C:
            for d in range(n):
                if d not in C:
                    t *= ff(e[d], e[c])/(e[c]-e[d])
        s += t
    return sp.factor(sp.cancel(s))

ok = True
for n in range(1, 5):
    for r in range(0, n+1):
        v = qmac(n, r)
        good = sp.simplify(v - qbin(n, r)) == 0
        ok &= good
        print('A7 n=%d r=%d  sum=%s  [n r]=%s  %s' % (n, r, v, sp.expand(qbin(n, r)), good))
print('A7 all:', ok)
# corruption: f with arguments swapped
v = qmac(3, 1, ff=lambda a, b: f(b, a))
print('A7 corrupted (f(c,d) instead of f(d,c)), n=3 r=1:', v, ' equals [3 1]?', sp.simplify(v-qbin(3,1))==0)

# ---------- A6 ----------
def A6(k):
    e = sp.symbols('e0:%d' % k)
    def G(v):
        num = sp.Integer(1); den = sp.Integer(1)
        for i in range(k-1): num *= v[i]**(k-1-i)
        p = sp.Integer(1)
        for j in range(k):
            p *= v[j]; den *= (1-p)
        return num/den
    s = 0
    for perm in itertools.permutations(range(k)):
        sg = sp.combinatorics.Permutation(list(perm)).signature()
        v = [e[p] for p in perm]
        t = sp.Integer(sg)
        for i in range(k):
            for j in range(i+1, k):
                t *= f(v[j], v[i])
        s += t*G(v)
    Delta = sp.Integer(1)
    for i in range(k):
        for j in range(i+1, k): Delta *= (e[j]-e[i])
    rhs = (-1)**(k*(k-1)//2)*Delta/sp.prod([1-x for x in e])
    return sp.simplify(sp.cancel(s - rhs)) == 0
import sympy.combinatorics
for k in (2, 3):
    print('A6 k=%d:' % k, A6(k))

# ---------- A9 ----------
X, Xa, Xb = sp.symbols('X Xa Xb')
eta = lambda X: (X-1)/(X-tau)
Gt = lambda a, b: (b-a)/f(a, b)
print('A9 pair :', sp.simplify(Gt(eta(Xa), eta(Xb)) - (Xa-Xb)/(tau*Xa-Xb)) == 0)
eps = lambda h: 1/h + tau*h - 1 - tau
print('A9 eps  :', sp.simplify(eps(eta(X)) - (1-tau)**2*X/((X-1)*(X-tau))) == 0)
deta = sp.diff(eta(X), X)
print('A9 meas :', sp.simplify(deta/((1-eta(X))*(1-tau*eta(X))) - 1/((1-tau)*X)) == 0)
# A7 in X: f(eta_d,eta_c)/(eta_c-eta_d) = (Xc - tau Xd)/(Xc - Xd)
Xc, Xd = sp.symbols('Xc Xd')
print('A7 factor in X:', sp.simplify(f(eta(Xd), eta(Xc))/(eta(Xc)-eta(Xd)) - (Xc-tau*Xd)/(Xc-Xd)) == 0)

# ---------- A4_N (band identity), brute force ----------
def A4_check(Ms, k, shift=0):
    N = len(Ms)
    g = sp.symbols('g1:%d' % (N+1))
    gam = list(g) + [0]
    band = []
    prev = 0
    for p, M in enumerate(Ms):
        band += [p]*(M-prev); prev = M
    Mtot = Ms[-1]
    lhs = 0
    for J in itertools.combinations(range(1, Mtot+1), k):
        t = tau**(sum(J) - k*(k+1)//2)
        for j in J: t *= g[band[j-1]]
        lhs += t
    rhs = 0
    for d in itertools.product(range(k+1), repeat=N):
        if sum(d) != k: continue
        t = sp.Integer(1); K = 0
        for p in range(N):
            phi = sp.prod([gam[p] - tau**(i+shift)*gam[p+1] for i in range(d[p])])
            t *= phi*qbin(Ms[p]-K, d[p]); K += d[p]
        rhs += t
    return sp.expand(lhs - rhs) == 0
res = []
for Ms in [(1,3),(2,4),(3,3),(0,4),(2,5),(1,2,4),(2,3,5),(1,1,3)]:
    for k in range(0, Ms[-1]+1):
        res.append(A4_check(Ms, k))
print('A4_N (N=2,3; several band layouts, all k):', all(res), len(res), 'cases')
print('A4_N corrupted (tau^(i+1) in phi), Ms=(2,4), k=2:', A4_check((2,4), 2, shift=1))

# ---------- C1 ----------
c, x = sp.symbols('c x')
g = lambda z: z/(1+z)
print('C1 single:', sp.simplify(c*(1+2*x)/(1+c*x) - 2*g(c*x)/g(2*x)) == 0)
xs = sp.symbols('x1:4'); k = 3
lhs = sp.prod([(1+xs[a]+xs[b])/(xs[a]+xs[b]) for a in range(k) for b in range(a+1, k)]) * sp.prod([c*(1+2*xa)/(1+c*xa) for xa in xs])
eg = lambda roots: sp.prod([g(r) for r in roots])
sym2 = [xs[a]+xs[b] for a in range(k) for b in range(a+1, k)] + [2*xa for xa in xs]
rhs = 2**k*eg([c*xa for xa in xs])/eg(sym2)
print('C1 product k=3:', sp.simplify(lhs - rhs) == 0)
print('C1 corrupted (g(cx)/g(2x) without the 2):', sp.simplify(c*(1+2*x)/(1+c*x) - g(c*x)/g(2*x)) == 0)
