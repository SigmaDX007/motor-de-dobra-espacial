"""Finite disk + cylinder weak-gravity reference, dimensionless G=1.
Total prescribed density, zero total stress at zeroth order. Not Maxwell solution.
"""
import math
import unittest


def central_tidal(R, a, rho, sigma):
    if min(R,a) <= 0 or min(rho,sigma) < 0:
        raise ValueError('positive dimensions and nonnegative densities required')
    d = math.hypot(R,a)
    kz = 4*math.pi*(rho*(1-a/d)-sigma*R**2/d**3)
    kx = 2*math.pi*(rho*a/d+sigma*R**2/d**3)
    return kx,kx,kz


def potential_axis(z,R,a,rho,sigma):
    def primitive(s):
        return .5*(s*math.hypot(R,s)+R**2*math.asinh(s/R)-s*abs(s))
    bulk = rho*(primitive(z+a)-primitive(z-a))
    plates = sigma*sum(math.hypot(R,z-p)-abs(z-p) for p in (-a,a))
    return -2*math.pi*(bulk+plates)


def mass(R,a,rho,sigma):
    return 2*math.pi*R**2*(a*rho+sigma)


class Checks(unittest.TestCase):
    def test_trace(self):
        for R,a,rho,sigma in [(1,.2,1,.3),(2,.5,2,0),(1,1,0,2)]:
            self.assertAlmostEqual(sum(central_tidal(R,a,rho,sigma)),4*math.pi*rho)
    def test_axis_second_derivative(self):
        for R,a,rho,sigma in [(1,.2,1,.3),(2,.5,2,0),(1,1,0,2)]:
            h=1e-4
            args=R,a,rho,sigma
            fd=(potential_axis(h,*args)-2*potential_axis(0,*args)+potential_axis(-h,*args))/h**2
            self.assertAlmostEqual(fd,central_tidal(*args)[2],places=5)
    def test_reflection(self):
        for z in (.1,.5,3.):
            self.assertAlmostEqual(potential_axis(z,1,.2,1,.3),potential_axis(-z,1,.2,1,.3))
    def test_plates_only(self):
        x,y,z=central_tidal(1,.2,0,1)
        self.assertGreater(x,0)
        self.assertLess(z,0)
        self.assertAlmostEqual(x,y)
    def test_bulk_only(self):
        self.assertTrue(all(k>0 for k in central_tidal(1,.2,1,0)))
    def test_far_field(self):
        args=1,.2,1,.3
        self.assertAlmostEqual(-100*potential_axis(100,*args)/mass(*args),1,places=4)

if __name__=='__main__':
    for sigma in (0,.25,.5,1,2):
        k=central_tidal(1,.2,1,sigma)
        print(f'{sigma:.2f} '+ ' '.join(f'{v/(4*math.pi):.8f}' for v in k))
