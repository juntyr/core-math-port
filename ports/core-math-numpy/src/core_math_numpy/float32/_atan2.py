# Correctly-rounded arctangent function of two binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/f83ac5e3483a8fcb82a051f0efdf7f1f408dd617/src/binary32/atan2/atan2f.c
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
        tuple[typing.Literal[40], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(-6.034105113719654e-33)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.3333333333333333),
                numpy.float64(-1.8503717077066238e-17),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2), numpy.float64(-1.1102230256966699e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14285714285714285),
                numpy.float64(-7.930162134830633e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.1111111111111111), numpy.float64(6.1676357935771626e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.09090909090909091),
                numpy.float64(2.5426360925238994e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.07692307692307693), numpy.float64(-5.216116260152732e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.06666666666666664), numpy.float64(4.56205480513682e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.058823529411763824), numpy.float64(2.90158017430828e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.05263157894735034),
                numpy.float64(-2.515669733109093e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.04761904761875132),
                numpy.float64(-3.2786459871661074e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0434782608656151),
                numpy.float64(-3.3951136899150602e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.039999999956475886),
                numpy.float64(-1.262645125488602e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.03703703663538395),
                numpy.float64(1.5469136887193305e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.034482755481925906), numpy.float64(2.812183241422658e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.03225804355224317), numpy.float64(-9.98166885927735e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.030302909690048875),
                numpy.float64(-1.322111133135553e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.028570826805415214),
                numpy.float64(-1.6374575570609296e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.02702440845884492), numpy.float64(1.2528338898997392e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.02563103813441657),
                numpy.float64(1.3347580130427276e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.02435670966750016), numpy.float64(8.028578337621395e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.02315631359312585),
                numpy.float64(-6.774007900908042e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.021960417734285635), numpy.float64(4.369420730175486e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.02066372948753367),
                numpy.float64(-1.599688981356234e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.01912761634951928), numpy.float64(1.3408108738621395e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.017211481720974232),
                numpy.float64(-7.658066883545631e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.014835857423477596), numpy.float64(6.115549692174211e-20)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.012052934394111673),
                numpy.float64(1.0126931117519799e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.009076576244808383), numpy.float64(5.89946975978571e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.006232756105050901),
                numpy.float64(2.6629260927335934e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0038407035643938823),
                numpy.float64(-9.065570834328326e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.002089999922772731),
                numpy.float64(4.969114300998653e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0009875331386838958),
                numpy.float64(-1.927907395045121e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.00039754961813911674),
                numpy.float64(4.1635057550085634e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001332722208907158),
                numpy.float64(-1.2579347687804957e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.6117280107055734e-5),
                numpy.float64(4.651957202860685e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.588987332169887e-6),
                numpy.float64(-2.613447837563105e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1584880164363746e-6),
                numpy.float64(5.1661868830718057e-23),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1418043936102905e-7),
                numpy.float64(-2.4811320361098673e-24),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.449391793783651e-9),
                numpy.float64(6.492957501809486e-26),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        40,
        2,
    ),
    dtype=numpy.float64,
)


def fasttwosum(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def fastsum(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    yh: _utils.Scalar[numpy.float64],
    yl: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    yh = numpy.array(yh, copy=True)
    yl = numpy.array(yl, copy=True)
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(fasttwosum(xh, yh, sl))
    e[()] = ((xl) + (yl)) + (sl)
    return numpy.array(sh)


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
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    l[()] = (((ch) * (xl)) + ((cl) * (xh))) + (
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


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
        ch = numpy.array(
            fastsum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
                ),
                ch,
                cl,
                cl,
            )
        )

    l[()] = cl
    return numpy.array(ch)


def cr_atan2f_tiny(
    y: _utils.Scalar[numpy.float32], x: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float32]:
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
    e = numpy.array(((e) / (dx)) + ((cz) * (zz)))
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

    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    res = numpy.array((t).astype(numpy.float32, casting="unsafe"))
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atan2(
    y: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded arctangent function of two binary32 values."""
    return atan2_vectorised(y, x)  # type: ignore[return-value]


def atan2_scalar(
    y: _utils.Scalar[numpy.float32], x: _utils.Scalar[numpy.float32]
) -> _utils.Scalar[numpy.float32]:
    y = numpy.array(y, copy=True)
    x = numpy.array(x, copy=True)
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
            return numpy.array((x) + (y))

        if (ax) > (numpy.uint32(2139095040)):
            return numpy.array((x) + (y))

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
                    ).astype(numpy.float32, casting="unsafe")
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
                    ).astype(numpy.float32, casting="unsafe")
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
                    ).astype(numpy.float32, casting="unsafe")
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
                    ).astype(numpy.float32, casting="unsafe")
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
                ).astype(numpy.float32, casting="unsafe")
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
                    ).astype(numpy.float32, casting="unsafe")
                )
            else:
                return numpy.array(
                    ((lut_0_1_2)[(i).astype(numpy.uintp, casting="safe")]).astype(
                        numpy.float32, casting="unsafe"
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
                ).astype(numpy.float32, casting="unsafe")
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
            polydd(z2h, z2l, numpy.array(numpy.int32(40)), lut_0_1_2_3_4_5, pl)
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
        sh = numpy.array(fasttwosum(sh, sl, sl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(sh)
        if ((sh) + ((sh) * (numpy.float64(8.673617379884035e-19)))) == (
            (sh) - ((sh) * (numpy.float64(8.673617379884035e-19)))
        ):
            if ((sh) * (sl)) < (numpy.float64(0.0)):
                th = numpy.array(
                    (
                        ((th).view(numpy.uint64))
                        - (
                            (
                                (((th).view(numpy.uint64)) & (numpy.uint64(268435455)))
                                == (numpy.uint64(0))
                            ).astype(numpy.uint64, casting="safe")
                        )
                    ).view(numpy.float64)
                )

            if ((sh) * (sl)) > (numpy.float64(0.0)):
                th = numpy.array(
                    (((th).view(numpy.uint64)) | (numpy.uint64(1))).view(numpy.float64)
                )

        r = numpy.array(th)

    rf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    rf = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    return numpy.array(rf)


atan2_vectorised = numpy.vectorize(
    atan2_scalar, otypes=[numpy.dtype(numpy.float32)], signature="(),()->()"
)
