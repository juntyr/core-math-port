# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan2/atan2f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def muldd(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    ch: utils.Scalar[numpy.float64],
    cl: utils.Scalar[numpy.float64],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ahlh = numpy.array((ch) * (xl))
    alhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    alhh = numpy.array((cl) * (xh))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ahhl = numpy.array(
        utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + ((alhh) + (ahlh)))
    ch = numpy.array((ahhh) + (ahhl))
    l[()] = ((ahhh) - (ch)) + (ahhl)
    return numpy.array(ch)


def polydd(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    n: utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ch = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    cl = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
    while (i := i - 1) >= (numpy.int32(0)):
        ch = numpy.array(
            muldd(
                numpy.array(xh), numpy.array(xl), numpy.array(ch), numpy.array(cl), cl
            )
        )
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        tl = numpy.array(
            ((((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]) - (th))
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
            )
        )

    l[()] = cl
    return numpy.array(ch)


def cr_atan2f_tiny(
    y: utils.Scalar[numpy.float32], x: utils.Scalar[numpy.float32]
) -> utils.Scalar[numpy.float16]:
    y = numpy.array(y, copy=True)
    x = numpy.array(x, copy=True)
    dy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    dy = numpy.array((y).astype(numpy.float64, casting="safe"))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    dx = numpy.array((x).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    z = numpy.array((dy) / (dx))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    e = numpy.array(
        utils.mul_add_float64(
            numpy.array(-(z)),
            numpy.array((x).astype(numpy.float64, casting="safe")),
            numpy.array((y).astype(numpy.float64, casting="safe")),
        )
    )
    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    c = numpy.array(numpy.float64(-0.3333333333333333))
    zz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    zz = numpy.array((z) * (z))
    cz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    cz = numpy.array((c) * (z))
    e = numpy.array(((e) / ((x).astype(numpy.float64, casting="safe"))) + ((cz) * (zz)))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    t = numpy.array(z)
    if (((t).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
        if ((z) * (e)) > (numpy.float64(0)):
            t = numpy.array(
                (
                    ((t).view(numpy.uint64))
                    + ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
                ).view(numpy.float64)
            )
        else:
            t = numpy.array(
                (
                    ((t).view(numpy.uint64))
                    - ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
                ).view(numpy.float64)
            )

    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    res = numpy.array((t).astype(numpy.float16, casting="unsafe"))
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_atan2f16(
    yf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
    xf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_atan2f16_vectorised(yf16, xf16)


def cr_atan2f16_scalar(
    yf16: utils.Scalar[numpy.float16], xf16: utils.Scalar[numpy.float16]
) -> utils.Scalar[numpy.float16]:
    yf16 = numpy.array(yf16, copy=True)
    xf16 = numpy.array(xf16, copy=True)
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    y = numpy.array((yf16).astype(numpy.float32, casting="safe"))
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    cn: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    cn = numpy.array(
        [
            numpy.float64(1),
            numpy.float64(2.506848521335565),
            numpy.float64(2.2855336234350774),
            numpy.float64(0.9227540611112051),
            numpy.float64(0.15965700667756133),
            numpy.float64(0.0093982071883745),
            numpy.float64(0.00008116266383809054),
        ]
    )
    cd: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    cd = numpy.array(
        [
            numpy.float64(1),
            numpy.float64(2.840181854668896),
            numpy.float64(3.03226090832491),
            numpy.float64(1.5083284691366383),
            numpy.float64(0.35061013533424623),
            numpy.float64(0.03311601651598859),
            numpy.float64(0.0008307046818566012),
        ]
    )
    m: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    m = numpy.array([numpy.float64(0), numpy.float64(1)])
    off: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    off = numpy.array(
        [
            numpy.float64(0),
            numpy.float64(1.5707963267948966),
            numpy.float64(3.141592653589793),
            numpy.float64(1.5707963267948966),
            numpy.float64(-0),
            numpy.float64(-1.5707963267948966),
            numpy.float64(-3.141592653589793),
            numpy.float64(-1.5707963267948966),
        ]
    )
    offl: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    offl = numpy.array(
        [
            numpy.float64(0),
            numpy.float64(0.00000000000000006123233995736766),
            numpy.float64(0.00000000000000012246467991473532),
            numpy.float64(0.00000000000000006123233995736766),
            numpy.float64(-0),
            numpy.float64(-0.00000000000000006123233995736766),
            numpy.float64(-0.00000000000000012246467991473532),
            numpy.float64(-0.00000000000000006123233995736766),
        ]
    )
    sgn: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    sgn = numpy.array([numpy.float64(1), numpy.float64(-1)])
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    tx = numpy.array(x)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    ty = numpy.array(y)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    ux = numpy.array((tx).view(numpy.uint32))
    uy: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    uy = numpy.array((ty).view(numpy.uint32))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    ax = numpy.array((ux) & (numpy.uint32(2147483647)))
    ay: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    ay = numpy.array((uy) & (numpy.uint32(2147483647)))
    if ((ay) >= (numpy.uint32(2139095040))) or ((ax) >= (numpy.uint32(2139095040))):
        if (ay) > (numpy.uint32(2139095040)):
            return numpy.array(((x) + (y)).astype(numpy.float16, casting="unsafe"))

        if (ax) > (numpy.uint32(2139095040)):
            return numpy.array(((x) + (y)).astype(numpy.float16, casting="unsafe"))

        yinf: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
            numpy.uint32(0)
        )
        yinf = numpy.array(numpy.uint32((ay) == (numpy.uint32(2139095040))))
        xinf: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
            numpy.uint32(0)
        )
        xinf = numpy.array(numpy.uint32((ax) == (numpy.uint32(2139095040))))
        if ((yinf) & (xinf)) != (numpy.uint32(0)):
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(
                    (
                        (numpy.float64(2.356194490192345))
                        * (
                            (sgn)[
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
                            (sgn)[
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
                            (sgn)[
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
                        (numpy.float64(0))
                        * (
                            (sgn)[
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
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ay) == (numpy.uint32(0)):
        if (ax) == (numpy.uint32(0)):
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
                numpy.uint32(0)
            )
            i = numpy.array(
                (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
                + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            )
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return numpy.array(
                    (
                        ((off)[(i).astype(numpy.uintp, casting="safe")])
                        + ((offl)[(i).astype(numpy.uintp, casting="safe")])
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    ((off)[(i).astype(numpy.uintp, casting="safe")]).astype(
                        numpy.float16, casting="unsafe"
                    )
                )

        if ((ux) >> (numpy.uint32(31))) == (numpy.uint32(0)):
            return numpy.array(
                (
                    (numpy.float64(0))
                    * (
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    gt: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    gt = numpy.array(numpy.uint32((ay) > (ax)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    i = numpy.array(
        (
            (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
            + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
        )
        + (gt)
    )
    zx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    zx = numpy.array((x).astype(numpy.float64, casting="safe"))
    zy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    zy = numpy.array((y).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    z = numpy.array(
        (
            (((m)[(gt).astype(numpy.uintp, casting="safe")]) * (zx))
            + (
                ((m)[((numpy.uint32(1)) - (gt)).astype(numpy.uintp, casting="safe")])
                * (zy)
            )
        )
        / (
            (((m)[(gt).astype(numpy.uintp, casting="safe")]) * (zy))
            + (
                ((m)[((numpy.uint32(1)) - (gt)).astype(numpy.uintp, casting="safe")])
                * (zx)
            )
        )
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    d = numpy.array(((ax).view(numpy.int32)) - ((ay).view(numpy.int32)))
    if ((d) < (numpy.int32(226492416))) and ((d) > (numpy.int32(-226492416))):
        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        z2 = numpy.array((z) * (z))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        z4 = numpy.array((z2) * (z2))
        z8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        z8 = numpy.array((z4) * (z4))
        cn0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cn0 = numpy.array(((cn)[numpy.uintp(0)]) + ((z2) * ((cn)[numpy.uintp(1)])))
        cn2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cn2 = numpy.array(((cn)[numpy.uintp(2)]) + ((z2) * ((cn)[numpy.uintp(3)])))
        cn4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cn4 = numpy.array(((cn)[numpy.uintp(4)]) + ((z2) * ((cn)[numpy.uintp(5)])))
        cn6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cn6 = numpy.array((cn)[numpy.uintp(6)])
        cn0 = numpy.array((cn0) + ((z4) * (cn2)))
        cn4 = numpy.array((cn4) + ((z4) * (cn6)))
        cn0 = numpy.array((cn0) + ((z8) * (cn4)))
        cd0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cd0 = numpy.array(((cd)[numpy.uintp(0)]) + ((z2) * ((cd)[numpy.uintp(1)])))
        cd2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cd2 = numpy.array(((cd)[numpy.uintp(2)]) + ((z2) * ((cd)[numpy.uintp(3)])))
        cd4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cd4 = numpy.array(((cd)[numpy.uintp(4)]) + ((z2) * ((cd)[numpy.uintp(5)])))
        cd6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        cd6 = numpy.array((cd)[numpy.uintp(6)])
        cd0 = numpy.array((cd0) + ((z4) * (cd2)))
        cd4 = numpy.array((cd4) + ((z4) * (cd6)))
        cd0 = numpy.array((cd0) + ((z8) * (cd4)))
        r = numpy.array((cn0) / (cd0))
    else:
        r = numpy.array(numpy.float64(1))

    z = numpy.array((z) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
    r = numpy.array(((z) * (r)) + ((off)[(i).astype(numpy.uintp, casting="safe")]))
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    res = numpy.array(r)
    if (
        (((res).view(numpy.uint64)) + (numpy.uint64(8))) & (numpy.uint64(268435455))
    ) <= (numpy.uint64(16)):
        if ((ay) < (ax)) and (
            (((ax) - (ay)) >> (numpy.uint32(23))) >= (numpy.uint32(25))
        ):
            return numpy.array(cr_atan2f_tiny(numpy.array(y), numpy.array(x)))

        zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        if (gt) == (numpy.uint32(0)):
            zh = numpy.array((zy) / (zx))
            zl = numpy.array(
                (
                    utils.mul_add_float64(
                        numpy.array(zh), numpy.array(-(zx)), numpy.array(zy)
                    )
                )
                / (zx)
            )
        else:
            zh = numpy.array((zx) / (zy))
            zl = numpy.array(
                (
                    utils.mul_add_float64(
                        numpy.array(zh), numpy.array(-(zy)), numpy.array(zx)
                    )
                )
                / (zy)
            )

        z2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        z2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        z2h = numpy.array(
            muldd(
                numpy.array(zh), numpy.array(zl), numpy.array(zh), numpy.array(zl), z2l
            )
        )
        c: numpy.ndarray[
            tuple[typing.Literal[32], typing.Literal[2]], numpy.dtype[numpy.float64]
        ]
        c = numpy.array(
            [
                numpy.array(
                    [
                        numpy.float64(1),
                        numpy.float64(-0.000000000000000000000000009999371390980276),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.3333333333333333),
                        numpy.float64(-0.000000000000000018503696081891694),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.2),
                        numpy.float64(-0.000000000000000011109570448589454),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.14285714285714285),
                        numpy.float64(-0.000000000000000006906377603268134),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.11111111111111104),
                        numpy.float64(-0.000000000000000000604986207547041),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.0909090909090874),
                        numpy.float64(-0.000000000000000004813186107306423),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.07692307692296789),
                        numpy.float64(0.0000000000000000060635784048294865),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.06666666666423005),
                        numpy.float64(0.0000000000000000005357368392422845),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.05882352937094788),
                        numpy.float64(-0.0000000000000000030234229312063074),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.052631578418319884),
                        numpy.float64(0.0000000000000000007121906314230013),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.047619042181978474),
                        numpy.float64(0.0000000000000000032606056478649954),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.04347821570541953),
                        numpy.float64(0.0000000000000000021474249882470664),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.039999692056834395),
                        numpy.float64(-0.0000000000000000014496021955960109),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.037035291887394496),
                        numpy.float64(0.0000000000000000008394614713005368),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.03447445331733282),
                        numpy.float64(0.000000000000000000357321674047701),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.03222458593057924),
                        numpy.float64(-0.000000000000000000605919930630252),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.030187892413408284),
                        numpy.float64(0.0000000000000000008550359777848272),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.028231467664296316),
                        numpy.float64(0.0000000000000000008645756239029875),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.026160406443643782),
                        numpy.float64(-0.0000000000000000011013132206776929),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.02372363694711401),
                        numpy.float64(0.000000000000000000582053126354201),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.0206884675894418),
                        numpy.float64(0.000000000000000000878953163493978),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.016981732349686016),
                        numpy.float64(0.000000000000000000951948710384928),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.012817485672589527),
                        numpy.float64(-0.0000000000000000007742239346647683),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.008687313963361743),
                        numpy.float64(-0.000000000000000000563071564570556),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.005163618439611815),
                        numpy.float64(0.00000000000000000032806307955849715),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.00262691892479603),
                        numpy.float64(-0.0000000000000000001373777510443008),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.0011135875725313154),
                        numpy.float64(-0.00000000000000000006618746076431752),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.0003808088264492978),
                        numpy.float64(0.000000000000000000015620808802045265),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.00010056717515235685),
                        numpy.float64(-0.000000000000000000005194627331100907),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.00001919552508092125),
                        numpy.float64(0.0000000000000000000008202890655529531),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(0.00000235167210652331),
                        numpy.float64(-0.00000000000000000000013883775330103416),
                    ]
                ),
                numpy.array(
                    [
                        numpy.float64(-0.00000013863591848022874),
                        numpy.float64(-0.000000000000000000000010947593470915086),
                    ]
                ),
            ]
        )
        pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        ph = numpy.array(
            polydd(
                numpy.array(z2h), numpy.array(z2l), numpy.array(numpy.int32(32)), c, pl
            )
        )
        zh = numpy.array((zh) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
        zl = numpy.array((zl) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
        ph = numpy.array(
            muldd(
                numpy.array(zh), numpy.array(zl), numpy.array(ph), numpy.array(pl), pl
            )
        )
        sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        sh = numpy.array((ph) + ((off)[(i).astype(numpy.uintp, casting="safe")]))
        sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        sl = numpy.array(
            (((((off)[(i).astype(numpy.uintp, casting="safe")]) - (sh)) + (ph)) + (pl))
            + ((offl)[(i).astype(numpy.uintp, casting="safe")])
        )
        rf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        rf = numpy.array((sh).astype(numpy.float32, casting="unsafe"))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        th = numpy.array((rf).astype(numpy.float64, casting="safe"))
        dh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        dh = numpy.array((sh) - (th))
        tm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        tm = numpy.array((dh) + (sl))
        tth: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0)
        )
        tth = numpy.array(th)
        if ((th) + ((th) * (numpy.float64(0.0000000000000000008673617379884035)))) == (
            (th) - ((th) * (numpy.float64(0.0000000000000000008673617379884035)))
        ):
            tth = numpy.array(
                (
                    ((tth).view(numpy.uint64))
                    & (
                        ((numpy.int32(2047)).astype(numpy.uint64, casting="unsafe"))
                        << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
                    )
                ).view(numpy.float64)
            )
            tth = numpy.array(
                (
                    ((tth).view(numpy.uint64))
                    - (
                        ((numpy.int32(24)).astype(numpy.uint64, casting="unsafe"))
                        << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
                    )
                ).view(numpy.float64)
            )
            if (numpy.abs(tm)) > (tth):
                tm = numpy.array((tm) * (numpy.float64(1.25)))
            else:
                tm = numpy.array((tm) * (numpy.float64(0.75)))

        r = numpy.array((th) + (tm))

    rf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    rf = numpy.array((r).astype(numpy.float16, casting="unsafe"))
    return numpy.array(rf)


cr_atan2f16_vectorised = numpy.vectorize(
    cr_atan2f16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
