# Correctly-rounded half revolution arctangent function of two binary16 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2pi/atan2pif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan2pi"]

import typing

import numpy

from .. import _utils

lut_0_1_2_3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [numpy.float32(1.0), numpy.float32(-1.0)], shape=(2,), dtype=numpy.float32
)
lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.0),
        numpy.float64(0.5),
        numpy.float64(1.0),
        numpy.float64(0.5),
        numpy.float64(-0.0),
        numpy.float64(-0.5),
        numpy.float64(-1.0),
        numpy.float64(-0.5),
    ],
    shape=(8,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
] = _utils.stack_into(
    [
        numpy.float32(0.25),
        numpy.float32(0.75),
        numpy.float32(-0.25),
        numpy.float32(-0.75),
    ],
    shape=(4,),
    dtype=numpy.float32,
)
lut_0_1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(1.0), numpy.float64(-1.0)], shape=(2,), dtype=numpy.float64
)
lut_0_1_2_3_4_5_6: typing.Final[
    numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.25),
        numpy.float64(0.75),
        numpy.float64(-0.25),
        numpy.float64(-0.75),
    ],
    shape=(4,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[32], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.3183098861837907), numpy.float64(-1.9678676678365386e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.1061032953945969), numpy.float64(6.559565574705387e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.06366197723675814),
                numpy.float64(-1.1625142324443452e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.04547284088339867),
                numpy.float64(1.6330933027767818e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.035367765131532274),
                numpy.float64(-9.869723873189076e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.02893726238034349),
                numpy.float64(-9.662744851500827e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.024485375860256887),
                numpy.float64(-1.149537084009613e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.02122065907814378),
                numpy.float64(1.7059737274086658e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.018724110938995286), numpy.float64(8.81510938898954e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.016753151736008654),
                numpy.float64(-1.3202448604516062e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.015157611897126696), numpy.float64(6.75954372683546e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.01383954589266639), numpy.float64(8.078526646412535e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.012732297425997631),
                numpy.float64(1.7919213416430043e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.011788699545460008), numpy.float64(6.66037210651152e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.010973559311688615), numpy.float64(4.52760332181136e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.01025740427988246), numpy.float64(5.715852605373118e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00960910459824051),
                numpy.float64(-3.6666946471079842e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.008986355259023526),
                numpy.float64(-3.20433976550847e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.008327115997597955), numpy.float64(8.618694896373386e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.007551468176501432),
                numpy.float64(-8.492307901900414e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.006585343763712261), numpy.float64(2.224514552737167e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.005405453291432151),
                numpy.float64(-3.141319316546961e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.00407993240560434), numpy.float64(1.6362318030205914e-19)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0027652579189205322),
                numpy.float64(1.658177124739989e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0016436307978093597),
                numpy.float64(-5.343077563297589e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0008361742639658701),
                numpy.float64(-1.949710672957039e-20),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00035446593346812673),
                numpy.float64(-5.638324403413975e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.00012121521420485887),
                numpy.float64(5.168177557928168e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.201152607657205e-5),
                numpy.float64(-1.1919997370531597e-21),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.110125403746142e-6),
                numpy.float64(1.333824885359168e-22),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.485604805690301e-7),
                numpy.float64(-9.591512195984102e-24),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.4129183432426896e-8),
                numpy.float64(1.786021469414917e-24),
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


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atan2pi(
    yf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
    xf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded half revolution arctangent function of two binary16 values."""
    return atan2pi_vectorised(yf16, xf16)  # type: ignore[return-value]


def atan2pi_scalar(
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
                        (numpy.float32(0.75))
                        * (
                            (lut_0_1_2_3)[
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
                        (numpy.float32(0.25))
                        * (
                            (lut_0_1_2_3)[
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
                        (lut_0_1_2_3)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    (
                        (numpy.float32(0.0))
                        * (
                            (lut_0_1_2_3)[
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
                    (numpy.float32(0.5))
                    * (
                        (lut_0_1_2_3)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ay) == (numpy.uint32(0)):
        if ((ay) | (ax)) == (numpy.uint32(0)):
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
                (), dtype=numpy.uint32
            )
            i = numpy.array(
                (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
                + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            )
            return numpy.array(
                ((lut_0_1_2)[(i).astype(numpy.uintp, casting="safe")]).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if ((ux) >> (numpy.uint32(31))) == (numpy.uint32(0)):
            return numpy.array(
                (
                    (numpy.float32(0.0))
                    * (
                        (lut_0_1_2_3)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ax) == (ay):
        i_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        i_0 = numpy.array(
            (((uy) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            + ((ux) >> (numpy.uint32(31)))
        )
        return numpy.array(
            ((lut_0_1_2_3_4_5)[(i_0).astype(numpy.uintp, casting="safe")]).astype(
                numpy.float16, casting="unsafe"
            )
        )

    gt: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    gt = numpy.array(((ay) > (ax)).astype(numpy.uint32, casting="safe"))
    i_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    i_0_1 = numpy.array(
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
    r = numpy.array(numpy.float64(0.3183098861837907))
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z = numpy.array((z) * ((lut_0_1_2_3_4)[(gt).astype(numpy.uintp, casting="safe")]))
    if (z2) > (numpy.float64(5.551115123125783e-17)):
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
            (numpy.float64(0.3183098861837907))
            + ((z2) * (numpy.float64(0.7979546675063276)))
        )
        cn2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cn2 = numpy.array(
            (numpy.float64(0.7275079475448462))
            + ((z2) * (numpy.float64(0.29372174016793834)))
        )
        cn4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        cn4 = numpy.array(
            (numpy.float64(0.05082040362397926))
            + ((z2) * (numpy.float64(0.0029915422604631704)))
        )
        cn0 = numpy.array((cn0) + ((z4) * (cn2)))
        cn4 = numpy.array((cn4) + ((z4) * (numpy.float64(2.583487828867586e-5))))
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

    r = numpy.array(
        ((z) * (r)) + ((lut_0_1_2)[(i_0_1).astype(numpy.uintp, casting="safe")])
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res = numpy.array(r)
    if (
        (((res).view(numpy.uint64)) << (numpy.uint64(1)))
        > (numpy.uint64(7872292148643627008))
    ) and (
        ((((res).view(numpy.uint64)) + (numpy.uint64(8))) & (numpy.uint64(268435455)))
        <= (numpy.uint64(16))
    ):
        if (ax) == (ay):
            r = numpy.array(
                (lut_0_1_2_3_4_5_6)[
                    (
                        (((uy) >> (numpy.uint32(31))) * (numpy.uint32(2)))
                        + ((ux) >> (numpy.uint32(31)))
                    ).astype(numpy.uintp, casting="safe")
                ]
            )
        else:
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
                polydd(z2h, z2l, numpy.array(numpy.int32(32)), lut_0_1_2_3_4_5_6_7, pl)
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
                (ph) + ((lut_0_1_2)[(i_0_1).astype(numpy.uintp, casting="safe")])
            )
            sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            sl = numpy.array(
                (
                    (((lut_0_1_2)[(i_0_1).astype(numpy.uintp, casting="safe")]) - (sh))
                    + (ph)
                )
                + (pl)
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
            r = numpy.array((th) + (tm))
            d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            d = numpy.array((r) - (th))
            if (((d).view(numpy.uint64)) << (numpy.uint64(12))) == (numpy.uint64(0)):
                ad: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                ad = numpy.array(numpy.abs(d))
                am: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                am = numpy.array(numpy.abs(tm))
                if (ad) > (am):
                    r = numpy.array((r) - ((d) * (numpy.float64(0.0009765625))))

                if (ad) < (am):
                    r = numpy.array((r) + ((d) * (numpy.float64(0.0009765625))))

    rf_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    rf_0 = numpy.array((r).astype(numpy.float16, casting="unsafe"))
    return numpy.array(rf_0)


atan2pi_vectorised = numpy.vectorize(
    atan2pi_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
