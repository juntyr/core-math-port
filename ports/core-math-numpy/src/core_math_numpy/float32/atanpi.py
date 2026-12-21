# Correctly-rounded half-revolution arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanpi/atanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atanpi(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded half-revolution arc-tangent of binary32 value."""
    return atanpi_vectorised(x)


def atanpi_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        ((((t).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255))).view(
            numpy.int32
        )
    )
    gt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    gt = numpy.array(numpy.uint32((e) >= (numpy.int32(127))))
    if (e) > (numpy.int32(151)):
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        f = numpy.array(numpy.copysign(numpy.float32(0.5), x))
        if (e) == (numpy.int32(255)):
            if (((t).view(numpy.uint32)) << (numpy.uint32(9))) != (numpy.uint32(0)):
                return numpy.array((x) + (x))

            return numpy.array(f)

        if (numpy.abs(x)) >= (numpy.float32(2.707881e37)):
            return numpy.array((f) - (numpy.copysign(numpy.float32(1.4901161e-8), x)))
        else:
            return numpy.array((f) - ((numpy.float32(0.31830987)) / (x)))

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    if (e) < (numpy.int32(114)):
        sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sx = numpy.array((z) * (numpy.float64(0.3183098861837907)))
        if (e) < (numpy.int32(102)):
            return numpy.array((sx).astype(numpy.float32, casting="unsafe"))

        return numpy.array(
            (
                (sx) - (((numpy.float64(0.3333333333333333)) * (sx)) * ((z) * (z)))
            ).astype(numpy.float32, casting="unsafe")
        )

    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) & (numpy.uint32(2147483647)))
    if (ax) == (numpy.uint32(1067608029)):
        return numpy.array(
            (numpy.copysign(numpy.float32(0.28753668), x))
            - (numpy.copysign(numpy.float32(2.7755576e-17), x))
        )

    if (ax) == (numpy.uint32(1063859505)):
        return numpy.array(
            (numpy.copysign(numpy.float32(0.23518063), x))
            + (numpy.copysign(numpy.float32(3.7252903e-9), x))
        )

    if (ax) == (numpy.uint32(1065353216)):
        return numpy.array(numpy.copysign(numpy.float32(0.25), x))

    if (gt) != (numpy.int32(0)):
        z = numpy.array((numpy.float64(1.0)) / (z))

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
    cn: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(0.31830988618379064),
            numpy.float64(0.7250620755086127),
            numpy.float64(0.5797844040060893),
            numpy.float64(0.193473170705847),
            numpy.float64(0.02469825010811925),
            numpy.float64(0.0008063015432615248),
        ]
    )
    cd: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    cd = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(2.6111830231477096),
            numpy.float64(2.4918407653440666),
            numpy.float64(1.0590480183430666),
            numpy.float64(0.19415473041607811),
            numpy.float64(0.012196596718179518),
            numpy.float64(0.00011321825378267113),
        ]
    )
    cn0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cn0 = numpy.array(((cn)[numpy.uintp(0)]) + ((z2) * ((cn)[numpy.uintp(1)])))
    cn2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cn2 = numpy.array(((cn)[numpy.uintp(2)]) + ((z2) * ((cn)[numpy.uintp(3)])))
    cn4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cn4 = numpy.array(((cn)[numpy.uintp(4)]) + ((z2) * ((cn)[numpy.uintp(5)])))
    cn0 = numpy.array((cn0) + ((z4) * (cn2)))
    cn0 = numpy.array((cn0) + ((z8) * (cn4)))
    cn0 = numpy.array((cn0) * (z))
    cd0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cd0 = numpy.array(((cd)[numpy.uintp(0)]) + ((z2) * ((cd)[numpy.uintp(1)])))
    cd2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cd2 = numpy.array(((cd)[numpy.uintp(2)]) + ((z2) * ((cd)[numpy.uintp(3)])))
    cd4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cd4 = numpy.array(((cd)[numpy.uintp(4)]) + ((z2) * ((cd)[numpy.uintp(5)])))
    cd6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cd6 = numpy.array((cd)[numpy.uintp(6)])
    cd0 = numpy.array((cd0) + ((z4) * (cd2)))
    cd4 = numpy.array((cd4) + ((z4) * (cd6)))
    cd0 = numpy.array((cd0) + ((z8) * (cd4)))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((cn0) / (cd0))
    if (gt) != (numpy.int32(0)):
        r = numpy.array((numpy.copysign(numpy.float64(0.5), z)) - (r))

    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


atanpi_vectorised = numpy.vectorize(
    atanpi_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
