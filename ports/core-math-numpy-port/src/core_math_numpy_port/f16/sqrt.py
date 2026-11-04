# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/sqrt/sqrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


def cr_sqrtf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    out = cr_sqrtf16_vectorised(x)
    return out


def cr_sqrtf16_scalar(x: numpy.float16) -> numpy.float16:
    return (numpy.sqrt((x).astype(numpy.float32, casting="safe"))).astype(
        numpy.float16, casting="unsafe"
    )


cr_sqrtf16_vectorised = numpy.vectorize(
    cr_sqrtf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
