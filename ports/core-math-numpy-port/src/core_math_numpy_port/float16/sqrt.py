# Correctly-rounded square root function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ab72c7588dd7a65314688efb6c2cacd134a2460c/src/binary16/sqrt/sqrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_sqrtf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded square root function for binary16 value."""
    return cr_sqrtf16_vectorised(x)


def cr_sqrtf16_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    return numpy.array(
        (numpy.sqrt((x).astype(numpy.float32, casting="safe"))).astype(
            numpy.float16, casting="unsafe"
        )
    )


cr_sqrtf16_vectorised = numpy.vectorize(
    cr_sqrtf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
