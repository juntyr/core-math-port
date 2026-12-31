"""
Correctly-rounded math functions for the [Array API] with a human-written
automatic port of [CORE-MATH].

The functions are fully vectorised.

[Array API]: https://data-apis.org/array-api/
[CORE-MATH]: https://core-math.gitlabpages.inria.fr/
"""

__all__ = ["float16", "float32", "float64"]

from . import float16, float32, float64
