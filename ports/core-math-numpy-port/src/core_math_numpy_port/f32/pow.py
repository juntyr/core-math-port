# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/97f312067eacd1df352f2db7ca1d6944c2ebf44a/src/binary32/pow/powf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def is_signalingf(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.int32]:
    x = numpy.array(x, copy=True)
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    u = numpy.array(x)
    u = numpy.array(
        (((u).view(numpy.uint32)) ^ ((numpy.int32(4194304)).view(numpy.uint32))).view(
            numpy.float32
        )
    )
    return numpy.array(
        numpy.uint32(
            (((u).view(numpy.uint32)) & (numpy.uint32(2147483647)))
            > (numpy.uint32(2143289344))
        )
    )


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
        numpy.float64(0.0)
    )
    ahlh = numpy.array((ch) * (xl))
    alhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    alhh = numpy.array((cl) * (xh))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahhl = numpy.array(
        utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + ((alhh) + (ahlh)))
    ch = numpy.array((ahhh) + (ahhl))
    l[()] = ((ahhh) - (ch)) + (ahhl)
    return numpy.array(ch)


def mulddd(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    ch: utils.Scalar[numpy.float64],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    ahlh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahlh = numpy.array((ch) * (xl))
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahhh = numpy.array((ch) * (xh))
    ahhl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahhl = numpy.array(
        utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    ahhl = numpy.array((ahhl) + (ahlh))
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
        numpy.float64(0.0)
    )
    ch = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    cl = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
    while (i := i - 1) >= (numpy.int32(0)):
        ch = numpy.array(
            muldd(
                numpy.array(xh), numpy.array(xl), numpy.array(ch), numpy.array(cl), cl
            )
        )
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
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


def as_powf_accurate2(
    x0: utils.Scalar[numpy.float32],
    y0: utils.Scalar[numpy.float32],
    is_exact_0: utils.Scalar[numpy.int32],
    flag: None,
) -> utils.Scalar[numpy.float32]:
    x0 = numpy.array(x0, copy=True)
    y0 = numpy.array(y0, copy=True)
    is_exact_0 = numpy.array(is_exact_0, copy=True)
    o: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    o = numpy.array([numpy.float64(1.0), numpy.float64(2.0)])
    ch: numpy.ndarray[
        tuple[typing.Literal[13], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
    ch = numpy.array(
        [
            numpy.array(
                [
                    numpy.float64(2.8853900817779268),
                    numpy.float64(4.071054748191002e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.9617966939259756),
                    numpy.float64(5.057761609823965e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.5770780163555853),
                    numpy.float64(5.2552074957089844e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.4121985831111324),
                    numpy.float64(1.2966716928545934e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.3205988979753255),
                    numpy.float64(2.2721007160373763e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.26230818925246924),
                    numpy.float64(-1.3180082845309455e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.22195308322397042),
                    numpy.float64(-7.03730411210251e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.19235933776779732),
                    numpy.float64(1.3451966316321192e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.16972889712828465),
                    numpy.float64(-4.892356301506132e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.15185945002402543),
                    numpy.float64(1.1034764462533595e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.13749878152691522),
                    numpy.float64(-1.0236531880234422e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.12347055433477307),
                    numpy.float64(-2.2899638320795317e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.13806280141791244),
                    numpy.float64(8.12205453916993e-18),
                ]
            ),
        ]
    )
    ce: numpy.ndarray[
        tuple[typing.Literal[18], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
    ce = numpy.array(
        [
            numpy.array([numpy.float64(1.0), numpy.float64(6.210306603644812e-30)]),
            numpy.array(
                [
                    numpy.float64(0.6931471805599453),
                    numpy.float64(2.3190468138467075e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.24022650695910072),
                    numpy.float64(-9.493931257207092e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.05550410866482158),
                    numpy.float64(-3.1658222912778202e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.009618129107628477),
                    numpy.float64(2.8324649708472296e-19),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.0013333558146428443),
                    numpy.float64(1.392811665254468e-20),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.0001540353039338161),
                    numpy.float64(1.1765991431639673e-20),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(1.5252733804059841e-5),
                    numpy.float64(-8.0442948550066915e-22),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(1.3215486790144314e-6),
                    numpy.float64(-6.293372509344185e-23),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(1.0178086009239703e-7),
                    numpy.float64(-1.3006186993534895e-24),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(7.054911620796934e-9),
                    numpy.float64(-1.659037271615654e-25),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(4.4455382718682324e-10),
                    numpy.float64(-5.296718261089315e-28),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(2.5678436021925767e-11),
                    numpy.float64(6.132224146744111e-28),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(1.3691488868804127e-12),
                    numpy.float64(-2.8921457069199386e-29),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(6.778715106350512e-14),
                    numpy.float64(-6.174675424236808e-30),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(3.132431569193972e-15),
                    numpy.float64(1.9136583918642863e-31),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(1.3594238037092167e-16),
                    numpy.float64(-8.23812497323582e-33),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(5.542771640076379e-18),
                    numpy.float64(-4.787321441390354e-35),
                ]
            ),
        ]
    )
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    x = numpy.array((x0).astype(numpy.float64, casting="safe"))
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    y = numpy.array((y0).astype(numpy.float64, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    e = numpy.array(
        (
            ((((t).view(numpy.uint64)) >> (numpy.uint64(52))) & (numpy.uint64(2047)))
            - (numpy.uint64(1023))
        ).astype(numpy.int32, casting="unsafe")
    )
    xsgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    xsgn = numpy.array(
        (((t).view(numpy.uint64)) >> (numpy.uint64(63))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    t = numpy.array(
        (
            ((t).view(numpy.uint64))
            & (
                (~((numpy.int32(0)).astype(numpy.uint64, casting="unsafe")))
                >> ((numpy.int32(12)).astype(numpy.uint64, casting="unsafe"))
            )
        ).view(numpy.float64)
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    k = numpy.array(
        numpy.uint32(((t).view(numpy.uint64)) > (numpy.uint64(1865452045155277)))
    )
    e = numpy.array((e) + (k))
    t = numpy.array(
        (
            ((t).view(numpy.uint64))
            | (
                (
                    ((numpy.int32(1023)).astype(numpy.int64, casting="safe"))
                    << ((numpy.int32(52)).astype(numpy.int64, casting="safe"))
                ).view(numpy.uint64)
            )
        ).view(numpy.float64)
    )
    x = numpy.array(t)
    xm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    xm = numpy.array((x) - ((o)[(k).astype(numpy.uintp, casting="unsafe")]))
    xp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    xp = numpy.array((x) + ((o)[(k).astype(numpy.uintp, casting="unsafe")]))
    zh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    zh = numpy.array((xm) / (xp))
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    zl = numpy.array(
        (utils.mul_add_float64(numpy.array(zh), numpy.array(-(xp)), numpy.array(xm)))
        / (xp)
    )
    z2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z2h = numpy.array(
        muldd(numpy.array(zh), numpy.array(zl), numpy.array(zh), numpy.array(zl), z2l)
    )
    z2h = numpy.array(
        polydd(
            numpy.array(z2h), numpy.array(z2l), numpy.array(numpy.int32(13)), ch, z2l
        )
    )
    zh = numpy.array(
        muldd(numpy.array(zh), numpy.array(zl), numpy.array(z2h), numpy.array(z2l), zl)
    )
    zh = numpy.array(mulddd(numpy.array(zh), numpy.array(zl), numpy.array(y), zl))
    ey: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ey = numpy.array(((e).astype(numpy.float64, casting="safe")) * (y))
    eh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    eh = numpy.array((ey) + (zh))
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    el = numpy.array((((ey) - (eh)) + (zh)) + (zl))
    ee: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ee = numpy.array(numpy.rint(eh))
    eh = numpy.array((eh) - (ee))
    eh = numpy.array(
        polydd(numpy.array(eh), numpy.array(el), numpy.array(numpy.int32(18)), ce, el)
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    r = numpy.array(
        (
            (
                (numpy.uint64(1023))
                + (((ee).astype(numpy.int64, casting="unsafe")).view(numpy.uint64))
            )
            << (numpy.uint64(52))
        ).view(numpy.float64)
    )
    ll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ll = numpy.array(el)
    lh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    lh = numpy.array(eh)
    if (
        ((is_exact_0) == (numpy.int32(0)))
        and (
            (((lh).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0))
        )
    ) or (
        ((is_exact_0) != (numpy.int32(0)))
        and (
            (
                (((lh).view(numpy.uint64)) + (numpy.uint64(1)))
                & (numpy.uint64(268435455))
            )
            <= (numpy.uint64(2))
        )
    ):
        if (numpy.abs(ll)) > (numpy.float64(4.0389678347315804e-28)):
            if (el) < (numpy.float64(0.0)):
                lh = numpy.array(
                    (((lh).view(numpy.uint64)) - (numpy.uint64(1))).view(numpy.float64)
                )
                eh = numpy.array(lh)
            else:
                lh = numpy.array(
                    (((lh).view(numpy.uint64)) + (numpy.uint64(1))).view(numpy.float64)
                )
                eh = numpy.array(lh)

    eh = numpy.array((eh) * (r))
    if ((xsgn) != (numpy.int32(0))) and ((isodd(numpy.array(y0))) != (numpy.int32(0))):
        eh = numpy.array(-(eh))

    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    res = numpy.array((eh).astype(numpy.float32, casting="unsafe"))
    if (is_exact_0) != (numpy.int32(0)):
        set_flag(flag)

    return numpy.array(res)


def isint(y0: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.int32]:
    y0 = numpy.array(y0, copy=True)
    wy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    wy = numpy.array(y0)
    ey: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    ey = numpy.array(
        (
            ((((wy).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255)))
            - (numpy.uint32(127))
        ).view(numpy.int32)
    )
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    s = numpy.array((ey) + (numpy.int32(9)))
    if (ey) >= (numpy.int32(0)):
        if (s) >= (numpy.int32(32)):
            return numpy.array(numpy.int32(1))

        return numpy.array(
            numpy.uint32(
                (((wy).view(numpy.uint32)) << ((s).view(numpy.uint32)))
                == (numpy.uint32(0))
            )
        )

    if (((wy).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
        return numpy.array(numpy.int32(1))

    return numpy.array(numpy.int32(0))


def isodd(y0: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.int32]:
    y0 = numpy.array(y0, copy=True)
    wy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    wy = numpy.array(y0)
    ey: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    ey = numpy.array(
        (
            ((((wy).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255)))
            - (numpy.uint32(127))
        ).view(numpy.int32)
    )
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    s = numpy.array((ey) + (numpy.int32(9)))
    odd: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    odd = numpy.array(numpy.int32(0))
    if (ey) >= (numpy.int32(0)):
        if ((s) < (numpy.int32(32))) and (
            (((wy).view(numpy.uint32)) << ((s).view(numpy.uint32))) == (numpy.uint32(0))
        ):
            odd = numpy.array(
                (
                    (
                        ((wy).view(numpy.uint32))
                        >> (((numpy.int32(32)) - (s)).view(numpy.uint32))
                    )
                    & (numpy.uint32(1))
                ).view(numpy.int32)
            )

        if (s) == (numpy.int32(32)):
            odd = numpy.array(
                (((wy).view(numpy.uint32)) & (numpy.uint32(1))).view(numpy.int32)
            )

    return numpy.array(odd)


def get_flag() -> None:
    flag: None = None
    return flag


def set_flag(flag: None) -> None:
    pass


def is_exact(
    x: utils.Scalar[numpy.float32], y: utils.Scalar[numpy.float32]
) -> utils.Scalar[numpy.int32]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    v = numpy.array(x)
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    w = numpy.array(y)
    if (
        (((v).view(numpy.uint32)) << (numpy.uint32(1))) != (numpy.uint32(2130706432))
    ) and ((((w).view(numpy.uint32)) << (numpy.uint32(16))) != (numpy.uint32(0))):
        return numpy.array(numpy.int32(0))

    if (((v).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(2130706432)):
        return numpy.array(numpy.int32(1))

    xmax: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.uint32]]
    xmax = numpy.array(
        [
            numpy.uint32(0),
            numpy.uint32(16777215),
            numpy.uint32(4095),
            numpy.uint32(255),
            numpy.uint32(63),
            numpy.uint32(27),
            numpy.uint32(15),
            numpy.uint32(9),
            numpy.uint32(7),
            numpy.uint32(5),
            numpy.uint32(5),
            numpy.uint32(3),
            numpy.uint32(3),
            numpy.uint32(3),
            numpy.uint32(3),
            numpy.uint32(3),
        ]
    )
    if ((y) >= (numpy.float32(0.0))) and ((isint(numpy.array(y))) != (numpy.int32(0))):
        m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
            numpy.uint32(0)
        )
        m = numpy.array(((v).view(numpy.uint32)) & (numpy.uint32(8388607)))
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        e = numpy.array(
            (
                ((((v).view(numpy.uint32)) << (numpy.uint32(1))) >> (numpy.uint32(24)))
                - (numpy.uint32(150))
            ).view(numpy.int32)
        )
        if (e) >= (numpy.int32(-149)):
            m = numpy.array((m) | (numpy.uint32(8388608)))
        else:
            e = numpy.array((e) + (numpy.int32(1)))

        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        t = numpy.array(
            (utils.count_trailing_zeros_uint32(numpy.array(m))).view(numpy.int32)
        )
        m = numpy.array((m) >> ((t).view(numpy.uint32)))
        e = numpy.array((e) + (t))
        if ((y) == (numpy.float32(0.0))) or ((y) == (numpy.float32(1.0))):
            return numpy.array(numpy.int32(1))

        if (m) == (numpy.uint32(1)):
            return numpy.array(
                numpy.uint32(
                    (
                        (numpy.float32(-149.0))
                        <= ((y) * ((e).astype(numpy.float32, casting="unsafe")))
                    )
                    and (
                        ((y) * ((e).astype(numpy.float32, casting="unsafe")))
                        < (numpy.float32(128.0))
                    )
                )
            )

        if ((y) < (numpy.float32(0.0))) or ((numpy.float32(15.0)) < (y)):
            return numpy.array(numpy.int32(0))

        y_int: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        y_int = numpy.array((y).astype(numpy.int32, casting="unsafe"))
        if (m) > ((xmax)[(y_int).astype(numpy.uintp, casting="unsafe")]):
            return numpy.array(numpy.int32(0))

        my: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
            numpy.uint64(0)
        )
        my = numpy.array(((m) * (m)).astype(numpy.uint64, casting="safe"))
        if True:  # scope
            i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
                numpy.int32(0)
            )
            i = numpy.array(numpy.int32(2))
            while (i) < (y_int):
                my = numpy.array((my) * ((m).astype(numpy.uint64, casting="safe")))
                i = numpy.array((i) + (numpy.int32(1)))

        t = numpy.array(
            (numpy.int32(32))
            - ((utils.count_leading_zeros_uint32(numpy.array(m))).view(numpy.int32))
        )
        ez: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        ez = numpy.array(((e) * (y_int)) + (t))
        if ((ez) <= (numpy.int32(-149))) or ((numpy.int32(128)) < (ez)):
            return numpy.array(numpy.int32(0))

        return numpy.array(numpy.uint32(((e) * (y_int)) >= (numpy.int32(-149))))

    n: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    n = numpy.array(((w).view(numpy.uint32)) & (numpy.uint32(8388607)))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    f = numpy.array(
        (
            ((((w).view(numpy.uint32)) << (numpy.uint32(1))) >> (numpy.uint32(24)))
            - (numpy.uint32(150))
        ).view(numpy.int32)
    )
    if (f) >= (numpy.int32(-149)):
        n = numpy.array((n) | (numpy.uint32(8388608)))
    else:
        f = numpy.array((f) + (numpy.int32(1)))

    t_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    t_0 = numpy.array(
        (utils.count_trailing_zeros_uint32(numpy.array(n))).view(numpy.int32)
    )
    n = numpy.array((n) >> ((t_0).view(numpy.uint32)))
    f = numpy.array((f) + (t_0))
    m_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    m_0 = numpy.array(((v).view(numpy.uint32)) & (numpy.uint32(8388607)))
    e_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    e_0 = numpy.array(
        (
            ((((v).view(numpy.uint32)) << (numpy.uint32(1))) >> (numpy.uint32(24)))
            - (numpy.uint32(150))
        ).view(numpy.int32)
    )
    if (e_0) >= (numpy.int32(-149)):
        m_0 = numpy.array((m_0) | (numpy.uint32(8388608)))
    else:
        e_0 = numpy.array((e_0) + (numpy.int32(1)))

    t_0 = numpy.array(
        (utils.count_trailing_zeros_uint32(numpy.array(m_0))).view(numpy.int32)
    )
    m_0 = numpy.array((m_0) >> ((t_0).view(numpy.uint32)))
    e_0 = numpy.array((e_0) + (t_0))
    if (y) < (numpy.float32(0.0)):
        ez_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        if (m_0) != (numpy.uint32(1)):
            return numpy.array(numpy.int32(0))

        if (f) >= (numpy.int32(0)):
            ez_0 = numpy.array(
                (
                    (
                        (
                            (-((e_0) << (f)))
                            if ((e_0) >= (numpy.int32(0)))
                            else ((-(e_0)) << (f))
                        ).view(numpy.uint32)
                    )
                    * (n)
                ).view(numpy.int32)
            )
        else:
            t_0 = numpy.array(
                (
                    utils.count_trailing_zeros_uint32(
                        numpy.array((e_0).view(numpy.uint32))
                    )
                ).view(numpy.int32)
            )
            if (-(f)) > (t_0):
                return numpy.array(numpy.int32(0))

            ez_0 = numpy.array(
                ((((-(e_0)) >> (-(f))).view(numpy.uint32)) * (n)).view(numpy.int32)
            )

        return numpy.array(
            numpy.uint32((numpy.int32(-149)) <= (ez_0) < (numpy.int32(128)))
        )

    while ((f := f + 1) - 1) != (numpy.int32(0)):
        if ((e_0) & (numpy.int32(1))) != (numpy.int32(0)):
            return numpy.array(numpy.int32(0))

        e_0 = numpy.array((e_0) // (numpy.int32(2)))
        dm: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0.0)
        )
        dm = numpy.array((m_0).astype(numpy.float32, casting="unsafe"))
        s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0.0)
        )
        s = numpy.array(
            utils.round_ties_away_from_zero_float32(numpy.array(numpy.sqrt(dm)))
        )
        if ((s) * (s)) != (dm):
            return numpy.array(numpy.int32(0))

        m_0 = numpy.array((s).astype(numpy.uint32, casting="unsafe"))

    if (m_0) > (numpy.uint32(1)):
        if (numpy.uint32(15)) < (n):
            return numpy.array(numpy.int32(0))

        if (m_0) > ((xmax)[(n).astype(numpy.uintp, casting="safe")]):
            return numpy.array(numpy.int32(0))

    my_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    my_0 = numpy.array(m_0)
    n0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    n0 = numpy.array(n)
    while ((n0 := n0 - 1) + 1) > (numpy.uint32(1)):
        my_0 = numpy.array((my_0) * (m_0))

    t_0 = numpy.array(
        (numpy.int32(32))
        - ((utils.count_leading_zeros_uint32(numpy.array(my_0))).view(numpy.int32))
    )
    return numpy.array(
        numpy.uint32(
            ((numpy.int32(-149)) <= ((e_0) * ((n).view(numpy.int32))))
            and ((((e_0) * ((n).view(numpy.int32))) + (t_0)) <= (numpy.int32(128)))
        )
    )


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_powf(
    x0: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
    y0: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    return cr_powf_vectorised(x0, y0)


def cr_powf_scalar(
    x0: utils.Scalar[numpy.float32], y0: utils.Scalar[numpy.float32]
) -> utils.Scalar[numpy.float32]:
    x0 = numpy.array(x0, copy=True)
    y0 = numpy.array(y0, copy=True)
    flag: None = None
    flag = get_flag()  # type: ignore[func-returns-value]
    ix: numpy.ndarray[tuple[typing.Literal[33]], numpy.dtype[numpy.float64]]
    ix = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.9696969696960878),
            numpy.float64(0.9411764705873793),
            numpy.float64(0.9142857142869616),
            numpy.float64(0.8888888888905058),
            numpy.float64(0.8648648648668313),
            numpy.float64(0.8421052631601924),
            numpy.float64(0.8205128205154324),
            numpy.float64(0.8000000000029104),
            numpy.float64(0.7804878048773389),
            numpy.float64(0.7619047619082266),
            numpy.float64(0.7441860465114587),
            numpy.float64(0.7272727272720658),
            numpy.float64(0.711111111108039),
            numpy.float64(0.6956521739120944),
            numpy.float64(0.6808510638293228),
            numpy.float64(0.6666666666642413),
            numpy.float64(0.6530612244896474),
            numpy.float64(0.6399999999994179),
            numpy.float64(0.6274509803915862),
            numpy.float64(0.6153846153829363),
            numpy.float64(0.6037735849022283),
            numpy.float64(0.5925925925912452),
            numpy.float64(0.5818181818176527),
            numpy.float64(0.571428571427532),
            numpy.float64(0.5614035087710363),
            numpy.float64(0.551724137927522),
            numpy.float64(0.5423728813548223),
            numpy.float64(0.5333333333328483),
            numpy.float64(0.5245901639354997),
            numpy.float64(0.5161290322575951),
            numpy.float64(0.5079365079363924),
            numpy.float64(0.5),
        ]
    )
    lix: numpy.ndarray[
        tuple[typing.Literal[33], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
    lix = numpy.array(
        [
            numpy.array([numpy.float64(0.0), numpy.float64(0.0)]),
            numpy.array(
                [numpy.float64(-0.04443359375), numpy.float64(3.9474390234438854e-5)]
            ),
            numpy.array(
                [numpy.float64(-0.08740234375), numpy.float64(-6.049750165153175e-5)]
            ),
            numpy.array(
                [numpy.float64(-0.12890625), numpy.float64(-0.0003767669429982701)]
            ),
            numpy.array(
                [numpy.float64(-0.169921875), numpy.float64(-3.1264396881159154e-6)]
            ),
            numpy.array(
                [numpy.float64(-0.208984375), numpy.float64(-0.0004689906256694731)]
            ),
            numpy.array(
                [numpy.float64(-0.248046875), numpy.float64(0.0001193615603508767)]
            ),
            numpy.array(
                [numpy.float64(-0.28515625), numpy.float64(-0.0002459688576559096)]
            ),
            numpy.array(
                [numpy.float64(-0.322265625), numpy.float64(0.0003375301178861461)]
            ),
            numpy.array(
                [numpy.float64(-0.357421875), numpy.float64(-0.00013012961939581666)]
            ),
            numpy.array(
                [numpy.float64(-0.392578125), numpy.float64(0.0002607022278003286)]
            ),
            numpy.array(
                [numpy.float64(-0.42578125), numpy.float64(-0.00048350470242596976)]
            ),
            numpy.array(
                [numpy.float64(-0.458984375), numpy.float64(-0.0004472436386093797)]
            ),
            numpy.array(
                [numpy.float64(-0.4921875), numpy.float64(0.00033440366409270264)]
            ),
            numpy.array(
                [numpy.float64(0.4765625), numpy.float64(-0.00012445605898105753)]
            ),
            numpy.array([numpy.float64(0.4453125), numpy.float64(9.86483213785352e-5)]),
            numpy.array(
                [numpy.float64(0.4140625), numpy.float64(0.0009749992735953246)]
            ),
            numpy.array(
                [numpy.float64(0.384765625), numpy.float64(0.0005245308844637542)]
            ),
            numpy.array(
                [numpy.float64(0.35546875), numpy.float64(0.0006750602239631808)]
            ),
            numpy.array(
                [numpy.float64(0.328125), numpy.float64(-0.0005503419728077132)]
            ),
            numpy.array(
                [numpy.float64(0.298828125), numpy.float64(0.0007321568549714691)]
            ),
            numpy.array(
                [numpy.float64(0.271484375), numpy.float64(0.0005951704286000489)]
            ),
            numpy.array(
                [numpy.float64(0.2451171875), numpy.float64(-4.689666748853101e-6)]
            ),
            numpy.array(
                [numpy.float64(0.21875), numpy.float64(-0.00010971352597172757)]
            ),
            numpy.array(
                [numpy.float64(0.1923828125), numpy.float64(0.00026226543977164556)]
            ),
            numpy.array(
                [numpy.float64(0.1669921875), numpy.float64(0.00011779833296210864)]
            ),
            numpy.array(
                [numpy.float64(0.1416015625), numpy.float64(0.0004174423632430148)]
            ),
            numpy.array(
                [numpy.float64(0.1171875), numpy.float64(0.00016945063520646333)]
            ),
            numpy.array(
                [numpy.float64(0.09326171875), numpy.float64(-0.00015231435983065282)]
            ),
            numpy.array(
                [numpy.float64(0.0693359375), numpy.float64(-7.32750599339986e-5)]
            ),
            numpy.array(
                [numpy.float64(0.0458984375), numpy.float64(-9.47478881873323e-5)]
            ),
            numpy.array(
                [numpy.float64(0.022705078125), numpy.float64(1.4998374755498776e-5)]
            ),
            numpy.array([numpy.float64(0.0), numpy.float64(0.0)]),
        ]
    )
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    x = numpy.array((x0).astype(numpy.float64, casting="safe"))
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    y = numpy.array((y0).astype(numpy.float64, casting="safe"))
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    tx = numpy.array(x)
    ty: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ty = numpy.array(y)
    xsgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    xsgn = numpy.array(numpy.int32(0))
    if (((tx).view(numpy.uint64)) << (numpy.uint64(1))) == (
        numpy.uint64(9214364837600034816)
    ):
        if (((tx).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
            if (((ty).view(numpy.uint64)) << (numpy.uint64(1))) > (
                numpy.uint64(18437736874454810624)
            ):
                return numpy.array((y0) + (y0))

            if (isint(numpy.array(y0))) != (numpy.int32(0)):
                return numpy.array(
                    (x0) if ((isodd(numpy.array(y0))) != (numpy.int32(0))) else (-(x0))
                )

            return numpy.array(
                (((x) - (x)) / ((x) - (x))).astype(numpy.float32, casting="unsafe")
            )

        return numpy.array(
            ((x0) + (y0))
            if ((is_signalingf(numpy.array(y0))) != (numpy.int32(0)))
            else (x0)
        )

    if (((ty).view(numpy.uint64)) << (numpy.uint64(1))) == (numpy.uint64(0)):
        return numpy.array(
            ((x0) + (y0))
            if ((is_signalingf(numpy.array(x0))) != (numpy.int32(0)))
            else (numpy.float32(1.0))
        )

    if ((ty).view(numpy.uint64)) == (numpy.uint64(4607182418800017408)):
        return numpy.array(
            ((x0) + (y0))
            if ((is_signalingf(numpy.array(x0))) != (numpy.int32(0)))
            else (x0)
        )

    if (((ty).view(numpy.uint64)) << (numpy.uint64(1))) >= (
        numpy.uint64(18437736874454810624)
    ):
        if (((tx).view(numpy.uint64)) << (numpy.uint64(1))) > (
            numpy.uint64(18437736874454810624)
        ):
            return numpy.array((x0) + (y0))

        if (((ty).view(numpy.uint64)) << (numpy.uint64(1))) == (
            numpy.uint64(18437736874454810624)
        ):
            if (
                (
                    numpy.uint64(
                        (((tx).view(numpy.uint64)) << (numpy.uint64(1)))
                        < (numpy.uint64(9214364837600034816))
                    )
                )
                ^ (((ty).view(numpy.uint64)) >> (numpy.uint64(63)))
            ) != (numpy.uint64(0)):
                return numpy.array(numpy.float32(0.0))
            else:
                return numpy.array(numpy.float32(numpy.inf))

        return numpy.array((x0) + (y0))

    if ((tx).view(numpy.uint64)) >= (numpy.uint64(9218868437227405312)):
        if (((tx).view(numpy.uint64)) << (numpy.uint64(1))) == (
            numpy.uint64(18437736874454810624)
        ):
            if (isodd(numpy.array(y0))) == (numpy.int32(0)):
                x0 = numpy.array(numpy.abs(x0))

            if (((ty).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
                return numpy.array((numpy.float32(1.0)) / (x0))
            else:
                return numpy.array(x0)

        if (((tx).view(numpy.uint64)) << (numpy.uint64(1))) > (
            numpy.uint64(18437736874454810624)
        ):
            return numpy.array((x0) + (x0))

        if ((tx).view(numpy.uint64)) > (numpy.uint64(9218868437227405312)):
            xsgn = numpy.array(numpy.int32(1))
            if ((isint(numpy.array(y0))) == (numpy.int32(0))) and (
                (x) != (numpy.float64(0.0))
            ):
                return numpy.array(
                    (((x) - (x)) / ((x) - (x))).astype(numpy.float32, casting="unsafe")
                )

    if (((tx).view(numpy.uint64)) << (numpy.uint64(1))) == (numpy.uint64(0)):
        if (((ty).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
            if (isodd(numpy.array(y0))) != (numpy.int32(0)):
                return numpy.array(
                    (numpy.float32(1.0)) / (numpy.copysign(numpy.float32(0.0), x0))
                )
            else:
                return numpy.array((numpy.float32(1.0)) / (numpy.float32(0.0)))

        else:
            if (isodd(numpy.array(y0))) != (numpy.int32(0)):
                return numpy.array(
                    (numpy.copysign(numpy.float32(1.0), x0)) * (numpy.float32(0.0))
                )
            else:
                return numpy.array(numpy.float32(0.0))

    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    m = numpy.array(((tx).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    e = numpy.array(
        (
            ((((tx).view(numpy.uint64)) >> (numpy.uint64(52))) & (numpy.uint64(2047)))
            - (numpy.uint64(1023))
        ).astype(numpy.int32, casting="unsafe")
    )
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    j = numpy.array(
        (((m) + (numpy.uint64(70368744177664))) >> (numpy.uint64(47))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    k = numpy.array(numpy.uint32((j) > (numpy.int32(13))))
    e = numpy.array((e) + (k))
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    xd = numpy.array(((m) | (numpy.uint64(4607182418800017408))).view(numpy.float64))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z = numpy.array(
        utils.mul_add_float64(
            numpy.array(xd),
            numpy.array((ix)[(j).astype(numpy.uintp, casting="unsafe")]),
            numpy.array(numpy.float64(-1.0)),
        )
    )
    c: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(1.4426950408889634),
            numpy.float64(-0.7213475204444817),
            numpy.float64(0.4808983469635712),
            numpy.float64(-0.36067376022317404),
            numpy.float64(0.28853899623008594),
            numpy.float64(-0.24044915938489397),
            numpy.float64(0.20617758474822143),
            numpy.float64(-0.1804151705675918),
        ]
    )
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z4 = numpy.array((z2) * (z2))
    c6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    c6 = numpy.array(((c)[numpy.uintp(6)]) + ((z) * ((c)[numpy.uintp(7)])))
    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    c4 = numpy.array(((c)[numpy.uintp(4)]) + ((z) * ((c)[numpy.uintp(5)])))
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    c2 = numpy.array(((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)])))
    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    c0 = numpy.array(((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
    c0 = numpy.array((c0) + ((z2) * (c2)))
    c4 = numpy.array((c4) + ((z2) * (c6)))
    c0 = numpy.array((c0) + ((z4) * (c4)))
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l = numpy.array(
        ((z) * (c0))
        - (((lix)[(j).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
    )
    y = numpy.array((y) * (numpy.float64(16.0)))
    zt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    zt = numpy.array(
        (
            ((e).astype(numpy.float64, casting="safe"))
            - (((lix)[(j).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
        )
        * (y)
    )
    z = numpy.array(((l) * (y)) + (zt))
    if (z) > (numpy.float64(2048.0)):
        if (isodd(numpy.array(y0))) != (numpy.int32(0)):
            return numpy.array(
                (numpy.copysign(numpy.float32(1.7014118e38), x0))
                * (numpy.float32(1.7014118e38))
            )
        else:
            return numpy.array(numpy.float32(numpy.inf))

    if (z) < (numpy.float64(-2400.0)):
        if (isodd(numpy.array(y0))) != (numpy.int32(0)):
            return numpy.array(
                (numpy.copysign(numpy.float32(1.1754944e-38), x0))
                * (numpy.float32(1.1754944e-38))
            )
        else:
            return numpy.array(numpy.float32(0.0))

    if (numpy.abs(z)) < (numpy.float64(1.4901161193847656e-8)):
        return numpy.array(
            ((numpy.float64(1.0)) + (z)).astype(numpy.float32, casting="unsafe")
        )

    ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ia = numpy.array(numpy.floor(z))
    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    h = numpy.array(
        utils.mul_add_float64(numpy.array(l), numpy.array(y), numpy.array((zt) - (ia)))
    )
    ce: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
    ce = numpy.array(
        [
            numpy.float64(0.043321698784995886),
            numpy.float64(0.0009383847928200837),
            numpy.float64(1.3550807712983854e-5),
            numpy.float64(1.4676119301623784e-7),
            numpy.float64(1.271309415715539e-9),
            numpy.float64(9.382438953978075e-12),
        ]
    )
    tb: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
    tb = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(1.0442737824274138),
            numpy.float64(1.0905077326652577),
            numpy.float64(1.1387886347566916),
            numpy.float64(1.189207115002721),
            numpy.float64(1.241857812073484),
            numpy.float64(1.2968395546510096),
            numpy.float64(1.3542555469368927),
            numpy.float64(1.4142135623730951),
            numpy.float64(1.4768261459394993),
            numpy.float64(1.5422108254079407),
            numpy.float64(1.6104903319492543),
            numpy.float64(1.681792830507429),
            numpy.float64(1.7562521603732995),
            numpy.float64(1.8340080864093424),
            numpy.float64(1.9152065613971474),
        ]
    )
    il: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    il = numpy.array((ia).astype(numpy.int64, casting="unsafe"))
    jl: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    jl = numpy.array((il) & (numpy.int64(15)))
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    el = numpy.array((il) - (jl))
    el = numpy.array((el) >> (numpy.int64(4)))
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    s = numpy.array((tb)[(jl).astype(numpy.uintp, casting="unsafe")])
    su: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    su = numpy.array(
        ((((el) + (numpy.int64(1023))) << (numpy.int64(52))).view(numpy.uint64)).view(
            numpy.float64
        )
    )
    s = numpy.array((s) * (su))
    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    h2 = numpy.array((h) * (h))
    c0 = numpy.array(((ce)[numpy.uintp(0)]) + ((h) * ((ce)[numpy.uintp(1)])))
    c2 = numpy.array(((ce)[numpy.uintp(2)]) + ((h) * ((ce)[numpy.uintp(3)])))
    c4 = numpy.array(((ce)[numpy.uintp(4)]) + ((h) * ((ce)[numpy.uintp(5)])))
    c0 = numpy.array((c0) + ((h2) * ((c2) + ((h2) * (c4)))))
    w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    w = numpy.array((s) * (h))
    rr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    rr = numpy.array((s) + ((w) * (c0)))
    off: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    off = numpy.array(numpy.uint64(468))
    if ((((rr).view(numpy.uint64)) + (off)) & (numpy.uint64(268435455))) <= (
        (numpy.uint64(2)) * (off)
    ):
        return numpy.array(
            as_powf_accurate2(
                numpy.array(x0),
                numpy.array(y0),
                numpy.array(is_exact(numpy.array(x0), numpy.array(y0))),
                flag,
            )
        )

    if ((xsgn) != (numpy.int32(0))) and ((isodd(numpy.array(y0))) != (numpy.int32(0))):
        rr = numpy.array(-(rr))

    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    res = numpy.array((rr).astype(numpy.float32, casting="unsafe"))
    return numpy.array(res)


cr_powf_vectorised = numpy.vectorize(
    cr_powf_scalar, otypes=[numpy.dtype(numpy.float32)], signature="(),()->()"
)
