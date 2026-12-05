"""Benchmark H06: pulsos de onda plana de vácuo, tempo adimensional s."""
import unittest
import numpy as np
from scipy.integrate import solve_ivp

I = np.eye(2)
J = np.array([[0., -1.], [1., 0.]])
D = np.diag([1., -1.])
S = np.array([[0., 1.], [1., 0.]])


def primitive(s):
    if not 0. < s < 1.:
        return np.zeros((2, 2))
    a = 4*np.pi*s
    return np.sin(np.pi*s)**2*(np.cos(a)*D+np.sin(a)*S)


def tidal(s, eps):
    if not 0. < s < 1.:
        return np.zeros((2, 2))
    a = 4*np.pi*s
    b = np.sin(np.pi*s)**2
    db = np.pi*np.sin(2*np.pi*s)
    return eps*(db*(np.cos(a)*D+np.sin(a)*S)+4*np.pi*b*(-np.sin(a)*D+np.cos(a)*S))


def propagate(eps, omega=0., tol=1e-10):
    def rhs(s, z):
        a, v = z.reshape(2, 2, 2)
        return np.stack((v, -tidal(s, eps)@a)).ravel()
    sol = solve_ivp(rhs, (0., 1.), np.stack((I, omega*J)).ravel(),
                    rtol=tol, atol=tol/100, max_step=.01, dense_output=True)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def endpoint(eps, omega=0., tol=1e-10):
    return propagate(eps, omega, tol).y[:, -1].reshape(2, 2, 2)


def tail_caustic(a, v):
    # det(A+t V)=det(A)+t tr(adj(A)V)+t² det(V).
    adj = np.array([[a[1,1], -a[0,1]], [-a[1,0], a[0,0]]])
    roots = np.roots([np.linalg.det(v), np.trace(adj@v), np.linalg.det(a)])
    positive = [r.real for r in roots if abs(r.imag)<1e-9 and r.real>=0]
    return min(positive, default=np.inf)


class Checks(unittest.TestCase):
    def test_profile(self):
        for s in (.1,.3,.7):
            k = tidal(s, 1.)
            np.testing.assert_allclose(k, k.T)
            self.assertAlmostEqual(np.trace(k), 0.)
            h = 1e-6
            np.testing.assert_allclose(k, (primitive(s+h)-primitive(s-h))/(2*h), atol=1e-8)
        np.testing.assert_array_equal(tidal(1.1, 1.), np.zeros((2,2)))

    def test_zero_integrals(self):
        from scipy.integrate import quad_vec
        for fun in (primitive, lambda s: tidal(s, 1.)):
            np.testing.assert_allclose(quad_vec(fun, 0., 1.)[0], 0., atol=1e-12)
        np.testing.assert_allclose(quad_vec(lambda s: primitive(s)@primitive(s),0.,1.)[0],3*I/8,atol=1e-12)

    def test_free(self):
        a,v=endpoint(0., .2)
        np.testing.assert_allclose(a,I+.2*J,atol=1e-12)
        np.testing.assert_allclose(v,.2*J,atol=1e-12)
        self.assertTrue(np.isinf(tail_caustic(a,v)))

    def test_second_order(self):
        _,vp=endpoint(.01)
        _,vm=endpoint(-.01)
        np.testing.assert_allclose((vp+vm)/(.0002), -3*I/8, atol=1e-5)

    def test_wronskian(self):
        for omega in (0.,.2):
            sol=propagate(.2,omega)
            for s in (.2,.5,1.):
                a,v=sol.sol(s).reshape(2,2,2)
                np.testing.assert_allclose(a.T@v-v.T@a,2*omega*J,atol=1e-10)

    def test_convergence_and_tail(self):
        a,v=endpoint(.2)
        b,w=endpoint(.2,tol=1e-12)
        np.testing.assert_allclose(a,b,atol=1e-10)
        np.testing.assert_allclose(v,w,atol=1e-10)
        t=tail_caustic(a,v)
        self.assertTrue(np.isfinite(t))
        self.assertLess(abs(np.linalg.det(a+t*v)),1e-9)


def report():
    for eps in (.01,.05,.1,.2):
        a,v=endpoint(eps)
        print(f'eps={eps:.2f} detA={np.linalg.det(a):.9f} traceV/eps²={np.trace(v)/eps**2:.9f} tail_caustic={tail_caustic(a,v):.6f}')
    for omega in (0., .005,.02,.1):
        sol=propagate(.2,omega)
        a,v=sol.y[:,-1].reshape(2,2,2)
        dets=[np.linalg.det(sol.sol(s)[:4].reshape(2,2)) for s in np.linspace(0,1,501)]
        print(f'omega={omega:.3f} min_det_during={min(dets):.9f} tail_caustic={tail_caustic(a,v):.6f}')

if __name__ == '__main__':
    report()
