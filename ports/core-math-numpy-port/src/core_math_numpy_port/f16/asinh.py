# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/asinh/asinhf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

P: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[19], typing.Literal[7]], numpy.dtype[numpy.float32]
    ]
] = numpy.array(
    [
        numpy.array(
            [
                numpy.float32(1.0000001),
                numpy.float32(-0.16666572),
                numpy.float32(0.07489456),
                numpy.float32(-0.041408036),
                numpy.float32(0),
                numpy.float32(0),
                numpy.float32(0),
            ]
        ),
        numpy.array(
            [
                numpy.float32(0.000010981862),
                numpy.float32(0.9997988),
                numpy.float32(0.0014901536),
                numpy.float32(-0.17213526),
                numpy.float32(0.008704044),
                numpy.float32(0.07894805),
                numpy.float32(-0.036179464),
            ]
        ),
        numpy.array(
            [
                numpy.float32(0.0011450264),
                numpy.float32(0.9879565),
                numpy.float32(0.053792343),
                numpy.float32(-0.29757172),
                numpy.float32(0.18148716),
                numpy.float32(-0.050944474),
                numpy.float32(0.0055088997),
            ]
        ),
        numpy.array(
            [
                numpy.float32(-0.017034091),
                numpy.float32(1.0762161),
                numpy.float32(-0.123211),
                numpy.float32(-0.11095558),
                numpy.float32(0.07353019),
                numpy.float32(-0.019101655),
                numpy.float32(0.0019296271),
            ]
        ),
        numpy.array(
            [
                numpy.float32(-0.07262002),
                numpy.float32(1.2651182),
                numpy.float32(-0.3920521),
                numpy.float32(0.09427462),
                numpy.float32(-0.015102643),
                numpy.float32(0.0014205765),
                numpy.float32(-0.00005914942),
            ]
        ),
        numpy.array(
            [
                numpy.float32(0.17535912),
                numpy.float32(0.9193336),
                numpy.float32(-0.18639794),
                numpy.float32(0.027407823),
                numpy.float32(-0.0025648104),
                numpy.float32(0.0001364624),
                numpy.float32(-0.0000031396107),
            ]
        ),
        numpy.array(
            [
                numpy.float32(0.7177639),
                numpy.float32(0.51170397),
                numpy.float32(-0.05500074),
                numpy.float32(0.00419335),
                numpy.float32(-0.00020108094),
                numpy.float32(0.0000054440316),
                numpy.float32(-0.00000006345104),
            ]
        ),
        numpy.array(
            [
                numpy.float32(1.3704032),
                numpy.float32(0.26292038),
                numpy.float32(-0.014323559),
                numpy.float32(0.00055039057),
                numpy.float32(-0.0000132637115),
                numpy.float32(0.00000018017057),
                numpy.float32(-0.0000000010525036),
            ]
        ),
        numpy.array(
            [
                numpy.float32(2.0531888),
                numpy.float32(0.13236953),
                numpy.float32(-0.0036179551),
                numpy.float32(0.00006965045),
                numpy.float32(-0.0000008403428),
                numpy.float32(0.000000005712732),
                numpy.float32(-0.000000000016697376),
            ]
        ),
        numpy.array(
            [
                numpy.float32(2.7439477),
                numpy.float32(0.06628462),
                numpy.float32(-0.000906422),
                numpy.float32(0.000008727325),
                numpy.float32(-0.000000052653643),
                numpy.float32(0.00000000017897342),
                numpy.float32(-0.0000000000002615418),
            ]
        ),
        numpy.array(
            [
                numpy.float32(3.4365864),
                numpy.float32(0.0331519),
                numpy.float32(-0.00022668699),
                numpy.float32(0.0000010912913),
                numpy.float32(-0.000000003291804),
                numpy.float32(0.0000000000055941124),
                numpy.float32(-0.0000000000000040871076),
            ]
        ),
        numpy.array(
            [
                numpy.float32(4.129704),
                numpy.float32(0.016575381),
                numpy.float32(-0.0000566645),
                numpy.float32(0.00000013637874),
                numpy.float32(-0.00000000020566326),
                numpy.float32(0.00000000000017473021),
                numpy.float32(-0.00000000000000006382203),
            ]
        ),
        numpy.array(
            [
                numpy.float32(4.8232303),
                numpy.float32(0.008284445),
                numpy.float32(-0.000014154681),
                numpy.float32(0.000000017026093),
                numpy.float32(-0.000000000012832123),
                numpy.float32(0.000000000000005448522),
                numpy.float32(-0.0000000000000000009945841),
            ]
        ),
        numpy.array(
            [
                numpy.float32(5.5163226),
                numpy.float32(0.004142454),
                numpy.float32(-0.0000035390876),
                numpy.float32(0.0000000021286626),
                numpy.float32(-0.00000000000080222244),
                numpy.float32(0.0000000000000001703271),
                numpy.float32(-0.000000000000000000015547465),
            ]
        ),
        numpy.array(
            [
                numpy.float32(6.209631),
                numpy.float32(0.0020708793),
                numpy.float32(-0.0000008844687),
                numpy.float32(0.00000000026594393),
                numpy.float32(-0.00000000000005010346),
                numpy.float32(0.000000000000000005317948),
                numpy.float32(-0.0000000000000000000002426656),
            ]
        ),
        numpy.array(
            [
                numpy.float32(6.902925),
                numpy.float32(0.0010352896),
                numpy.float32(-0.000000221053),
                numpy.float32(0.000000000033228482),
                numpy.float32(-0.0000000000000031296476),
                numpy.float32(0.00000000000000000016606585),
                numpy.float32(-0.0000000000000000000000037883637),
            ]
        ),
        numpy.array(
            [
                numpy.float32(7.596106),
                numpy.float32(0.0005176267),
                numpy.float32(-0.000000055259274),
                numpy.float32(0.000000000004153101),
                numpy.float32(-0.00000000000000019557353),
                numpy.float32(0.000000000000000000005188564),
                numpy.float32(-0.00000000000000000000000005917938),
            ]
        ),
        numpy.array(
            [
                numpy.float32(8.289345),
                numpy.float32(0.00025879),
                numpy.float32(-0.000000013812368),
                numpy.float32(0.000000000000519002),
                numpy.float32(-0.00000000000000001221917),
                numpy.float32(0.0000000000000000000001620748),
                numpy.float32(-0.0000000000000000000000000009242236),
            ]
        ),
        numpy.array(
            [
                numpy.float32(8.982482),
                numpy.float32(0.00012939623),
                numpy.float32(-0.0000000034531535),
                numpy.float32(0.000000000000064876876),
                numpy.float32(-0.00000000000000000076372226),
                numpy.float32(0.0000000000000000000000050650262),
                numpy.float32(-0.000000000000000000000000000014441602),
            ]
        ),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_asinhf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_asinhf16_vectorised(x)


def cr_asinhf16_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (au) >= (numpy.uint32(2139095040)):
        if ((u) == (numpy.uint32(2139095040))) or (
            ((au) & (numpy.uint32(8388607))) != (numpy.uint32(0))
        ):
            return numpy.array((x) + (x))

        return numpy.array(x)

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array(
        (((au) >> (numpy.uint32(23))) - (numpy.uint32(124))).view(numpy.int32)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    tt = numpy.array((t) * (t))
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    p: numpy.ndarray[tuple[int], numpy.dtype[numpy.float32]]
    if (i) <= (numpy.int32(0)):
        if (au) <= (numpy.uint32(1027121152)):
            if (au) == (numpy.uint32(0)):
                return numpy.array(x)

            return numpy.array(
                (
                    ((v) - (numpy.float32(0.000000014901161)))
                    if ((au) == (u))
                    else ((v) + (numpy.float32(0.000000014901161)))
                ).astype(numpy.float16, casting="unsafe")
            )

        p = (P)[numpy.uintp(0)]
        c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        c5 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(3)]),
                numpy.array(tt),
                numpy.array((p)[numpy.uintp(2)]),
            )
        )
        c1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        c1 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(1)]),
                numpy.array(tt),
                numpy.array((p)[numpy.uintp(0)]),
            )
        )
        c1 = numpy.array(
            utils.mul_add_float32(
                numpy.array(c5), numpy.array((tt) * (tt)), numpy.array(c1)
            )
        )
        y = numpy.array((t) * (c1))
    else:
        s: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
        s = numpy.array([numpy.float32(1), numpy.float32(-1)])
        t = numpy.array(
            (t) * ((s)[((u) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")])
        )
        p = (P)[(i).astype(numpy.uintp, casting="unsafe")]
        c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        c4 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(5)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(4)]),
            )
        )
        c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        c2 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(3)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(2)]),
            )
        )
        c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        c0 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(1)]),
                numpy.array(t),
                numpy.array((p)[numpy.uintp(0)]),
            )
        )
        c4 = numpy.array(
            utils.mul_add_float32(
                numpy.array((p)[numpy.uintp(6)]), numpy.array(tt), numpy.array(c4)
            )
        )
        c0 = numpy.array(
            utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(c0))
        )
        y = numpy.array(
            utils.mul_add_float32(
                numpy.array(c4), numpy.array((tt) * (tt)), numpy.array(c0)
            )
        )
        match i:
            case 7:
                if (au) == (numpy.uint32(1100177408)):
                    y = numpy.array(numpy.float32(3.6074216))

            case 10:
                if (au) == (numpy.uint32(1131200512)):
                    y = numpy.array(numpy.float32(6.1601567))

            case 11:
                if (au) == (numpy.uint32(1139867648)):
                    y = numpy.array(numpy.float32(6.8710923))

            case 12:
                if (au) == (numpy.uint32(1146650624)):
                    y = numpy.array(numpy.float32(7.457032))

            case _:
                pass

        y = numpy.array(
            (y) * ((s)[((u) >> (numpy.uint32(31))).astype(numpy.uintp, casting="safe")])
        )

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


cr_asinhf16_vectorised = numpy.vectorize(
    cr_asinhf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
