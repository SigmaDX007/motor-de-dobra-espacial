"""Dimensionless electrostatic reference: two conducting circular disks.
Radius=1, potentials +/-1. No physical device parameters or pair dynamics.
"""
import unittest
import numpy as np
from numpy.polynomial.legendre import leggauss


def solve(gap, n=96):
    if gap <= 0 or n < 2:
        raise ValueError('positive gap and n >= 2 required')
    t, w = leggauss(n)
    kernel = gap/(np.pi*(gap**2+(t[:,None]-t[None,:])**2))
    f = np.linalg.solve(np.eye(n)-kernel*w[None,:], np.ones(n))
    return t,w,f


def capacitance(t,w,f):
    """C/(epsilon_0 R)."""
    return 2*np.dot(w,f)


def disk(r,h,t,w,f):
    """Potential of positive disk and derivatives, h strictly positive."""
    if h <= 0:
        raise ValueError('evaluate off the disk plane')
    q=h+1j*t
    root=np.sqrt(r*r+q*q)
    v=np.dot(w*f,(1/root).real)/np.pi
    dr=-np.dot(w*f,(r/root**3).real)/np.pi
    dh=-np.dot(w*f,(q/root**3).real)/np.pi
    return np.array([v,dr,dh])


def field(r,z,gap,t,w,f):
    """Potential, radial and normal E, excluding both disk planes."""
    h1=z-gap/2; h2=z+gap/2
    p=disk(r,abs(h1),t,w,f); m=disk(r,abs(h2),t,w,f)
    return np.array([p[0]-m[0],-p[1]+m[1],-np.sign(h1)*p[2]+np.sign(h2)*m[2]])


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g=.4; cls.data=solve(cls.g)
    def test_integral_residual(self):
        t,w,f=self.data
        y=np.linspace(-1,1,41)
        k=self.g/(np.pi*(self.g**2+(y[:,None]-t[None,:])**2))
        t2,w2,f2=solve(self.g,128)
        k2=self.g/(np.pi*(self.g**2+(y[:,None]-t2[None,:])**2))
        np.testing.assert_allclose(1+k@(w*f),1+k2@(w2*f2),atol=1e-10)
    def test_even(self):
        np.testing.assert_allclose(self.data[2],self.data[2][::-1],atol=1e-12)
    def test_midplane(self):
        for r in (0,.5,1.,2.):
            np.testing.assert_allclose(field(r,0,self.g,*self.data)[:2],0,atol=1e-13)
    def test_reflection(self):
        p=field(.8,.1,self.g,*self.data); m=field(.8,-.1,self.g,*self.data)
        np.testing.assert_allclose(p,m*[-1,-1,1],atol=1e-12)
    def test_boundary_axis(self):
        t,w,f=self.data
        # Evaluate plate limit using Love equation at t=0.
        f0=1+np.dot(w*f,self.g/(np.pi*(self.g**2+t*t)))
        self.assertAlmostEqual(f0-disk(0,self.g,t,w,f)[0],1,places=12)
    def test_capacitance_limits(self):
        self.assertAlmostEqual(capacitance(*solve(100)),4,delta=.03)
        self.assertGreater(capacitance(*self.data),np.pi/self.g)
    def test_gradient(self):
        r,z=.8,.07; h=1e-5
        f=lambda r,z:field(r,z,self.g,*self.data)[0]
        np.testing.assert_allclose(field(r,z,self.g,*self.data)[1:],[-(f(r+h,z)-f(r-h,z))/(2*h),-(f(r,z+h)-f(r,z-h))/(2*h)],atol=1e-7)
    def test_laplace(self):
        r,z=.8,.07; h=1e-4
        e=lambda r,z:field(r,z,self.g,*self.data)
        div=( (r+h)*e(r+h,z)[1]-(r-h)*e(r-h,z)[1])/(2*h*r)+(e(r,z+h)[2]-e(r,z-h)[2])/(2*h)
        self.assertAlmostEqual(div,0,places=5)

if __name__=='__main__':
    gap=.4; data=solve(gap); e0=field(0,0,gap,*data)[2]
    print('C/(epsilon0 R):',capacitance(*data))
    print('r/R, |E|/|E_center|, u/u_center')
    for r in (0,.5,.8,1,1.2,1.5,2,3):
        v=abs(field(r,0,gap,*data)[2]/e0)
        print(f'{r:.1f} {v:.8f} {v*v:.8f}')
