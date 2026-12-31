# Correctly-rounded arctangent function of two binary16 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2/atan2f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan2"]

import typing

import numpy

from .. import _utils

lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(1.0), numpy.float64(-1.0)], shape=(2,), dtype=numpy.float64
)
lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.0),
        numpy.float64(1.5707963267948966),
        numpy.float64(3.141592653589793),
        numpy.float64(1.5707963267948966),
        numpy.float64(-0.0),
        numpy.float64(-1.5707963267948966),
        numpy.float64(-3.141592653589793),
        numpy.float64(-1.5707963267948966),
    ],
    shape=(8,),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.0),
        numpy.float64(6.123233995736766e-17),
        numpy.float64(1.2246467991473532e-16),
        numpy.float64(6.123233995736766e-17),
        numpy.float64(-0.0),
        numpy.float64(-6.123233995736766e-17),
        numpy.float64(-1.2246467991473532e-16),
        numpy.float64(-6.123233995736766e-17),
    ],
    shape=(8,),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
)
lut_0_1_2_3_4_5: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[32], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(-9.999371390980276e-27)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.3333333333333333),
                numpy.float64(-1.8503696081891694e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2), numpy.float64(-1.1109570448589454e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14285714285714285),
                numpy.float64(-6.906377603268134e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.11111111111111104), numpy.float64(-6.04986207547041e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.0909090909090874), numpy.float64(-4.813186107306423e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.07692307692296789), numpy.float64(6.0635784048294865e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.06666666666423005), numpy.float64(5.357368392422845e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05882352937094788),
                numpy.float64(-3.0234229312063074e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.052631578418319884),
                numpy.float64(7.121906314230013e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.047619042181978474),
                numpy.float64(3.2606056478649954e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.04347821570541953),
                numpy.float64(2.1474249882470664e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.039999692056834395),
                numpy.float64(-1.4496021955960109e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.037035291887394496),
                numpy.float64(8.394614713005368e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.03447445331733282), numpy.float64(3.57321674047701e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.03222458593057924), numpy.float64(-6.05919930630252e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.030187892413408284), numpy.float64(8.550359777848272e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.028231467664296316),
                numpy.float64(8.645756239029875e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.026160406443643782),
                numpy.float64(-1.1013132206776929e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.02372363694711401), numpy.float64(5.82053126354201e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0206884675894418), numpy.float64(8.78953163493978e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.016981732349686016), numpy.float64(9.51948710384928e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012817485672589527),
                numpy.float64(-7.742239346647683e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.008687313963361743),
                numpy.float64(-5.63071564570556e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005163618439611815),
                numpy.float64(3.2806307955849715e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.00262691892479603),
                numpy.float64(-1.373777510443008e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0011135875725313154),
                numpy.float64(-6.618746076431752e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0003808088264492978),
                numpy.float64(1.5620808802045265e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00010056717515235685),
                numpy.float64(-5.194627331100907e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.919552508092125e-5),
                numpy.float64(8.202890655529531e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.35167210652331e-6),
                numpy.float64(-1.3883775330103416e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3863591848022874e-7),
                numpy.float64(-1.0947593470915086e-23),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        32,
        2,
    ),
    dtype=numpy.float64,
)


def muldd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahlh = numpy.array((ch) * (xl))
    alhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    alhh = numpy.array((cl) * (xh))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhl = numpy.array(
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + ((alhh) + (ahlh)))
    ch = numpy.array((ahhh) + (ahhl))
    l[()] = ((ahhh) - (ch)) + (ahhl)
    return numpy.array(ch)


def polydd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd(xh, xl, ch, cl, cl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            (
                (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (th)
            )
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
        )

    l[()] = cl
    return numpy.array(ch)


def cr_atan2f_tiny(
    y: _utils.Scalar[numpy.float32], x: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float16]:
    y = numpy.array(y, copy=True)
    x = numpy.array(x, copy=True)
    dy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dy = numpy.array((y).astype(numpy.float64, casting="safe"))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx = numpy.array((x).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((dy) / (dx))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    e = numpy.array(
        _utils.mul_add_float64(
            numpy.array(-(z)),
            numpy.array((x).astype(numpy.float64, casting="safe")),
            numpy.array((y).astype(numpy.float64, casting="safe")),
        )
    )
    zz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zz = numpy.array((z) * (z))
    cz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cz = numpy.array((numpy.float64(-0.3333333333333333)) * (z))
    e = numpy.array(((e) / ((x).astype(numpy.float64, casting="safe"))) + ((cz) * (zz)))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(z)
    if (((t).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
        if ((z) * (e)) > (numpy.float64(0.0)):
            t = numpy.array(
                (((t).view(numpy.uint64)) + (numpy.uint64(1))).view(numpy.float64)
            )
        else:
            t = numpy.array(
                (((t).view(numpy.uint64)) - (numpy.uint64(1))).view(numpy.float64)
            )

    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    res = numpy.array((t).astype(numpy.float16, casting="unsafe"))
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atan2(
    yf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
    xf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded arctangent function of two binary16 values."""
    return atan2_vectorised(yf16, xf16)  # type: ignore[return-value]


def atan2_scalar(
    yf16: _utils.Scalar[numpy.float16], xf16: _utils.Scalar[numpy.float16]
) -> _utils.Scalar[numpy.float16]:
    yf16 = numpy.array(yf16, copy=True)
    xf16 = numpy.array(xf16, copy=True)
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    y = numpy.array((yf16).astype(numpy.float32, casting="safe"))
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    tx = numpy.array(x)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ty = numpy.array(y)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((tx).view(numpy.uint32))
    uy: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    uy = numpy.array((ty).view(numpy.uint32))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array((ux) & (numpy.uint32(2147483647)))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ay = numpy.array((uy) & (numpy.uint32(2147483647)))
    if ((ay) >= (numpy.uint32(2139095040))) or ((ax) >= (numpy.uint32(2139095040))):
        if (ay) > (numpy.uint32(2139095040)):
            return numpy.array(((x) + (y)).astype(numpy.float16, casting="unsafe"))

        if (ax) > (numpy.uint32(2139095040)):
            return numpy.array(((x) + (y)).astype(numpy.float16, casting="unsafe"))

        yinf: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        yinf = numpy.array(
            ((ay) == (numpy.uint32(2139095040))).astype(numpy.uint32, casting="safe")
        )
        xinf: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        xinf = numpy.array(
            ((ax) == (numpy.uint32(2139095040))).astype(numpy.uint32, casting="safe")
        )
        if ((yinf) & (xinf)) != (numpy.uint32(0)):
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(
                    (
                        (numpy.float64(2.356194490192345))
                        * (
                            (lut_0_1_2_3_4)[
                                ((uy) >> (numpy.uint32(31))).astype(
                                    numpy.uintp, casting="safe"
                                )
                            ]
                        )
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    (
                        (numpy.float64(0.7853981633974483))
                        * (
                            (lut_0_1_2_3_4)[
                                ((uy) >> (numpy.uint32(31))).astype(
                                    numpy.uintp, casting="safe"
                                )
                            ]
                        )
                    ).astype(numpy.float16, casting="unsafe")
                )

        if (xinf) != (numpy.uint32(0)):
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(
                    (
                        (numpy.float64(3.141592653589793))
                        * (
                            (lut_0_1_2_3_4)[
                                ((uy) >> (numpy.uint32(31))).astype(
                                    numpy.uintp, casting="safe"
                                )
                            ]
                        )
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    (
                        (numpy.float64(0.0))
                        * (
                            (lut_0_1_2_3_4)[
                                ((uy) >> (numpy.uint32(31))).astype(
                                    numpy.uintp, casting="safe"
                                )
                            ]
                        )
                    ).astype(numpy.float16, casting="unsafe")
                )

        if (yinf) != (numpy.uint32(0)):
            return numpy.array(
                (
                    (numpy.float64(1.5707963267948966))
                    * (
                        (lut_0_1_2_3_4)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ay) == (numpy.uint32(0)):
        if (ax) == (numpy.uint32(0)):
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
                (), dtype=numpy.uint32
            )
            i = numpy.array(
                (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
                + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            )
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(
                    (
                        ((lut_0_1_2)[(i).astype(numpy.uintp, casting="safe")])
                        + ((lut_0_1_2_3)[(i).astype(numpy.uintp, casting="safe")])
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    ((lut_0_1_2)[(i).astype(numpy.uintp, casting="safe")]).astype(
                        numpy.float16, casting="unsafe"
                    )
                )

        if ((ux) >> (numpy.uint32(31))) == (numpy.uint32(0)):
            return numpy.array(
                (
                    (numpy.float64(0.0))
                    * (
                        (lut_0_1_2_3_4)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    gt: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    gt = numpy.array(((ay) > (ax)).astype(numpy.uint32, casting="safe"))
    i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    i_0 = numpy.array(
        (
            (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
            + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
        )
        + (gt)
    )
    zx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zx = numpy.array((x).astype(numpy.float64, casting="safe"))
    zy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zy = numpy.array((y).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        (
            (((lut_0_1)[(gt).astype(numpy.uintp, casting="safe")]) * (zx))
            + (
                (
                    (lut_0_1)[
                        ((numpy.uint32(1)) - (gt)).astype(numpy.uintp, casting="safe")
                    ]
                )
                * (zy)
            )
        )
        / (
            (((lut_0_1)[(gt).astype(numpy.uintp, casting="safe")]) * (zy))
            + (
                (
                    (lut_0_1)[
                        ((numpy.uint32(1)) - (gt)).astype(numpy.uintp, casting="safe")
                    ]
                )
                * (zx)
            )
        )
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    d = numpy.array(((ax).view(numpy.int32)) - ((ay).view(numpy.int32)))
    if ((d) < (numpy.int32(226492416))) and ((d) > (numpy.int32(-226492416))):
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
        cn0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cn0 = numpy.array(
            (numpy.float64(1.0)) + ((z2) * (numpy.float64(2.506848521335565)))
        )
        cn2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cn2 = numpy.array(
            (numpy.float64(2.2855336234350774))
            + ((z2) * (numpy.float64(0.9227540611112051)))
        )
        cn4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cn4 = numpy.array(
            (numpy.float64(0.15965700667756133))
            + ((z2) * (numpy.float64(0.0093982071883745)))
        )
        cn0 = numpy.array((cn0) + ((z4) * (cn2)))
        cn4 = numpy.array((cn4) + ((z4) * (numpy.float64(8.116266383809054e-5))))
        cn0 = numpy.array((cn0) + ((z8) * (cn4)))
        cd0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cd0 = numpy.array(
            (numpy.float64(1.0)) + ((z2) * (numpy.float64(2.840181854668896)))
        )
        cd2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cd2 = numpy.array(
            (numpy.float64(3.03226090832491))
            + ((z2) * (numpy.float64(1.5083284691366383)))
        )
        cd4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cd4 = numpy.array(
            (numpy.float64(0.35061013533424623))
            + ((z2) * (numpy.float64(0.03311601651598859)))
        )
        cd0 = numpy.array((cd0) + ((z4) * (cd2)))
        cd4 = numpy.array((cd4) + ((z4) * (numpy.float64(0.0008307046818566012))))
        cd0 = numpy.array((cd0) + ((z8) * (cd4)))
        r = numpy.array((cn0) / (cd0))
    else:
        r = numpy.array(numpy.float64(1.0))

    z = numpy.array((z) * ((lut_0_1_2_3_4)[(gt).astype(numpy.uintp, casting="safe")]))
    r = numpy.array(
        ((z) * (r)) + ((lut_0_1_2)[(i_0).astype(numpy.uintp, casting="safe")])
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res = numpy.array(r)
    if (
        (((res).view(numpy.uint64)) + (numpy.uint64(8))) & (numpy.uint64(268435455))
    ) <= (numpy.uint64(16)):
        if ((ay) < (ax)) and (
            (((ax) - (ay)) >> (numpy.uint32(23))) >= (numpy.uint32(25))
        ):
            return numpy.array(cr_atan2f_tiny(y, x))

        zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        if (gt) == (numpy.uint32(0)):
            zh = numpy.array((zy) / (zx))
            zl = numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(zh), numpy.array(-(zx)), numpy.array(zy)
                    )
                )
                / (zx)
            )
        else:
            zh = numpy.array((zx) / (zy))
            zl = numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(zh), numpy.array(-(zy)), numpy.array(zx)
                    )
                )
                / (zy)
            )

        z2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2h = numpy.array(muldd(zh, zl, zh, zl, z2l))
        pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ph = numpy.array(
            polydd(z2h, z2l, numpy.array(numpy.int32(32)), lut_0_1_2_3_4_5, pl)
        )
        zh = numpy.array(
            (zh) * ((lut_0_1_2_3_4)[(gt).astype(numpy.uintp, casting="safe")])
        )
        zl = numpy.array(
            (zl) * ((lut_0_1_2_3_4)[(gt).astype(numpy.uintp, casting="safe")])
        )
        ph = numpy.array(muldd(zh, zl, ph, pl, pl))
        sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sh = numpy.array(
            (ph) + ((lut_0_1_2)[(i_0).astype(numpy.uintp, casting="safe")])
        )
        sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sl = numpy.array(
            (
                (
                    (((lut_0_1_2)[(i_0).astype(numpy.uintp, casting="safe")]) - (sh))
                    + (ph)
                )
                + (pl)
            )
            + ((lut_0_1_2_3)[(i_0).astype(numpy.uintp, casting="safe")])
        )
        rf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        rf = numpy.array((sh).astype(numpy.float32, casting="unsafe"))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array((rf).astype(numpy.float64, casting="safe"))
        dh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dh = numpy.array((sh) - (th))
        tm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tm = numpy.array((dh) + (sl))
        tth: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tth = numpy.array(th)
        if ((th) + ((th) * (numpy.float64(8.673617379884035e-19)))) == (
            (th) - ((th) * (numpy.float64(8.673617379884035e-19)))
        ):
            tth = numpy.array(
                (((tth).view(numpy.uint64)) & (numpy.uint64(9218868437227405312))).view(
                    numpy.float64
                )
            )
            tth = numpy.array(
                (((tth).view(numpy.uint64)) - (numpy.uint64(108086391056891904))).view(
                    numpy.float64
                )
            )
            if (numpy.abs(tm)) > (tth):
                tm = numpy.array((tm) * (numpy.float64(1.25)))
            else:
                tm = numpy.array((tm) * (numpy.float64(0.75)))

        r = numpy.array((th) + (tm))

    rf_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    rf_0 = numpy.array((r).astype(numpy.float16, casting="unsafe"))
    return numpy.array(rf_0)


atan2_vectorised = numpy.vectorize(
    atan2_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
