# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan2pi/atan2pif16.c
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


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_atan2pif16(
    yf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
    xf16: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_atan2pif16_vectorised(yf16, xf16)


def cr_atan2pif16_scalar(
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
            numpy.float64(0.3183098861837907),
            numpy.float64(0.7979546675063276),
            numpy.float64(0.7275079475448462),
            numpy.float64(0.29372174016793834),
            numpy.float64(0.05082040362397926),
            numpy.float64(0.0029915422604631704),
            numpy.float64(0.00002583487828867586),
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
            numpy.float64(0.5),
            numpy.float64(1),
            numpy.float64(0.5),
            numpy.float64(-0),
            numpy.float64(-0.5),
            numpy.float64(-1),
            numpy.float64(-0.5),
        ]
    )
    sgnf: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
    sgnf = numpy.array([numpy.float32(1), numpy.float32(-1)])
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
                        (numpy.float32(0.75))
                        * (
                            (sgnf)[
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
                            (sgnf)[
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
                        (sgnf)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    ).astype(numpy.float16, casting="unsafe")
                )
            else:
                return numpy.array(
                    (
                        (numpy.float32(0))
                        * (
                            (sgnf)[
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
                        (sgnf)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ay) == (numpy.uint32(0)):
        if ((ay) | (ax)) == (numpy.uint32(0)):
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
                numpy.uint32(0)
            )
            i = numpy.array(
                (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
                + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            )
            return numpy.array(
                ((off)[(i).astype(numpy.uintp, casting="safe")]).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        if ((ux) >> (numpy.uint32(31))) == (numpy.uint32(0)):
            return numpy.array(
                (
                    (numpy.float32(0))
                    * (
                        (sgnf)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

    if (ax) == (ay):
        s: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float32]]
        s = numpy.array(
            [
                numpy.float32(0.25),
                numpy.float32(0.75),
                numpy.float32(-0.25),
                numpy.float32(-0.75),
            ]
        )
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
            numpy.uint32(0)
        )
        i = numpy.array(
            (((uy) >> (numpy.uint32(31))) * (numpy.uint32(2)))
            + ((ux) >> (numpy.uint32(31)))
        )
        return numpy.array(
            ((s)[(i).astype(numpy.uintp, casting="safe")]).astype(
                numpy.float16, casting="unsafe"
            )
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
    r = numpy.array((cn)[numpy.uintp(0)])
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    z2 = numpy.array((z) * (z))
    z = numpy.array((z) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
    if (z2) > (numpy.float64(0.00000000000000005551115123125783)):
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
        cn0 = numpy.array((r) + ((z2) * ((cn)[numpy.uintp(1)])))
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

    r = numpy.array(((z) * (r)) + ((off)[(i).astype(numpy.uintp, casting="safe")]))
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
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
            off2: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
            off2 = numpy.array(
                [
                    numpy.float64(0.25),
                    numpy.float64(0.75),
                    numpy.float64(-0.25),
                    numpy.float64(-0.75),
                ]
            )
            r = numpy.array(
                (off2)[
                    (
                        (((uy) >> (numpy.uint32(31))) * (numpy.uint32(2)))
                        + ((ux) >> (numpy.uint32(31)))
                    ).astype(numpy.uintp, casting="safe")
                ]
            )
        else:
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
                    numpy.array(zh),
                    numpy.array(zl),
                    numpy.array(zh),
                    numpy.array(zl),
                    z2l,
                )
            )
            c: numpy.ndarray[
                tuple[typing.Literal[32], typing.Literal[2]], numpy.dtype[numpy.float64]
            ]
            c = numpy.array(
                [
                    numpy.array(
                        [
                            numpy.float64(0.3183098861837907),
                            numpy.float64(-0.000000000000000019678676678365386),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.1061032953945969),
                            numpy.float64(0.000000000000000006559565574705387),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.06366197723675814),
                            numpy.float64(-0.0000000000000000011625142324443452),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.04547284088339867),
                            numpy.float64(0.00000000000000000016330933027767818),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.035367765131532274),
                            numpy.float64(-0.0000000000000000009869723873189076),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.02893726238034349),
                            numpy.float64(-0.00000000000000000009662744851500827),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.024485375860256887),
                            numpy.float64(-0.000000000000000001149537084009613),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.02122065907814378),
                            numpy.float64(0.0000000000000000017059737274086658),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.018724110938995286),
                            numpy.float64(0.000000000000000000881510938898954),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.016753151736008654),
                            numpy.float64(-0.0000000000000000013202448604516062),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.015157611897126696),
                            numpy.float64(0.000000000000000000675954372683546),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.01383954589266639),
                            numpy.float64(0.0000000000000000008078526646412535),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.012732297425997631),
                            numpy.float64(0.00000000000000000017919213416430043),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.011788699545460008),
                            numpy.float64(0.000000000000000000666037210651152),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.010973559311688615),
                            numpy.float64(0.000000000000000000452760332181136),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.01025740427988246),
                            numpy.float64(0.0000000000000000005715852605373118),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.00960910459824051),
                            numpy.float64(-0.00000000000000000036666946471079842),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.008986355259023526),
                            numpy.float64(-0.000000000000000000320433976550847),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.008327115997597955),
                            numpy.float64(0.0000000000000000008618694896373386),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.007551468176501432),
                            numpy.float64(-0.00000000000000000008492307901900414),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.006585343763712261),
                            numpy.float64(0.0000000000000000002224514552737167),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.005405453291432151),
                            numpy.float64(-0.0000000000000000003141319316546961),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.00407993240560434),
                            numpy.float64(0.00000000000000000016362318030205914),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.0027652579189205322),
                            numpy.float64(0.0000000000000000001658177124739989),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.0016436307978093597),
                            numpy.float64(-0.000000000000000000005343077563297589),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.0008361742639658701),
                            numpy.float64(-0.00000000000000000001949710672957039),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.00035446593346812673),
                            numpy.float64(-0.000000000000000000005638324403413975),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.00012121521420485887),
                            numpy.float64(0.000000000000000000005168177557928168),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.00003201152607657205),
                            numpy.float64(-0.0000000000000000000011919997370531597),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.000006110125403746142),
                            numpy.float64(0.0000000000000000000001333824885359168),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(0.0000007485604805690301),
                            numpy.float64(-0.000000000000000000000009591512195984102),
                        ]
                    ),
                    numpy.array(
                        [
                            numpy.float64(-0.000000044129183432426896),
                            numpy.float64(0.000000000000000000000001786021469414917),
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
                    numpy.array(z2h),
                    numpy.array(z2l),
                    numpy.array(numpy.int32(32)),
                    c,
                    pl,
                )
            )
            zh = numpy.array((zh) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
            zl = numpy.array((zl) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")]))
            ph = numpy.array(
                muldd(
                    numpy.array(zh),
                    numpy.array(zl),
                    numpy.array(ph),
                    numpy.array(pl),
                    pl,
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
                ((((off)[(i).astype(numpy.uintp, casting="safe")]) - (sh)) + (ph))
                + (pl)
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
            r = numpy.array((th) + (tm))
            d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                numpy.float64(0)
            )
            d = numpy.array((r) - (th))
            if (((d).view(numpy.uint64)) << (numpy.uint64(12))) == (numpy.uint64(0)):
                ad: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                    numpy.float64(0)
                )
                ad = numpy.array(numpy.abs(d))
                am: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                    numpy.float64(0)
                )
                am = numpy.array(numpy.abs(tm))
                if (ad) > (am):
                    r = numpy.array((r) - ((d) * (numpy.float64(0.0009765625))))

                if (ad) < (am):
                    r = numpy.array((r) + ((d) * (numpy.float64(0.0009765625))))

    rf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    rf = numpy.array((r).astype(numpy.float16, casting="unsafe"))
    return numpy.array(rf)


cr_atan2pif16_vectorised = numpy.vectorize(
    cr_atan2pif16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
