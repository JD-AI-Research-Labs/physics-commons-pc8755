"""Finite-frequency checks for the local test. Run with NumPy."""

import numpy as np


def check(n):
    w = 2*n
    c = np.sqrt(2.)
    phase = (np.arange(w)+0.5)*np.pi/w
    s = np.arange(2*w)
    x = s + .5
    C = np.cos(np.outer(x, phase))/np.sqrt(w)
    T = np.eye(2*w, k=1)
    T[-1, 0] = -1.
    G = T-T.T
    J = (-1.)**s[:, None]*G
    values, basis = np.linalg.eigh(J)
    B = (basis*np.sqrt(4*c*c-values**2)) @ basis.T
    zeta = .5*np.arctanh(np.sin(phase)/c)
    D = (basis*np.exp(.5*np.arctanh(values/(2*c)))) @ basis.T
    inv = np.linalg.inv(D)
    a = np.sin(phase)*np.sqrt(4*c*c-4*np.sin(phase)**2)
    g = 2*np.arcsinh(np.cos(phase))
    gap = g[:n, None]-g[None, n:]
    assert np.allclose(D @ C, C*np.cosh(zeta)-C[:, ::-1]*np.sinh(zeta))
    assert np.allclose(D @ B @ G @ inv, (2*c*np.eye(2*w)+J) @ G)
    for k in range(1, n):
        q = np.pi*k/w
        diag = np.sin(x*q)
        target = (diag[:, None]*(G @ B)+(B @ G)*diag)/2
        test = (C.T @ target @ C)[:n, n:]
        direct = np.eye(w, k=k)[:n, n:]
        assert np.allclose(test, -direct*(a[:n, None]+a[None, n:])/2)
        f = np.diag(np.cos(x*q))
        first = (C.T @ inv @ f @ D @ C)[:n, n:]
        second = (C.T @ D @ f @ inv @ C)[:n, n:]
        even = direct*np.cosh(zeta[:n, None]-zeta[None, n:])/2
        odd = first-even
        assert np.allclose(second, even-odd)
        assert np.allclose(odd[np.abs(phase[:n,None]+phase[None,n:]-np.pi) > q+1e-10], 0.)
        damp = np.exp(-gap/2)
        assert np.allclose((first*(1+damp**2)+second*2*damp)/4,
                           even*((1+damp)/2)**2+odd*((1-damp)/2)**2)
    return n-1


if __name__ == "__main__":
    print(sum(check(n) for n in range(2, 18)), "frequency checks passed")
