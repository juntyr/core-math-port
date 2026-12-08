# Correctly-rounded reciprocal square root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/e362598277cb03efd5de6e4fb78cea830a10f1a6/src/binary32/rsqrt/rsqrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_rsqrtf(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded reciprocal square root of binary32 value."""
    return cr_rsqrtf_vectorised(x)


def cr_rsqrtf_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    xd = numpy.array((x).astype(numpy.float64, casting="safe"))
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    ix = numpy.array(x)
    if (((ix).view(numpy.uint32)) >= (numpy.uint32(2139095040))) or (
        ((ix).view(numpy.uint32)) == (numpy.uint32(0))
    ):
        if (((ix).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
            return numpy.array((numpy.float32(1.0)) / (x))

        if (((ix).view(numpy.uint32)) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            ix = numpy.array(
                (((ix).view(numpy.uint32)) & (numpy.uint32(2147483647))).view(
                    numpy.float32
                )
            )
            if ((ix).view(numpy.uint32)) > (numpy.uint32(2139095040)):
                return numpy.array((x) + (x))

            return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

        if (((ix).view(numpy.uint32)) << (numpy.uint32(9))) == (numpy.uint32(0)):
            return numpy.array(numpy.float32(0.0))

        return numpy.array((x) + (x))

    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    c = numpy.array(numpy.float64(1.0))
    sq: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    sq = numpy.array(numpy.sqrt(xd))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    m = numpy.array(((ix).view(numpy.uint32)) << (numpy.uint32(8)))
    if (
        (((ix).view(numpy.uint32)) == (numpy.uint32(3112490)))
        or ((m) == (numpy.uint32(3187189760)))
    ) or ((m) == (numpy.uint32(1438104832))):
        c = numpy.array(numpy.float64(0.9999999999999998))

    return numpy.array(((sq) * ((c) / (xd))).astype(numpy.float32, casting="unsafe"))


cr_rsqrtf_vectorised = numpy.vectorize(
    cr_rsqrtf_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
