"""Alcubierre benchmark, SI units; x0=ct; coordinates relative to bubble center."""
import math
import unittest

C = 299792458.0
G = 6.67430e-11
HBAR = 1.054571817e-34


def profile(r, R, sigma):
    if not all(map(math.isfinite, (r, R, sigma))) or r < 0 or R <= 0 or sigma <= 0:
        raise ValueError('Require finite r >= 0, R > 0 and sigma > 0')
    return (math.tanh(sigma*(r+R))-math.tanh(sigma*(r-R)))/(2*math.tanh(sigma*R))


def derivative(r, R, sigma):
    profile(r, R, sigma)  # validate inputs
    def sech2(u):
        q = math.exp(-2*abs(u))
        return 4*q/(1+q)**2
    return sigma*(sech2(sigma*(r+R))-sech2(sigma*(r-R)))/(2*math.tanh(sigma*R))


def metric(x, y, z, R, sigma, beta):
    b = beta*profile(math.hypot(x,y,z), R, sigma)
    return ((-1+b*b,-b,0,0),(-b,1,0,0),(0,0,1,0),(0,0,0,1))


def density(x, y, z, R, sigma, beta):
    r = math.hypot(x,y,z)
    d = derivative(r,R,sigma)
    return -C**4*beta**2/(32*math.pi*G)*d*d*((y/r)**2+(z/r)**2) if r else 0.0


def expansion(x, y, z, R, sigma, beta):
    """Eulerian expansion in s^-1, for travel along +x."""
    r = math.hypot(x,y,z)
    d = derivative(r,R,sigma)
    return C*beta*d*x/r if r else 0.0


def integrated_energy(R, sigma, beta, n=4000):
    """Eulerian proper-volume integral, NOT ADM mass. Simpson quadrature."""
    profile(0,R,sigma)
    if n < 2 or n % 2:
        raise ValueError('n must be a positive even integer')
    lo, hi = max(0,R-24/sigma), R+24/sigma
    h = (hi-lo)/n
    def integrand(r):
        return (r*derivative(r,R,sigma))**2
    integral = h/3*(integrand(lo)+integrand(hi)+sum((4 if i%2 else 2)*integrand(lo+i*h) for i in range(1,n)))
    return -C**4*beta**2/(12*G)*integral


def casimir_density(a):
    if not math.isfinite(a) or a <= 0:
        raise ValueError('a must be finite and positive')
    return -math.pi**2*HBAR*C/(720*a**4)


class Tests(unittest.TestCase):
    def test_profile(self):
        self.assertEqual(profile(0,10,1),1)
        self.assertLess(abs(profile(100,10,1)),1e-12)
    def test_derivative(self):
        h=1e-5
        self.assertAlmostEqual(derivative(10,10,1),(profile(10+h,10,1)-profile(10-h,10,1))/(2*h),places=8)
    def test_flat_limit(self):
        self.assertEqual(metric(0,10,0,10,1,0),((-1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))
        self.assertEqual(density(0,10,0,10,1,0),0)
    def test_axis_and_symmetry(self):
        self.assertEqual(density(10,0,0,10,1,1),0)
        self.assertEqual(density(0,10,0,10,1,1),density(0,0,10,10,1,1))
        self.assertEqual(density(0,0,0,10,1,1),0)
    def test_negative_and_scaling(self):
        e=density(0,10,0,10,1,1)
        self.assertLess(e,0)
        self.assertAlmostEqual(density(0,10,0,10,1,2)/e,4)
    def test_expansion(self):
        self.assertLess(expansion(10,0,0,10,1,1),0)
        self.assertGreater(expansion(-10,0,0,10,1,1),0)
    def test_integral(self):
        e=integrated_energy(10,1,1,2000)
        self.assertLess(e,0)
        self.assertAlmostEqual(integrated_energy(10,1,1,4000)/e,1,places=9)
        self.assertEqual(integrated_energy(10,1,0),0)
    def test_casimir(self):
        self.assertAlmostEqual(casimir_density(1e-6)/(-4.3336e-4),1,places=3)
    def test_invalid(self):
        with self.assertRaises(ValueError): profile(0,-1,1)
        with self.assertRaises(ValueError): integrated_energy(10,1,1,3)
        with self.assertRaises(ValueError): casimir_density(0)


if __name__ == '__main__':
    unittest.main()
