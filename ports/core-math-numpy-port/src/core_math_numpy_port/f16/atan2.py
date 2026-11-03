# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/atan2/atan2f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def muldd(
    xh: numpy.float64,
    xl: numpy.float64,
    ch: numpy.float64,
    cl: numpy.float64,
    l: list[numpy.float64],
) -> numpy.float64:
    ahlh: numpy.float64 = numpy.float64(0)
    ahlh = (ch) * (xl)
    alhh: numpy.float64 = numpy.float64(0)
    alhh = (cl) * (xh)
    ahhh: numpy.float64 = numpy.float64(0)
    ahhh = (ch) * (xh)
    ahhl: numpy.float64 = numpy.float64(0)
    ahhl = utils.mul_add_float64(ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    return ch


def polydd(
    xh: numpy.float64,
    xl: numpy.float64,
    n: numpy.int32,
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: list[numpy.float64],
) -> numpy.float64:
    i: numpy.int32 = numpy.int32(0)
    i = (n) - (numpy.int32(1))
    ch: numpy.float64 = numpy.float64(0)
    ch = ((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
    cl: numpy.float64 = numpy.float64(0)
    cl = ((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
    while (i := i - 1) >= (numpy.int32(0)):
        ch = muldd(xh, xl, ch, cl, [cl])
        th: numpy.float64 = numpy.float64(0)
        th = (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
        tl: numpy.float64 = numpy.float64(0)
        tl = (
            (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]) - (th)
        ) + (ch)
        ch = th
        cl = (cl) + (
            (tl) + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
        )

    l[0] = cl
    return ch


def cr_atan2f_tiny(y: numpy.float32, x: numpy.float32) -> numpy.float16:
    return cr_atan2f_tiny_vectorised(y, x)  # type: ignore


def cr_atan2f_tiny_scalar(y: numpy.float32, x: numpy.float32) -> numpy.float16:
    dy: numpy.float64 = numpy.float64(0)
    dy = (y).astype(numpy.float64, casting="safe")
    dx: numpy.float64 = numpy.float64(0)
    dx = (x).astype(numpy.float64, casting="safe")
    z: numpy.float64 = numpy.float64(0)
    z = (dy) / (dx)
    e: numpy.float64 = numpy.float64(0)
    e = utils.mul_add_float64(
        -(z),
        (x).astype(numpy.float64, casting="safe"),
        (y).astype(numpy.float64, casting="safe"),
    )
    c: numpy.float64 = numpy.float64(0)
    c = numpy.float64(-0.3333333333333333)
    zz: numpy.float64 = numpy.float64(0)
    zz = (z) * (z)
    cz: numpy.float64 = numpy.float64(0)
    cz = (c) * (z)
    e = ((e) / ((x).astype(numpy.float64, casting="safe"))) + ((cz) * (zz))
    t: numpy.float64 = numpy.float64(0)
    t = z
    if (((t).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
        if ((z) * (e)) > (numpy.float64(0)):
            t = (
                ((t).view(numpy.uint64))
                + ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
            ).view(numpy.float64)
        else:
            t = (
                ((t).view(numpy.uint64))
                - ((numpy.int32(1)).astype(numpy.uint64, casting="unsafe"))
            ).view(numpy.float64)

    res: numpy.float16 = numpy.float16(0)
    res = (t).astype(numpy.float16, casting="unsafe")
    return res


cr_atan2f_tiny_vectorised = numpy.vectorize(
    cr_atan2f_tiny_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)


def cr_atan2f16(yf16: numpy.float16, xf16: numpy.float16) -> numpy.float16:
    return cr_atan2f16_vectorised(yf16, xf16)  # type: ignore


def cr_atan2f16_scalar(yf16: numpy.float16, xf16: numpy.float16) -> numpy.float16:
    y: numpy.float32 = numpy.float32(0)
    y = (yf16).astype(numpy.float32, casting="safe")
    x: numpy.float32 = numpy.float32(0)
    x = (xf16).astype(numpy.float32, casting="safe")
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
    tx: numpy.float32 = numpy.float32(0)
    tx = x
    ty: numpy.float32 = numpy.float32(0)
    ty = y
    ux: numpy.uint32 = numpy.uint32(0)
    ux = (tx).view(numpy.uint32)
    uy: numpy.uint32 = numpy.uint32(0)
    uy = (ty).view(numpy.uint32)
    ax: numpy.uint32 = numpy.uint32(0)
    ax = (ux) & (numpy.uint32(2147483647))
    ay: numpy.uint32 = numpy.uint32(0)
    ay = (uy) & (numpy.uint32(2147483647))
    if ((ay) >= (numpy.uint32(2139095040))) or ((ax) >= (numpy.uint32(2139095040))):
        if (ay) > (numpy.uint32(2139095040)):
            return ((x) + (y)).astype(numpy.float16, casting="unsafe")

        if (ax) > (numpy.uint32(2139095040)):
            return ((x) + (y)).astype(numpy.float16, casting="unsafe")

        yinf: numpy.uint32 = numpy.uint32(0)
        yinf = numpy.uint32((ay) == (numpy.uint32(2139095040)))
        xinf: numpy.uint32 = numpy.uint32(0)
        xinf = numpy.uint32((ax) == (numpy.uint32(2139095040)))
        if ((yinf) & (xinf)) != (numpy.uint32(0)):
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return (
                    (numpy.float64(2.356194490192345))
                    * (
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            else:
                return (
                    (numpy.float64(0.7853981633974483))
                    * (
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")

        if (xinf) != (numpy.uint32(0)):
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return (
                    (numpy.float64(3.141592653589793))
                    * (
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")
            else:
                return (
                    (numpy.float64(0))
                    * (
                        (sgn)[
                            ((uy) >> (numpy.uint32(31))).astype(
                                numpy.uintp, casting="safe"
                            )
                        ]
                    )
                ).astype(numpy.float16, casting="unsafe")

        if (yinf) != (numpy.uint32(0)):
            return (
                (numpy.float64(1.5707963267948966))
                * (
                    (sgn)[
                        ((uy) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")
                    ]
                )
            ).astype(numpy.float16, casting="unsafe")

    if (ay) == (numpy.uint32(0)):
        if (ax) == (numpy.uint32(0)):
            i: numpy.uint32 = numpy.uint32(0)
            i = (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4))) + (
                ((ux) >> (numpy.uint32(31))) * (numpy.uint32(2))
            )
            if ((ux) >> (numpy.uint32(31))) != (numpy.uint32(0)):
                return (
                    ((off)[(i).astype(numpy.uintp, casting="safe")])
                    + ((offl)[(i).astype(numpy.uintp, casting="safe")])
                ).astype(numpy.float16, casting="unsafe")
            else:
                return ((off)[(i).astype(numpy.uintp, casting="safe")]).astype(
                    numpy.float16, casting="unsafe"
                )

        if ((ux) >> (numpy.uint32(31))) == (numpy.uint32(0)):
            return (
                (numpy.float64(0))
                * (
                    (sgn)[
                        ((uy) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")
                    ]
                )
            ).astype(numpy.float16, casting="unsafe")

    gt: numpy.uint32 = numpy.uint32(0)
    gt = numpy.uint32((ay) > (ax))
    i: numpy.uint32 = numpy.uint32(0)
    i = (
        (((uy) >> (numpy.uint32(31))) * (numpy.uint32(4)))
        + (((ux) >> (numpy.uint32(31))) * (numpy.uint32(2)))
    ) + (gt)
    zx: numpy.float64 = numpy.float64(0)
    zx = (x).astype(numpy.float64, casting="safe")
    zy: numpy.float64 = numpy.float64(0)
    zy = (y).astype(numpy.float64, casting="safe")
    z: numpy.float64 = numpy.float64(0)
    z = (
        (((m)[(gt).astype(numpy.uintp, casting="safe")]) * (zx))
        + (((m)[((numpy.uint32(1)) + (gt)).astype(numpy.uintp, casting="safe")]) * (zy))
    ) / (
        (((m)[(gt).astype(numpy.uintp, casting="safe")]) * (zy))
        + (((m)[((numpy.uint32(1)) + (gt)).astype(numpy.uintp, casting="safe")]) * (zx))
    )
    r: numpy.float64 = numpy.float64(0)
    d: numpy.int32 = numpy.int32(0)
    d = ((ax).view(numpy.int32)) - ((ay).view(numpy.int32))
    if ((d) < (numpy.int32(226492416))) and ((d) > (numpy.int32(-226492416))):
        z2: numpy.float64 = numpy.float64(0)
        z2 = (z) * (z)
        z4: numpy.float64 = numpy.float64(0)
        z4 = (z2) * (z2)
        z8: numpy.float64 = numpy.float64(0)
        z8 = (z4) * (z4)
        cn0: numpy.float64 = numpy.float64(0)
        cn0 = ((cn)[numpy.uintp(0)]) + ((z2) * ((cn)[numpy.uintp(1)]))
        cn2: numpy.float64 = numpy.float64(0)
        cn2 = ((cn)[numpy.uintp(2)]) + ((z2) * ((cn)[numpy.uintp(3)]))
        cn4: numpy.float64 = numpy.float64(0)
        cn4 = ((cn)[numpy.uintp(4)]) + ((z2) * ((cn)[numpy.uintp(5)]))
        cn6: numpy.float64 = numpy.float64(0)
        cn6 = (cn)[numpy.uintp(6)]
        cn0 = (cn0) + ((z4) * (cn2))
        cn4 = (cn4) + ((z4) * (cn6))
        cn0 = (cn0) + ((z8) * (cn4))
        cd0: numpy.float64 = numpy.float64(0)
        cd0 = ((cd)[numpy.uintp(0)]) + ((z2) * ((cd)[numpy.uintp(1)]))
        cd2: numpy.float64 = numpy.float64(0)
        cd2 = ((cd)[numpy.uintp(2)]) + ((z2) * ((cd)[numpy.uintp(3)]))
        cd4: numpy.float64 = numpy.float64(0)
        cd4 = ((cd)[numpy.uintp(4)]) + ((z2) * ((cd)[numpy.uintp(5)]))
        cd6: numpy.float64 = numpy.float64(0)
        cd6 = (cd)[numpy.uintp(6)]
        cd0 = (cd0) + ((z4) * (cd2))
        cd4 = (cd4) + ((z4) * (cd6))
        cd0 = (cd0) + ((z8) * (cd4))
        r = (cn0) / (cd0)
    else:
        r = numpy.float64(1)

    z = (z) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")])
    r = ((z) * (r)) + ((off)[(i).astype(numpy.uintp, casting="safe")])
    res: numpy.float64 = numpy.float64(0)
    res = r
    if (
        (((res).view(numpy.uint64)) + (numpy.uint64(8))) & (numpy.uint64(268435455))
    ) <= (numpy.uint64(16)):
        if ((ay) < (ax)) and (
            (((ax) + (ay)) >> (numpy.uint32(23))) >= (numpy.uint32(25))
        ):
            return cr_atan2f_tiny(y, x)

        zh: numpy.float64 = numpy.float64(0)
        zl: numpy.float64 = numpy.float64(0)
        if (gt) == (numpy.uint32(0)):
            zh = (zy) / (zx)
            zl = (utils.mul_add_float64(zh, -(zx), zy)) / (zx)
        else:
            zh = (zx) / (zy)
            zl = (utils.mul_add_float64(zh, -(zy), zx)) / (zy)

        z2l: numpy.float64 = numpy.float64(0)
        z2h: numpy.float64 = numpy.float64(0)
        z2h = muldd(zh, zl, zh, zl, [z2l])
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
        pl: numpy.float64 = numpy.float64(0)
        ph: numpy.float64 = numpy.float64(0)
        ph = polydd(z2h, z2l, numpy.int32(32), c, [pl])
        zh = (zh) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")])
        zl = (zl) * ((sgn)[(gt).astype(numpy.uintp, casting="safe")])
        ph = muldd(zh, zl, ph, pl, [pl])
        sh: numpy.float64 = numpy.float64(0)
        sh = (ph) + ((off)[(i).astype(numpy.uintp, casting="safe")])
        sl: numpy.float64 = numpy.float64(0)
        sl = (
            ((((off)[(i).astype(numpy.uintp, casting="safe")]) - (sh)) + (ph)) + (pl)
        ) + ((offl)[(i).astype(numpy.uintp, casting="safe")])
        rf: numpy.float32 = numpy.float32(0)
        rf = (sh).astype(numpy.float32, casting="unsafe")
        th: numpy.float64 = numpy.float64(0)
        th = (rf).astype(numpy.float64, casting="safe")
        dh: numpy.float64 = numpy.float64(0)
        dh = (sh) - (th)
        tm: numpy.float64 = numpy.float64(0)
        tm = (dh) + (sl)
        tth: numpy.float64 = numpy.float64(0)
        tth = th
        if ((th) + ((th) * (numpy.float64(0.0000000000000000008673617379884035)))) == (
            (th) - ((th) * (numpy.float64(0.0000000000000000008673617379884035)))
        ):
            tth = (
                ((tth).view(numpy.uint64))
                & (
                    ((numpy.int32(2047)).astype(numpy.uint64, casting="unsafe"))
                    << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
                )
            ).view(numpy.float64)
            tth = (
                ((tth).view(numpy.uint64))
                - (
                    ((numpy.int32(24)).astype(numpy.uint64, casting="unsafe"))
                    << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
                )
            ).view(numpy.float64)
            if (numpy.abs(tm)) > (tth):
                tm = (tm) * (numpy.float64(1.25))
            else:
                tm = (tm) * (numpy.float64(0.75))

        r = (th) + (tm)

    rf: numpy.float16 = numpy.float16(0)
    rf = (r).astype(numpy.float16, casting="unsafe")
    return rf


cr_atan2f16_vectorised = numpy.vectorize(
    cr_atan2f16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
