# Correctly-rounded hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanh/tanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def tanh(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded hyperbolic tangent function for binary32 value."""
    return tanh_vectorised(x)


def tanh_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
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

        ir: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
        ir = numpy.array([numpy.float32(1.0), numpy.float32(-1.0)])
        return numpy.array(
            (ir)[((ux) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")]
        )

    if (e) < (numpy.int32(115)):
        if (e) < (numpy.int32(102)):
            if ((ux) << (numpy.uint32(1))) == (numpy.uint32(0)):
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

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        x2 = numpy.array((x) * (x))
        return numpy.array(
            utils.mul_add_float32(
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
    cn: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.14869591254532963),
            numpy.float64(0.00551287098907202),
            numpy.float64(7.653349704714027e-5),
            numpy.float64(4.4724281332217524e-7),
            numpy.float64(1.0666590627970085e-9),
            numpy.float64(8.352093632538344e-13),
            numpy.float64(9.376645859884988e-17),
        ]
    )
    cd: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    cd = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.4820292458786627),
            numpy.float64(0.03285595294862704),
            numpy.float64(0.0007262056643542124),
            numpy.float64(6.510296665448557e-6),
            numpy.float64(2.4619801106746077e-8),
            numpy.float64(3.5204157099784045e-11),
            numpy.float64(1.2726168760182741e-14),
        ]
    )
    n0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n0 = numpy.array(((cn)[numpy.uintp(0)]) + ((z2) * ((cn)[numpy.uintp(1)])))
    n2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n2 = numpy.array(((cn)[numpy.uintp(2)]) + ((z2) * ((cn)[numpy.uintp(3)])))
    n4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n4 = numpy.array(((cn)[numpy.uintp(4)]) + ((z2) * ((cn)[numpy.uintp(5)])))
    n6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    n6 = numpy.array(((cn)[numpy.uintp(6)]) + ((z2) * ((cn)[numpy.uintp(7)])))
    n0 = numpy.array((n0) + ((z4) * (n2)))
    n4 = numpy.array((n4) + ((z4) * (n6)))
    n0 = numpy.array((n0) + ((z8) * (n4)))
    d0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d0 = numpy.array(((cd)[numpy.uintp(0)]) + ((z2) * ((cd)[numpy.uintp(1)])))
    d2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d2 = numpy.array(((cd)[numpy.uintp(2)]) + ((z2) * ((cd)[numpy.uintp(3)])))
    d4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d4 = numpy.array(((cd)[numpy.uintp(4)]) + ((z2) * ((cd)[numpy.uintp(5)])))
    d6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d6 = numpy.array(((cd)[numpy.uintp(6)]) + ((z2) * ((cd)[numpy.uintp(7)])))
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
