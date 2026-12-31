# Correctly-rounded square root function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ab72c7588dd7a65314688efb6c2cacd134a2460c/src/binary16/sqrt/sqrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["sqrt"]

import numpy

from .. import _utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def sqrt(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded square root function for binary16 value."""
    return sqrt_vectorised(x)  # type: ignore[return-value]


def sqrt_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    return numpy.array(
        (numpy.sqrt((x).astype(numpy.float32, casting="safe"))).astype(
            numpy.float16, casting="unsafe"
        )
    )


sqrt_vectorised = numpy.vectorize(
    sqrt_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
