# Correctly-rounded Euclidean distance function (hypot) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/a0fce681ad2f73dcf4876a375ada09e0519dbf70/src/binary64/hypot/hypot.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import numpy

from .. import utils


def get_flags() -> None:
    flag: None = None
    return flag


def set_flags(flag: None) -> None:
    pass


def fasttwosum(
    x: utils.Scalar[numpy.float64],
    y: utils.Scalar[numpy.float64],
    e: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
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


def as_hypot_denorm(
    a: utils.Scalar[numpy.uint64], b: utils.Scalar[numpy.uint64], flag: None
) -> utils.Scalar[numpy.float64]:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    af: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    af = numpy.array(((a).view(numpy.int64)).astype(numpy.float64, casting="unsafe"))
    bf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    bf = numpy.array(((b).view(numpy.int64)).astype(numpy.float64, casting="unsafe"))
    underflow: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    underflow = numpy.array(numpy.int32(0))
    a = numpy.array((a) << (numpy.uint64(1)))
    b = numpy.array((b) << (numpy.uint64(1)))
    rm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    rm = numpy.array(
        (numpy.sqrt(((af) * (af)) + ((bf) * (bf)))).astype(
            numpy.uint64, casting="unsafe"
        )
    )
    tm: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    tm = numpy.array(((rm) << (numpy.uint64(1))).view(numpy.int64))
    D: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    D = numpy.array(
        (
            (((a) * (a)) + ((b) * (b)))
            - (((tm).view(numpy.uint64)) * ((tm).view(numpy.uint64)))
        ).view(numpy.int64)
    )
    while True:
        if (D) <= ((numpy.int64(2)) * (tm)):
            break

        D = numpy.array((D) - (((numpy.int64(2)) * (tm)) + (numpy.int64(1))))
        tm = numpy.array((tm) + (numpy.int64(1)))

    while True:
        if (D) >= (numpy.int64(0)):
            break

        D = numpy.array((D) + (((numpy.int64(2)) * (tm)) - (numpy.int64(1))))
        tm = numpy.array((tm) - (numpy.int64(1)))

    if (D) == (numpy.int64(0)):
        set_flags(flag)

    rb: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    rb = numpy.array(((tm) & (numpy.int64(1))).astype(numpy.int32, casting="unsafe"))
    rb2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    rb2 = numpy.array(numpy.uint32((D) >= (tm)))
    sb: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    sb = numpy.array(numpy.uint32((D) != (numpy.int64(0))))
    rm = numpy.array(((tm) >> (numpy.int64(1))).view(numpy.uint64))
    underflow = numpy.array(numpy.uint32((rm) < (numpy.uint64(4503599627370496))))
    if (sb) != (numpy.int32(0)):
        op: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        op = numpy.array(numpy.float64(1.0))
        om: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        om = numpy.array(numpy.float64(1.0))
        if (op) == (om):
            rm = numpy.array((rm) + ((rb).astype(numpy.uint64, casting="unsafe")))
            if (((rm) >> (numpy.uint64(52))) != (numpy.uint64(0))) and (
                (rb2) != (numpy.int32(0))
            ):
                underflow = numpy.array(numpy.int32(0))

        else:
            if (op) > (numpy.float64(1.0)):
                rm = numpy.array((rm) + (numpy.uint64(1)))
                if (((rm) >> (numpy.uint64(52))) != (numpy.uint64(0))) and (
                    ((tm) & (numpy.int64(1))) != (numpy.int64(0))
                ):
                    underflow = numpy.array(numpy.int32(0))

        if (underflow) != (numpy.int32(0)):
            trig_uf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            trig_uf = numpy.array(numpy.float64(2.2250738585072014e-308))
            trig_uf = numpy.array((trig_uf) * (trig_uf))

    xi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xi = numpy.array((rm).view(numpy.float64))
    return numpy.array(xi)


def as_hypot_hard(
    x: utils.Scalar[numpy.float64], y: utils.Scalar[numpy.float64], flag: None
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    op: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    op = numpy.array(numpy.float64(1.0))
    om: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    om = numpy.array(numpy.float64(1.0))
    xi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xi = numpy.array(x)
    yi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yi = numpy.array(y)
    bm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    bm = numpy.array(
        (((xi).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
        | (numpy.uint64(4503599627370496))
    )
    lm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    lm = numpy.array(
        (((yi).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
        | (numpy.uint64(4503599627370496))
    )
    be: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    be = numpy.array(
        (((xi).view(numpy.uint64)) >> (numpy.uint64(52))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    le: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    le = numpy.array(
        (((yi).view(numpy.uint64)) >> (numpy.uint64(52))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    ri: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ri = numpy.array(numpy.sqrt(((x) * (x)) + ((y) * (y))))
    bs: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    bs = numpy.array(numpy.int32(2))
    rm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    rm = numpy.array(((ri).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    re: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    re = numpy.array(
        (
            (((ri).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023))
        ).astype(numpy.int32, casting="unsafe")
    )
    rm = numpy.array((rm) | (numpy.uint64(4503599627370496)))
    if True:  # scope
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        i = numpy.array(numpy.int32(0))
        while True:
            if (i) >= (numpy.int32(3)):
                break

            if True:  # scope
                if (rm) == (numpy.uint64(4503599627370496)):
                    rm = numpy.array(numpy.uint64(9007199254740991))
                    re = numpy.array((re) - (numpy.int32(1)))
                else:
                    rm = numpy.array((rm) - (numpy.uint64(1)))

            i = numpy.array((i) + (numpy.int32(1)))

    bm = numpy.array((bm) << ((bs).astype(numpy.uint64, casting="unsafe")))
    m2: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m2 = numpy.array((bm) * (bm))
    de: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    de = numpy.array((be) - (le))
    ls: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    ls = numpy.array((bs) - (de))
    if (ls) >= (numpy.int32(0)):
        lm = numpy.array((lm) << ((ls).astype(numpy.uint64, casting="unsafe")))
        m2 = numpy.array((m2) + ((lm) * (lm)))
    else:
        lm2: numpy.ndarray[tuple[()], numpy.dtype[utils.uint128]] = numpy.zeros(
            (), dtype=utils.uint128
        )
        lm2 = numpy.array(
            utils.uint128_multiply(
                numpy.array(utils.uint128_from_uint64(numpy.array(lm))),
                numpy.array(utils.uint128_from_uint64(numpy.array(lm))),
            )
        )
        ls = numpy.array((ls) * (numpy.int32(2)))
        m2 = numpy.array(
            (m2)
            + (
                utils.uint128_as_uint64(
                    numpy.array(
                        utils.uint128_shift_right(
                            numpy.array(lm2),
                            numpy.array(utils.int32_as_uint128(numpy.array(-(ls)))),
                        )
                    )
                )
            )
        )
        m2 = numpy.array(
            (m2)
            | (
                numpy.uint64(
                    utils.uint128_not_equal(
                        numpy.array(
                            utils.uint128_shift_left(
                                numpy.array(lm2),
                                numpy.array(
                                    utils.int32_as_uint128(
                                        numpy.array((numpy.int32(128)) + (ls))
                                    )
                                ),
                            )
                        ),
                        numpy.array(
                            utils.uint128_from_high_low(
                                numpy.array(numpy.uint64(0x00000000000000)),
                                numpy.array(numpy.uint64(0x00000000000000)),
                            )
                        ),
                    )
                )
            )
        )

    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    k = numpy.array((bs) + (re))
    D: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    while True:
        rm = numpy.array(
            (rm)
            + (
                (
                    (numpy.int32(1))
                    + (numpy.uint32((rm) >= (numpy.uint64(9007199254740992))))
                ).astype(numpy.uint64, casting="unsafe")
            )
        )
        tm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        tm = numpy.array((rm) << ((k).astype(numpy.uint64, casting="unsafe")))
        rm2: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        rm2 = numpy.array((tm) * (tm))
        D = numpy.array(((m2) - (rm2)).view(numpy.int64))
        if (D) <= (numpy.int64(0)):
            break

    if (D) == (numpy.int64(0)):
        set_flags(flag)
    else:
        if (op) == (om):
            tm_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                (), dtype=numpy.uint64
            )
            tm_0 = numpy.array(
                ((rm) << ((k).astype(numpy.uint64, casting="unsafe")))
                - (
                    (
                        (numpy.int32(1))
                        << (
                            (k)
                            - (numpy.uint32((rm) <= (numpy.uint64(9007199254740992))))
                        )
                    ).astype(numpy.uint64, casting="unsafe")
                )
            )
            D = numpy.array(((m2) - ((tm_0) * (tm_0))).view(numpy.int64))
            if (D) != (numpy.int64(0)):
                rm = numpy.array((rm) + (((D) >> (numpy.int64(63))).view(numpy.uint64)))
            else:
                rm = numpy.array(
                    (rm)
                    - (
                        (rm)
                        & (
                            (
                                (numpy.int32(1))
                                << (
                                    (numpy.int32(1))
                                    - (
                                        numpy.uint32(
                                            (rm) <= (numpy.uint64(9007199254740992))
                                        )
                                    )
                                )
                            ).astype(numpy.uint64, casting="unsafe")
                        )
                    )
                )

        else:
            rm = numpy.array(
                (rm)
                - (
                    (
                        (numpy.uint32((op) == (numpy.float64(1.0))))
                        << (numpy.uint32((rm) > (numpy.uint64(9007199254740992))))
                    ).astype(numpy.uint64, casting="unsafe")
                )
            )

    if (rm) >= (numpy.uint64(9007199254740992)):
        rm = numpy.array((rm) >> (numpy.uint64(1)))
        re = numpy.array((re) + (numpy.int32(1)))

    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    e = numpy.array(
        (((be) - (numpy.int32(1))) + (re)).astype(numpy.int64, casting="safe")
    )
    xi = numpy.array(
        (
            (((e) << (numpy.int64(52))) + ((rm).view(numpy.int64))).view(numpy.uint64)
        ).view(numpy.float64)
    )
    return numpy.array(xi)


def as_hypot_overflow() -> utils.Scalar[numpy.float64]:
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(numpy.float64(1.7976931348623157e308))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f = numpy.array((z) + (z))
    return numpy.array(f)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def hypot(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]],
    y: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded Euclidean distance function (hypot) for binary64 values."""
    return hypot_vectorised(x, y)


def hypot_scalar(
    x: utils.Scalar[numpy.float64], y: utils.Scalar[numpy.float64]
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    flag: None = None
    flag = get_flags()  # type: ignore[func-returns-value]
    xi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xi = numpy.array(x)
    yi: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yi = numpy.array(y)
    emsk: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    emsk = numpy.array(numpy.uint64(9218868437227405312))
    ex: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ex = numpy.array(((xi).view(numpy.uint64)) & (emsk))
    ey: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ey = numpy.array(((yi).view(numpy.uint64)) & (emsk))
    x = numpy.array(numpy.abs(x))
    y = numpy.array(numpy.abs(y))
    if ((ex) == (emsk)) or ((ey) == (emsk)):
        wx: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        wx = numpy.array(((xi).view(numpy.uint64)) << (numpy.uint64(1)))
        wy: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        wy = numpy.array(((yi).view(numpy.uint64)) << (numpy.uint64(1)))
        wm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        wm = numpy.array((emsk) << (numpy.uint64(1)))
        ninf: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        ninf = numpy.array(numpy.uint32(((wx) == (wm)) ^ ((wy) == (wm))))
        nqnn: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        nqnn = numpy.array(
            numpy.uint32(
                (((wx) >> (numpy.uint64(52))) == (numpy.uint64(4095)))
                ^ (((wy) >> (numpy.uint64(52))) == (numpy.uint64(4095)))
            )
        )
        if ((ninf) != (numpy.int32(0))) and ((nqnn) != (numpy.int32(0))):
            return numpy.array(((x) * (x)) if ((wx) == (wm)) else ((y) * (y)))

        return numpy.array((x) + (y))

    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    u = numpy.array(max(y, x))
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array(min(x, y))
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xd = numpy.array(u)
    yd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yd = numpy.array(v)
    ey = numpy.array((yd).view(numpy.uint64))
    if ((ey) >> (numpy.uint64(52))) == (numpy.uint64(0)):
        if (ey) == (numpy.uint64(0)):
            return numpy.array(xd)

        ex = numpy.array((xd).view(numpy.uint64))
        if ((ex) >> (numpy.uint64(52))) == (numpy.uint64(0)):
            return numpy.array(as_hypot_denorm(ex, ey, flag))

        nz: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        nz = numpy.array(
            (utils.count_leading_zeros_uint64(numpy.array(ey))).view(numpy.int32)
        )
        ey = numpy.array(
            (ey) << (((nz) - (numpy.int32(11))).astype(numpy.uint64, casting="unsafe"))
        )
        ey = numpy.array((ey) & (numpy.uint64(4503599627370495)))
        ey = numpy.array(
            (ey)
            - (
                (
                    (((nz).astype(numpy.int64, casting="safe")) - (numpy.int64(12)))
                    << (numpy.int64(52))
                ).view(numpy.uint64)
            )
        )
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t = numpy.array((ey).view(numpy.float64))
        yd = numpy.array(t)

    de: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    de = numpy.array(((xd).view(numpy.uint64)) - ((yd).view(numpy.uint64)))
    if (de) > (numpy.uint64(121597189939003392)):
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r = numpy.array(
            utils.mul_add_float64(
                numpy.array(numpy.float64(7.450580596923828e-9)),
                numpy.array(v),
                numpy.array(u),
            )
        )
        return numpy.array(r)

    off: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    off = numpy.array(
        (
            (numpy.uint64(4607182418800017408)) - (((xd).view(numpy.uint64)) & (emsk))
        ).view(numpy.int64)
    )
    xd = numpy.array(
        (((xd).view(numpy.uint64)) + ((off).view(numpy.uint64))).view(numpy.float64)
    )
    yd = numpy.array(
        (((yd).view(numpy.uint64)) + ((off).view(numpy.uint64))).view(numpy.float64)
    )
    x = numpy.array(xd)
    y = numpy.array(yd)
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((x) * (x))
    dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx2 = numpy.array(
        utils.mul_add_float64(numpy.array(x), numpy.array(x), numpy.array(-(x2)))
    )
    y2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    y2 = numpy.array((y) * (y))
    dy2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dy2 = numpy.array(
        utils.mul_add_float64(numpy.array(y), numpy.array(y), numpy.array(-(y2)))
    )
    r2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r2 = numpy.array((x2) + (y2))
    ir2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ir2 = numpy.array((numpy.float64(0.5)) / (r2))
    dr2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dr2 = numpy.array((((x2) - (r2)) + (y2)) + ((dx2) + (dy2)))
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array(numpy.sqrt(r2))
    rsqrt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rsqrt = numpy.array((th) * (ir2))
    dz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dz = numpy.array(
        (dr2)
        - (utils.mul_add_float64(numpy.array(th), numpy.array(th), numpy.array(-(r2))))
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl = numpy.array((rsqrt) * (dz))
    th = numpy.array(fasttwosum(th, tl, tl))
    thd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    thd = numpy.array(th)
    tld: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tld = numpy.array(numpy.abs(tl))
    ex = numpy.array((thd).view(numpy.uint64))
    ey = numpy.array((tld).view(numpy.uint64))
    ex = numpy.array((ex) & (numpy.uint64(9218868437227405312)))
    aidr: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    aidr = numpy.array(((ey) + (numpy.uint64(4602678819172646912))) - (ex))
    mid: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    mid = numpy.array(
        (((aidr) - (numpy.uint64(4363988038922010624))) + (numpy.uint64(16)))
        >> (numpy.uint64(5))
    )
    midm: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    midm = numpy.array(
        (((aidr) - (numpy.uint64(4359484439294640128))) + (numpy.uint64(16)))
        >> (numpy.uint64(5))
    )
    if (
        (((mid) == (numpy.uint64(0))) or ((midm) == (numpy.uint64(0))))
        or ((aidr) < (numpy.uint64(4156822456062967808)))
    ) or ((aidr) > (numpy.uint64(4368491638549380992))):
        thd = numpy.array(as_hypot_hard(x, y, flag))

    thd = numpy.array(
        (((thd).view(numpy.uint64)) - ((off).view(numpy.uint64))).view(numpy.float64)
    )
    if ((thd).view(numpy.uint64)) >= (numpy.uint64(9218868437227405312)):
        return numpy.array(as_hypot_overflow())

    return numpy.array(thd)


hypot_vectorised = numpy.vectorize(
    hypot_scalar, otypes=[numpy.dtype(numpy.float64)], signature="(),()->()"
)
