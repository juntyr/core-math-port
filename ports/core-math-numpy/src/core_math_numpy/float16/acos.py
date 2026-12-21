# Correctly-rounded arc-cosine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/acos/acosf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

p0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.5707963),
        numpy.float32(-0.9999639),
        numpy.float32(-0.0011211443),
        numpy.float32(-0.15466514),
        numpy.float32(-0.051801268),
    ]
)
p1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.5691905),
        numpy.float32(-0.97868186),
        numpy.float32(-0.10864661),
        numpy.float32(0.09330497),
        numpy.float32(-0.27444467),
    ]
)
p2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.5702226),
        numpy.float32(-0.21013711),
        numpy.float32(0.0745583),
        numpy.float32(-0.024903178),
        numpy.float32(0.004472453),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def acos(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded arc-cosine for binary16 value."""
    return acos_vectorised(x)


def acos_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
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
                    (numpy.float32(0.0))
                    if ((u) == (numpy.uint32(1065353216)))
                    else (numpy.float32(3.1415927))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (((au) >> (numpy.uint32(23))) == (numpy.uint32(1023))) and (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array(x)

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
        t = numpy.array(-(t))

    if (au) < (numpy.uint32(1048576000)):
        c1 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p0)[numpy.uintp(2)]),
                numpy.array(t),
                numpy.array((p0)[numpy.uintp(1)]),
            )
        )
        c3 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p0)[numpy.uintp(4)]),
                numpy.array(t),
                numpy.array((p0)[numpy.uintp(3)]),
            )
        )
        y = numpy.array(
            utils.mul_add_float32(numpy.array(c3), numpy.array(tt), numpy.array(c1))
        )
        y = numpy.array(
            utils.mul_add_float32(
                numpy.array(y), numpy.array(t), numpy.array((p0)[numpy.uintp(0)])
            )
        )
        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            y = numpy.array((numpy.float32(3.1415925)) - (y))
            if (numpy.uint32(915800064)) <= (au) <= (numpy.uint32(916062208)):
                y = numpy.array(numpy.float32(1.5708009))

            if (u) == (numpy.uint32(3170369536)):
                y = numpy.array(numpy.float32(1.6010743))

            if (u) == (numpy.uint32(3170631680)):
                y = numpy.array(numpy.float32(1.6015629))

    else:
        if (au) < (numpy.uint32(1056964608)):
            c1 = numpy.array(
                utils.mul_add_float32(
                    numpy.array((p1)[numpy.uintp(2)]),
                    numpy.array(t),
                    numpy.array((p1)[numpy.uintp(1)]),
                )
            )
            c3 = numpy.array(
                utils.mul_add_float32(
                    numpy.array((p1)[numpy.uintp(4)]),
                    numpy.array(t),
                    numpy.array((p1)[numpy.uintp(3)]),
                )
            )
            y = numpy.array(
                utils.mul_add_float32(numpy.array(c3), numpy.array(tt), numpy.array(c1))
            )
            y = numpy.array(
                utils.mul_add_float32(
                    numpy.array(y), numpy.array(t), numpy.array((p1)[numpy.uintp(0)])
                )
            )
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = numpy.array((numpy.float32(3.1415925)) - (y))

        else:
            c1 = numpy.array(
                utils.mul_add_float32(
                    numpy.array((p2)[numpy.uintp(2)]),
                    numpy.array(t),
                    numpy.array((p2)[numpy.uintp(1)]),
                )
            )
            c3 = numpy.array(
                utils.mul_add_float32(
                    numpy.array((p2)[numpy.uintp(4)]),
                    numpy.array(t),
                    numpy.array((p2)[numpy.uintp(3)]),
                )
            )
            y = numpy.array(
                utils.mul_add_float32(numpy.array(c3), numpy.array(tt), numpy.array(c1))
            )
            y = numpy.array(
                utils.mul_add_float32(
                    numpy.array(y), numpy.array(t), numpy.array((p2)[numpy.uintp(0)])
                )
            )
            y = numpy.array((numpy.sqrt((numpy.float32(1.0)) - (t))) * (y))
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = numpy.array((numpy.float32(3.1415925)) - (y))

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


acos_vectorised = numpy.vectorize(
    acos_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
