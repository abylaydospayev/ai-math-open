# Step 2 at tau != 1: for the k-particle ASEP with right rate tau, left rate 1 (the dual), x1<...<xk,
# P_x(all particles >= 1 at t) = tau^{k(k-1)/2} CT[ prod_{i<j}(xi_j-xi_i)/(tau+xi_i xi_j-(1+tau)xi_i) prod xi_i^{-x_i} e^{t eps}/(1-xi_i) ],
# eps = tau/xi + xi - 1 - tau.  Exact t-series vs the generator.
import sympy as sp, itertools
def gen(tv,x0,nmax):
    k=len(x0); W=nmax+max(abs(v) for v in x0)+2
    dist={tuple(x0):sp.Integer(1)}; out=[]
    for n in range(nmax+1):
        out.append(sp.nsimplify(sum(v for c,v in dist.items() if min(c)>=1)))
        nd={}
        for c,v in dist.items():
            for i in range(k):
                for dz,r in ((1,tv),(-1,1)):
                    y=c[i]+dz
                    if y in c: continue
                    c2=tuple(sorted(c[:i]+(y,)+c[i+1:]))
                    nd[c2]=nd.get(c2,0)+r*v; nd[c]=nd.get(c,0)-r*v
        dist={c:sp.expand(v) for c,v in nd.items() if v!=0}
    return out
def contour(tv,x0,nmax):
    k=len(x0); z=sp.symbols('z0:%d'%k)
    P=tv**(k*(k-1)//2)
    for i in range(k):
        for j in range(i+1,k): P*=(z[j]-z[i])/(tv+z[i]*z[j]-(1+tv)*z[i])
    for i in range(k): P*=z[i]**(-x0[i])/(1-z[i])
    S=sum(tv/v+v-1-tv for v in z); out=[]
    for n in range(nmax+1):
        e=P*S**n
        for v in z: e=sp.residue(e,v,0)
        out.append(sp.nsimplify(sp.simplify(e)))
    return out
ok=True
for tv in (sp.Rational(1,3),sp.Integer(3)):
    for x0 in [(0,1),(-1,0),(-1,2),(1,2),(-2,-1),(-1,0,1),(0,1,2),(-2,0,1)]:
        nm=5 if len(x0)==2 else 4
        a=gen(tv,x0,nm); b=contour(tv,x0,nm)
        print(tv,x0,'ok' if a==b else 'MISMATCH',a); ok&=(a==b)
print('ALL OK' if ok else 'FAIL')
