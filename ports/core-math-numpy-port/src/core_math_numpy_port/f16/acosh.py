# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/acosh/acoshf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

P: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[6]], numpy.dtype[numpy.float32]
    ]
] = numpy.array(
    [
        numpy.array(
            [
                numpy.float32(1.5686651),
                numpy.float32(-0.20406784),
                numpy.float32(0.06586293),
                numpy.float32(-0.019848116),
                numpy.float32(0.0039678975),
                numpy.float32(-0.0003663957),
            ]
        ),
        numpy.array(
            [
                numpy.float32(1.5574642),
                numpy.float32(-0.17789198),
                numpy.float32(0.040755153),
                numpy.float32(-0.007475457),
                numpy.float32(0.0008365489),
                numpy.float32(-0.000041387022),
            ]
        ),
        numpy.array(
            [
                numpy.float32(1.520742),
                numpy.float32(-0.13373023),
                numpy.float32(0.018929964),
                numpy.float32(-0.0019345833),
                numpy.float32(0.000115111645),
                numpy.float32(-0.0000029588675),
            ]
        ),
        numpy.array(
            [
                numpy.float32(1.443163),
                numpy.float32(-0.0860724),
                numpy.float32(0.006894034),
                numpy.float32(-0.00037417497),
                numpy.float32(0.000011520231),
                numpy.float32(-0.00000015130117),
            ]
        ),
        numpy.array(
            [
                numpy.float32(1.323024),
                numpy.float32(-0.04863008),
                numpy.float32(0.002097279),
                numpy.float32(-0.000058952905),
                numpy.float32(0.0000009258334),
                numpy.float32(-0.000000006157236),
            ]
        ),
        numpy.array(
            [
                numpy.float32(2.2129352),
                numpy.float32(0.11073285),
                numpy.float32(-0.002420697),
                numpy.float32(0.000034845594),
                numpy.float32(-0.0000002787925),
                numpy.float32(0.0000000009407374),
            ]
        ),
        numpy.array(
            [
                numpy.float32(2.9083622),
                numpy.float32(0.055276874),
                numpy.float32(-0.0006036198),
                numpy.float32(0.000004341555),
                numpy.float32(-0.00000001735847),
                numpy.float32(0.00000000002927299),
            ]
        ),
        numpy.array(
            [
                numpy.float32(3.6022618),
                numpy.float32(0.027622402),
                numpy.float32(-0.0001507548),
                numpy.float32(0.0000005419646),
                numpy.float32(-0.0000000010831095),
                numpy.float32(0.0000000000009130078),
            ]
        ),
        numpy.array(
            [
                numpy.float32(4.295682),
                numpy.float32(0.013807999),
                numpy.float32(-0.00003767286),
                numpy.float32(0.00000006770567),
                numpy.float32(-0.000000000067643925),
                numpy.float32(0.000000000000028506104),
            ]
        ),
        numpy.array(
            [
                numpy.float32(4.9890437),
                numpy.float32(0.0069025666),
                numpy.float32(-0.000009414391),
                numpy.float32(0.000000008458124),
                numpy.float32(-0.000000000004224395),
                numpy.float32(0.0000000000000008899422),
            ]
        ),
        numpy.array(
            [
                numpy.float32(5.68227),
                numpy.float32(0.0034510333),
                numpy.float32(-0.0000023532639),
                numpy.float32(0.0000000010570521),
                numpy.float32(-0.00000000000026395745),
                numpy.float32(0.000000000000000027802083),
            ]
        ),
        numpy.array(
            [
                numpy.float32(6.3755193),
                numpy.float32(0.0017253407),
                numpy.float32(-0.0000005881976),
                numpy.float32(0.00000000013209145),
                numpy.float32(-0.000000000000016490656),
                numpy.float32(0.0000000000000000008683833),
            ]
        ),
        numpy.array(
            [
                numpy.float32(7.0687494),
                numpy.float32(0.0008625986),
                numpy.float32(-0.00000014702493),
                numpy.float32(0.000000000016507322),
                numpy.float32(-0.000000000000001030326),
                numpy.float32(0.00000000000000000002712589),
            ]
        ),
        numpy.array(
            [
                numpy.float32(7.762014),
                numpy.float32(0.00043124807),
                numpy.float32(-0.000000036747412),
                numpy.float32(0.0000000000020626662),
                numpy.float32(-0.000000000000000064364015),
                numpy.float32(0.0000000000000000000008471657),
            ]
        ),
        numpy.array(
            [
                numpy.float32(8.455221),
                numpy.float32(0.00021561106),
                numpy.float32(-0.000000009185749),
                numpy.float32(0.00000000000025778706),
                numpy.float32(-0.0000000000000000040217985),
                numpy.float32(0.000000000000000000000026466192),
            ]
        ),
        numpy.array(
            [
                numpy.float32(9.148413),
                numpy.float32(0.00010780076),
                numpy.float32(-0.0000000022962388),
                numpy.float32(0.000000000000032219226),
                numpy.float32(-0.00000000000000000025131986),
                numpy.float32(0.00000000000000000000000082689613),
            ]
        ),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_acoshf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_acoshf16_vectorised(x)


def cr_acoshf16_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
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

        return numpy.array(
            ((numpy.float32(0)) / (numpy.float32(0))).astype(
                numpy.float16, casting="unsafe"
            )
        )

    if ((u) >= (numpy.uint32(2147483648))) or ((au) <= (numpy.uint32(1065353216))):
        if (u) == (numpy.uint32(1065353216)):
            return numpy.array(numpy.float16(0))

        return numpy.array(
            ((numpy.float32(0)) / (numpy.float32(0))).astype(
                numpy.float16, casting="unsafe"
            )
        )

    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array(
        (((au) >> (numpy.uint32(23))) - (numpy.uint32(127))).view(numpy.int32)
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    t = numpy.array(v)
    tt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    tt = numpy.array((t) * (t))
    p: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float32]]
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
    c2 = numpy.array(
        utils.mul_add_float32(numpy.array(c4), numpy.array(tt), numpy.array(c2))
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
    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    y = numpy.array(
        utils.mul_add_float32(numpy.array(c2), numpy.array(tt), numpy.array(c0))
    )
    if (i) < (numpy.int32(5)):
        y = numpy.array((numpy.sqrt((t) - (numpy.float32(1)))) * (y))

    match i:
        case 1:
            if (u) == (numpy.uint32(1078075392)):
                y = numpy.array(numpy.float32(1.7744138))

        case 3:
            if (u) == (numpy.uint32(1092354048)):
                y = numpy.array(numpy.float32(2.9677742))

            if (u) == (numpy.uint32(1096769536)):
                y = numpy.array(numpy.float32(3.3281252))

        case 4:
            if (u) == (numpy.uint32(1103093760)):
                y = numpy.array(numpy.float32(3.8701148))

            if (u) == (numpy.uint32(1103118336)):
                y = numpy.array(numpy.float32(3.8720691))

            if (u) == (numpy.uint32(1104920576)):
                y = numpy.array(numpy.float32(4.0058646))

            if (u) == (numpy.uint32(1104396288)):
                y = numpy.array(numpy.float32(3.968755))

        case 5:
            if (u) == (numpy.uint32(1110917120)):
                y = numpy.array(numpy.float32(4.517585))

            if (u) == (numpy.uint32(1111867392)):
                y = numpy.array(numpy.float32(4.5937543))

        case 6:
            if (u) == (numpy.uint32(1116274688)):
                y = numpy.array(numpy.float32(4.9199276))

            if (u) == (numpy.uint32(1117609984)):
                y = numpy.array(numpy.float32(5.058591))

        case 7:
            if (u) == (numpy.uint32(1128079360)):
                y = numpy.array(numpy.float32(5.9355483))

        case 8:
            if (u) == (numpy.uint32(1133002752)):
                y = numpy.array(numpy.float32(6.300782))

            if (u) == (numpy.uint32(1140432896)):
                y = numpy.array(numpy.float32(6.9062533))

        case 9:
            if (u) == (numpy.uint32(1144717312)):
                y = numpy.array(numpy.float32(7.3105497))

        case 12:
            if (u) == (numpy.uint32(1169653760)):
                y = numpy.array(numpy.float32(9.371098))

        case 13:
            if (u) == (numpy.uint32(1181982720)):
                y = numpy.array(numpy.float32(10.34766))

        case _:
            pass

    return numpy.array((y).astype(numpy.float16, casting="unsafe"))


cr_acoshf16_vectorised = numpy.vectorize(
    cr_acoshf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
