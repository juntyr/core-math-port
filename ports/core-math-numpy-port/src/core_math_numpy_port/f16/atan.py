# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan/atanf16.c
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
        numpy.float32(0.9999999),
        numpy.float32(-0.33332986),
        numpy.float32(0.19961715),
        numpy.float32(-0.13109651),
    ]
)
p1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(0.00007655292),
        numpy.float32(0.9981035),
        numpy.float32(0.017510962),
        numpy.float32(-0.4130729),
        numpy.float32(0.18841027),
    ]
)
p2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(-0.006188768),
        numpy.float32(1.0456156),
        numpy.float32(-0.11873139),
        numpy.float32(-0.23781338),
        numpy.float32(0.10300782),
    ]
)
p3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(-0.0307224),
        numpy.float32(1.176713),
        numpy.float32(-0.38294777),
        numpy.float32(0.00022199114),
        numpy.float32(0.022133447),
    ]
)


def cr_atanf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    out = cr_atanf16_vectorised(x)
    return out


def cr_atanf16_scalar(x: numpy.float16) -> numpy.float16:
    v: numpy.float32 = numpy.float32(0)
    v = (x).astype(numpy.float32, casting="safe")
    u: numpy.uint32 = numpy.uint32(0)
    u = (v).view(numpy.uint32)
    au: numpy.uint32 = numpy.uint32(0)
    au = (u) & (numpy.uint32(2147483647))
    if (au) >= (numpy.uint32(2139095040)):
        if (au) == (numpy.uint32(2139095040)):
            return (
                (numpy.float32(1.5707964))
                if ((u) == (numpy.uint32(2139095040)))
                else (numpy.float32(-1.5707964))
            ).astype(numpy.float16, casting="unsafe")

        return (x) + (x)

    t: numpy.float32 = numpy.float32(0)
    t = v
    neg: numpy.int32 = numpy.int32(0)
    neg = ((u) >> (numpy.uint32(31))).view(numpy.int32)
    Neg: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
    Neg = numpy.array([numpy.float32(1), numpy.float32(-1)])
    s: numpy.float32 = numpy.float32(0)
    s = (Neg)[(neg).astype(numpy.uintp, casting="unsafe")]
    t = (t) * (s)
    reduce: numpy.int32 = numpy.int32(0)
    reduce = numpy.uint32((au) > (numpy.uint32(1065353216)))
    if (reduce) != (numpy.int32(0)):
        t = (numpy.float32(1)) / (t)

    p: numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]
    y: numpy.float32 = numpy.float32(0)
    c1: numpy.float32 = numpy.float32(0)
    c2: numpy.float32 = numpy.float32(0)
    c3: numpy.float32 = numpy.float32(0)
    c5: numpy.float32 = numpy.float32(0)
    tt: numpy.float32 = numpy.float32(0)
    tt = (t) * (t)
    if (t) <= (numpy.float32(0.25)):
        if ((reduce) == (numpy.int32(0))) and ((t) <= (numpy.float32(0.028396606))):
            if (au) == (numpy.uint32(0)):
                return x

            t = (s) * (t)
            return (
                utils.mul_add_float32(t, numpy.float32(-0.00000011920929), t)
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1045864448)):
            return (
                (numpy.float32(0.20660402))
                if ((au) == (u))
                else (numpy.float32(-0.20660402))
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1091944448)):
            return (
                (numpy.float32(1.4643553))
                if ((au) == (u))
                else (numpy.float32(-1.4643553))
            ).astype(numpy.float16, casting="unsafe")

        if (au) == (numpy.uint32(1120083968)):
            return (
                (numpy.float32(1.5605468))
                if ((au) == (u))
                else (numpy.float32(-1.5605468))
            ).astype(numpy.float16, casting="unsafe")

        p = p0
        c5 = utils.mul_add_float32((p)[numpy.uintp(3)], tt, (p)[numpy.uintp(2)])
        c1 = utils.mul_add_float32((p)[numpy.uintp(1)], tt, (p)[numpy.uintp(0)])
        c1 = utils.mul_add_float32(c5, (tt) * (tt), c1)
        y = (t) * (c1)
    else:
        p = (
            (p1)
            if ((t) <= (numpy.float32(0.5)))
            else ((p2) if ((t) <= (numpy.float32(0.75))) else (p3))
        )
        c3 = utils.mul_add_float32((p)[numpy.uintp(4)], t, (p)[numpy.uintp(3)])
        c2 = utils.mul_add_float32(c3, t, (p)[numpy.uintp(2)])
        y = utils.mul_add_float32((p)[numpy.uintp(1)], t, (p)[numpy.uintp(0)])
        y = utils.mul_add_float32(c2, tt, y)

    if (reduce) != (numpy.int32(0)):
        y = (numpy.float32(1.5707964)) - (y)

    if (neg) != (numpy.int32(0)):
        y = -(y)

    return (y).astype(numpy.float16, casting="unsafe")


cr_atanf16_vectorised = numpy.vectorize(
    cr_atanf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
