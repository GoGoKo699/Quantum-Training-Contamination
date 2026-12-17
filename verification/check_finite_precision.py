"""Independent finite checks for the QTC star-swap / rare-tail proof.

Dense matrices with deterministic complex examples check the actual POVM,
phase averaging, compatibility and all ordered swap expectations. Integer
hook-content branch weights independently check the inherited likelihood,
weighted Bayes tail error and Markov bound. Not a substitute for the theorem.
"""
from __future__ import annotations

import itertools
import math
from fractions import Fraction
from functools import lru_cache
import numpy as np

TOL = 4e-10
RNG = np.random.default_rng(20261217)


def tensor_power(x, n):
    u = np.ones((1, 1), dtype=complex)
    for _ in range(n):
        u = np.kron(u, x)
    return u


def swap_matrix(d, n, i, k):
    size = d**n
    coords = np.array(list(np.ndindex((d,) * n))).T
    coords[[i, k]] = coords[[k, i]]
    perm = np.ravel_multi_index(coords, (d,) * n)
    return np.eye(size, dtype=complex)[perm]


def expect(effect, state):
    v = np.trace(effect @ state)
    assert abs(v.imag) < TOL
    return float(v.real)


def matrix_checks():
    count = 0
    max_moment_error = 0.0
    max_dephasing_error = 0.0
    for d, n in [(2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
        swaps = [swap_matrix(d, n + 1, k, n) for k in range(n)]
        j = sum(swaps)
        x = j / n
        vals_j, basis = np.linalg.eigh(j)
        assert np.max(abs(vals_j - np.rint(vals_j))) < TOL
        # Eigenvalues of J are integers. Use spectral thresholds avoiding
        # numerical ties when testing exact threshold effects.
        for _ in range(4):
            z = RNG.normal(size=(d, d)) + 1j * RNG.normal(size=(d, d))
            u, _ = np.linalg.qr(z)
            spectrum = RNG.dirichlet(np.ones(d))
            rho = (u * spectrum) @ u.conj().T
            train = tensor_power(rho, n)
            for ell, lam in enumerate(spectrum):
                vec = u[:, ell]
                test = np.outer(vec, vec.conj())
                state = np.kron(train, test)
                for i in range(n):
                    max_moment_error = max(max_moment_error, abs(expect(swaps[i], state) - lam))
                    for k in range(n):
                        val = expect(swaps[i] @ swaps[k], state)
                        max_moment_error = max(max_moment_error, abs(val - (1.0 if i == k else lam**2)))
                m1 = expect(x, state)
                var = expect(x @ x, state) - m1**2
                max_moment_error = max(max_moment_error, abs(m1 - lam), abs(var - (1-lam**2)/n))
                count += 1

            # Independently generate a compatible mixture with arbitrary
            # phases. Construct a from its exact rank-one domination bound.
            p = RNG.dirichlet(np.ones(d))
            phases = np.exp(2j * np.pi * RNG.random(d))
            psi = u @ (np.sqrt(p) * phases)
            pure = np.outer(psi, psi.conj())
            a = min(0.8, 0.8 / np.sum(p/spectrum))
            contaminant = (rho - a*pure) / (1-a)
            assert abs(np.trace(contaminant) - 1) < TOL
            assert np.linalg.eigvalsh(contaminant)[0] >= -TOL
            deph = (u * p) @ u.conj().T
            for t in (0.24, 0.57, max(n**(-1/3), d**(-1/2))):
                mask = np.rint(vals_j).astype(int) >= math.ceil(n*t-1e-12)
                effect = basis[:, mask] @ basis[:, mask].conj().T
                true_response = expect(effect, np.kron(train, pure))
                deph_response = expect(effect, np.kron(train, deph))
                max_dephasing_error = max(max_dephasing_error, abs(true_response - deph_response))
                false = expect(effect, np.kron(train, np.eye(d)/d))
                miss = 1-true_response
                assert miss <= 2*t/a + 2/(a*n*t) + TOL
                assert false <= 2/(d*t)+4/(n*t*t)+TOL
                count += 1
    assert max_moment_error < TOL
    assert max_dephasing_error < TOL
    return {"cases": count, "max_moment_error": max_moment_error, "max_dephasing_error": max_dephasing_error}


def phase_compatibility_checks():
    count = 0
    worst_min_eigenvalue = 0.0
    for a, d, r in itertools.product((0.05, 0.25, 0.5, 0.8, 0.95), (4, 7, 12), (1, 2, 3)):
        if r > d-1:
            continue
        s = (1-a)/2
        v = 1-s
        kappa = min(1/16, s/2*(1/a-1/v))
        b = kappa/r
        z = RNG.normal(size=(d-1,r)) + 1j*RNG.normal(size=(d-1,r))
        u, _ = np.linalg.qr(z)
        q = np.zeros((d,d), complex)
        q[1:,1:] = u @ u.conj().T
        rho = s*q/r
        rho[0,0] += v
        # Exact finite ensemble over columns with ± phase gives the same
        # phase average as the Haar unit vector prior.
        mean = np.zeros((d,d), complex)
        for k in range(r):
            for sign in (-1, 1):
                psi = np.concatenate(([math.sqrt(1-b)], sign*math.sqrt(b)*u[:,k]))
                pure = np.outer(psi, psi.conj())
                sigma = (rho-a*pure)/(1-a)
                mineig = np.linalg.eigvalsh(sigma)[0]
                worst_min_eigenvalue = min(worst_min_eigenvalue,mineig)
                assert mineig >= -TOL
                assert abs(np.trace(sigma)-1) < TOL
                mean += pure/(2*r)
                count += 1
        target = b*q/r
        target[0,0] += 1-b
        assert np.max(abs(mean-target)) < TOL
    return {"witnesses": count, "worst_min_contaminant_eigenvalue": worst_min_eigenvalue}


@lru_cache(None)
def partitions(n, max_rows, max_part=None):
    if n == 0:
        return ((),)
    if max_rows == 0:
        return ()
    if max_part is None:
        max_part = n
    out = []
    for x in range(min(n,max_part),1-1,-1):
        for y in partitions(n-x,max_rows-1,x):
            out.append((x,)+y)
    return tuple(out)


@lru_cache(None)
def hooks(lam):
    return math.prod(lam[i]-j+sum(row>j for row in lam[i+1:]) for i in range(len(lam)) for j in range(lam[i]))


@lru_cache(None)
def f_dim(lam):
    return math.factorial(sum(lam))//hooks(lam)


@lru_cache(None)
def u_dim(lam, ambient):
    return math.prod(ambient+j-i for i in range(len(lam)) for j in range(lam[i]))//hooks(lam)


def successors(lam):
    for i in range(len(lam)+1):
        if i == len(lam):
            yield lam+(1,), -i
        elif i == 0 or lam[i]<lam[i-1]:
            yield lam[:i]+(lam[i]+1,)+lam[i+1:], lam[i]-i


def exact_tail_checks():
    count = 0
    for n,r,d in itertools.product(range(0,21), range(1,5), (5,9,17,64)):
        D = d-1
        if 2*r > D:
            continue
        moments = [Fraction(0), Fraction(0)]
        mean_j = Fraction(0)
        for a in (Fraction(1,4),Fraction(1,2),Fraction(9,10)):
            s = (1-a)/2
            v = 1-s
            kappa = min(Fraction(1,16), s/2*(1/a-1/v))
            b = kappa/r
            w = Fraction(D,d)
            assert (1-b)/v+b*r/s <= 1/a
            sum0=sum1=acc1=weighted=mean_j=Fraction(0)
            for lam in partitions(n,r):
                # Direct probabilities from representation dimensions.
                f_l = f_dim(lam)
                dr = u_dim(lam,r)
                dD = u_dim(lam,D)
                weight = Fraction(f_l*dr,r**n)
                row0=row1=Fraction(0)
                for mu,c in successors(lam):
                    p0 = weight * Fraction(u_dim(mu,D),D*dD)
                    p1 = weight * Fraction(u_dim(mu,r),r*dr)
                    ell = Fraction(D*(r+c),r*(D+c))
                    assert c >= -r and D+c>0
                    assert p1==p0*ell
                    assert ell<=2*Fraction(r+c,r)
                    row0 += p0
                    row1 += p1
                    mean_j += c*p1
                    if b*p1 >= w*p0:
                        acc1 += p1
                    weighted += min(b*p1,w*p0)/2
                assert row0==row1==weight
                sum0+=row0
                sum1+=row1
            assert sum0==sum1==1
            assert mean_j==Fraction(n,r)
            assert acc1<=4*kappa*(Fraction(1,r)+Fraction(n,r**3))
            if n <= r**3:
                assert acc1<=Fraction(1,2)
                assert weighted>=b/4
            count += 1
    return {"cases": count}


def run_checks():
    return {"status": "passed", "dense_matrix": matrix_checks(), "phase_compatibility": phase_compatibility_checks(), "weighted_tail": exact_tail_checks(), "scope": "Finite representative cases; analytic theorem is separate."}


def main():
    import json
    print(json.dumps(run_checks(), indent=2))


if __name__ == '__main__':
    main()
