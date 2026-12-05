"""Exact planar electrovacuum benchmark from Ng, Choo & Lim (arXiv:2302.03192).
Geometric units, coordinates (t,x,y,z), z normal to plates. Bulk only.
"""
import unittest
import sympy as s

z, q = s.symbols('z q', real=True)
beta = s.symbols('beta', real=True)
D = 1-q*q*z*z
# Logarithms of absolute scale factors, with g_zz=1.
A = [-s.log(D)/2, s.log(D)/2+s.asin(q*z), s.log(D)/2-s.asin(q*z)]
a = [s.diff(f,z) for f in A]
b = [s.diff(f,z,2) for f in A]
ricci = [s.simplify(-v-w*sum(a)) for v,w in zip(b,a)]
ricci.append(s.simplify(-sum(v+w*w for v,w in zip(b,a))))
# Independent sectional curvature expressions for the warped metric.
section_z = [s.simplify(-v-w*w) for v,w in zip(b,a)]
section_ab = [s.simplify(-a[i]*a[j]) for i in range(3) for j in range(i+1,3)]
kretschmann = s.simplify(4*sum(v*v for v in section_z+section_ab))
# Local Lorentz boost tangent to the plates (x), contravariant tensor.
gamma = 1/s.sqrt(1-beta*beta)
boost = s.Matrix([[gamma,gamma*beta,0,0],[gamma*beta,gamma,0,0],[0,0,1,0],[0,0,0,1]])
eta = s.diag(-1,1,1,1)
u = s.symbols('u', positive=True)
T = s.diag(u,u,u,-u)
Tb = (boost*T*boost.T).applyfunc(s.simplify)

class Checks(unittest.TestCase):
    def eq(self,a,b): self.assertEqual(s.simplify(a-b),0)
    def test_einstein_maxwell(self):
        for v,sign in zip(ricci,[-1,1,1,-1]): self.eq(v,sign*q*q/D**2)
    def test_scalar(self): self.eq(sum(ricci),0)
    def test_curvature_center(self): self.eq(kretschmann.subs(z,0),8*q**4)
    def test_flat_limit(self): self.eq(kretschmann.subs(q,0),0)
    def test_lorentz(self): self.assertEqual((boost.T*eta*boost-eta).applyfunc(s.simplify),s.zeros(4))
    def test_tensor_invariants(self):
        self.eq(s.trace(eta*Tb),0)
        self.eq(s.trace((eta*Tb)**2),4*u*u)
    def test_boost(self):
        self.eq(Tb[0,0],u*(1+beta**2)/(1-beta**2))
        self.eq(Tb[0,1],2*u*beta/(1-beta**2))
    def test_tidal_center(self):
        # For a static orthonormal tetrad at z=0: R_tztz=q²,
        # R_xyxy=q²; R_tyty=R_xzxz=R_txtx=0.
        self.eq(-section_z[0].subs(z,0),q*q)
        self.eq(section_z[1].subs(z,0),0)
        self.eq(section_ab[2].subs(z,0),q*q)
        for v in section_ab[:2]: self.eq(v.subs(z,0),0)

if __name__=='__main__':
    print('Mixed Ricci:',ricci)
    print('Ricci scalar:',s.simplify(sum(ricci)))
    print('Kretschmann at center:',kretschmann.subs(z,0))
    print('Boosted T00:',Tb[0,0],'; T01:',Tb[0,1])
