"""
Correctly-rounded math functions for NumPy with a human-written
automatic port of [CORE-MATH].

The functions are externally vectorised with `numpy.vectorize` but are
internally scalar and so do not achieve vectorised performance.

[CORE-MATH]: https://core-math.gitlabpages.inria.fr/
"""

__all__ = ["float16", "float32", "float64"]

from . import float16, float32, float64
