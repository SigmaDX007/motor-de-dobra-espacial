"""H06: benchmark de ondas planas de vácuo; tempo adimensional s=k*tau."""
import unittest
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

J = np.array([[0., -1.], [1., 0.]])
I = np.eye(2)
Z = np.zeros((2, 2))
D0 = np.diag([1., -1.])


def rotation(a):
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


def tidal(s, q):
    r = rotation(q*s)
    k = np.zeros((3, 3))
    k[:2, :2] = r @ D0 @ r.T
    return k


def generator(q):
    return np.block([[Z, I], [q*q*I-D0, -2*q*J]])


def exact_jacobi(s, q):
    # X(0)=I, X'(0)=0 in the inertial frame.
    y = expm(generator(q)*s) @ np.vstack((I, -q*J))
    r = rotation(q*s)
    a, b = np.eye(3), np.zeros((3, 3))
    a[:2, :2] = r @ y[:2]
    b[:2, :2] = r @ (y[2:] + q*J@y[:2])
    return a, b


def numerical(q, end=8., rtol=1e-10, atol=1e-12):
    def rhs(s, z):
        a, b = z.reshape(2, 3, 3)
        return np.stack((b, -tidal(s, q) @ a)).ravel()

    def caustic(s, z):
        return np.linalg.det(z[:9].reshape(3, 3))

    return solve_ivp(rhs, (0., end), np.stack((np.eye(3), np.zeros((3, 3)))).ravel(),
                     rtol=rtol, atol=atol, max_step=.025, dense_output=True,
                     events=caustic)


class Checks(unittest.TestCase):
    def test_trace_and_symmetry(self):
        for s in (0., .7, 2.):
            k = tidal(s, 1.5)
            np.testing.assert_allclose(k, k.T, atol=1e-14)
            self.assertAlmostEqual(np.trace(k), 0.)
            np.testing.assert_allclose(np.linalg.eigvalsh(k), [-1, 0, 1], atol=1e-14)

    def test_spectrum(self):
        for q in (.5, 1.5, 2.):
            vals = np.linalg.eigvals(generator(q))
            self.assertLess(np.max(np.abs((vals**2+q*q)**2-1)), 1e-10)

    def test_exact_vs_ode(self):
        for q in (.5, 1.5, 2.):
            sol = numerical(q, 3.)
            self.assertTrue(sol.success)
            for s in (.1, 1., 3.):
                np.testing.assert_allclose(sol.sol(s).reshape(2, 3, 3), exact_jacobi(s, q), rtol=2e-8, atol=1e-9)

    def test_raychaudhuri(self):
        for s in (.2, .5, .9):
            a, b = exact_jacobi(s, 1.5)
            l = b @ np.linalg.inv(a)
            np.testing.assert_allclose(l, l.T, atol=1e-12)
            theta = np.trace(l)
            shear = l-theta*np.eye(3)/3
            h = 1e-5
            def expansion(t):
                x, v = exact_jacobi(t, 1.5)
                return np.trace(v @ np.linalg.inv(x))
            fd = (expansion(s+h)-expansion(s-h))/(2*h)
            self.assertAlmostEqual(fd, -theta**2/3-np.trace(shear@shear), places=7)

    def test_early_volume(self):
        s = .01
        a, _ = exact_jacobi(s, 1.5)
        self.assertLess(abs((1-np.linalg.det(a))/s**4-1/6), 1e-4)

    def test_caustic_convergence(self):
        q = 1.5
        a = numerical(q, 8., 1e-9, 1e-11).t_events[0]
        b = numerical(q, 8., 1e-11, 1e-13).t_events[0]
        self.assertGreater(len(b), 0)
        self.assertLess(abs(a[0]-b[0]), 1e-7)


def report():
    print('q, max_real_eigenvalue, det_A_at_1, first_caustic_s')
    for q in (.5, 1., 1.5, 2., 3.):
        vals = np.linalg.eigvals(generator(q))
        a, _ = exact_jacobi(1., q)
        events = numerical(q, 8.).t_events[0]
        first = f'{events[0]:.8f}' if len(events) else 'not detected in [0,8]'
        print(f'{q:.1f}, {max(vals.real):.8f}, {np.linalg.det(a):.8f}, {first}')


if __name__ == '__main__':
    report()
