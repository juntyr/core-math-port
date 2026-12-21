# Correctly-rounded logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log/logf.c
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
        return numpy.array(numpy.float32(-numpy.inf))

    if (ux) == (numpy.uint32(2139095040)):
        return numpy.array(x)

    if (ax) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    return numpy.array(numpy.uint32(2143289344).view(numpy.float32))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded logarithm function for binary32 value."""
    return log_vectorised(x)


def log_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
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
            numpy.float64(-3.5e-14),
            numpy.float64(0.01550418560460768),
            numpy.float64(0.030771659598041262),
            numpy.float64(0.04580953591484388),
            numpy.float64(0.060624622049230484),
            numpy.float64(0.07522342068457975),
            numpy.float64(0.08961215921352109),
            numpy.float64(0.10379679371071239),
            numpy.float64(0.11778303658767103),
            numpy.float64(0.13157635674094637),
            numpy.float64(0.14518200932059394),
            numpy.float64(0.15860502997287676),
            numpy.float64(0.17185025611171698),
            numpy.float64(0.18492233942529956),
            numpy.float64(0.19782574391196148),
            numpy.float64(0.2105647692528338),
            numpy.float64(0.2231435503828522),
            numpy.float64(0.23556607093438212),
            numpy.float64(0.2478361629732237),
            numpy.float64(0.25995752545552514),
            numpy.float64(0.27193371641492936),
            numpy.float64(0.28376817336344023),
            numpy.float64(0.29546421411616175),
            numpy.float64(0.3070250364881339),
            numpy.float64(0.3184537320498222),
            numpy.float64(0.32975328648884833),
            numpy.float64(0.34092658633027395),
            numpy.float64(0.3519764218474708),
            numpy.float64(0.36290549380574877),
            numpy.float64(0.37371641072487166),
            numpy.float64(0.3844116977461438),
            numpy.float64(0.39499380687295393),
            numpy.float64(0.40546510903945193),
            numpy.float64(0.41582789482353383),
            numpy.float64(0.426084395834734),
            numpy.float64(0.4362367677062056),
            numpy.float64(0.4462871016970619),
            numpy.float64(0.456237434616602),
            numpy.float64(0.46608973015739485),
            numpy.float64(0.47584590454978676),
            numpy.float64(0.4855078148503432),
            numpy.float64(0.4950772652844173),
            numpy.float64(0.5045560112762293),
            numpy.float64(0.5139457516260683),
            numpy.float64(0.5232481426003596),
            numpy.float64(0.53246479729783),
            numpy.float64(0.5415972820834634),
            numpy.float64(0.5506471163519167),
            numpy.float64(0.5596157888667103),
            numpy.float64(0.5685047357891911),
            numpy.float64(0.5773153642198814),
            numpy.float64(0.5860490437811823),
            numpy.float64(0.5947071080959038),
            numpy.float64(0.6032908497500271),
            numpy.float64(0.6118015426775647),
            numpy.float64(0.6202404104794182),
            numpy.float64(0.6286086596551698),
            numpy.float64(0.6369074618877882),
            numpy.float64(0.6451379604422272),
            numpy.float64(0.6533012734679021),
            numpy.float64(0.6613984831766526),
            numpy.float64(0.6694306537388675),
            numpy.float64(0.6773988245230937),
            numpy.float64(0.6853040031279882),
            numpy.float64(0.6931471805599103),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(1.0000000014444432),
            numpy.float64(-0.5000150201101822),
            numpy.float64(0.3332912677830366),
        ]
    )
    c: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(-0.5),
            numpy.float64(0.3333333333337377),
            numpy.float64(-0.25000000000064687),
            numpy.float64(0.1999999917184808),
            numpy.float64(-0.16666665689564816),
            numpy.float64(0.14291141156288886),
            numpy.float64(-0.12505426680916787),
        ]
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    if ((ux) < (numpy.uint32(8388608))) or ((ux) >= (numpy.uint32(2139095040))):
        if ((ux) == (numpy.uint32(0))) or ((ux) >= (numpy.uint32(2139095040))):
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

    if (ux) == (numpy.uint32(1065353216)):
        return numpy.array(numpy.float32(0.0))

    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    m = numpy.array((ux) & (numpy.uint32(8388607)))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    j = numpy.array(((m) + (numpy.uint32(65536))) >> (numpy.uint32(17)))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (((ux).view(numpy.int32)) >> (numpy.int32(23))) - (numpy.int32(127))
    )
    tz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tz = numpy.array(
        (
            (((m).astype(numpy.uint64, casting="safe")) | (numpy.uint64(8581545984)))
            << (numpy.uint64(29))
        ).view(numpy.float64)
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        ((tz) * ((tr)[(j).astype(numpy.uintp, casting="safe")])) - (numpy.float64(1.0))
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
                (
                    ((e).astype(numpy.float64, casting="safe"))
                    * (numpy.float64(0.6931471805599453))
                )
                + ((tl)[(j).astype(numpy.uintp, casting="safe")])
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
        ((r) + (numpy.float64(2.2572521629626863e-10))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(
            (z2)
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
        if (numpy.abs((x) - (numpy.float32(1.0)))) < (numpy.float32(0.0009765625)):
            return numpy.array(((z) + (f)).astype(numpy.float32, casting="unsafe"))

        f = numpy.array(
            (f)
            - (
                (numpy.float64(1.8641886737243033e-15))
                * ((e).astype(numpy.float64, casting="safe"))
            )
        )
        f = numpy.array((f) + (z))
        f = numpy.array(
            (f)
            + (((tl)[(j).astype(numpy.uintp, casting="safe")]) - ((tl)[numpy.uintp(0)]))
        )
        el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        el = numpy.array(
            ((e).astype(numpy.float64, casting="safe"))
            * (numpy.float64(0.6931471805599472))
        )
        r = numpy.array((el) + (f))
        ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
        tz = numpy.array(r)
        if (((tz).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
            dr: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            dr = numpy.array(((el) - (r)) + (f))
            r = numpy.array((r) + ((dr) * (numpy.float64(64.0))))
            ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


log_vectorised = numpy.vectorize(
    log_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
