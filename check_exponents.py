"""Finite checks for the estimates in the selection proof. Standard Python 3."""

from fractions import Fraction as F

def verify(d, K):
    gamma = F(1, 100 * (d + K)**3)
    rho = gamma / (8*d*K)
    beta = rho / (20*K)
    assert d*gamma + d*K*rho < F(1, 4*K)
    assert d*K*rho < gamma/4 and rho < gamma
    assert 2*K*beta < F(1, 2*K)
    cases = 0
    for s in range(3, K+1):
        r, q = min(d, s-1), 1+abs(d-s+1)
        assert (d-r+1)*(s-r) == q
        assert gamma/2 - q*rho >= rho/2 > (s-1)*beta
        for j in range(1, r):
            b, c = j+1, d-j
            assert c*(s-b) >= (r-j)*q
            assert (c*(s-b) == (r-j)*q) == (j == r-1)
            for ell in range(2, s):
                mask = s-ell + min(ell, b) - b
                gain = F((s-1)*mask, s-b) - (s-ell)
                expected = ell-1 if ell <= b else F((b-1)*(s-ell), s-b)
                assert gain == expected and gain >= F(1, K)
                assert gain-c*gamma-c*mask*rho > F(1, 2*K)
                cases += 1
    return cases

if __name__ == "__main__":
    total = sum(verify(d, K) for d in range(2, 17) for K in range(3, 20))
    print(f"Verified {total} overlap cases for 2 <= d <= 16, 3 <= K <= 19.")
