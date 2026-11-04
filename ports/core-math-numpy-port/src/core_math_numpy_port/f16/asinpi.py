# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/asinpi/asinpif16.c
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
        numpy.float32(1),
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


def cr_asinpif16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    out = cr_asinpif16_vectorised(x)
    return out


def cr_asinpif16_scalar(x: numpy.float16) -> numpy.float16:
    v: numpy.float32 = numpy.float32(0)
    v = (x).astype(numpy.float32, casting="safe")
    u: numpy.uint32 = numpy.uint32(0)
    u = (v).view(numpy.uint32)
    au: numpy.uint32 = numpy.uint32(0)
    au = (u) & (numpy.uint32(2147483647))
    if (au) >= (numpy.uint32(1065353216)):
        if (au) == (numpy.uint32(1065353216)):
            return (
                (numpy.float32(0.5))
                if ((u) == (numpy.uint32(1065353216)))
                else (numpy.float32(-0.5))
            ).astype(numpy.float16, casting="unsafe")

        if (((au) >> (numpy.uint32(23))) == (numpy.uint32(1023))) and (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return (x) + (x)

        return ((numpy.float32(0)) / (numpy.float32(0))).astype(
            numpy.float16, casting="unsafe"
        )

    t: numpy.float32 = numpy.float32(0)
    t = v
    tt: numpy.float32 = numpy.float32(0)
    c1: numpy.float32 = numpy.float32(0)
    c3: numpy.float32 = numpy.float32(0)
    c5: numpy.float32 = numpy.float32(0)
    y: numpy.float32 = numpy.float32(0)
    reduce: numpy.int32 = numpy.int32(0)
    reduce = numpy.uint32((au) >= (numpy.uint32(1056964608)))
    if (reduce) != (numpy.int32(0)):
        if (au) == (numpy.uint32(1058054144)):
            return (
                (numpy.float32(0.19110124))
                if ((au) == (u))
                else (numpy.float32(-0.19110124))
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1059094528)):
            return (
                (numpy.float32(0.21569826))
                if ((au) == (u))
                else (numpy.float32(-0.21569826))
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1060937728)):
            return (
                (numpy.float32(0.2636718))
                if ((au) == (u))
                else (numpy.float32(-0.2636718))
            ).astype(numpy.float16, casting="unsafe")

        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            t = -(t)

        t = numpy.sqrt(((numpy.float32(1)) - (t)) * (numpy.float32(0.5)))
        w: numpy.float32 = numpy.float32(0)
        w = t
        au = ((w).view(numpy.uint32)) & (numpy.uint32(2147483647))

    tt = (t) * (t)
    if (au) < (numpy.uint32(1048576000)):
        if (au) <= (numpy.uint32(961085440)):
            return (
                utils.mul_add_float32(
                    t,
                    numpy.float32(0.31830987),
                    (numpy.float32(0.000000029802322)) * (t),
                )
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1040195584)):
            return (
                (numpy.float32(0.039932255))
                if ((au) == (u))
                else (numpy.float32(-0.039932255))
            ).astype(numpy.float16, casting="unsafe")

        c5 = utils.mul_add_float32((p0)[numpy.uintp(3)], tt, (p0)[numpy.uintp(2)])
        c3 = utils.mul_add_float32(c5, tt, (p0)[numpy.uintp(1)])
        y = utils.mul_add_float32(c3, (tt) * (t), t)
    else:
        if (au) == (numpy.uint32(1052221440)):
            return (
                (numpy.float32(0.116760306))
                if ((au) == (u))
                else (numpy.float32(-0.116760306))
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1053081600)):
            return (
                (numpy.float32(0.12554936))
                if ((au) == (u))
                else (numpy.float32(-0.12554936))
            ).astype(numpy.float16, casting="unsafe")

        c5 = utils.mul_add_float32((p1)[numpy.uintp(3)], tt, (p1)[numpy.uintp(2)])
        c1 = utils.mul_add_float32((p1)[numpy.uintp(1)], tt, (p1)[numpy.uintp(0)])
        y = utils.mul_add_float32(c5, (tt) * (tt), c1)
        y = (t) * (y)

    if (reduce) != (numpy.int32(0)):
        y = (numpy.float32(1.5707963)) - ((numpy.float32(2)) * (y))
        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            y = -(y)

    return ((y) * (numpy.float32(0.31830987))).astype(numpy.float16, casting="unsafe")


cr_asinpif16_vectorised = numpy.vectorize(
    cr_asinpif16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
