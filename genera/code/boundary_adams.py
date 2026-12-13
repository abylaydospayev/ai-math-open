# (d): boundary weight c(1+2x)/(1+cx) = 2 g(cx)/g(2x), g(z)=z/(1+z); hence
# mirror * boundary = 2^k e_g(psi^c S*)/e_g(Sym^2 S*), e_g(V)=prod_{roots} g(root); psi^2 = Sym^2 - Lambda^2 on roots.
import sympy as sp, itertools
x,c=sp.symbols('x c'); g=lambda z:z/(1+z)
print('weight identity:', sp.simplify(c*(1+2*x)/(1+c*x) - 2*g(c*x)/g(2*x))==0)
k=3; X=sp.symbols('x0:%d'%k)
mirror=sp.prod([(1+X[a]+X[b])/(X[a]+X[b]) for a in range(k) for b in range(a+1,k)])
bdry=sp.prod([c*(1+2*X[a])/(1+c*X[a]) for a in range(k)])
eg=lambda roots: sp.prod([g(r) for r in roots])
sym2=[X[a]+X[b] for a in range(k) for b in range(a,k)]
print('k=3 mirror*bdry == 2^k e(psi^c)/e(Sym^2):', sp.simplify(mirror*bdry - 2**k*eg([c*v for v in X])/eg(sym2))==0)
# chi_y analogue g_y in X=e^{(1+y)x}: g_y = (X-1)/(X-tau) (for the record; no claim)
