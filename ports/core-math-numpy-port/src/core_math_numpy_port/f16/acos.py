# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/acos/acosf16.c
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


def cr_acosf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    out = cr_acosf16_vectorised(x)
    return out


def cr_acosf16_scalar(x: numpy.float16) -> numpy.float16:
    v: numpy.float32 = numpy.float32(0)
    v = (x).astype(numpy.float32, casting="safe")
    u: numpy.uint32 = numpy.uint32(0)
    u = (v).view(numpy.uint32)
    au: numpy.uint32 = numpy.uint32(0)
    au = (u) & (numpy.uint32(2147483647))
    if (au) >= (numpy.uint32(1065353216)):
        if (au) == (numpy.uint32(1065353216)):
            return (
                (numpy.float32(0))
                if ((u) == (numpy.uint32(1065353216)))
                else (numpy.float32(3.1415927))
            ).astype(numpy.float16, casting="unsafe")

        if (((au) >> (numpy.uint32(23))) == (numpy.uint32(1023))) and (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return x

        return ((numpy.float32(0)) / (numpy.float32(0))).astype(
            numpy.float16, casting="unsafe"
        )

    t: numpy.float32 = numpy.float32(0)
    t = v
    tt: numpy.float32 = numpy.float32(0)
    tt = (t) * (t)
    c1: numpy.float32 = numpy.float32(0)
    c3: numpy.float32 = numpy.float32(0)
    y: numpy.float32 = numpy.float32(0)
    if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
        t = -(t)

    if (au) < (numpy.uint32(1048576000)):
        c1 = utils.mul_add_float32((p0)[numpy.uintp(2)], t, (p0)[numpy.uintp(1)])
        c3 = utils.mul_add_float32((p0)[numpy.uintp(4)], t, (p0)[numpy.uintp(3)])
        y = utils.mul_add_float32(c3, tt, c1)
        y = utils.mul_add_float32(y, t, (p0)[numpy.uintp(0)])
        if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
            y = (numpy.float32(3.1415925)) - (y)
            if (numpy.uint32(915800064)) <= (au) <= (numpy.uint32(916062208)):
                y = numpy.float32(1.5708009)

            if (u) == (numpy.uint32(3170369536)):
                y = numpy.float32(1.6010743)

            if (u) == (numpy.uint32(3170631680)):
                y = numpy.float32(1.6015629)

    else:
        if (au) < (numpy.uint32(1056964608)):
            c1 = utils.mul_add_float32((p1)[numpy.uintp(2)], t, (p1)[numpy.uintp(1)])
            c3 = utils.mul_add_float32((p1)[numpy.uintp(4)], t, (p1)[numpy.uintp(3)])
            y = utils.mul_add_float32(c3, tt, c1)
            y = utils.mul_add_float32(y, t, (p1)[numpy.uintp(0)])
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = (numpy.float32(3.1415925)) - (y)

        else:
            c1 = utils.mul_add_float32((p2)[numpy.uintp(2)], t, (p2)[numpy.uintp(1)])
            c3 = utils.mul_add_float32((p2)[numpy.uintp(4)], t, (p2)[numpy.uintp(3)])
            y = utils.mul_add_float32(c3, tt, c1)
            y = utils.mul_add_float32(y, t, (p2)[numpy.uintp(0)])
            y = (numpy.sqrt((numpy.float32(1)) - (t))) * (y)
            if ((u) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                y = (numpy.float32(3.1415925)) - (y)

    return (y).astype(numpy.float16, casting="unsafe")


cr_acosf16_vectorised = numpy.vectorize(
    cr_acosf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
