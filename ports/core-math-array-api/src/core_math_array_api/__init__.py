"""
Human-written automatic Python [array API] port of [CORE-MATH],
providing correctly-rounded math functions.

The port uses `numpy.vectorize` but is internally scalar and does not achieve
vectorised performance.

[array API]: https://data-apis.org/array-api/
[CORE-MATH]: https://core-math.gitlabpages.inria.fr/
"""

__all__ = ["float16", "float32", "float64"]

from . import float16, float32, float64
