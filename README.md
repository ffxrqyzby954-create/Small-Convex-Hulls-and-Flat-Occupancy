# Simultaneous bounds for small convex hulls and flat occupancy

**Zhouding Liu** · Research preprint

[Paper](Flat_Occupancy.pdf) · [LaTeX source](Flat_Occupancy.tex) · [Exponent checks](check_exponents.py)

For fixed $d$ and $K$, one set of $n$ points in the unit cube satisfies both bounds below for every subset $S$ of size $3\le s\le K$. Write $L_s=n^{1-s}\log n$.

- The convex hull has volume at least a constant times $L_s^{1/(1+|d-s+1|)}$ in dimension $\min(d,s-1)$.
- For every affine $j$-flat, at least one point of $S$ is at distance at least a constant times $L_s^{1/((d-j)(s-j-1))}$ when $1\le j<\min(d,s-1)$.

The volume estimate addresses the simultaneous question in [Lefmann (2006)](https://doi.org/10.1007/11775096_17), including $d\ge3$ and $s>d+1$. The line estimate gives a logarithmic improvement of the power bound in [Carbery (2009)](https://doi.org/10.1112/jlms/jdn086) at fixed occupancy. The paper does not determine the sharp order of the discrete tube problem. It gives prior results for the plane and for simplices in Section 1.

Run `python3 check_exponents.py` for finite checks of the exponents in Section 4. The argument for general parameters is in the paper. Run `pdflatex Flat_Occupancy.tex` twice to compile.
