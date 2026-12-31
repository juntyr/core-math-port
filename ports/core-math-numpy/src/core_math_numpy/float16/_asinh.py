# Correctly-rounded hyperbolic arc-sine for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/asinh/asinhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asinh"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(1.0000001),
        numpy.float32(-0.16666572),
        numpy.float32(0.07489456),
        numpy.float32(-0.041408036),
        numpy.float32(0.0),
        numpy.float32(0.0),
        numpy.float32(0.0),
    ],
    shape=(7,),
    dtype=numpy.float32,
)
lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [numpy.float32(1.0), numpy.float32(-1.0)], shape=(2,), dtype=numpy.float32
)
P: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[19], typing.Literal[7]], numpy.dtype[numpy.float32]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float32(1.0000001),
                numpy.float32(-0.16666572),
                numpy.float32(0.07489456),
                numpy.float32(-0.041408036),
                numpy.float32(0.0),
                numpy.float32(0.0),
                numpy.float32(0.0),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.0981862e-5),
                numpy.float32(0.9997988),
                numpy.float32(0.0014901536),
                numpy.float32(-0.17213526),
                numpy.float32(0.008704044),
                numpy.float32(0.07894805),
                numpy.float32(-0.036179464),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(0.0011450264),
                numpy.float32(0.9879565),
                numpy.float32(0.053792343),
                numpy.float32(-0.29757172),
                numpy.float32(0.18148716),
                numpy.float32(-0.050944474),
                numpy.float32(0.0055088997),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(-0.017034091),
                numpy.float32(1.0762161),
                numpy.float32(-0.123211),
                numpy.float32(-0.11095558),
                numpy.float32(0.07353019),
                numpy.float32(-0.019101655),
                numpy.float32(0.0019296271),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(-0.07262002),
                numpy.float32(1.2651182),
                numpy.float32(-0.3920521),
                numpy.float32(0.09427462),
                numpy.float32(-0.015102643),
                numpy.float32(0.0014205765),
                numpy.float32(-5.914942e-5),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(0.17535912),
                numpy.float32(0.9193336),
                numpy.float32(-0.18639794),
                numpy.float32(0.027407823),
                numpy.float32(-0.0025648104),
                numpy.float32(0.0001364624),
                numpy.float32(-3.1396107e-6),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(0.7177639),
                numpy.float32(0.51170397),
                numpy.float32(-0.05500074),
                numpy.float32(0.00419335),
                numpy.float32(-0.00020108094),
                numpy.float32(5.4440316e-6),
                numpy.float32(-6.345104e-8),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(1.3704032),
                numpy.float32(0.26292038),
                numpy.float32(-0.014323559),
                numpy.float32(0.00055039057),
                numpy.float32(-1.32637115e-5),
                numpy.float32(1.8017057e-7),
                numpy.float32(-1.0525036e-9),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(2.0531888),
                numpy.float32(0.13236953),
                numpy.float32(-0.0036179551),
                numpy.float32(6.965045e-5),
                numpy.float32(-8.403428e-7),
                numpy.float32(5.712732e-9),
                numpy.float32(-1.6697376e-11),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(2.7439477),
                numpy.float32(0.06628462),
                numpy.float32(-0.000906422),
                numpy.float32(8.727325e-6),
                numpy.float32(-5.2653643e-8),
                numpy.float32(1.7897342e-10),
                numpy.float32(-2.615418e-13),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(3.4365864),
                numpy.float32(0.0331519),
                numpy.float32(-0.00022668699),
                numpy.float32(1.0912913e-6),
                numpy.float32(-3.291804e-9),
                numpy.float32(5.5941124e-12),
                numpy.float32(-4.0871076e-15),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(4.129704),
                numpy.float32(0.016575381),
                numpy.float32(-5.66645e-5),
                numpy.float32(1.3637874e-7),
                numpy.float32(-2.0566326e-10),
                numpy.float32(1.7473021e-13),
                numpy.float32(-6.382203e-17),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(4.8232303),
                numpy.float32(0.008284445),
                numpy.float32(-1.4154681e-5),
                numpy.float32(1.7026093e-8),
                numpy.float32(-1.2832123e-11),
                numpy.float32(5.448522e-15),
                numpy.float32(-9.945841e-19),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(5.5163226),
                numpy.float32(0.004142454),
                numpy.float32(-3.5390876e-6),
                numpy.float32(2.1286626e-9),
                numpy.float32(-8.0222244e-13),
                numpy.float32(1.703271e-16),
                numpy.float32(-1.5547465e-20),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(6.209631),
                numpy.float32(0.0020708793),
                numpy.float32(-8.844687e-7),
                numpy.float32(2.6594393e-10),
                numpy.float32(-5.010346e-14),
                numpy.float32(5.317948e-18),
                numpy.float32(-2.426656e-22),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(6.902925),
                numpy.float32(0.0010352896),
                numpy.float32(-2.21053e-7),
                numpy.float32(3.3228482e-11),
                numpy.float32(-3.1296476e-15),
                numpy.float32(1.6606585e-19),
                numpy.float32(-3.7883637e-24),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(7.596106),
                numpy.float32(0.0005176267),
                numpy.float32(-5.5259274e-8),
                numpy.float32(4.153101e-12),
                numpy.float32(-1.9557353e-16),
                numpy.float32(5.188564e-21),
                numpy.float32(-5.917938e-26),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(8.289345),
                numpy.float32(0.00025879),
                numpy.float32(-1.3812368e-8),
                numpy.float32(5.19002e-13),
                numpy.float32(-1.221917e-17),
                numpy.float32(1.620748e-22),
                numpy.float32(-9.242236e-28),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
        _utils.stack_into(
            [
                numpy.float32(8.982482),
                numpy.float32(0.00012939623),
                numpy.float32(-3.4531535e-9),
                numpy.float32(6.4876876e-14),
                numpy.float32(-7.6372226e-19),
                numpy.float32(5.0650262e-24),
                numpy.float32(-1.4441602e-29),
            ],
            shape=(7,),
            dtype=numpy.float32,
        ),
    ],
    shape=(
        19,
        7,
    ),
    dtype=numpy.float32,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def asinh(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded hyperbolic arc-sine for binary16 value."""
    return asinh_vectorised(x)  # type: ignore[return-value]


def asinh_scalar(x: _utils.Scalar[numpy.float16]) -> _utils.Scalar[numpy.float16]:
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
        if ((u) == (numpy.uint32(2139095040))) or (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array((x) + (x))

        return numpy.array(x)

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        (((au) >> (numpy.uint32(23))) - (numpy.uint32(124))).view(numpy.int32)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tt = numpy.array((t) * (t))
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    p: numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]
    if (i) <= (numpy.int32(0)):
        if (au) <= (numpy.uint32(1027121152)):
            if (au) == (numpy.uint32(0)):
                return numpy.array(x)

            return numpy.array(
                (
                    ((v) - (numpy.float32(1.4901161e-8)))
                    if ((au) == (u))
                    else ((v) + (numpy.float32(1.4901161e-8)))
                ).astype(numpy.float16, casting="unsafe")
            )

        p = lut
        c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        c5 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.041408036)),
                numpy.array(tt),
                numpy.array(numpy.float32(0.07489456)),
            )
        )
        c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(numpy.float32(-0.16666572)),
                numpy.array(tt),
                numpy.array(numpy.float32(1.0000001)),
            )
        )
        c1 = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c5), numpy.array((tt) * (tt)), numpy.array(c1)
            )
        )
        y = numpy.array((t) * (c1))
    else:
        t = numpy.array(
            (t)
            * ((lut_0)[((u) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")])
        )
        p = (P)[(i).astype(numpy.uintp, casting="unsafe"), :]
        c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        c4 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(5)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(4)]),
            )
        )
        c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        c2 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(3)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(2)]),
            )
        )
        c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        c0 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(1)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(0)]),
            )
        )
        c4 = numpy.array(
            _utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(6)]), numpy.array(tt), numpy.array(c4)
            )
        )
        c0 = numpy.array(
            _utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(c0))
        )
        y = numpy.array(
            _utils.mul_add_float32(
                numpy.array(c4), numpy.array((tt) * (tt)), numpy.array(c0)
            )
        )
        match i:
            case 7:
                if (au) == (numpy.uint32(1100177408)):
                    y = numpy.array(numpy.float32(3.6074216))

            case 10:
                if (au) == (numpy.uint32(1131200512)):
                    y = numpy.array(numpy.float32(6.1601567))

            case 11:
                if (au) == (numpy.uint32(1139867648)):
                    y = numpy.array(numpy.float32(6.8710923))

            case 12:
                if (au) == (numpy.uint32(1146650624)):
                    y = numpy.array(numpy.float32(7.457032))

            case _:
                pass

        y = numpy.array(
            (y)
            * ((lut_0)[((u) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")])
        )

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


asinh_vectorised = numpy.vectorize(
    asinh_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
