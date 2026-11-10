# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary16/cbrt/cbrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

T1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float32]]
] = numpy.array(
    [
        numpy.float32(1.0),
        numpy.float32(1.0051814),
        numpy.float32(1.01031),
        numpy.float32(1.015387),
        numpy.float32(1.0204138),
        numpy.float32(1.0253915),
        numpy.float32(1.0303214),
        numpy.float32(1.0352044),
        numpy.float32(1.0400419),
        numpy.float32(1.0448349),
        numpy.float32(1.0495842),
        numpy.float32(1.0542909),
        numpy.float32(1.0589559),
        numpy.float32(1.0635803),
        numpy.float32(1.0681647),
        numpy.float32(1.0727102),
        numpy.float32(1.0772173),
        numpy.float32(1.0816872),
        numpy.float32(1.0861204),
        numpy.float32(1.0905176),
        numpy.float32(1.0948797),
        numpy.float32(1.0992074),
        numpy.float32(1.1035012),
        numpy.float32(1.1077619),
        numpy.float32(1.1119901),
        numpy.float32(1.1161863),
        numpy.float32(1.1203512),
        numpy.float32(1.1244854),
        numpy.float32(1.1285894),
        numpy.float32(1.1326637),
        numpy.float32(1.136709),
        numpy.float32(1.1407256),
        numpy.float32(1.1447142),
        numpy.float32(1.1486752),
        numpy.float32(1.1526091),
        numpy.float32(1.1565162),
        numpy.float32(1.1603972),
        numpy.float32(1.1642524),
        numpy.float32(1.1680822),
        numpy.float32(1.171887),
        numpy.float32(1.1756673),
        numpy.float32(1.1794235),
        numpy.float32(1.1831559),
        numpy.float32(1.1868649),
        numpy.float32(1.1905508),
        numpy.float32(1.194214),
        numpy.float32(1.197855),
        numpy.float32(1.2014738),
        numpy.float32(1.2050711),
        numpy.float32(1.208647),
        numpy.float32(1.212202),
        numpy.float32(1.215736),
        numpy.float32(1.2192497),
        numpy.float32(1.2227433),
        numpy.float32(1.226217),
        numpy.float32(1.2296712),
        numpy.float32(1.233106),
        numpy.float32(1.2365218),
        numpy.float32(1.239919),
        numpy.float32(1.2432975),
        numpy.float32(1.2466577),
        numpy.float32(1.25),
        numpy.float32(1.2533245),
        numpy.float32(1.2566314),
    ]
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_cbrtf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_cbrtf16_vectorised(x)


def cr_cbrtf16_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0.0)
    )
    t = numpy.array(x)
    xf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    xf = numpy.array((x).astype(numpy.float32, casting="safe"))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    e = numpy.array((((xf).view(numpy.uint32)) >> (numpy.uint32(23))).view(numpy.int32))
    if ((e) == (numpy.int32(255))) or ((e) == (numpy.int32(511))):
        return numpy.array((x) + (x))

    if (xf) == (numpy.float32(0.0)):
        return numpy.array(x)

    tm: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.uint16]]
    tm = numpy.array(
        [
            numpy.uint16(0),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(51),
            numpy.uint16(28),
            numpy.uint16(50),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(0),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(255),
            numpy.uint16(16),
        ]
    )
    if (
        (
            (tm)[
                (
                    (((xf).view(numpy.uint32)) >> (numpy.uint32(19)))
                    % (numpy.uint32(16))
                ).astype(numpy.uintp, casting="safe")
            ]
        ).astype(numpy.uint32, casting="safe")
    ) == ((((xf).view(numpy.uint32)) >> (numpy.uint32(13))) % (numpy.uint32(64))):
        expo: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        expo = numpy.array(
            (
                (((xf).view(numpy.uint32)) & (numpy.uint32(2147483647)))
                >> (numpy.uint32(23))
            ).view(numpy.int32)
        )
        te: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.int32]]
        te = numpy.array(
            [
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(1),
                numpy.int32(2),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(1),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
                numpy.int32(0),
            ]
        )
        tf: numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.uint16]]
        tf = numpy.array(
            [
                numpy.uint16(15360),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(15744),
                numpy.uint16(16128),
                numpy.uint16(15488),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(15872),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(0),
                numpy.uint16(15616),
            ]
        )
        if (
            (te)[
                (
                    (((xf).view(numpy.uint32)) >> (numpy.uint32(19)))
                    % (numpy.uint32(16))
                ).astype(numpy.uintp, casting="safe")
            ]
        ) == (((expo) + (numpy.int32(2))) % (numpy.int32(3))):
            t = numpy.array(
                (
                    (
                        (
                            (
                                (
                                    (
                                        ((t).view(numpy.uint16)).astype(
                                            numpy.int32, casting="safe"
                                        )
                                    )
                                    & (numpy.int32(32768))
                                ).view(numpy.uint32)
                            )
                            + (
                                (
                                    (
                                        (
                                            ((expo) - (numpy.int32(127)))
                                            - (
                                                (te)[
                                                    (
                                                        (
                                                            ((xf).view(numpy.uint32))
                                                            >> (
                                                                (numpy.int32(19)).view(
                                                                    numpy.uint32
                                                                )
                                                            )
                                                        )
                                                        % (
                                                            (numpy.int32(16)).view(
                                                                numpy.uint32
                                                            )
                                                        )
                                                    ).astype(
                                                        numpy.uintp, casting="safe"
                                                    )
                                                ]
                                            )
                                        )
                                        // (numpy.int32(3))
                                    ).view(numpy.uint32)
                                )
                                << ((numpy.int32(10)).view(numpy.uint32))
                            )
                        )
                        + (
                            (
                                (tf)[
                                    (
                                        (
                                            ((xf).view(numpy.uint32))
                                            >> ((numpy.int32(19)).view(numpy.uint32))
                                        )
                                        % ((numpy.int32(16)).view(numpy.uint32))
                                    ).astype(numpy.uintp, casting="safe")
                                ]
                            ).astype(numpy.uint32, casting="safe")
                        )
                    ).astype(numpy.uint16, casting="unsafe")
                ).view(numpy.float16)
            )
            return numpy.array(t)

    S: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float32]]
    S = numpy.array([numpy.float32(1.0), numpy.float32(-1.0)])
    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    sgn = numpy.array(
        (S)[
            (((xf).view(numpy.uint32)) >> (numpy.uint32(31))).astype(
                numpy.uintp, casting="safe"
            )
        ]
    )
    xf = numpy.array(
        (((xf).view(numpy.uint32)) & (numpy.uint32(2147483647))).view(numpy.float32)
    )
    e = numpy.array(((e) & (numpy.int32(255))) + (numpy.int32(2)))
    T0: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
    T0 = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(1.2599210739135742),
            numpy.float64(1.5874011516571045),
        ]
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    k = numpy.array((((e) // (numpy.int32(3))) - (numpy.int32(43))).view(numpy.uint32))
    sgn = numpy.array(
        (
            ((sgn).view(numpy.uint32)) + ((k) << ((numpy.int32(23)).view(numpy.uint32)))
        ).view(numpy.float32)
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array((e) % (numpy.int32(3)))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    j = numpy.array(
        ((((xf).view(numpy.uint32)) >> (numpy.uint32(17))) & (numpy.uint32(63))).view(
            numpy.int32
        )
    )
    x1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    x1 = numpy.array(
        (
            (numpy.uint32(1065353216))
            | (((xf).view(numpy.uint32)) & (numpy.uint32(16646144)))
        ).view(numpy.float32)
    )
    xf = numpy.array(
        (
            (numpy.uint32(1065353216))
            | (((xf).view(numpy.uint32)) & (numpy.uint32(131071)))
        ).view(numpy.float32)
    )
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0.0)
    )
    x2 = numpy.array((xf) - (numpy.float32(1.0)))
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    r = numpy.array(((x2) / (x1)).astype(numpy.float64, casting="safe"))
    r = numpy.array(
        (numpy.float64(1.0))
        + (
            (r)
            * (
                (numpy.float64(0.3333268463611603))
                - ((numpy.float64(0.1097768023610115)) * (r))
            )
        )
    )
    return numpy.array(
        (
            (
                (
                    ((sgn).astype(numpy.float64, casting="safe"))
                    * ((T0)[(i).astype(numpy.uintp, casting="unsafe")])
                )
                * (
                    ((T1)[(j).astype(numpy.uintp, casting="unsafe")]).astype(
                        numpy.float64, casting="safe"
                    )
                )
            )
            * (r)
        ).astype(numpy.float16, casting="unsafe")
    )


cr_cbrtf16_vectorised = numpy.vectorize(
    cr_cbrtf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
