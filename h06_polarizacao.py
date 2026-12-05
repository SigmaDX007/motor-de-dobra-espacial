"""H06-H: benchmark simbólico local de Euler-Heisenberg (ordem E^4)."""
import unittest
import sympy as s

E, b, kappa = s.symbols('E b kappa', real=True)
L = E**2/2 + b*E**4
rho = s.expand(E*s.diff(L,E)-L)
p = (-rho,L,L)
trace = s.expand(-rho+sum(p))
active = s.expand(rho+sum(p))
ricci_scalar = -kappa*trace  # Lambda=0; setor efetivo isolado, contribuição algébrica

class Checks(unittest.TestCase):
    def eq(self,a,c):
        self.assertEqual(s.simplify(a-c),0)
    def test_density(self): self.eq(rho,E**2/2+3*b*E**4)
    def test_maxwell(self):
        self.eq(trace.subs(b,0),0)
        self.eq(active.subs(b,0),E**2)
    def test_trace(self): self.eq(trace,-4*b*E**4)
    def test_active(self): self.eq(active,E**2+2*b*E**4)
    def test_nec(self):
        self.eq(rho+p[0],0)
        for q in p[1:]: self.eq(rho+q,E**2+4*b*E**4)
    def test_charge_conjugation(self):
        for q in (rho,*p,trace,active): self.eq(q.subs(E,-E),q)
    def test_ricci(self): self.eq(ricci_scalar,4*kappa*b*E**4)
    def test_reflection(self):
        x=s.symbols('x',real=True)
        f=x*s.exp(-x*x)
        for q in (rho,*p,trace,active):
            g=q.subs(E,f)
            self.eq(g.subs(x,-x),g)

if __name__=='__main__':
    for name,q in [('rho',rho),('p_parallel',p[0]),('p_transverse',p[1]),('trace',trace),('active',active),('R_contribution',ricci_scalar)]:
        print(f'{name}: {q}')
