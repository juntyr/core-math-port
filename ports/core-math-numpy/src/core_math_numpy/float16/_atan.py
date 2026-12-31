# Correctly-rounded arc-tangent for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan/atanf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [numpy.float32(1.0), numpy.float32(-1.0)], shape=(2,), dtype=numpy.float32
)
p0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(0.9999999),
        numpy.float32(-0.33332986),
        numpy.float32(0.19961715),
        numpy.float32(-0.13109651),
    ],
    shape=(4,),
    dtype=numpy.float32,
)
p1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(7.655292e-5),
        numpy.float32(0.9981035),
        numpy.float32(0.017510962),
        numpy.float32(-0.4130729),
        numpy.float32(0.18841027),
    ],
    shape=(5,),
    dtype=numpy.float32,
)
p2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(-0.006188768),
        numpy.float32(1.0456156),
        numpy.float32(-0.11873139),
        numpy.float32(-0.23781338),
        numpy.float32(0.10300782),
    ],
    shape=(5,),
    dtype=numpy.float32,
)
p3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[5]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(-0.0307224),
        numpy.float32(1.176713),
        numpy.float32(-0.38294777),
        numpy.float32(0.00022199114),
        numpy.float32(0.022133447),
    ],
    shape=(5,),
    dtype=numpy.float32,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atan(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded arc-tangent for binary16 value."""
    return atan_vectorised(x)  # type: ignore[return-value]


def atan_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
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
    if (au) >= (numpy.uint32(2139095040)):
        if (au) == (numpy.uint32(2139095040)):
            return numpy.array(
                (
                    (numpy.float32(1.5707964))
                    if ((u) == (numpy.uint32(2139095040)))
                    else (numpy.float32(-1.5707964))
                ).astype(numpy.float16, casting="unsafe")
            )

        return numpy.array((x) + (x))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    neg: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    neg = numpy.array(((u) >> (numpy.uint32(31))).view(numpy.int32))
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    s = numpy.array((lut)[(neg).astype(numpy.uintp, casting="unsafe")])
    t = numpy.array((t) * (s))
    reduce: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    reduce = numpy.array(
        ((au) > (numpy.uint32(1065353216))).astype(numpy.int32, casting="safe")
    )
    if (reduce) != (numpy.int32(0)):
        t = numpy.array((numpy.float32(1.0)) / (t))

    p: numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    if (t) <= (numpy.float32(0.25)):
        if ((reduce) == (numpy.int32(0))) and ((t) <= (numpy.float32(0.028396606))):
            if (au) == (numpy.uint32(0)):
                return numpy.array(x)

            t = numpy.array((s) * (t))
            return numpy.array(
                (
                    _utils.mul_add_float32(
                        numpy.array(t),
                        numpy.array(numpy.float32(-1.1920929e-7)),
                        numpy.array(t),
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1045864448)):
            return numpy.array(
                (
                    (numpy.float32(0.20660402))
                    if ((au) == (u))
                    else (numpy.float32(-0.20660402))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1091944448)):
            return numpy.array(
                (
                    (numpy.float32(1.4643553))
                    if ((au) == (u))
                    else (numpy.float32(-1.4643553))
                ).astype(numpy.float16, casting="unsafe")
            )

        if (au) == (numpy.uint32(1120083968)):
            return numpy.array(
                (
                    (numpy.float32(1.5605468))
                    if ((au) == (u))
                    else (numpy.float32(-1.5605468))
                ).astype(numpy.float16, casting="unsafe")
            )

        p = p0
        c5 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.13109651)),
                numpy.array(tt),
                numpy.array(numpy.float32(0.19961715)),
            )
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.33332986)),
                numpy.array(tt),
                numpy.array(numpy.float32(0.9999999)),
            )
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c5), numpy.array((tt) * (tt)), numpy.array(c1)
            )
        )
        y = numpy.array((t) * (c1))
    else:
        p = (
            (p1)
            if ((t) <= (numpy.float32(0.5)))
            else ((p2) if ((t) <= (numpy.float32(0.75))) else (p3))
        )
        c3 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(4)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(3)]),
            )
        )
        c2 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c3), numpy.array(t), numpy.array((p)[numpy.uintp(2)])
            )
        )
        y = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(1)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(0)]),
            )
        )
        y = numpy.array(
            _utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(y))
        )

    if (reduce) != (numpy.int32(0)):
        y = numpy.array((numpy.float32(1.5707964)) - (y))

    if (neg) != (numpy.int32(0)):
        y = numpy.array(-(y))

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


atan_vectorised = numpy.vectorize(
    atan_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
