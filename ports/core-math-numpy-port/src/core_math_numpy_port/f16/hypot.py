# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/hypot/hypotf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


def is_qnan(u: numpy.uint16) -> numpy.int32:
    return numpy.uint32(
        (numpy.int32(32256))
        <= (((u).astype(numpy.int32, casting="safe")) & (numpy.int32(32767)))
    )


def is_inf(u: numpy.uint16) -> numpy.int32:
    return numpy.uint32(
        (((u).astype(numpy.int32, casting="safe")) == (numpy.int32(31744)))
        or (((u).astype(numpy.int32, casting="safe")) == (numpy.int32(64512)))
    )


def cr_hypotf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
    y: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    out = cr_hypotf16_vectorised(x, y)
    return out


def cr_hypotf16_scalar(x: numpy.float16, y: numpy.float16) -> numpy.float16:
    sx: numpy.float16 = numpy.float16(0)
    sx = x
    sy: numpy.float16 = numpy.float16(0)
    sy = y
    tx: numpy.float64 = numpy.float64(0)
    tx = (x).astype(numpy.float64, casting="safe")
    ty: numpy.float64 = numpy.float64(0)
    ty = (y).astype(numpy.float64, casting="safe")
    ret: numpy.float64 = numpy.float64(0)
    ret = numpy.sqrt(((tx) * (tx)) + ((ty) * (ty)))
    if ((is_inf((sx).view(numpy.uint16))) != (numpy.int32(0))) and (
        (is_qnan((sy).view(numpy.uint16))) != (numpy.int32(0))
    ):
        return ((tx) * (tx)).astype(numpy.float16, casting="unsafe")

    if ((is_inf((sy).view(numpy.uint16))) != (numpy.int32(0))) and (
        (is_qnan((sx).view(numpy.uint16))) != (numpy.int32(0))
    ):
        return ((ty) * (ty)).astype(numpy.float16, casting="unsafe")

    return (ret).astype(numpy.float16, casting="unsafe")


cr_hypotf16_vectorised = numpy.vectorize(
    cr_hypotf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
