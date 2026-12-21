# Correctly-rounded inverse hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atanh/atanhf.c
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
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) == (numpy.uint32(2130706432)):
        return numpy.array((x) / (numpy.float32(0.0)))

    if (ax) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    return numpy.array(numpy.uint32(2143289344).view(numpy.float32))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def atanh(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded inverse hyperbolic tangent function for binary32 value."""
    return atanh_vectorised(x)


def atanh_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    tr: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tr = numpy.array(
        [
            numpy.float64(0.9922480620443821),
            numpy.float64(0.9770992361009121),
            numpy.float64(0.9624060150235891),
            numpy.float64(0.9481481481343508),
            numpy.float64(0.9343065693974495),
            numpy.float64(0.9208633098751307),
            numpy.float64(0.9078014176338911),
            numpy.float64(0.8951048944145441),
            numpy.float64(0.8827586211264133),
            numpy.float64(0.8707483001053333),
            numpy.float64(0.8590604029595852),
            numpy.float64(0.8476821184158325),
            numpy.float64(0.8366013076156378),
            numpy.float64(0.8258064519613981),
            numpy.float64(0.815286623314023),
            numpy.float64(0.8050314467400312),
            numpy.float64(0.7950310558080673),
            numpy.float64(0.78527607396245),
            numpy.float64(0.7757575754076242),
            numpy.float64(0.7664670664817095),
            numpy.float64(0.757396450266242),
            numpy.float64(0.7485380116850138),
            numpy.float64(0.7398843932896852),
            numpy.float64(0.7314285710453987),
            numpy.float64(0.7231638412922621),
            numpy.float64(0.7150837983936071),
            numpy.float64(0.7071823198348284),
            numpy.float64(0.6994535513222218),
            numpy.float64(0.6918918918818235),
            numpy.float64(0.6844919789582491),
            numpy.float64(0.677248677238822),
            numpy.float64(0.6701570674777031),
            numpy.float64(0.6632124353200197),
            numpy.float64(0.6564102564007044),
            numpy.float64(0.6497461926192045),
            numpy.float64(0.6432160809636116),
            numpy.float64(0.6368159204721451),
            numpy.float64(0.6305418722331524),
            numpy.float64(0.6243902444839478),
            numpy.float64(0.6183574870228767),
            numpy.float64(0.6124401912093163),
            numpy.float64(0.606635071337223),
            numpy.float64(0.6009389664977789),
            numpy.float64(0.5953488368541002),
            numpy.float64(0.5898617506027222),
            numpy.float64(0.5844748858362436),
            numpy.float64(0.5791855212301016),
            numpy.float64(0.5739910323172808),
            numpy.float64(0.5688888896256685),
            numpy.float64(0.5638766512274742),
            numpy.float64(0.5589519646018744),
            numpy.float64(0.5541125535964966),
            numpy.float64(0.5493562240153551),
            numpy.float64(0.5446808505803347),
            numpy.float64(0.5400843881070614),
            numpy.float64(0.5355648528784513),
            numpy.float64(0.5311203319579363),
            numpy.float64(0.5267489720135927),
            numpy.float64(0.5224489793181419),
            numpy.float64(0.5182186234742403),
            numpy.float64(0.5140562243759632),
            numpy.float64(0.5099601596593857),
            numpy.float64(0.5059288535267115),
            numpy.float64(0.5019607841968536),
        ]
    )
    tl: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tl = numpy.array(
        [
            numpy.float64(0.0038910702064755593),
            numpy.float64(0.011583529917253579),
            numpy.float64(0.01915943215834426),
            numpy.float64(0.0266222572666821),
            numpy.float64(0.033975330925150045),
            numpy.float64(0.041221834321774946),
            numpy.float64(0.04836481367310897),
            numpy.float64(0.05540718355577081),
            numpy.float64(0.06235173900309606),
            numpy.float64(0.0692011609784502),
            numpy.float64(0.07595802085284992),
            numpy.float64(0.08262478691331487),
            numpy.float64(0.08920382848175064),
            numpy.float64(0.09569742628881196),
            numpy.float64(0.10210777126004227),
            numpy.float64(0.1084369690266159),
            numpy.float64(0.11468705059063057),
            numpy.float64(0.12085996822529385),
            numpy.float64(0.1269576052160364),
            numpy.float64(0.1329817738483913),
            numpy.float64(0.13893422513065432),
            numpy.float64(0.14481664629879729),
            numpy.float64(0.15063066513628579),
            numpy.float64(0.15637785526388293),
            numpy.float64(0.16205973468362792),
            numpy.float64(0.1676777713025389),
            numpy.float64(0.17323338410238578),
            numpy.float64(0.17872794488290744),
            numpy.float64(0.18416278058662977),
            numpy.float64(0.1895391762128262),
            numpy.float64(0.19485837557728855),
            numpy.float64(0.20012158250006382),
            numpy.float64(0.20532996242715057),
            numpy.float64(0.21048464732934077),
            numpy.float64(0.21558673262018843),
            numpy.float64(0.22063727996588015),
            numpy.float64(0.22563732201152162),
            numpy.float64(0.23058785731370252),
            numpy.float64(0.23548985714373422),
            numpy.float64(0.2403442654004717),
            numpy.float64(0.24515199416811606),
            numpy.float64(0.24991393457449784),
            numpy.float64(0.25463095142604886),
            numpy.float64(0.2593038824023371),
            numpy.float64(0.2639335452760825),
            numpy.float64(0.26852073295571777),
            numpy.float64(0.2730662180496442),
            numpy.float64(0.2775707529626195),
            numpy.float64(0.2820350684948413),
            numpy.float64(0.28645987745028084),
            numpy.float64(0.29084587023204084),
            numpy.float64(0.29519372376674946),
            numpy.float64(0.29950409405906614),
            numpy.float64(0.3037776255561043),
            numpy.float64(0.3080149386805166),
            numpy.float64(0.31221664463895504),
            numpy.float64(0.31638333477824293),
            numpy.float64(0.32051558893193816),
            numpy.float64(0.3246139735744894),
            numpy.float64(0.32867903636145596),
            numpy.float64(0.3327113167818623),
            numpy.float64(0.33671133731504505),
            numpy.float64(0.34067961262950625),
            numpy.float64(0.3446166407358198),
        ]
    )
    ln2n: numpy.ndarray[tuple[typing.Literal[24]], numpy.dtype[numpy.float64]]
    ln2n = numpy.array(
        [
            numpy.float64(0.34657359016697264),
            numpy.float64(0.6931471804469453),
            numpy.float64(1.039720770726918),
            numpy.float64(1.3862943610068905),
            numpy.float64(1.7328679512868632),
            numpy.float64(2.079441541566836),
            numpy.float64(2.4260151318468086),
            numpy.float64(2.7725887221267813),
            numpy.float64(3.119162312406754),
            numpy.float64(3.4657359026867267),
            numpy.float64(3.8123094929666994),
            numpy.float64(4.158883083246672),
            numpy.float64(4.505456673526645),
            numpy.float64(4.8520302638066175),
            numpy.float64(5.19860385408659),
            numpy.float64(5.545177444366563),
            numpy.float64(5.891751034646535),
            numpy.float64(6.238324624926507),
            numpy.float64(6.58489821520648),
            numpy.float64(6.931471805486453),
            numpy.float64(7.2780453957664255),
            numpy.float64(7.624618986046398),
            numpy.float64(7.971192576326371),
            numpy.float64(8.317766166606344),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(0.4999999998193859),
            numpy.float64(-0.2500075119752796),
            numpy.float64(0.1666756818257912),
        ]
    )
    s: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
    s = numpy.array([numpy.float64(1.0), numpy.float64(-1.0)])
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
    if ((ax) < (numpy.uint32(2049966080))) or ((ax) >= (numpy.uint32(2130706432))):
        if (ax) >= (numpy.uint32(2130706432)):
            return numpy.array(as_special(x))

        if (ax) < (numpy.uint32(1936799556)):
            if (ax) == (numpy.uint32(0)):
                return numpy.array(x)

            return numpy.array(
                utils.mul_add_float32(
                    numpy.array(x),
                    numpy.array(numpy.float32(2.9802322e-8)),
                    numpy.array(x),
                )
            )
        else:
            c: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
            c = numpy.array(
                [
                    numpy.float64(0.33333333333333076),
                    numpy.float64(0.20000000005949592),
                    numpy.float64(0.14285692689117752),
                    numpy.float64(0.11136190102118979),
                ]
            )
            z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z = numpy.array((x).astype(numpy.float64, casting="safe"))
            z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z2 = numpy.array((z) * (z))
            z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z4 = numpy.array((z2) * (z2))
            r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            r = numpy.array(
                (((c)[numpy.uintp(0)]) + ((z2) * ((c)[numpy.uintp(1)])))
                + ((z4) * (((c)[numpy.uintp(2)]) + ((z2) * ((c)[numpy.uintp(3)]))))
            )
            return numpy.array(
                ((z) + (((z) * (z2)) * (r))).astype(numpy.float32, casting="unsafe")
            )

    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sgn = numpy.array(
        (s)[((ux) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")]
    )
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    e = numpy.array((ax) >> (numpy.uint32(24)))
    md: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    md = numpy.array(
        (((ux) << (numpy.uint32(8))) | (numpy.uint32(2147483648)))
        >> ((numpy.uint32(126)) - (e))
    )
    mn: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    mn = numpy.array(-(md))
    nz: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    nz = numpy.array(
        ((utils.count_leading_zeros_uint32(numpy.array(mn))).view(numpy.int32))
        + (numpy.int32(1))
    )
    mn = numpy.array((mn) << ((nz).view(numpy.uint32)))
    jn: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    jn = numpy.array((mn) >> (numpy.uint32(26)))
    jd: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    jd = numpy.array((md) >> (numpy.uint32(26)))
    tn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tn = numpy.array(
        (
            (
                (((mn).astype(numpy.int64, casting="safe")) << (numpy.int64(20)))
                | (numpy.int64(4607182418800017408))
            ).view(numpy.uint64)
        ).view(numpy.float64)
    )
    td: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    td = numpy.array(
        (
            (
                (((md).astype(numpy.int64, casting="safe")) << (numpy.int64(20)))
                | (numpy.int64(4607182418800017408))
            ).view(numpy.uint64)
        ).view(numpy.float64)
    )
    zn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zn = numpy.array(
        ((tn) * ((tr)[(jn).astype(numpy.uintp, casting="safe")])) - (numpy.float64(1.0))
    )
    zd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zd = numpy.array(
        ((td) * ((tr)[(jd).astype(numpy.uintp, casting="safe")])) - (numpy.float64(1.0))
    )
    zn2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zn2 = numpy.array((zn) * (zn))
    zd2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zd2 = numpy.array((zd) * (zd))
    rn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rn = numpy.array(
        (
            (
                ((tl)[(jn).astype(numpy.uintp, casting="safe")])
                - (
                    (ln2n)[
                        ((nz) - (numpy.int32(1))).astype(numpy.uintp, casting="unsafe")
                    ]
                )
            )
            + ((zn) * ((b)[numpy.uintp(0)]))
        )
        + ((zn2) * (((b)[numpy.uintp(1)]) + ((zn) * ((b)[numpy.uintp(2)]))))
    )
    rd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    rd = numpy.array(
        (
            ((tl)[(jd).astype(numpy.uintp, casting="safe")])
            + ((zd) * ((b)[numpy.uintp(0)]))
        )
        + ((zd2) * (((b)[numpy.uintp(1)]) + ((zd) * ((b)[numpy.uintp(2)]))))
    )
    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r_0 = numpy.array((sgn) * ((rd) - (rn)))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r_0) + ((sgn) * (numpy.float64(2.26e-10)))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) != (lb):
        c_0: numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
        c_0 = numpy.array(
            [
                numpy.float64(0.5),
                numpy.float64(-0.2500000000000015),
                numpy.float64(0.16666666666666946),
                numpy.float64(-0.12499999980249463),
                numpy.float64(0.0999999997586265),
                numpy.float64(-0.08333990646672795),
                numpy.float64(0.07143514433126309),
            ]
        )
        zn4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        zn4 = numpy.array((zn2) * (zn2))
        zd4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        zd4 = numpy.array((zd2) * (zd2))
        fn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fn = numpy.array(
            (zn)
            * (
                (
                    (((c_0)[numpy.uintp(0)]) + ((zn) * ((c_0)[numpy.uintp(1)])))
                    + (
                        (zn2)
                        * (((c_0)[numpy.uintp(2)]) + ((zn) * ((c_0)[numpy.uintp(3)])))
                    )
                )
                + (
                    (zn4)
                    * (
                        (((c_0)[numpy.uintp(4)]) + ((zn) * ((c_0)[numpy.uintp(5)])))
                        + ((zn2) * ((c_0)[numpy.uintp(6)]))
                    )
                )
            )
        )
        fn = numpy.array(
            (fn)
            + (
                (numpy.float64(9.320943368621517e-16))
                * ((nz).astype(numpy.float64, casting="safe"))
            )
        )
        fn = numpy.array((fn) + ((tl)[(jn).astype(numpy.uintp, casting="safe")]))
        en: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        en = numpy.array(
            ((nz).astype(numpy.float64, casting="safe"))
            * (numpy.float64(0.3465735902799736))
        )
        fd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fd = numpy.array(
            (zd)
            * (
                (
                    (((c_0)[numpy.uintp(0)]) + ((zd) * ((c_0)[numpy.uintp(1)])))
                    + (
                        (zd2)
                        * (((c_0)[numpy.uintp(2)]) + ((zd) * ((c_0)[numpy.uintp(3)])))
                    )
                )
                + (
                    (zd4)
                    * (
                        (((c_0)[numpy.uintp(4)]) + ((zd) * ((c_0)[numpy.uintp(5)])))
                        + ((zd2) * ((c_0)[numpy.uintp(6)]))
                    )
                )
            )
        )
        fd = numpy.array((fd) + ((tl)[(jd).astype(numpy.uintp, casting="safe")]))
        r_0 = numpy.array(((fd) - (fn)) + (en))
        ub = numpy.array(((sgn) * (r_0)).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


atanh_vectorised = numpy.vectorize(
    atanh_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
