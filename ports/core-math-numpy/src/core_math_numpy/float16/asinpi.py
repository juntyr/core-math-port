# Correctly-rounded half-revolution arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinpi/asinpif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

p0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.0),
        numpy.float32(0.16666782),
        numpy.float32(0.074875385),
        numpy.float32(0.04830135),
    ]
)
p1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.0000001),
        numpy.float32(0.1668241),
        numpy.float32(0.07166894),
        numpy.float32(0.0646708),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def asinpi(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded half-revolution arc-sine for binary16 value."""
    return asinpi_vectorised(x)


def asinpi_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (au) >= (numpy.uint32(1065353216)):
        if (au) == (numpy.uint32(1065353216)):
            return numpy.array(
                (
                    (numpy.float32(0.5))
                    if ((u) == (numpy.uint32(1065353216)))
                    else (numpy.float32(-0.5))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (((au) >> (numpy.uint32(23))) == (numpy.uint32(1023))) and (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array((x) + (x))

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    reduce: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    reduce = numpy.array(numpy.uint32((au) >= (numpy.uint32(1056964608))))
    if (reduce) != (numpy.int32(0)):
        if (au) == (numpy.uint32(1058054144)):
            return numpy.array(
                (
                    (numpy.float32(0.19110124))
                    if ((au) == (u))
                    else (numpy.float32(-0.19110124))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1059094528)):
            return numpy.array(
                (
                    (numpy.float32(0.21569826))
                    if ((au) == (u))
                    else (numpy.float32(-0.21569826))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1060937728)):
            return numpy.array(
                (
                    (numpy.float32(0.2636718))
                    if ((au) == (u))
                    else (numpy.float32(-0.2636718))
                ).astype(numpy.float16, casting="unsafe")
            )

        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            t = numpy.array(-(t))

        t = numpy.array(numpy.sqrt(((numpy.float32(1.0)) - (t)) * (numpy.float32(0.5))))
        w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        w = numpy.array(t)
        au = numpy.array(((w).view(numpy.uint32)) & (numpy.uint32(2147483647)))

    tt = numpy.array((t) * (t))
    if (au) < (numpy.uint32(1048576000)):
        if (au) <= (numpy.uint32(961085440)):
            return numpy.array(
                (
                    utils.mul_add_float32(
                        numpy.array(t),
                        numpy.array(numpy.float32(0.31830987)),
                        numpy.array((numpy.float32(2.9802322e-8)) * (t)),
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1040195584)):
            return numpy.array(
                (
                    (numpy.float32(0.039932255))
                    if ((au) == (u))
                    else (numpy.float32(-0.039932255))
                ).astype(numpy.float16, casting="unsafe")
            )

        c5 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p0)[numpy.uintp(3)]),
                numpy.array(tt),
                numpy.array((p0)[numpy.uintp(2)]),
            )
        )
        c3 = numpy.array(
            utils.mul_add_float32(
                numpy.array(c5), numpy.array(tt), numpy.array((p0)[numpy.uintp(1)])
            )
        )
        y = numpy.array(
            utils.mul_add_float32(
                numpy.array(c3), numpy.array((tt) * (t)), numpy.array(t)
            )
        )
    else:
        if (au) == (numpy.uint32(1052221440)):
            return numpy.array(
                (
                    (numpy.float32(0.116760306))
                    if ((au) == (u))
                    else (numpy.float32(-0.116760306))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1053081600)):
            return numpy.array(
                (
                    (numpy.float32(0.12554936))
                    if ((au) == (u))
                    else (numpy.float32(-0.12554936))
                ).astype(numpy.float16, casting="unsafe")
            )

        c5 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p1)[numpy.uintp(3)]),
                numpy.array(tt),
                numpy.array((p1)[numpy.uintp(2)]),
            )
        )
        c1 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p1)[numpy.uintp(1)]),
                numpy.array(tt),
                numpy.array((p1)[numpy.uintp(0)]),
            )
        )
        y = numpy.array(
            utils.mul_add_float32(
                numpy.array(c5), numpy.array((tt) * (tt)), numpy.array(c1)
            )
        )
        y = numpy.array((t) * (y))

    if (reduce) != (numpy.int32(0)):
        y = numpy.array((numpy.float32(1.5707963)) - ((numpy.float32(2.0)) * (y)))
        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            y = numpy.array(-(y))

    return numpy.array(
        ((y) * (numpy.float32(0.31830987))).astype(numpy.float16, casting="unsafe")
    )


asinpi_vectorised = numpy.vectorize(
    asinpi_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
