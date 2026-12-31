# Correctly-rounded Euclidean distance function (hypot) for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/c765931fb285b2f5143556ccfb19c711f4bf3272/src/binary16/hypot/hypotf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["hypot"]

import numpy

from .. import _utils


def is_qnan(u: _utils.Scalar[numpy.uint16]) -> _utils.Scalar[numpy.int32]:
    u = numpy.array(u, copy=True)
    return numpy.array(
        (
            (numpy.int32(32256))
            <= (((u).astype(numpy.int32, casting="safe")) & (numpy.int32(32767)))
        ).astype(numpy.int32, casting="safe")
    )


def is_inf(u: _utils.Scalar[numpy.uint16]) -> _utils.Scalar[numpy.int32]:
    u = numpy.array(u, copy=True)
    return numpy.array(
        (
            (((u).astype(numpy.int32, casting="safe")) == (numpy.int32(31744)))
            or (((u).astype(numpy.int32, casting="safe")) == (numpy.int32(64512)))
        ).astype(numpy.int32, casting="safe")
    )


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def hypot(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
    y: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded Euclidean distance function (hypot) for binary16 value."""
    return hypot_vectorised(x, y)  # type: ignore[return-value]


def hypot_scalar(
    x: _utils.Scalar[numpy.float16], y: _utils.Scalar[numpy.float16]
) -> _utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    sx = numpy.array(x)
    sy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    sy = numpy.array(y)
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tx = numpy.array((x).astype(numpy.float64, casting="safe"))
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ty = numpy.array((y).astype(numpy.float64, casting="safe"))
    ret: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ret = numpy.array(numpy.sqrt(((tx) * (tx)) + ((ty) * (ty))))
    if ((is_inf(numpy.array((sx).view(numpy.uint16)))) != (numpy.int32(0))) and (
        (is_qnan(numpy.array((sy).view(numpy.uint16)))) != (numpy.int32(0))
    ):
        return numpy.array(((tx) * (tx)).astype(numpy.float16, casting="unsafe"))

    if ((is_inf(numpy.array((sy).view(numpy.uint16)))) != (numpy.int32(0))) and (
        (is_qnan(numpy.array((sx).view(numpy.uint16)))) != (numpy.int32(0))
    ):
        return numpy.array(((ty) * (ty)).astype(numpy.float16, casting="unsafe"))

    return numpy.array((ret).astype(numpy.float16, casting="unsafe"))


hypot_vectorised = numpy.vectorize(
    hypot_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
