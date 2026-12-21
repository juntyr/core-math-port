# Correctly-rounded binary logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/log2/log2f.c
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
def log2(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded binary logarithm function for binary32 value."""
    return log2_vectorised(x)


def log2_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[typing.Literal[65]], numpy.dtype[numpy.float64]]
    ix = numpy.array(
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
    lix: numpy.ndarray[tuple[typing.Literal[65]], numpy.dtype[numpy.float64]]
    lix = numpy.array(
        [
            numpy.float64(0.0),
            numpy.float64(-0.02236781168484005),
            numpy.float64(-0.0443941207020679),
            numpy.float64(-0.06608919028982063),
            numpy.float64(-0.08746284158624303),
            numpy.float64(-0.10852445598039796),
            numpy.float64(-0.1292830177007496),
            numpy.float64(-0.14974711954667003),
            numpy.float64(-0.16992500278592682),
            numpy.float64(-0.18982455736845097),
            numpy.float64(-0.20945336487316665),
            numpy.float64(-0.2288186902019652),
            numpy.float64(-0.24792751226792284),
            numpy.float64(-0.2667865420385158),
            numpy.float64(-0.28540221970200735),
            numpy.float64(-0.30378074838704267),
            numpy.float64(-0.3219280935437479),
            numpy.float64(-0.3398500023387814),
            numpy.float64(-0.35755200327446923),
            numpy.float64(-0.3750394328165031),
            numpy.float64(-0.39231742412237475),
            numpy.float64(-0.40939093647360536),
            numpy.float64(-0.4262647564655919),
            numpy.float64(-0.4429434975702343),
            numpy.float64(-0.4594316199809117),
            numpy.float64(-0.47573343113434957),
            numpy.float64(-0.49185309540593974),
            numpy.float64(-0.5077946383092384),
            numpy.float64(-0.5235619562249647),
            numpy.float64(-0.5391588124516459),
            numpy.float64(-0.5545888499981193),
            numpy.float64(-0.5698556063575141),
            numpy.float64(-0.5849625020647706),
            numpy.float64(-0.5999128417252602),
            numpy.float64(-0.6147098448709913),
            numpy.float64(-0.6293566214232241),
            numpy.float64(-0.6438561884311103),
            numpy.float64(-0.6582114843893249),
            numpy.float64(-0.6724253423073993),
            numpy.float64(-0.6865005267213509),
            numpy.float64(-0.7004397167974777),
            numpy.float64(-0.7142455154827492),
            numpy.float64(-0.7279204553189823),
            numpy.float64(-0.74146698715693),
            numpy.float64(-0.7548875004839505),
            numpy.float64(-0.7681843225095769),
            numpy.float64(-0.7813597130208042),
            numpy.float64(-0.7944158640407686),
            numpy.float64(-0.8073549234012186),
            numpy.float64(-0.820178963045007),
            numpy.float64(-0.832890012989079),
            numpy.float64(-0.8454900491808812),
            numpy.float64(-0.8579809956314275),
            numpy.float64(-0.8703647171481033),
            numpy.float64(-0.8826430516291907),
            numpy.float64(-0.8948177643576423),
            numpy.float64(-0.9068905959444221),
            numpy.float64(-0.9188632367707391),
            numpy.float64(-0.9307373362192718),
            numpy.float64(-0.9425145074386375),
            numpy.float64(-0.9541963117304897),
            numpy.float64(-0.9657842843681714),
            numpy.float64(-0.9772799248435309),
            numpy.float64(-0.9886846868141538),
            numpy.float64(-1.0),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(1.4426950429725995),
            numpy.float64(-0.7213691893530103),
            numpy.float64(0.4808376657770807),
        ]
    )
    c: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(1.4426950408889683),
            numpy.float64(-0.7213475204443797),
            numpy.float64(0.48089834631236367),
            numpy.float64(-0.36067376567480197),
            numpy.float64(0.2885606699465501),
            numpy.float64(-0.24038686869298112),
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
    if (ux) >= (numpy.uint32(2139095040)):
        return numpy.array(as_special(x))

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
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    m = numpy.array((ux) & (numpy.uint32(8388607)))
    if (m) == (numpy.uint32(0)):
        return numpy.array((e).astype(numpy.float32, casting="unsafe"))

    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    j = numpy.array(
        (((m) + (numpy.uint32(65536))) >> (numpy.uint32(17))).view(numpy.int32)
    )
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    xd = numpy.array(
        (
            (((m).astype(numpy.uint64, casting="safe")) << (numpy.uint64(29)))
            | (numpy.uint64(4607182418800017408))
        ).view(numpy.float64)
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        ((xd) * ((ix)[(j).astype(numpy.uintp, casting="unsafe")]))
        - (numpy.float64(1.0))
    )
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    el = numpy.array(
        ((e).astype(numpy.float64, casting="safe"))
        - ((lix)[(j).astype(numpy.uintp, casting="unsafe")])
    )
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f = numpy.array(
        ((el) + ((z) * ((b)[numpy.uintp(0)])))
        + ((z2) * (((b)[numpy.uintp(1)]) + ((z) * ((b)[numpy.uintp(2)]))))
    )
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array((f).astype(numpy.float32, casting="unsafe"))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array(
        ((f) + (numpy.float64(3.256559466535691e-10))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (lb) == (ub):
        return numpy.array(lb)

    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c0 = numpy.array(((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2 = numpy.array(((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)])))
    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c4 = numpy.array(((c)[numpy.uintp(4)]) + ((z) * ((c)[numpy.uintp(5)])))
    c0 = numpy.array((c0) + ((z2) * ((c2) + ((z2) * (c4)))))
    return numpy.array(((el) + ((z) * (c0))).astype(numpy.float32, casting="unsafe"))


log2_vectorised = numpy.vectorize(
    log2_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
