"""Static weak-field control: dimensionless masses and distances, G=1."""
import unittest
import math

X = (-2., -1., 1., 2.)
BASE = (3., 3., 3., 3.)
DELTA = (1., -2., 2., -1.)


def masses(a):
    if abs(a) > 1:
        raise ValueError('require |a| <= 1')
    return tuple(m+a*d for m,d in zip(BASE,DELTA))


def moment(n,a):
    return math.fsum(m*x**n for m,x in zip(masses(a),X))


def tidal(x,a):
    return 2*math.fsum(m/abs(x-z)**3 for m,z in zip(masses(a),X))


def odd_tidal(r,a):
    # Half-difference, evaluated directly to avoid cancellation of the monopole.
    if r <= 2:
        raise ValueError('exterior only')
    return 2*a*math.fsum(d/(r-z)**3 for d,z in zip(DELTA,X))


class Checks(unittest.TestCase):
    def test_positive(self):
        self.assertTrue(all(m>0 for a in (-1,0,1) for m in masses(a)))
    def test_moments(self):
        for a in (-1,0,1):
            self.assertEqual([moment(n,a) for n in range(4)],[12.,0.,30.,-12.*a])
    def test_reflection(self):
        self.assertAlmostEqual(tidal(5,1),tidal(-5,-1))
        self.assertEqual(odd_tidal(5,0),0.)
    def test_odd(self):
        self.assertAlmostEqual(odd_tidal(5,1),(tidal(5,1)-tidal(-5,1))/2)
    def test_far_field(self):
        self.assertLess(abs(odd_tidal(100,1)*100**6/(-240)-1),.002)
    def test_scaling(self):
        self.assertAlmostEqual(odd_tidal(5,.5),odd_tidal(5,1)/2)


if __name__=='__main__':
    for r in (3,5,10,20,100):
        front,back=tidal(r,1),tidal(-r,1)
        print(f'{r:3} {front:.9g} {back:.9g} {(front-back)/(front+back):.9g} {odd_tidal(r,1)*r**6:.9g}')
