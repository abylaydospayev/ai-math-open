# AZ(n) = <d_0, L^n d_0>, L = graph Laplacian of the half-line SSEP with a rate-1 reservoir (alpha=gamma=1):
# vertices = finite subsets of {1,2,...}; edges = one particle hops to an adjacent empty site, or a particle is
# added/removed at site 1. Exact integers. Then Hankel determinants (Stieltjes) and s(n) (Hamburger).
import sympy as sp
from math import comb
def nbrs(eta):
    out=[]
    if 1 in eta: out.append(eta-{1})
    else: out.append(eta|{1})
    for x in eta:
        for y in (x-1,x+1):
            if y>=1 and y not in eta: out.append((eta-{x})|{y})
    return out
def L(v):
    w={}
    for eta,c in v.items():
        nb=nbrs(eta)
        w[eta]=w.get(eta,0)+len(nb)*c
        for z in nb: w[z]=w.get(z,0)-c
    return {k:c for k,c in w.items() if c}
NMAX=18
vs=[{frozenset():1}]
for i in range(NMAX//2+1): vs.append(L(vs[-1]))
dot=lambda a,b: sum(c*b.get(k,0) for k,c in a.items())
AZ=[dot(vs[n//2],vs[n-n//2]) for n in range(NMAX+1)]
print('AZ(0..%d) ='%NMAX,AZ)
known=[1,1,2,5,14,43,144,522,2028,8357,36212,163972,772724]
print('agrees with the table n<=12:',AZ[:13]==known)
s=[sum(comb(n,k)*(-1)**(n-k)*AZ[k] for k in range(n+1)) for n in range(NMAX+1)]
print('s(n) =',s)
K=NMAX//2
H=[sp.Matrix(k,k,lambda i,j:AZ[i+j]).det() for k in range(1,K+1)]
H1=[sp.Matrix(k,k,lambda i,j:AZ[i+j+1]).det() for k in range(1,K+1)]
Hs=[sp.Matrix(k,k,lambda i,j:s[i+j]).det() for k in range(1,K+1)]
print('Hankel dets      :',H); print('shifted Hankel   :',H1); print('Hankel of s(n)   :',Hs)
print('all > 0:',all(x>0 for x in H+H1+Hs))
print('log-convex n<=%d:'%(NMAX-1),all(AZ[n]**2<=AZ[n-1]*AZ[n+1] for n in range(1,NMAX)))
print('AZ(13) bound 772724^2/163972 =',sp.Rational(772724**2,163972).evalf(10),' AZ(13) =',AZ[13])
