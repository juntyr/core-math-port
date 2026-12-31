# Correctly-rounded hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanh/tanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanh"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [numpy.float32(1.0), numpy.float32(-1.0)], shape=(2,), dtype=numpy.float32
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tanh(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded hyperbolic tangent function for binary32 value."""
    return tanh_vectorised(x)  # type: ignore[return-value]


def tanh_scalar(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (((ux) >> (numpy.uint32(23))) & (numpy.uint32(255))).view(numpy.int32)
    )
    if (e) == (numpy.int32(255)):
        if ((ux) << (numpy.uint32(9))) != (numpy.uint32(0)):
            return numpy.array((x) + (x))

        return numpy.array(
            (lut)[((ux) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")]
        )

    if (e) < (numpy.int32(115)):
        if (e) < (numpy.int32(102)):
            if ((ux) << (numpy.uint32(1))) == (numpy.uint32(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            res = numpy.array(
                _utils.mul_add_float32(
                    numpy.array(-(x)), numpy.array(numpy.abs(x)), numpy.array(x)
                )
            )
            return numpy.array(res)

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        x2 = numpy.array((x) * (x))
        return numpy.array(
            _utils.mul_add_float32(
                numpy.array(x),
                numpy.array((numpy.float32(-0.33333334)) * (x2)),
                numpy.array(x),
            )
        )

    if ((ux) << (numpy.uint32(1))) > (numpy.uint32(2183158118)):
        return numpy.array(
            (numpy.copysign(numpy.float32(1.0), x))
            - (numpy.copysign(numpy.float32(2.9802322e-8), x))
        )

    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    z8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z8 = numpy.array((z4) * (z4))
    n0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n0 = numpy.array(
        (numpy.float64(1.0)) + ((z2) * (numpy.float64(0.14869591254532963)))
    )
    n2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n2 = numpy.array(
        (numpy.float64(0.00551287098907202))
        + ((z2) * (numpy.float64(7.653349704714027e-5)))
    )
    n4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n4 = numpy.array(
        (numpy.float64(4.4724281332217524e-7))
        + ((z2) * (numpy.float64(1.0666590627970085e-9)))
    )
    n6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n6 = numpy.array(
        (numpy.float64(8.352093632538344e-13))
        + ((z2) * (numpy.float64(9.376645859884988e-17)))
    )
    n0 = numpy.array((n0) + ((z4) * (n2)))
    n4 = numpy.array((n4) + ((z4) * (n6)))
    n0 = numpy.array((n0) + ((z8) * (n4)))
    d0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d0 = numpy.array(
        (numpy.float64(1.0)) + ((z2) * (numpy.float64(0.4820292458786627)))
    )
    d2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d2 = numpy.array(
        (numpy.float64(0.03285595294862704))
        + ((z2) * (numpy.float64(0.0007262056643542124)))
    )
    d4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d4 = numpy.array(
        (numpy.float64(6.510296665448557e-6))
        + ((z2) * (numpy.float64(2.4619801106746077e-8)))
    )
    d6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d6 = numpy.array(
        (numpy.float64(3.5204157099784045e-11))
        + ((z2) * (numpy.float64(1.2726168760182741e-14)))
    )
    d0 = numpy.array((d0) + ((z4) * (d2)))
    d4 = numpy.array((d4) + ((z4) * (d6)))
    d0 = numpy.array((d0) + ((z8) * (d4)))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(((z) * (n0)) / (d0))
    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


tanh_vectorised = numpy.vectorize(
    tanh_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
