# Correctly-rounded base-2 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2m1/exp2m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp2m1(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded base-2 exponent function biased by 1 for binary32 value."""
    return exp2m1_vectorised(x)


def exp2m1_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    q: numpy.ndarray[
        tuple[typing.Literal[3], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
    q = numpy.array(
        [
            numpy.array([numpy.float32(3.4028235e38), numpy.float32(3.4028235e38)]),
            numpy.array([numpy.float32(3.4028235e38), numpy.float32(1.0141205e31)]),
            numpy.array([numpy.float32(-1.0), numpy.float32(1.4901161e-8)]),
        ]
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array((ux) & (numpy.uint32(2147483647)))
    if (ux) >= (numpy.uint32(3251109888)):
        if (ax) > (numpy.uint32(2139095040)):
            return numpy.array((x) + (x))

        return numpy.array(
            (((q)[numpy.uintp(2)])[numpy.uintp(0)])
            if ((ux) == (numpy.uint32(4286578688)))
            else (
                (((q)[numpy.uintp(2)])[numpy.uintp(0)])
                + (((q)[numpy.uintp(2)])[numpy.uintp(1)])
            )
        )
    else:
        if (ax) >= (numpy.uint32(1124073472)):
            if (ax) > (numpy.uint32(2139095040)):
                return numpy.array((x) + (x))

            special: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                (), dtype=numpy.int32
            )
            special = numpy.array(
                numpy.uint32(
                    ((x) == (numpy.float32(128.0)))
                    and (
                        (
                            (((q)[numpy.uintp(1)])[numpy.uintp(0)])
                            + (((q)[numpy.uintp(1)])[numpy.uintp(1)])
                        )
                        == (((q)[numpy.uintp(1)])[numpy.uintp(0)])
                    )
                )
            )
            return numpy.array(
                (x)
                if ((ux) == (numpy.uint32(2139095040)))
                else (
                    (
                        ((q)[(special).astype(numpy.uintp, casting="unsafe")])[
                            numpy.uintp(0)
                        ]
                    )
                    + (
                        ((q)[(special).astype(numpy.uintp, casting="unsafe")])[
                            numpy.uintp(1)
                        ]
                    )
                )
            )
        else:
            if (ax) < (numpy.uint32(1039752991)):
                z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                z2 = numpy.array((z) * (z))
                r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                if (ax) < (numpy.uint32(1030202572)):
                    if (ax) < (numpy.uint32(1017786350)):
                        if (ax) < (numpy.uint32(1001133061)):
                            if (ax) < (numpy.uint32(976586870)):
                                if (ax) < (numpy.uint32(936586998)):
                                    if (ax) < (numpy.uint32(857726338)):
                                        if (ax) < (numpy.uint32(624470587)):
                                            r = numpy.array(
                                                numpy.float64(0.6931471805599453)
                                            )
                                        else:
                                            r = numpy.array(
                                                (numpy.float64(0.6931471805599454))
                                                + (
                                                    (z)
                                                    * (
                                                        numpy.float64(
                                                            0.24022650695910072
                                                        )
                                                    )
                                                )
                                            )

                                    else:
                                        if (ux) == (numpy.uint32(3017297925)):
                                            return numpy.array(
                                                numpy.float32(-6.98196e-8)
                                            )

                                        if (ux) == (numpy.uint32(859325069)):
                                            return numpy.array(
                                                numpy.float32(2.9736961e-8)
                                            )

                                        c: numpy.ndarray[
                                            tuple[typing.Literal[3]],
                                            numpy.dtype[numpy.float64],
                                        ]
                                        c = numpy.array(
                                            [
                                                numpy.float64(0.6931471805599453),
                                                numpy.float64(0.24022650696367256),
                                                numpy.float64(0.05550410866482101),
                                            ]
                                        )
                                        r = numpy.array(
                                            ((c)[numpy.uintp(0)])
                                            + (
                                                (z)
                                                * (
                                                    ((c)[numpy.uintp(1)])
                                                    + ((z) * ((c)[numpy.uintp(2)]))
                                                )
                                            )
                                        )

                                else:
                                    if (ux) == (numpy.uint32(948685391)):
                                        return numpy.array(numpy.float32(4.6204314e-5))

                                    c_0: numpy.ndarray[
                                        tuple[typing.Literal[4]],
                                        numpy.dtype[numpy.float64],
                                    ]
                                    c_0 = numpy.array(
                                        [
                                            numpy.float64(0.6931471805599453),
                                            numpy.float64(0.24022650695910072),
                                            numpy.float64(0.05550410930422927),
                                            numpy.float64(0.009618129107686644),
                                        ]
                                    )
                                    r = numpy.array(
                                        (
                                            ((c_0)[numpy.uintp(0)])
                                            + ((z) * ((c_0)[numpy.uintp(1)]))
                                        )
                                        + (
                                            (z2)
                                            * (
                                                ((c_0)[numpy.uintp(2)])
                                                + ((z) * ((c_0)[numpy.uintp(3)]))
                                            )
                                        )
                                    )

                            else:
                                c_0_1: numpy.ndarray[
                                    tuple[typing.Literal[5]], numpy.dtype[numpy.float64]
                                ]
                                c_0_1 = numpy.array(
                                    [
                                        numpy.float64(0.6931471805599453),
                                        numpy.float64(0.2402265069590641),
                                        numpy.float64(0.055504108664832436),
                                        numpy.float64(0.009618134417479019),
                                        numpy.float64(0.001333355815169557),
                                    ]
                                )
                                r = numpy.array(
                                    (
                                        ((c_0_1)[numpy.uintp(0)])
                                        + ((z) * ((c_0_1)[numpy.uintp(1)]))
                                    )
                                    + (
                                        (z2)
                                        * (
                                            ((c_0_1)[numpy.uintp(2)])
                                            + (
                                                (z)
                                                * (
                                                    ((c_0_1)[numpy.uintp(3)])
                                                    + ((z) * ((c_0_1)[numpy.uintp(4)]))
                                                )
                                            )
                                        )
                                    )
                                )

                        else:
                            c_0_1_2: numpy.ndarray[
                                tuple[typing.Literal[6]], numpy.dtype[numpy.float64]
                            ]
                            c_0_1_2 = numpy.array(
                                [
                                    numpy.float64(0.6931471805599454),
                                    numpy.float64(0.24022650695910067),
                                    numpy.float64(0.05550410866322344),
                                    numpy.float64(0.009618129107951784),
                                    numpy.float64(0.0013333656890870747),
                                    numpy.float64(0.0001540353035411431),
                                ]
                            )
                            r = numpy.array(
                                (
                                    ((c_0_1_2)[numpy.uintp(0)])
                                    + ((z) * ((c_0_1_2)[numpy.uintp(1)]))
                                )
                                + (
                                    (z2)
                                    * (
                                        (
                                            ((c_0_1_2)[numpy.uintp(2)])
                                            + ((z) * ((c_0_1_2)[numpy.uintp(3)]))
                                        )
                                        + (
                                            (z2)
                                            * (
                                                ((c_0_1_2)[numpy.uintp(4)])
                                                + ((z) * ((c_0_1_2)[numpy.uintp(5)]))
                                            )
                                        )
                                    )
                                )
                            )

                    else:
                        c_0_1_2_3: numpy.ndarray[
                            tuple[typing.Literal[7]], numpy.dtype[numpy.float64]
                        ]
                        c_0_1_2_3 = numpy.array(
                            [
                                numpy.float64(0.6931471805599453),
                                numpy.float64(0.24022650695910544),
                                numpy.float64(0.05550410866481867),
                                numpy.float64(0.009618129095800282),
                                numpy.float64(0.0013333558164648996),
                                numpy.float64(0.0001540427006814203),
                                numpy.float64(1.5252733783448092e-5),
                            ]
                        )
                        r = numpy.array(
                            (
                                ((c_0_1_2_3)[numpy.uintp(0)])
                                + ((z) * ((c_0_1_2_3)[numpy.uintp(1)]))
                            )
                            + (
                                (z2)
                                * (
                                    (
                                        ((c_0_1_2_3)[numpy.uintp(2)])
                                        + ((z) * ((c_0_1_2_3)[numpy.uintp(3)]))
                                    )
                                    + (
                                        (z2)
                                        * (
                                            ((c_0_1_2_3)[numpy.uintp(4)])
                                            + (
                                                (z)
                                                * (
                                                    ((c_0_1_2_3)[numpy.uintp(5)])
                                                    + (
                                                        (z)
                                                        * ((c_0_1_2_3)[numpy.uintp(6)])
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )

                else:
                    c_0_1_2_3_4: numpy.ndarray[
                        tuple[typing.Literal[8]], numpy.dtype[numpy.float64]
                    ]
                    c_0_1_2_3_4 = numpy.array(
                        [
                            numpy.float64(0.6931471805599453),
                            numpy.float64(0.24022650695910078),
                            numpy.float64(0.05550410866490448),
                            numpy.float64(0.009618129107593989),
                            numpy.float64(0.0013333557866797964),
                            numpy.float64(0.0001540353074233086),
                            numpy.float64(1.5255751829253785e-5),
                            numpy.float64(1.3215486693701843e-6),
                        ]
                    )
                    r = numpy.array(
                        (
                            (
                                ((c_0_1_2_3_4)[numpy.uintp(0)])
                                + ((z) * ((c_0_1_2_3_4)[numpy.uintp(1)]))
                            )
                            + (
                                (z2)
                                * (
                                    ((c_0_1_2_3_4)[numpy.uintp(2)])
                                    + ((z) * ((c_0_1_2_3_4)[numpy.uintp(3)]))
                                )
                            )
                        )
                        + (
                            ((z2) * (z2))
                            * (
                                (
                                    ((c_0_1_2_3_4)[numpy.uintp(4)])
                                    + ((z) * ((c_0_1_2_3_4)[numpy.uintp(5)]))
                                )
                                + (
                                    (z2)
                                    * (
                                        ((c_0_1_2_3_4)[numpy.uintp(6)])
                                        + ((z) * ((c_0_1_2_3_4)[numpy.uintp(7)]))
                                    )
                                )
                            )
                        )
                    )

                r = numpy.array((r) * (z))
                return numpy.array((r).astype(numpy.float32, casting="unsafe"))
            else:
                c_0_1_2_3_4_5: numpy.ndarray[
                    tuple[typing.Literal[6]], numpy.dtype[numpy.float64]
                ]
                c_0_1_2_3_4_5 = numpy.array(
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
                        numpy.float64(1.5422108254079405),
                        numpy.float64(1.6104903319492543),
                        numpy.float64(1.681792830507429),
                        numpy.float64(1.7562521603732995),
                        numpy.float64(1.8340080864093424),
                        numpy.float64(1.9152065613971474),
                    ]
                )
                a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                a = numpy.array((numpy.float64(16.0)) * (z))
                ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                ia = numpy.array(numpy.floor(a))
                h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                h = numpy.array((a) - (ia))
                h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                h2 = numpy.array((h) * (h))
                i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                i = numpy.array((ia).astype(numpy.int64, casting="unsafe"))
                j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                j = numpy.array((i) & (numpy.int64(15)))
                e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                e = numpy.array((i) - (j))
                e = numpy.array((e) >> (numpy.int64(4)))
                s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                s = numpy.array((tb)[(j).astype(numpy.uintp, casting="unsafe")])
                su: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                su = numpy.array(
                    (
                        (((e) + (numpy.int64(1023))) << (numpy.int64(52))).view(
                            numpy.uint64
                        )
                    ).view(numpy.float64)
                )
                s = numpy.array((s) * (su))
                c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c0 = numpy.array(
                    ((c_0_1_2_3_4_5)[numpy.uintp(0)])
                    + ((h) * ((c_0_1_2_3_4_5)[numpy.uintp(1)]))
                )
                c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c2 = numpy.array(
                    ((c_0_1_2_3_4_5)[numpy.uintp(2)])
                    + ((h) * ((c_0_1_2_3_4_5)[numpy.uintp(3)]))
                )
                c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c4 = numpy.array(
                    ((c_0_1_2_3_4_5)[numpy.uintp(4)])
                    + ((h) * ((c_0_1_2_3_4_5)[numpy.uintp(5)]))
                )
                c0 = numpy.array((c0) + ((h2) * ((c2) + ((h2) * (c4)))))
                w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                w = numpy.array((s) * (h))
                return numpy.array(
                    (((s) - (numpy.float64(1.0))) + ((w) * (c0))).astype(
                        numpy.float32, casting="unsafe"
                    )
                )


exp2m1_vectorised = numpy.vectorize(
    exp2m1_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
