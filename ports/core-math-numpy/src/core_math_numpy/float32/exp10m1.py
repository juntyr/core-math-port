# Correctly-rounded base-10 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp10m1/exp10m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp10m1(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded base-10 exponent function biased by 1 for binary32 value."""
    return exp10m1_vectorised(x)


def exp10m1_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c: numpy.ndarray[tuple[typing.Literal[6]], numpy.dtype[numpy.float64]]
    c = numpy.array(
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
    q: numpy.ndarray[
        tuple[typing.Literal[2], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
    q = numpy.array(
        [
            numpy.array([numpy.float32(3.4028235e38), numpy.float32(3.4028235e38)]),
            numpy.array([numpy.float32(-1.0), numpy.float32(1.4901161e-8)]),
        ]
    )
    iln10h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln10h = numpy.array(numpy.float64(53.15084946155548))
    iln10l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    iln10l = numpy.array(numpy.float64(5.664231660889386e-8))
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
    if (ux) > (numpy.uint32(3237008113)):
        if (ax) > (numpy.uint32(2139095040)):
            return numpy.array((x) + (x))

        return numpy.array(
            (((q)[numpy.uintp(1)])[numpy.uintp(0)])
            if ((ux) == (numpy.uint32(4286578688)))
            else (
                (((q)[numpy.uintp(1)])[numpy.uintp(0)])
                + (((q)[numpy.uintp(1)])[numpy.uintp(1)])
            )
        )
    else:
        if (ax) > (numpy.uint32(1109008538)):
            if (ax) >= (numpy.uint32(2139095040)):
                return numpy.array((x) + (x))

            return numpy.array(
                (((q)[numpy.uintp(0)])[numpy.uintp(0)])
                + (((q)[numpy.uintp(0)])[numpy.uintp(1)])
            )
        else:
            if (ax) < (numpy.uint32(1032439300)):
                z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                z2 = numpy.array((z) * (z))
                r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                if (ax) < (numpy.uint32(1024860923)):
                    if (ax) < (numpy.uint32(1015772835)):
                        if (ax) < (numpy.uint32(1003285764)):
                            if (ax) < (numpy.uint32(986657771)):
                                if (ax) < (numpy.uint32(962238059)):
                                    if (ax) < (numpy.uint32(922634827)):
                                        if (ax) < (numpy.uint32(843087673)):
                                            if (ax) < (numpy.uint32(610163673)):
                                                r = numpy.array(
                                                    numpy.float64(2.302585092994046)
                                                )
                                            else:
                                                if (ux) == (numpy.uint32(748243835)):
                                                    return numpy.array(
                                                        numpy.float32(1.0032137e-11)
                                                    )

                                                r = numpy.array(
                                                    (numpy.float64(2.302585092994046))
                                                    + (
                                                        (z)
                                                        * (
                                                            numpy.float64(
                                                                2.650949055239199
                                                            )
                                                        )
                                                    )
                                                )

                                        else:
                                            if (ux) == (numpy.uint32(3069845851)):
                                                return numpy.array(
                                                    numpy.float32(-1.716439e-5)
                                                )

                                            r = numpy.array(
                                                (numpy.float64(2.302585092994046))
                                                + (
                                                    (z)
                                                    * (
                                                        (
                                                            numpy.float64(
                                                                2.6509490552896504
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                numpy.float64(
                                                                    2.034678592293455
                                                                )
                                                            )
                                                        )
                                                    )
                                                )
                                            )

                                    else:
                                        cp: numpy.ndarray[
                                            tuple[typing.Literal[4]],
                                            numpy.dtype[numpy.float64],
                                        ]
                                        cp = numpy.array(
                                            [
                                                numpy.float64(2.3025850929940455),
                                                numpy.float64(2.650949055239199),
                                                numpy.float64(2.034678615732987),
                                                numpy.float64(1.1712551489193503),
                                            ]
                                        )
                                        r = numpy.array(
                                            (
                                                ((cp)[numpy.uintp(0)])
                                                + ((z) * ((cp)[numpy.uintp(1)]))
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    ((cp)[numpy.uintp(2)])
                                                    + ((z) * ((cp)[numpy.uintp(3)]))
                                                )
                                            )
                                        )

                                else:
                                    cp_0: numpy.ndarray[
                                        tuple[typing.Literal[5]],
                                        numpy.dtype[numpy.float64],
                                    ]
                                    cp_0 = numpy.array(
                                        [
                                            numpy.float64(2.302585092994046),
                                            numpy.float64(2.650949055238795),
                                            numpy.float64(2.034678592293874),
                                            numpy.float64(1.1712557955234444),
                                            numpy.float64(0.5393829294086526),
                                        ]
                                    )
                                    r = numpy.array(
                                        (
                                            ((cp_0)[numpy.uintp(0)])
                                            + ((z) * ((cp_0)[numpy.uintp(1)]))
                                        )
                                        + (
                                            (z2)
                                            * (
                                                ((cp_0)[numpy.uintp(2)])
                                                + (
                                                    (z)
                                                    * (
                                                        ((cp_0)[numpy.uintp(3)])
                                                        + (
                                                            (z)
                                                            * ((cp_0)[numpy.uintp(4)])
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )

                            else:
                                cp_0_1: numpy.ndarray[
                                    tuple[typing.Literal[6]], numpy.dtype[numpy.float64]
                                ]
                                cp_0_1 = numpy.array(
                                    [
                                        numpy.float64(2.302585092994046),
                                        numpy.float64(2.6509490552391983),
                                        numpy.float64(2.0346785922348913),
                                        numpy.float64(1.171255148951638),
                                        numpy.float64(0.5393869237082198),
                                        numpy.float64(0.20699584816918598),
                                    ]
                                )
                                r = numpy.array(
                                    (
                                        ((cp_0_1)[numpy.uintp(0)])
                                        + ((z) * ((cp_0_1)[numpy.uintp(1)]))
                                    )
                                    + (
                                        (z2)
                                        * (
                                            (
                                                ((cp_0_1)[numpy.uintp(2)])
                                                + ((z) * ((cp_0_1)[numpy.uintp(3)]))
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    ((cp_0_1)[numpy.uintp(4)])
                                                    + ((z) * ((cp_0_1)[numpy.uintp(5)]))
                                                )
                                            )
                                        )
                                    )
                                )

                        else:
                            cp_0_1_2: numpy.ndarray[
                                tuple[typing.Literal[7]], numpy.dtype[numpy.float64]
                            ]
                            cp_0_1_2 = numpy.array(
                                [
                                    numpy.float64(2.302585092994046),
                                    numpy.float64(2.650949055239251),
                                    numpy.float64(2.0346785922933694),
                                    numpy.float64(1.1712551474718793),
                                    numpy.float64(0.5393829299326581),
                                    numpy.float64(0.20700578860031116),
                                    numpy.float64(0.06808936498242465),
                                ]
                            )
                            r = numpy.array(
                                (
                                    ((cp_0_1_2)[numpy.uintp(0)])
                                    + ((z) * ((cp_0_1_2)[numpy.uintp(1)]))
                                )
                                + (
                                    (z2)
                                    * (
                                        (
                                            ((cp_0_1_2)[numpy.uintp(2)])
                                            + ((z) * ((cp_0_1_2)[numpy.uintp(3)]))
                                        )
                                        + (
                                            (z2)
                                            * (
                                                ((cp_0_1_2)[numpy.uintp(4)])
                                                + (
                                                    (z)
                                                    * (
                                                        ((cp_0_1_2)[numpy.uintp(5)])
                                                        + (
                                                            (z)
                                                            * (
                                                                (cp_0_1_2)[
                                                                    numpy.uintp(6)
                                                                ]
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )

                    else:
                        cp_0_1_2_3: numpy.ndarray[
                            tuple[typing.Literal[8]], numpy.dtype[numpy.float64]
                        ]
                        cp_0_1_2_3 = numpy.array(
                            [
                                numpy.float64(2.3025850929940455),
                                numpy.float64(2.6509490552391997),
                                numpy.float64(2.0346785922965154),
                                numpy.float64(1.1712551489080671),
                                numpy.float64(0.5393829178836791),
                                numpy.float64(0.20699585338612078),
                                numpy.float64(0.0681028377687012),
                                numpy.float64(0.01959769448346071),
                            ]
                        )
                        r = numpy.array(
                            (
                                (
                                    ((cp_0_1_2_3)[numpy.uintp(0)])
                                    + ((z) * ((cp_0_1_2_3)[numpy.uintp(1)]))
                                )
                                + (
                                    (z2)
                                    * (
                                        ((cp_0_1_2_3)[numpy.uintp(2)])
                                        + ((z) * ((cp_0_1_2_3)[numpy.uintp(3)]))
                                    )
                                )
                            )
                            + (
                                ((z2) * (z2))
                                * (
                                    (
                                        ((cp_0_1_2_3)[numpy.uintp(4)])
                                        + ((z) * ((cp_0_1_2_3)[numpy.uintp(5)]))
                                    )
                                    + (
                                        (z2)
                                        * (
                                            ((cp_0_1_2_3)[numpy.uintp(6)])
                                            + ((z) * ((cp_0_1_2_3)[numpy.uintp(7)]))
                                        )
                                    )
                                )
                            )
                        )

                else:
                    cp_0_1_2_3_4: numpy.ndarray[
                        tuple[typing.Literal[9]], numpy.dtype[numpy.float64]
                    ]
                    cp_0_1_2_3_4 = numpy.array(
                        [
                            numpy.float64(2.3025850929940455),
                            numpy.float64(2.650949055239182),
                            numpy.float64(2.0346785922935298),
                            numpy.float64(1.1712551489623777),
                            numpy.float64(0.5393829291431032),
                            numpy.float64(0.20699580881200672),
                            numpy.float64(0.06808937899251749),
                            numpy.float64(0.019609449708105794),
                            numpy.float64(0.005013928912273835),
                        ]
                    )
                    r = numpy.array(
                        (
                            (
                                ((cp_0_1_2_3_4)[numpy.uintp(0)])
                                + ((z) * ((cp_0_1_2_3_4)[numpy.uintp(1)]))
                            )
                            + (
                                (z2)
                                * (
                                    ((cp_0_1_2_3_4)[numpy.uintp(2)])
                                    + ((z) * ((cp_0_1_2_3_4)[numpy.uintp(3)]))
                                )
                            )
                        )
                        + (
                            ((z2) * (z2))
                            * (
                                (
                                    ((cp_0_1_2_3_4)[numpy.uintp(4)])
                                    + ((z) * ((cp_0_1_2_3_4)[numpy.uintp(5)]))
                                )
                                + (
                                    (z2)
                                    * (
                                        ((cp_0_1_2_3_4)[numpy.uintp(6)])
                                        + (
                                            (z)
                                            * (
                                                ((cp_0_1_2_3_4)[numpy.uintp(7)])
                                                + (
                                                    (z)
                                                    * ((cp_0_1_2_3_4)[numpy.uintp(8)])
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )

                r = numpy.array((r) * (z))
                return numpy.array((r).astype(numpy.float32, casting="unsafe"))
            else:
                if ((ux) << (numpy.uint32(11))) == (numpy.uint32(0)):
                    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = (
                        numpy.zeros((), dtype=numpy.uint32)
                    )
                    k = numpy.array(((ux) >> (numpy.uint32(21))) - (numpy.uint32(508)))
                    if (k) <= (numpy.uint32(11)):
                        if (k) == (numpy.uint32(0)):
                            return numpy.array(numpy.float32(9.0))

                        if (k) == (numpy.uint32(4)):
                            return numpy.array(numpy.float32(99.0))

                        if (k) == (numpy.uint32(6)):
                            return numpy.array(numpy.float32(999.0))

                        if (k) == (numpy.uint32(8)):
                            return numpy.array(numpy.float32(9999.0))

                        if (k) == (numpy.uint32(9)):
                            return numpy.array(numpy.float32(99999.0))

                        if (k) == (numpy.uint32(10)):
                            return numpy.array(numpy.float32(999999.0))

                        if (k) == (numpy.uint32(11)):
                            return numpy.array(numpy.float32(9999999.0))

                a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                a = numpy.array((iln10h) * (z))
                ia: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                ia = numpy.array(numpy.floor(a))
                h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                h = numpy.array(((a) - (ia)) + ((iln10l) * (z)))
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
                h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                h2 = numpy.array((h) * (h))
                c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c0 = numpy.array(((c)[numpy.uintp(0)]) + ((h) * ((c)[numpy.uintp(1)])))
                c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c2 = numpy.array(((c)[numpy.uintp(2)]) + ((h) * ((c)[numpy.uintp(3)])))
                c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                c4 = numpy.array(((c)[numpy.uintp(4)]) + ((h) * ((c)[numpy.uintp(5)])))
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


exp10m1_vectorised = numpy.vectorize(
    exp10m1_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
