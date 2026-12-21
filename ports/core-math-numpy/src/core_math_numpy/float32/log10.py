# Correctly-rounded radix-10 logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log10/log10f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def as_special(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array((ux) << (numpy.uint32(1)))
    if (ax) == (numpy.uint32(0)):
        t = numpy.array(numpy.float32(-numpy.inf))
        return numpy.array(t)

    if (ux) == (numpy.uint32(2139095040)):
        return numpy.array(x)

    if (ax) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    t = numpy.array(numpy.uint32(4290772992).view(numpy.float32))
    return numpy.array(t)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log10(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded radix-10 logarithm function for binary32 value."""
    return log10_vectorised(x)


def log10_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    tr: numpy.ndarray[tuple[typing.Literal[65]], numpy.dtype[numpy.float64]]
    tr = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.9846153855323792),
            numpy.float64(0.969696968793869),
            numpy.float64(0.9552238807082176),
            numpy.float64(0.9411764703691006),
            numpy.float64(0.9275362323969603),
            numpy.float64(0.9142857138067484),
            numpy.float64(0.9014084506779909),
            numpy.float64(0.8888888880610466),
            numpy.float64(0.876712329685688),
            numpy.float64(0.8648648653179407),
            numpy.float64(0.8533333335071802),
            numpy.float64(0.8421052638441324),
            numpy.float64(0.8311688303947449),
            numpy.float64(0.8205128200352192),
            numpy.float64(0.8101265821605921),
            numpy.float64(0.8000000007450581),
            numpy.float64(0.7901234570890665),
            numpy.float64(0.7804878056049347),
            numpy.float64(0.7710843365639448),
            numpy.float64(0.7619047611951828),
            numpy.float64(0.7529411762952805),
            numpy.float64(0.744186045601964),
            numpy.float64(0.7356321830302477),
            numpy.float64(0.7272727265954018),
            numpy.float64(0.7191011235117912),
            numpy.float64(0.7111111115664244),
            numpy.float64(0.7032967042177916),
            numpy.float64(0.6956521738320589),
            numpy.float64(0.6881720423698425),
            numpy.float64(0.6808510646224022),
            numpy.float64(0.673684211447835),
            numpy.float64(0.666666666045785),
            numpy.float64(0.6597938146442175),
            numpy.float64(0.6530612241476774),
            numpy.float64(0.6464646458625793),
            numpy.float64(0.6400000005960464),
            numpy.float64(0.6336633656173944),
            numpy.float64(0.627450980246067),
            numpy.float64(0.6213592234998941),
            numpy.float64(0.615384615957737),
            numpy.float64(0.6095238104462624),
            numpy.float64(0.6037735845893621),
            numpy.float64(0.5981308408081532),
            numpy.float64(0.5925925932824612),
            numpy.float64(0.5871559642255306),
            numpy.float64(0.5818181820213795),
            numpy.float64(0.5765765774995089),
            numpy.float64(0.5714285708963871),
            numpy.float64(0.5663716811686754),
            numpy.float64(0.5614035092294216),
            numpy.float64(0.5565217398107052),
            numpy.float64(0.551724137738347),
            numpy.float64(0.5470085479319096),
            numpy.float64(0.5423728805035353),
            numpy.float64(0.5378151256591082),
            numpy.float64(0.533333333209157),
            numpy.float64(0.5289256200194359),
            numpy.float64(0.5245901644229889),
            numpy.float64(0.5203252024948597),
            numpy.float64(0.5161290317773819),
            numpy.float64(0.5120000001043081),
            numpy.float64(0.5079365074634552),
            numpy.float64(0.5039370078593493),
            numpy.float64(0.5),
        ]
    )
    tl: numpy.ndarray[tuple[typing.Literal[65]], numpy.dtype[numpy.float64]]
    tl = numpy.array(
        [
            numpy.float64(-1.5987211554602254e-14),
            numpy.float64(0.006733382254484161),
            numpy.float64(0.01336396196243377),
            numpy.float64(0.019894828666364744),
            numpy.float64(0.026328938823450224),
            numpy.float64(0.032669116513199134),
            numpy.float64(0.03891806625786707),
            numpy.float64(0.04507837474781176),
            numpy.float64(0.051152522851833554),
            numpy.float64(0.05714288568152596),
            numpy.float64(0.06305174551955964),
            numpy.float64(0.06888128931931946),
            numpy.float64(0.07463361794297847),
            numpy.float64(0.08031075159304697),
            numpy.float64(0.0859146289593699),
            numpy.float64(0.09144711736973643),
            numpy.float64(0.09691001260357217),
            numpy.float64(0.10230504473043137),
            numpy.float64(0.10763387799534528),
            numpy.float64(0.1128981188345579),
            numpy.float64(0.11809931248244676),
            numpy.float64(0.12323895183150664),
            numpy.float64(0.12831847779052916),
            numpy.float64(0.13333927915294033),
            numpy.float64(0.1383026985707337),
            numpy.float64(0.14321003271156815),
            numpy.float64(0.1480625351773498),
            numpy.float64(0.15286141776840695),
            numpy.float64(0.15760785341221065),
            numpy.float64(0.16230297497450022),
            numpy.float64(0.1669478791102102),
            numpy.float64(0.17154363071088186),
            numpy.float64(0.17609125946013351),
            numpy.float64(0.18059176014330572),
            numpy.float64(0.1850461019361051),
            numpy.float64(0.18945522101811502),
            numpy.float64(0.1938200256116286),
            numpy.float64(0.1981414002916851),
            numpy.float64(0.20242019787913146),
            numpy.float64(0.20665725058223308),
            numpy.float64(0.21085336491040893),
            numpy.float64(0.215009324428774),
            numpy.float64(0.21912589150838047),
            numpy.float64(0.2232038039288199),
            numpy.float64(0.22724378099746123),
            numpy.float64(0.2312465232741803),
            numpy.float64(0.2352127110226463),
            numpy.float64(0.23914300410757447),
            numpy.float64(0.24303804909074672),
            numpy.float64(0.24689846968911106),
            numpy.float64(0.2507248769986597),
            numpy.float64(0.25451786583884395),
            numpy.float64(0.2582780153946909),
            numpy.float64(0.2620058870291598),
            numpy.float64(0.2657020340047624),
            numpy.float64(0.2693669877246184),
            numpy.float64(0.2730012721648387),
            numpy.float64(0.2766053961808713),
            numpy.float64(0.2801798562863768),
            numpy.float64(0.2837251380874764),
            numpy.float64(0.28724171158280015),
            numpy.float64(0.29073003893567584),
            numpy.float64(0.294190571538128),
            numpy.float64(0.29762374698469335),
            numpy.float64(0.3010299956639652),
        ]
    )
    st: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float32]]
    st = numpy.array(
        [
            numpy.float32(10000000000.0),
            numpy.float32(10.0),
            numpy.float32(100.0),
            numpy.float32(0.0),
            numpy.float32(1000.0),
            numpy.float32(0.0),
            numpy.float32(10000.0),
            numpy.float32(100000.0),
            numpy.float32(0.0),
            numpy.float32(1000000.0),
            numpy.float32(0.0),
            numpy.float32(10000000.0),
            numpy.float32(100000000.0),
            numpy.float32(0.0),
            numpy.float32(1000000000.0),
            numpy.float32(1.0),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(0.4342944825305097),
            numpy.float64(-0.2171537639402152),
            numpy.float64(0.14474655973900713),
        ]
    )
    c: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(0.4342944819032518),
            numpy.float64(-0.2171472409516272),
            numpy.float64(0.14476482730105739),
            numpy.float64(-0.10857362030408772),
            numpy.float64(0.08685889777743865),
            numpy.float64(-0.07238812530018697),
            numpy.float64(0.062026410488936715),
        ]
    )
    ln10: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln10 = numpy.array(numpy.float64(0.3010299956639812))
    ln10h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln10h = numpy.array(numpy.float64(0.30102999566398125))
    ln10l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln10l = numpy.array(numpy.float64(-5.8314879359043e-17))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    if (ux) >= (numpy.uint32(2139095040)):
        return numpy.array(as_special(x))

    if (ux) == (
        (
            (st)[
                (((ux) >> (numpy.uint32(24))) & (numpy.uint32(15))).astype(
                    numpy.uintp, casting="safe"
                )
            ]
        ).view(numpy.uint32)
    ):
        je: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        je = numpy.array(
            ((((ux).view(numpy.int32)) >> (numpy.int32(23))) - (numpy.int32(126))).view(
                numpy.uint32
            )
        )
        je = numpy.array(((je) * (numpy.uint32(80807124))) >> (numpy.uint32(28)))
        return numpy.array((je).astype(numpy.float32, casting="unsafe"))

    if (ux) < (numpy.uint32(8388608)):
        if (ux) == (numpy.uint32(0)):
            return numpy.array(as_special(x))

        n: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        n = numpy.array(
            ((utils.count_leading_zeros_uint32(numpy.array(ux))).view(numpy.int32))
            - (numpy.int32(8))
        )
        ux = numpy.array((ux) << ((n).view(numpy.uint32)))
        ux = numpy.array((ux) - (((n) << (numpy.int32(23))).view(numpy.uint32)))

    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (((ux).view(numpy.int32)) >> (numpy.int32(23))) - (numpy.int32(127))
    )
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    m = numpy.array(
        ((ux) & (numpy.uint32(8388607))).astype(numpy.int64, casting="safe")
    )
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j = numpy.array(((m) + (numpy.int64(65536))) >> (numpy.int64(17)))
    tz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tz = numpy.array(
        (
            (((m) << (numpy.int64(29))).view(numpy.uint64))
            | (numpy.uint64(4607182418800017408))
        ).view(numpy.float64)
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        ((tz) * ((tr)[(j).astype(numpy.uintp, casting="unsafe")]))
        - (numpy.float64(1.0))
    )
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array(
        (
            (
                (((e).astype(numpy.float64, casting="safe")) * (ln10))
                + ((tl)[(j).astype(numpy.uintp, casting="unsafe")])
            )
            + ((z) * ((b)[numpy.uintp(0)]))
        )
        + ((z2) * (((b)[numpy.uintp(1)]) + ((z) * ((b)[numpy.uintp(2)]))))
    )
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r) + (numpy.float64(9.802997302799099e-11))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(
            (z)
            * (
                (((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
                + (
                    (z2)
                    * (
                        (((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)])))
                        + (
                            (z2)
                            * (
                                (((c)[numpy.uintp(4)]) + ((z) * ((c)[numpy.uintp(5)])))
                                + ((z2) * ((c)[numpy.uintp(6)]))
                            )
                        )
                    )
                )
            )
        )
        f = numpy.array((f) + ((ln10l) * ((e).astype(numpy.float64, casting="safe"))))
        f = numpy.array(
            (f)
            + (
                ((tl)[(j).astype(numpy.uintp, casting="unsafe")])
                - ((tl)[numpy.uintp(0)])
            )
        )
        el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        el = numpy.array(((e).astype(numpy.float64, casting="safe")) * (ln10h))
        r = numpy.array((el) + (f))
        ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
        tz = numpy.array(r)
        if (((tz).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
            dr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dr = numpy.array(((el) - (r)) + (f))
            r = numpy.array((r) + ((dr) * (numpy.float64(32.0))))
            ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


log10_vectorised = numpy.vectorize(
    log10_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
