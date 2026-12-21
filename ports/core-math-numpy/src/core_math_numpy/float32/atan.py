# Correctly-rounded arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atan/atanf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atan(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded arc-tangent of binary32 value."""
    return atan_vectorised(x)


def atan_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    pi2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pi2 = numpy.array(numpy.float64(1.5707963267948966))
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
    ta: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ta = numpy.array(((t).view(numpy.uint32)) & (numpy.uint32(2147483647)))
    if (ta) >= (numpy.uint32(1282409752)):
        if (ta) > (numpy.uint32(2139095040)):
            return numpy.array((x) + (x))

        return numpy.array(
            (numpy.copysign(pi2, (x).astype(numpy.float64, casting="safe"))).astype(
                numpy.float32, casting="unsafe"
            )
        )

    if (e) < (numpy.int32(114)):
        if (e) < (numpy.int32(102)):
            if (((t).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            res = numpy.array(
                utils.mul_add_float32(
                    numpy.array(-(x)), numpy.array(numpy.abs(x)), numpy.array(x)
                )
            )
            return numpy.array(res)

        return numpy.array(
            utils.mul_add_float32(
                numpy.array((numpy.float32(-0.33333334)) * (x)),
                numpy.array((x) * (x)),
                numpy.array(x),
            )
        )

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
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
    cn: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(0.33000489885804146),
            numpy.float64(0.8269936260181494),
            numpy.float64(0.7536692267812706),
            numpy.float64(0.3041250206581639),
            numpy.float64(0.052585465033265374),
            numpy.float64(0.0030928116297212196),
            numpy.float64(2.6680447001914062e-5),
        ]
    )
    cd: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    cd = numpy.array(
        [
            numpy.float64(0.3300048988580414),
            numpy.float64(0.9369952589708292),
            numpy.float64(1.0),
            numpy.float64(0.4972028591750377),
            numpy.float64(0.1155090060414157),
            numpy.float64(0.0109022453539874),
            numpy.float64(0.00027322693677761577),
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
    cn6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cn6 = numpy.array((cn)[numpy.uintp(6)])
    cn0 = numpy.array((cn0) + ((z4) * (cn2)))
    cn4 = numpy.array((cn4) + ((z4) * (cn6)))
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
    if (gt) == (numpy.int32(0)):
        return numpy.array((r).astype(numpy.float32, casting="unsafe"))

    r = numpy.array(
        ((numpy.copysign(numpy.float64(0.008296326794896619), z)) - (r))
        + (numpy.copysign(numpy.float64(1.5625), z))
    )
    return numpy.array((r).astype(numpy.float32, casting="unsafe"))


atan_vectorised = numpy.vectorize(
    atan_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
