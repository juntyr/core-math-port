# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/77792c2c3933e950ae6b058e65018376402f0692/src/binary16/cbrt/cbrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy


def cr_cbrtf16(x: numpy.float16) -> numpy.float16:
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
    t: numpy.float16 = numpy.float16(0)
    t = x
    xf: numpy.float32 = numpy.float32(0)
    xf = (x).astype(numpy.float32, casting="safe")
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
        expo: numpy.int32 = numpy.int32(0)
        expo = (
            (((xf).view(numpy.uint32)) & (numpy.uint32(2147483647)))
            >> (numpy.uint32(23))
        ).view(numpy.int32)
        if (
            (te)[
                (
                    (((xf).view(numpy.uint32)) >> (numpy.uint32(19)))
                    % (numpy.uint32(16))
                ).astype(numpy.uintp, casting="safe")
            ]
        ) == (((expo) + (numpy.int32(2))) % (numpy.int32(3))):
            t = (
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
                                                ).astype(numpy.uintp, casting="safe")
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
            return t

    if (
        (((t).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(1023))
    ) == (numpy.int32(337)):
        expo: numpy.int32 = numpy.int32(0)
        expo = (
            (((t).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            & (numpy.int32(32767))
        ) >> (numpy.int32(10))
        if (((expo) % (numpy.int32(3))) == (numpy.int32(1))) and (
            (expo) < (numpy.int32(31))
        ):
            t = (
                (
                    (
                        (
                            (
                                (((expo) - (numpy.int32(16))) // (numpy.int32(3)))
                                + (numpy.int32(15))
                            )
                            << (numpy.int32(10))
                        )
                        + (numpy.int32(395))
                    )
                    + (
                        (
                            (
                                ((t).view(numpy.uint16)).astype(
                                    numpy.int32, casting="safe"
                                )
                            )
                            >> (numpy.int32(15))
                        )
                        << (numpy.int32(15))
                    )
                ).astype(numpy.uint16, casting="safe")
            ).view(numpy.float16)
            return (
                ((t).astype(numpy.float32, casting="safe"))
                + (
                    (numpy.float32(0.000015258789))
                    * (
                        (
                            (
                                (
                                    ((t).view(numpy.uint16)).astype(
                                        numpy.int32, casting="safe"
                                    )
                                )
                                >> (numpy.int32(15))
                            ).astype(numpy.float32, casting="unsafe")
                        )
                        - (numpy.float32(0.5))
                    )
                )
            ).astype(numpy.float16, casting="unsafe")

    return (numpy.cbrt((x).astype(numpy.float32, casting="safe"))).astype(
        numpy.float16, casting="unsafe"
    )
