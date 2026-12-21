# Correctly-rounded tangent of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanpi/tanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tanpi(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded tangent of binary32 value for angles in half-revolutions"""
    return tanpi_vectorised(x)


def tanpi_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ix = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    e = numpy.array(((ix).view(numpy.uint32)) & (numpy.uint32(2139095040)))
    if (e) > (numpy.uint32(1258291200)):
        if (e) == (numpy.uint32(2139095040)):
            if (((ix).view(numpy.uint32)) << (numpy.uint32(9))) == (numpy.uint32(0)):
                return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

            return numpy.array((x) + (x))

        return numpy.array(
            (
                numpy.copysign(
                    numpy.float64(0.0), (x).astype(numpy.float64, casting="safe")
                )
            ).astype(numpy.float32, casting="unsafe")
        )

    x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x4 = numpy.array((numpy.float32(4.0)) * (x))
    nx4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    nx4 = numpy.array(numpy.rint(x4))
    dx4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    dx4 = numpy.array((x4) - (nx4))
    ni: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ni = numpy.array(numpy.rint(x))
    zf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    zf = numpy.array((x) - (ni))
    if (dx4) == (numpy.float32(0.0)):
        k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        k = numpy.array((x4).astype(numpy.int32, casting="unsafe"))
        if ((k) & (numpy.int32(1))) != (numpy.int32(0)):
            return numpy.array(numpy.copysign(numpy.float32(1.0), zf))

        k = numpy.array((k) & (numpy.int32(6)))
        if (k) == (numpy.int32(0)):
            return numpy.array(numpy.copysign(numpy.float32(0.0), x))

        if (k) == (numpy.int32(4)):
            return numpy.array(-(numpy.copysign(numpy.float32(0.0), x)))

        if (k) == (numpy.int32(2)):
            return numpy.array(numpy.float32(numpy.inf))

        return numpy.array(numpy.float32(-numpy.inf))

    ix = numpy.array(zf)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    a = numpy.array(((ix).view(numpy.uint32)) & (numpy.uint32(2147483647)))
    if (a) == (numpy.uint32(1049835522)):
        return numpy.array(
            (numpy.copysign(numpy.float32(1.2687947), zf))
            + (numpy.copysign(numpy.float32(2.9802322e-8), zf))
        )

    if (a) == (numpy.uint32(955410053)):
        return numpy.array(
            (numpy.copysign(numpy.float32(0.00036312273), zf))
            + (numpy.copysign(numpy.float32(7.275958e-12), zf))
        )

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((zf).astype(numpy.float64, casting="safe"))
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    cn: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(0.7853981633974484),
            numpy.float64(-0.2805387264887832),
            numpy.float64(0.02201158908691473),
            numpy.float64(-0.00023103959012326923),
        ]
    )
    cd: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    cd = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(-0.6470611340915767),
            numpy.float64(0.0973140255480054),
            numpy.float64(-0.0032269805489163333),
        ]
    )
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(
        (
            ((z) - ((z) * (z2)))
            * (
                (((cn)[numpy.uintp(0)]) + ((z2) * ((cn)[numpy.uintp(1)])))
                + ((z4) * (((cn)[numpy.uintp(2)]) + ((z2) * ((cn)[numpy.uintp(3)]))))
            )
        )
        / (
            (
                (((cd)[numpy.uintp(0)]) + ((z2) * ((cd)[numpy.uintp(1)])))
                + ((z4) * (((cd)[numpy.uintp(2)]) + ((z2) * ((cd)[numpy.uintp(3)]))))
            )
            * ((numpy.float64(0.25)) - (z2))
        )
    )
    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


tanpi_vectorised = numpy.vectorize(
    tanpi_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
